import unittest
import tracemalloc
import os
import runpy
from concurrent.futures import Future
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import desktop_app
from desktop_app import _memory_collection_metrics, _memory_process_metrics


class _FakePsutil:
    class Error(Exception):
        pass


class DesktopMemoryMonitorTests(unittest.TestCase):
    def test_allocation_trace_config_defaults_off_and_accepts_true(self):
        path = Path(desktop_app.__file__).parent / "src" / "config.py"
        for value, expected in ((None, False), ("true", True), ("false", False)):
            env = {} if value is None else {"MEMORY_TRACE_ENABLED": value}
            with self.subTest(value=value), \
                    patch.dict(os.environ, env, clear=True), \
                    patch("dotenv.load_dotenv"):
                self.assertEqual(
                    runpy.run_path(str(path))["MEMORY_TRACE_ENABLED"], expected
                )

    def test_allocation_trace_reports_growth_and_throttles_snapshots(self):
        trace = desktop_app._MemoryAllocationTrace()
        try:
            baseline = trace.sample(0)
            self.assertTrue(baseline["baseline"])
            self.assertIsNone(trace.sample(59))
            allocations = [bytearray(128 * 1024) for _ in range(10)]
            metrics = trace.metrics()
            self.assertGreaterEqual(
                metrics["python_traced_current_bytes"], 128 * 1024 * 10
            )
            result = trace.sample(60)
            self.assertFalse(result["baseline"])
            self.assertEqual(result["interval_seconds"], 60)
            self.assertLessEqual(len(result["top_growth"]), 10)
            self.assertTrue(any(
                item["file"] == __file__
                and item["size_delta_bytes"] >= 128 * 1024 * 10
                for item in result["top_growth"]
            ))
            self.assertEqual(len(allocations), 10)
        finally:
            trace.close()

    def test_allocation_trace_does_not_stop_existing_tracer(self):
        already_tracing = tracemalloc.is_tracing()
        if not already_tracing:
            tracemalloc.start(1)
        try:
            trace = desktop_app._MemoryAllocationTrace()
            trace.close()
            self.assertTrue(tracemalloc.is_tracing())
        finally:
            if not already_tracing:
                tracemalloc.stop()

    def test_collection_metrics_report_retained_items_and_bytes(self):
        window = SimpleNamespace(
            _messages=[{}, {}],
            _paid=[{}],
            _joins=[],
            _activity=[1, 2, 3],
            _hotspot_events=[1],
            _chat_image_cache={
                "image": ("image/png", b"1234"),
                "invalid": None,
            },
            _chat_images_pending={"next"},
            _audio_queue=[b"123", b"45"],
            _task_bridges=[object(), object()],
            _bilibili_avatar_cache={"42": "url"},
            _bilibili_gift_events={"gift": 1.0},
            _thanked_ids=desktop_app.OrderedDict.fromkeys(["gift"]),
            _gift_catalogs={"one": {}},
            _gift_catalog_pending={"two"},
            _gift_catalog_failures={"three": 1.0},
            _bilibili_avatars_pending={"43"},
            _memory_work_counters={"feed_rows_reused_total": 100},
            _transcription_sessions=[],
            _segments=[{}, {}],
            _monitor_targets=[{}, {}],
            _worker=SimpleNamespace(_listeners={"room": object()}),
            _recorders={
                "running": SimpleNamespace(is_running=True),
                "stopped": SimpleNamespace(is_running=False),
            },
        )

        metrics = _memory_collection_metrics(window)

        self.assertEqual(metrics["chat_messages"], 2)
        self.assertEqual(metrics["paid_messages"], 1)
        self.assertEqual(metrics["activity_entries"], 3)
        self.assertEqual(metrics["chat_image_cache_bytes"], 4)
        self.assertEqual(metrics["tts_queue_bytes"], 5)
        self.assertEqual(metrics["transcription_display_segments"], 2)
        self.assertEqual(metrics["chat_listener_count"], 1)
        self.assertEqual(metrics["recording_count"], 1)
        self.assertEqual(metrics["task_callbacks_pending"], 2)
        self.assertEqual(metrics["bilibili_avatar_cache_entries"], 1)
        self.assertEqual(metrics["bilibili_gift_event_ids"], 1)
        self.assertEqual(metrics["desktop_thanked_ids"], 1)
        self.assertEqual(metrics["gift_catalog_cache_entries"], 1)
        self.assertEqual(metrics["gift_catalogs_pending"], 1)
        self.assertEqual(metrics["gift_catalog_failures"], 1)
        self.assertEqual(metrics["bilibili_avatars_pending"], 1)
        self.assertEqual(metrics["feed_rows_reused_total"], 100)
        self.assertIn("tts_offline_normal_pending", metrics)

    def test_chat_image_cache_evicts_least_recently_used_images_to_stay_bounded(self):
        cache = desktop_app.OrderedDict()
        with patch.object(desktop_app, "_MAX_CHAT_IMAGE_CACHE_BYTES", 5), \
                patch.object(desktop_app, "_MAX_CHAT_IMAGE_CACHE_ENTRIES", 2):
            desktop_app._remember_chat_image(cache, "first", ("image/png", b"123"))
            desktop_app._remember_chat_image(cache, "second", ("image/png", b"45"))
            self.assertEqual(
                desktop_app._get_chat_image(cache, "first"),
                ("image/png", b"123"),
            )
            desktop_app._remember_chat_image(cache, "third", ("image/png", b"6"))

        self.assertEqual(list(cache), ["first", "third"])
        self.assertEqual(
            sum(len(value[1]) for value in cache.values() if value), 4
        )

    def test_chat_image_download_batch_respects_global_in_flight_limit(self):
        batch = desktop_app._next_chat_image_batch(
            {"a", "b", "c", "d"},
            {"a"},
            {"b"},
            3,
        )

        self.assertEqual(set(batch), {"c", "d"})
        self.assertEqual(
            desktop_app._next_chat_image_batch(
                {"a", "b"}, set(), {"in-flight"}, 1
            ),
            [],
        )

    def test_bilibili_avatar_batch_respects_global_in_flight_limit(self):
        self.assertEqual(
            desktop_app._next_bilibili_avatar_batch(
                {"a", "b", "c"}, {"already-pending"}, 3
            ),
            ["a", "b"],
        )
        self.assertEqual(
            desktop_app._next_bilibili_avatar_batch(
                {"a", "b"}, {"one", "two"}, 2
            ),
            [],
        )

    def test_bilibili_avatar_failure_cache_evicts_oldest_entry(self):
        failures = desktop_app.OrderedDict()
        with patch.object(desktop_app, "_MAX_BILIBILI_AVATAR_FAILURES", 2):
            desktop_app._remember_bilibili_avatar_failure(failures, "one", 1.0)
            desktop_app._remember_bilibili_avatar_failure(failures, "two", 2.0)
            desktop_app._remember_bilibili_avatar_failure(failures, "one", 3.0)
            desktop_app._remember_bilibili_avatar_failure(failures, "three", 4.0)

        self.assertEqual(list(failures), ["one", "three"])
        self.assertEqual(failures["one"], 3.0)

    def test_thanked_message_ids_retain_only_the_newest_entries(self):
        ids = desktop_app.OrderedDict.fromkeys(["oldest", "middle", "newest"])
        with patch.object(desktop_app, "_MAX_DESKTOP_THANKED_IDS", 2):
            desktop_app._trim_desktop_thanked_ids(ids)

        self.assertEqual(list(ids), ["middle", "newest"])

    def test_gift_catalog_failures_retain_only_the_newest_rooms(self):
        failures = desktop_app.OrderedDict(
            [(("bilibili", "first"), 1.0), (("missevan", "second"), 2.0)]
        )
        with patch.object(desktop_app, "_MAX_GIFT_CATALOGS", 2):
            desktop_app._remember_desktop_gift_catalog_failure(
                failures, ("bilibili", "third"), 3.0
            )

        self.assertEqual(
            list(failures),
            [("missevan", "second"), ("bilibili", "third")],
        )

    @unittest.skipIf(desktop_app.QtWidgets is None, "PySide6 is not installed")
    def test_gift_catalog_requests_respect_the_pending_limit(self):
        window = SimpleNamespace(
            _gift_catalogs=desktop_app.OrderedDict(),
            _gift_catalog_pending={
                ("bilibili", str(index))
                for index in range(desktop_app._MAX_GIFT_CATALOGS)
            },
            _gift_catalog_failures=desktop_app.OrderedDict(),
            _bilibili_avatar_cache={},
            _bilibili_avatars_pending=set(),
            _bilibili_avatar_failures=desktop_app.OrderedDict(),
            _chat_image_cache=desktop_app.OrderedDict(),
            _chat_images_pending=set(),
            _run_task=Mock(),
        )

        desktop_app._DesktopWindow._queue_chat_images(window, [{
            "type": "gift",
            "platform": "bilibili",
            "gift_id": "1",
            "room_id": "new-room",
        }])

        window._run_task.assert_not_called()

    def test_transcription_display_retains_only_the_newest_segments(self):
        sessions = [
            {"display_segments": [{"id": index} for index in range(3)]},
            {"display_segments": [{"id": index} for index in range(3, 5)]},
        ]

        retained = desktop_app._trim_transcription_display_segments(
            sessions, limit=3
        )

        self.assertEqual([item["id"] for item in retained], [2, 3, 4])
        self.assertEqual(
            [item["id"] for item in sessions[0]["display_segments"]], [2]
        )

    @unittest.skipIf(desktop_app.QtWidgets is None, "PySide6 is not installed")
    def test_qt_metrics_include_parent_owned_bridges_not_in_pending_list(self):
        app = (
            desktop_app.QtWidgets.QApplication.instance()
            or desktop_app.QtWidgets.QApplication([])
        )
        window = desktop_app.QtWidgets.QWidget()
        bridge = desktop_app._TaskBridge(window)
        window._task_bridges = []
        try:
            metrics = _memory_collection_metrics(window)
            self.assertEqual(metrics["task_callbacks_pending"], 0)
            self.assertEqual(metrics["qt_task_bridges_alive"], 1)
            self.assertGreaterEqual(metrics["qt_widgets_total"], 1)
        finally:
            bridge.deleteLater()
            window.deleteLater()
            app.processEvents()

    @unittest.skipIf(desktop_app.QtWidgets is None, "PySide6 is not installed")
    def test_completed_tasks_delete_bridges_for_success_and_failure(self):
        app = (
            desktop_app.QtWidgets.QApplication.instance()
            or desktop_app.QtWidgets.QApplication([])
        )
        window = desktop_app.QtWidgets.QWidget()
        window._task_bridges = []
        window._executor = Mock()
        window._show_error = Mock()
        window._task_finished = lambda *args: (
            desktop_app._DesktopWindow._task_finished(window, *args)
        )
        callback = Mock()
        finished = Mock()
        try:
            for index in range(100):
                future = Future()
                if index % 2:
                    future.set_exception(ValueError("test failure"))
                else:
                    future.set_result(b"test audio")
                window._executor.submit.return_value = future
                desktop_app._DesktopWindow._run_task(
                    window, lambda: None, callback, on_finished=finished
                )
            app.processEvents()
            desktop_app.QtCore.QCoreApplication.sendPostedEvents(
                None, desktop_app.QtCore.QEvent.Type.DeferredDelete
            )
            self.assertEqual(window._task_bridges, [])
            self.assertEqual(window.findChildren(desktop_app._TaskBridge), [])
            self.assertEqual(callback.call_count, 50)
            self.assertEqual(window._show_error.call_count, 50)
            self.assertEqual(finished.call_count, 100)
        finally:
            window.deleteLater()
            app.processEvents()

    @unittest.skipIf(desktop_app.QtWidgets is None, "PySide6 is not installed")
    def test_bridge_is_deleted_even_if_callback_raises(self):
        app = (
            desktop_app.QtWidgets.QApplication.instance()
            or desktop_app.QtWidgets.QApplication([])
        )
        window = desktop_app.QtWidgets.QWidget()
        bridge = desktop_app._TaskBridge(window)
        window._task_bridges = [bridge]
        try:
            with self.assertRaisesRegex(ValueError, "callback failed"):
                desktop_app._DesktopWindow._task_finished(
                    window, bridge, None, None,
                    Mock(side_effect=ValueError("callback failed")),
                )
            desktop_app.QtCore.QCoreApplication.sendPostedEvents(
                None, desktop_app.QtCore.QEvent.Type.DeferredDelete
            )
            self.assertEqual(window._task_bridges, [])
            self.assertEqual(window.findChildren(desktop_app._TaskBridge), [])
        finally:
            window.deleteLater()
            app.processEvents()

    def test_process_metrics_include_children_and_report_unreadable_child(self):
        class Process:
            def memory_info(self):
                return SimpleNamespace(rss=100)

            def children(self, recursive=True):
                return [ReadableChild(), UnreadableChild()]

            def num_threads(self):
                return 4

        class ReadableChild:
            def memory_info(self):
                return SimpleNamespace(rss=50)

        class UnreadableChild:
            def memory_info(self):
                raise _FakePsutil.Error("process exited")

        metrics = _memory_process_metrics(Process(), _FakePsutil)

        self.assertEqual(metrics["process_tree_rss_bytes"], 150)
        self.assertEqual(metrics["child_process_count"], 2)
        self.assertEqual(metrics["unreadable_child_processes"], 1)
        self.assertEqual(metrics["thread_count"], 4)


if __name__ == "__main__":
    unittest.main()
