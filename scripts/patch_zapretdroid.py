#!/usr/bin/env python3
"""Apply Freedom Connect branding and critical packet-forwarding fixes to pinned ZapretDroid."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "build-source")

def replace(path, old, new):
    p = root / path
    s = p.read_text(encoding="utf-8")
    if old not in s:
        raise SystemExit(f"Patch anchor not found in {path}: {old[:100]!r}")
    p.write_text(s.replace(old, new), encoding="utf-8")

# Keep upstream package namespace so its source remains easy to audit; change only installed app identity.
replace("app/build.gradle",
'''    namespace 'com.zapret.droid'
    compileSdk 34''',
'''    namespace 'com.zapret.droid'
    compileSdk 35''')
replace("app/build.gradle",
'''        applicationId "com.zapret.droid"
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName "1.0"''',
'''        applicationId "com.freedomconnect.app"
        minSdk 21
        targetSdk 35
        versionCode (project.findProperty("appVersionCode") ?: "10205").toInteger()
        versionName (project.findProperty("appVersionName") ?: "1.2.5")''')

replace("app/src/main/AndroidManifest.xml",
'''        android:label="@string/app_name"''',
'''        android:label="@string/app_name"''')
replace("app/src/main/res/values/strings.xml",
'''<resources>
    <string name="app_name">ZapretDroid</string>
</resources>''',
'''<resources>
    <string name="app_name">Freedom Connect</string>
</resources>''')

# A full-route TUN must forward ordinary traffic too. Previously all non-selected
# TCP/UDP ports were silently discarded, which makes the VPN icon appear while
# the whole phone loses connectivity (DNS/HTTP and many app ports included).
replace("app/src/main/java/com/zapret/droid/service/ZapretVpnService.kt",
'''                    if (isTargetPort(dstPort, strategy = currentStrategy())) {
                        tcpHandler?.handlePacket(packet, writeTun)
                    } else {
                        // pass through unmodified (shouldn't happen since we route all traffic)
                    }''',
'''                    // Proxy every TCP flow. TcpProxyHandler disables desync for
                    // ports not selected by the active strategy, but still forwards them.
                    tcpHandler?.handlePacket(packet, writeTun)''')
replace("app/src/main/java/com/zapret/droid/service/ZapretVpnService.kt",
'''                    if (isUdpTargetPort(dstPort, strategy = currentStrategy())) {
                        udpHandler?.handlePacket(packet, writeTun)
                    }''',
'''                    // Forward all UDP (including DNS). Desync is applied only to
                    // ports explicitly selected by the strategy.
                    udpHandler?.handlePacket(packet, writeTun)''')

replace("app/src/main/java/com/zapret/droid/proxy/TcpProxyHandler.kt",
'''                                    val bypass = DpiBypass(strategy)
                                    if (session.clientSeq == seq) {''',
'''                                    val effectiveStrategy = if (dstPort in strategy.tcpPorts) strategy else
                                        strategy.copy(dpiDesync = emptyList(), fooling = emptyList(), dpiDesyncRepeats = 0)
                                    val bypass = DpiBypass(effectiveStrategy)
                                    if (session.clientSeq == seq) {''')

replace("app/src/main/java/com/zapret/droid/proxy/UdpProxyHandler.kt",
'''                bypass.applyOnUdpSend(
                    session.socket,
                    InetSocketAddress(key.dstIp, key.dstPort),
                    payload
                )''',
'''                val destination = InetSocketAddress(key.dstIp, key.dstPort)
                if (key.dstPort in strategy.udpPorts) {
                    bypass.applyOnUdpSend(session.socket, destination, payload)
                } else {
                    session.socket.send(DatagramPacket(payload, payload.size, destination))
                }''')

# Modern dark/purple VPN visual language.
(root / "app/src/main/res/values/colors.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="bg_dark">#08070D</color>
    <color name="surface_dark">#12101B</color>
    <color name="surface_elevated">#1C1729</color>
    <color name="accent_green">#A855F7</color>
    <color name="accent_red">#FB7185</color>
    <color name="text_primary">#F8F5FF</color>
    <color name="text_secondary">#A69BB8</color>
    <color name="divider">#30263F</color>
    <color name="log_text">#C4B5FD</color>
    <color name="purple_200">#FFD0FA</color>
    <color name="purple_500">#A855F7</color>
    <color name="purple_700">#6D28D9</color>
    <color name="teal_200">#D8B4FE</color>
    <color name="teal_700">#7E22CE</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>
</resources>
""", encoding="utf-8")
(root / "app/src/main/res/values/themes.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.ZapretDroid" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="colorPrimary">@color/accent_green</item>
        <item name="colorPrimaryVariant">@color/surface_elevated</item>
        <item name="colorOnPrimary">@color/bg_dark</item>
        <item name="colorSecondary">@color/accent_green</item>
        <item name="colorOnSecondary">@color/bg_dark</item>
        <item name="android:statusBarColor">@color/bg_dark</item>
        <item name="android:navigationBarColor">@color/bg_dark</item>
        <item name="android:windowLightStatusBar">false</item>
        <item name="android:windowBackground">@color/bg_dark</item>
        <item name="windowActionBar">false</item>
        <item name="windowNoTitle">true</item>
    </style>
</resources>
""", encoding="utf-8")

# Preserve every view ID consumed by MainActivity while replacing the dated screen.
(root / "app/src/main/res/layout/activity_main.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<androidx.core.widget.NestedScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingStart="20dp"
        android:paddingTop="22dp"
        android:paddingEnd="20dp"
        android:paddingBottom="28dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:layout_marginBottom="24dp">
            <TextView
                android:layout_width="44dp"
                android:layout_height="44dp"
                android:gravity="center"
                android:text="FC"
                android:textColor="@color/text_primary"
                android:textStyle="bold"
                android:textSize="16sp"
                android:background="@drawable/indicator_active" />
            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:orientation="vertical"
                android:paddingStart="12dp">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="FREEDOM CONNECT"
                    android:textColor="@color/text_primary"
                    android:textStyle="bold"
                    android:textSize="17sp"
                    android:letterSpacing="0.08" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="PRIVATE • LOCAL DPI PROTECTION"
                    android:textColor="@color/text_secondary"
                    android:textSize="10sp"
                    android:letterSpacing="0.08" />
            </LinearLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="NO ROOT"
                android:textColor="@color/accent_green"
                android:textSize="10sp"
                android:textStyle="bold"
                android:background="@drawable/indicator_inactive"
                android:padding="9dp" />
        </LinearLayout>

        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="16dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="28dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:gravity="center_horizontal"
                android:orientation="vertical"
                android:padding="24dp">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="YOUR CONNECTION"
                    android:textColor="@color/text_secondary"
                    android:textSize="11sp"
                    android:letterSpacing="0.16" />
                <View
                    android:id="@+id/statusIndicator"
                    android:layout_width="16dp"
                    android:layout_height="16dp"
                    android:layout_marginTop="22dp"
                    android:background="@drawable/indicator_inactive" />
                <TextView
                    android:id="@+id/tvStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:text="Отключено"
                    android:textColor="@color/text_primary"
                    android:textSize="24sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:text="Локальный обход DPI • без удалённого сервера"
                    android:textColor="@color/text_secondary"
                    android:textSize="12sp"
                    android:gravity="center" />
                <com.google.android.material.button.MaterialButton
                    android:id="@+id/btnToggle"
                    android:layout_width="match_parent"
                    android:layout_height="58dp"
                    android:layout_marginTop="24dp"
                    android:text="Подключить"
                    android:textAllCaps="false"
                    android:textSize="16sp"
                    android:textStyle="bold"
                    app:backgroundTint="@color/accent_green"
                    app:cornerRadius="18dp"
                    app:rippleColor="#55FFFFFF" />
            </LinearLayout>
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="4dp"
            android:layout_marginBottom="10dp"
            android:text="ЗАЩИТА ПРИЛОЖЕНИЙ"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.14" />

        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="16dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="22dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="16dp">
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:gravity="center_vertical"
                    android:orientation="horizontal">
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Telegram"
                            android:textColor="@color/text_primary"
                            android:textSize="15sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Локальный WebSocket-прокси"
                            android:textColor="@color/text_secondary"
                            android:textSize="12sp" />
                    </LinearLayout>
                    <com.google.android.material.switchmaterial.SwitchMaterial
                        android:id="@+id/switchTelegram"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:checked="true"
                        app:thumbTint="@color/accent_green"
                        app:trackTint="@color/divider" />
                </LinearLayout>
                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:layout_marginTop="12dp"
                    android:layout_marginBottom="12dp"
                    android:background="@color/divider" />
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:gravity="center_vertical"
                    android:orientation="horizontal">
                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:text="Автозапуск после перезагрузки"
                        android:textColor="@color/text_primary"
                        android:textSize="13sp" />
                    <com.google.android.material.switchmaterial.SwitchMaterial
                        android:id="@+id/switchAutostart"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:checked="false"
                        app:thumbTint="@color/accent_green"
                        app:trackTint="@color/divider" />
                </LinearLayout>
                <com.google.android.material.button.MaterialButton
                    android:id="@+id/btnTelegramConnect"
                    android:layout_width="match_parent"
                    android:layout_height="48dp"
                    android:layout_marginTop="12dp"
                    android:text="Добавить прокси в Telegram"
                    android:textAllCaps="false"
                    android:visibility="gone"
                    app:backgroundTint="@color/surface_elevated"
                    app:cornerRadius="14dp"
                    android:textColor="@color/accent_green" />
            </LinearLayout>
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="4dp"
            android:layout_marginBottom="10dp"
            android:text="ПРОФИЛЬ ОБХОДА"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.14" />
        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="16dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="22dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="12dp">
                <androidx.recyclerview.widget.RecyclerView
                    android:id="@+id/rvStrategies"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:nestedScrollingEnabled="false"
                    android:overScrollMode="never" />
            </LinearLayout>
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="4dp"
            android:layout_marginBottom="10dp"
            android:text="ЖУРНАЛ СОЕДИНЕНИЯ"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.14" />
        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="180dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="20dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <androidx.recyclerview.widget.RecyclerView
                android:id="@+id/rvLogs"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:padding="12dp"
                android:overScrollMode="never" />
        </com.google.android.material.card.MaterialCardView>
        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="18dp"
            android:gravity="center"
            android:text="Freedom Connect • local DPI protection"
            android:textColor="@color/text_secondary"
            android:textSize="11sp" />
    </LinearLayout>
</androidx.core.widget.NestedScrollView>
""", encoding="utf-8")

# Update labels and branding in the existing notification.
replace("app/src/main/java/com/zapret/droid/service/ZapretVpnService.kt",
'''            .setContentTitle("ZapretDroid активен")''',
'''            .setContentTitle("Freedom Connect активен")''')

print("Freedom Connect: ZapretDroid core patched; full-route forwarding and new UI applied.")
