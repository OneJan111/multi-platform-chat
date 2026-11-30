import json
import tempfile
import unittest
from pathlib import Path

from desktop_app import (
    DesktopChatArchive,
    _saved_session_room_label,
    _trim_archive_messages_for_display,
)


class DesktopChatArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "chat_archive.json"
        self.archive = DesktopChatArchive(self.path)

    def tearDown(self):
        self.temp_dir.cleanup()

    @staticmethod
    def message(text):
        return {
            "timestamp": "1792321020",
            "platform": "bilibili",
            "author": "viewer",
            "text": text,
        }

    def save_room(self, room_id, text, room_name=""):
        return self.archive.save_snapshot(
            f"bilibili:{room_id}",
            [self.message(text)],
            platform="bilibili",
            room_id=room_id,
            room_name=room_name,
        )

    def test_rooms_are_saved_in_separate_files_and_load_together(self):
        self.assertTrue(self.save_room("101", "room one")["ok"])
        self.assertTrue(self.save_room("202", "room two")["ok"])

        room_files = list(self.archive.sessions_path.glob("*.json"))
        self.assertEqual(len(room_files), 2)
        self.assertTrue(all(len(json.loads(path.read_text())["sessions"]) == 1 for path in room_files))

        loaded = self.archive.load_archive()
        self.assertTrue(loaded["ok"])
        sessions = {
            session["session_id"]: session
            for session in loaded["archive"]["sessions"]
        }
        self.assertEqual(sessions["bilibili:101"]["messages"][0]["text"], "room one")
        self.assertEqual(sessions["bilibili:202"]["messages"][0]["text"], "room two")

    def test_room_name_is_persisted_and_used_for_saved_session_label(self):
        saved = self.save_room("101", "room one", "Channel Name")

        self.assertTrue(saved["ok"])
        session = saved["archive"]["sessions"][0]
        self.assertEqual(session["room_name"], "Channel Name")
        self.assertEqual(_saved_session_room_label(session), "Channel Name")

    def test_append_messages_writes_to_room_file_and_deduplicates(self):
        message = self.message("background message")
        result = self.archive.append_messages(
            "bilibili:101",
            [message, message],
            platform="bilibili",
            room_id="101",
            room_name="Channel Name",
        )

        self.assertTrue(result["ok"])
        self.assertTrue(Path(result["path"]).is_file())
        saved = json.loads(Path(result["path"]).read_text(encoding="utf-8"))
        session = saved["sessions"][0]
        self.assertEqual(session["room_name"], "Channel Name")
        self.assertEqual(session["messages"], [message])

    def test_append_messages_merges_with_existing_snapshot_without_loading_all(self):
        self.assertTrue(self.save_room("101", "selected message")["ok"])

        result = self.archive.append_messages(
            "bilibili:101",
            [self.message("background message")],
            platform="bilibili",
            room_id="101",
        )

        self.assertTrue(result["ok"])
        loaded = self.archive.load_archive()
        self.assertTrue(loaded["ok"])
        self.assertEqual(
            {message["text"] for message in loaded["archive"]["sessions"][0]["messages"]},
            {"selected message", "background message"},
        )

    def test_saved_session_label_falls_back_to_room_id_for_older_archives(self):
        self.assertEqual(
            _saved_session_room_label(
                {"session_id": "bilibili:101", "room_id": "101"}
            ),
            "101",
        )

    def test_archive_display_keeps_only_recent_messages_and_original_count(self):
        archive = {
            "sessions": [
                {
                    "messages": [
                        {"text": str(index)} for index in range(600)
                    ],
                },
            ],
        }

        _trim_archive_messages_for_display(archive)

        session = archive["sessions"][0]
        self.assertEqual(session["message_count"], 600)
        self.assertEqual(len(session["messages"]), 500)
        self.assertEqual(session["messages"][0]["text"], "100")
        self.assertEqual(session["messages"][-1]["text"], "599")

    def test_display_load_trims_per_room_without_truncating_saved_history(self):
        messages = [
            {
                "timestamp": str(index),
                "platform": "bilibili",
                "author": "viewer",
                "text": str(index),
            }
            for index in range(600)
        ]
        self.assertTrue(self.archive.save_snapshot(
            "bilibili:101",
            messages,
            platform="bilibili",
            room_id="101",
        )["ok"])

        displayed = self.archive.load_archive_for_display()["archive"]["sessions"][0]
        saved = self.archive.load_archive()["archive"]["sessions"][0]

        self.assertEqual(displayed["message_count"], 600)
        self.assertEqual(len(displayed["messages"]), 500)
        self.assertEqual(displayed["messages"][0]["text"], "100")
        self.assertEqual(len(saved["messages"]), 600)

    def test_existing_combined_archive_is_migrated_on_save(self):
        legacy = {
            "version": 1,
            "sessions": [
                {
                    "session_id": "bilibili:101",
                    "platform": "bilibili",
                    "room_id": "101",
                    "channel_id": "",
                    "started_at": "start",
                    "updated_at": "",
                    "messages": [self.message("legacy room one")],
                },
                {
                    "session_id": "bilibili:202",
                    "platform": "bilibili",
                    "room_id": "202",
                    "channel_id": "",
                    "started_at": "start",
                    "updated_at": "",
                    "messages": [self.message("legacy room two")],
                },
            ],
        }
        self.path.write_text(json.dumps(legacy), encoding="utf-8")

        self.assertTrue(self.save_room("101", "new room one")["ok"])

        self.assertFalse(self.path.exists())
        self.assertEqual(len(list(self.archive.sessions_path.glob("*.json"))), 2)
        loaded = self.archive.load_archive()
        self.assertTrue(loaded["ok"])
        sessions = {
            session["session_id"]: session
            for session in loaded["archive"]["sessions"]
        }
        self.assertEqual(
            {message["text"] for message in sessions["bilibili:101"]["messages"]},
            {"legacy room one", "new room one"},
        )
        self.assertEqual(
            sessions["bilibili:202"]["messages"][0]["text"],
            "legacy room two",
        )

    def test_loading_existing_combined_archive_splits_it_by_room(self):
        legacy = {
            "version": 1,
            "sessions": [
                {
                    "session_id": "bilibili:101",
                    "platform": "bilibili",
                    "room_id": "101",
                    "channel_id": "",
                    "started_at": "start",
                    "updated_at": "",
                    "messages": [self.message("room one")],
                },
                {
                    "session_id": "youtube:channel-id",
                    "platform": "youtube",
                    "room_id": "",
                    "channel_id": "channel-id",
                    "started_at": "start",
                    "updated_at": "",
                    "messages": [self.message("room two")],
                },
            ],
        }
        self.path.write_text(json.dumps(legacy), encoding="utf-8")

        loaded = self.archive.load_archive()

        self.assertTrue(loaded["ok"])
        self.assertFalse(self.path.exists())
        self.assertEqual(len(list(self.archive.sessions_path.glob("*.json"))), 2)
        self.assertEqual(
            {session["session_id"] for session in loaded["archive"]["sessions"]},
            {"bilibili:101", "youtube:channel-id"},
        )

    def test_deleting_room_removes_only_its_file(self):
        self.assertTrue(self.save_room("101", "room one")["ok"])
        self.assertTrue(self.save_room("202", "room two")["ok"])

        deleted = self.archive.delete_session("bilibili:101")

        self.assertTrue(deleted["ok"])
        loaded = self.archive.load_archive()
        self.assertTrue(loaded["ok"])
        self.assertEqual(
            [session["session_id"] for session in loaded["archive"]["sessions"]],
            ["bilibili:202"],
        )


if __name__ == "__main__":
    unittest.main()
