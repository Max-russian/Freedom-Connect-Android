#!/usr/bin/env python3
"""Patch the pinned upstream ByeDPIAndroid source for the Freedom Connect build.

The upstream project is GPL-3.0. This script keeps its source and license in the
build checkout and applies only the app ID, display name, and diagnostics UI
changes needed by this distribution.
"""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()

def replace(path: str, old: str, new: str) -> None:
    file_path = root / path
    data = file_path.read_text(encoding="utf-8")
    if old not in data:
        raise SystemExit(f"Expected text not found in {path}: {old!r}")
    file_path.write_text(data.replace(old, new, 1), encoding="utf-8")

replace(
    "app/build.gradle.kts",
    'applicationId = "io.github.dovecoteescapee.byedpi"',
    'applicationId = "com.freedomconnect.app"',
)
replace(
    "app/build.gradle.kts",
    "versionCode = 10",
    "versionCode = 2",
)
replace(
    "app/build.gradle.kts",
    'versionName = "1.2.0"',
    'versionName = "2.0.0"',
)
replace(
    "app/src/main/res/values/strings.xml",
    '<string name="app_name">ByeDPI</string>',
    '<string name="app_name">Freedom Connect</string>',
)

# Add a visible 5-second diagnostic action to the upstream app's menu.
menu_path = root / "app/src/main/res/menu/menu_main.xml"
menu = menu_path.read_text(encoding="utf-8")
anchor = '    <item\n        android:id="@+id/action_save_logs"'
if anchor not in menu:
    raise SystemExit("Could not locate menu insertion point")
menu = menu.replace(
    anchor,
    '''    <item
        android:id="@+id/action_check_connection"
        android:orderInCategory="2"
        android:title="Проверить соединение (5 сек)"
        app:showAsAction="never" />

    <item
        android:id="@+id/action_save_logs"''',
    1,
)
menu_path.write_text(menu, encoding="utf-8")

activity_path = root / "app/src/main/java/io/github/dovecoteescapee/byedpi/activities/MainActivity.kt"
activity = activity_path.read_text(encoding="utf-8")
activity_anchor = '''            R.id.action_save_logs -> {'''
if activity_anchor not in activity:
    raise SystemExit("Could not locate MainActivity menu handler")
activity = activity.replace(
    activity_anchor,
    '''            R.id.action_check_connection -> {
                runConnectionCheck()
                true
            }

            R.id.action_save_logs -> {''',
    1,
)
method_anchor = '''    private fun start() {'''
if method_anchor not in activity:
    raise SystemExit("Could not locate MainActivity start()")
method = '''    private fun runConnectionCheck() {
        val port = getPreferences().getString("byedpi_proxy_port", "1080")?.toIntOrNull() ?: 1080
        binding.statusText.text = "Проверка соединения…"
        lifecycleScope.launch {
            val results = ConnectionDiagnostics.check(port)
            val summary = results.joinToString("\\n") { result ->
                val mark = if (result.reachable) "✓" else "✕"
                "$mark ${result.name}: ${result.detail}"
            }
            binding.statusText.text = "Проверка завершена"
            Toast.makeText(this@MainActivity, summary, Toast.LENGTH_LONG).show()
            updateStatus()
        }
    }

'''
activity = activity.replace(method_anchor, method + method_anchor, 1)
activity_path.write_text(activity, encoding="utf-8")

diagnostics_path = root / "app/src/main/java/io/github/dovecoteescapee/byedpi/activities/ConnectionDiagnostics.kt"
diagnostics_path.write_text(r'''package io.github.dovecoteescapee.byedpi.activities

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
    data class Result(
        val name: String,
        val reachable: Boolean,
        val detail: String
    )

    private data class Target(val name: String, val url: String)

    private val targets = listOf(
        Target("Discord", "https://discord.com/api/v10/gateway"),
        Target("YouTube", "https://www.youtube.com/generate_204"),
        Target("Telegram", "https://telegram.org/")
    )

    suspend fun check(port: Int): List<Result> {
        val completed = withTimeoutOrNull(5_000L) {
            coroutineScope {
                targets.map { target ->
                    async(Dispatchers.IO) { checkOne(target, port) }
                }.awaitAll()
            }
        }

        return completed ?: targets.map {
            Result(it.name, false, "тайм-аут 5 секунд")
        }
    }

    private fun checkOne(target: Target, port: Int): Result {
        var connection: HttpURLConnection? = null
        return try {
            val proxy = Proxy(Proxy.Type.SOCKS, InetSocketAddress("127.0.0.1", port))
            connection = URL(target.url).openConnection(proxy) as HttpURLConnection
            connection.requestMethod = "GET"
            connection.connectTimeout = 4_000
            connection.readTimeout = 4_000
            connection.instanceFollowRedirects = true
            connection.useCaches = false
            val code = connection.responseCode
            Result(target.name, code in 200..499, "HTTP $code")
        } catch (error: Exception) {
            Result(target.name, false, error.javaClass.simpleName)
        } finally {
            connection?.disconnect()
        }
    }
}
''', encoding="utf-8")


# Add per-app routing controls to the main screen.
layout_path = root / "app/src/main/res/layout/activity_main.xml"
layout = layout_path.read_text(encoding="utf-8")
layout_anchor = '''</RelativeLayout>'''
switches = '''    <LinearLayout
        android:id="@+id/app_selection"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_below="@id/proxy_address"
        android:layout_centerHorizontal="true"
        android:layout_marginTop="24dp"
        android:orientation="vertical"
        android:padding="12dp">

        <com.google.android.material.switchmaterial.SwitchMaterial
            android:id="@+id/discord_switch"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Discord"
            android:checked="true" />

        <com.google.android.material.switchmaterial.SwitchMaterial
            android:id="@+id/youtube_switch"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="YouTube"
            android:checked="true" />

        <com.google.android.material.switchmaterial.SwitchMaterial
            android:id="@+id/telegram_switch"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Telegram"
            android:checked="false" />
    </LinearLayout>
'''
if layout_anchor not in layout:
    raise SystemExit("Could not locate activity_main layout end")
layout = layout.replace(layout_anchor, switches + layout_anchor, 1)
layout_path.write_text(layout, encoding="utf-8")

# Wire the switches into persistent preferences and prevent an empty allowlist.
activity = activity_path.read_text(encoding="utf-8")
activity = activity.replace(
    '''        setContentView(binding.root)

        val intentFilter''',
    '''        setContentView(binding.root)
        setupAppSelection()

        val intentFilter''',
    1,
)
start_anchor = '''    private fun start() {
        when (getPreferences().mode()) {'''
start_replacement = '''    private fun start() {
        val prefs = getPreferences()
        val hasSelection = prefs.getBoolean("fc_discord", true) ||
            prefs.getBoolean("fc_youtube", true) ||
            prefs.getBoolean("fc_telegram", false)
        if (!hasSelection) {
            Toast.makeText(this, "Выбери хотя бы одно приложение", Toast.LENGTH_SHORT).show()
            return
        }
        when (prefs.mode()) {'''
if start_anchor not in activity:
    raise SystemExit("Could not locate MainActivity start() body")
activity = activity.replace(start_anchor, start_replacement, 1)
selection_method = '''    private fun setupAppSelection() {
        val prefs = getPreferences()
        binding.discordSwitch.isChecked = prefs.getBoolean("fc_discord", true)
        binding.youtubeSwitch.isChecked = prefs.getBoolean("fc_youtube", true)
        binding.telegramSwitch.isChecked = prefs.getBoolean("fc_telegram", false)

        binding.discordSwitch.setOnCheckedChangeListener { _, checked ->
            prefs.edit().putBoolean("fc_discord", checked).apply()
        }
        binding.youtubeSwitch.setOnCheckedChangeListener { _, checked ->
            prefs.edit().putBoolean("fc_youtube", checked).apply()
        }
        binding.telegramSwitch.setOnCheckedChangeListener { _, checked ->
            prefs.edit().putBoolean("fc_telegram", checked).apply()
        }
    }

'''
if "    private fun setupAppSelection()" not in activity:
    activity = activity.replace(method_anchor, selection_method + method_anchor, 1)
activity_path.write_text(activity, encoding="utf-8")

# Route only selected installed applications through the local VPN.
service_path = root / "app/src/main/java/io/github/dovecoteescapee/byedpi/services/ByeDpiVpnService.kt"
service = service_path.read_text(encoding="utf-8")
if "import android.content.pm.PackageManager" not in service:
    service = service.replace(
        "import android.content.Intent",
        "import android.content.Intent\nimport android.content.pm.PackageManager",
        1,
    )
service_anchor = '''        builder.addDisallowedApplication(applicationContext.packageName)

        return builder'''
service_replacement = '''        val preferences = getPreferences()
        val selectedApps = listOf(
            "fc_discord" to ("com.discord" to true),
            "fc_youtube" to ("com.google.android.youtube" to true),
            "fc_telegram" to ("org.telegram.messenger" to false),
        )

        var allowedCount = 0
        for ((key, app) in selectedApps) {
            val (packageName, defaultEnabled) = app
            if (!preferences.getBoolean(key, defaultEnabled)) continue
            try {
                @Suppress("DEPRECATION")
                packageManager.getApplicationInfo(packageName, 0)
                builder.addAllowedApplication(packageName)
                allowedCount++
            } catch (_: PackageManager.NameNotFoundException) {
                Log.w(TAG, "Selected app is not installed: $packageName")
            }
        }

        if (allowedCount == 0) {
            throw IllegalStateException("Нет выбранных установленных приложений")
        }

        // With an allowlist, Android excludes this app and every unselected app
        // from the VPN automatically. Do not combine allowlist and denylist APIs.
        return builder'''
if service_anchor not in service:
    raise SystemExit("Could not locate VPN allow/deny list insertion point")
service = service.replace(service_anchor, service_replacement, 1)
service_path.write_text(service, encoding="utf-8")

# Android 11+ package visibility declarations for the three supported apps.
manifest_path = root / "app/src/main/AndroidManifest.xml"
manifest = manifest_path.read_text(encoding="utf-8")
manifest_anchor = '''    <uses-permission android:name="android.permission.INTERNET" />'''
queries = '''    <queries>
        <package android:name="com.discord" />
        <package android:name="com.google.android.youtube" />
        <package android:name="org.telegram.messenger" />
    </queries>

'''
if "<queries>" not in manifest:
    manifest = manifest.replace(manifest_anchor, queries + manifest_anchor, 1)
manifest_path.write_text(manifest, encoding="utf-8")

print("Patched upstream source for Freedom Connect.")
