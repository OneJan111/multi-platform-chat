import unittest
from unittest.mock import Mock, patch

from src.youtube_web import _parse_action


class YouTubeWebChatTests(unittest.TestCase):
    def test_video_state_cache_evicts_oldest_video(self):
        from src import youtube_web as w

        cache = w.OrderedDict()
        with patch.object(w, "_MAX_VIDEO_CACHES", 2):
            for video_id in ("first", "second", "third"):
                w._remember_video_entry(cache, video_id, video_id)

        self.assertEqual(list(cache), ["second", "third"])

    def test_send_uses_selected_channel_for_chat_page_and_message(self):
        from src import user_login, youtube_web as w

        session = Mock()
        session.get.return_value.text = (
            '"LOGGED_IN":true,'
            '"sendLiveChatMessageEndpoint":{"params":"selected-channel-params"}'
        )
        session.post.return_value.status_code = 200
        session.post.return_value.json.return_value = {}
        for page_id in ("brand-id", ""):
            logins = {"youtube": {"SAPISID": "cookie"}, "youtube_page_id": page_id}
            with self.subTest(page_id=page_id), user_login.using(logins), \
                 patch.object(w, "_auth_session", return_value=session), \
                 patch.object(w, "_remember_emojis"), \
                 patch.object(w, "channel_emojis", return_value=[]):
                self.assertEqual(w.send_message("abcdefghijk", "hello"), (True, ""))

                page_headers = session.get.call_args.kwargs["headers"]
                sent = session.post.call_args.kwargs
                self.assertEqual(page_headers.get("X-Goog-PageId", ""), page_id)
                self.assertEqual(sent["headers"], page_headers)
                if page_id:
                    self.assertEqual(sent["json"]["context"]["user"], {"onBehalfOfUser": page_id})
                else:
                    self.assertNotIn("user", sent["json"]["context"])
                self.assertEqual(sent["json"]["params"], "selected-channel-params")

    def test_auth_headers_use_selected_youtube_channel(self):
        from src import user_login, youtube_web as w

        with user_login.using({"youtube_page_id": "brand-id"}):
            headers = w._auth_headers({"SAPISID": "cookie"})

        self.assertEqual(headers["X-Goog-AuthUser"], "0")
        self.assertEqual(headers["X-Goog-PageId"], "brand-id")

    def test_verify_login_uses_default_google_authuser(self):
        from src import youtube_web as w

        response = Mock(status_code=200, text='{"accountName":{"simpleText":"Account"}}')
        session = Mock()
        session.post.return_value = response
        with patch.object(w, "_auth_session", return_value=session):
            result = w.verify_login({"SAPISID": "cookie"})

        self.assertEqual(result, {"is_login": True, "name": "Account"})
        self.assertEqual(session.post.call_args.kwargs["headers"]["X-Goog-AuthUser"], "0")

    def test_verify_login_reads_account_name_from_flexible_response_json(self):
        from src import youtube_web as w

        response = Mock(
            status_code=200,
            text="{}",
        )
        response.json.return_value = {
            "contents": {
                "accountMenuRenderer": {
                    "header": {
                        "activeAccountHeaderRenderer": {
                            "accountName": {
                                "runs": [{"text": "Second "}, {"text": "Google account"}],
                            },
                        },
                    },
                },
            },
        }
        session = Mock()
        session.post.return_value = response
        with patch.object(w, "_auth_session", return_value=session):
            result = w.verify_login({"SAPISID": "cookie"})

        self.assertEqual(result, {"is_login": True, "name": "Second Google account"})

    def test_lists_youtube_accounts_and_brand_channels_from_account_endpoint(self):
        from src import youtube_web as w

        response = Mock(status_code=200)
        response.json.return_value = {
            "contents": [
                {"accountItem": {
                    "accountName": {"simpleText": "Primary"},
                    "channelHandle": {"simpleText": "@primary"},
                    "serviceEndpoint": {
                        "selectActiveIdentityEndpoint": {
                            "supportedTokens": [
                                {"pageIdToken": {"pageId": "UC-primary"}},
                                {"accountStateToken": {"hasChannel": True}},
                            ],
                        },
                    },
                }},
                {"accountItem": {
                    "accountName": {"simpleText": "Second"},
                    "channelHandle": {"simpleText": "@second"},
                    "serviceEndpoint": {
                        "selectActiveIdentityEndpoint": {
                            "supportedTokens": [
                                {"pageIdToken": {"pageId": "UC-second"}},
                                {"accountStateToken": {"hasChannel": True}},
                            ],
                        },
                    },
                }},
            ],
        }
        session = Mock()
        session.post.return_value = response
        with patch.object(w, "_auth_session", return_value=session):
            result = w.list_channels({"SAPISID": "cookie"})

        self.assertEqual(
            result["channels"],
            [
                {"name": "Primary", "handle": "@primary", "page_id": "UC-primary", "selected": False},
                {"name": "Second", "handle": "@second", "page_id": "UC-second", "selected": False},
            ],
        )
        self.assertNotIn("X-Goog-PageId", session.post.call_args.kwargs["headers"])
        self.assertTrue(
            session.post.call_args.kwargs["json"]["accountReadMask"]["returnPersonaAccounts"]
        )

    def test_channel_live_page_returns_nearest_scheduled_stream(self):
        from src import youtube_web as w

        response = Mock(
            status_code=200,
            text=(
                '<meta property="og:title" content="Channel">'
                '<link rel="canonical" href="https://www.youtube.com/watch?v=scheduled01">'
                'var ytInitialPlayerResponse = {'
                '"videoDetails":{"videoId":"scheduled01","title":"Next stream",'
                '"author":"Channel","isUpcoming":true,'
                '"thumbnail":{"thumbnails":[{"url":"https://i.ytimg.com/vi/scheduled01/mqdefault.jpg"}]}},'
                '"playabilityStatus":{"liveStreamability":{'
                '"liveStreamabilityRenderer":{"offlineSlate":{'
                '"liveStreamOfflineSlateRenderer":{"scheduledStartTime":"1792767600"}'
                '}}}}};'
            ),
        )
        with patch.object(w._session, "get", return_value=response):
            info = w.find_live_video("https://www.youtube.com/@channel")

        self.assertEqual(info["video_id"], "scheduled01")
        self.assertTrue(info["upcoming"])
        self.assertFalse(info["live"])
        self.assertEqual(info["title"], "Next stream")
        self.assertTrue(info["scheduled_start"].endswith("Z"))
        self.assertEqual(
            info["thumbnail"],
            "https://i.ytimg.com/vi/scheduled01/mqdefault.jpg",
        )

    def test_video_status_includes_channel_id_for_channel_followup(self):
        from src import youtube_web as w

        response = Mock(
            text=(
                'var ytInitialPlayerResponse = {'
                '"videoDetails":{"videoId":"scheduled01","title":"Next stream",'
                '"author":"Channel","channelId":"UCabcdefghijklmnopqrstuv",'
                '"isUpcoming":true}};'
            )
        )
        with patch.object(w._session, "get", return_value=response):
            info = w.get_video_status("scheduled01")

        self.assertEqual(info["channel_id"], "UCabcdefghijklmnopqrstuv")

    def test_exact_scheduled_stream_url_resolves_as_video_not_channel(self):
        from src import youtube
        from src import youtube_web

        scheduled_url = "https://www.youtube.com/live/AbCdEf12345"

        self.assertEqual(youtube.extract_video_id(scheduled_url), "AbCdEf12345")
        self.assertEqual(youtube_web.channel_url(scheduled_url), "")

    def test_data_api_video_status_includes_channel_id(self):
        from src import youtube

        service = Mock()
        service.videos.return_value.list.return_value.execute.return_value = {
            "items": [{
                "snippet": {
                    "channelId": "UCabcdefghijklmnopqrstuv",
                    "channelTitle": "Channel",
                    "liveBroadcastContent": "upcoming",
                },
                "liveStreamingDetails": {"scheduledStartTime": "2026-10-27T00:00:00Z"},
            }],
        }
        with patch.object(youtube, "_read_service", return_value=service):
            info = youtube.get_video_live_status("scheduled01")

        self.assertEqual(info["channel_id"], "UCabcdefghijklmnopqrstuv")

    def test_parses_paid_sticker_ticker_action(self):
        message = _parse_action({
            "addLiveChatTickerItemAction": {
                "item": {
                    "liveChatTickerPaidStickerItemRenderer": {
                        "id": "sticker-123",
                        "authorExternalChannelId": "channel-123",
                        "authorPhoto": {"thumbnails": [{"url": "https://example.com/avatar.jpg"}]},
                        "showItemEndpoint": {
                            "showLiveChatItemEndpoint": {
                                "renderer": {
                                    "liveChatPaidStickerRenderer": {
                                        "purchaseAmountText": {"simpleText": "$2.00"},
                                        "sticker": {"thumbnails": []},
                                        "backgroundColor": 0,
                                        "authorName": {"simpleText": "Viewer"},
                                        "authorPhoto": {"thumbnails": []},
                                        "authorBadges": [],
                                        "timestampUsec": "1000000",
                                    }
                                }
                            }
                        },
                    }
                }
            }
        })

        self.assertEqual(message["id"], "sticker-123")
        self.assertEqual(message["platform"], "youtube")
        self.assertEqual(message["author"], "Viewer")
        self.assertEqual(message["author_id"], "channel-123")
        self.assertEqual(message["type"], "superStickerEvent")
        self.assertEqual(message["text"], "[Super Sticker $2.00]")
        self.assertEqual((message["currency"], message["value"]), ("$", 2.0))
        self.assertEqual(message["avatar"], "https://example.com/avatar.jpg")

    def test_jewel_gift_view_model_is_captured_as_gift(self):
        from src import gifts, tts

        message = _parse_action({"addChatItemAction": {"item": {
            "giftMessageViewModel": {
                "id": "jewel-123",
                "authorName": {"content": "@Viewer"},
                "text": {"content": "Sent Fired up for 1,000 Jewels"},
                "giftImageA11yLabel": "Fired up",
                "giftImage": {"sources": [{"url": "https://yt3.ggpht.com/gift.png"}]},
                "authorAvatar": {"avatarViewModel": {
                    "image": {"sources": [{"url": "https://yt3.ggpht.com/avatar.png"}]},
                }},
            },
        }}})

        self.assertEqual(message["id"], "jewel-123")
        self.assertEqual(message["author"], "@Viewer")
        self.assertEqual(message["text"], "Sent Fired up for 1,000 Jewels")
        self.assertEqual(message["type"], "gift")
        self.assertEqual(message["gift_count"], 1)
        self.assertEqual(message["gift_name"], "Fired up")
        self.assertEqual(message["sticker_url"], "https://yt3.ggpht.com/gift.png")
        self.assertEqual(message["avatar"], "https://yt3.ggpht.com/avatar.png")
        self.assertEqual((message["currency"], message["value"]), ("Jewels", 1000))
        self.assertTrue(tts.is_gift(message))
        self.assertEqual(gifts.amount_totals([message]), {"Jewels": 1000})

    def test_jewel_gift_without_amount_does_not_invent_price(self):
        message = _parse_action({"addChatItemAction": {"item": {
            "giftMessageViewModel": {
                "id": "jewel-unknown",
                "authorName": {"content": "@XianRen111"},
                "text": {"content": "Sent Fired up"},
                "imageA11yLabel": "Gift",
            },
        }}})

        self.assertEqual(message["type"], "gift")
        self.assertEqual(message["text"], "Sent Fired up")
        self.assertEqual(message["author"], "@XianRen111")
        self.assertNotIn("value", message)
        self.assertEqual(message["sticker_url"], "")

    def test_custom_emoji_stamps_become_inline_images(self):
        message = _parse_action({"addChatItemAction": {"item": {"liveChatTextMessageRenderer": {
            "id": "e1", "authorName": {"simpleText": "V"},
            "message": {"runs": [
                {"text": "hi "},
                {"emoji": {"emojiId": "UC/abc", "isCustomEmoji": True, "shortcuts": [":_wave:"],
                           "image": {"thumbnails": [{"url": "https://yt3.ggpht.com/wave=w24"},
                                                    {"url": "https://yt3.ggpht.com/wave=w48"}]}}},
                {"emoji": {"emojiId": "😀", "shortcuts": [":grinning:"],
                           "image": {"thumbnails": [{"url": "https://www.youtube.com/s/gaming/emoji/1f600.svg"}]}}},
                {"emoji": {"emojiId": "UC/bad", "isCustomEmoji": True, "shortcuts": [":_bad:"],
                           "image": {"thumbnails": [{"url": "https://evil.example/x.png"}]}}},
            ]},
        }}}})

        self.assertEqual(message["text"], "hi :_wave:😀:_bad:")
        self.assertEqual(message["emotes"], {":_wave:": "https://yt3.ggpht.com/wave=w48"})
        self.assertEqual(message["sticker_url"], "")

    def test_channel_stamps_remembered_for_sending(self):
        from src import youtube_web as w
        wave = {"emojiId": "UC1/wave", "isCustomEmoji": True, "shortcuts": [":_wave:", ":wave:"],
                "image": {"thumbnails": [{"url": "https://yt3.ggpht.com/wave=w48"}],
                          "accessibility": {"accessibilityData": {"label": "wave"}}}}
        w._channel_emojis.pop("vid1", None)
        w._remember_emojis("vid1", [{"emoji": wave}, {"emoji": {"emojiId": "😀", "shortcuts": [":grinning:"]}}])
        # The logged-in picker marks member-only stamps; a later chat sighting keeps that.
        w._remember_emojis("vid1", {"emojis": [dict(wave, emojiId="UC1/hug", shortcuts=[":_hug:"], isLocked=True)]})
        w._remember_emojis("vid1", [{"emoji": dict(wave, emojiId="UC1/hug", shortcuts=[":_hug:"])}])

        emojis = w.channel_emojis("vid1")
        self.assertEqual([(e["id"], e["code"], e["locked"]) for e in emojis],
                         [("UC1/wave", ":_wave:", None), ("UC1/hug", ":_hug:", True)])
        self.assertEqual(w.message_segments("hi :_wave::wave: bye", emojis),
                         [{"text": "hi "}, {"emojiId": "UC1/wave"}, {"emojiId": "UC1/wave"}, {"text": " bye"}])
        self.assertEqual(w.message_segments("plain", []), [{"text": "plain"}])
        self.assertEqual(w.strip_emoji_codes("hi :_wave: :wave: :_other: there", emojis), "hi there")
        self.assertEqual(w.strip_emoji_codes(":_wave:", emojis), "")
        self.assertEqual(w.strip_emoji_codes("time 12:30:45", emojis), "time 12:30:45")

    def test_logged_in_emote_picker_is_fetched_once_per_video(self):
        from src import youtube_web as w

        response = Mock(text="chat page")
        session = Mock()
        session.get.return_value = response
        w._picker_fetched.pop("cache-vid-1", None)
        w._picker_fetched.pop("cache-vid-2", None)
        with (patch.object(w, "has_login", return_value=True),
              patch.object(w, "login_cookies", return_value={}),
              patch.object(w, "_auth_session", return_value=session),
              patch.object(w, "_initial_data", return_value={}) as initial_data):
            w.channel_emojis("cache-vid-1", fetch=True)
            w.channel_emojis("cache-vid-1", fetch=True)
            w.channel_emojis("cache-vid-2", fetch=True)

        self.assertEqual(session.get.call_count, 2)
        self.assertEqual(initial_data.call_count, 2)

    def test_super_sticker_keeps_amount_with_image(self):
        from src.emotes import text_to_html
        message = _parse_action({"addChatItemAction": {"item": {"liveChatPaidStickerRenderer": {
            "id": "s1", "authorName": {"simpleText": "V"},
            "purchaseAmountText": {"simpleText": "¥200"},
            "sticker": {"thumbnails": [{"url": "//lh3.googleusercontent.com/sticker=s40"},
                                       {"url": "//lh3.googleusercontent.com/sticker=s80"}]},
        }}}})

        self.assertEqual(message["sticker_url"], "https://lh3.googleusercontent.com/sticker=s80")
        rendered = text_to_html(message["text"], message["emotes"], message["sticker_url"], message["sticker_caption"])
        self.assertTrue(rendered.startswith("[Super Sticker ¥200]<br><img"))

    def test_channel_member_badge_sets_membership(self):
        message = _parse_action({"addChatItemAction": {"item": {"liveChatTextMessageRenderer": {
            "id": "m1",
            "message": {"runs": [{"text": "hi"}]},
            "authorName": {"simpleText": "Viewer"},
            "authorBadges": [
                {"liveChatAuthorBadgeRenderer": {"icon": {"iconType": "MODERATOR"}, "tooltip": "Moderator"}},
                {"liveChatAuthorBadgeRenderer": {"customThumbnail": {"thumbnails": [
                    {"url": "https://yt3.ggpht.com/badge=s16", "width": 16},
                    {"url": "https://yt3.ggpht.com/badge=s32", "width": 32}]},
                                                 "tooltip": "Member (6 months)"}},
            ],
        }}}})

        self.assertTrue(message["is_moderator"])
        self.assertEqual(message["membership"], "Member (6 months)")
        self.assertEqual(message["membership_icon"], "https://yt3.ggpht.com/badge=s32")

    def test_non_member_has_no_membership(self):
        message = _parse_action({"addChatItemAction": {"item": {"liveChatTextMessageRenderer": {
            "id": "m2", "message": {"runs": [{"text": "hi"}]}, "authorName": {"simpleText": "V"},
        }}}})

        self.assertEqual(message["membership"], "")

    def test_membership_milestone_keeps_duration_and_tier_headers(self):
        message = _parse_action({"addChatItemAction": {"item": {
            "liveChatMembershipItemRenderer": {
                "id": "milestone", "authorName": {"simpleText": "Viewer"},
                "headerPrimaryText": {"runs": [{"text": "Member for 12 months"}]},
                "headerSubtext": {"runs": [{"text": "Gold tier"}]},
                "message": {"runs": [{"text": "Great stream!"}]},
            },
        }}})
        self.assertIn("Member for 12 months", message["text"])
        self.assertIn("Gold tier", message["text"])
        self.assertIn("Great stream!", message["text"])

    def test_membership_gift_purchase_and_redemption(self):
        bought = _parse_action({"addChatItemAction": {"item": {
            "liveChatSponsorshipsGiftPurchaseAnnouncementRenderer": {
                "id": "g1", "authorExternalChannelId": "UCgifter", "timestampUsec": "1700000000000000",
                "header": {"liveChatSponsorshipsHeaderRenderer": {
                    "authorName": {"simpleText": "Gifter"},
                    "primaryText": {"runs": [{"text": "Gifted "}, {"text": "10"}, {"text": " Ya-chan memberships"}]},
                }},
            }}}})
        got = _parse_action({"addChatItemAction": {"item": {
            "liveChatSponsorshipsGiftRedemptionAnnouncementRenderer": {
                "id": "r1", "authorExternalChannelId": "UCfan", "authorName": {"simpleText": "Fan"},
                "message": {"runs": [{"text": "received a gift membership by "}, {"text": "Gifter", "bold": True}]},
            }}}})

        self.assertEqual(bought["type"], "membershipGiftingEvent")
        self.assertEqual(bought["author"], "Gifter")
        self.assertEqual(bought["gift_count"], 10)
        self.assertEqual(bought["text"], "[Gifted 10 Ya-chan memberships]")
        self.assertEqual(got["type"], "giftMembershipReceivedEvent")
        self.assertEqual(got["author"], "Fan")
        self.assertEqual(got["gifted_by"], "Gifter")
        self.assertEqual(got["text"], "[Gift membership] received a gift membership by Gifter")
        self.assertTrue(got["free"])


if __name__ == "__main__":
    unittest.main()
