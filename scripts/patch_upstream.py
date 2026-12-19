#!/usr/bin/env python3
"""Brand the GPL-3.0 Android ByeDPI v0.17.3 project as Freedom Connect."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()

def replace_once(path: str, old: str, new: str) -> None:
    p = root / path
    data = p.read_text(encoding="utf-8")
    if old not in data:
        raise SystemExit(f"Expected text not found in {path}: {old!r}")
    p.write_text(data.replace(old, new, 1), encoding="utf-8")

def replace_string(path: str, key: str, value: str) -> None:
    p = root / path
    data = p.read_text(encoding="utf-8")
    pattern = rf'(<string name="{re.escape(key)}"[^>]*>).*?(</string>)'
    data, count = re.subn(pattern, lambda m: m.group(1) + value + m.group(2), data, count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"Could not patch string {key} in {path}")
    p.write_text(data, encoding="utf-8")

# Pin Kotlin Gradle plugin to a published version; upstream currently declares
# 2.4.21, which is not resolvable from the configured plugin repositories.
replace_once(
    "build.gradle.kts",
    'id("org.jetbrains.kotlin.android") version "2.4.21" apply false',
    'id("org.jetbrains.kotlin.android") version "2.2.21" apply false',
)

# Keep the upstream Kotlin namespace intact: JNI symbol names depend on it.
# Only the installed Android package ID and visible product name are changed.
replace_once(
    "app/build.gradle.kts",
    'applicationId = "com.bariskeser.byedpi"',
    'applicationId = "com.freedomconnect.app"',
)
replace_once("app/build.gradle.kts", "?: 14", "?: 15")
replace_once(
    "app/build.gradle.kts",
    '?: "3.0.0"',
    '?: "3.0.1"',
)

ru = {
    "app_name": "Freedom Connect",
    "vpn_connect": "ПОДКЛЮЧИТЬ",
    "vpn_disconnect": "ОТКЛЮЧИТЬ",
    "vpn_connected": "Подключено",
    "vpn_disconnected": "Не подключено",
    "proxy_up": "Локальный прокси работает",
    "proxy_down": "Локальный прокси выключен",
    "proxy_start": "Запустить",
    "proxy_stop": "Остановить",
    "settings": "Настройки",
    "vpn_permission_denied": "Разрешение VPN не получено",
    "settings_unavailable": "Сначала отключи соединение, затем меняй настройки",
    "title_settings": "Настройки",
    "save_logs": "Сохранить журнал",
    "reset_settings": "Сбросить",
    "logs_failed": "Не удалось получить журнал",
    "proxy_address": "%1$s:%2$s",
    "theme_settings": "Тема",
    "mode_setting": "Режим",
    "dbs_ip_setting": "DNS",
    "bye_dpi_proxy_ip_setting": "Адрес прокси",
    "byedpi_proxy_port_setting": "Порт прокси",
    "byedpi_max_connections_setting": "Максимум соединений",
    "byedpi_buffer_size_setting": "Размер буфера",
    "byedpi_default_ttl_setting": "Стандартный TTL",
    "byedpi_no_domain_setting": "Не разрешать домены",
    "byedpi_desync_method_setting": "Метод десинхронизации",
    "byedpi_split_position_setting": "Позиция разделения",
    "byedpi_split_at_host_setting": "Разделять на Host",
    "byedpi_fake_ttl_setting": "TTL фальшивых пакетов",
    "byedpi_host_mixed_case_setting": "Смешанный регистр Host",
    "byedpi_domain_mixed_case_setting": "Смешанный регистр домена",
    "byedpi_host_remove_spaces_setting": "Удалять пробелы Host",
    "byedpi_tlsrec_enabled_setting": "Разделять TLS-запись",
    "byedpi_tlsrec_position_setting": "Позиция разделения TLS",
    "byedpi_tlsrec_at_sni_setting": "Разделять на SNI",
    "version": "Версия",
    "source_code_link": "Исходный код",
    "byedpi_readme_link": "Что означают эти параметры?",
    "failed_to_start": "Не удалось запустить: %1$s",
    "vpn_channel_name": "VPN",
    "proxy_channel_name": "Прокси",
    "notification_title": "Freedom Connect",
    "vpn_notification_content": "Локальный DPI-обход активен",
    "proxy_notification_content": "Локальный прокси активен",
    "general_category": "Основные",
    "byedpi_category": "Ядро DPI",
    "about_category": "О приложении",
    "command_line_editor": "Редактор параметров",
    "ui_editor": "Простые настройки",
    "use_command_line_settings": "Использовать параметры командной строки",
    "desync_http": "Обрабатывать HTTP",
    "desync_https": "Обрабатывать HTTPS",
    "desync_udp": "Обрабатывать UDP",
    "oob_data": "OOB-данные",
    "sni_of_fake_packet": "SNI фальшивого пакета",
    "byedpi_proxy": "Прокси",
    "byedpi_desync": "Десинхронизация",
    "command_line_arguments": "Параметры командной строки",
    "byedpi_hosts_mode_setting": "Списки доменов",
    "byedpi_hosts_blacklist_setting": "Чёрный список доменов",
    "byedpi_hosts_whitelist_setting": "Белый список доменов",
    "byedpi_tcp_fast_open_setting": "TCP Fast Open",
    "byedpi_udp_fake_count": "Количество UDP-фейков",
    "ipv6_setting": "IPv6",
    "byedpi_fake_offset_setting": "Смещение фейкового пакета",
    "byedpi_drop_sack_setting": "Отключить SACK",
    "desync_udp_category": "UDP",
    "desync_http_category": "HTTP",
    "desync_https_category": "HTTPS",
    "byedpi_protocols_category": "Протоколы",
    "byedpi_protocols_hint": "Сними все отметки, чтобы обрабатывать весь трафик",
    "turkey_preset_setting": "Профили провайдера",
    "invalid_value": "Недопустимое значение для %1$s: %2$s",
    "documentation": "Документация",
    "nav_home": "Главная",
    "about_tagline": "Локальный обход DPI без удалённого сервера",
    "about_engine": "Ядро: ByeDPI v0.17.3",
    "battery_opt_title": "Разрешить работу в фоне",
    "battery_opt_message": "Некоторые телефоны ограничивают фоновые приложения. Если соединение отключается при погашенном экране, разреши Freedom Connect работать без ограничений батареи. Это необязательно.",
    "battery_opt_allow": "Открыть настройки",
    "battery_opt_later": "Позже",
    "th_connection_label": "СОСТОЯНИЕ СОЕДИНЕНИЯ",
    "boot_category": "Автозапуск",
    "boot_title": "Подключаться при запуске телефона",
    "boot_summary": "Автоматически запускать выбранный режим после включения телефона.",
    "split_title": "Приложения для обхода",
    "split_summary": "Выбранные приложения проходят через локальный DPI-обход. Остальные работают напрямую.",
    "split_header_title": "Приложения для DPI-обхода",
    "split_header_body": "Отмеченные приложения проходят через Freedom Connect. Остальные используют обычное соединение.",
    "split_hint": "Изменения применятся при следующем подключении.",
    "split_search_hint": "Найти приложение",
    "split_empty": "Приложения не найдены",
    "st_title": "Автоподбор стратегии",
    "st_summary": "Найти самый быстрый рабочий вариант",
    "st_hint": "Проверяется до 15 вариантов по очереди. Укажи сайт, который не открывается. Время зависит от сети и тайм-аутов.",
    "st_host_hint": "Сайт для проверки",
    "st_host_required": "Укажи адрес сайта",
    "st_start": "Проверить до 15 стратегий",
    "st_stop": "Остановить проверку",
    "st_blocked": "Сначала отключи соединение",
    "st_idle": "Готово к проверке",
    "st_stopping": "Остановка…",
    "st_done": "Проверка завершена",
    "st_no_success": "Рабочая стратегия не найдена",
    "st_cancelled": "Проверка остановлена",
    "st_testing": "Проверяется…",
    "st_testing_name": "Проверяется: %1$s",
    "st_pending": "Ожидание",
    "st_latency": "%1$d мс",
    "st_failed": "Не удалось",
    "st_timeout": "Тайм-аут",
    "st_progress": "%1$d / %2$d",
    "st_best_badge": "ЛУЧШАЯ",
    "st_apply": "Применить лучшую стратегию",
    "st_applied": "Применена стратегия: %1$s",
    "st_extra_name": "Стратегия %1$d",
    "vpn_disclosure_title": "Использование локального VPN",
    "vpn_disclosure_text": "Freedom Connect использует системный Android VpnService только для перенаправления трафика на локальный прокси 127.0.0.1. Удалённый VPN-сервер не используется. Приложение не скрывает IP-адрес и не добавляет шифрование. Сетевой трафик обрабатывается на устройстве.",
    "vpn_disclosure_agree": "Согласен",
    "vpn_disclosure_decline": "Отмена",
    "vpn_disclosure_declined_hint": "VPN не запущен.",
    "pref_vpn_disclosure_title": "Информация о VPN",
    "pref_vpn_disclosure_summary": "Посмотреть описание работы локального туннеля",
    "notif_rationale_title": "Разрешение уведомлений",
    "notif_rationale_text": "Уведомление показывает состояние соединения и позволяет остановить его.",
    "privacy_policy": "Политика конфиденциальности",
    "no_browser_found": "Не найдено приложение для открытия ссылки.",
    "service_blocked_by_test": "Дождись завершения проверки стратегии."
}

strings_path = "app/src/main/res/values/strings.xml"
for key, value in ru.items():
    replace_string(strings_path, key, value)

# Translate the visible preference arrays used by Russian-language devices.
arrays_path = root / "app/src/main/res/values/arrays.xml"
arrays_xml = arrays_path.read_text(encoding="utf-8")
array_values = {
    "themes": ["Системная", "Светлая", "Тёмная"],
    "byedpi_modes": ["VPN", "Прокси"],
    "byedpi_desync_methods": ["Нет", "Разделение", "Перестановка", "Фальшивые пакеты", "Внеполосные данные", "Смешанный режим"],
    "byedpi_hosts_modes": ["Выключено", "Чёрный список", "Белый список"],
}
for name, values in array_values.items():
    pattern = rf'(<array name="{re.escape(name)}">).*?(</array>)'
    body = "\n".join(f"        <item>{value}</item>" for value in values)
    arrays_xml, count = re.subn(
        pattern,
        lambda m: m.group(1) + "\n" + body + "\n    " + m.group(2),
        arrays_xml,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise SystemExit(f"Could not translate array {name}")
arrays_path.write_text(arrays_xml, encoding="utf-8")

# Keep the English translation consistent for the app name and engine version.
en_path = "app/src/main/res/values-en/strings.xml"
replace_string(en_path, "app_name", "Freedom Connect")
replace_string(en_path, "notification_title", "Freedom Connect")
replace_string(en_path, "about_engine", "DPI engine: ByeDPI v0.17.3")
replace_string(en_path, "st_hint", "Up to 15 variants are tested one by one. Enter a site that does not open. Duration depends on network response and timeouts.")
replace_string(en_path, "st_start", "Test up to 15 strategies")

# Replace ByeDPI wordmarks with the Freedom Connect name while retaining the upstream shield artwork.
main_layout = root / "app/src/main/res/layout/activity_main.xml"
layout = main_layout.read_text(encoding="utf-8")
layout, count = re.subn(
    r'<ImageView\b[^>]*android:src="@drawable/wordmark_byedpi"[^>]*/>',
    '''<TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="@string/app_name"
                    android:textSize="24sp"
                    android:textStyle="bold"
                    android:letterSpacing="0.04"
                    android:textColor="@color/th_text1" />''',
    layout,
    count=2,
    flags=re.S,
)
if count != 2:
    raise SystemExit(f"Expected two wordmarks, replaced {count}")

main_layout.write_text(layout, encoding="utf-8")

settings_layout_path = root / "app/src/main/res/layout/activity_settings.xml"
settings_layout = settings_layout_path.read_text(encoding="utf-8")
settings_layout, count = re.subn(
    r'<ImageView\b[^>]*android:src="@drawable/wordmark_byedpi"[^>]*/>',
    '''<TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="@string/app_name"
                android:textSize="20sp"
                android:textStyle="bold"
                android:textColor="@color/th_text1" />''',
    settings_layout,
    count=1,
    flags=re.S,
)
if count != 1:
    raise SystemExit("Could not replace settings screen wordmark")
settings_layout_path.write_text(settings_layout, encoding="utf-8")

# The auto strategy tester is kept short and network-agnostic rather than using ISP presets for Turkey.
test_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestActivity.kt"
activity = test_activity_path.read_text(encoding="utf-8")
strategy_list = """        private val EXTRA_ARGS = listOf(
            "--disorder 1",
            "--split 1 --disorder 3+s",
            "--fake -1 --ttl 8",
            "--fake -1 --ttl 10",
            "--fake -1 --ttl 5",
            "--tlsrec 3+s --auto=torst --timeout 3",
            "--disorder 1 --tlsrec 3+s",
            "--split 1+s",
            "--split 1 --disorder 3",
            "--oob 3+s",
            "--disoob 3+s --disorder 7",
            "--split 1 --tlsrec 3+s",
            "--disorder 1 --auto=torst --tlsrec 3+s",
            "--fake -1 --ttl 8 --auto=torst --fake -1 --ttl 5",
            "--split 1 --disorder 3+s --auto=torst --tlsrec 3+s",
        )"""
activity, count = re.subn(
    r"        private val EXTRA_ARGS = listOf[(](?s:.*?)        [)]",
    lambda _: strategy_list,
    activity,
    count=1,
    flags=re.S,
)
if count != 1:
    raise SystemExit("Could not expand the upstream strategy list")
activity, count = re.subn(
    r'    private fun buildCandidates\(\): List<StrategyCandidate> \{.*?\n    \}\n\n    /\*\* Formats the numbered fallback name',
    '''    private fun buildCandidates(): List<StrategyCandidate> =
        EXTRA_ARGS.take(15).mapIndexed { index, args ->
            StrategyCandidate(name = extraStrategyName(index + 1), args = args)
        }

    /** Formats the numbered fallback name''',
    activity,
    count=1,
    flags=re.S,
)
if count != 1:
    raise SystemExit("Could not replace strategy candidate builder")
activity = activity.replace(
    '''    private val itemViews = mutableListOf<ItemStrategyBinding>()''',
    '''    private val itemViews = mutableListOf<ItemStrategyBinding>()
    private var autoApply = false
    private var autoApplyHandled = false''',
    1,
)
activity = activity.replace(
    '''        viewModel.ensureCandidates(buildCandidates())''',
    '''        viewModel.ensureCandidates(buildCandidates())
        autoApply = intent.getBooleanExtra("auto_apply", false)
        if (autoApply) binding.hostInput.setText("telegram.org")''',
    1,
)
activity = activity.replace(
    '''        lifecycleScope.launch {
            repeatOnLifecycle(Lifecycle.State.STARTED) {
                viewModel.state.collect { render(it) }
            }
        }''',
    '''        lifecycleScope.launch {
            repeatOnLifecycle(Lifecycle.State.STARTED) {
                viewModel.state.collect { render(it) }
            }
        }
        if (autoApply) binding.root.post { startTest() }''',
    1,
)
activity = activity.replace(
    '''    private fun render(state: StrategyUiState) {
        if (itemViews.size''',
    '''    private fun render(state: StrategyUiState) {
        if (autoApply && state.status == StrategyStatus.Done && !autoApplyHandled) {
            autoApplyHandled = true
            binding.root.post { applyBest() }
        }
        if (itemViews.size''',
    1,
)
test_activity_path.write_text(activity, encoding="utf-8")

tester_path = root / "app/src/main/java/com/bariskeser/byedpi/core/StrategyTester.kt"
tester = tester_path.read_text(encoding="utf-8")
tester = tester.replace("import java.net.SocketTimeoutException", "import java.net.SocketTimeoutException\nimport java.net.Socket")
tester = tester.replace("const val CONNECT_TIMEOUT_MS = 5000", "const val CONNECT_TIMEOUT_MS = 6000")
tester = tester.replace("const val READ_TIMEOUT_MS = 5000", "const val READ_TIMEOUT_MS = 6000")
tester = tester.replace("const val SETTLE_DELAY_MS = 400L", "const val SETTLE_DELAY_MS = 150L")
tester = tester.replace("const val STOP_JOIN_TIMEOUT_MS = 3000L", "const val STOP_JOIN_TIMEOUT_MS = 1200L")
tester = tester.replace(
    """            delay(SETTLE_DELAY_MS)
            return withContext(Dispatchers.IO) { probe() }""",
    """            delay(SETTLE_DELAY_MS)
            val ready = withContext(Dispatchers.IO) { waitForProxy() }
            if (!ready) return StrategyResult(StrategyOutcome.Failed, null)
            return withContext(Dispatchers.IO) { probe() }""",
    1,
)
tester = tester.replace(
    """    private fun probe(): StrategyResult {""",
    """    // JNI startup is asynchronous; wait until the SOCKS listener is actually ready.
    private fun waitForProxy(): Boolean {
        val deadline = System.nanoTime() + 4_000_000_000L
        while (System.nanoTime() < deadline) {
            try {
                Socket().use { it.connect(InetSocketAddress(PROXY_IP, PROXY_PORT), 250) }
                return true
            } catch (_: IOException) {
                Thread.sleep(100)
            }
        }
        return false
    }

    private fun probe(): StrategyResult {""",
    1,
)
tester_path.write_text(tester, encoding="utf-8")

# Add a direct entry to the strategy test from the main menu.
menu_path = root / "app/src/main/res/menu/menu_main.xml"
menu = menu_path.read_text(encoding="utf-8")
anchor = '''    <item
        android:id="@+id/action_save_logs"'''
if anchor not in menu:
    raise SystemExit("Could not find main menu insertion point")
menu = menu.replace(
    anchor,
    '''    <item
        android:id="@+id/action_strategy_test"
        android:orderInCategory="2"
        android:title="Автоподбор стратегии (15 вариантов)"
        app:showAsAction="never" />

    <item
        android:id="@+id/action_save_logs"''',
    1,
)
menu_path.write_text(menu, encoding="utf-8")

activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
activity = activity_path.read_text(encoding="utf-8")
anchor = '''            R.id.action_save_logs -> {'''
if anchor not in activity:
    raise SystemExit("Could not find MainActivity menu handler")
activity = activity.replace(
    anchor,
    '''            R.id.action_strategy_test -> {
                if (status == AppStatus.Halted) {
                    startActivity(Intent(this, StrategyTestActivity::class.java))
                } else {
                    Toast.makeText(this, R.string.st_blocked, Toast.LENGTH_SHORT).show()
                }
                true
            }

            R.id.action_save_logs -> {''',
    1,
)
activity_path.write_text(activity, encoding="utf-8")

# Ensure the README in the build tree identifies the upstream license and version.
readme = root / "README.md"
readme.write_text(
    """# Freedom Connect

Freedom Connect is an Android no-root DPI-circumvention client based on the GPL-3.0
BarisKeser-ByeDPI project and its ByeDPI v0.17.3 native engine.

- Local SOCKS5 DPI engine; no remote VPN server.
- Android VpnService + hev-socks5-tunnel.
- Per-app tunnel exclusions.
- Automatic strategy testing with 15 documented ByeDPI candidates and bounded connection checks.
- Debug APK is built by the Freedom Connect GitHub Actions workflow.

The upstream project, original authorship, and GPL-3.0 license are retained:
https://github.com/barkeser2002/BarisKeser-ByeDPI

The strategy test is a bounded proxy probe, not a guarantee that every app or
network will work. Results depend on the ISP, destination, DNS, Android device, and app protocol.
""",
    encoding="utf-8",
)



# Remove Turkey-specific ISP presets; the short auto-tester uses general candidates.
settings_path = root / "app/src/main/res/xml/main_settings.xml"
settings_xml = settings_path.read_text(encoding="utf-8")
settings_xml, count = re.subn(
    r'<DropDownPreference\s+android:key="turkey_preset"[^>]*/>',
    "",
    settings_xml,
    count=1,
    flags=re.S,
)
if count != 1:
    raise SystemExit("Could not remove region-specific Turkey preset")
settings_xml = settings_xml.replace(
    'android:targetPackage="com.bariskeser.byedpi"',
    'android:targetPackage="com.freedomconnect.app"',
)
settings_path.write_text(settings_xml, encoding="utf-8")

# Remove the upstream Turkey preset callbacks and point the source link to this fork.
settings_fragment_path = root / "app/src/main/java/com/bariskeser/byedpi/fragments/MainSettingsFragment.kt"
settings_fragment = settings_fragment_path.read_text(encoding="utf-8")
settings_fragment = settings_fragment.replace(
    'private const val SOURCE_URL = "https://github.com/barkeser2002/BarisKeser-ByeDPI"',
    'private const val SOURCE_URL = "https://github.com/Max-russian/Freedom-Connect-Android"',
    1,
)
turkey_listener = '''        val turkeyPreset = findPreferenceNotNull<DropDownPreference>("turkey_preset")
        turkeyPreset.setOnPreferenceChangeListener { _, newValue ->
            val cmd = newValue as String
            preferenceManager.sharedPreferences?.edit()
                ?.putString("byedpi_cmd_args", cmd)
                ?.putBoolean("byedpi_enable_cmd_settings", true)
                ?.apply()
            switchCommandLineSettings.isChecked = true
            applyCommandLineMode(true)
            true
        }

'''
if turkey_listener not in settings_fragment:
    raise SystemExit("Could not remove Turkey preset listener")
settings_fragment = settings_fragment.replace(turkey_listener, "", 1)
turkey_sync = '''        val storedArgs = prefs.getString("byedpi_cmd_args", null)
        findPreference<DropDownPreference>("turkey_preset")?.let { preset ->
            if (storedArgs != null && preset.entryValues?.contains(storedArgs) == true) {
                preset.value = storedArgs
            }
        }
'''
if turkey_sync not in settings_fragment:
    raise SystemExit("Could not remove Turkey preset synchronization")
settings_fragment = settings_fragment.replace(turkey_sync, "", 1)
settings_fragment_path.write_text(settings_fragment, encoding="utf-8")

# Convert the split-tunnel screen from an exclusion list to an allowlist:
# only the selected apps (Discord, YouTube, Telegram by default) enter the VPN.
split_utils_path = root / "app/src/main/java/com/bariskeser/byedpi/utility/SplitTunnelUtils.kt"
split_utils = split_utils_path.read_text(encoding="utf-8")
split_utils = split_utils.replace("SPLIT_EXCLUDED_APPS_KEY", "SPLIT_INCLUDED_APPS_KEY")
split_utils = split_utils.replace("split_excluded_apps", "split_included_apps")
split_utils = split_utils.replace("apps that bypass the VPN", "apps routed through the VPN")
split_utils = split_utils.replace("getSplitExcludedApps", "getSplitIncludedApps")
split_utils = split_utils.replace("setSplitExcludedApps", "setSplitIncludedApps")
split_utils = split_utils.replace("excluded package set", "included package set")
split_utils = split_utils.replace("excluded package set", "included package set")
split_utils_path.write_text(split_utils, encoding="utf-8")

select_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/AppSelectActivity.kt"
select = select_path.read_text(encoding="utf-8")
select = select.replace("getSplitExcludedApps", "getSplitIncludedApps")
select = select.replace("setSplitExcludedApps", "setSplitIncludedApps")
select = select.replace("excludedPackages", "includedPackages")
select = select.replace("excluded: Boolean", "included: Boolean")
select = select.replace("if (excluded)", "if (included)")
select = select.replace("toggle.isChecked = app.packageName in includedPackages", "toggle.isChecked = app.packageName in includedPackages")
select = select.replace(
    "includedPackages = getPreferences().getSplitIncludedApps()",
    '''val preferences = getPreferences()
        if (!preferences.contains("split_included_apps")) {
            preferences.setSplitIncludedApps(
                setOf("com.discord", "com.google.android.youtube", "org.telegram.messenger")
            )
        }
        includedPackages = preferences.getSplitIncludedApps()''',
    1,
)
select_path.write_text(select, encoding="utf-8")

# Update the VPN Builder to use an allowlist rather than a denylist.
vpn_service_path = root / "app/src/main/java/com/bariskeser/byedpi/services/ByeDpiVpnService.kt"
vpn_service = vpn_service_path.read_text(encoding="utf-8")
old_builder = '''        builder.addDisallowedApplication(applicationContext.packageName)

        for (pkg in getPreferences().getSplitExcludedApps()) {
            try {
                builder.addDisallowedApplication(pkg)
            } catch (e: android.content.pm.PackageManager.NameNotFoundException) {
                Log.w(TAG, "Excluded app not installed: $pkg")
            }
        }

        return builder'''
new_builder = '''        val includedApps = getPreferences().getSplitIncludedApps()
        if (includedApps.isEmpty()) {
            throw IllegalStateException("Выбери приложения, для которых включить обход")
        }

        var allowedCount = 0
        for (pkg in includedApps) {
            if (pkg == applicationContext.packageName) continue
            try {
                builder.addAllowedApplication(pkg)
                allowedCount++
            } catch (e: android.content.pm.PackageManager.NameNotFoundException) {
                Log.w(TAG, "Selected app not installed: $pkg")
            }
        }

        if (allowedCount == 0) {
            throw IllegalStateException("Нет выбранных установленных приложений")
        }

        // Android routes only allowlisted apps through this VPN. All other apps,
        // including Freedom Connect itself, keep using the normal network.
        return builder'''
if old_builder not in vpn_service:
    raise SystemExit("Could not locate upstream VPN split-tunnel builder")
vpn_service = vpn_service.replace(old_builder, new_builder, 1)
vpn_service = vpn_service.replace('setSession("ByeDPI")', 'setSession("Freedom Connect")', 1)
vpn_service_path.write_text(vpn_service, encoding="utf-8")

# Seed the three requested apps on first launch, so the first connection works
# without requiring the user to visit the app-selection screen.
main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
main_activity = main_activity.replace(
    '''        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Registered on every creation''',
    '''        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        val appPreferences = getPreferences()
        if (!appPreferences.contains("split_included_apps")) {
            appPreferences.edit().putStringSet(
                "split_included_apps",
                setOf("com.discord", "com.google.android.youtube", "org.telegram.messenger")
            ).apply()
        }

        // On a fresh app launch, find and apply the fastest successful Telegram-compatible
        // candidate before the user starts the VPN. Never interrupt an already-running VPN.
        if (savedInstanceState == null && appStatus.first == AppStatus.Halted) {
            binding.root.post {
                startActivity(
                    Intent(this, StrategyTestActivity::class.java)
                        .putExtra("auto_apply", true)
                )
            }
        }

        // Registered on every creation''',
    1,
)
main_activity_path.write_text(main_activity, encoding="utf-8")

# Package visibility for the three preselected apps.
manifest_path = root / "app/src/main/AndroidManifest.xml"
manifest = manifest_path.read_text(encoding="utf-8")
if 'android:name="com.discord"' not in manifest:
    manifest = manifest.replace(
        '''    </queries>''',
        '''        <package android:name="com.discord" />
        <package android:name="com.google.android.youtube" />
        <package android:name="org.telegram.messenger" />
    </queries>''',
        1,
    )
manifest_path.write_text(manifest, encoding="utf-8")



# Automatically test Discord, YouTube and Telegram through the local SOCKS5
# engine after the VPN/proxy reports that it is connected.
diagnostics_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/ConnectionDiagnostics.kt"
diagnostics_path.write_text(r'''package com.bariskeser.byedpi.activities

import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.withTimeoutOrNull
import java.net.HttpURLConnection
import java.net.InetSocketAddress
import java.net.Proxy
import java.net.URL

internal object ConnectionDiagnostics {
    data class Result(val name: String, val reachable: Boolean, val detail: String)
    private data class Target(val name: String, val url: String)

    private val targets = listOf(
        Target("Discord", "https://discord.com/api/v10/gateway"),
        Target("YouTube", "https://www.youtube.com/generate_204"),
        Target("Telegram web", "https://telegram.org/"),
        Target("Telegram links", "https://t.me/"),
        Target("Telegram API docs", "https://core.telegram.org/")
    )

    suspend fun check(port: Int): List<Result> {
        val completed = withTimeoutOrNull(5_000L) {
            coroutineScope {
                targets.map { target ->
                    async(Dispatchers.IO) { checkOne(target, port) }
                }.awaitAll()
            }
        }
        return completed ?: targets.map { Result(it.name, false, "тайм-аут 5 сек") }
    }

    private fun checkOne(target: Target, port: Int): Result {
        var connection: HttpURLConnection? = null
        return try {
            val proxy = Proxy(Proxy.Type.SOCKS, InetSocketAddress("127.0.0.1", port))
            connection = URL(target.url).openConnection(proxy) as HttpURLConnection
            connection.requestMethod = "GET"
            connection.connectTimeout = 2_500
            connection.readTimeout = 2_500
            connection.instanceFollowRedirects = true
            connection.useCaches = false
            val code = connection.responseCode
            Result(target.name, code in 200..499, "HTTP $code")
        } catch (error: CancellationException) {
            throw error
        } catch (error: Exception) {
            Result(target.name, false, error.javaClass.simpleName)
        } finally {
            connection?.disconnect()
        }
    }
}
''', encoding="utf-8")

main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
main_activity = main_activity.replace(
    '''    private var batteryPromptShowing = false''',
    '''    private var batteryPromptShowing = false
    private var diagnosticsStarted = false''',
    1,
)
main_activity = main_activity.replace(
    '''                    if (appStatus.first == AppStatus.Running) {
                        maybePromptBatteryOptimization()
                    }''',
    '''                    if (appStatus.first == AppStatus.Running) {
                        maybePromptBatteryOptimization()
                        if (!diagnosticsStarted) {
                            diagnosticsStarted = true
                            runConnectionDiagnostics()
                        }
                    }''',
    1,
)
main_activity = main_activity.replace(
    '''                STOPPED_BROADCAST -> updateStatus()''',
    '''                STOPPED_BROADCAST -> {
                    diagnosticsStarted = false
                    updateStatus()
                }''',
    1,
)
main_activity = main_activity.replace(
    '''                FAILED_BROADCAST -> {
                    Toast.makeText(''',
    '''                FAILED_BROADCAST -> {
                    diagnosticsStarted = false
                    Toast.makeText(''',
    1,
)
diagnostics_method = '''    private fun runConnectionDiagnostics() {
        lifecycleScope.launch {
            // Let the local SOCKS listener finish binding before probing it.
            kotlinx.coroutines.delay(250)
            val port = getPreferences()
                .getString("byedpi_proxy_port", "1080")
                ?.toIntOrNull() ?: 1080
            val results = ConnectionDiagnostics.check(port)
            val summary = results.joinToString(" · ") { result ->
                val state = if (result.reachable) "OK" else "НЕТ"
                result.name + ": " + state + " (" + result.detail + ")"
            }
            Toast.makeText(
                this@MainActivity,
                "Проверка соединения: $summary",
                Toast.LENGTH_LONG,
            ).show()
        }
    }

'''
method_anchor = '''    private fun maybePromptBatteryOptimization() {'''
if method_anchor not in main_activity:
    raise SystemExit("Could not locate MainActivity diagnostics insertion point")
main_activity = main_activity.replace(method_anchor, diagnostics_method + method_anchor, 1)
main_activity_path.write_text(main_activity, encoding="utf-8")

print("Patched ByeDPI v0.17.3 source for Freedom Connect.")


# Final integration fixes: Telegram-friendly tunnel MTU/IPv6, honest latency labels,
# and a refreshed dark interface. These run after all upstream files are generated.
vpn_service_path = root / "app/src/main/java/com/bariskeser/byedpi/services/ByeDpiVpnService.kt"
vpn_service = vpn_service_path.read_text(encoding="utf-8")
vpn_service = vpn_service.replace("mtu: 8500", "mtu: 1400")
vpn_service = vpn_service.replace(
    'getBoolean("ipv6_enable", false)',
    'getBoolean("ipv6_enable", true)',
)
vpn_service = vpn_service.replace(
    '''        if (dns.isNotBlank()) {
            builder.addDnsServer(dns)
        }''',
    '''        if (dns.isNotBlank()) {
            builder.addDnsServer(dns)
        }
        if (dns != "8.8.8.8") {
            builder.addDnsServer("8.8.8.8")
        }''',
    1,
)
vpn_service_path.write_text(vpn_service, encoding="utf-8")

settings_path = root / "app/src/main/res/xml/main_settings.xml"
settings_xml = settings_path.read_text(encoding="utf-8")
settings_xml = settings_xml.replace(
    '''android:key="ipv6_enable"
            android:icon="@drawable/ic_pref_ipv6"
            android:title="@string/ipv6_setting"
            android:defaultValue="false"''',
    '''android:key="ipv6_enable"
            android:icon="@drawable/ic_pref_ipv6"
            android:title="@string/ipv6_setting"
            android:defaultValue="true"''',
    1,
)
settings_path.write_text(settings_xml, encoding="utf-8")

main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
main_activity = main_activity.replace(
    '''        val appPreferences = getPreferences()
        if (!appPreferences.contains("split_included_apps"))''',
    '''        val appPreferences = getPreferences()
        if (!appPreferences.getBoolean("ipv6_route_migration_v1", false)) {
            appPreferences.edit()
                .putBoolean("ipv6_enable", true)
                .putBoolean("ipv6_route_migration_v1", true)
                .apply()
        }
        if (!appPreferences.contains("split_included_apps"))''',
    1,
)
auto_launch_block = '''        // On a fresh app launch, find and apply the fastest successful Telegram-compatible
        // candidate before the user starts the VPN. Never interrupt an already-running VPN.
        if (savedInstanceState == null && appStatus.first == AppStatus.Halted) {
            binding.root.post {
                startActivity(
                    Intent(this, StrategyTestActivity::class.java)
                        .putExtra("auto_apply", true)
                )
            }
        }

'''
main_activity = main_activity.replace(auto_launch_block, "", 1)
main_activity_path.write_text(main_activity, encoding="utf-8")

tester_path = root / "app/src/main/java/com/bariskeser/byedpi/core/StrategyTester.kt"
tester = tester_path.read_text(encoding="utf-8")
tester = tester.replace(
    '''            conn.connectTimeout = CONNECT_TIMEOUT_MS
            conn.readTimeout = READ_TIMEOUT_MS
            conn.useCaches = false''',
    '''            conn.connectTimeout = CONNECT_TIMEOUT_MS
            conn.readTimeout = READ_TIMEOUT_MS
            conn.requestMethod = "HEAD"
            conn.useCaches = false''',
    1,
)
tester_path.write_text(tester, encoding="utf-8")

# The number is a measured HTTPS response time, not an ICMP ping. Never fake-cap it at 300ms.
strings_path = root / "app/src/main/res/values/strings.xml"
strings_xml = strings_path.read_text(encoding="utf-8")
strings_xml = strings_xml.replace(
    '<string name="st_latency">%1$d мс</string>',
    '<string name="st_latency">Ответ: %1$d мс</string>',
    1,
)
strings_xml = strings_xml.replace(
    'Проверяется до 15 вариантов по очереди. Укажи сайт, который не открывается. Время зависит от сети и тайм-аутов.',
    'Проверяется до 15 вариантов. Цель — до 300 мс. Это время ответа сайта через прокси, а не ICMP-пинг; приложение не может искусственно уменьшить задержку сети.',
    1,
)
strings_path.write_text(strings_xml, encoding="utf-8")

en_strings_path = root / "app/src/main/res/values-en/strings.xml"
en_strings_xml = en_strings_path.read_text(encoding="utf-8")
en_strings_xml = en_strings_xml.replace(
    '<string name="st_latency">%1$d ms</string>',
    '<string name="st_latency">Response: %1$d ms</string>',
    1,
)
en_strings_xml = en_strings_xml.replace(
    'Up to 15 variants are tested one by one. Enter a site that does not open. Duration depends on network response and timeouts.',
    'Up to 15 variants are tested. Target: 300 ms or less. This is website response time through the proxy, not ICMP ping; the app cannot artificially reduce network latency.',
    1,
)
en_strings_path.write_text(en_strings_xml, encoding="utf-8")

strategy_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestActivity.kt"
strategy_activity = strategy_activity_path.read_text(encoding="utf-8")
strategy_activity = strategy_activity.replace(
    '''                StrategyOutcome.Success -> setResultText(
                    item,
                    getString(R.string.st_latency, result.latencyMs ?: 0L),
                    R.color.th_green,
                )''',
    '''                StrategyOutcome.Success -> {
                    val measuredMs = result.latencyMs ?: 0L
                    val latencyColor = if (measuredMs <= 300L) R.color.th_green else R.color.th_brass
                    setResultText(
                        item,
                        getString(R.string.st_latency, measuredMs),
                        latencyColor,
                    )
                }''',
    1,
)
strategy_activity_path.write_text(strategy_activity, encoding="utf-8")

diagnostics_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/ConnectionDiagnostics.kt"
diagnostics = diagnostics_path.read_text(encoding="utf-8")
diagnostics = diagnostics.replace(
    'Target("Telegram web", "https://telegram.org/"),\n        Target("Telegram links", "https://t.me/"),\n        Target("Telegram API docs", "https://core.telegram.org/")',
    'Target("Telegram website (not MTProto)", "https://telegram.org/"),\n        Target("Telegram links (not MTProto)", "https://t.me/")',
    1,
)
diagnostics_path.write_text(diagnostics, encoding="utf-8")

# Contemporary navy/blue/mint dark palette.
colors_path = root / "app/src/main/res/values/colors.xml"
colors_xml = colors_path.read_text(encoding="utf-8")
for old_color, new_color in [
    ("#FF08090D", "#FF080D18"),
    ("#FF121318", "#FF111B2B"),
    ("#FF15161C", "#FF162238"),
    ("#FF16171D", "#FF15243A"),
    ("#FFF4F5F7", "#FFF4F7FC"),
    ("#FFA7AEBB", "#FFB4C2D6"),
    ("#FF6B7280", "#FF71829C"),
    ("#FFFF453A", "#FF3B82F6"),
    ("#FFFF9D92", "#FF93C5FD"),
    ("#FFC8A45A", "#FF5EEAD4"),
    ("#FF1ED760", "#FF34D399"),
    ("#17FFFFFF", "#263B5A"),
]:
    colors_xml = colors_xml.replace(old_color, new_color)
colors_path.write_text(colors_xml, encoding="utf-8")

# Brand lockup with the app shield and a concise engine descriptor.
main_layout_path = root / "app/src/main/res/layout/activity_main.xml"
main_layout = main_layout_path.read_text(encoding="utf-8")
old_header = '''<TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="@string/app_name"
                    android:textSize="24sp"
                    android:textStyle="bold"
                    android:letterSpacing="0.04"
                    android:textColor="@color/th_text1" />'''
new_header = '''<LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:gravity="center_vertical">
                    <ImageView
                        android:layout_width="42dp"
                        android:layout_height="42dp"
                        android:contentDescription="@string/app_name"
                        android:src="@drawable/ic_logo_shield" />
                    <LinearLayout
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="12dp"
                        android:orientation="vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="@string/app_name"
                            android:textSize="22sp"
                            android:textStyle="bold"
                            android:letterSpacing="0.02"
                            android:textColor="@color/th_text1" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="LOCAL DPI TUNNEL"
                            android:textSize="10sp"
                            android:letterSpacing="0.16"
                            android:textColor="@color/th_brass" />
                    </LinearLayout>
                </LinearLayout>'''
if old_header in main_layout:
    main_layout = main_layout.replace(old_header, new_header, 1)
main_layout_path.write_text(main_layout, encoding="utf-8")

print("Applied final Telegram, latency and interface fixes.")


# Russian VPN Gate catalog: fetch current Russian OpenVPN profiles and hand them
# to an installed OpenVPN client. This is profile discovery/import, not an
# in-process OpenVPN engine; the existing ByeDPI VpnService remains separate.
server_catalog_path = root / "app/src/main/java/com/bariskeser/byedpi/data/VpnGateServerCatalog.kt"
server_catalog_path.parent.mkdir(parents=True, exist_ok=True)
server_catalog_path.write_text(r'''package com.bariskeser.byedpi.data

import android.util.Base64
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.net.HttpURLConnection
import java.net.URL

data class VpnGateServer(
    val host: String,
    val port: Int,
    val transport: String,
    val catalogPingMs: Int,
    val speedKbps: Long,
    val profile: String,
)

object VpnGateServerCatalog {
    private const val API = "https://www.vpngate.net/api/iphone/"

    suspend fun loadRussianServers(): List<VpnGateServer> = withContext(Dispatchers.IO) {
        val connection = (URL(API).openConnection() as HttpURLConnection).apply {
            requestMethod = "GET"
            connectTimeout = 8000
            readTimeout = 12000
            setRequestProperty("User-Agent", "FreedomConnect/1.0")
        }
        try {
            val csv = connection.inputStream.bufferedReader(Charsets.UTF_8).use { it.readText() }
            parse(csv)
        } finally {
            connection.disconnect()
        }
    }

    private fun parse(csv: String): List<VpnGateServer> {
        val result = mutableListOf<VpnGateServer>()
        csv.lineSequence()
            .filter { it.isNotBlank() && !it.startsWith("#") && !it.startsWith("</") }
            .forEach { line ->
                val columns = parseCsvLine(line)
                if (columns.size < 15) return@forEach
                if (!columns[5].contains("Russian Federation", ignoreCase = true)) return@forEach
                val encoded = columns[14].trim()
                if (encoded.isEmpty()) return@forEach
                val profile = runCatching {
                    String(Base64.decode(encoded, Base64.DEFAULT), Charsets.UTF_8)
                }.getOrNull() ?: return@forEach
                val remote = Regex("(?m)^remote\\s+(\\S+)\\s+(\\d+)")
                    .find(profile) ?: return@forEach
                val proto = Regex("(?m)^proto\\s+(\\S+)")
                    .find(profile)?.groupValues?.get(1)?.lowercase() ?: "udp"
                val host = remote.groupValues[1]
                val port = remote.groupValues[2].toIntOrNull() ?: return@forEach
                val ping = columns[3].toIntOrNull() ?: 0
                val speed = columns[4].toLongOrNull() ?: 0L
                if (port !in 1..65535 || host.isBlank()) return@forEach
                result += VpnGateServer(host, port, proto, ping, speed, profile)
            }
        return result.distinctBy { "${it.host}:${it.port}:${it.transport}" }
            .sortedWith(compareBy<VpnGateServer> { if (it.catalogPingMs > 0) it.catalogPingMs else Int.MAX_VALUE }
                .thenByDescending { it.speedKbps })
            .take(25)
    }

    private fun parseCsvLine(line: String): List<String> {
        val fields = mutableListOf<String>()
        val current = StringBuilder()
        var quoted = false
        var index = 0
        while (index < line.length) {
            val char = line[index]
            when {
                char == '"' && quoted && index + 1 < line.length && line[index + 1] == '"' -> {
                    current.append('"')
                    index++
                }
                char == '"' -> quoted = !quoted
                char == ',' && !quoted -> {
                    fields += current.toString()
                    current.setLength(0)
                }
                else -> current.append(char)
            }
            index++
        }
        fields += current.toString()
        return fields
    }
}
''', encoding="utf-8")

main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
if "androidx.core.content.FileProvider" not in main_activity:
    main_activity = main_activity.replace(
        "import androidx.core.content.ContextCompat",
        "import androidx.core.content.ContextCompat\nimport androidx.core.content.FileProvider",
        1,
    )
if "binding.serverPicker.setOnClickListener" not in main_activity:
    anchor = '''        binding.statusButton.setOnClickListener {'''
    if anchor not in main_activity:
        raise SystemExit("Could not locate main connect button listener")
    main_activity = main_activity.replace(
        anchor,
        '''        binding.serverPicker.setOnClickListener { showRussianVpnServers() }

''' + anchor,
        1,
    )
if "private fun showRussianVpnServers()" not in main_activity:
    anchor = '''    private fun start() {'''
    methods = r'''    private fun showRussianVpnServers() {
        val loading = AlertDialog.Builder(this)
            .setTitle(R.string.server_catalog_title)
            .setMessage(R.string.server_catalog_loading)
            .setNegativeButton(android.R.string.cancel, null)
            .create()
        loading.show()
        lifecycleScope.launch {
            val servers = runCatching {
                VpnGateServerCatalog.loadRussianServers()
            }.getOrElse { error ->
                loading.dismiss()
                AlertDialog.Builder(this@MainActivity)
                    .setTitle(R.string.server_catalog_title)
                    .setMessage(getString(R.string.server_catalog_error, error.message ?: "network error"))
                    .setPositiveButton(android.R.string.ok, null)
                    .show()
                return@launch
            }
            loading.dismiss()
            if (servers.isEmpty()) {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle(R.string.server_catalog_title)
                    .setMessage(R.string.server_catalog_empty)
                    .setPositiveButton(android.R.string.ok, null)
                    .show()
                return@launch
            }
            val labels = servers.map { server ->
                val ping = if (server.catalogPingMs > 0) "${server.catalogPingMs} ms (каталог)" else "нет данных"
                "${server.host}:${server.port} · ${server.transport.uppercase()} · $ping"
            }.toTypedArray()
            AlertDialog.Builder(this@MainActivity)
                .setTitle(R.string.server_catalog_title)
                .setMessage(R.string.server_catalog_disclaimer)
                .setItems(labels) { _, index -> shareVpnProfile(servers[index]) }
                .setNegativeButton(android.R.string.cancel, null)
                .show()
        }
    }

    private fun shareVpnProfile(server: VpnGateServer) {
        runCatching {
            val directory = java.io.File(cacheDir, "vpn-profiles").apply { mkdirs() }
            val profileFile = java.io.File(directory, "Russia-${server.host.replace(Regex("[^A-Za-z0-9._-]"), "_")}.ovpn")
            profileFile.writeText(server.profile, Charsets.UTF_8)
            val uri = FileProvider.getUriForFile(this, "\$packageName.fileprovider", profileFile)
            val send = Intent(Intent.ACTION_SEND).apply {
                type = "application/x-openvpn-profile"
                putExtra(Intent.EXTRA_STREAM, uri)
                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            }
            startActivity(Intent.createChooser(send, getString(R.string.server_profile_import)))
        }.onFailure { error ->
            Toast.makeText(this, error.message ?: getString(R.string.server_profile_failed), Toast.LENGTH_LONG).show()
        }
    }

'''
    if anchor not in main_activity:
        raise SystemExit("Could not locate MainActivity start() insertion point")
    main_activity = main_activity.replace(anchor, methods + anchor, 1)
main_activity_path.write_text(main_activity, encoding="utf-8")

main_layout_path = root / "app/src/main/res/layout/activity_main.xml"
main_layout = main_layout_path.read_text(encoding="utf-8")
if 'android:id="@+id/server_picker"' not in main_layout:
    anchor = '''                <!-- Info card -->'''
    button = '''                <com.google.android.material.button.MaterialButton
                    android:id="@+id/server_picker"
                    style="@style/Widget.MaterialComponents.Button.OutlinedButton"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="18dp"
                    android:text="@string/server_picker"
                    android:textAllCaps="false"
                    android:textColor="@color/th_text1"
                    app:strokeColor="@color/th_brass"
                    app:icon="@drawable/ic_notification"
                    app:iconTint="@color/th_brass" />

'''
    if anchor not in main_layout:
        raise SystemExit("Could not locate main layout info card anchor")
    main_layout = main_layout.replace(anchor, button + anchor, 1)
main_layout_path.write_text(main_layout, encoding="utf-8")

manifest_path = root / "app/src/main/AndroidManifest.xml"
manifest = manifest_path.read_text(encoding="utf-8")
if "androidx.core.content.FileProvider" not in manifest:
    provider = '''        <provider
            android:name="androidx.core.content.FileProvider"
            android:authorities="${applicationId}.fileprovider"
            android:exported="false"
            android:grantUriPermissions="true">
            <meta-data
                android:name="android.support.FILE_PROVIDER_PATHS"
                android:resource="@xml/freedom_connect_file_paths" />
        </provider>

'''
    manifest = manifest.replace("    </application>", provider + "    </application>", 1)
manifest_path.write_text(manifest, encoding="utf-8")

file_paths_path = root / "app/src/main/res/xml/freedom_connect_file_paths.xml"
file_paths_path.parent.mkdir(parents=True, exist_ok=True)
file_paths_path.write_text('''<?xml version="1.0" encoding="utf-8"?>
<paths xmlns:android="http://schemas.android.com/apk/res/android">
    <cache-path name="vpn_profiles" path="vpn-profiles/" />
</paths>
''', encoding="utf-8")

strings_path = root / "app/src/main/res/values/strings.xml"
strings_xml = strings_path.read_text(encoding="utf-8")
if 'name="server_picker"' not in strings_xml:
    strings_xml = strings_xml.replace(
        "</resources>",
        '''    <string name="server_picker">Российские VPN-серверы</string>
    <string name="server_catalog_title">Российские VPN-серверы</string>
    <string name="server_catalog_loading">Загружаю актуальный список VPN Gate…</string>
    <string name="server_catalog_empty">Сейчас каталог не вернул подходящих российских OpenVPN-профилей. Попробуй позже.</string>
    <string name="server_catalog_error">Не удалось загрузить список: %1$s</string>
    <string name="server_catalog_disclaimer">Это добровольные публичные серверы. Число ms — значение из каталога, не замер с твоего телефона. Выбери сервер, чтобы передать его профиль установленному OpenVPN-клиенту. Город сервера каталог не гарантирует.</string>
    <string name="server_profile_import">Импортировать профиль в OpenVPN</string>
    <string name="server_profile_failed">Не удалось подготовить профиль</string>
</resources>''',
        1,
    )
strings_path.write_text(strings_xml, encoding="utf-8")

en_strings_path = root / "app/src/main/res/values-en/strings.xml"
en_xml = en_strings_path.read_text(encoding="utf-8")
if 'name="server_picker"' not in en_xml:
    en_xml = en_xml.replace(
        "</resources>",
        '''    <string name="server_picker">Russian VPN servers</string>
    <string name="server_catalog_title">Russian VPN servers</string>
    <string name="server_catalog_loading">Loading the current VPN Gate list…</string>
    <string name="server_catalog_empty">No suitable Russian OpenVPN profiles were returned. Try again later.</string>
    <string name="server_catalog_error">Could not load server list: %1$s</string>
    <string name="server_catalog_disclaimer">These are volunteer public servers. The ms value comes from the catalog, not your phone. Select a server to share its profile with an installed OpenVPN client. The catalog does not guarantee the server city.</string>
    <string name="server_profile_import">Import profile into OpenVPN</string>
    <string name="server_profile_failed">Could not prepare profile</string>
</resources>''',
        1,
    )
en_strings_path.write_text(en_xml, encoding="utf-8")

print("Added live Russian VPN Gate OpenVPN profile discovery and profile sharing.")


# Freedom Connect: modern Beeline home screen and multi-service strategy testing.
tester_path = root / "app/src/main/java/com/bariskeser/byedpi/core/StrategyTester.kt"
tester = tester_path.read_text(encoding="utf-8")
tester = tester.replace("import kotlinx.coroutines.delay", "import kotlinx.coroutines.delay\nimport kotlinx.coroutines.async\nimport kotlinx.coroutines.awaitAll\nimport kotlinx.coroutines.coroutineScope", 1)
tester = tester.replace(
    "data class StrategyResult(\n    val outcome: StrategyOutcome,\n    val latencyMs: Long?,\n)",
    "data class StrategyResult(\n    val outcome: StrategyOutcome,\n    val latencyMs: Long?,\n    val details: String = \"\",\n)", 1)
tester = tester.replace("class StrategyTester(private val host: String) {", "class StrategyTester {", 1)
tester = tester.replace("return withContext(Dispatchers.IO) { probe() }", "return probeAll()", 1)
probe_block = r'''    private data class Target(val label: String, val url: String)
    private data class Probe(val target: Target, val reachable: Boolean, val latencyMs: Long?)

    private val targets = listOf(
        Target("YT", "https://www.youtube.com/generate_204"),
        Target("DC", "https://discord.com/api/v10/gateway"),
        Target("TG", "https://telegram.org/"),
    )

    private suspend fun probeAll(): StrategyResult = coroutineScope {
        val probes = targets.map { target -> async(Dispatchers.IO) { probe(target) } }.awaitAll()
        val successful = probes.filter { it.reachable }
        val averageLatency = successful.mapNotNull { it.latencyMs }
            .takeIf { it.isNotEmpty() }?.average()?.toLong()
        val details = probes.joinToString("  ·  ") { probe ->
            val mark = if (probe.reachable) "✓" else "×"
            val timing = probe.latencyMs?.let { " " + it + "мс" }.orEmpty()
            probe.target.label + " " + mark + timing
        }
        StrategyResult(
            outcome = if (successful.size == targets.size) StrategyOutcome.Success else StrategyOutcome.Failed,
            latencyMs = averageLatency,
            details = details,
        )
    }

    private fun probe(target: Target): Probe {
        val socks = Proxy(Proxy.Type.SOCKS, InetSocketAddress(PROXY_IP, PROXY_PORT))
        var connection: HttpsURLConnection? = null
        return try {
            val conn = URL(target.url).openConnection(socks) as HttpsURLConnection
            connection = conn
            conn.connectTimeout = CONNECT_TIMEOUT_MS
            conn.readTimeout = READ_TIMEOUT_MS
            conn.requestMethod = "GET"
            conn.useCaches = false
            conn.instanceFollowRedirects = true
            val start = System.nanoTime()
            val code = conn.responseCode
            val elapsedMs = (System.nanoTime() - start) / 1_000_000L
            Probe(target, code in 200..499, elapsedMs)
        } catch (_: Exception) {
            Probe(target, false, null)
        } finally {
            connection?.disconnect()
        }
    }

'''
tester, count = re.subn(r"    private fun probe\(\): StrategyResult \{.*?(?=    private suspend fun stopProxy)", probe_block, tester, count=1, flags=re.S)
if count != 1:
    raise SystemExit("Could not replace the single-host strategy probe")
tester_path.write_text(tester, encoding="utf-8")

view_model_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestViewModel.kt"
view_model = view_model_path.read_text(encoding="utf-8")
view_model = view_model.replace("fun start(host: String)", "fun start()", 1)
view_model = view_model.replace("val tester = StrategyTester(host)", "val tester = StrategyTester()", 1)
view_model_path.write_text(view_model, encoding="utf-8")

strategy_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestActivity.kt"
strategy_activity = strategy_activity_path.read_text(encoding="utf-8")
strategy_activity = strategy_activity.replace('        if (autoApply) binding.hostInput.setText("telegram.org")\n', "", 1)
strategy_activity = strategy_activity.replace("        binding.hostInput.isEnabled = !state.running\n", "", 1)
strategy_activity, count = re.subn(
    r"    private fun startTest\(\) \{.*?\n    \}\n\n    /\*\* Draws the whole screen",
    '''    private fun startTest() {
        if (appStatus.first != AppStatus.Halted) {
            render(viewModel.state.value)
            return
        }
        viewModel.start()
    }

    /** Draws the whole screen''',
    strategy_activity, count=1, flags=re.S)
if count != 1:
    raise SystemExit("Could not switch strategy activity to multi-service testing")
strategy_activity = re.sub(r"\n    private fun normalizeHost\(raw: String\): String =.*?(?=\n\})", "", strategy_activity, count=1, flags=re.S)
strategy_activity = strategy_activity.replace(
'''            when (result.outcome) {
                StrategyOutcome.Success -> {
                    val measuredMs = result.latencyMs ?: 0L
                    val latencyColor = if (measuredMs <= 300L) R.color.th_green else R.color.th_brass
                    setResultText(
                        item,
                        getString(R.string.st_latency, measuredMs),
                        latencyColor,
                    )
                }

                StrategyOutcome.Failed -> setResultText(
                    item,
                    getString(R.string.st_failed),
                    R.color.th_text3,
                )

                StrategyOutcome.Timeout -> setResultText(
                    item,
                    getString(R.string.st_timeout),
                    R.color.th_text3,
                )
            }''',
'''            val resultColor = when (result.outcome) {
                StrategyOutcome.Success -> R.color.th_green
                StrategyOutcome.Failed -> R.color.th_brass
                StrategyOutcome.Timeout -> R.color.th_text3
            }
            setResultText(item, result.details.ifBlank { getString(R.string.st_failed) }, resultColor)''', 1)
strategy_activity_path.write_text(strategy_activity, encoding="utf-8")

strategy_layout_path = root / "app/src/main/res/layout/activity_strategy_test.xml"
strategy_layout = strategy_layout_path.read_text(encoding="utf-8")
strategy_layout, count = re.subn(
    r'(?s)            <EditText\s+android:id="@\+id/host_input".*?/>',
    '''            <com.google.android.material.card.MaterialCardView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                app:cardBackgroundColor="@color/th_surface"
                app:cardCornerRadius="16dp"
                app:strokeColor="@color/th_hairline"
                app:strokeWidth="1dp">
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="vertical"
                    android:padding="16dp">
                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="ПРОВЕРЯЕМЫЕ СЕРВИСЫ"
                        android:textColor="@color/th_brass"
                        android:textSize="10sp"
                        android:textStyle="bold"
                        android:letterSpacing="0.12" />
                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="8dp"
                        android:text="YouTube   ·   Discord   ·   Telegram"
                        android:textColor="@color/th_text1"
                        android:textSize="16sp"
                        android:textStyle="bold" />
                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="5dp"
                        android:text="Каждая стратегия проверяется через локальный SOCKS5-прокси по всем трём адресам."
                        android:textColor="@color/th_text2"
                        android:textSize="12sp" />
                </LinearLayout>
            </com.google.android.material.card.MaterialCardView>''',
    strategy_layout, count=1, flags=re.S)
if count != 1:
    raise SystemExit("Could not replace strategy host input with service overview")
strategy_layout_path.write_text(strategy_layout, encoding="utf-8")

strings_path = root / "app/src/main/res/values/strings.xml"
strings_xml = strings_path.read_text(encoding="utf-8")
strings_xml = re.sub(r'(<string name="st_hint">).*?(</string>)', r'\1Для мобильной сети Билайн проверь YouTube, Discord и Telegram одновременно. Лучшая стратегия выбирается только если отвечают все три сервиса. Проверка сайтов не гарантирует работу видео, звонков или UDP.\2', strings_xml, count=1, flags=re.S)
strings_xml = re.sub(r'(<string name="st_start">).*?(</string>)', r'\1Проверить 15 стратегий для трёх сервисов\2', strings_xml, count=1, flags=re.S)
strings_path.write_text(strings_xml, encoding="utf-8")

# Rework the actual home screen that is packaged by the CI workflow.
main_layout_path = root / "app/src/main/res/layout/activity_main.xml"
main_layout = main_layout_path.read_text(encoding="utf-8")
main_layout = main_layout.replace(
    '<FrameLayout\n                    android:layout_width="220dp"\n                    android:layout_height="220dp"',
    '<FrameLayout\n                    android:layout_width="176dp"\n                    android:layout_height="176dp"', 1)
main_layout = main_layout.replace('android:layout_width="220dp"\n                        android:layout_height="220dp"', 'android:layout_width="176dp"\n                        android:layout_height="176dp"', 1)
main_layout = main_layout.replace('android:layout_width="180dp"\n                        android:layout_height="180dp"', 'android:layout_width="144dp"\n                        android:layout_height="144dp"', 1)
main_layout = main_layout.replace('app:cornerRadius="90dp"', 'app:cornerRadius="72dp"', 1)
intro = '''                <TextView
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="24dp"
                    android:text="Стабильный доступ к нужным сервисам"
                    android:textColor="@color/th_text1"
                    android:textSize="25sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="7dp"
                    android:text="Локальный DPI-обход. Без удалённого VPN-сервера."
                    android:textColor="@color/th_text2"
                    android:textSize="13sp" />

'''
if "Стабильный доступ к нужным сервисам" not in main_layout:
    main_layout = main_layout.replace("                <!-- Brass caps label with hairline -->", intro + "                <!-- Brass caps label with hairline -->", 1)

service_cards = '''                <TextView
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="26dp"
                    android:layout_marginBottom="10dp"
                    android:text="ТВОИ СЕРВИСЫ"
                    android:textColor="@color/th_text1"
                    android:textSize="12sp"
                    android:textStyle="bold"
                    android:letterSpacing="0.12" />
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">
                    <com.google.android.material.card.MaterialCardView
                        android:layout_width="0dp"
                        android:layout_height="84dp"
                        android:layout_weight="1"
                        android:layout_marginEnd="5dp"
                        app:cardBackgroundColor="@color/th_surface"
                        app:cardCornerRadius="15dp"
                        app:strokeColor="@color/th_hairline"
                        app:strokeWidth="1dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="match_parent"
                            android:gravity="center"
                            android:orientation="vertical">
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="YT" android:textColor="#FFFF5555" android:textSize="21sp" android:textStyle="bold" />
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="3dp" android:text="YouTube" android:textColor="@color/th_text2" android:textSize="11sp" />
                        </LinearLayout>
                    </com.google.android.material.card.MaterialCardView>
                    <com.google.android.material.card.MaterialCardView
                        android:layout_width="0dp"
                        android:layout_height="84dp"
                        android:layout_weight="1"
                        android:layout_marginHorizontal="5dp"
                        app:cardBackgroundColor="@color/th_surface"
                        app:cardCornerRadius="15dp"
                        app:strokeColor="@color/th_hairline"
                        app:strokeWidth="1dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="match_parent"
                            android:gravity="center"
                            android:orientation="vertical">
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="DC" android:textColor="#FF8292FF" android:textSize="21sp" android:textStyle="bold" />
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="3dp" android:text="Discord" android:textColor="@color/th_text2" android:textSize="11sp" />
                        </LinearLayout>
                    </com.google.android.material.card.MaterialCardView>
                    <com.google.android.material.card.MaterialCardView
                        android:layout_width="0dp"
                        android:layout_height="84dp"
                        android:layout_weight="1"
                        android:layout_marginStart="5dp"
                        app:cardBackgroundColor="@color/th_surface"
                        app:cardCornerRadius="15dp"
                        app:strokeColor="@color/th_hairline"
                        app:strokeWidth="1dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="match_parent"
                            android:gravity="center"
                            android:orientation="vertical">
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="TG" android:textColor="#FF55B9F3" android:textSize="21sp" android:textStyle="bold" />
                            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="3dp" android:text="Telegram" android:textColor="@color/th_text2" android:textSize="11sp" />
                        </LinearLayout>
                    </com.google.android.material.card.MaterialCardView>
                </LinearLayout>
                <TextView
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="18dp"
                    android:padding="13dp"
                    android:background="@drawable/shape_chip"
                    android:text="СЕТЬ: БИЛАЙН  ·  МОБИЛЬНЫЙ ИНТЕРНЕТ"
                    android:textColor="@color/th_brass"
                    android:textSize="11sp"
                    android:textStyle="bold"
                    android:gravity="center" />
                <com.google.android.material.button.MaterialButton
                    android:id="@+id/strategy_test_button"
                    style="@style/Widget.MaterialComponents.Button.OutlinedButton"
                    android:layout_width="match_parent"
                    android:layout_height="54dp"
                    android:layout_marginTop="12dp"
                    android:text="ПОДОБРАТЬ СТРАТЕГИЮ ДЛЯ БИЛАЙНА"
                    android:textAllCaps="false"
                    android:textColor="@color/th_text1"
                    android:textSize="13sp"
                    app:cornerRadius="15dp"
                    app:strokeColor="@color/th_brass"
                    app:strokeWidth="1dp"
                    app:icon="@drawable/ic_pref_code"
                    app:iconTint="@color/th_brass" />

'''
if "strategy_test_button" not in main_layout:
    anchor = '                <com.google.android.material.button.MaterialButton\n                    android:id="@+id/server_picker"'
    if anchor not in main_layout:
        raise SystemExit("Could not locate server picker for service cards")
    main_layout = main_layout.replace(anchor, service_cards + anchor, 1)
main_layout_path.write_text(main_layout, encoding="utf-8")

main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
anchor = "        binding.statusButton.setOnClickListener {"
if "binding.strategyTestButton.setOnClickListener" not in main_activity:
    if anchor not in main_activity:
        raise SystemExit("Could not locate main connect listener")
    main_activity = main_activity.replace(anchor, '''        binding.strategyTestButton.setOnClickListener {
            if (appStatus.first == AppStatus.Halted) {
                startActivity(Intent(this, StrategyTestActivity::class.java))
            } else {
                Toast.makeText(this, R.string.st_blocked, Toast.LENGTH_SHORT).show()
            }
        }

''' + anchor, 1)
main_activity_path.write_text(main_activity, encoding="utf-8")

print("Applied Freedom Connect modern Beeline interface and three-service strategy testing.")


# Final reliability and visual pass: partial success ranking and black/violet UI.
tester_path = root / "app/src/main/java/com/bariskeser/byedpi/core/StrategyTester.kt"
tester = tester_path.read_text(encoding="utf-8")
tester = tester.replace(
    """    val details: String = "",
)""",
    """    val details: String = "",
    val successCount: Int = 0,
)""",
    1,
)
tester = tester.replace(
    "outcome = if (successful.size == targets.size) StrategyOutcome.Success else StrategyOutcome.Failed,",
    "outcome = if (successful.isNotEmpty()) StrategyOutcome.Success else StrategyOutcome.Failed,",
    1,
)
tester = tester.replace(
    """            details = details,
        )""",
    """            details = details,
            successCount = successful.size,
        )""",
    1,
)
tester = tester.replace(
    "Probe(target, code in 200..499, elapsedMs)",
    "Probe(target, code in 200..399, elapsedMs)",
    1,
)
tester_path.write_text(tester, encoding="utf-8")

view_model_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestViewModel.kt"
view_model = view_model_path.read_text(encoding="utf-8")
old_best = """    private fun bestIndex(results: List<StrategyResult?>): Int? =
        results.indices
            .filter { results[it]?.outcome == StrategyOutcome.Success }
            .minByOrNull { results[it]?.latencyMs ?: Long.MAX_VALUE }"""
new_best = """    private fun bestIndex(results: List<StrategyResult?>): Int? =
        results.indices
            .filter { (results[it]?.successCount ?: 0) > 0 }
            .sortedWith(
                compareByDescending<Int> { results[it]?.successCount ?: 0 }
                    .thenBy { results[it]?.latencyMs ?: Long.MAX_VALUE }
            )
            .firstOrNull()"""
if old_best not in view_model:
    raise SystemExit("Could not locate best strategy selector in ViewModel")
view_model = view_model.replace(old_best, new_best, 1)
view_model_path.write_text(view_model, encoding="utf-8")

colors_path = root / "app/src/main/res/values/colors.xml"
colors_xml = colors_path.read_text(encoding="utf-8")
purple_colors = {
    "th_bg": "#FF050509",
    "th_surface": "#FF101018",
    "th_surface2": "#FF171322",
    "th_connected_button": "#FF21152E",
    "th_text1": "#FFF8F5FF",
    "th_text2": "#FFB8AFC7",
    "th_text3": "#FF756B85",
    "th_red": "#FF8E35E8",
    "th_red_soft": "#FFD2A7FF",
    "th_brass": "#FFB45CFF",
    "th_green": "#FFB45CFF",
    "th_hairline": "#3DB45CFF",
}
for name, value in purple_colors.items():
    pattern = rf'(<color name="{re.escape(name)}">).*?(</color>)'
    colors_xml, count = re.subn(
        pattern, lambda m, v=value: m.group(1) + v + m.group(2),
        colors_xml, count=1, flags=re.S,
    )
    if count != 1:
        raise SystemExit(f"Could not set purple theme color {name}")
colors_path.write_text(colors_xml, encoding="utf-8")

main_layout_path = root / "app/src/main/res/layout/activity_main.xml"
main_layout = main_layout_path.read_text(encoding="utf-8")
for old_color in ["#FFFF5555", "#FF8292FF", "#FF55B9F3"]:
    main_layout = main_layout.replace(
        f'android:textColor="{old_color}"',
        'android:textColor="@color/th_brass"',
    )
main_layout_path.write_text(main_layout, encoding="utf-8")

main_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/MainActivity.kt"
main_activity = main_activity_path.read_text(encoding="utf-8")
if "import android.animation.ValueAnimator" not in main_activity:
    main_activity = main_activity.replace(
        "package com.bariskeser.byedpi.activities\n",
        "package com.bariskeser.byedpi.activities\n\nimport android.animation.ValueAnimator\n",
        1,
    )
if "private var glowAnimator: ValueAnimator? = null" not in main_activity:
    main_activity = main_activity.replace(
        "    private lateinit var binding: ActivityMainBinding",
        "    private lateinit var binding: ActivityMainBinding\n    private var glowAnimator: ValueAnimator? = null",
        1,
    )
if "private fun startGlowAnimation()" not in main_activity:
    marker = "    override fun onResume() {"
    animation_methods = """    override fun onStart() {
        super.onStart()
        startGlowAnimation()
    }

    override fun onStop() {
        glowAnimator?.cancel()
        glowAnimator = null
        super.onStop()
    }

    private fun startGlowAnimation() {
        if (glowAnimator?.isRunning == true) return
        glowAnimator = ValueAnimator.ofFloat(0.58f, 1.0f).apply {
            duration = 1800L
            repeatMode = ValueAnimator.REVERSE
            repeatCount = ValueAnimator.INFINITE
            addUpdateListener { animator ->
                val glow = animator.animatedValue as Float
                binding.statusRing.alpha = glow
                binding.statusRing.scaleX = 0.97f + glow * 0.045f
                binding.statusRing.scaleY = 0.97f + glow * 0.045f
            }
            start()
        }
    }

"""
    if marker not in main_activity:
        raise SystemExit("Could not locate MainActivity lifecycle insertion point")
    main_activity = main_activity.replace(marker, animation_methods + marker, 1)
main_activity_path.write_text(main_activity, encoding="utf-8")
print("Applied partial strategy ranking, violet theme and animated ring.")


# Replace the narrow experimental list with a broader, documented ByeDPI matrix.
# Keep the list deterministic so each build tests exactly the same candidates.
strategy_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestActivity.kt"
strategy_activity = strategy_activity_path.read_text(encoding="utf-8")
new_strategy_list = """        private val EXTRA_ARGS = listOf(
            "--split 1 --disorder 3+s --auto=torst --tlsrec 1+s",
            "--split 1 --disorder 3+s",
            "--disorder 1 --auto=torst --tlsrec 3+s",
            "--tlsrec 3+s --auto=torst --timeout 3",
            "--split 1+s --tlsrec 3+s",
            "--split 0+sm --auto=torst --tlsrec 3+s",
            "--disorder 1 --tlsrec 1+s",
            "--split 2 --disorder 1 --tlsrec 3+s",
            "--oob 1 --split 2",
            "--oob 3+s --auto=torst",
            "--disoob 3+s --disorder 7",
            "--fake 1+s --ttl 4 --auto=torst --tlsrec 1+s",
            "--fake -1 --ttl 8",
            "--fake -1 --ttl 8 --disorder 1",
            "--fake -1 --ttl 10",
            "--fake 1+s --ttl 3 --fake-sni www.google.com --fake-tls-mod rand --auto=torst --tlsrec 1+s",
            "--mod-http=h,d --split 1 --disorder 3+s --tlsrec 1+s",
            "--mod-http=h --auto=torst --tlsrec 3+s",
            "--tlsrec 1+s --auto=torst --timeout 3",
            "--split 1 --tlsrec 1+s",
            "--split 2+s --disorder 1+s",
            "--disorder 1 --auto=torst",
            "--split 1+s --disorder 3+s --auto=torst",
            "--fake -1 --ttl 5 --tlsrec 3+s",
        )"""
strategy_activity, count = re.subn(
    r"        private val EXTRA_ARGS = listOf\([\s\S]*?        \)",
    lambda _: new_strategy_list,
    strategy_activity,
    count=1,
)
if count != 1:
    raise SystemExit("Could not replace the old strategy matrix")
strategy_activity, count = re.subn(
    r"EXTRA_ARGS\.take\(15\)",
    "EXTRA_ARGS.take(24)",
    strategy_activity,
    count=1,
)
if count != 1:
    raise SystemExit("Could not set the new 24-strategy candidate count")
strategy_activity_path.write_text(strategy_activity, encoding="utf-8")

# Make the visible test count and explanation match the actual candidate matrix.
strings_path = root / "app/src/main/res/values/strings.xml"
strings_xml = strings_path.read_text(encoding="utf-8")
strings_xml = re.sub(
    r'(<string name="st_hint">).*?(</string>)',
    r'\1Проверяются 24 разных варианта ByeDPI. Для каждой стратегии отдельно проверяются YouTube, Discord и Telegram. Лучший вариант определяется по числу доступных сервисов и задержке. Проверка веб-адресов не гарантирует работу видео, UDP и звонков.\2',
    strings_xml, count=1, flags=re.S,
)
strings_xml = re.sub(
    r'(<string name="st_start">).*?(</string>)',
    r'\1Проверить 24 стратегии\2',
    strings_xml, count=1, flags=re.S,
)
strings_path.write_text(strings_xml, encoding="utf-8")

en_path = root / "app/src/main/res/values-en/strings.xml"
replace_string(en_path, "st_hint", "Tests 24 different ByeDPI variants. YouTube, Discord and Telegram are checked separately for each strategy. The best candidate is ranked by reachable services and latency. Web endpoint checks do not guarantee video, UDP or calls.")
replace_string(en_path, "st_start", "Test 24 strategies")

menu_path = root / "app/src/main/res/menu/menu_main.xml"
menu = menu_path.read_text(encoding="utf-8")
menu = menu.replace("Автоподбор стратегии (15 вариантов)", "Автоподбор стратегии (24 варианта)")
menu_path.write_text(menu, encoding="utf-8")

print("Replaced the old 15-entry list with 24 varied ByeDPI candidates.")
