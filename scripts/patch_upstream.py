#!/usr/bin/env python3
"""Brand the pinned dual-module Android DPI project as Freedom Connect."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()

def replace_once(path: str, old: str, new: str) -> None:
    target = root / path
    data = target.read_text(encoding="utf-8")
    if old not in data:
        raise SystemExit(f"Expected text not found in {path}: {old!r}")
    # Some palette values are shared by the dark and light themes; replace
    # only the first matching declaration so the intended theme block is changed.
    target.write_text(data.replace(old, new, 1), encoding="utf-8")

def replace_string(path: str, key: str, value: str) -> None:
    target = root / path
    data = target.read_text(encoding="utf-8")
    pattern = rf'(<string name="{re.escape(key)}"[^>]*>).*?(</string>)'
    data, count = re.subn(pattern, lambda m: m.group(1) + value + m.group(2), data, count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"Could not patch string {key} in {path}")
    target.write_text(data, encoding="utf-8")

# Keep the upstream Kotlin namespace and all native JNI symbols intact.
replace_once("app/build.gradle.kts",
             'applicationId = "io.github.derigava.tgwsproxy"',
             'applicationId = "com.freedomconnect.app"')
replace_once("app/build.gradle.kts",
             'orElse("10200")',
             'orElse("10202")')
replace_once("app/build.gradle.kts",
             'orElse("1.2.0")',
             'orElse("1.2.2")')
replace_once("settings.gradle.kts",
             'rootProject.name = "TgWsProxy"',
             'rootProject.name = "FreedomConnect"')

for strings in (
    "app/src/main/res/values/strings.xml",
    "app/src/main/res/values-ru/strings.xml",
):
    replace_string(strings, "app_name", "Freedom Connect")

replace_string("app/src/main/res/values/strings.xml", "app_byline", "LOCAL DPI / MTProto")

# Make the first-run path understandable in Russian and keep a one-tap way to
# enable all requested services, including installations with an old saved mask.
replace_string("app/src/main/res/values-ru/strings.xml", "apply_in_telegram", "Подключить Telegram")
replace_string("app/src/main/res/values-ru/home_strings.xml", "home_tg_subtitle", "Telegram: прямой маршрут и резервные Cloudflare/Worker. Дополнительные домены — в настройках.")
replace_string("app/src/main/res/values-ru/home_strings.xml", "home_vpn_subtitle", "Работает через VPN Freedom Connect. Другой VPN нужно отключить.")
replace_string("app/src/main/res/values-ru/home_strings.xml", "home_vpn_selection_warning", "YouTube и Discord работают через системный VPN. Отключи другой VPN перед запуском.")
replace_string("app/src/main/res/values/strings.xml", "apply_in_telegram", "Connect Telegram")
replace_string("app/src/main/res/values/home_strings.xml", "home_tg_subtitle", "Separate proxy. After starting, tap Connect Telegram.")
replace_string("app/src/main/res/values/home_strings.xml", "home_vpn_subtitle", "Uses Freedom Connect VPN. Turn off any other VPN first.")
# Add a localized bulk-selection action without replacing upstream resources.
for resource, label in (
    ("app/src/main/res/values/home_strings.xml", "Select all services"),
    ("app/src/main/res/values-ru/home_strings.xml", "Выбрать все три службы"),
):
    target = root / resource
    data = target.read_text(encoding="utf-8")
    if 'name="home_select_all"' not in data:
        data = data.replace("</resources>", f'    <string name="home_select_all">{label}</string>\n</resources>')
        target.write_text(data, encoding="utf-8")

controls = "app/src/main/java/com/amurcanov/tgwsproxy/ui/DualModuleControls.kt"
replace_once(controls,
             '        ServiceRow(stringResource(R.string.home_discord), stringResource(R.string.home_vpn_subtitle), stringResource(R.string.home_vpn), selection.discord) { onSelectionChange(selection.copy(discord = it)) }',
             '        ServiceRow(stringResource(R.string.home_discord), stringResource(R.string.home_vpn_subtitle), stringResource(R.string.home_vpn), selection.discord) { onSelectionChange(selection.copy(discord = it)) }\n        if (!selection.telegram || !selection.youtube || !selection.discord) {\n            BrandOutlineButton(\n                text = stringResource(R.string.home_select_all),\n                onClick = { onSelectionChange(ServiceSelection(telegram = true, youtube = true, discord = true)) },\n                modifier = Modifier.padding(top = 4.dp)\n            )\n        }')

# Black + vivid violet brand palette, while retaining the upstream accessible typography.
theme = "app/src/main/java/com/amurcanov/tgwsproxy/ui/Theme.kt"
colors = {
    "bg = Color(0xFF0B151B)": "bg = Color(0xFF050509)",
    "surface = Color(0xFF1D2322)": "surface = Color(0xFF111019)",
    "raised = Color(0xFF27302B)": "raised = Color(0xFF1C1728)",
    "line = Color(0xFF485349)": "line = Color(0xFF3B2A50)",
    "ink = Color(0xFFF4F3EB)": "ink = Color(0xFFF8F5FF)",
    "muted = Color(0xFFA4B7C0)": "muted = Color(0xFFB8AFC7)",
    "accent = Color(0xFF65D9E8)": "accent = Color(0xFFB45CFF)",
    "fill = Color(0xFF65D9E8)": "fill = Color(0xFF9E3DFF)",
    "onFill = Color(0xFF101410)": "onFill = Color(0xFF100A18)",
    "alert = Color(0xFFFFAE79)": "alert = Color(0xFFFF789C)",
    "bg = Color(0xFFEDF5F7)": "bg = Color(0xFFF6F1FB)",
    "raised = Color(0xFFE3E7DF)": "raised = Color(0xFFEFE4FA)",
    "line = Color(0xFFB8C1B4)": "line = Color(0xFFD3C3E5)",
    "ink = Color(0xFF171A17)": "ink = Color(0xFF1A1024)",
    "muted = Color(0xFF575E55)": "muted = Color(0xFF655B70)",
    "accent = Color(0xFF086578)": "accent = Color(0xFF7A28C8)",
    "alert = Color(0xFFA83E06)": "alert = Color(0xFFB4234D)",
}
for old, new in colors.items():
    replace_once(theme, old, new)

# Disable the upstream project's self-update channel in this derivative build.
# Releases are distributed only from the Freedom Connect repository.

# Start with all three requested services selected on a fresh installation.
# Telegram uses its independent MTProto/WS module; YouTube and Discord use ByeByeDPI.
replace_once("app/src/main/java/com/amurcanov/tgwsproxy/ServiceSelection.kt",
             "internal data class ServiceSelection(val telegram: Boolean = true, val youtube: Boolean = false, val discord: Boolean = false)",
             "internal data class ServiceSelection(val telegram: Boolean = true, val youtube: Boolean = true, val discord: Boolean = true)")
replace_once("app/src/main/java/com/amurcanov/tgwsproxy/ServiceSelection.kt",
             'val bits = prefs.getInt("selected", 1)',
             'val bits = prefs.getInt("selected", 7)')


# Keep upstream tests aligned with the deliberate Freedom Connect defaults and brand.
# Tests that model a single selected service must now specify that selection explicitly.
def patch_test(path: str, replacements: list[tuple[str, str]]) -> None:
    target = root / path
    data = target.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in data:
            raise SystemExit(f"Expected test text not found in {path}: {old!r}")
        data = data.replace(old, new)
    target.write_text(data, encoding="utf-8")

patch_test("app/src/test/java/com/amurcanov/tgwsproxy/ServiceSelectionStoreTest.kt", [
    ("ServiceSelection(true, false, false), ServiceSelectionStore(context).read()",
     "ServiceSelection(true, true, true), ServiceSelectionStore(context).read()"),
])
patch_test("app/src/test/java/com/amurcanov/tgwsproxy/dpi/DpiStrategyTesterTest.kt", [
    ("ServiceSelection()))", "ServiceSelection(telegram = false, youtube = false, discord = false)))"),
    ("ServiceSelection(discord = true)", "ServiceSelection(telegram = false, youtube = false, discord = true)"),
    ("ServiceSelection(youtube = true)", "ServiceSelection(telegram = false, youtube = true, discord = false)"),
])
patch_test("app/src/test/java/com/amurcanov/tgwsproxy/ui/HomePowerPlanTest.kt", [
    ("homePowerPlan(ServiceSelection(), false, false, false)",
     "homePowerPlan(ServiceSelection(telegram = true, youtube = false, discord = false), false, false, false)"),
])
patch_test("app/src/test/java/com/amurcanov/tgwsproxy/ui/DualModuleControlsTest.kt", [
    ("ServiceSelection()", "ServiceSelection(telegram = true, youtube = false, discord = false)"),
    ('"ByeBye TGWS Proxy"', '"Freedom Connect"'),
    ('"by derigava_█"', '"LOCAL DPI / MTProto█"'),
])
patch_test("app/src/test/java/com/amurcanov/tgwsproxy/ui/ProductHeaderTest.kt", [
    ('"ByeBye TGWS Proxy"', '"Freedom Connect"'),
    ('"by derigava_█"', '"LOCAL DPI / MTProto█"'),
])
patch_test("app/src/test/java/com/amurcanov/tgwsproxy/ui/dpi/RepairWizardTest.kt", [
    ("showTelegramFallback(ServiceSelection(),", "showTelegramFallback(ServiceSelection(telegram = true, youtube = false, discord = false),"),
    ("ServiceSelection(telegram = false, youtube = true)", "ServiceSelection(telegram = false, youtube = true, discord = false)"),
    ("ServiceSelection(telegram = true, youtube = false)", "ServiceSelection(telegram = true, youtube = false, discord = false)"),
])

# The bulk action is a real state change, not decorative UI.
controls_test = root / "app/src/test/java/com/amurcanov/tgwsproxy/ui/DualModuleControlsTest.kt"
test_data = controls_test.read_text(encoding="utf-8")
bulk_test = '''
    @Test
    fun selectAllServicesEnablesTelegramYouTubeAndDiscord() {
        var selection = com.amurcanov.tgwsproxy.ServiceSelection(telegram = false, youtube = false, discord = false)
        composeRule.setContent {
            var current by androidx.compose.runtime.remember { androidx.compose.runtime.mutableStateOf(selection) }
            TgWsProxyTheme {
                DualModuleControls(current, { current = it; selection = it }, CursorVisualState.Off, "Offline", "Start", {}, false, false, false, {})
            }
        }
        composeRule.onNodeWithText("Select all services").performClick()
        assertEquals(com.amurcanov.tgwsproxy.ServiceSelection(telegram = true, youtube = true, discord = true), selection)
    }
'''
if "fun selectAllServicesEnablesTelegramYouTubeAndDiscord()" not in test_data:
    test_data = test_data.rstrip()
    if not test_data.endswith("}"):
        raise SystemExit("Unexpected test file ending")
    test_data = test_data[:-1] + bulk_test + "}\n"
    controls_test.write_text(test_data, encoding="utf-8")


# Faster DPI strategy scan: keep the full candidate set, but avoid waiting four
# seconds on every dead endpoint. Probes still run in parallel per candidate.
tester = "app/src/main/java/com/amurcanov/tgwsproxy/dpi/DpiStrategyTester.kt"
replace_once(tester, "connection.connectTimeout = 4_000", "connection.connectTimeout = 1_800")
replace_once(tester, "connection.readTimeout = 4_000", "connection.readTimeout = 1_800")

# Telegram fallback pools: allow up to eight parallel WS connections and make
# comma-separated Cloudflare/Worker endpoint lists explicit in the UI.
advanced = "app/src/main/java/com/amurcanov/tgwsproxy/ui/AdvancedSettingsTab.kt"
replace_once(advanced, "options = listOf(2, 4, 6).map", "options = listOf(2, 4, 6, 8).map")
replace_string("app/src/main/res/values-ru/strings.xml", "cf_proxy_domains_hint", "Добавь несколько доменов через запятую. Пусто — общий список.")
replace_string("app/src/main/res/values-ru/strings.xml", "cf_worker_domains_hint", "Добавь несколько доменов Worker через запятую. Они проверяются до CF-прокси и прямого подключения.")
replace_string("app/src/main/res/values-ru/strings.xml", "help_ws_pool_text", "Число параллельных WebSocket-соединений. Обычно хватает 2–4; попробуй 6–8 при медленной загрузке медиа, если сеть выдерживает дополнительную нагрузку.")

# Modern rounded Material surfaces, while preserving the black/violet palette.
brand_components = "app/src/main/java/com/amurcanov/tgwsproxy/ui/BrandComponents.kt"
replace_once(brand_components, "import androidx.compose.foundation.layout.width", "import androidx.compose.foundation.layout.width\nimport androidx.compose.foundation.shape.RoundedCornerShape")
replace_once(brand_components, "shape = RectangleShape", "shape = RoundedCornerShape(16.dp)")
replace_once(brand_components, "shape = RectangleShape", "shape = RoundedCornerShape(16.dp)")
replace_once(brand_components, "shape = RectangleShape", "shape = RoundedCornerShape(20.dp)")

theme_shapes = """private val BrandShapes = Shapes(
    extraSmall = RoundedCornerShape(0.dp),
    small = RoundedCornerShape(0.dp),
    medium = RoundedCornerShape(0.dp),
    large = RoundedCornerShape(0.dp),
    extraLarge = RoundedCornerShape(0.dp),
)"""
replace_once(theme, theme_shapes, """private val BrandShapes = Shapes(
    extraSmall = RoundedCornerShape(8.dp),
    small = RoundedCornerShape(12.dp),
    medium = RoundedCornerShape(16.dp),
    large = RoundedCornerShape(20.dp),
    extraLarge = RoundedCornerShape(24.dp),
)""")

controls = "app/src/main/java/com/amurcanov/tgwsproxy/ui/DualModuleControls.kt"
replace_once(controls, "import androidx.compose.foundation.background", "import androidx.compose.foundation.background\nimport androidx.compose.ui.draw.clip\nimport androidx.compose.foundation.shape.RoundedCornerShape")
replace_once(controls,
"""    Row(Modifier.fillMaxWidth().toggleable(value = checked, role = Role.Checkbox, onValueChange = onChecked).padding(vertical = 10.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {""",
"""    Row(
        Modifier.fillMaxWidth()
            .padding(vertical = 4.dp)
            .clip(RoundedCornerShape(14.dp))
            .background(Brand.surface)
            .border(1.dp, if (checked) Brand.accent else Brand.line, RoundedCornerShape(14.dp))
            .toggleable(value = checked, role = Role.Checkbox, onValueChange = onChecked)
            .padding(horizontal = 14.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp)
    ) {""")
replace_once(controls,
"""        MonoLabel(tag)
    }
}""",
"""        Box(Modifier.background(Brand.raised, RoundedCornerShape(8.dp)).padding(horizontal = 10.dp, vertical = 6.dp)) {
            MonoLabel(tag)
        }
    }
}""")
replace_once(controls,
"""        Row(Modifier.fillMaxWidth().padding(vertical = 20.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(20.dp)) {""",
"""        Row(
            Modifier.fillMaxWidth().padding(vertical = 16.dp)
                .clip(RoundedCornerShape(16.dp)).background(Brand.raised)
                .padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(20.dp)
        ) {""")

print("Freedom Connect branding, onboarding controls and service-selection tests applied to the pinned dual-module Android source.")
