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

print("Patched upstream source for Freedom Connect.")
