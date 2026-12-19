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
    "split_title": "Исключённые приложения",
    "split_summary": "Выбранные приложения будут работать напрямую, в обход локального VPN",
    "split_header_title": "Приложения вне туннеля",
    "split_header_body": "Отмеченные приложения не будут проходить через Freedom Connect.",
    "split_hint": "Изменения применятся при следующем подключении.",
    "split_search_hint": "Найти приложение",
    "split_empty": "Приложения не найдены",
    "st_title": "Автоподбор стратегии",
    "st_summary": "Найти самый быстрый рабочий вариант",
    "st_hint": "Проверка трёх стратегий занимает примерно пять секунд. Укажи сайт, который не открывается. Проверка выполняется через локальный прокси.",
    "st_host_hint": "Сайт для проверки",
    "st_host_required": "Укажи адрес сайта",
    "st_start": "Проверить (≈5 секунд)",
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

# Keep the English translation consistent for the app name and engine version.
en_path = "app/src/main/res/values-en/strings.xml"
replace_string(en_path, "app_name", "Freedom Connect")
replace_string(en_path, "notification_title", "Freedom Connect")
replace_string(en_path, "about_engine", "DPI engine: ByeDPI v0.17.3")
replace_string(en_path, "st_hint", "The three-strategy test takes about five seconds. Enter a site that does not open. Tests run through the local proxy.")
replace_string(en_path, "st_start", "Test (about 5 seconds)")

# Replace ByeDPI wordmarks with the Freedom Connect name while retaining the upstream shield artwork.
main_layout = root / "app/src/main/res/layout/activity_main.xml"
layout = main_layout.read_text(encoding="utf-8")
layout, count = re.subn(
    r'<ImageView\b(?:(?!</ImageView>).)*android:src="@drawable/wordmark_byedpi"\s*/>',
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

# The auto strategy tester is kept short and network-agnostic rather than using ISP presets for Turkey.
test_activity_path = root / "app/src/main/java/com/bariskeser/byedpi/activities/StrategyTestActivity.kt"
activity = test_activity_path.read_text(encoding="utf-8")
activity, count = re.subn(
    r'    private fun buildCandidates\(\): List<StrategyCandidate> \{.*?\n    \}\n\n    /\*\* Formats the numbered fallback name',
    '''    private fun buildCandidates(): List<StrategyCandidate> =
        EXTRA_ARGS.take(3).mapIndexed { index, args ->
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
    '''            "--oob 1 --split 2",
            "--fake -1 --ttl 8",
''',
    "",
    1,
)
test_activity_path.write_text(activity, encoding="utf-8")

tester_path = root / "app/src/main/java/com/bariskeser/byedpi/core/StrategyTester.kt"
tester = tester_path.read_text(encoding="utf-8")
tester = tester.replace("const val CONNECT_TIMEOUT_MS = 5000", "const val CONNECT_TIMEOUT_MS = 1300")
tester = tester.replace("const val READ_TIMEOUT_MS = 5000", "const val READ_TIMEOUT_MS = 1300")
tester = tester.replace("const val SETTLE_DELAY_MS = 400L", "const val SETTLE_DELAY_MS = 150L")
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
        android:title="Автоподбор стратегии (5 сек)"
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
- Automatic strategy testing with three candidates and short timeouts (target: about five seconds).
- Debug APK is built by the Freedom Connect GitHub Actions workflow.

The upstream project, original authorship, and GPL-3.0 license are retained:
https://github.com/barkeser2002/BarisKeser-ByeDPI

The five-second test is a bounded strategy probe, not a guarantee that every app or
network will work. Results depend on the ISP, destination, DNS, and Android device.
""",
    encoding="utf-8",
)

print("Patched ByeDPI v0.17.3 source for Freedom Connect.")
