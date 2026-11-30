"""UI localisation for the dashboard (English / Chinese / Japanese).

Strings are keyed by their English text, so untranslated strings fall back to English.
Use `{name}` placeholders for values and pass them as keyword arguments to `translate`.
"""
from __future__ import annotations

UI_LANGUAGES: dict[str, str] = {
    "en": "English",
    "zh": "中文",
    "ja": "日本語",
}

# English -> (Chinese, Japanese)
_STRINGS: dict[str, tuple[str, str]] = {
    "Room admin": ("房管", "ルーム管理者"),
    "Super admin": ("超管", "スーパー管理者"),
    "All sites are hidden. Select a site above to display its chat and gifts.": (
        "所有网站都已隐藏。请勾选上方的网站以显示其弹幕和礼物。",
        "すべてのサイトが非表示です。上のサイトを選択するとチャットとギフトが表示されます。",
    ),
    "Render emoji and gift images": ("显示表情和礼物图片", "絵文字・ギフト画像を表示"),
    "Turn off for a lighter dashboard. Keeps emoji codes and gift text; standalone OBS overlays are unchanged.": (
        "关闭可减轻仪表板负担。保留表情代码和礼物文字；不影响 OBS 独立弹幕层。",
        "オフにすると表示負荷を軽減します。絵文字コードとギフトの文字情報は残り、OBS 独立オーバーレイには影響しません。",
    ),
    # ── Sidebar ──────────────────────────────────────────────────────────────
    "🎙️ Live Chat Monitor": ("🎙️ 直播弹幕监控", "🎙️ ライブチャットモニター"),
    "Bilibili login": ("Bilibili 登录", "Bilibili ログイン"),
    "Bilibili cookie (paste Cookie header)": (
        "Bilibili Cookie（粘贴 Cookie 请求头）",
        "Bilibili Cookie（Cookie ヘッダーを貼り付け）",
    ),
    "Paste the Bilibili Cookie header. It is verified before being saved.": (
        "粘贴 Bilibili Cookie 请求头。验证通过后才会保存。",
        "Bilibili の Cookie ヘッダーを貼り付けてください。保存前に検証します。",
    ),
    "Cookie must include SESSDATA.": ("Cookie 中必须包含 SESSDATA。", "Cookie に SESSDATA が必要です。"),
    "Couldn't verify Bilibili login: {error}": (
        "无法验证 Bilibili 登录：{error}",
        "Bilibili ログインを検証できませんでした: {error}",
    ),
    "These cookies aren't logged in or have expired.": (
        "这些 Cookie 未登录或已过期。",
        "Cookie が未ログイン、または有効期限切れです。",
    ),
    "Logged in to Bilibili as {name}.": (
        "已登录 Bilibili：{name}",
        "Bilibili に {name} としてログイン中",
    ),
    "🌐 Page language": ("🌐 页面语言", "🌐 ページの言語"),
    "Translation": ("翻译", "翻訳"),
    "Translate chat": ("翻译弹幕", "チャットを翻訳"),
    "Translate every chat and gift message into the selected page language.": (
        "将所有弹幕和礼物消息翻译为所选页面语言。",
        "すべてのチャットとギフトメッセージを、選択したページの言語に翻訳します。",
    ),
    "Notifications": ("通知", "通知"),
    "Notify when a channel goes live": ("频道开播时通知", "チャンネルの配信開始を通知"),
    "🔔 Allow browser notifications": ("🔔 允许浏览器通知", "🔔 ブラウザー通知を許可"),
    "🔔 Browser notifications enabled": ("🔔 浏览器通知已启用", "🔔 ブラウザー通知を有効にしました"),
    "Browser notifications are not supported": ("此浏览器不支持通知", "このブラウザーは通知に対応していません"),
    "No channels or room IDs are configured. Set YOUTUBE_CHANNEL, BILIBILI_ROOM_ID, or MISSEVAN_ROOM_ID "
    "in `.env` and restart.": (
        "尚未配置频道或房间号。请在 `.env` 中设置 YOUTUBE_CHANNEL、BILIBILI_ROOM_ID 或 MISSEVAN_ROOM_ID，然后重启。",
        "チャンネルまたはルーム ID が設定されていません。.env に YOUTUBE_CHANNEL、BILIBILI_ROOM_ID、"
        "または MISSEVAN_ROOM_ID を設定して再起動してください。",
    ),
    "⚙️ Global settings": ("⚙️ 全局设定", "⚙️ グローバル設定"),
    "🎙 Transcription": ("🎙 转录", "🎙 文字起こし"),
    "🎙️ Live transcription + translation": ("🎙️ 实时转录 + 翻译", "🎙️ ライブ文字起こし＋翻訳"),
    "⚠️ Trial feature: live transcription is experimental and may be inaccurate.": (
        "⚠️ 试用功能：实时转录仍在试验阶段，识别结果可能不准确。",
        "⚠️ 試験機能：ライブ文字起こしは試験段階のため、認識結果が不正確な場合があります。",
    ),
    "Audio recognition runs locally. When translation is started, text in another language is translated into the selected target language.": (
        "语音识别在本机运行。启动翻译后，识别语言不同的内容会翻译成侧边栏所选目标语言。",
        "音声認識はローカルで実行されます。翻訳を開始すると、異なる言語のテキストをサイドバーで選択した翻訳先に翻訳します。",
    ),
    "Start listening to a live YouTube, Bilibili, or MissEvan room to enable transcription.": (
        "请先开始监听正在直播的 YouTube、Bilibili 或猫耳房间，再启用转录。",
        "文字起こしを有効にするには、配信中の YouTube、Bilibili、または MissEvan ルームの受信を開始してください。",
    ),
    "Platform": ("平台", "プラットフォーム"),
    "Local Whisper model": ("本地 Whisper 模型", "ローカル Whisper モデル"),
    "Tiny — fastest, lower accuracy": ("Tiny — 速度最快，准确度较低", "Tiny — 最速、精度は低め"),
    "Base — balanced": ("Base — 速度与准确度均衡", "Base — 速度と精度のバランス"),
    "Small — slower, more accurate": ("Small — 速度较慢，准确度较高", "Small — 遅め、高精度"),
    "The selected model is downloaded on first use. FFmpeg is required; install it and add it to PATH.": (
        "所选模型会在首次使用时下载。需要安装 FFmpeg 并将其添加到 PATH。",
        "選択したモデルは初回使用時にダウンロードされます。FFmpeg をインストールし、PATH に追加してください。",
    ),
    "⏹ Stop transcription": ("⏹ 停止转录", "⏹ 文字起こしを停止"),
    "Finding the live audio stream…": ("正在查找直播音频流…", "ライブ音声ストリームを検索中…"),
    "Loading the local Whisper model…": ("正在加载本地 Whisper 模型…", "ローカル Whisper モデルを読み込み中…"),
    "Connecting to live audio…": ("正在连接直播音频…", "ライブ音声に接続中…"),
    "Transcribing and translating…": ("正在转录并翻译…", "文字起こしと翻訳を実行中…"),
    "Stopping transcription…": ("正在停止转录…", "文字起こしを停止中…"),
    "Transcription stopped.": ("转录已停止。", "文字起こしを停止しました。"),
    "The live stream ended; transcription stopped.": (
        "直播已结束，转录已停止。",
        "配信が終了したため、文字起こしを停止しました。",
    ),
    "Transcription target language: {language}": (
        "转录翻译目标语言：{language}",
        "文字起こしの翻訳先：{language}",
    ),
    "▶ Start transcription + translation": ("▶ 开始转录 + 翻译", "▶ 文字起こし＋翻訳を開始"),
    "Could not start transcription: {error}": (
        "无法启动转录：{error}",
        "文字起こしを開始できませんでした：{error}",
    ),
    "Transcription failed: {error}": ("转录失败：{error}", "文字起こしに失敗しました：{error}"),
    "Could not transcribe this audio segment: {error}": (
        "无法转录此音频片段：{error}",
        "この音声セグメントを文字起こしできませんでした：{error}",
    ),
    "Translation failed: {error}": ("翻译失败：{error}", "翻訳に失敗しました：{error}"),
    "YouTube chat listener active ✓": ("YouTube 弹幕监听中 ✓", "YouTube チャット受信中 ✓"),
    "Room ID": ("房间号", "ルーム ID"),
    "Room ID or URL": ("房间号或链接", "ルームIDまたはURL"),
    "Could not find a room ID in that text.": ("无法从输入中找到房间号。", "入力からルームIDが見つかりません。"),
    "MissEvan": ("猫耳FM", "MissEvan"),
    "Followers: {n}": ("关注：{n}", "フォロワー：{n}"),
    "Room audience": ("房间观众", "ルーム視聴者"),
    " · {count} room audience": (" · 房间观众 {count} 人", " · ルーム視聴者 {count} 人"),
    " · {count} Great Fleet": (" · 大航海 {count} 人", " · 大航海 {count} 人"),
    "Great Fleet": ("大航海", "大航海"),
    "Popularity": ("人气", "人気度"),
    "Room audience count appears after the Bilibili listener receives live data.": (
        "B站监听器收到实时数据后会显示房间观众数。",
        "Bilibili リスナーがライブデータを受信すると、ルーム視聴者数が表示されます。",
    ),
    "Room audience: waiting for live data": (
        "房间观众：等待实时数据",
        "ルーム視聴者：ライブデータ待機中",
    ),
    "Room audience: {value}": ("房间观众：{value}", "ルーム視聴者：{value}"),
    "Great Fleet: {value}": ("大航海：{value}", "大航海：{value}"),
    "Popularity: {value}": ("人气：{value}", "人気度：{value}"),
    "Captured gift revenue (session): {value}": (
        "本次监控记录礼物收益：{value}",
        "今回の監視中に記録したギフト収益：{value}",
    ),
    "Attention count: {value}": ("关注数：{value}", "フォロー数：{value}"),
    "VIP: {value}": ("贵宾：{value}", "VIP：{value}"),
    "Score / popularity: {value}": ("热度：{value}", "人気スコア：{value}"),
    "Revenue: {value}": ("收益：{value}", "収益：{value}"),
    "MissEvan messages": ("猫耳FM 消息", "MissEvan メッセージ"),
    "Scroll to bottom": ("滚动到底部", "一番下までスクロール"),
    "bilibili-api-python not installed or connection failed.": (
        "未安装 bilibili-api-python 或连接失败。",
        "bilibili-api-python が未インストールか、接続に失敗しました。",
    ),
    "OBS connected ✓": ("OBS 已连接 ✓", "OBS 接続済み ✓"),
    "Connect to OBS": ("连接 OBS", "OBS に接続"),
    "Off: the dashboard never contacts OBS. On: stream, recording, scene and Text source controls appear here once OBS is connected.": (
        "关闭：仪表板不会连接 OBS。开启：连接成功后，这里会显示直播、录制、场景和文本源控制项。",
        "オフ：ダッシュボードは OBS に接続しません。オン：接続されると、ここに配信・録画・シーン・テキストソースの操作が表示されます。",
    ),
    "OBS functions are off.": ("OBS 功能已关闭。", "OBS 機能はオフです。"),
    "OBS controls are only available on the computer running this dashboard. "
    "The chat overlay below works from anywhere.": (
        "OBS 控制功能仅在运行此仪表板的电脑上可用。下方的弹幕叠加层可从任何设备使用。",
        "OBS の操作はこのダッシュボードを実行しているパソコンでのみ利用できます。下のチャットオーバーレイはどこからでも使えます。",
    ),
    "🖥️ Standalone overlay for OBS": ("🖥️ OBS 独立弹幕层", "🖥️ OBS 用スタンドアロンオーバーレイ"),
    "Couldn't start OBS overlay: {error}": (
        "无法启动 OBS 叠加层：{error}",
        "OBS オーバーレイを起動できませんでした: {error}",
    ),
    "Paste this URL into an OBS Browser Source. Shows the latest {count} messages. "
    "Keep the server running; the browser page can be closed.": (
        "将此链接粘贴到 OBS 浏览器源。显示最近 {count} 条消息。请保持服务器运行；可以关闭浏览器页面。",
        "この URL を OBS のブラウザーソースに貼り付けます。最新 {count} 件を表示します。"
        "サーバーを起動したままにしてください。ブラウザーページは閉じても構いません。",
    ),
    "Enter a YouTube channel, Bilibili room or MissEvan room in the 📡 Stream Monitoring tab "
    "to get your overlay link.": (
        "在 📡 直播监控 标签页输入 YouTube 频道、B站房间或猫耳FM 房间，即可获得弹幕层链接。",
        "📡 配信モニタリング タブで YouTube チャンネル、Bilibili ルーム、MissEvan ルームを入力すると、"
        "オーバーレイのリンクが表示されます。",
    ),
    "↗ Open": ("↗ 打开", "↗ 開く"),
    "Copy the link (point at it, then click the copy icon on its right). In OBS: Sources ＋ → Browser → paste it as the URL "
    "(Width 400, Height 600) → OK. It keeps working after you close this page, as long as the "
    "dashboard program is running. The overlay settings below change this link.": (
        "复制链接（把鼠标移到链接上，点右侧的复制图标）。在 OBS 中：来源 ＋ → 浏览器 → 粘贴到 URL（宽 400，高 600）→ 确定。"
        "只要仪表板程序在运行，关闭此页面后仍然有效。下方的弹幕层设置会改变此链接。",
        "リンクをコピーします（リンクにマウスを乗せ、右側のコピーアイコンをクリック）。OBS で：ソース ＋ → ブラウザ → URL に貼り付け（幅 400、高さ 600）→ OK。"
        "ダッシュボードのプログラムが動いていれば、このページを閉じても表示され続けます。"
        "下のオーバーレイ設定でこのリンクが変わります。",
    ),
    "What can I change in this link?": ("这个链接可以改什么？", "このリンクで変更できること"),
    "This URL reads the chat by itself, like a logged-out viewer, as long as the overlay server runs — "
    "you can close the dashboard. Edit the youtube= (@handle, channel or video link), bilibili= and "
    "missevan= (room ID or link) values to show any channel. Options: n= messages (without sc=, Super Chats "
    "and gifts are part of the chat), sc= Super Chats & gifts shown separately "
    "(0 hides that part; the other then uses the whole height), "
    "names=0 hides usernames, tr=en adds translations, text= custom message, "
    "ruby=auto (or pinyin / furigana) adds a reading aid. "
    "Bilibili hides viewer names from logged-out readers, so they appear masked.": (
        "只要弹幕层服务器正在运行，这个链接就会像未登录的观众一样独立读取弹幕；你可以关闭仪表板页面。"
        "修改 `youtube=`（@用户名、频道或直播链接）、`bilibili=` 和 `missevan=`（房间号或链接），即可更换显示的频道或房间。"
        "参数说明：`n=` 设置弹幕条数（不设置 `sc=` 时，醒目留言和礼物也计入弹幕）；`sc=` 单独设置醒目留言和礼物的显示条数"
        "（设为 `0` 可隐藏该区域，另一部分会使用全部高度）；`names=0` 隐藏用户名；`tr=en` 添加英文翻译；"
        "`text=` 设置自定义消息；`ruby=auto`（或 `pinyin` / `furigana`）添加注音。未登录查看 B站时，观众用户名会被隐藏。",
        "オーバーレイサーバーが動作していれば、このリンクは未ログインの視聴者のようにチャットを直接取得するため、ダッシュボードのページを閉じても使えます。"
        "`youtube=`（@ハンドル、チャンネルまたは配信リンク）、`bilibili=`、`missevan=`（ルーム ID またはリンク）を変更すると、表示するチャンネルやルームを切り替えられます。"
        "オプション：`n=` はチャットの表示件数（`sc=` がなければスーパーチャットとギフトも含む）、`sc=` はスーパーチャットとギフトの表示件数"
        "（`0` でその欄を非表示にし、もう一方が全体の高さを使います）、`names=0` はユーザー名を非表示、`tr=en` は英語訳を追加、"
        "`text=` はカスタムメッセージ、`ruby=auto`（または `pinyin` / `furigana`）は読み仮名を追加します。Bilibili は未ログインで見るとユーザー名が伏せられます。",
    ),
    "While this dashboard is open and reading the same rooms, the standalone overlay shows exactly the "
    "Recent Chat Preview below (your login, filters and blocked users included).": (
        "如果仪表板保持打开并正在监听相同的房间，独立弹幕层显示的内容会与下方的“最近弹幕预览”完全一致"
        "（包括你的登录状态、过滤规则和已屏蔽用户）。",
        "ダッシュボードを開いたまま同じルームを受信している場合、スタンドアロンオーバーレイには下の「最近のチャットプレビュー」と同じ内容が表示されます"
        "（ログイン状態、フィルター、ブロックしたユーザーも反映されます）。",
    ),
    "All (Super Chats, gifts and chat together)": (
        "全部（醒目留言、礼物和弹幕在一起）",
        "すべて（スーパーチャット・ギフト・チャットをまとめて表示）",
    ),
    "Super Chats & gifts only": ("仅醒目留言和礼物", "スーパーチャットとギフトのみ"),
    "Chat only": ("仅弹幕", "チャットのみ"),
    "Want Super Chats and chat in different places or scenes? Add one Browser Source with the "
    "\"Super Chats & gifts only\" link and another with the \"Chat only\" link.": (
        "想把醒目留言和弹幕放在不同位置或不同场景？用「仅醒目留言和礼物」链接添加一个浏览器源，再用「仅弹幕」链接添加另一个。",
        "スーパーチャットとチャットを別の位置やシーンに置きたい場合は、「スーパーチャットとギフトのみ」のリンクと"
        "「チャットのみ」のリンクでブラウザソースを 1 つずつ追加してください。",
    ),
    "OBS overlay quick guide": ("OBS 弹幕层快速指南", "OBS オーバーレイ簡単ガイド"),
    "obs_overlay_guide_md": (
        """### Add the overlay to OBS
1. Start listening to the YouTube channel or live room in **📡 Stream Monitoring**. The room must be live for chat to appear.
2. Choose the link that matches what you want to show:
   - **All** — recent chat, Super Chats and gifts together.
   - **Super Chats & gifts only** — a separate source for paid events.
   - **Chat only** — regular chat without the paid-events feed.
3. Copy the link, then in OBS select **Sources → ＋ → Browser**. Paste it into **URL**, set **Width** to `400` and **Height** to `600`, then click **OK**. Resize and position the source in the OBS preview.
4. Keep the dashboard program running. The standalone overlay continues reading the selected rooms even if you close the dashboard page.

### Customize and update
- Use **Sites on this overlay** to choose which platforms appear. Use **Messages shown** and **Super Chats & gifts shown** to control how many lines are displayed.
- Turn off **Show usernames** to hide names. Use **Custom overlay message** to add a persistent on-stream message, and enable its toggle to show it.
- Choose an **Overlay channel** if multiple dashboard users share the same overlay server.
- Optional pinyin / furigana is visible to viewers and makes each line taller. Check **Recent Chat Preview** before using it on stream.
- Changing these settings creates an updated URL. Copy that URL into the OBS Browser Source's **URL** field again to apply it. Use **Open** to preview a link in your browser.

If OBS shows a blank overlay, make sure the dashboard program is still running, the selected room is live, and OBS can reach the overlay URL. If OBS runs on another computer, see the network note above the links.""",
        """### OBS にオーバーレイを追加
1. **📡 配信モニタリング** で YouTube チャンネルまたはライブ配信ルームの受信を開始します。チャットを表示するにはルームが配信中である必要があります。
2. 表示したい内容に合うリンクを選びます。
   - **すべて** — 最新のチャット、スーパーチャット、ギフトをまとめて表示。
   - **スーパーチャットとギフトのみ** — 有料イベント専用のソース。
   - **チャットのみ** — 有料イベントを除いた通常のチャット。
3. リンクをコピーし、OBS で **ソース → ＋ → ブラウザ** を選択します。**URL** に貼り付け、**幅** を `400`、**高さ** を `600` にして **OK** をクリックします。OBS プレビューでサイズと位置を調整します。
4. ダッシュボードのプログラムは起動したままにします。ダッシュボードのページを閉じても、選択したルームの受信が続いていればオーバーレイは動作します。

### 表示を調整・更新
- **このオーバーレイに表示するサイト** でプラットフォームを選択します。**表示するメッセージ数** と **表示するスーパーチャット・ギフト数** で表示件数を調整します。
- **ユーザー名を表示** をオフにすると名前を隠せます。**カスタムオーバーレイメッセージ** に常時表示する文を入力し、表示スイッチをオンにします。
- 複数の利用者が同じサーバーを使う場合は、**オーバーレイチャンネル** に別々の名前を設定します。
- ピンイン／振り仮名は視聴者にも表示され、行の高さが増えます。配信で使う前に **最近のチャットプレビュー** を確認してください。
- 設定を変えるとリンクも更新されます。反映するには、新しいリンクをコピーして OBS ブラウザソースの **URL** に貼り直してください。**開く** でブラウザ上の表示を確認できます。

OBS に何も表示されない場合は、ダッシュボードのプログラムが起動中か、選択したルームが配信中か、OBS からオーバーレイ URL に接続できるかを確認してください。別の PC で OBS を使う場合は、リンク上のネットワークに関する説明も確認してください。""",
    ),
    "⬆️ The overlay settings are at the top of this tab, under the standalone overlay link.": (
        "⬆️ 弹幕层设置在本标签页顶部的独立弹幕层链接下方。",
        "⬆️ オーバーレイ設定は、このタブの一番上のスタンドアロンオーバーレイのリンクの下にあります。",
    ),
    "⚙️ Overlay settings": ("⚙️ 弹幕层设置", "⚙️ オーバーレイ設定"),
    "📝 OBS Text source": ("📝 OBS 文本源", "📝 OBS テキストソース"),
    "Send chat to OBS Text source": ("将弹幕发送到 OBS 文本源", "チャットを OBS テキストソースに送信"),
    "OBS Text source": ("OBS 文本源", "OBS テキストソース"),
    "Add a Text source in OBS to display chat.": (
        "请在 OBS 中添加文本源以显示弹幕。",
        "チャットを表示するには OBS にテキストソースを追加してください。",
    ),
    "Couldn't list OBS Text sources: {err}": (
        "无法列出 OBS 文本源：{err}",
        "OBS テキストソースを取得できません：{err}",
    ),
    "Couldn't update OBS chat text: {err}": (
        "无法更新 OBS 弹幕文本：{err}",
        "OBS のチャットテキストを更新できません：{err}",
    ),
    "🌐 Translation": ("🌐 翻译", "🌐 翻訳"),
    "Start translation": ("启动翻译", "翻訳を開始"),
    "When started, translates chat and transcription into the selected language when the source language differs.": (
        "启动后，所有与“翻译为”所选语言不同的弹幕和转录内容都会翻译成该语言。",
        "開始すると、「翻訳先」で選択した言語と異なるチャットと文字起こしをその言語に翻訳します。",
    ),
    "Expand all": ("全部展开", "すべて展開"),
    "Collapse all": ("全部收起", "すべて折りたたむ"),
    "Each site's own emotes are sent only to that site. Clicking a Bilibili special emote sends it "
    "immediately as its own danmaku.": (
        "各网站专属表情包，只发到该网站。点击 B站专属表情包后会立即单独发送为一条弹幕。",
        "各サイト専用のスタンプは、そのサイトにだけ送信されます。Bilibili の専用スタンプをクリックすると、"
        "単独のコメントとしてすぐに送信されます。",
    ),
    "🔒 Bilibili emotes may require this room's fan medal, a guard membership, or charging the streamer "
    "for the 充电表情 tab.": (
        "🔒 表情包可能需要本房间的粉丝勋章、大航海等条件；「充电表情」需要为主播充电。",
        "🔒 スタンプにはこの部屋のファンメダルや大航海などが必要な場合があります。「充电表情」には配信者への充電が必要です。",
    ),
    "🔄 Refresh": ("🔄 刷新", "🔄 更新"),
    "Members only": ("仅限会员", "メンバー限定"),
    "Locked": ("未解锁", "ロック中"),
    "No channel stamps seen yet.": ("还没有看到频道表情包。", "チャンネルのスタンプはまだ見つかっていません。"),
    "Click a Bilibili emote to send it immediately as its own danmaku. 🔒 emotes need e.g. this room's fan medal, "
    "a guard membership, or charging (充电) the streamer for the 充电表情 tab.": (
        "点击 B站专属表情包后会立即单独发送为一条弹幕。🔒 表情包需要本房间的粉丝勋章、大航海等条件；「充电表情」需要为主播充电。",
        "Bilibili の専用スタンプをクリックすると、単独のコメントとしてすぐに送信されます。🔒 のスタンプにはこの部屋のファンメダルや大航海などが必要です。"
        "「充电表情」は配信者への充電（充电）が必要です。",
    ),
    "This room has no emotes you can send.": ("这个房间没有你可以发送的表情包。", "この部屋で送信できるスタンプはありません。"),
    "This room has no sticker packages.": ("这个房间没有表情包。", "このルームにスタンプパッケージはありません。"),
    "This package has no stickers.": ("这个表情包没有表情。", "このパッケージにスタンプはありません。"),
    "Preset kaomoji ({n})": ("预设颜文字（{n}）", "顔文字プリセット（{n}）"),
    "Click a kaomoji to add it to the message box.": (
        "点击颜文字可将其添加到留言框，确认后再发送。",
        "顔文字をクリックするとメッセージ欄に追加され、確認後に送信できます。",
    ),
    "Bilibili's emote server returned an error. Try 🔄 Refresh in a moment.": (
        "B站表情包接口返回服务器错误，请稍后点击 🔄 刷新重试。",
        "Bilibili のスタンプ API がサーバーエラーを返しました。少し待ってから 🔄 更新してください。"),
    "Bilibili blocked the emote request and may require browser verification (CAPTCHA). Open the room in your browser and complete any verification, then reload emotes. Re-import cookies if needed.": (
        "B站拦截了表情请求，可能需要浏览器验证（验证码）。请在浏览器中打开直播间并完成验证，然后重新加载表情。必要时请重新导入 Cookie。",
        "Bilibili がスタンプリクエストをブロックしました。ブラウザー認証（CAPTCHA）が必要な可能性があります。ブラウザーでルームを開いて認証を完了し、スタンプを再読み込みしてください。必要に応じて Cookie を再インポートしてください。",
    ),
    "Only YouTube stamps — not sent to {site}.": ("只有 YouTube 表情包——未发送到 {site}。", "YouTube スタンプのみのため、{site} には送信しませんでした。"),
    "Not logged in to Bilibili — import cookies in the 🍪 Cookies tab.": (
        "未登录 B站——请在 🍪 Cookies 标签页导入 Cookie。", "Bilibili に未ログインです。🍪 Cookies タブで Cookie を読み込んでください。"),
    "Not logged in to YouTube — import cookies in the 🍪 Cookies tab.": (
        "未登录 YouTube——请在 🍪 Cookies 标签页导入 Cookie。", "YouTube に未ログインです。🍪 Cookies タブで Cookie を読み込んでください。"),
    "Not logged in to YouTube — import YouTube cookies in the 🍪 Cookies tab.": (
        "未登录 YouTube——请在 🍪 Cookies 标签页导入 YouTube Cookie。",
        "YouTube に未ログインです。🍪 Cookies タブで YouTube の Cookie を読み込んでください。"),
    "🔥 Hotspots for clipping": ("🔥 热点切片", "🔥 切り抜き用ホットスポット"),
    "Moments when chat, gifts and Super Chats spike well above this stream's usual activity, timed from "
    "the stream start so you can cut them from the recording. Covers messages received while this "
    "dashboard page is open.": (
        "弹幕、礼物和醒目留言明显高于本场平时水平的时刻，按开播后的时间标注，方便从录像中切片。"
        "只统计此仪表板页面打开期间收到的消息。",
        "チャット・ギフト・スーパーチャットが普段より大きく盛り上がった場面を、配信開始からの時間で示します。"
        "録画からの切り抜きに使えます。このダッシュボードを開いている間に受信したメッセージが対象です。",
    ),
    "Hotspots will appear once messages arrive.": ("收到消息后将显示热点。", "メッセージが届くとホットスポットが表示されます。"),
    "Time 0 (start of the recording)": ("时间零点（录像开始）", "0 秒の位置（録画の開始）"),
    "{site} stream start": ("{site} 开播时间", "{site} 配信開始"),
    "First message received": ("收到第一条消息时", "最初のメッセージ受信時"),
    "Custom clock time": ("自定义时刻", "時刻を指定"),
    "Clip times count from here. Pick the site whose recording you are cutting.": (
        "切片时间从这里开始计算。请选择你要剪辑的那个网站的录像。",
        "切り抜きの時間はここから数えます。切り抜く録画のサイトを選んでください。",
    ),
    "Recording started at": ("录像开始时刻", "録画開始時刻"),
    "Window (seconds)": ("统计窗口（秒）", "集計間隔（秒）"),
    "Sensitivity": ("灵敏度", "感度"),
    "How far above the usual activity a moment must be. Higher = fewer, bigger hotspots.": (
        "需要比平时活跃多少倍才算热点。越高 = 热点越少、越大。",
        "普段よりどれだけ盛り上がればホットスポットとみなすか。高いほど少なく大きな場面だけになります。",
    ),
    "Max hotspots": ("最多热点数", "最大ホットスポット数"),
    "Lead-in (seconds)": ("提前（秒）", "前余白（秒）"),
    "Chat reacts after the moment happens, so clips start this much earlier.": (
        "弹幕总是在事情发生之后才刷屏，所以切片会提前这么多秒开始。",
        "チャットは出来事の後に反応するので、切り抜きはこの秒数だけ早く始まります。",
    ),
    "Tail (seconds)": ("延后（秒）", "後余白（秒）"),
    "EDL frame rate": ("EDL 帧率", "EDL フレームレート"),
    "EDL timeline start": ("EDL 时间线起点", "EDL タイムライン開始"),
    "DaVinci Resolve timelines start at 01:00:00:00 by default.": (
        "DaVinci Resolve 的时间线默认从 01:00:00:00 开始。",
        "DaVinci Resolve のタイムラインは既定で 01:00:00:00 から始まります。",
    ),
    "No hotspots yet — chat hasn't spiked above its usual level. Try a lower sensitivity.": (
        "暂无热点——弹幕还没有明显高于平时水平。可以试试降低灵敏度。",
        "まだホットスポットはありません。チャットが普段より盛り上がっていません。感度を下げてみてください。",
    ),
    "Start": ("开始", "開始"),
    "End": ("结束", "終了"),
    "Length (s)": ("时长（秒）", "長さ（秒）"),
    "Peak": ("峰值", "ピーク"),
    "Clock time": ("实际时刻", "時刻"),
    "Heat": ("热度", "熱度"),
    "Messages": ("弹幕数", "メッセージ数"),
    "Gifts / SC": ("礼物 / SC", "ギフト / SC"),
    "Sites": ("网站", "サイト"),
    "Hot phrases": ("热词", "頻出ワード"),
    "⬇️ CSV (Excel)": ("⬇️ CSV（Excel）", "⬇️ CSV（Excel）"),
    "⬇️ Timestamps (.txt)": ("⬇️ 时间戳（.txt）", "⬇️ タイムスタンプ（.txt）"),
    "⬇️ Markers (.edl)": ("⬇️ 剪辑标记（.edl）", "⬇️ マーカー（.edl）"),
    "EDL: in DaVinci Resolve, put the recording on a timeline, then right-click the timeline in the "
    "Media Pool > Timelines > Import > Timeline Markers from EDL. Each hotspot becomes a red marker "
    "spanning the clip.": (
        "EDL：在 DaVinci Resolve 中把录像放到时间线上，然后在媒体池中右键该时间线 > 时间线 > 导入 > "
        "从 EDL 导入时间线标记。每个热点会成为一个覆盖整个片段的红色标记。",
        "EDL：DaVinci Resolve で録画をタイムラインに置き、メディアプールでそのタイムラインを右クリック > "
        "タイムライン > 読み込み > EDL からタイムラインマーカーを読み込み。各ホットスポットが区間付きの赤いマーカーになります。",
    ),
    "This server only lets browsers reach the dashboard's own address, so these overlay links open the "
    "dashboard in overlay-only mode (?view=overlay). If its background isn't transparent in OBS, add "
    "this to the Browser Source's Custom CSS: {css}": (
        "此服务器只开放仪表板本身的网址，因此这些叠加层链接会以仅叠加层模式（?view=overlay）打开仪表板。"
        "如果在 OBS 中背景不透明，请在浏览器来源的自定义 CSS 中加入：{css}",
        "このサーバーではダッシュボード自体のアドレスにしかアクセスできないため、これらのオーバーレイリンクは"
        "ダッシュボードをオーバーレイ専用モード（?view=overlay）で開きます。OBS で背景が透明にならない場合は、"
        "ブラウザソースのカスタム CSS に次を追加してください：{css}",
    ),
    "🕒 Chat time zone": ("🕒 弹幕时区", "🕒 チャットのタイムゾーン"),
    "Server time ({tz})": ("服务器时间（{tz}）", "サーバー時刻（{tz}）"),
    "{tz} (this browser)": ("{tz}（此浏览器）", "{tz}（このブラウザ）"),
    "Time zone for the times shown on chat messages.": ("弹幕消息上显示的时间所用的时区。", "チャットメッセージに表示する時刻のタイムゾーン。"),
    "Shows a translation under each chat message.": (
        "在每条弹幕消息下方显示翻译。",
        "各チャットメッセージの下に翻訳を表示します。",
    ),
    "Translate to": ("翻译为", "翻訳先"),
    "Show pinyin / furigana": ("显示拼音 / 振假名", "ピンイン／振り仮名を表示"),
    "Pinyin": ("拼音", "ピンイン"),
    "Furigana": ("振假名", "振り仮名"),
    "🔊 Text-to-Speech": ("🔊 语音朗读", "🔊 読み上げ"),
    "Enable TTS": ("启用语音朗读", "読み上げを有効化"),
    "Speech language": ("朗读语言", "読み上げ言語"),
    "Speech speed (WPM)": ("语速（WPM）", "読み上げ速度（WPM）"),
    "Speech volume": ("朗读音量", "読み上げ音量"),
    "Read chat messages": ("朗读弹幕", "チャットを読み上げ"),
    "Read gifts and Super Chats": ("朗读礼物和醒目留言", "ギフトとスーパーチャットを読み上げ"),
    "Speech uses this browser's voices. Click the page once if your browser blocks audio.": (
        "朗读使用此浏览器的语音。如果浏览器阻止播放，请先点击页面一次。",
        "このブラウザの音声で読み上げます。ブラウザが音声をブロックする場合は、ページを一度クリックしてください。",
    ),
    "Auto-detect": ("自动检测", "自動検出"),
    "Chinese (中文)": ("中文", "中国語"),
    "English": ("英语", "英語"),
    "Japanese (日本語)": ("日语", "日本語"),
    "Korean (한국어)": ("韩语", "韓国語"),
    "🟢 {site} live{detail} — {title}": (
        "🟢 {site} 直播中{detail} — {title}",
        "🟢 {site} 配信中{detail} — {title}",
    ),
    "🕒 {site} upcoming — {title}": ("🕒 {site} 即将开播 — {title}", "🕒 {site} 配信予定 — {title}"),
    "⚫ Stream ended — waiting for {username}": (
        "⚫ 直播已结束 — 正在等待 {username}",
        "⚫ 配信終了 — {username} を待機中",
    ),
    "⚫ Waiting for {username}": ("⚫ 正在等待 {username} 开播", "⚫ {username} の配信を待機中"),
    "{site}: checking status…": ("{site}：正在检查状态…", "{site}：状態を確認中…"),
    "{site}: {error}": ("{site}：{error}", "{site}：{error}"),
    "{site} listener: {error}": ("{site} 监听器：{error}", "{site} リスナー：{error}"),
    "checking status…": ("正在检查状态…", "状態を確認中…"),
    "couldn't fetch room status.": ("无法获取直播间状态。", "ルームの状態を取得できませんでした。"),
    "Chat listener {state}": ("弹幕监听器{state}", "チャットリスナー：{state}"),
    "connected": ("已连接", "接続済み"),
    "connecting/retrying": ("正在连接/重试", "接続中／再試行中"),
    "Waiting for messages…": ("等待弹幕…", "メッセージを待機中…"),
    "Speak on": ("朗读设备", "読み上げ先"),
    "This computer (Windows voices)": ("本机（Windows 语音）", "このPC（Windowsの音声）"),
    "This browser (device voices)": ("本浏览器（设备语音）", "このブラウザ（端末の音声）"),
    "Browser mode uses your device's own voices and only speaks while this page is open.": (
        "浏览器模式使用你设备自带的语音，仅在此页面打开时朗读。",
        "ブラウザモードは端末の音声を使い、このページを開いている間だけ読み上げます。",
    ),
    "🔈 Speaks with this device's voices while this page is open. Click anywhere on the page once so the browser allows sound.": (
        "🔈 在此页面打开时用本设备的语音朗读。请先在页面上任意点击一次，浏览器才允许播放声音。",
        "🔈 このページを開いている間、端末の音声で読み上げます。ブラウザが音声を許可するよう、ページを一度クリックしてください。",
    ),
    "⏹ TTS stopped · queue cleared": ("⏹ 已停止朗读 · 已清空队列", "⏹ 読み上げを停止 · キューをクリアしました"),
    "Language": ("语言", "言語"),
    "Auto-detect reads every message in its own language. Picking a language only reads chat written in that language.": (
        "自动检测会用每条消息自身的语言朗读全部消息。选择某种语言后，只朗读用该语言写的弹幕。",
        "自動検出ではすべてのメッセージをその言語で読み上げます。言語を選ぶと、その言語で書かれたチャットだけを読み上げます。",
    ),
    "Ignore emoji": ("忽略表情包", "絵文字を無視"),
    "Mute emoji": ("不读表情", "絵文字をミュート"),
    "Emoji": ("表情", "絵文字"),
    "Skip emoji-only messages and stickers, and don't read emoji inside messages.": (
        "跳过纯表情消息和表情包，并且不朗读消息中的表情。",
        "絵文字のみのメッセージやスタンプをスキップし、メッセージ内の絵文字も読み上げません。",
    ),
    "Read translated chat": ("朗读翻译后的弹幕", "翻訳したチャットを読み上げ"),
    "Translated": ("译文", "翻訳"),
    "Read chat translations": ("阅读弹幕译文", "チャットの翻訳を読み上げ"),
    "Read Super Chat translations": ("阅读醒目留言译文", "スーパーチャットの翻訳を読み上げ"),
    "Read translated Super Chats": ("朗读翻译后的醒目留言", "翻訳したスーパーチャットを読み上げ"),
    "When the TTS language is Auto-detect or matches \"Translate to\" (Translation section), Super Chat "
    "messages are read translated into that language. Gift names are always read as they are.": (
        "当 TTS 语言为自动检测，或与「翻译为」语言（翻译设置）相同时，醒目留言会翻译成该语言后朗读。礼物名称始终按原样朗读。",
        "TTS の言語が自動検出、または「翻訳先」（翻訳セクション）と同じ場合、スーパーチャットのメッセージをその言語に翻訳して読み上げます。ギフト名は常にそのまま読み上げます。",
    ),
    "Choose what is read with 🔊 / 🔇 at the top of each list (Gifts & Super Chats, Chat, Joins). "
    "Gifts & Super Chats are read first, in any language.": (
        "在每个列表（礼物和醒目留言、弹幕、进场）顶部用 🔊 / 🔇 选择要朗读的内容。礼物和醒目留言无论语言都会优先朗读。",
        "各リスト（ギフトとスーパーチャット、チャット、入室）の上の 🔊 / 🔇 で読み上げる内容を選べます。"
        "ギフトとスーパーチャットは言語に関係なく優先して読み上げます。",
    ),
    "🔊 Read aloud": ("🔊 朗读", "🔊 読み上げ"),
    "🔇 Muted": ("🔇 不朗读", "🔇 読み上げない"),
    "Mute": ("静音", "ミュート"),
    "Unmute": ("取消静音", "ミュート解除"),
    "Text-to-speech reads this list. Click to mute it.": (
        "语音朗读会读这个列表。点击可静音。",
        "このリストを読み上げます。クリックするとミュートします。",
    ),
    "Text-to-speech doesn't read this list. Click to read it aloud.": (
        "语音朗读不会读这个列表。点击可开启朗读。",
        "このリストは読み上げません。クリックすると読み上げます。",
    ),
    "When the TTS language is Auto-detect or matches \"Translate to\" (Translation section), every chat "
    "message is read translated into that language. Otherwise messages are read in their original language.": (
        "当 TTS 语言为自动检测，或与「翻译为」语言（翻译设置）相同时，所有弹幕都会翻译成该语言后朗读；否则按原文语言朗读。",
        "TTS の言語が自動検出、または「翻訳先」（翻訳セクション）と同じ場合、すべてのチャットをその言語に翻訳して読み上げます。異なる場合は元の言語で読み上げます。",
    ),
    "⚠️ Not active: set the TTS language to Auto-detect or to the same language as \"Translate to\" ({target}).": (
        "⚠️ 未生效：请把 TTS 语言设为自动检测，或与「翻译为」相同的语言（{target}）。",
        "⚠️ 無効：TTS の言語を自動検出、または「翻訳先」と同じ言語（{target}）にしてください。",
    ),
    "Don't read usernames": ("不朗读用户名", "ユーザー名を読み上げない"),
    "Mute username": ("不读用户名", "ユーザー名をミュート"),
    "Username": ("用户名", "ユーザー名"),
    "Reads only the message text. Gifts and Super Chats still say who sent them.": (
        "只朗读消息内容。礼物和醒目留言仍会说出发送者。",
        "メッセージ本文のみを読み上げます。ギフトとスーパーチャットは送り主の名前も読み上げます。",
    ),
    "▶ Test voice": ("▶ 试听", "▶ 音声テスト"),
    "Smaller text ({p}%)": ("缩小文字（{p}%）", "文字を小さく（{p}%）"),
    "Bigger text ({p}%)": ("放大文字（{p}%）", "文字を大きく（{p}%）"),
    "⏭ Skip": ("⏭ 跳过", "⏭ スキップ"),
    "⏹ Stop TTS": ("⏹ 停止朗读", "⏹ 読み上げ停止"),
    "Stop reading the current message and go on to the next one.": (
        "停止朗读当前这条，继续读下一条。",
        "今読んでいるメッセージを止めて、次へ進みます。",
    ),
    "Stop reading now and drop all queued messages. New chat is still read.": (
        "立即停止朗读并清空等待中的消息。之后的新弹幕仍会朗读。",
        "すぐに読み上げを止め、待機中のメッセージを全て破棄します。新しいチャットは引き続き読み上げます。",
    ),
    "⏹ TTS stopped · {n} queued message(s) dropped": (
        "⏹ 已停止朗读 · 丢弃了 {n} 条等待中的消息",
        "⏹ 読み上げを停止 · 待機中の {n} 件を破棄",
    ),
    "⏭ Skipped the current message": ("⏭ 已跳过当前消息", "⏭ 現在のメッセージをスキップしました"),
    "Speed (WPM)": ("语速（WPM）", "速度（WPM）"),
    "Volume": ("音量", "音量"),
    "🙈 Hide": ("🙈 隐藏", "🙈 非表示"),
    "👁️ Show": ("👁️ 显示", "👁️ 表示"),
    "Max messages displayed": ("最多显示消息数", "最大表示メッセージ数"),
    "🗑️ Clear chat history": ("🗑️ 清空弹幕记录", "🗑️ チャット履歴を消去"),
    # Option labels from src modules
    "Auto-detect": ("自动检测", "自動検出"),
    "Chinese (中文)": ("中文", "中国語（中文）"),
    "Japanese (日本語)": ("日语（日本語）", "日本語"),
    "Chinese (简体中文)": ("简体中文", "中国語（简体中文）"),
    "Chinese (繁體中文)": ("繁體中文", "中国語（繁體中文）"),
    "Korean (한국어)": ("韩语（한국어）", "韓国語（한국어）"),
    "English": ("英语（English）", "英語（English）"),
    "Auto (pinyin for Chinese, furigana for Japanese)": (
        "自动（中文用拼音，日语用振假名）",
        "自動（中国語はピンイン、日本語は振り仮名）",
    ),
    "Pinyin": ("拼音", "ピンイン"),
    "Furigana": ("振假名", "振り仮名"),
    "Pinyin + Furigana": ("拼音 + 振假名", "ピンイン + 振り仮名"),
    "Off": ("关闭", "オフ"),
    # ── Chat rendering ───────────────────────────────────────────────────────
    "Block this user (hides their messages; saved permanently)": (
        "屏蔽该用户（隐藏其消息，永久保存）", "このユーザーをブロック（メッセージを非表示にし、永続的に保存）"),
    "Read this message aloud": ("朗读这条消息", "このメッセージを読み上げる"),
    "translating…": ("翻译中…", "翻訳中…"),
    # ── Tabs ─────────────────────────────────────────────────────────────────
    "💬 Chat": ("💬 弹幕", "💬 チャット"),
    "📡 Stream Monitoring": ("📡 直播监控", "📡 配信モニタリング"),
    "🎬 OBS": ("🎬 OBS", "🎬 OBS"),
    "📊 Analytics": ("📊 数据分析", "📊 分析"),
    "🛡️ Filters": ("🛡️ 过滤", "🛡️ フィルター"),
    "Navigation": ("页面导航", "ナビゲーション"),
    "A room is being monitored. Switch to 💬 Chat in the top bar to view live messages.": (
        "已有直播间正在监听，请切换到顶栏的 💬 弹幕 页面观看实时弹幕。",
        "配信ルームを受信中です。上部バーの 💬 チャット に切り替えると、リアルタイムのメッセージを確認できます。",
    ),
    "Scroll to latest": ("滚动到最新消息", "最新メッセージへスクロール"),
    "Page": ("页面", "ページ"),
    "🍪 Cookies": ("🍪 Cookies", "🍪 Cookie"),
    # ── Chat tab ─────────────────────────────────────────────────────────────
    "Blocked {author} — select 🛡️ Filters in the sidebar to unblock": (
        "已屏蔽 {author}——可从左侧栏选择 🛡️ 过滤以取消屏蔽",
        "{author} をブロックしました（サイドバーから 🛡️ フィルターを選択して解除できます）",
    ),
    "Saved to chat_filters.json and kept after restarting the app.": (
        "保存在 chat_filters.json，重启应用后仍然有效。", "chat_filters.json に保存され、アプリを再起動しても保持されます。"),
    "Any platform": ("任意平台", "全プラットフォーム"),
    "by name": ("按名称", "名前で"),
    "Unblock": ("取消屏蔽", "ブロック解除"),
    "Waits for the channel to go live, then reads its chat automatically.": (
        "等待频道开播，然后自动读取弹幕。", "チャンネルの配信開始を待ち、自動でチャットを読み込みます。"),
    "👀 Watching {name} — not live yet": ("👀 正在监视 {name}——尚未开播", "👀 {name} を監視中 — まだ配信していません"),
    "👀 Watching {name} — stream scheduled: {title}": (
        "👀 正在监视 {name}——已预定直播：{title}", "👀 {name} を監視中 — 配信予定: {title}"),
    "Checks every {s}s · last checked {time}": ("每 {s} 秒检查一次 · 上次检查 {time}", "{s} 秒ごとに確認 · 最終確認 {time}"),
    "Live now: {title}": ("正在直播：{title}", "配信中: {title}"),
    "{channel} is live — reading chat": ("{channel} 开播了——正在读取弹幕", "{channel} が配信開始 — チャットを読み込み中"),
    "The YouTube stream ended — watching the channel for the next one.": (
        "YouTube 直播已结束——继续监视频道等待下一场。", "YouTube の配信が終了しました — 次の配信に備えてチャンネルを監視します。"),
    "Watching the channel — it isn't live yet.": ("正在监视频道——尚未开播。", "チャンネルを監視中 — まだ配信していません。"),
    "Channel not found.": ("找不到该频道。", "チャンネルが見つかりません。"),
    "Send to": ("发送到", "送信先"),
    "Both": ("两者", "両方"),
    "Start the YouTube listener first.": ("请先启动 YouTube 监听。", "先に YouTube 受信を開始してください。"),
    "Start the Bilibili listener first.": ("请先启动 B站监听。", "先に Bilibili のリスナーを開始してください。"),
    "Start the MissEvan listener first.": ("请先启动猫耳FM监听。", "先に MissEvan のリスナーを開始してください。"),
    "Enter a Bilibili room ID first.": ("请先输入 B站房间号。", "先に Bilibili のルームIDを入力してください。"),
    "Enter a MissEvan room ID first.": ("请先输入猫耳FM 房间号。", "先に MissEvan のルームIDを入力してください。"),
    "Notify me when a stream goes live": ("开播时通知我", "配信開始時に通知"),
    "While this dashboard is open, show a pop-up (and a desktop notification, if allowed) "
    "when the YouTube channel/stream, Bilibili room or MissEvan room below goes live.": (
        "保持此仪表板打开时，如果下方的 YouTube 频道/直播、B站房间或猫耳FM 房间开播，则显示弹窗（如已授权，也发送桌面通知）。",
        "このダッシュボードを開いている間、下記の YouTube チャンネル／配信、Bilibili ルーム、MissEvan ルームが配信を開始するとポップアップで通知します"
        "（許可されている場合はデスクトップ通知も表示）。",
    ),
    "🔔 Allow desktop notifications": ("🔔 允许桌面通知", "🔔 デスクトップ通知を許可"),
    "🔔 Desktop notifications on": ("🔔 桌面通知已开启", "🔔 デスクトップ通知オン"),
    "{site} is live": ("{site} 开播了", "{site} が配信を開始しました"),
    "{site} is live: {title}": ("{site} 开播了：{title}", "{site} が配信を開始しました: {title}"),
    "Open live stream": ("打开直播间", "ライブ配信を開く"),
    "Tick at least one site to send to.": ("请至少勾选一个发送平台。", "送信先を1つ以上選択してください。"),
    "Sent to {site} ✓": ("已发送到 {site} ✓", "{site} に送信しました ✓"),
    "Send a message": ("发送弹幕和留言", "コメントを送信"),
    "Expand or collapse the message composer.": (
        "展开或收起弹幕和留言输入区。",
        "コメント入力欄を展開／折りたたみます。",
    ),
    "Message": ("消息", "メッセージ"),
    "Type a message…": ("输入消息…", "メッセージを入力…"),
    "Send": ("发送", "送信"),
    "Chat": ("弹幕", "チャット"),
    "Advanced mode": ("高级模式", "詳細モード"),
    "Live transcription": ("实时转录", "ライブ文字起こし"),
    "Latest three transcription segments.": ("显示最近 3 条转录。", "最新の文字起こしを3件表示します。"),
    "Start live transcription in the Transcription tab to see recent speech here.": (
        "请在“转录”标签页启动实时转录，此处将显示最近语音。",
        "「文字起こし」タブでライブ文字起こしを開始すると、ここに最近の発話が表示されます。",
    ),
    "Gifts & Super Chats": ("礼物和醒目留言", "ギフトとスーパーチャット"),
    "Total profit (session): {amount}": ("累计收益：{amount}", "セッション中の合計収益: {amount}"),
    "Total received: {amount}": ("累计收到：{amount}", "受取合計：{amount}"),
    "{n} to thank": ("{n} 条待感谢", "未お礼 {n} 件"),
    "{n} total": ("共 {n} 条", "合計 {n} 件"),
    "🙏 Mark all thanked": ("🙏 全部标为已感谢", "🙏 すべてお礼済みにする"),
    "Unthanked only": ("仅显示未感谢", "未お礼のみ"),
    "Unthanked": ("未感谢", "未お礼"),
    "Show only gifts and Super Chats that haven't been thanked yet.": (
        "只显示尚未标记为已感谢的礼物和醒目留言。",
        "まだお礼済みにしていないギフトとスーパーチャットだけを表示します。",
    ),
    "No unthanked gifts or Super Chats.": ("没有待感谢的礼物或醒目留言。", "未お礼のギフトやスーパーチャットはありません。"),
    "No gifts or Super Chats yet.": ("还没有礼物或醒目留言。", "まだギフトやスーパーチャットはありません。"),
    "Joins": ("进场", "入室"),
    "{name} entered": ("{name} 进入了", "{name} が入室しました"),
    "Show all arrivals": ("显示全部进场", "すべての入室を表示"),
    "No one has joined yet.": ("还没有人进场。", "まだ誰も入室していません。"),
    "Show or hide viewers entering the room.": ("显示或隐藏进场的观众。", "入室した視聴者を表示／非表示にします。"),
    "Chat text size": ("弹幕文字大小", "チャット文字サイズ"),
    "💬 Feed display": ("💬 列表显示", "💬 フィード表示"),
    "Message order": ("消息顺序", "メッセージの順序"),
    "Newest at top": ("最新在上", "新しい順（上）"),
    "Newest at bottom": ("最新在下", "新しい順（下）"),
    "◫ 2 columns": ("◫ 2 栏", "◫ 2 列"),
    "☰ 1 column": ("☰ 1 栏", "☰ 1 列"),
    "Use ▲ ▼ on each list to change its position, and ◀ ▶ to move it to the other column.": (
        "用各列表上的 ▲ ▼ 调整位置，◀ ▶ 移到另一栏。",
        "各リストの ▲ ▼ で位置を変更し、◀ ▶ でもう一方の列へ移動します。"),
    "Move up": ("上移", "上へ移動"),
    "Move down": ("下移", "下へ移動"),
    "Drag to reorder": ("拖动以重新排序", "ドラッグして並べ替え"),
    "Move to the left column": ("移到左栏", "左の列へ移動"),
    "Move to the right column": ("移到右栏", "右の列へ移動"),
    "Thanked": ("已感谢", "お礼済み"),
    "Mark as thanked": ("标为已感谢", "お礼済みにする"),
    "Undo: mark as not thanked yet": ("撤销：标为未感谢", "取り消し：未お礼に戻す"),
    "Auto-refreshes every {s}s · {n} messages shown": (
        "每 {s} 秒自动刷新 · 显示 {n} 条消息",
        "{s} 秒ごとに自動更新 · {n} 件表示",
    ),
    # ── Stream status tab ────────────────────────────────────────────────────
    "Enter a stream URL above to see its status.": ("在上方输入直播 URL 以查看状态。", "上に配信 URL を入力するとステータスが表示されます。"),
    "Status needs a stream URL or video ID (a raw chat ID has no video info).": (
        "需要直播 URL 或视频 ID 才能显示状态（弹幕 ID 不包含视频信息）。",
        "状況の表示には配信 URL または動画 ID が必要です（チャット ID には動画情報がありません）。",
    ),
    "That video is not a live stream.": ("该视频不是直播。", "この動画はライブ配信ではありません。"),
    "🟢 Live": ("🟢 直播中", "🟢 配信中"),
    "🕒 Upcoming": ("🕒 即将开始", "🕒 配信予定"),
    "⚫ Ended": ("⚫ 已结束", "⚫ 終了"),
    "⚫ Offline": ("⚫ 未开播", "⚫ オフライン"),
    "📼 Playback": ("📼 轮播中", "📼 再放送中"),
    "Unknown": ("未知", "不明"),
    "Channel: {channel}": ("频道：{channel}", "チャンネル：{channel}"),
    "Viewers": ("观众", "視聴者"),
    "Live since: {t}": ("开播时间：{t}", "配信開始：{t}"),
    "Scheduled: {t}": ("预定时间：{t}", "予定：{t}"),
    "Enter a room ID above to see its status.": ("在上方输入房间号以查看状态。", "上にルーム ID を入力するとステータスが表示されます。"),
    "Could not fetch room info.": ("无法获取房间信息。", "ルーム情報を取得できません。"),
    "Streamer: {name}": ("主播：{name}", "配信者：{name}"),
    "Category: {area} › {sub}": ("分区：{area} › {sub}", "カテゴリ：{area} › {sub}"),
    # ── OBS tab ──────────────────────────────────────────────────────────────
    "⚠️ OBS is not connected: obsws-python is not installed. Run `pip install obsws-python`.": (
        "⚠️ OBS 未连接：未安装 obsws-python。请运行 `pip install obsws-python`。",
        "⚠️ OBS に接続されていません：obsws-python がインストールされていません。`pip install obsws-python` を実行してください。",
    ),
    "⚠️ OBS is not connected: OBS_PASSWORD is not set in .env.": (
        "⚠️ OBS 未连接：.env 中未设置 OBS_PASSWORD。",
        "⚠️ OBS に接続されていません：.env に OBS_PASSWORD が設定されていません。",
    ),
    "⚠️ OBS at {addr} refused the login — check OBS_PASSWORD. ({detail})": (
        "⚠️ {addr} 上的 OBS 拒绝登录——请检查 OBS_PASSWORD。（{detail}）",
        "⚠️ {addr} の OBS がログインを拒否しました — OBS_PASSWORD を確認してください。（{detail}）",
    ),
    "⚠️ OBS is not connected: nothing answered at {addr}.": (
        "⚠️ OBS 未连接：{addr} 没有响应。",
        "⚠️ OBS に接続されていません：{addr} から応答がありません。",
    ),
    "Is OBS running with its WebSocket server enabled? OBS_HOST is resolved on the computer "
    "running this dashboard — if that's a server, `localhost` means the server itself. Set "
    "OBS_HOST to the address of the PC running OBS, reachable from the server (same network, "
    "VPN such as Tailscale, or a port forward), and allow port {port} in that PC's firewall.": (
        "OBS 是否正在运行并已启用 WebSocket 服务器？OBS_HOST 是在运行本仪表板的电脑上解析的——如果它运行在服务器上，"
        "`localhost` 指的是服务器本身。请把 OBS_HOST 设为运行 OBS 的电脑地址，并确保服务器能访问它（同一网络、"
        "Tailscale 等 VPN 或端口转发），同时在该电脑的防火墙中放行端口 {port}。",
        "OBS は起動していて WebSocket サーバーが有効になっていますか？OBS_HOST はこのダッシュボードを動かしているコンピューターで"
        "解決されます — サーバーで動かしている場合、`localhost` はサーバー自身を指します。OBS_HOST を OBS を動かしている PC の"
        "アドレスにし、サーバーから届くようにしてください（同じネットワーク、Tailscale などの VPN、またはポート転送）。"
        "その PC のファイアウォールでポート {port} を許可してください。",
    ),
    "Setup instructions": ("设置说明", "設定手順"),
    "obs_setup_md": (
        """
1. 打开 OBS → **工具 → WebSocket 服务器设置**
2. 启用 WebSocket 服务器
3. 设置密码并记下端口（默认 4455）
4. 添加到 `.env`：
   ```
   OBS_HOST=localhost
   OBS_PORT=4455
   OBS_PASSWORD=your_password
   ```
""",
        """
1. OBS を開き **ツール → WebSocket サーバー設定**
2. WebSocket サーバーを有効にする
3. パスワードを設定し、ポートを控える（既定 4455）
4. `.env` に追加：
   ```
   OBS_HOST=localhost
   OBS_PORT=4455
   OBS_PASSWORD=your_password
   ```
""",
    ),
    "Dropped Frames": ("丢帧", "ドロップフレーム"),
    "🔴 Stream": ("🔴 推流", "🔴 配信"),
    "Streaming is LIVE": ("正在直播", "配信中です"),
    "⏹ Stop Stream": ("⏹ 停止推流", "⏹ 配信を停止"),
    "Not streaming": ("未在推流", "配信していません"),
    "▶️ Start Stream": ("▶️ 开始推流", "▶️ 配信を開始"),
    "⏺ Recording": ("⏺ 录制", "⏺ 録画"),
    "Recording in progress": ("正在录制", "録画中"),
    "⏹ Stop Recording": ("⏹ 停止录制", "⏹ 録画を停止"),
    "Not recording": ("未在录制", "録画していません"),
    "▶️ Start Recording": ("▶️ 开始录制", "▶️ 録画を開始"),
    "🎭 Scenes & Sources": ("🎭 场景与来源", "🎭 シーンとソース"),
    "Active scene": ("当前场景", "アクティブシーン"),
    "Sources in selected scene:": ("所选场景中的来源：", "選択中シーンのソース："),
    # ── Analytics tab ────────────────────────────────────────────────────────
    "📊 Stream Analytics": ("📊 直播数据分析", "📊 配信分析"),
    "Viewer Count Over Time": ("观众数变化", "視聴者数の推移"),
    "Time": ("时间", "時刻"),
    "Viewer history will appear here once streaming starts.": (
        "开播后将在此显示观众数历史。",
        "配信が始まると視聴者数の履歴がここに表示されます。",
    ),
    "Total messages": ("消息总数", "メッセージ総数"),
    "YouTube messages": ("YouTube 消息", "YouTube メッセージ"),
    "Bilibili danmaku": ("B站弹幕", "Bilibili 弾幕"),
    "Super Chats / SC": ("醒目留言 / SC", "スーパーチャット / SC"),
    "Message Rate (per minute)": ("消息速率（每分钟）", "メッセージ数（毎分）"),
    "Messages per Minute": ("每分钟消息数", "1分あたりのメッセージ数"),
    "Top Chatters": ("发言排行", "発言ランキング"),
    "🎁 Gifts and Super Chats by site": ("🎁 各平台礼物和醒目留言", "🎁 サイト別ギフト・スーパーチャット"),
    "Revenue is shown in original currencies; different currencies are not converted or combined.": (
        "收益按平台原始币种显示，不同币种不会换算或合并。",
        "収益は各サイトの通貨で表示し、異なる通貨は換算・合算しません。",
    ),
    "Gift count": ("礼物数量", "ギフト数"),
    "Gift revenue": ("礼物收益", "ギフト収益"),
    "Super Chat count": ("醒目留言数量", "スーパーチャット数"),
    "Super Chat revenue": ("醒目留言收益", "スーパーチャット収益"),
    "🎁 Gift Leaderboard": ("🎁 礼物榜", "🎁 ギフトランキング"),
    "Top supporters from gifts, Super Chats and memberships received while this dashboard is open. Amounts in "
    "different currencies aren't added together: each site is ranked by its most used currency.": (
        "统计本页面打开期间收到的礼物、醒目留言（SC）和会员。不同币种的金额不会相加：每个网站按最常用的币种排名。",
        "このダッシュボードを開いている間に届いたギフト・スーパーチャット・メンバーシップの上位支援者です。"
        "通貨の異なる金額は合算せず、サイトごとに最も多い通貨で順位を付けます。"),
    "The gift leaderboard will appear once gifts or Super Chats arrive.": (
        "收到礼物或醒目留言后将显示礼物榜。", "ギフトやスーパーチャットが届くとギフトランキングが表示されます。"),
    "User": ("用户", "ユーザー"),
    "Gifts": ("次数", "回数"),
    "Total": ("总额", "合計"),
    "Chat stats will appear once messages arrive.": ("收到消息后将显示弹幕统计。", "メッセージが届くとチャット統計が表示されます。"),
    "🛡️ Filtered / blocked messages": ("🛡️ 已过滤 / 屏蔽的消息", "🛡️ フィルター / ブロックされたメッセージ"),
    "No blocked messages.": ("没有被屏蔽的消息。", "ブロックされたメッセージはありません。"),
    "🖥️ Server resources": ("🖥️ 服务器资源", "🖥️ サーバーリソース"),
    "Measured on the computer or server running this dashboard ({host}), not the one you're browsing "
    "from. Shared by everyone viewing the dashboard; updates with the page.": (
        "在运行此仪表板的电脑或服务器上测量（{host}），而不是你正在浏览的这台设备。所有查看仪表板的人看到的都一样，随页面一起更新。",
        "このダッシュボードを動かしているパソコン／サーバー（{host}）で計測しています。閲覧中の端末ではありません。"
        "ダッシュボードを見ている全員で共通で、ページと一緒に更新されます。",
    ),
    "Measuring… numbers appear after the next refresh.": ("正在测量……下次刷新后显示数据。", "計測中… 次の更新で数値が表示されます。"),
    "App CPU": ("应用 CPU", "アプリ CPU"),
    "App RAM": ("应用内存", "アプリのメモリ"),
    "App RAM (MB)": ("应用内存 (MB)", "アプリのメモリ (MB)"),
    "Server CPU": ("服务器 CPU", "サーバー CPU"),
    "Server RAM": ("服务器内存", "サーバーのメモリ"),
    "Network ↓": ("网络 ↓", "ネットワーク ↓"),
    "Network ↑": ("网络 ↑", "ネットワーク ↑"),
    "{n} threads": ("{n} 个线程", "スレッド {n} 個"),
    "Share of all the CPUs this app may use (the container's limit, if any).": (
        "占本应用可用全部 CPU 的比例（如在容器中，按容器的限制计算）。",
        "このアプリが使える CPU 全体に対する割合（コンテナでは、その上限に対して）。",
    ),
    "Whole machine, including other programs. Not available inside a container.": (
        "整台机器，包括其他程序。在容器中不可用。",
        "マシン全体（ほかのプログラムを含む）。コンテナ内では表示できません。",
    ),
    "The container's memory limit when it has one.": ("如在容器中且有内存限制，则显示该限制。", "コンテナにメモリ上限がある場合はその上限。"),
    "Total received: {n}": ("累计接收：{n}", "受信合計：{n}"),
    "Total sent: {n}": ("累计发送：{n}", "送信合計：{n}"),
    "Network is the whole machine's (or container's) traffic; the operating system doesn't count "
    "it per program.": (
        "网络为整台机器（或容器）的流量；操作系统不按程序统计。",
        "ネットワークはマシン（またはコンテナ）全体の通信量です。OS はプログラムごとには数えません。",
    ),
    # ── Sidebar filters ──────────────────────────────────────────────────────
    "🛡️ Chat Filters": ("🛡️ 弹幕过滤", "🛡️ チャットフィルター"),
    "Keyword / Regex Block Patterns": ("关键词 / 正则屏蔽规则", "キーワード / 正規表現ブロック"),
    "Each pattern is a Python regex (case-insensitive by default).": (
        "每条规则都是 Python 正则表达式（默认不区分大小写）。",
        "各パターンは Python の正規表現です（既定で大文字小文字を区別しません）。",
    ),
    "No keyword filters.": ("没有关键词过滤。", "キーワードフィルターはありません。"),
    "New pattern (regex)": ("新规则（正则）", "新しいパターン（正規表現）"),
    "Add": ("添加", "追加"),
    "Allow Patterns (override block)": ("允许规则（优先于屏蔽）", "許可パターン（ブロックより優先）"),
    "New allow pattern": ("新允许规则", "新しい許可パターン"),
    "Add allow pattern": ("添加允许规则", "許可パターンを追加"),
    "Blocked Users": ("已屏蔽用户", "ブロック中のユーザー"),
    "No blocked users.": ("没有被屏蔽的用户。", "ブロック中のユーザーはいません。"),
    "Block by user ID / channel ID": ("按用户 ID / 频道 ID 屏蔽", "ユーザー ID / チャンネル ID でブロック"),
    "Block": ("屏蔽", "ブロック"),
    "Read": ("朗读", "読み上げ"),
    "Thank": ("感谢", "お礼する"),
    "Copy": ("复制", "コピー"),
    "Memory log": ("内存日志", "メモリログ"),
    # ── Overlay tab ──────────────────────────────────────────────────────────
    "🖥️ Chat Overlay": ("🖥️ 弹幕叠加层", "🖥️ チャットオーバーレイ"),
    "Use the overlay URL in OBS as a **Browser Source** to show a transparent chat on stream.": (
        "在 OBS 中将叠加层 URL 添加为**浏览器来源**，即可在直播画面显示透明弹幕框。",
        "OBS でオーバーレイ URL を**ブラウザソース**として追加すると、配信画面に透過チャットを表示できます。",
    ),
    "**How to use**: Add a Browser Source in OBS pointing to `{url}`. "
    "Keep the dashboard open for live updates.": (
        "**使用方法**：在 OBS 中添加指向 `{url}` 的浏览器来源。"
        "保持仪表板打开以接收实时更新。",
        "**使い方**：OBS のブラウザソースに `{url}` を設定してください。"
        "ライブ更新にはダッシュボードを開いたままにしてください。",
    ),
    "Overlay channel": ("叠加层频道", "オーバーレイチャンネル"),
    "Sites on this overlay": ("此叠加层显示的网站", "このオーバーレイに表示するサイト"),
    "Show only some sites' chat — e.g. one Browser Source per site. Adds ?site=… to the overlay URL; leave all selected (or empty) for every site.": (
        "只显示部分网站的弹幕——例如每个网站一个浏览器源。会在叠加层网址中加入 ?site=…；全部选中（或留空）则显示所有网站。",
        "一部のサイトのチャットだけを表示します（例：サイトごとにブラウザソースを 1 つ）。オーバーレイ URL に ?site=… を追加します。すべて選択（または空）ですべてのサイトを表示します。",
    ),
    "Each dashboard user can pick their own channel name so their overlays don't overwrite each other. Letters, digits, - and _ only.": (
        "每位仪表板用户可使用自己的频道名，避免叠加层互相覆盖。仅限字母、数字、- 和 _。",
        "ダッシュボードの利用者ごとに別のチャンネル名を使うと、オーバーレイが互いに上書きされません。英数字・-・_ のみ。",
    ),
    "The overlay only accepts connections from this computer. If OBS runs on another machine, set OVERLAY_HOST=0.0.0.0 in .env and restart.": (
        "叠加层仅接受本机连接。若 OBS 在其他电脑上运行，请在 .env 中设置 OVERLAY_HOST=0.0.0.0 并重启。",
        "オーバーレイはこのコンピューターからの接続のみ受け付けます。OBS が別のマシンで動いている場合は .env に OVERLAY_HOST=0.0.0.0 を設定して再起動してください。",
    ),
    "This overlay URL uses the address you opened the dashboard with ({host}), but the overlay only accepts connections from this computer. Set OVERLAY_HOST=0.0.0.0 in .env and restart so OBS can load it.": (
        "此叠加层网址使用你打开仪表板时的地址（{host}），但叠加层仅接受本机连接。请在 .env 中设置 OVERLAY_HOST=0.0.0.0 并重启，OBS 才能加载。",
        "このオーバーレイ URL はダッシュボードを開いたアドレス（{host}）を使いますが、オーバーレイはこのコンピューターからの接続のみ受け付けます。OBS で読み込めるよう .env に OVERLAY_HOST=0.0.0.0 を設定して再起動してください。",
    ),
    "Couldn't start the chat overlay on port {port}: {err}": (
        "无法在端口 {port} 启动弹幕叠加层：{err}",
        "ポート {port} でチャットオーバーレイを起動できません：{err}",
    ),
    "Custom overlay message (shown permanently on stream)": (
        "自定义叠加消息（常驻显示在直播画面）",
        "カスタムオーバーレイメッセージ（配信画面に常時表示）",
    ),
    "Show custom overlay message": ("显示自定义叠加消息", "カスタムメッセージを表示"),
    "Show usernames in OBS overlay": ("在 OBS 叠加层显示用户名", "OBS オーバーレイにユーザー名を表示"),
    "Pinyin / furigana in OBS overlay": ("OBS 叠加层注音（拼音 / 振假名）", "OBS オーバーレイの読み仮名（ピンイン／振り仮名）"),
    "Shows pinyin / furigana above Chinese characters in the overlay's Super Chats, gifts and chat, and in their "
    "translations. Viewers see it too, and each line gets taller, so fewer messages fit. Adds ruby= to the "
    "standalone overlay links.": (
        "在叠加层的醒目留言、礼物和弹幕（及其译文）的汉字上方显示拼音 / 振假名。观众也会看到，而且每行会变高，"
        "能显示的消息会变少。独立叠加层链接会加上 ruby=。",
        "オーバーレイのスーパーチャット・ギフト・チャット（とその翻訳）の漢字の上にピンイン／振り仮名を表示します。"
        "視聴者にも見え、各行が高くなるので表示できるメッセージは減ります。単独オーバーレイのリンクに ruby= が付きます。",
    ),
    "Messages shown in OBS overlay": ("OBS 叠加层显示的消息数", "OBS オーバーレイに表示するメッセージ数"),
    "Super Chats & gifts shown in OBS overlay": ("OBS 叠加层显示的醒目留言和礼物数", "OBS オーバーレイに表示するスーパーチャット・ギフト数"),
    "How many the \"Super Chats & gifts only\" link shows. In the \"All\" link, Super Chats, gifts and memberships appear in the chat in the order they arrived, within its message count. Set to 0 to hide them.": (
        "「仅醒目留言和礼物」链接显示的数量。在「全部」链接中，醒目留言、礼物和会员按到达顺序显示在弹幕里，计入消息数。设为 0 则隐藏。",
        "「スーパーチャットとギフトのみ」リンクで表示する数。「すべて」リンクでは、スーパーチャット・ギフト・メンバーシップが届いた順にチャット内に表示され、メッセージ数に含まれます。0 で非表示。",
    ),
    "Recent Chat Preview (last {n} messages)": ("最近弹幕预览（最后 {n} 条）", "最近のチャットプレビュー（最新 {n} 件）"),
    # ── Cookies tab ──────────────────────────────────────────────────────────
    "🍪 Import login cookies": ("🍪 导入登录 Cookie", "🍪 ログイン Cookie をインポート"),
    "🧭 Browser on this computer": ("🧭 本机浏览器", "🧭 このパソコンのブラウザ"),
    "📋 Paste / upload cookies": ("📋 粘贴 / 上传 Cookie", "📋 Cookie を貼り付け / アップロード"),
    "Source": ("来源", "取得元"),
    "Use Paste / upload when the app runs on another computer or a server, "
    "where it can't see your browser.": (
        "当应用运行在其他电脑或服务器上、无法访问你的浏览器时，请使用粘贴 / 上传。",
        "アプリが別のパソコンやサーバーで動いていてブラウザにアクセスできない場合は、貼り付け / アップロードを使ってください。",
    ),
    "In your own browser, export the site's cookies with an extension such as "
    "\"Get cookies.txt LOCALLY\" or \"Cookie-Editor\" (Export → JSON or Netscape), or copy the "
    "Cookie request header from DevTools (F12 → Network → any request to the site). "
    "Then click 📋 Paste from clipboard — the site is detected and the cookies are checked right away.": (
        "在你自己的浏览器中，用 \"Get cookies.txt LOCALLY\" 或 \"Cookie-Editor\" 等扩展导出该网站的 Cookie"
        "（导出为 JSON 或 Netscape 格式），或从开发者工具复制 Cookie 请求头（F12 → 网络 → 任意发往该网站的请求）。"
        "然后点击 📋 从剪贴板粘贴——会自动识别网站并立即检查 Cookie。",
        "自分のブラウザで \"Get cookies.txt LOCALLY\" や \"Cookie-Editor\" などの拡張機能を使ってサイトの Cookie を"
        "エクスポートするか（JSON または Netscape 形式）、開発者ツールから Cookie リクエストヘッダーをコピーしてください"
        "（F12 → ネットワーク → サイトへの任意のリクエスト）。次に 📋 クリップボードから貼り付け をクリックすると、"
        "サイトが自動で判別され、Cookie がすぐに確認されます。",
    ),
    "📋 Paste from clipboard": ("📋 从剪贴板粘贴", "📋 クリップボードから貼り付け"),
    "🧹 Clear box": ("🧹 清空输入框", "🧹 入力欄をクリア"),
    "This browser didn't allow reading the clipboard. Click in the box below and press "
    "Ctrl+V instead.": (
        "此浏览器不允许读取剪贴板。请点击下方输入框，然后按 Ctrl+V。",
        "このブラウザではクリップボードを読み取れませんでした。下の入力欄をクリックして Ctrl+V を押してください。",
    ),
    "Picked automatically when the pasted cookies show which site they are for.": (
        "当粘贴的 Cookie 能看出属于哪个网站时，会自动选择。",
        "貼り付けた Cookie からサイトが分かる場合は自動で選ばれます。",
    ),
    "🔑 Your saved logins": ("🔑 已保存的登录", "🔑 保存済みのログイン"),
    "— not logged in": ("— 未登录", "— 未ログイン"),
    "logged in": ("已登录", "ログイン済み"),
    "❔ saved (couldn't check)": ("❔ 已保存（无法检查）", "❔ 保存済み（確認できません）"),
    "⚠️ expired": ("⚠️ 已过期", "⚠️ 期限切れ"),
    "🗑️ Delete": ("🗑️ 删除", "🗑️ 削除"),
    "Forget your login cookies for this site (also removed from this browser).": (
        "删除你在该网站的登录 Cookie（也会从此浏览器中移除）。",
        "このサイトのログイン Cookie を削除します（このブラウザからも削除されます）。",
    ),
    "🗑️ Delete all logins": ("🗑️ 删除所有登录", "🗑️ すべてのログインを削除"),
    "Deleted all your logins.": ("已删除你的所有登录。", "すべてのログインを削除しました。"),
    "Cookies": ("Cookie", "Cookie"),
    "Streaming Dashboard — PySide6": ("直播仪表板 — PySide6", "配信ダッシュボード — PySide6"),
    "Monitoring / Cookies": ("监控 / Cookie", "モニタリング / Cookie"),
    "Stream Monitoring": ("直播监控", "配信モニタリング"),
    "Settings / TTS": ("设置 / 语音朗读", "設定 / 音声読み上げ"),
    "Moderation": ("内容管理", "モデレーション"),
    "Transcription": ("语音转录", "文字起こし"),
    "Analytics": ("数据分析", "分析"),
    "OBS": ("OBS", "OBS"),
    "Overlay": ("弹幕覆盖层", "オーバーレイ"),
    "Saved Chat": ("已保存的聊天", "保存済みチャット"),
    "Ready": ("就绪", "準備完了"),
    "Interface language": ("界面语言", "インターフェース言語"),
    "Font size": ("字体大小", "フォントサイズ"),
    "Chat font size": ("聊天字体大小", "チャットのフォントサイズ"),
    "pt": ("磅", "ポイント"),
    "Translate chat messages": ("翻译聊天消息", "チャットメッセージを翻訳"),
    "Translate to": ("翻译为", "翻訳先"),
    "Text to speech": ("文本转语音", "音声読み上げ"),
    "Read new messages aloud": ("朗读新消息", "新しいメッセージを読み上げる"),
    "Voice language": ("语音语言", "音声言語"),
    "Read gifts and paid messages": ("朗读礼物和付费消息", "ギフトと有料メッセージを読み上げる"),
    "Read room joins": ("朗读进入直播间的通知", "入室通知を読み上げる"),
    "Read translated messages when available": ("有译文时朗读翻译内容", "翻訳がある場合は翻訳文を読み上げる"),
    "Do not announce usernames for chat messages": ("聊天消息不播报用户名", "チャットメッセージでユーザー名を読み上げない"),
    "Skip speech": ("跳过语音", "読み上げをスキップ"),
    "Clear all speech": ("清空全部语音", "読み上げをすべて消去"),
    "Playback": ("播放", "再生"),
    "Skip emoji-only messages": ("跳过仅含表情的消息", "絵文字のみのメッセージをスキップ"),
    "Speech rate": ("语速", "読み上げ速度"),
    "Chat display": ("聊天显示", "チャット表示"),
    "Show pinyin / furigana on hover": ("悬停时显示拼音 / 振假名", "ホバー時にピンイン / ふりがなを表示"),
    "Maximum messages per feed": ("每个列表显示的最大消息数", "フィードごとの最大メッセージ数"),
    "Maximum chat messages per room": ("每个房间的最大聊天消息数", "ルームごとの最大チャットメッセージ数"),
    "Message to send to selected live rooms": ("发送到所选直播间的消息", "選択した配信ルームに送信するメッセージ"),
    "Emotes / stickers": ("表情 / 贴纸", "エモート / スタンプ"),
    "Gifts / Super Chats": ("礼物 / Super Chat", "ギフト / Super Chat"),
    "Joins": ("进入直播间", "入室"),
    "Live": ("直播中", "配信中"),
    "Offline": ("未开播", "オフライン"),
    "Zone: {zone}": ("分区：{zone}", "カテゴリ: {zone}"),
    "Gift effects": ("礼物特效", "ギフト演出"),
    "Hide gifts": ("隐藏礼物", "ギフトを非表示"),
    "Animate gift images": ("播放礼物图片动画", "ギフト画像をアニメーション表示"),
    "Play available GIF/WebP gift animations. Full SVGA effects and YouTube animation overlays are not supported.": (
        "播放可用的 GIF/WebP 礼物动画。不支持完整 SVGA 特效和 YouTube 动画浮层。",
        "利用可能な GIF/WebP ギフトアニメーションを再生します。完全な SVGA 演出と YouTube のアニメーションオーバーレイには対応していません。",
    ),
    "Room / Stream": ("直播间 / 直播", "ルーム / 配信"),
    "Viewers": ("观众", "視聴者"),
    "Chat connection": ("聊天连接", "チャット接続"),
    "Notify me when a monitored stream goes live": ("监控的直播开始时通知我", "監視中の配信が始まったら通知"),
    "Status details and connection errors": ("状态详情和连接错误", "ステータス詳細と接続エラー"),
    "Keyword or regular expression": ("关键词或正则表达式", "キーワードまたは正規表現"),
    "Block pattern": ("屏蔽规则", "ブロックパターン"),
    "Allow pattern": ("允许规则", "許可パターン"),
    "Blocked patterns": ("已屏蔽规则", "ブロック中のパターン"),
    "Allowed patterns": ("已允许规则", "許可中のパターン"),
    "Blocked users": ("已屏蔽用户", "ブロック中のユーザー"),
    "Unblock selected user": ("取消屏蔽所选用户", "選択したユーザーのブロックを解除"),
    "Cookie source": ("Cookie 来源", "Cookie の取得元"),
    "Paste a Cookie header or exported cookies JSON / Netscape file": ("粘贴 Cookie 请求头或导出的 cookies JSON / Netscape 文件", "Cookie ヘッダーまたはエクスポートした cookies JSON / Netscape ファイルを貼り付け"),
    "Verify and save login": ("验证并保存登录", "確認してログインを保存"),
    "Read from browser": ("从浏览器读取", "ブラウザーから読み取る"),
    "Clear saved login": ("清除已保存的登录", "保存済みログインを消去"),
    "Saved login status": ("已保存的登录状态", "保存済みログイン状態"),
    "OBS controls connect only when you request an action.": ("仅在请求操作时连接 OBS。", "操作を要求したときのみ OBS に接続します。"),
    "Refresh OBS status": ("刷新 OBS 状态", "OBS の状態を更新"),
    "Connecting to OBS…": ("正在连接 OBS…", "OBS に接続中…"),
    "An OBS operation is already in progress.": (
        "已有 OBS 操作正在进行。", "OBS の操作が進行中です。",
    ),
    "OBS operation failed: {error}": (
        "OBS 操作失败：{error}", "OBS の操作に失敗しました: {error}",
    ),
    "TTS audio generation is busy; try again shortly.": (
        "TTS 正在生成音频，请稍后重试。", "TTS 音声を生成中です。しばらくしてから再試行してください。",
    ),
    "TTS audio generation failed: {error}": (
        "TTS 音频生成失败：{error}", "TTS 音声の生成に失敗しました: {error}",
    ),
    "Start stream": ("开始直播", "配信を開始"),
    "Stop stream": ("停止直播", "配信を停止"),
    "Start recording": ("开始录制", "録画を開始"),
    "Stop recording": ("停止录制", "録画を停止"),
    "Stream": ("直播", "配信"),
    "Whisper model": ("Whisper 模型", "Whisper モデル"),
    "Start transcription": ("开始转录", "文字起こしを開始"),
    "Stop transcription": ("停止转录", "文字起こしを停止"),
    "Idle": ("空闲", "待機中"),
    "Session totals": ("会话统计", "セッション合計"),
    "Metric": ("指标", "指標"),
    "Details": ("详情", "詳細"),
    "Refresh analytics": ("刷新分析", "分析を更新"),
    "Time": ("时间", "時刻"),
    "Author": ("作者", "投稿者"),
    "Message": ("消息", "メッセージ"),
    "Type": ("类型", "種類"),
    "Reload": ("重新加载", "再読み込み"),
    "Save": ("保存", "保存"),
    "Copy table": ("复制表格", "表をコピー"),
    "Delete": ("删除", "削除"),
    "Reload saved sessions": ("重新加载已保存的会话", "保存済みセッションを再読み込み"),
    "Save current chat": ("保存当前聊天", "現在のチャットを保存"),
    "Copy table for Excel": ("复制为 Excel 表格", "Excel 用の表としてコピー"),
    "No saved messages to copy.": ("没有可复制的已保存消息。", "コピーできる保存済みメッセージがありません。"),
    "Copied {count} saved chat messages as a table.": (
        "已将 {count} 条已保存聊天消息复制为表格。",
        "保存済みチャット {count} 件を表としてコピーしました。",
    ),
    "Clear Chat window": ("清空聊天窗口", "チャットウィンドウをクリア"),
    "Delete all saved messages for this channel / room": ("删除此频道 / 房间的所有已保存消息", "このチャンネル / ルームの保存済みメッセージをすべて削除"),
    "Paste a Cookie header or exported cookies JSON (single line)": (
        "粘贴 Cookie 请求头或导出的 Cookie JSON（单行输入）",
        "Cookie ヘッダーまたはエクスポートした Cookie JSON を貼り付け（1 行）",
    ),
    "Signed in (saved in app settings)": ("已登录（保存在应用设置中）", "サインイン済み（アプリ設定に保存）"),
    "Not signed in": ("未登录", "未サインイン"),
    "Unable to save login cookies to application settings.": (
        "无法将登录 Cookie 保存到应用设置。",
        "ログイン Cookie をアプリ設定に保存できません。",
    ),
    "Unable to save chat room selections to application settings.": (
        "无法将聊天房间选择保存到应用设置。",
        "チャットルームの選択をアプリ設定に保存できません。",
    ),
    "Logged in to {site} as {name}. Cookies are stored encrypted in application settings.": (
        "已登录 {site}（{name}）。Cookie 已加密保存在应用设置中。",
        "{site} に {name} としてサインインしました。Cookie は暗号化してアプリ設定に保存されます。",
    ),
    "Chat rooms (one per site):": ("聊天房间（每个网站一个）：", "チャットルーム（サイトごとに 1 つ）："),
    "No room selected": ("未选择房间", "ルーム未選択"),
    "Bilibili browser verification may be required for {room}. Open the room in Bilibili and complete any CAPTCHA to restore chat.": (
        "Bilibili 房间 {room} 可能需要浏览器验证。请在 Bilibili 中打开该房间并完成验证码，以恢复聊天。",
        "Bilibili の {room} ではブラウザー認証が必要な可能性があります。Bilibili でルームを開き、CAPTCHA を完了するとチャットが再開します。",
    ),
    "Bilibili verification may be required": ("Bilibili 可能需要验证", "Bilibili の認証が必要な可能性があります"),
    "Chat": ("聊天", "チャット"),
    "Show this room in the Chat tab": ("在聊天标签页显示此房间", "このルームをチャットタブに表示"),
    "Unable to save emote group expansion settings.": (
        "无法保存表情包的展开/折叠状态。",
        "エモートグループの展開状態を保存できません。",
    ),
    "Choose the {site} room shown in chat": ("选择聊天中显示的 {site} 房间", "チャットに表示する {site} ルームを選択"),
    "No rooms configured": ("未配置房间", "ルームが設定されていません"),
    "Delete saved chat": ("删除已保存聊天", "保存済みチャットを削除"),
    "Delete all saved messages for {site} {identity}? This cannot be undone.": (
        "删除 {site} {identity} 的所有已保存消息？此操作无法撤销。",
        "{site} {identity} の保存済みメッセージをすべて削除しますか？この操作は取り消せません。",
    ),
    "Deleted saved messages for {site} {identity}.": (
        "已删除 {site} {identity} 的已保存消息。",
        "{site} {identity} の保存済みメッセージを削除しました。",
    ),
    "Add Channel": ("添加频道", "チャンネルを追加"),
    "Channel ID, room ID, or link": ("频道 ID、直播间 ID 或链接", "チャンネル ID、ルーム ID、またはリンク"),
    "Monitor": ("监控", "モニター"),
    "Allow saving": ("允许保存", "保存を許可"),
    "Live chat is received either way. This controls whether messages from this room can be saved.": (
        "无论此项是否开启，都会实时接收弹幕。此项仅控制是否允许保存该直播间的弹幕。",
        "この設定に関係なくチャットはリアルタイムで受信されます。このルームのチャットを保存できるかどうかだけを設定します。",
    ),
    "Enable saving for a room before saving its chat.": (
        "请先为直播间开启保存权限，再保存弹幕。",
        "チャットを保存する前に、ルームの保存を許可してください。",
    ),
    "Remove": ("移除", "削除"),
    "Monitoring off": ("监控已关闭", "モニター停止中"),
    "Connecting": ("连接中", "接続中"),
    "Disconnected": ("已断开", "切断"),
    "Connected": ("已连接", "接続済み"),
    "Connected (anonymous)": ("已连接（匿名）", "接続済み（匿名）"),
    "Reconnecting": ("重新连接中", "再接続中"),
    "Waiting for chat": ("等待聊天", "チャット待機中"),
    "Waiting for stream": ("等待直播", "配信待機中"),
    "Invalid target": ("目标无效", "無効な対象"),
    " · {count} viewers": (" · {count} 位观众", " · 視聴者 {count} 人"),
    "Room emotes and stickers": ("直播间表情和贴纸", "ルームのエモートとスタンプ"),
    "Search emotes and stickers": ("搜索表情和贴纸", "エモートとスタンプを検索"),
    "Refresh": ("刷新", "更新"),
    "Close": ("关闭", "閉じる"),
    "Using cached emotes.": ("正在使用缓存的表情。", "キャッシュ済みエモートを使用中です。"),
    "Emote cache could not be read: {error}": (
        "无法读取表情缓存：{error}",
        "エモートキャッシュを読み込めませんでした：{error}",
    ),
    "Emote cache could not be written: {error}": (
        "无法写入表情缓存：{error}",
        "エモートキャッシュを書き込めませんでした：{error}",
    ),
    "Choose a site to load its available emotes.": ("选择网站以加载可用表情。", "サイトを選択して利用可能なエモートを読み込みます。"),
    "No emotes or stickers match your search.": ("没有符合搜索条件的表情或贴纸。", "検索に一致するエモートやスタンプはありません。"),
    "{count} matching emotes or stickers.": ("找到 {count} 个匹配的表情或贴纸。", "{count} 件のエモートまたはスタンプが見つかりました。"),
    "Use selected emote / sticker": ("使用所选表情 / 贴纸", "選択したエモート / スタンプを使用"),
    "…or upload an exported file": ("…或上传导出的文件", "…またはエクスポートしたファイルをアップロード"),
    "No cookies for {site} found in that text.": ("在该文本中未找到 {site} 的 Cookie。", "そのテキストに {site} の Cookie が見つかりません。"),
    "the pasted cookies": ("粘贴的 Cookie", "貼り付けた Cookie"),
    "Reads cookies from a browser installed on this computer. Values never leave this "
    "machine except when verifying the login with the site itself.": (
        "从本机已安装的浏览器读取 Cookie。除向对应网站验证登录外，Cookie 值不会离开本机。",
        "このコンピューターのブラウザから Cookie を読み取ります。各サイトでのログイン確認以外で"
        "値がこのマシンの外に送られることはありません。",
    ),
    "You can now send chat to MissEvan.": ("现在可以向猫耳FM 发送弹幕了。", "MissEvan にチャットを送信できます。"),
    "MissEvan reports these cookies are not logged in — log in at fm.missevan.com first.": (
        "猫耳FM 报告这些 Cookie 未登录——请先在 fm.missevan.com 登录。",
        "MissEvan によるとこの Cookie は未ログインです — 先に fm.missevan.com にログインしてください。",
    ),
    "Log in to MissEvan in the 🍪 Cookies tab first.": (
        "请先在 🍪 Cookie 标签页登录猫耳FM。",
        "先に 🍪 Cookie タブで MissEvan にログインしてください。",
    ),
    "Enter a MissEvan room first.": ("请先输入猫耳FM 房间号。", "先に MissEvan のルームを入力してください。"),
    "Failed to send to {site}: {err}": ("发送到 {site} 失败：{err}", "{site} への送信に失敗しました：{err}"),
    "Bilibili is limiting message frequency. Wait a few seconds and try again.": (
        "Bilibili 限制了弹幕发送频率，请等待几秒后再试。",
        "Bilibili がコメント送信を制限しています。数秒待ってから再試行してください。",
    ),
    "browser-cookie3 is not installed. Run `pip install browser-cookie3`.": (
        "未安装 browser-cookie3。请运行 `pip install browser-cookie3`。",
        "browser-cookie3 がインストールされていません。`pip install browser-cookie3` を実行してください。",
    ),
    "Browser": ("浏览器", "ブラウザ"),
    "Site": ("网站", "サイト"),
    "Chrome/Edge on Windows encrypt cookies with app-bound encryption and may require "
    "running the app as administrator. Firefox works without elevation. Close the "
    "browser if its cookie database is locked.": (
        "Windows 上的 Chrome/Edge 使用应用绑定加密，可能需要以管理员身份运行本程序。"
        "Firefox 无需提权。如果 Cookie 数据库被锁定，请关闭浏览器。",
        "Windows の Chrome/Edge はアプリバインド暗号化を使うため、管理者として実行する必要がある場合があります。"
        "Firefox は昇格不要です。Cookie データベースがロックされている場合はブラウザを閉じてください。",
    ),
    "Read cookies": ("读取 Cookie", "Cookie を読み取る"),
    "**{n} cookies** found for {site} in {browser}.": (
        "在 {browser} 中找到 {site} 的 **{n} 个 Cookie**。",
        "{browser} で {site} の **Cookie {n} 件**が見つかりました。",
    ),
    "Cookie": ("Cookie", "Cookie"),
    "Value": ("值", "値"),
    "❌ missing": ("❌ 缺失", "❌ なし"),
    "Logged in as **{uname}** (UID {mid}).": ("已登录为 **{uname}**（UID {mid}）。", "**{uname}** としてログイン中（UID {mid}）。"),
    "Bilibili reports these cookies are not logged in (expired or signed out).": (
        "B站报告这些 Cookie 未登录（已过期或已退出）。",
        "Bilibili によるとこの Cookie はログインしていません（期限切れまたはログアウト済み）。",
    ),
    "No SESSDATA cookie found — log in to bilibili.com in this browser first.": (
        "未找到 SESSDATA Cookie — 请先在此浏览器登录 bilibili.com。",
        "SESSDATA Cookie が見つかりません — 先にこのブラウザで bilibili.com にログインしてください。",
    ),
    "✅ Use these cookies": ("✅ 使用这些 Cookie", "✅ この Cookie を使用"),
    " Bilibili listener reconnected with the new login.": (
        " B站监听已使用新登录重新连接。",
        " 新しいログインで Bilibili 受信に再接続しました。",
    ),
    "Logged in to YouTube as **{name}**.": ("已登录 YouTube：**{name}**。", "YouTube に **{name}** としてログイン中。"),
    "No YouTube login cookies found — log in to youtube.com in this browser first.": (
        "未找到 YouTube 登录 Cookie — 请先在此浏览器登录 youtube.com。",
        "YouTube ログイン Cookie が見つかりません — 先にこのブラウザで youtube.com にログインしてください。",
    ),
    "YouTube reports these cookies are not logged in (expired or signed out).": (
        "YouTube 报告这些 Cookie 未登录（已过期或已退出）。",
        "YouTube によるとこの Cookie はログインしていません（期限切れまたはログアウト済み）。",
    ),
    "Not logged in — chat is read-only. Import cookies in the 🍪 Cookies tab to send.": (
        "未登录——只能查看弹幕。要发送消息，请在 🍪 Cookie 标签页导入 Cookie。",
        "未ログイン — チャットは閲覧のみです。送信するには 🍪 Cookie タブで Cookie をインポートしてください。",
    ),
    "All cookie names (values masked)": ("所有 Cookie 名称（值已隐藏）", "すべての Cookie 名（値は伏せ字）"),
    "A live stream URL or video ID, or a channel link like https://www.youtube.com/@name — a channel's chat is picked up automatically when it goes live.": (
        '直播链接或视频 ID，或频道链接（如 https://www.youtube.com/@name）— 频道开播时会自动读取其弹幕。',
        'ライブ配信の URL または動画 ID、またはチャンネルリンク（例: https://www.youtube.com/@name）— チャンネルが配信を始めると自動でチャットを読み取ります。',
    ),
    'Cookie login is unofficial (it works like youtube.com itself) and may break if YouTube changes it.': (
        'Cookie 登录是非官方方式（与 youtube.com 本身相同），YouTube 改版时可能失效。',
        'Cookie ログインは非公式（youtube.com と同じ方式）で、YouTube の変更で使えなくなる場合があります。',
    ),
    'Could not fetch stream info.': (
        '无法获取直播信息。',
        '配信情報を取得できませんでした。',
    ),
    'Failed to send to {site} (check the login cookies).': (
        '发送到 {site} 失败（请检查登录 Cookie）。',
        '{site} への送信に失敗しました（ログイン Cookie を確認してください）。',
    ),
    'UID {mid}': (
        'UID {mid}',
        'UID {mid}',
    ),
    'You can now send YouTube chat.': (
        '现在可以发送 YouTube 弹幕了。',
        'YouTube チャットを送信できるようになりました。',
    ),
    '⏹ Stop listening': (
        '⏹ 停止监听',
        '⏹ 受信を停止',
    ),
    '▶ Start listening': (
        '▶ 开始监听',
        '▶ 受信を開始',
    ),
    '🎧 Connecting…': (
        '🎧 连接中…',
        '🎧 接続中…',
    ),
    '🎧 Listening anonymously — Bilibili masks usernames (e.g. 波***). Import login cookies in the 🍪 Cookies tab.': (
        '🎧 正在匿名监听 — B站会隐藏用户名（如 波***）。请在 🍪 Cookies 标签页导入登录 Cookie。',
        '🎧 匿名で受信中 — Bilibili はユーザー名を伏せます（例: 波***）。🍪 Cookies タブでログイン Cookie を取り込んでください。',
    ),
    '🎧 Listening ✓': (
        '🎧 监听中 ✓',
        '🎧 受信中 ✓',
    ),
    '🎧 Not listening.': (
        '🎧 未监听。',
        '🎧 受信していません。',
    ),
    "🔑 Couldn't check the login: {err}": (
        '🔑 无法检查登录状态：{err}',
        '🔑 ログイン状態を確認できませんでした: {err}',
    ),
    "Send as": ("发送身份", "送信するチャンネル"),
    "This Google login owns several YouTube channels — pick which one your chat messages come from.": (
        "此 Google 账号拥有多个 YouTube 频道——选择以哪个频道发送弹幕消息。",
        "この Google アカウントには複数の YouTube チャンネルがあります。チャットを送信するチャンネルを選んでください。",
    ),
    "🚪 Clear login": ("🚪 清除登录", "🚪 ログインを解除"),
    "Forget your login cookies for this site (also removed from this browser). Chat keeps working read-only.": (
        "清除你在此网站的登录 Cookie（也会从此浏览器删除）。弹幕仍可只读查看。",
        "このサイトのあなたのログイン Cookie を削除します（このブラウザからも削除）。チャットは閲覧のみで引き続き使えます。",
    ),
    "Login saved for you only — kept encrypted in this browser, not shared with other users.": (
        "登录仅对你保存——加密保存在此浏览器中，不会与其他用户共享。",
        "ログインはあなた専用に保存されました — このブラウザに暗号化して保持され、他のユーザーとは共有されません。",
    ),
    "Your logins are yours only: other people opening this dashboard don't see or use them. They are kept encrypted in this browser, so they survive a refresh; use 🚪 Clear login to forget them.": (
        "登录仅属于你：其他打开此仪表板的人看不到也无法使用。登录加密保存在此浏览器中，刷新后仍然有效；使用 🚪 清除登录 可将其删除。",
        "ログインはあなた専用です：このダッシュボードを開いた他の人には見えず、使われることもありません。このブラウザに暗号化して保持されるため再読み込み後も有効です。🚪 ログインを解除 で削除できます。",
    ),
    "Cleared the {site} login.": ("已清除 {site} 登录。", "{site} のログインを解除しました。"),
    '🔑 Logged in as **{name}**': (
        '🔑 已登录：**{name}**',
        '🔑 **{name}** としてログイン中',
    ),
    '🔑 Login expired — re-import cookies in the 🍪 Cookies tab.': (
        '🔑 登录已过期 — 请在 🍪 Cookies 标签页重新导入 Cookie。',
        '🔑 ログインの期限切れ — 🍪 Cookies タブで Cookie を取り込み直してください。',
    ),
    '🔑 Not logged in — chat is read-only. Import cookies in the 🍪 Cookies tab to send.': (
        '🔑 未登录 — 弹幕为只读。在 🍪 Cookies 标签页导入 Cookie 后即可发送。',
        '🔑 未ログイン — チャットは閲覧のみ。送信するには 🍪 Cookies タブで Cookie を取り込んでください。',
    ),
    # HTML dashboard (html_app.py)
    "Add filter": ("添加过滤", "フィルターを追加"),
    "Add room": ("添加房间", "ルームを追加"),
    "All sites": ("所有网站", "すべてのサイト"),
    "Animate available gift images": ("播放可用的礼物动画图片", "利用可能なギフト画像をアニメーション表示"),
    "Audience: {count}": ("观众：{count}", "視聴者：{count}"),
    "Auto (Japanese → Chinese → English)": ("自动（日语 → 中文 → 英语）", "自動（日本語 → 中国語 → 英語）"),
    "Bilibili recording quality": ("B站录制画质", "Bilibili 録画画質"),
    "Blocked expressions apply to incoming chat. These filters belong to the HTML dashboard.": (
        "屏蔽表达式作用于收到的弹幕。这些过滤规则仅属于 HTML 界面。",
        "ブロック式は受信したチャットに適用されます。これらのフィルターは HTML ダッシュボード専用です。",
    ),
    "Blocked regular expression": ("屏蔽的正则表达式", "ブロックする正規表現"),
    "Blu-ray": ("蓝光", "ブルーレイ"),
    "Browser speech enabled. Also enable reading in Settings.": (
        "已启用浏览器朗读。还需在设置中开启朗读。",
        "ブラウザー読み上げを有効にしました。設定でも読み上げを有効にしてください。",
    ),
    "Cancel": ("取消", "キャンセル"),
    "Channel / room ID or URL": ("频道 / 房间 ID 或链接", "チャンネル / ルーム ID または URL"),
    "Checking": ("检查中", "確認中"),
    "Checking cookies for YouTube, Bilibili and MissEvan…": (
        "正在检查 YouTube、B站和猫耳的 Cookie…",
        "YouTube、Bilibili、MissEvan の Cookie を確認しています…",
    ),
    "Chinese": ("中文", "中国語"),
    "Clear chat": ("清空聊天", "チャットをクリア"),
    "Clear login": ("清除登录", "ログインを解除"),
    "Clear login for": ("清除登录的网站", "ログイン解除の対象"),
    "Clear the live feed? Saved chat will not be deleted.": (
        "清空实时消息？已保存的聊天不会被删除。",
        "ライブフィードをクリアしますか？保存済みチャットは削除されません。",
    ),
    "Confirm": ("确认", "確認"),
    "Connect / refresh": ("连接 / 刷新", "接続 / 更新"),
    "Connected · independent room polling": ("已连接 · 各房间独立轮询", "接続済み · ルームごとに独立して取得"),
    "Connecting to the local Python backend…": ("正在连接本地 Python 后端…", "ローカル Python バックエンドに接続しています…"),
    "Continue": ("继续", "続行"),
    "Cookie header, JSON export or cookies.txt. Leave empty to read installed browsers.": (
        "Cookie 请求头、JSON 导出或 cookies.txt。留空则读取已安装的浏览器。",
        "Cookie ヘッダー、JSON エクスポートまたは cookies.txt。空欄ならインストール済みブラウザーから読み取ります。",
    ),
    "Cookies (optional)": ("Cookie（可选）", "Cookie（任意）"),
    "Copied table": ("已复制表格", "表をコピーしました"),
    "Counts and reported amounts for retained messages. Different currencies are not converted or combined.": (
        "当前保留消息的数量和平台报告的金额。不同货币不会换算或合并。",
        "保持中のメッセージの件数と報告金額です。異なる通貨は換算・合算されません。",
    ),
    "Dashboard tabs": ("面板标签页", "ダッシュボードのタブ"),
    "Default: local application data recordings": ("默认：本地应用数据中的 recordings", "既定：ローカルアプリデータの recordings"),
    "Disarm recording": ("取消录制", "録画待機を解除"),
    "Download TSV": ("下载 TSV", "TSV をダウンロード"),
    "Download TXT": ("下载 TXT", "TXT をダウンロード"),
    "Enable browser speech": ("启用浏览器朗读", "ブラウザー読み上げを有効化"),
    "Enable live notifications": ("启用开播通知", "配信開始通知を有効化"),
    "Ended": ("已结束", "終了"),
    "FFmpeg and the existing Whisper dependencies must be installed on the backend computer. Download the transcript from this browser.": (
        "后端电脑需安装 FFmpeg 和现有的 Whisper 依赖。可在此浏览器下载转录文本。",
        "バックエンド PC に FFmpeg と既存の Whisper 依存関係が必要です。文字起こしはこのブラウザーからダウンロードできます。",
    ),
    "Failed": ("失败", "失敗"),
    "GIF/WebP gift images are supported. Full SVGA effects and YouTube animation overlays are not supported.": (
        "支持 GIF/WebP 礼物图片。不支持完整 SVGA 特效和 YouTube 动画叠加。",
        "GIF/WebP のギフト画像に対応しています。完全な SVGA エフェクトと YouTube のアニメーションオーバーレイには対応していません。",
    ),
    "Gift / sticker": ("礼物 / 贴纸", "ギフト / スタンプ"),
    "HD": ("高清", "HD"),
    "Import cookies for all sites": ("为所有网站导入 Cookie", "全サイトの Cookie を取り込む"),
    "Invalid interface language.": ("界面语言无效。", "表示言語が無効です。"),
    "Japanese": ("日语", "日本語"),
    "Korean": ("韩语", "韓国語"),
    "Latest 500 messages per channel, newest first. Uses the same saved-room files as the desktop app.": (
        "每个频道最新 500 条消息，最新的在前。与桌面版使用相同的房间保存文件。",
        "チャンネルごとに最新 500 件を新しい順に表示します。デスクトップ版と同じ保存ファイルを使用します。",
    ),
    "Light / dark": ("浅色 / 深色", "ライト / ダーク"),
    "Listening": ("收听中", "聞き取り中"),
    "Loading model": ("正在加载模型", "モデルを読み込み中"),
    "Local-only service · Recording and OBS operate on the backend computer": (
        "仅限本机的服务 · 录制和 OBS 在后端电脑上运行",
        "ローカル専用サービス · 録画と OBS はバックエンド PC で動作します",
    ),
    "Message to selected room": ("发送到所选房间的消息", "選択したルームへのメッセージ"),
    "Messages per feed": ("每栏消息数", "フィードごとのメッセージ数"),
    "Model": ("模型", "モデル"),
    "Monitoring": ("监控", "モニタリング"),
    "No login cookies found.": ("未找到登录 Cookie。", "ログイン Cookie が見つかりません。"),
    "Not connected": ("未连接", "未接続"),
    "Notifications: {permission}": ("通知：{permission}", "通知：{permission}"),
    "One import signs in to every site it finds. Paste a Cookie header, JSON export or cookies.txt, or leave the box empty to read Firefox, Chrome and Edge on the backend computer. Each site is verified before use. Credentials stay in backend memory only and are never returned to the page. Import again after restarting.": (
        "一次导入即可登录找到的所有网站。粘贴 Cookie 请求头、JSON 导出或 cookies.txt，或留空以读取后端电脑上的 Firefox、Chrome 和 Edge。每个网站都会先验证再使用。凭据只保存在后端内存中，不会返回给页面。重启后需重新导入。",
        "1 回の取り込みで、見つかったすべてのサイトにログインします。Cookie ヘッダー、JSON エクスポート、cookies.txt を貼り付けるか、空欄のままバックエンド PC の Firefox・Chrome・Edge から読み取ります。各サイトは使用前に確認されます。認証情報はバックエンドのメモリーにのみ保持され、ページには返されません。再起動後は取り込み直してください。",
    ),
    "Original": ("原画", "オリジナル"),
    "Permanently delete all saved messages for this room?": ("永久删除此房间的所有已保存消息？", "このルームの保存済みメッセージをすべて完全に削除しますか？"),
    "Python · HTML": ("Python · HTML", "Python · HTML"),
    "Read new messages aloud in this browser": ("在此浏览器中朗读新消息", "このブラウザーで新しいメッセージを読み上げる"),
    "Record": ("录制", "録画"),
    "Recording folder on backend computer": ("后端电脑上的录制文件夹", "バックエンド PC の録画フォルダー"),
    "Remove this monitor and stop its recording?": ("移除此监控并停止其录制？", "このモニターを削除して録画を停止しますか？"),
    "Resolving stream": ("正在解析直播流", "配信ストリームを取得中"),
    "Room": ("房间", "ルーム"),
    "Save settings": ("保存设置", "設定を保存"),
    "Scene": ("场景", "シーン"),
    "Select a saved room first.": ("请先选择已保存的房间。", "先に保存済みルームを選択してください。"),
    "Settings saved": ("设置已保存", "設定を保存しました"),
    "Signed in to {count} of 3 sites.": ("已登录 3 个网站中的 {count} 个。", "3 サイト中 {count} サイトにログインしました。"),
    "Simplified Chinese": ("简体中文", "簡体字中国語"),
    "Smooth": ("流畅", "標準"),
    "Start streaming": ("开始推流", "配信を開始"),
    "Stop": ("停止", "停止"),
    "Stop speech": ("停止朗读", "読み上げを停止"),
    "Stop streaming": ("停止推流", "配信を停止"),
    "Stopped": ("已停止", "停止しました"),
    "Stopping": ("正在停止", "停止中"),
    "Streaming Dashboard": ("直播面板", "配信ダッシュボード"),
    "Switch scene": ("切换场景", "シーンを切り替え"),
    "Task completed": ("任务已完成", "処理が完了しました"),
    "Text": ("文本", "テキスト"),
    "Text source": ("文本源", "テキストソース"),
    "The site rejected these cookies (expired or signed out).": (
        "网站拒绝了这些 Cookie（已过期或已退出登录）。",
        "サイトがこの Cookie を拒否しました（期限切れまたはログアウト済み）。",
    ),
    "This browser does not support notifications.": ("此浏览器不支持通知。", "このブラウザーは通知に対応していません。"),
    "Traditional Chinese": ("繁体中文", "繁体字中国語"),
    "Translate": ("翻译", "翻訳"),
    "Ultra HD": ("超清", "超高画質"),
    "Update text": ("更新文本", "テキストを更新"),
    "Uses the existing Python OBS connection configuration. Enable OBS WebSocket on the backend computer.": (
        "使用现有的 Python OBS 连接配置。请在后端电脑上启用 OBS WebSocket。",
        "既存の Python OBS 接続設定を使用します。バックエンド PC で OBS WebSocket を有効にしてください。",
    ),
    "Waiting for room status": ("等待房间状态", "ルーム状態を待機中"),
    "{count} shown": ("显示 {count} 条", "{count} 件表示"),
    "{gifts} gifts · {paid} paid messages": ("{gifts} 个礼物 · {paid} 条付费消息", "ギフト {gifts} 件 · 有料メッセージ {paid} 件"),
    "{name} is live": ("{name} 开播了", "{name} が配信を開始しました"),
    "{site} room": ("{site} 房间", "{site} のルーム"),
    "{site}: not signed in": ("{site}：未登录", "{site}：未ログイン"),
    "{site}: signed in": ("{site}：已登录", "{site}：ログイン済み"),
    "{site}: signed in as {name}": ("{site}：已登录为 {name}", "{site}：{name} としてログイン中"),
    # HTML dashboard parity with the desktop app.
    "Add block pattern": ("添加屏蔽规则", "ブロックパターンを追加"),
    "All observed messages": ("所有已观察到的消息", "観測したすべてのメッセージ"),
    "Allow patterns": ("允许规则", "許可パターン"),
    "Block patterns": ("屏蔽规则", "ブロックパターン"),
    "Blocked and allowed expressions apply to incoming chat. These filters belong to the HTML dashboard.": (
        "屏蔽和允许表达式会作用于新收到的聊天。这些过滤器属于 HTML 面板。",
        "ブロック・許可の正規表現は受信するチャットに適用されます。これらのフィルターは HTML ダッシュボード専用です。",
    ),
    "Browser Source URL": ("浏览器源 URL", "ブラウザソース URL"),
    "Channel stamps": ("频道表情", "チャンネルスタンプ"),
    "Chat rooms": ("聊天房间", "チャットルーム"),
    "Choose at least one site to send to.": ("请至少选择一个要发送的网站。", "送信先のサイトを 1 つ以上選択してください。"),
    "Connect a YouTube live stream in Stream Monitoring first.": (
        "请先在直播监控中连接一个 YouTube 直播。", "先に配信モニターで YouTube ライブに接続してください。"
    ),
    "Copied": ("已复制", "コピーしました"),
    "Copy the overlay URL from the box.": ("请从文本框中复制叠加层 URL。", "ボックスからオーバーレイ URL をコピーしてください。"),
    "Custom message": ("自定义消息", "カスタムメッセージ"),
    "Default account": ("默认账号", "デフォルトのアカウント"),
    "Emote source": ("表情来源", "絵文字の種類"),
    "Emotes": ("表情", "絵文字"),
    "Enter a pattern of at most 300 characters.": ("请输入不超过 300 个字符的规则。", "300 文字以内のパターンを入力してください。"),
    "Find accounts": ("查找账号", "アカウントを検索"),
    "Found {count} YouTube accounts / channels.": (
        "找到 {count} 个 YouTube 账号 / 频道。", "YouTube アカウント / チャンネルが {count} 件見つかりました。"
    ),
    "Hotspot": ("热点", "ホットスポット"),
    "Hotspot window (seconds)": ("热点窗口（秒）", "ホットスポットの範囲（秒）"),
    "Import YouTube cookies first.": ("请先导入 YouTube Cookie。", "先に YouTube の Cookie をインポートしてください。"),
    "Invalid pattern: {exc}": ("无效的规则：{exc}", "無効なパターン：{exc}"),
    "Loading…": ("正在加载…", "読み込み中…"),
    "Message no longer exists.": ("该消息已不存在。", "このメッセージはもう存在しません。"),
    "Message to the checked sites' selected rooms": ("发送到已勾选网站的所选房间", "チェックしたサイトの選択ルームへ送信するメッセージ"),
    "Messages/minute": ("每分钟消息数", "1 分あたりのメッセージ"),
    "MissEvan kaomoji": ("猫耳颜文字", "MissEvan 顔文字"),
    "Mute {name} in the active Bilibili room?": ("要在当前 Bilibili 房间禁言 {name} 吗？", "現在の Bilibili ルームで {name} をミュートしますか？"),
    "Muted {name} in Bilibili.": ("已在 Bilibili 禁言 {name}。", "Bilibili で {name} をミュートしました。"),
    "No active YouTube live chat.": ("没有正在进行的 YouTube 直播聊天。", "アクティブな YouTube ライブチャットがありません。"),
    "No chat hotspots are available to export.": ("没有可导出的聊天热点。", "エクスポートできるチャットのホットスポットがありません。"),
    "No emotes are available for this room.": ("此房间没有可用的表情。", "このルームで使える絵文字はありません。"),
    "No messages yet.": ("暂无消息。", "まだメッセージはありません。"),
    "None": ("无", "なし"),
    "Original platform currency": ("平台原始货币", "プラットフォームの元の通貨"),
    "Overlay URL copied.": ("已复制叠加层 URL。", "オーバーレイ URL をコピーしました。"),
    "Paid value": ("付费金额", "有料金額"),
    "Presets": ("预设", "プリセット"),
    "Recording": ("录制", "録画"),
    "Regular expression": ("正则表达式", "正規表現"),
    "Room joins": ("进入房间", "入室"),
    "Select a Bilibili message first.": ("请先选择一条 Bilibili 消息。", "先に Bilibili のメッセージを選択してください。"),
    "Select a gift or paid message first.": ("请先选择礼物或付费消息。", "先にギフトまたは有料メッセージを選択してください。"),
    "Select a monitored room for this site in Chat rooms first.": (
        "请先在聊天房间中为此网站选择一个监控房间。", "先にチャットルームでこのサイトのモニタールームを選択してください。"
    ),
    "Select an enabled room for this site in Chat rooms.": (
        "请在聊天房间中为此网站选择一个已启用的房间。", "チャットルームでこのサイトの有効なルームを選択してください。"
    ),
    "Sent {name}": ("已发送 {name}", "{name} を送信しました"),
    "Session messages: {count}": ("本次会话消息：{count}", "セッションのメッセージ：{count}"),
    "Show": ("显示", "表示"),
    "Speech queue full; skipped incoming speech.": ("朗读队列已满，已跳过新的朗读。", "読み上げキューが満杯のため、新しい読み上げをスキップしました。"),
    "Speech queue: {count}": ("朗读队列：{count}", "読み上げキュー：{count}"),
    "Speech rate (WPM)": ("语速（WPM）", "読み上げ速度（WPM）"),
    "Text-to-speech": ("文字转语音", "テキスト読み上げ"),
    "This Bilibili message does not expose a muteable user ID.": (
        "这条 Bilibili 消息没有可禁言的用户 ID。", "この Bilibili メッセージにはミュートできるユーザー ID がありません。"
    ),
    "Top chatter": ("最活跃观众", "トップチャッター"),
    "Volume (%)": ("音量（%）", "音量（%）"),
    "YouTube account / channel:": ("YouTube 账号 / 频道：", "YouTube アカウント / チャンネル："),
    "YouTube account selected.": ("已选择 YouTube 账号。", "YouTube アカウントを選択しました。"),
    "YouTube channel stamps": ("YouTube 频道表情", "YouTube チャンネルスタンプ"),
    "YouTube channel {index}": ("YouTube 频道 {index}", "YouTube チャンネル {index}"),
    "failed": ("失败", "失敗"),
    "sent": ("已发送", "送信済み"),
    "this viewer": ("这位观众", "この視聴者"),
    "{author} entered": ("{author} 进入了直播间", "{author} が入室しました"),
    "{site}: {now} now / {peak} peak": ("{site}：当前 {now} / 峰值 {peak}", "{site}：現在 {now} / ピーク {peak}"),
    "All received room events are saved locally until manually deleted, before display filters. Analysis and exports apply only to the selected room.": (
        "收到的所有房间事件在显示过滤前保存到本地，直到手动删除。分析和导出仅针对所选房间。",
        "受信した全ルームのイベントを表示フィルター適用前にローカル保存し、手動で削除するまで保持します。分析とエクスポートは選択したルームのみが対象です。",
    ),
    "Viewer changes are recorded when reported by the platform. Hotspots use the latest monitoring session; other totals include all recorded history.": (
        "平台报告观众人数变化时会记录。热点使用最近一次监控会话，其他统计包含全部已记录历史。",
        "プラットフォームが報告した視聴者数の変化を記録します。ホットスポットは最新の監視セッション、その他の集計は全記録が対象です。",
    ),
    "Analysis room": ("分析房间", "分析対象のルーム"),
    "Author history": ("发言者历史", "投稿者の履歴"),
    "Select a room for analysis.": ("请选择要分析的房间。", "分析するルームを選択してください。"),
    "Reload rooms": ("重新加载房间", "ルームを再読み込み"),
    "Recorded room events": ("已记录的房间事件", "記録済みルームイベント"),
    "Latest events": ("最新事件", "最新のイベント"),
    "Older events": ("更早的事件", "過去のイベント"),
    "Download room events JSONL": ("下载房间事件 JSONL", "ルームイベントを JSONL でダウンロード"),
    "Delete this room's events": ("删除此房间的事件", "このルームのイベントを削除"),
    "Event type": ("事件类型", "イベントの種類"),
    "Recorded events: {count}": ("已记录事件：{count}", "記録済みイベント：{count}"),
    "Last recorded viewers: {now} / peak: {peak}": ("上次记录观众人数：{now} / 峰值：{peak}", "最終記録の視聴者数：{now} / ピーク：{peak}"),
    "Recorded events": ("已记录事件", "記録済みイベント"),
    "All recorded messages": ("所有已记录的消息", "記録されたすべてのメッセージ"),
    "Room event recording failed: {error}": ("房间事件记录失败：{error}", "ルームイベントの記録に失敗しました：{error}"),
    "Recording events for all monitored rooms.": ("正在记录所有监控房间的事件。", "監視中の全ルームのイベントを記録しています。"),
    "Permanently delete recorded events for {room}? Chat archives and other rooms are not affected.": (
        "永久删除 {room} 的已记录事件？聊天归档和其他房间不受影响。",
        "{room} の記録済みイベントを完全に削除しますか？チャットアーカイブや他のルームには影響しません。",
    ),
    "chat": ("聊天", "チャット"),
    "gift": ("礼物", "ギフト"),
    "paid": ("付费消息", "有料メッセージ"),
    "join": ("进入房间", "入室"),
    "room_status": ("房间状态", "ルーム状態"),
    "live_status": ("直播状态", "配信状態"),
    "viewer_count": ("观众人数变化", "視聴者数の変化"),
    "Show pinyin / furigana above text": ("在文字上方显示拼音 / 假名", "文字の上にピンイン・ふりがなを表示"),
    "Streaming speech recognition uses ReazonSpeech for Japanese/English or Whisper for multilingual input, with local speech models and FFmpeg. Translation uses the configured dashboard provider.": (
        "流式语音识别使用 ReazonSpeech（日语 / 英语）或 Whisper（多语言），需要本地语音模型和 FFmpeg。翻译使用面板配置的服务。",
        "ストリーミング音声認識は日本語・英語に ReazonSpeech、多言語に Whisper を使用し、ローカル音声モデルと FFmpeg が必要です。翻訳はダッシュボードで設定したサービスを使用します。",
    ),
    "ReazonSpeech (Japanese / English)": ("ReazonSpeech（日语 / 英语）", "ReazonSpeech（日本語・英語）"),
    "Translation failed: {error}": ("翻译失败：{error}", "翻訳に失敗しました：{error}"),
    "Transcription settings": ("转录设置", "文字起こし設定"),
    "Speech recognition": ("语音识别", "音声認識"),
    "Source language": ("源语言", "入力言語"),
    "Auto detect": ("自动检测", "自動検出"),
    "Speech recognition runs locally. API translation sends recognized text only to your configured service. Settings apply to the next start and do not change chat translation.": (
        "语音识别在本机运行。API 翻译仅将识别出的文字发送至所配置的服务。设置从下次启动转录时生效，不影响聊天翻译。",
        "音声認識はローカルで動作します。API 翻訳は認識した文字のみを設定先へ送信します。設定は次回開始時に反映され、チャット翻訳には影響しません。",
    ),
    "Chinese and Korean speech require a Whisper model. Auto detect is limited to the selected model's supported languages.": (
        "中文和韩语语音需要选择 Whisper 模型。自动检测仅限所选模型支持的语言。",
        "中国語・韓国語には Whisper モデルを選択してください。自動検出は選択モデルの対応言語に限られます。",
    ),
    "Speech models folder (optional)": ("语音模型文件夹（可选）", "音声モデルフォルダー（任意）"),
    "Leave blank to find models in this project or the sibling streaming-transcribe-translate project.": (
        "留空则在本项目或同级 streaming-transcribe-translate 项目中查找模型。",
        "空欄の場合、本プロジェクトまたは隣接する streaming-transcribe-translate のモデルを使用します。",
    ),
    "Translation provider": ("翻译服务", "翻訳サービス"),
    "Dashboard provider": ("面板默认翻译服务", "ダッシュボードの翻訳サービス"),
    "OpenAI-compatible API": ("OpenAI 兼容 API", "OpenAI 互換 API"),
    "API base URL": ("API 服务地址（Base URL）", "API ベース URL"),
    "AI model ID": ("AI 模型 ID", "AI モデル ID"),
    "API key": ("API 密钥", "API キー"),
    "Remove saved API key": ("删除已保存的 API 密钥", "保存済み API キーを削除"),
    "Leave the key blank to keep the saved key. Keys are encrypted for this Windows account and are never returned to the browser. Keyless local services are supported.": (
        "密钥留空会保留已保存的密钥。密钥按当前 Windows 账户加密，不会回传至浏览器。支持无需密钥的本地服务。",
        "キーを空欄にすると保存済みのキーを保持します。現在の Windows アカウントで暗号化し、ブラウザーには返しません。キー不要のローカルサービスにも対応します。",
    ),
    "Translation background": ("翻译背景", "翻訳の背景情報"),
    "Glossary": ("术语表", "用語集"),
    "Original term: preferred translation": ("原词：首选译文", "原語: 指定訳"),
    "Previous sentences for context": ("作为上下文的前文句数", "文脈として使う直前の文数"),
    "Detect models": ("检测模型", "モデルを検出"),
    "Test translation": ("测试翻译", "翻訳をテスト"),
    "Save transcription settings": ("保存转录设置", "文字起こし設定を保存"),
    "API key saved. Leave blank to keep it.": ("API 密钥已保存，留空即可保留。", "API キーは保存済みです。空欄で保持します。"),
    "No API key saved. Optional for keyless services.": ("未保存 API 密钥，无需密钥的服务可留空。", "API キーは未保存です。キー不要のサービスでは空欄で使用できます。"),
    "Models found: {count}": ("已找到模型：{count}", "検出モデル数: {count}"),
    "Detecting models...": ("正在检测模型…", "モデルを検出中…"),
    "Testing translation...": ("正在测试翻译…", "翻訳をテスト中…"),
    "Translation successful: {text}": ("翻译成功：{text}", "翻訳成功: {text}"),
    "https://api.openai.com/v1": ("https://api.openai.com/v1", "https://api.openai.com/v1"),
    "E:\\Workspaces\\streaming-transcribe-translate\\models": (
        "E:\\Workspaces\\streaming-transcribe-translate\\models", "E:\\Workspaces\\streaming-transcribe-translate\\models",
    ),
    "Translation API request failed. Check the URL, model ID and API key.": (
        "翻译 API 请求失败，请检查服务地址、模型 ID 和 API 密钥。",
        "翻訳 API リクエストに失敗しました。URL、モデル ID、API キーを確認してください。",
    ),
    "The translation endpoint returned non-JSON data. Check the API base URL; use the API endpoint, not the web page.": (
        "翻译接口返回的不是 JSON 数据。请检查 API 服务地址，填写 API 接口而不是网页地址。",
        "翻訳 API が JSON 以外のデータを返しました。Web ページではなく API の URL を指定してください。",
    ),
    "The translation response is not in OpenAI chat completions format. Check the endpoint and model.": (
        "翻译响应不符合 OpenAI chat completions 格式，请检查接口地址和模型。",
        "翻訳レスポンスが OpenAI chat completions 形式ではありません。URL とモデルを確認してください。",
    ),
    "The translation model output reached the token limit. Use a model with shorter output or disable reasoning.": (
        "翻译模型输出达到 token 上限。请使用输出较简洁的模型或关闭推理模式。",
        "翻訳モデルの出力がトークン上限に達しました。出力の短いモデルを使用するか、推論モードを無効にしてください。",
    ),
    "The translation model did not return a valid JSON array. Use a model that supports JSON-array output.": (
        "翻译模型未返回有效的 JSON 数组。请使用支持 JSON 数组输出的模型。",
        "翻訳モデルが有効な JSON 配列を返しませんでした。JSON 配列出力に対応したモデルを使用してください。",
    ),
    "Saved API key cannot be read. Re-enter it on this Windows account.": (
        "无法读取已保存的 API 密钥。请在当前 Windows 账户重新输入。",
        "保存済み API キーを読み取れません。この Windows アカウントで再入力してください。",
    ),
    "Speech recognition and shared translation settings": ("语音识别与共享翻译设置", "音声認識と共通翻訳設定"),
    "Settings save automatically when changed. Text fields save when you leave the field.": (
        "设置修改后自动保存。文字输入框在离开时保存。",
        "設定は変更時に自動保存します。文字入力は入力欄から移動すると保存します。",
    ),
    "Shared translation API": ("共享翻译 API", "共通翻訳 API"),
    "Google Translate": ("Google 翻译", "Google 翻訳"),
    "Could not restore this tab's room selection.": (
        "无法恢复此标签页的房间选择。", "このタブのルーム選択を復元できませんでした。",
    ),
    "Apply service switch": ("应用服务切换", "サービス切替を適用"),
    "Active service: {service}. Switch not applied.": (
        "当前服务：{service}。尚未应用切换。", "現在のサービス: {service}。切替は未適用です。",
    ),
    "Active service: {service}.": ("当前服务：{service}。", "現在のサービス: {service}。"),
    "Choose a service, then apply the switch. Other settings save automatically. Test translation uses the selected service without switching live translation.": (
        "选择服务后点击“应用服务切换”才生效。其他设置自动保存。“测试翻译”使用所选服务，不切换实际翻译服务。",
        "サービスを選び、切替を適用してください。他の設定は自動保存されます。翻訳テストは選択中のサービスを使い、実際の翻訳サービスは変更しません。",
    ),
    "Model reasoning": ("模型推理", "モデルの推論"),
    "Service default": ("服务默认", "サービスの既定値"),
    "Disabled (supported models only)": ("关闭（仅限支持的模型）", "無効（対応モデルのみ）"),
    "For Ollama models with thinking enabled, disable reasoning to reserve output for translation. Other services must support reasoning_effort=none.": (
        "Ollama 模型默认开启思考时，可关闭推理，将输出用于翻译。其他服务需支持 reasoning_effort=none。",
        "Ollama モデルの思考が有効な場合、推論を無効にして翻訳に出力を使えます。他のサービスは reasoning_effort=none への対応が必要です。",
    ),
    "Viewer message history": ("观众历史弹幕", "視聴者のメッセージ履歴"),
    "Saved messages from this viewer in this room, newest first.": (
        "该观众在当前房间已保存的历史消息，最新消息在前。",
        "このルームに保存された視聴者のメッセージを新しい順に表示します。",
    ),
    "Chat and gift translation": ("聊天和礼物翻译", "チャットとギフトの翻訳"),
    "Transcription translation": ("转录翻译", "文字起こしの翻訳"),
    "Speech recognition runs locally. Configure translation in the Translation tab. Speech recognition settings apply on the next start.": (
        "语音识别在本机运行。翻译请在“翻译”页面设置。语音识别设置从下次启动时生效。",
        "音声認識はローカルで動作します。翻訳は「翻訳」タブで設定してください。音声認識の設定は次回開始時に反映されます。",
    ),
    "Environment provider (shared)": ("环境配置的翻译服务（共享）", "環境設定の翻訳サービス（共通）"),
    "Save recognition and translation settings": ("保存识别与翻译设置", "認識・翻訳設定を保存"),
    "Speech recognition runs locally. Translation settings below are shared by transcription, chats, gifts, translated speech and dashboard overlays. Saving applies the API settings immediately; speech recognition settings apply on the next start.": (
        "语音识别在本机运行。下方翻译设置由转录、聊天、礼物、翻译朗读及面板生成的叠加层共享。保存后 API 设置立即生效；识别设置从下次启动时生效。",
        "音声認識はローカルで動作します。以下の翻訳設定は文字起こし、チャット、ギフト、翻訳読み上げ、ダッシュボードのオーバーレイで共有します。API 設定は保存後すぐに、認識設定は次回開始時に反映されます。",
    ),
    "All translation uses this provider, base URL, model and API key. Chat and transcription keep their own translation switches and target languages. Previous-sentence context is used only for transcription.": (
        "所有翻译使用此服务、地址、模型及 API 密钥。聊天和转录各自保留翻译开关和目标语言。前文上下文仅用于转录。",
        "すべての翻訳に同じサービス、URL、モデル、API キーを使用します。チャットと文字起こしの有効化と出力言語は個別です。直前の文脈は文字起こしのみに使います。",
    ),
    "Dismiss notification": ("关闭通知", "通知を閉じる"),
    "Live stream notifications": ("直播通知", "ライブ配信通知"),
    "One import signs in to every site it finds. Paste a Cookie header, JSON export or cookies.txt, or leave the box empty to read Firefox, Chrome and Edge on the backend computer. Each site is verified before use. Cookies are saved encrypted for this Windows account and restored after restarting. Clear login also deletes the saved cookies. Expired cookies must be imported again. Credentials are never returned to the page.": (
        "一次导入会登录所有找到的网站。粘贴 Cookie、JSON 或 cookies.txt，留空则读取后端浏览器。每个网站登录前都会验证。Cookie 按当前 Windows 账户加密保存，重启后恢复；清除登录也会删除已保存的 Cookie。过期后需重新导入。凭据不会返回页面。",
        "Cookie、JSON、cookies.txt を入力するか、空欄でバックエンドのブラウザーから読み込みます。各サイトを検証し、現在の Windows アカウントで暗号化して保存・再起動時に復元します。ログイン解除で保存済み Cookie も削除します。期限切れの場合は再取り込みしてください。認証情報はページに返しません。",
    ),
}

_INDEX = {"zh": 0, "ja": 1}


def catalog(lang: str) -> dict[str, str]:
    """All English -> `lang` strings, for front ends that translate in the browser."""
    idx = _INDEX.get(lang)
    return {} if idx is None else {key: value[idx] for key, value in _STRINGS.items()}


def translate(text: str, lang: str, **kwargs) -> str:
    """Return `text` in `lang` (falls back to English) with `{placeholders}` filled in."""
    idx = _INDEX.get(lang)
    out = text
    if idx is not None and text in _STRINGS:
        out = _STRINGS[text][idx]
    return out.format(**kwargs) if kwargs else out
