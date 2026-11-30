import asyncio
import base64
import json
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

from src import bilibili as bili
from src.bilibili import (
    DanmakuListener,
    _bili_online_count,
    _decode_interact_word_v2,
    _decode_send_gift_v2,
)


class BilibiliSendTests(unittest.TestCase):
    def test_metadata_cache_evicts_oldest_entry(self):
        cache = bili.OrderedDict()
        with patch.object(bili, "_MAX_METADATA_CACHE_ENTRIES", 2):
            bili._remember_metadata(cache, "first", 1)
            bili._remember_metadata(cache, "second", 2)
            bili._remember_metadata(cache, "first", 3)
            bili._remember_metadata(cache, "third", 4)

        self.assertEqual(list(cache.items()), [("first", 3), ("third", 4)])

    def test_reply_target_is_included_in_danmaku_text(self):
        for extra in ({"reply_mid": 42, "reply_uname": "观众"},
                      json.dumps({"reply_mid": 42, "reply_uname": "观众"})):
            meta = [0] * 15 + [{"extra": extra}]
            with self.subTest(extra=extra):
                self.assertEqual(bili._danmaku_text("你好", meta), "@观众 你好")
                for text in ("@观众 你好", "@观众：你好", "@观众"):
                    self.assertEqual(bili._danmaku_text(text, meta), text)
                self.assertEqual(bili._danmaku_text("@观众2 你好", meta), "@观众 @观众2 你好")

    def test_plain_danmaku_and_missing_reply_metadata_are_preserved(self):
        for meta in ([], [0] * 16, [0] * 15 + [{"extra": "{}"}],
                     [0] * 15 + [{"extra": {"reply_uname": ""}}],
                     [0] * 15 + [{"extra": {"reply_uname": None}}]):
            with self.subTest(meta=meta):
                self.assertEqual(bili._danmaku_text("hello @someone", meta), "hello @someone")

    @unittest.skipUnless(
        sys.platform == "win32" and sys.version_info >= (3, 12),
        "Windows loop_factory support requires Python 3.12+",
    )
    def test_windows_owned_loop_uses_selector_without_changing_caller_loop(self):
        async def caller():
            caller_loop = asyncio.get_running_loop()
            caller_type = type(caller_loop)

            async def request():
                loop = asyncio.get_running_loop()
                self.assertIsInstance(loop, asyncio.SelectorEventLoop)
                self.assertIsNot(loop, caller_loop)
                return loop

            owned_loop = bili._run(request())
            self.assertTrue(owned_loop.is_closed())
            self.assertIs(asyncio.get_running_loop(), caller_loop)
            self.assertIs(type(caller_loop), caller_type)
            self.assertFalse(caller_loop.is_closed())

        asyncio.run(caller())

    def test_owned_loop_preserves_connection_reset_errors(self):
        async def request():
            raise ConnectionResetError(10054, "Connection reset by peer")

        with self.assertRaisesRegex(ConnectionResetError, "Connection reset by peer"):
            bili._run_owned_loop(request())

    def test_owned_loop_supports_http_websocket_and_peer_reset_cleanup(self):
        import aiohttp
        from aiohttp import web

        loop_errors = []

        async def request():
            loop = asyncio.get_running_loop()
            loop.set_exception_handler(lambda _loop, context: loop_errors.append(context))

            async def handler(request):
                if request.path == "/reset":
                    request.transport.abort()
                    return web.Response()
                if request.path == "/ws":
                    ws = web.WebSocketResponse()
                    await ws.prepare(request)
                    await ws.send_str("connected")
                    await ws.close()
                    return ws
                return web.Response(text="ok")

            app = web.Application()
            app.router.add_get("/{path:.*}", handler)
            runner = web.AppRunner(app)
            await runner.setup()
            try:
                # Bind to loopback only; no platform or third-party calls.
                async with await loop.create_server(
                    runner.server, "127.0.0.1", 0
                ) as server:
                    port = server.sockets[0].getsockname()[1]
                    origin = f"http://127.0.0.1:{port}"
                    async with aiohttp.ClientSession() as session:
                        async with session.get(origin) as response:
                            self.assertEqual(await response.text(), "ok")
                        async with session.ws_connect(origin + "/ws") as ws:
                            self.assertEqual((await ws.receive()).data, "connected")
                        with self.assertRaises(aiohttp.ServerDisconnectedError):
                            await session.get(origin + "/reset")
            finally:
                await runner.cleanup()
            await asyncio.sleep(0)
            return loop

        loop = bili._run_owned_loop(request())
        self.assertTrue(loop.is_closed())
        self.assertEqual(loop_errors, [])

    def test_owned_loop_cleans_up_clients_when_request_is_cancelled(self):
        from bilibili_api.utils import network

        client = SimpleNamespace(close=AsyncMock())
        pools = {"test": {}}
        settings = {"test": {}}

        async def request():
            loop = asyncio.get_running_loop()
            pools["test"][loop] = client
            settings["test"][loop] = {}
            raise asyncio.CancelledError()

        with patch.object(network, "session_pool", pools), \
                patch.object(network, "lazy_settings", settings):
            with self.assertRaises(asyncio.CancelledError):
                bili._run_owned_loop(request())
        self.assertEqual(pools["test"], {})
        self.assertEqual(settings["test"], {})
        client.close.assert_awaited_once()

    def test_owned_loops_close_and_remove_cached_clients(self):
        from bilibili_api.utils import network

        clients = []
        pools = {"test": {}}
        settings = {"test": {}}

        async def request():
            loop = asyncio.get_running_loop()
            client = SimpleNamespace(close=AsyncMock())
            clients.append(client)
            pools["test"][loop] = client
            settings["test"][loop] = {"timeout": 5}
            return "result"

        with patch.object(network, "session_pool", pools), \
                patch.object(network, "lazy_settings", settings):
            for _ in range(10):
                self.assertEqual(bili._run_owned_loop(request()), "result")
                self.assertEqual(pools["test"], {})
                self.assertEqual(settings["test"], {})
        for client in clients:
            client.close.assert_awaited_once()

    def test_owned_loop_cleans_up_when_request_raises(self):
        from bilibili_api.utils import network

        client = SimpleNamespace(close=AsyncMock())
        pools = {"test": {}}
        settings = {"test": {}}

        async def request():
            loop = asyncio.get_running_loop()
            pools["test"][loop] = client
            settings["test"][loop] = {}
            raise ValueError("request failed")

        with patch.object(network, "session_pool", pools), \
                patch.object(network, "lazy_settings", settings):
            with self.assertRaisesRegex(ValueError, "request failed"):
                bili._run_owned_loop(request())
        self.assertEqual(pools["test"], {})
        self.assertEqual(settings["test"], {})
        client.close.assert_awaited_once()

    def test_run_does_not_retry_coroutine_runtime_errors(self):
        async def request():
            raise RuntimeError("request failed")

        with self.assertRaisesRegex(RuntimeError, "request failed"):
            bili._run(request())

    def test_run_from_running_loop_uses_separate_loop(self):
        async def caller():
            caller_loop = asyncio.get_running_loop()

            async def request():
                self.assertIsNot(asyncio.get_running_loop(), caller_loop)
                return "result"

            self.assertEqual(bili._run(request()), "result")
            self.assertFalse(caller_loop.is_closed())

        asyncio.run(caller())

    def test_owned_loop_closes_other_clients_when_one_close_fails(self):
        from bilibili_api.utils import network

        first = SimpleNamespace(close=AsyncMock(side_effect=OSError("close failed")))
        second = SimpleNamespace(close=AsyncMock())
        pools = {"first": {}, "second": {}}
        settings = {"first": {}, "second": {}}

        async def request():
            loop = asyncio.get_running_loop()
            pools["first"][loop] = first
            pools["second"][loop] = second

        with patch.object(network, "session_pool", pools), \
                patch.object(network, "lazy_settings", settings):
            with self.assertRaisesRegex(OSError, "close failed"):
                bili._run_owned_loop(request())
        self.assertTrue(all(not pool for pool in pools.values()))
        first.close.assert_awaited_once()
        second.close.assert_awaited_once()

    def test_get_user_avatar_normalizes_trusted_profile_face(self):
        profile = {"face": "http://i0.hdslb.com/bfs/face/avatar.png"}
        api_user = Mock()
        api_user.get_user_info.return_value = "profile coroutine"
        with patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(
                    bili, "user", SimpleNamespace(User=Mock(return_value=api_user)), create=True
                ) as api_module, \
                patch.object(bili, "_credential", return_value="credential") as credential, \
                patch.object(bili, "_run", return_value=profile) as run:
            avatar = bili.get_user_avatar("42")

        self.assertEqual(
            avatar, "https://i0.hdslb.com/bfs/face/avatar.png"
        )
        api_module.User.assert_called_once_with(uid=42, credential="credential")
        credential.assert_called_once_with()
        run.assert_called_once_with("profile coroutine")

    def test_get_user_avatar_rejects_invalid_uid_and_untrusted_face(self):
        with patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(bili, "user", SimpleNamespace(User=Mock()), create=True) as api_module, \
                patch.object(bili, "_credential", return_value="credential"), \
                patch.object(
                    bili, "_run", return_value={"face": "https://example.com/avatar.png"}
                ), patch("src.bilibili.requests.get") as get:
            response = Mock()
            response.json.return_value = {"data": {"face": "https://example.com/avatar.png"}}
            get.return_value = response
            self.assertEqual(bili.get_user_avatar("not-a-uid"), "")
            self.assertEqual(bili.get_user_avatar("42"), "")

        api_module.User.assert_called_once()

    def test_get_user_avatar_falls_back_to_public_profile_api(self):
        response = Mock()
        response.json.return_value = {
            "code": 0,
            "data": {"face": "http://i0.hdslb.com/bfs/face/avatar.png"},
        }
        with patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(bili, "user", SimpleNamespace(User=Mock()), create=True), \
                patch.object(bili, "_credential", return_value="credential"), \
                patch.object(bili, "_run", side_effect=RuntimeError("profile lookup failed")), \
                patch("src.bilibili.requests.get", return_value=response) as get, \
                patch.object(bili.log, "warning"):
            avatar = bili.get_user_avatar("42")

        self.assertEqual(avatar, "https://i0.hdslb.com/bfs/face/avatar.png")
        self.assertEqual(get.call_args.kwargs["params"], {"mid": 42})

    def test_get_user_avatar_risk_control_pauses_all_lookups_without_traceback(self):
        risk = RuntimeError("risk control")
        risk.code = -352
        with patch.object(bili, "_avatar_risk_until", 0.0), \
                patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(bili, "user", SimpleNamespace(User=Mock()), create=True) as api_module, \
                patch.object(bili, "_credential", return_value="credential"), \
                patch.object(bili, "_run", side_effect=risk), \
                patch("src.bilibili.requests.get") as get, \
                patch.object(bili.log, "warning") as warning:
            self.assertEqual(bili.get_user_avatar("42"), "")
            self.assertEqual(bili.get_user_avatar("43"), "")

        api_module.User.assert_called_once()
        get.assert_not_called()
        warning.assert_called_once()
        self.assertNotIn("exc_info", warning.call_args.kwargs)

    def test_missing_avatar_profile_does_not_retry_or_pause_other_users(self):
        missing = RuntimeError("user not found")
        missing.code = -404
        with patch.object(bili, "_avatar_risk_until", 0.0), \
                patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(bili, "user", SimpleNamespace(User=Mock()), create=True), \
                patch.object(bili, "_credential", return_value="credential"), \
                patch.object(bili, "_run", side_effect=[
                    missing, {"face": "https://i0.hdslb.com/bfs/face/avatar.png"},
                ]), patch("src.bilibili.requests.get") as get, \
                patch.object(bili.log, "warning") as warning:
            self.assertEqual(bili.get_user_avatar("42"), "")
            self.assertEqual(bili.get_user_avatar("43"),
                             "https://i0.hdslb.com/bfs/face/avatar.png")
        get.assert_not_called()
        warning.assert_called_once()
        self.assertIn("-404", warning.call_args.args[0])
        self.assertNotIn("exc_info", warning.call_args.kwargs)

    def test_public_avatar_profile_not_found_is_reported_without_traceback(self):
        response = Mock(status_code=200)
        response.json.return_value = {"code": -404, "message": "not found"}
        with patch.object(bili, "_avatar_risk_until", 0.0), \
                patch.object(bili, "BILIBILI_LIB_OK", False), \
                patch("src.bilibili.requests.get", return_value=response), \
                patch.object(bili.log, "warning") as warning:
            self.assertEqual(bili.get_user_avatar("42"), "")
            self.assertFalse(bili._avatar_risk_active())
        warning.assert_called_once()
        self.assertIn("-404", warning.call_args.args[0])
        self.assertNotIn("exc_info", warning.call_args.kwargs)

    def test_get_user_avatar_profile_api_risk_code_pauses_lookups(self):
        response = Mock(status_code=200)
        response.json.return_value = {"code": -352, "data": {"v_voucher": "voucher"}}
        with patch.object(bili, "_avatar_risk_until", 0.0), \
                patch.object(bili, "BILIBILI_LIB_OK", False), \
                patch("src.bilibili.requests.get", return_value=response) as get, \
                patch.object(bili.log, "warning") as warning:
            self.assertEqual(bili.get_user_avatar("42"), "")
            self.assertEqual(bili.get_user_avatar("43"), "")

        get.assert_called_once()
        warning.assert_called_once()

    def test_get_user_avatar_reports_missing_api_library(self):
        response = Mock()
        response.json.return_value = {"data": {}}
        with patch.object(bili, "BILIBILI_LIB_OK", False), \
                patch.object(bili, "user", SimpleNamespace(User=Mock()), create=True) as api_module, \
                patch("src.bilibili.requests.get", return_value=response):
            self.assertEqual(bili.get_user_avatar("42"), "")

        api_module.User.assert_not_called()

    def test_waits_between_consecutive_sends_for_same_user_and_room(self):
        with patch.object(bili, "_cookie_values", return_value=("session", "", "", "42")), \
                patch.object(bili.time, "monotonic", side_effect=[10.0, 10.0]), \
                patch.object(bili.time, "sleep") as sleep, \
                patch.dict(bili._bili_next_send_at, {}, clear=True):
            first_key = bili._wait_for_bili_send_slot("123")
            second_key = bili._wait_for_bili_send_slot("123")

        self.assertEqual(first_key, second_key)
        sleep.assert_called_once_with(bili._BILI_SEND_INTERVAL)

    def test_send_reservation_prunes_expired_keys_but_keeps_active_cooldowns(self):
        key = ("42", "123")
        with patch.object(bili, "_cookie_values", return_value=("session", "", "", "42")), \
                patch.object(bili.time, "monotonic", return_value=10.0), \
                patch.object(bili.time, "sleep") as sleep, \
                patch.dict(
                    bili._bili_next_send_at,
                    {("old-user", "old-room"): 1.0, key: 15.0},
                    clear=True,
                ):
            result = bili._wait_for_bili_send_slot("123")
            remaining = dict(bili._bili_next_send_at)

        self.assertEqual(result, key)
        self.assertNotIn(("old-user", "old-room"), remaining)
        self.assertEqual(remaining[key], 15.0 + bili._BILI_SEND_INTERVAL)
        sleep.assert_called_once_with(5.0)

    def test_rate_limit_error_is_short_and_starts_cooldown(self):
        class RateLimitError(Exception):
            code = 10031
            msg = "您发送弹幕的频率过快"

            def __str__(self):
                return "10031 with a large response payload"

        key = ("42", "123")
        with patch.object(bili.time, "monotonic", return_value=20.0), \
                patch.dict(bili._bili_next_send_at, {key: 20.0}, clear=True):
            message = bili._bili_send_error(RateLimitError(), key)
            cooldown_until = bili._bili_next_send_at[key]

        self.assertEqual(
            message,
            "Bilibili is limiting message frequency. Wait a few seconds and try again.",
        )
        self.assertEqual(cooldown_until, 20.0 + bili._BILI_RATE_LIMIT_COOLDOWN)

    def test_send_danmaku_returns_the_api_error(self):
        class RateLimitError(Exception):
            code = 10031
            msg = "您发送弹幕的频率过快"

        room = Mock()
        with patch.object(bili, "BILIBILI_LIB_OK", True), \
                patch.object(bili, "live", SimpleNamespace(
                    LiveRoom=Mock(return_value=room), Danmaku=Mock()
                )), \
                patch.object(bili, "_credential"), \
                patch.object(bili, "_wait_for_bili_send_slot", return_value=("42", "123")), \
                patch.object(bili, "_run", side_effect=RateLimitError()), \
                patch.object(bili, "_record_bili_rate_limit") as record_cooldown:
            result = bili.send_danmaku("123", "hello")

        self.assertEqual(result, (
            False,
            "Bilibili is limiting message frequency. Wait a few seconds and try again.",
        ))
        record_cooldown.assert_called_once_with(("42", "123"))


class BilibiliRoomInfoTests(unittest.TestCase):
    @patch("src.bilibili.requests.get")
    def test_guard_count_uses_public_guard_tab_api(self, get):
        response = Mock()
        response.json.return_value = {
            "code": 0,
            "data": {"info": {"num": 205}},
        }
        get.return_value = response

        self.assertEqual(bili._get_guard_count("123", 456), 205)
        self.assertEqual(
            get.call_args.kwargs["params"],
            {"roomid": "123", "ruid": 456, "page": 1, "page_size": 1},
        )

    def test_online_rank_event_contains_current_room_audience(self):
        self.assertEqual(
            _bili_online_count({
                "data": {"data": {"online_count": "3395"}},
            }),
            3395,
        )
        self.assertIsNone(_bili_online_count({"data": {"data": {}}}))

    def test_room_info_falls_back_to_user_cover(self):
        from src import bilibili as bili

        room = Mock()
        room.get_room_play_info.return_value = object()
        room.get_room_info.return_value = object()
        with patch.object(bili, "BILIBILI_LIB_OK", True), \
             patch.object(bili, "live", SimpleNamespace(LiveRoom=Mock(return_value=room))), \
             patch.object(bili, "_credential"), \
             patch.object(bili, "_run", side_effect=[
                 {"live_status": 1},
                 {"room_info": {"title": "Room", "cover": None,
                                "user_cover": "https://i0.hdslb.com/bfs/live/cover.jpg"}},
             ]):
            info = bili.get_room_info("123")

        self.assertEqual(info["cover"], "https://i0.hdslb.com/bfs/live/cover.jpg")


def _varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def _field(number: int, value) -> bytes:
    if isinstance(value, int):
        return _varint(number << 3) + _varint(value)
    if isinstance(value, str):
        value = value.encode()
    return _varint(number << 3 | 2) + _varint(len(value)) + value


class BilibiliGiftTests(unittest.TestCase):
    def test_normalizes_send_gift_packet(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer",
            "uid": 42,
            "face": "https://example.com/avatar.jpg",
            "giftName": "花",
            "num": 2,
            "coin_type": "gold",
            "total_coin": 2000,
        })

        self.assertEqual(message["type"], "gift")
        self.assertEqual(message["text"], "🎁 花 ×2 (¥2)")
        self.assertEqual(message["gift_count"], 2)
        self.assertEqual(message["author"], "viewer")
        self.assertFalse(message["free"])

    def test_normalizes_combo_send_packet(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer",
            "uid": 42,
            "gift_name": "辣条",
            "combo_num": 5,
            "gift_type": 1,
            "combo_total_coin": 5000,
        }, combo=True)

        self.assertEqual(message["type"], "gift")
        self.assertEqual(message["text"], "🎁 辣条 ×5 (¥5)")
        self.assertEqual(message["gift_count"], 5)
        self.assertFalse(message["free"])

    def test_combo_send_treating_gift_is_paid_without_coin_type(self):
        message = DanmakuListener._gift_message({
            "action": "投喂",
            "uname": "viewer",
            "uid": 42,
            "gift_name": "牛哇牛哇",
            "gift_num": 0,
            "combo_num": 2,
            "combo_total_coin": 200,
        }, combo=True)

        self.assertEqual(message["text"], "🎁 牛哇牛哇 ×2 (¥0.2)")
        self.assertFalse(message["free"])

    def test_discounted_combo_uses_total_combo_quantity_for_list_price(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer", "gift_name": "Flower", "num": 1, "combo_num": 5,
            "coin_type": "gold", "combo_total_coin": 4000, "price": 1000,
            "discount_price": 800,
        }, combo=True)
        self.assertEqual(message["text"], "🎁 Flower ×5 (¥4, list ¥5)")
        self.assertEqual(message["value"], 4)
        fallback = DanmakuListener._gift_message({
            "gift_name": "Flower", "combo_num": 5, "coin_type": "gold",
            "price": 1000, "discount_price": 800,
        }, combo=True)
        self.assertEqual(fallback["text"], "🎁 Flower ×5 (¥4, list ¥5)")

    def test_discounted_v2_gift_keeps_paid_and_list_prices(self):
        item = b"".join([
            _field(1, 123), _field(2, "Flower"), _field(3, 2),
            _field(5, 1000), _field(7, 1600), _field(8, "gold"),
        ])
        pb = b"".join([_field(1, 42), _field(2, "viewer"), _field(10, item)])
        message = DanmakuListener._gift_message(
            _decode_send_gift_v2(base64.b64encode(pb).decode())[0]
        )
        self.assertEqual(message["text"], "🎁 Flower ×2 (¥1.6, list ¥2)")
        self.assertEqual(message["value"], 1.6)

    def test_silver_coin_gift_is_not_marked_paid(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer",
            "giftName": "小心心",
            "num": 1,
            "coin_type": "silver",
        })

        self.assertTrue(message["free"])

    def test_discounted_gift_shows_paid_and_list_price(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer",
            "giftName": "小花花",
            "num": 2,
            "coin_type": "gold",
            "price": 1000,
            "discount_price": 800,
            "total_coin": 1600,
        })

        self.assertEqual(message["text"], "🎁 小花花 ×2 (¥1.6, list ¥2)")
        self.assertEqual((message["currency"], message["value"]), ("¥", 1.6))

    def test_blind_gift_shows_box_price_and_value(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer",
            "giftName": "浪漫城堡",
            "num": 1,
            "coin_type": "gold",
            "price": 22330000,
            "total_coin": 15000,
            "blind_gift": {"original_gift_name": "心动盲盒", "original_gift_price": 15000},
        })

        self.assertEqual(message["text"], "🎁 浪漫城堡 ×1 (¥15 via 心动盲盒, worth ¥22330)")

    def test_guard_toast_corrects_list_price_to_paid_price(self):
        listener = DanmakuListener.__new__(DanmakuListener)
        listener.messages = []
        listener._record_guard({"uid": 7, "username": "fan", "guard_level": 3, "num": 1,
                                "price": 198000, "gift_name": "舰长"}, paid=False)
        listener._record_guard({"uid": 7, "username": "fan", "guard_level": 3, "num": 1,
                                "price": 138000, "role_name": "舰长", "unit": "月"}, paid=True)

        self.assertEqual(len(listener.messages), 1)
        self.assertEqual(listener.messages[0]["text"], "🎁 舰长 ×1月 (¥138, list ¥198)")
        self.assertEqual(listener.messages[0]["value"], 138.0)

    def test_guard_toast_alone_is_recorded(self):
        listener = DanmakuListener.__new__(DanmakuListener)
        listener.messages = []
        listener._record_guard({"uid": 7, "username": "fan", "guard_level": 3, "num": 1,
                                "price": 198000, "role_name": "舰长", "unit": "月"}, paid=True)

        self.assertEqual(listener.messages[0]["text"], "🎁 舰长 ×1月 (¥198)")

    def test_red_pocket_purchase_draw_and_winners(self):
        listener = DanmakuListener.__new__(DanmakuListener)
        listener.messages = []
        listener._red_pocket("new", {"lot_id": 5, "uid": 7, "uname": "boss", "num": 1, "price": 20,
                                     "gift_name": "红包", "medal_info": {"guard_level": 3}})
        listener._red_pocket("gift", {"uid": 7, "uname": "boss", "giftId": 13000, "num": 1, "total_coin": 2000})
        listener._red_pocket("start", {"lot_id": 5, "sender_uid": 7, "sender_name": "boss", "total_price": 1600,
                                       "awards": [{"gift_name": "打call", "num": 2}, {"gift_name": "牛哇", "num": 3}]})
        listener._red_pocket("winners", {"lot_id": 5, "winner_info": [[1, "a", 0, 31212], [2, "b", 0, 31214]],
                                         "awards": {"31212": {"award_name": "打call"}, "31214": {"award_name": "牛哇"}}})

        self.assertEqual(len(listener.messages), 2)
        bought, winners = listener.messages
        self.assertEqual(bought["text"], "🧧 红包 ×1 (¥2) · 内含 打call×2 牛哇×3")
        self.assertEqual(bought["value"], 2.0)
        self.assertNotIn("value", winners)
        self.assertFalse(bought["free"])
        self.assertEqual(bought["membership"], "舰长")
        self.assertEqual(winners["author"], "boss")
        self.assertEqual(winners["text"], "🧧 红包开奖 · 2人抢到: a(打call)、b(牛哇)")
        self.assertTrue(winners["free"])

    def test_red_pocket_start_alone_uses_draw_value(self):
        listener = DanmakuListener.__new__(DanmakuListener)
        listener.messages = []
        listener._red_pocket("start", {"lot_id": 9, "sender_uid": 7, "sender_name": "boss", "total_price": 1600,
                                       "awards": []})

        self.assertEqual(listener.messages[0]["text"], "🧧 红包 ×1 (¥2)")

    def test_send_gift_v2_protobuf_batch(self):
        item = b"".join([
            _field(1, 31039), _field(2, "牛哇牛哇"), _field(3, 20), _field(4, 0),
            _field(5, 100), _field(7, 2000), _field(8, "gold"), _field(9, "tid-1"),
            _field(18, "投喂"),
        ])
        pb = b"".join([_field(1, 42), _field(2, "viewer"), _field(3, "https://x/face.jpg"),
                       _field(10, item)])

        gifts = _decode_send_gift_v2(base64.b64encode(pb).decode())

        self.assertEqual(len(gifts), 1)
        self.assertEqual(gifts[0]["uname"], "viewer")
        self.assertEqual(gifts[0]["tid"], "tid-1")
        message = DanmakuListener._gift_message(gifts[0])
        self.assertEqual(message["text"], "🎁 牛哇牛哇 ×20 (¥2)")
        self.assertFalse(message["free"])

    def test_same_gift_from_v1_and_v2_is_deduplicated(self):
        listener = DanmakuListener.__new__(DanmakuListener)
        self.assertTrue(listener._new_gift({"tid": "abc"}))
        self.assertFalse(listener._new_gift({"tid": "abc"}))
        self.assertTrue(listener._new_gift({}))

    def test_invalid_protobuf_is_ignored(self):
        self.assertEqual(_decode_send_gift_v2("not base64!!"), [])
        self.assertEqual(_decode_interact_word_v2("not base64!!"), {})

    def test_interact_word_v2_entry_is_recorded_once(self):
        pb = b"".join([_field(1, 42), _field(2, "观众"), _field(5, 1), _field(7, 1760000000)])
        data = _decode_interact_word_v2(base64.b64encode(pb).decode())
        self.assertEqual(data, {"uid": 42, "uname": "观众", "msg_type": 1, "timestamp": 1760000000})

        listener = DanmakuListener.__new__(DanmakuListener)
        listener.messages = []
        listener._enter(data)
        listener._enter(dict(data))  # same entry again (e.g. V1 + V2)
        listener._enter({**data, "msg_type": 2})  # a follow, not an entry
        self.assertEqual([(m["type"], m["author"]) for m in listener.messages], [("enter", "观众")])

    def test_gift_from_guard_member_carries_membership(self):
        message = DanmakuListener._gift_message({
            "uname": "viewer", "giftName": "花", "num": 1, "coin_type": "gold",
            "total_coin": 1000, "guard_level": 3,
        })

        self.assertEqual(message["membership"], "舰长")
        self.assertTrue(message["membership_icon"].endswith("/icon-guard3.png"))

    def test_badge_url_allows_only_known_image_cdns(self):
        from src.emotes import safe_badge_url
        self.assertTrue(safe_badge_url("https://yt3.ggpht.com/x"))
        self.assertTrue(safe_badge_url("https://i0.hdslb.com/x.png"))
        self.assertTrue(safe_badge_url("https://lh3.googleusercontent.com/x"))
        self.assertEqual(safe_badge_url("http://yt3.ggpht.com/x"), "")
        self.assertEqual(safe_badge_url("https://evilggpht.com/x"), "")
        self.assertEqual(safe_badge_url("javascript:alert(1)"), "")
        self.assertEqual(safe_badge_url(None), "")

    def test_guard_name(self):
        from src.bilibili import _guard_name
        self.assertEqual([_guard_name(n) for n in (0, 1, 2, 3, None, "x")],
                         ["", "总督", "提督", "舰长", "", ""])


class MissEvanMembershipTests(unittest.TestCase):
    def test_paid_titles_become_membership(self):
        from src.missevan import _membership
        user = {"titles": [
            {"type": "level", "level": 30},
            {"type": "medal", "name": "粉丝牌", "level": 5},
            {"type": "noble", "name": "大咖", "level": 4},
            {"type": "super_fan"},
        ]}

        self.assertEqual(_membership(user), "大咖 · 超粉")
        self.assertEqual(_membership({}), "")


class BilibiliEmoticonTests(unittest.TestCase):
    def test_verification_errors_are_actionable_and_not_retried(self):
        for code in (-352, -412):
            with self.subTest(code=code):
                error = RuntimeError(f"Bilibili API error {code}")
                error.code = code
                with patch.object(bili, "BILIBILI_LIB_OK", True), \
                        patch.object(bili, "fetch_upower_emotes", return_value=([], "")), \
                        patch.object(bili, "has_login_credentials", return_value=True), \
                        patch.object(bili, "_credential"), \
                        patch.object(bili.live, "LiveRoom"), \
                        patch.object(bili, "_run", side_effect=error) as run, \
                        patch.object(bili.time, "sleep") as sleep:
                    packs, message = bili.get_emoticons("1764823434")

                self.assertEqual(packs, [])
                self.assertIn("CAPTCHA", message)
                self.assertIn("may", message)
                self.assertIn("browser", message)
                self.assertEqual(run.call_count, 1)
                sleep.assert_not_called()

    def test_other_api_errors_are_not_mislabeled_as_server_errors(self):
        for code in (-101, -500):
            with self.subTest(code=code):
                error = RuntimeError(f"Bilibili API error {code}")
                error.code = code
                with patch.object(bili, "BILIBILI_LIB_OK", True), \
                        patch.object(bili, "fetch_upower_emotes", return_value=([], "")), \
                        patch.object(bili, "has_login_credentials", return_value=True), \
                        patch.object(bili, "_credential"), \
                        patch.object(bili.live, "LiveRoom"), \
                        patch.object(bili, "_run", side_effect=error) as run, \
                        patch.object(bili.time, "sleep"):
                    _, message = bili.get_emoticons("1764823434")

                self.assertEqual(message, bili._EMOTE_SERVER_ERR if code == -500 else str(error))
                self.assertEqual(run.call_count, 2)

    def test_room_upower_pack_kept_when_another_streamers_is_listed(self):
        from unittest import mock
        from src import bilibili as b
        ours = [{"name": "充电表情", "type": "upower", "emotes": [
            {"name": "盯", "unique": "upower_[UPOWER_42_盯]", "url": "u", "locked": True, "hint": ""}]}]
        other = [{"name": "别人的充电表情", "type": 2, "emotes": [
            {"name": "x", "unique": "upower_[UPOWER_7_x]", "url": "u", "locked": False, "hint": ""}]}]
        if not b.BILIBILI_LIB_OK:
            self.skipTest("bilibili-api-python not installed")
        with mock.patch.object(b, "fetch_upower_emotes", return_value=(ours, "")), \
             mock.patch.object(b, "_room_owner", return_value=(42, "")), \
             mock.patch.object(b, "garb_packs_owned_by", return_value=set()), \
             mock.patch.object(b, "has_login_credentials", return_value=True), \
             mock.patch.object(b, "_credential"), mock.patch.object(b.live, "LiveRoom"), \
             mock.patch.object(b, "_run"), mock.patch.object(b, "parse_emoticons", return_value=other):
            packs, err = b.get_emoticons("1")
            self.assertEqual([p["name"] for p in packs], ["充电表情", "别人的充电表情"])
            with mock.patch.object(b, "parse_emoticons", return_value=other + ours):
                packs, _ = b.get_emoticons("1")
                self.assertEqual(len(packs), 2)  # already listed by Bilibili: not added twice

    def test_room_owner_packs_listed_first(self):
        from src.bilibili import rank_packs

        def pack(name, type_, unique="x"):
           return {"name": name, "type": type_, "emotes": [{"name": "e", "unique": unique, "url": "u"}]}
        packs = [pack("别人装扮", 5, "upower_[别人装扮_a]"), pack("通用表情", 1), pack("别人的充电", 5, "upower_[UPOWER_7_x]"),
                pack("Ya酱的装扮表情", 5, "upower_[Ya酱的装扮表情_b]"), pack("房间专属表情", 2),
                pack("夏日集", 5, "upower_[夏日集_c]"), pack("主播充电", 5, "upower_[UPOWER_42_y]")]
        ranked = rank_packs(packs, 42, "やーちゃん_Ya酱", {"夏日集"})
        self.assertEqual([p["name"] for p in ranked], ["主播充电", "房间专属表情", "Ya酱的装扮表情", "夏日集",
                                                      "通用表情", "别人装扮", "别人的充电"])
        self.assertEqual([p["owner"] for p in ranked], [True] * 4 + [False] * 3)

    def test_garb_owner_from_shop_fan_mid(self):
        from unittest import mock
        from src import bilibili as b
        resp = mock.Mock()
        resp.json.return_value = {"data": {"list": [
            {"name": "夏日集个性装扮", "properties": {"fan_mid": "42"}},
            {"name": "无关装扮", "properties": {"fan_mid": "7"}}]}}
        b._garb_owner_cache.clear()
        with mock.patch.object(b.requests, "get", return_value=resp):
            pk = {"name": "装扮表情", "type": 5, "emotes": [{"unique": "upower_[夏日集_好耶]"}]}
            self.assertEqual(b.garb_packs_owned_by(42, [pk]), {"夏日集"})
            self.assertEqual(b.garb_packs_owned_by(7, [pk]), set())
        b._garb_owner_cache.clear()

    def test_combined_garb_pack_split_per_garb(self):
        from src.bilibili import parse_emoticons

        def emo(u):
            return {"emoticon_unique": u, "emoji": u, "url": "https://i0.hdslb.com/bfs/emote/a.png", "perm": 1}
        resp = {"data": [{"pkg_name": "装扮表情", "pkg_type": 5,
                         "emoticons": [emo("upower_[甲_1]"), emo("upower_[乙_2]"), emo("upower_[甲_3]")]}]}
        packs = parse_emoticons(resp)
        self.assertEqual([(p["name"], len(p["emotes"])) for p in packs], [("甲", 2), ("乙", 1)])
        resp = {"data": [{"pkg_name": "装扮表情", "pkg_type": 5, "emoticons": [emo("upower_[请吃红小豆吧！_眨眼]")]},
                         {"pkg_name": "装扮表情", "pkg_type": 5, "emoticons": [emo("upower_[夏日集_好耶]")]}]}
        self.assertEqual([p["name"] for p in parse_emoticons(resp)], ["请吃红小豆吧！", "夏日集"])

    def test_garb_pack_labelled_with_up_name(self):
        from unittest import mock
        from src import bilibili as b
        packs = [{"name": "夏日集", "type": 5, "emotes": [{"unique": "upower_[夏日集_好耶]"}]},
                 {"name": "官方装扮", "type": 5, "emotes": [{"unique": "upower_[官方装扮_a]"}]},
                 {"name": "通用表情", "type": 1, "emotes": [{"unique": "official_1"}]}]
        with mock.patch.object(b, "_garb_owners", side_effect=lambda n: {42} if n == "夏日集" else set()), \
             mock.patch.object(b, "_up_name", return_value="Ya酱"):
            b.label_garb_packs(packs)
        self.assertEqual([p["name"] for p in packs], ["夏日集 · Ya酱", "官方装扮", "通用表情"])

    def test_upower_pack_prefers_unlocked_tier(self):
        from src.bilibili import parse_upower_emotes
        emojis = [{"id": 1, "name": "盯", "icon": "https://i0.hdslb.com/bfs/garb/a.png"},
                  {"id": 2, "name": "好耶", "icon": "https://i0.hdslb.com/bfs/garb/b.png"}]
        resp = {"data": {"privilege_rights": {
            "10": {"emote": {"locked": True, "emojis": emojis}},
            "100": {"emote": {"locked": False, "emojis": emojis}, "medal": {"locked": True}},
        }}}

        packs = parse_upower_emotes(resp, 42)

        self.assertEqual(len(packs), 1)
        self.assertEqual(packs[0]["name"], "充电表情")
        self.assertEqual([e["unique"] for e in packs[0]["emotes"]],
                         ["upower_[UPOWER_42_盯]", "upower_[UPOWER_42_好耶]"])
        self.assertFalse(packs[0]["emotes"][0]["locked"])
        self.assertEqual(parse_upower_emotes({"data": {"privilege_rights": {}}}, 42), [])

    def test_emoticon_packs_parsed_with_locks(self):
        from src.bilibili import parse_emoticons
        resp = {"data": [
            {"pkg_name": "房间专属表情", "pkg_type": 2, "emoticons": [
                {"emoji": "冲鸭", "emoticon_unique": "room_25760587_1", "url": "http://i0.hdslb.com/bfs/live/a.png",
                 "perm": 1},
                {"emoji": "贴贴", "emoticon_unique": "room_25760587_2", "url": "//i0.hdslb.com/bfs/live/b.png",
                 "perm": 0, "unlock_show_text": "粉丝勋章 5 级解锁"},
                {"emoji": "坏", "emoticon_unique": "x", "url": "https://evil.example/c.png", "perm": 1},
            ]},
            {"pkg_name": "空", "emoticons": []},
        ], "fans_brand": 1}

        packs = parse_emoticons(resp)

        self.assertEqual(len(packs), 1)
        self.assertEqual(packs[0]["name"], "房间专属表情")
        self.assertEqual(packs[0]["emotes"], [
            {"name": "冲鸭", "unique": "room_25760587_1", "url": "https://i0.hdslb.com/bfs/live/a.png",
             "locked": False, "hint": ""},
            {"name": "贴贴", "unique": "room_25760587_2", "url": "https://i0.hdslb.com/bfs/live/b.png",
             "locked": True, "hint": "粉丝勋章 5 级解锁"},
        ])
        self.assertEqual(parse_emoticons(None), [])


if __name__ == "__main__":
    unittest.main()
