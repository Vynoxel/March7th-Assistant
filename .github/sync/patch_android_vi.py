"""Re-apply this repo's Android changes on top of upstream's code (run after each sync).

- in-app updaters (Android and desktop): check and download from this repo's releases (Vietnamese notes from
  Changelog_vi_VN.md), GitHub only, since MirrorChyan serves the official build;
- a "vn" game client for the Vietnam build (3T Online, package com.HoYoverse.hkrpgvn);
- a "Vietnamese localization" link under the project page in Settings;
- Vietnamese for hard-coded Android log lines shown in the app (android_vi_logs.py);
- instance and character names shown from the vi_VN po instead of the raw Chinese json keys (ViGameNames.kt).

Each edit is an exact replacement; it is skipped when already applied and fails loudly
when upstream changed the code around it.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
UI = "Android/app/src/main/kotlin/top/m7a/ui/"
REPO = "Vynoxel/March7th-Assistant"
REPO_ID = "1491046892"  # numeric id GitHub redirects /repos/{owner}/{repo} to

VI_DISCLAIMER = (
    '- Chương trình này là dự án mã nguồn mở miễn phí, nếu bạn đã trả tiền thì hãy đòi hoàn tiền ngay!!!\n'
    '\n'
    '- Dự án đang bị đe dọa nghiêm trọng vì nạn bán lại, hãy giúp chúng tôi!!!\n'
    '\n'
    '- Trên Xianyu có hơn 4000 người bán lại! Mỗi đồng bạn trả cho người bán lại đều khiến tự động hóa mã nguồn mở khó khăn hơn, hãy đòi hoàn tiền và tố cáo người bán!!!\n'
    '\n'
    '<h1 style="color:#f18cb9">Lưu ý: phần mềm không cho phép bất kỳ ai bán dưới bất kỳ hình thức nào.</h1>\n'
    '\n'
    '<h1 style="color:#f18cb9">Nếu đã mua trên Xianyu hay nơi khác, có thể dùng ảnh chụp cửa sổ này để đòi hoàn tiền.</h1>\n'
    '\n'
    '(Mirror酱 là đối tác của chúng tôi, cung cấp dịch vụ tăng tốc tải về, không thuộc hành vi bán lại nói trên.)\n'
    '\n'
    'Phần mềm này mã nguồn mở, miễn phí, chỉ dùng để học tập và trao đổi. Nhóm phát triển có quyền giải thích cuối cùng đối với dự án.\n'
    '\n'
    'Mọi vấn đề phát sinh khi dùng phần mềm này không liên quan tới dự án và nhóm phát triển.\n'
    '\n'
    'Lưu ý, theo [Tuyên bố chơi game công bằng của Honkai: Star Rail](https://sr.mihoyo.com/news/111246?nav=news&type=notice) của MiHoYo:\n'
    '\n'
    '    "Nghiêm cấm sử dụng hack, phần mềm tăng tốc, script hoặc công cụ bên thứ ba khác phá hoại tính công bằng của game."\n'
    '    "Khi phát hiện, miHoYo (sau đây gọi là "chúng tôi") sẽ tùy mức độ và số lần vi phạm mà áp dụng các biện pháp như khấu trừ lợi ích vi phạm, khóa tài khoản game, cấm vĩnh viễn tài khoản game."\n'
)

EDITS = {
    # The Vietnamese log table (utils/vi_logs.py) is shared by the APK and the desktop run log.
    "Android/app/build.gradle": [
        # Anchor on the start of a line upstream rarely edits, so new files it adds to these lists don't break it.
        ("        include 'utils/paths.py'", "        include 'utils/vi_logs.py'\n        include 'utils/paths.py'"),
    ],
    # Divergent Universe station names are shown raw (no tr() upstream).
    "app/card/stationprioritysettingcard.py": [
        ('FIXED_STATIONS = {"首领": 0, "休整": 0, "转化": 0}\n',
         'FIXED_STATIONS = {"首领": 0, "休整": 0, "转化": 0}\n'
         'VI_STATIONS = {"首领": "Thủ Lĩnh", "休整": "Nghỉ Ngơi", "转化": "Chuyển hóa", "战斗": "Chiến Đấu", "精英": "Tinh Anh",\n'
         '               "事件": "Sự Kiện", "奖励": "Phần thưởng", "异常": "Dị thường", "铸造": "Rèn đúc", "空白": "Trống",\n'
         '               "商店": "Cửa hàng", "财富": "Tài phú"}\n'),
        ("        self.nameLabel = BodyLabel(name, self)\n        self.nameLabel.setFixedWidth(60)\n",
         "        from module.localization import get_current_language\n"
         "        vi = get_current_language() == \"vi_VN\"\n"
         "        self.nameLabel = BodyLabel(VI_STATIONS.get(name, name) if vi else name, self)\n"
         "        self.nameLabel.setFixedWidth(90 if vi else 60)\n"),
    ],
    # The floating run overlay shows raw output lines; translate each finished line for a Vietnamese UI.
    "app/run/overlay.py": [
        ("        for line in parts:\n            self._lines.append(line)\n",
         "        from module.localization import get_current_language\n"
         "        if get_current_language() == \"vi_VN\":\n"
         "            from utils.vi_logs import translate_line\n"
         "            parts = [translate_line(line) for line in parts]\n"
         "        for line in parts:\n            self._lines.append(line)\n"),
    ],
    # Notification setup guides are plain Chinese HTML upstream, outside the gettext catalog.
    "module/channel_catalog.py": [
        ('        return TUTORIALS.get(self.id, "")\n',
         '        html = TUTORIALS.get(self.id, "")\n'
         '        from module.localization import get_current_language\n'
         '        if get_current_language() == "vi_VN":\n'
         '            from module.vi_channel_tutorials import translate\n'
         '            html = translate(html)\n'
         '        return html\n'),
    ],
    "module/overview/run_log.py": [
        ("        if final and self.box is not None:\n            entries.extend(self._close_box())\n        return entries\n",
         "        if final and self.box is not None:\n            entries.extend(self._close_box())\n"
         "        from module.localization import get_current_language\n"
         "        if entries and get_current_language() == \"vi_VN\":  # display only; the log file keeps Chinese\n"
         "            from dataclasses import replace\n"
         "            from module.localization import tr\n"
         "            from utils.vi_logs import translate\n"
         "            cjk = re.compile(\"[\\u4e00-\\u9fff]\")\n"
         "            field = lambda value: translate(tr(value)) if cjk.search(value) else value  # UI msgids (task names) and nested log lines\n"
         "            entries = [replace(entry, text=translate(entry.text, field)) for entry in entries]\n"
         "        return entries\n"),
    ],
    # The disclaimer is base64 on purpose (upstream fights resellers stripping it): the Chinese text stays as is;
    # a Vietnamese UI shows the full translation instead (the dialog cannot scroll, so not both).
    "app/tools/disclaimer.py": [
        ("from module.localization import tr\n", "from module.localization import tr, get_current_language\n"),
        ("\n\ndef disclaimer(self):\n",
         '\n\nVI_DISCLAIMER = ' + repr(VI_DISCLAIMER) + '\n\n\ndef disclaimer(self):\n'),
        ('markdown.markdown(base64.b64decode(content).decode("utf-8"))',
         'markdown.markdown(VI_DISCLAIMER if get_current_language() == "vi_VN" else base64.b64decode(content).decode("utf-8"))'),
        ('MessageBoxDisclaimer(base64.b64decode("5YWN6LSj5aOw5piO").decode("utf-8"),',
         'MessageBoxDisclaimer("Miễn trừ trách nhiệm" if get_current_language() == "vi_VN" else base64.b64decode("5YWN6LSj5aOw5piO").decode("utf-8"),'),
    ],
    "app/card/messagebox_custom.py": [
        ("from module.localization import tr, get_raw_instance_names,", "from module.localization import tr, get_current_language, get_raw_instance_names,"),
        ('            title=base64.b64decode("6ZiF6K+75pe26Ze05aSq55+t5LqG77yM5aSa5YGc55WZ5LiA5Lya5ZCnKO+8vuKIgO+8vuKXjyk=").decode("utf-8"),',
         '            title="Bạn đọc nhanh quá, ở lại thêm chút nhé (＾∀＾●)" if get_current_language() == "vi_VN" else base64.b64decode("6ZiF6K+75pe26Ze05aSq55+t5LqG77yM5aSa5YGc55WZ5LiA5Lya5ZCnKO+8vuKIgO+8vuKXjyk=").decode("utf-8"),'),
    ],
    UI + "AppUpdater.kt": [
        ('"https://github.com/moesnow/March7thAssistant/releases"', f'"https://github.com/{REPO}/releases"'),
    ],
    UI + "UpdateHistory.kt": [
        ('CHANGELOG_PATH = "assets/docs/Changelog.md"', 'CHANGELOG_PATH = "assets/docs/Changelog_vi_VN.md"'),
        ('"https://github.com/moesnow/March7thAssistant/blob/', f'"https://github.com/{REPO}/blob/'),
        # Our tags (v<upstream>.<n>) have no changelog heading; show the history as partial.
        ('    require(recorded != null || target.isPrerelease) { "累计更新日志未包含目标版本" }\n',
         '    // vi build: a tag without its own changelog heading still shows its release notes\n'),
        # Card 1 "vX.Y.Z.n (Việt hóa)": our notes (upstream part is in an m7a:hide block); card 2: the upstream base version.
        ('    val latest = VersionNote(release.version, ',
         '    val latest = VersionNote("${release.version} (Việt hóa)", '),
        ('    return UpdateHistory(listOf(latest) + skipped, partial = recorded == null || versions.firstKey() > installed)\n',
         '    val base = versions.lowerEntry(target)?.takeIf { recorded == null && it.key <= installed && it.value.version == release.version.substringBeforeLast(".") }?.value\n'
         '    return UpdateHistory(listOf(latest) + listOfNotNull(base) + skipped, partial = versions.firstKey() > installed)\n'),
    ],
    # A 164 MB download over mobile data often drops once; resume it a few times before giving up.
    UI + "FeedbackScreen.kt": [
        ('private val startedFormat = DateTimeFormatter.ofPattern("M月d日 HH:mm", Locale.CHINA)\n',
         'private val startedFormat = DateTimeFormatter.ofPattern(\n'
         '    if (Locale.getDefault().language == "vi") "dd/MM HH:mm" else "M月d日 HH:mm", Locale.CHINA,\n'
         ')\n'),
    ],
    UI + "UpdateNotes.kt": [
        ("    val latest = remember(release) { listOf(VersionNote(release.version, cleanUpdateNote(release.notes))) }\n",
         "    val latest = remember(release) { viReleaseCards(release.version, release.notes) }\n"),
    ],
    # GitHub's CDN sometimes slows one connection to a trickle (~10 KB/s) without dropping it, so the read
    # timeout never fires. Reconnect (resuming) when a 20 s window brings under 512 KB.
    UI + "ApkUpdateDownload.kt": [
        ("                    var reportedAt = System.nanoTime()\n",
         "                    var reportedAt = System.nanoTime()\n"
         "                    var windowAt = reportedAt\n"
         "                    var windowFrom = start\n"),
        ("                            progress(received, candidate.size)\n"
         "                            reportedAt = now\n"
         "                        }\n",
         "                            progress(received, candidate.size)\n"
         "                            reportedAt = now\n"
         "                        }\n"
         "                        if (resumable && now - windowAt >= 20_000_000_000L) {\n"
         "                            if (received - windowFrom < 512L * 1024) throw UpdateException(UpdateProblem.NETWORK)\n"
         "                            windowAt = now\n"
         "                            windowFrom = received\n"
         "                        }\n"),
    ],
    UI + "UpdateApkStore.kt": [
        ("import kotlinx.coroutines.Dispatchers\n",
         "import kotlinx.coroutines.Dispatchers\nimport kotlinx.coroutines.delay\n"),
        ("            transferApk(candidate, part, source, openConnection) { received, total ->\n"
         "                onState(UpdatePackageState.Downloading(received, total))\n"
         "            }\n",
         "            var attempt = 0\n"
         "            while (true) {\n"
         "                val before = part.length()\n"
         "                try {\n"
         "                    transferApk(candidate, part, source, openConnection) { received, total ->\n"
         "                        onState(UpdatePackageState.Downloading(received, total))\n"
         "                    }\n"
         "                    break\n"
         "                } catch (error: IOException) {\n"
         "                    val network = error !is UpdateException || error.problem == UpdateProblem.NETWORK\n"
         "                    // a drop after some progress resumes again; only stalls with no new bytes count\n"
         "                    if (part.length() > before) attempt = 0\n"
         "                    if (source != UpdateSource.GITHUB || !network || ++attempt >= 8) throw error\n"
         "                    delay(2_000L * attempt)\n"
         "                }\n"
         "            }\n"),
    ],
    UI + "GitHubUpdateApi.kt": [
        ('REPOSITORY = "/repos/moesnow/March7thAssistant"', f'REPOSITORY = "/repos/{REPO}"'),
        ('"$REPOSITORY/releases" to "/repositories/680196753/releases"',
         f'"$REPOSITORY/releases" to "/repositories/{REPO_ID}/releases"'),
        ('"$REPOSITORY/contents/$CHANGELOG_PATH" to "/repositories/680196753/contents/$CHANGELOG_PATH"',
         f'"$REPOSITORY/contents/$CHANGELOG_PATH" to "/repositories/{REPO_ID}/contents/$CHANGELOG_PATH"'),
    ],
    # Phones get the arm64-only APK (~47 MB smaller); x86_64 emulators keep the universal one.
    UI + "GitHubUpdateReleases.kt": [
        ('internal const val ANDROID_ASSET = "March7thAssistant_full_android.apk"\n',
         'internal val ANDROID_ASSET = if (android.os.Build.SUPPORTED_ABIS?.firstOrNull() == "arm64-v8a") {\n'
         '    "March7thAssistant_full_android_arm64.apk"\n'
         '} else {\n'
         '    "March7thAssistant_full_android.apk"\n'
         '}\n'),
    ],
    UI + "UpdateScreen.kt": [
        ("var source by remember(preferences) { mutableStateOf(preferences.source) }",
         "var source by remember(preferences) { mutableStateOf(UpdateSource.GITHUB) }"),
        ("UpdateSource.entries.map { it to tr(it.title) }, source, select,",
         "listOf(UpdateSource.GITHUB).map { it to tr(it.title) }, source, select,"),
    ],
    # Vietnam build: same game and server group as global, its own package.
    "module/game_clients.py": [
        ('                  server="global"),\n)',
         '                  server="global"),\n'
         '    AdbGameClient("vn", "越南服", "《崩坏：星穹铁道》越南服", "com.HoYoverse.hkrpgvn",\n'
         '                  "com.mihoyo.combosdk.ComboSDKActivity", ("com.mihoyo.combosdk.ComboSDKActivity",),\n'
         '                  server="global"),\n)'),
    ],
    "Android/app/src/main/kotlin/top/m7a/GameClient.kt": [
        ('GLOBAL("global", "com.HoYoverse.hkrpgoversea");',
         'GLOBAL("global", "com.HoYoverse.hkrpgoversea"),\n    VN("vn", "com.HoYoverse.hkrpgvn");'),
        ('get() = if (this == GLOBAL) "global" else "cn"',
         'get() = if (this == GLOBAL || this == VN) "global" else "cn"'),
    ],
    # "Which game" picker (GameChoice) lists the phone clients; add the VN one after Global.
    UI + "WebCloudUi.kt": [
        ("    GLOBAL(GameClient.GLOBAL),\n", "    GLOBAL(GameClient.GLOBAL),\n    VN(GameClient.VN),\n"),
        ("        GameChoice.GLOBAL -> R.string.game_choice_global_detail\n",
         "        GameChoice.GLOBAL -> R.string.game_choice_global_detail\n        GameChoice.VN -> R.string.game_choice_vn_detail\n"),
    ],
    UI + "Texts.kt": [
        ("    if (type != InstanceType.CRIMSON_CALYX) return name\n"
         "    val bud = catalog.instances[type].orEmpty().firstOrNull { it.id == name }?.detail ?: return name\n"
         "    return tr(R.string.option_instance_summary, name, bud)\n",
         "    val item = catalog.instances[type].orEmpty().firstOrNull { it.id == name } ?: return name\n"
         "    if (type != InstanceType.CRIMSON_CALYX) return item.title\n"
         "    val bud = item.detail ?: return item.title\n"
         "    return tr(R.string.option_instance_summary, item.title, bud)\n"),
        ("        GameClient.GLOBAL -> R.string.client_global\n",
         "        GameClient.GLOBAL -> R.string.client_global\n        GameClient.VN -> R.string.client_vn\n"),
    ],
    UI + "SettingsScreen.kt": [
        ("import androidx.compose.ui.platform.LocalDensity\n",
         "import androidx.compose.ui.platform.LocalDensity\nimport androidx.compose.ui.platform.LocalUriHandler\n"),
        ("                onClick = actions.openProjectPage,\n"
         "                trailing = { Icon(M7Icons.OpenInNew, null, Modifier.size(20.dp), tint = scheme.outline) },\n"
         "            )\n",
         "                onClick = actions.openProjectPage,\n"
         "                trailing = { Icon(M7Icons.OpenInNew, null, Modifier.size(20.dp), tint = scheme.outline) },\n"
         "            )\n"
         "            RowDivider()\n"
         "            val uriHandler = LocalUriHandler.current\n"
         "            SettingRow(\n"
         "                tr(R.string.settings_vi_project),\n"
         "                summary = tr(R.string.settings_vi_project_summary),\n"
         "                onClick = { uriHandler.openUri(\"https://github.com/Vynoxel/March7th-Assistant\") },\n"
         "                trailing = { Icon(M7Icons.OpenInNew, null, Modifier.size(20.dp), tint = scheme.outline) },\n"
         "            )\n"),
        # In-app language picker (ViLanguage.kt, ui/ViLanguageRow.kt).
        ("            HolidayThemeRow(appearance)\n",
         "            HolidayThemeRow(appearance)\n            RowDivider()\n            ViLanguageRow(state.busy)\n"),
    ],
    "Android/app/src/main/kotlin/top/m7a/MainActivity.kt": [
        ("class MainActivity : ComponentActivity() {\n",
         "class MainActivity : ComponentActivity() {\n"
         "    override fun attachBaseContext(newBase: Context) = super.attachBaseContext(newBase.withAppLanguage())\n\n"),
        # GitHub only, without the MirrorChyan fallback (it would offer the official build).
        ("            resolveAndroidUpdateRelease(\n"
         "                channel = channel,\n"
         "                source = preferences.source,\n"
         "                readCdk = { if (preferences.hasCdk) preferences.readCdk() else null },\n"
         "                fetchGitHub = GitHubUpdateReleases::latest,\n"
         "                fetchMirror = { ch, cdk ->\n"
         "                    MirrorUpdateReleases.latest(ch, BuildConfig.VERSION_NAME, cdk, Build.SUPPORTED_ABIS.toList())\n"
         "                },\n"
         "            )\n",
         "            GitHubUpdateReleases.latest(channel)\n"),
    ],
    "Android/app/src/main/kotlin/top/m7a/TaskRunnerService.kt": [
        ("class TaskRunnerService : Service() {\n",
         "class TaskRunnerService : Service() {\n"
         "    override fun attachBaseContext(newBase: Context) = super.attachBaseContext(newBase.withAppLanguage())\n\n"),
    ],
    # Desktop updater: this repo's releases on GitHub (MirrorChyan serves the official build).
    "module/update/version_check.py": [
        ('GITHUB_REPO = "moesnow/March7thAssistant"', f'GITHUB_REPO = "{REPO}"'),
        ('    if need_asset and source == "MirrorChyan" and clean_cdk:\n',
         '    if False:  # Vietnamese build: MirrorChyan only has the official build\n'),
        # Nor may a failed GitHub check fall back to MirrorChyan's notes: they describe the official release.
        ("    mirrorchyan_manifest_fallback: bool = True,\n", "    mirrorchyan_manifest_fallback: bool = False,\n"),
    ],
    "app/tools/check_update.py": [
        ('            if in_app_update and source == "MirrorChyan" and cdk:\n',
         '            if False:  # Vietnamese build: MirrorChyan only has the official build\n'),
    ],
    # Vietnamese for the app's own Chinese log lines, at display time (ViAppLog.kt).
    "Android/app/src/main/kotlin/top/m7a/TaskController.kt": [
        (".map { CatalogItem(it, it, names.getString(it)) }",
         ".map { CatalogItem(it, viGameName(context, it), viGameName(context, names.getString(it))) }"),
        (".map { CatalogItem(it, characters.getString(it)) }",
         ".map { CatalogItem(it, viGameName(context, characters.getString(it))) }"),
        ("logFile.readRunLog(LOG_LINES).map { it.forDisplay(tracebackFallback) }",
         "logFile.readRunLog(LOG_LINES).map { it.forDisplay(tracebackFallback).viDisplay(context) }"),
        ("logData.update { (it + entry.forDisplay(tracebackFallback)).takeLast(LOG_LINES) }",
         "logData.update { (it + entry.forDisplay(tracebackFallback).viDisplay(context)).takeLast(LOG_LINES) }"),
    ],
    "Android/app/src/main/AndroidManifest.xml": [
        ('        <package android:name="com.HoYoverse.hkrpgoversea" />\n',
         '        <package android:name="com.HoYoverse.hkrpgoversea" />\n'
         '        <package android:name="com.HoYoverse.hkrpgvn" />\n'),
        ('    <application\n', '    <application\n        android:name=".ViApplication"\n'),
        # Launcher keeps "March7th Assistant"; app_name (shown inside the app) is translated.
        ('        android:label="@string/app_name"\n', '        android:label="@string/launcher_name"\n'),
    ],
    "Android/app/src/main/res/values/strings.xml": [
        ('    <string name="app_name">三月七小助手</string>\n',
         '    <string name="app_name">三月七小助手</string>\n'
         '    <string name="launcher_name">@string/app_name</string>\n'),
        ('    <string name="settings_project_summary">github.com/moesnow/March7thAssistant</string>\n',
         '    <string name="settings_project_summary">github.com/moesnow/March7thAssistant</string>\n'
         '    <string name="settings_vi_project">越南语汉化</string>\n'
         '    <string name="settings_vi_language">应用语言</string>\n'
         '    <string name="settings_vi_language_summary">切换后应用会自动重启</string>\n'
         '    <string name="settings_vi_language_busy">任务运行期间不能切换</string>\n'
         '    <string name="settings_vi_language_system">跟随系统</string>\n'
         '    <string name="settings_vi_project_summary">github.com/Vynoxel/March7th-Assistant</string>\n'),
        ('    <string name="client_global">国际服</string>\n',
         '    <string name="client_global">国际服</string>\n'
         '    <string name="client_vn">越南服</string>\n'
         '    <string name="game_choice_vn_detail">越南服（3T Online），游戏语言需为简体中文</string>\n'),
    ],
    "Android/app/src/main/python/android_task.py": [
        ('        self.bridge.log(time_ms, level, "TASK", message, title is not None)\n',
         '        shown = _vi_log(message) if getattr(self, "vi", False) else message\n'
         '        self.bridge.log(time_ms, level, "TASK", shown, title is not None)\n'),
        ("    handler = _TaskLog(bridge, visible_level=effective_level)\n",
         "    handler = _TaskLog(bridge, visible_level=effective_level)\n"
         '    handler.vi = language == "vi_VN"\n'),
        ("class _TaskLog(logging.Handler):\n",
         "try:\n"
         "    from android_vi_logs import translate as _vi_log\n"
         "except ImportError:\n"
         "    def _vi_log(message):\n"
         "        return message\n"
         "\n\n"
         "class _TaskLog(logging.Handler):\n"),
    ],
}

for name, edits in EDITS.items():
    path = root / name
    text = path.read_text(encoding="utf-8")
    for old, new in edits:
        if new in text:
            continue
        assert text.count(old) == 1, f"{name}: expected one copy of {old!r}"
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


def gen_game_names():
    """ViGameNames.kt: every name in instance_names.json / character_names.json -> its vi_VN po translation."""
    import json, re
    po = (root / "assets/locales/vi_VN/LC_MESSAGES/march7th.po").read_text(encoding="utf-8")
    unq = lambda t: json.loads(f'"{t}"')
    tr = {unq(k): unq(v) for k, v in re.findall(r'^msgid "((?:[^"\\]|\\.)*)"\nmsgstr "((?:[^"\\]|\\.)*)"', po, re.M) if v}
    load = lambda f: json.loads((root / "assets/config" / f).read_text(encoding="utf-8"))
    names = set(load("character_names.json").values())
    for group in load("instance_names.json").values():
        for key, value in group.items():
            names |= {key, value}
    out = {}
    for name in sorted(names):
        # cavern details list characters, "A / B / C"
        parts = [tr.get(part) for part in name.split(" / ")]
        vi = tr.get(name) or (" / ".join(parts) if all(parts) else None)
        if vi and vi != name:
            out[name] = vi
    esc = lambda t: t.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")
    rows = "".join(f'    "{esc(k)}" to "{esc(v)}",\n' for k, v in out.items())
    (root / "Android/app/src/main/kotlin/top/m7a/ViGameNames.kt").write_text(
        "// Generated by .github/sync/patch_android_vi.py from the vi_VN po. Do not edit.\n"
        "package top.m7a\n\nimport android.content.Context\n\n"
        f"private val names = mapOf(\n{rows})\n\n"
        "/** Display name only; config keeps the Chinese id. */\n"
        "internal fun viGameName(context: Context, name: String): String =\n"
        '    if (context.resources.configuration.locales[0].language != "vi") name else names[name] ?: name\n',
        encoding="utf-8")
    return len(out), len(names)


print("android vi patches applied, game names %d/%d" % gen_game_names())
