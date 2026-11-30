import unittest
from concurrent.futures import Future
from types import SimpleNamespace
from unittest.mock import Mock, patch

from src import translate


class TranslationProviderTests(unittest.TestCase):
    def setUp(self):
        with translate._lock:
            translate._index_retry_until = 0.0

    def tearDown(self):
        with translate._lock:
            translate._index_retry_until = 0.0

    def test_google_provider_remains_default_compatible(self):
        response = Mock()
        response.json.return_value = [["你好", "en"]]
        with (
            patch.object(translate, "TRANSLATION_PROVIDER", "index"),
            patch.object(translate, "INDEX_TRANSLATE_API_BASE", ""),
            patch.object(translate._session, "get", return_value=response) as get,
        ):
            result = translate.translate_batch(["hello"], "zh-CN")

        self.assertEqual(result, [("你好", "en")])
        get.assert_called_once()
        response.raise_for_status.assert_called_once_with()

    def test_openai_compatible_provider_is_selected_without_cloud_fallback(self):
        with (
            patch.object(translate, "TRANSLATION_PROVIDER", "openai_compatible"),
            patch.object(
                translate.openai_compatible_translate,
                "translate_batch",
                return_value=[("你好", "")],
            ) as provider,
            patch.object(translate._session, "get") as google,
            patch.object(translate._session, "post") as index,
        ):
            result = translate.translate_batch(["hello"], "zh-CN")

        self.assertEqual(result, [("你好", "")])
        provider.assert_called_once()
        google.assert_not_called()
        index.assert_not_called()

    def test_openai_compatible_failure_does_not_send_text_to_google(self):
        with (
            patch.object(translate, "TRANSLATION_PROVIDER", "openai_compatible"),
            patch.object(
                translate.openai_compatible_translate,
                "translate_batch",
                side_effect=TimeoutError("local server unavailable"),
            ),
            patch.object(translate._session, "get") as google,
        ):
            with self.assertRaisesRegex(TimeoutError, "local server unavailable"):
                translate.translate_batch(["private chat"], "en")

        google.assert_not_called()

    def test_index_translate_is_tried_before_fallback(self):
        response = Mock()
        response.json.return_value = {
            "choices": [{"message": {"content": '["翻译结果", "第二条"]'}}],
        }
        with (
            patch.object(translate, "TRANSLATION_PROVIDER", "index"),
            patch.object(translate, "INDEX_TRANSLATE_API_BASE", "https://index.example/v1"),
            patch.object(translate, "INDEX_TRANSLATE_MODEL", "TestModel"),
            patch.object(translate._session, "post", return_value=response) as post,
            patch.object(translate._session, "get") as get,
        ):
            result = translate.translate_batch(["first", "second"], "zh-CN")

        self.assertEqual(result, [("翻译结果", ""), ("第二条", "")])
        post.assert_called_once()
        self.assertEqual(post.call_args.args[0], "https://index.example/v1/chat/completions")
        self.assertEqual(post.call_args.kwargs["json"]["model"], "TestModel")
        self.assertEqual(post.call_args.kwargs["timeout"], translate._INDEX_TIMEOUT)
        get.assert_not_called()

    def test_index_failure_falls_back_to_google(self):
        import requests

        response = Mock()
        response.json.return_value = [["翻译结果", "en"]]
        with (
            patch.object(translate, "TRANSLATION_PROVIDER", "index"),
            patch.object(translate, "INDEX_TRANSLATE_API_BASE", "https://index.example/v1"),
            patch.object(translate._session, "post", side_effect=requests.Timeout("slow")) as post,
            patch.object(translate._session, "get", return_value=response) as get,
        ):
            result = translate.translate_batch(["hello"], "zh-CN")
            again = translate.translate_batch(["another"], "zh-CN")

        self.assertEqual(result, [("翻译结果", "en")])
        self.assertEqual(again, [("翻译结果", "en")])
        post.assert_called_once()
        self.assertEqual(get.call_count, 2)

    def test_pending_translation_requests_are_bounded(self):
        with translate._lock:
            previous = (
                translate._cache.copy(),
                translate._failed.copy(),
                translate._pending.copy(),
            )
            translate._cache.clear()
            translate._failed.clear()
            translate._pending.clear()
        try:
            with patch.object(translate, "_MAX_PENDING", 2), \
                    patch.object(translate._pool, "submit") as submit:
                translate.prefetch(
                    ["pending-bound-one", "pending-bound-two", "pending-bound-three"],
                    "en",
                )

            self.assertEqual(
                translate._pending,
                {("pending-bound-one", "en"), ("pending-bound-two", "en")},
            )
            submit.assert_called_once()
        finally:
            with translate._lock:
                translate._cache.clear()
                translate._cache.update(previous[0])
                translate._failed.clear()
                translate._failed.update(previous[1])
                translate._pending.clear()
                translate._pending.update(previous[2])

    def test_failed_translation_records_are_bounded(self):
        keys = [
            ("failed-bound-one", "en"),
            ("failed-bound-two", "en"),
            ("failed-bound-three", "en"),
        ]
        with translate._lock:
            previous_failed = translate._failed.copy()
            previous_pending = translate._pending.copy()
            translate._failed.clear()
            translate._pending.clear()
            translate._pending.update(keys)
        try:
            with patch.object(translate, "_MAX_FAILED", 2), \
                    patch.object(
                        translate, "translate_batch",
                        side_effect=RuntimeError("test failure"),
                    ), \
                    self.assertLogs("src.translate", level="ERROR"):
                translate._worker(keys)

            self.assertEqual(list(translate._failed), keys[-2:])
            self.assertFalse(any(key in translate._pending for key in keys))
        finally:
            with translate._lock:
                translate._failed.clear()
                translate._failed.update(previous_failed)
                translate._pending.clear()
                translate._pending.update(previous_pending)

    def test_client_pending_translation_requests_are_bounded(self):
        client = translate.TranslationClient(
            SimpleNamespace(provider="google"), Mock()
        )
        with patch.object(translate, "_MAX_PENDING", 2), \
                patch.object(translate._pool, "submit", return_value=Future()) as submit:
            client.prefetch(
                ["client-pending-one", "client-pending-two", "client-pending-three"],
                "en",
            )

        self.assertEqual(
            list(client._pending),
            [
                ("client-pending-one", "en"),
                ("client-pending-two", "en"),
            ],
        )
        self.assertEqual(submit.call_count, 2)

    def test_client_failed_translation_records_are_bounded(self):
        on_error = Mock()
        client = translate.TranslationClient(
            SimpleNamespace(provider="google"), on_error
        )
        keys = [
            ("client-failed-one", "en"),
            ("client-failed-two", "en"),
            ("client-failed-three", "en"),
        ]
        with patch.object(translate, "_MAX_FAILED", 2), \
                patch.object(
                    client, "translate", side_effect=ValueError("test failure")
                ):
            for key in keys:
                client._worker(key)

        self.assertEqual(list(client._failed), keys[-2:])
        self.assertEqual(on_error.call_count, len(keys))


if __name__ == "__main__":
    unittest.main()
