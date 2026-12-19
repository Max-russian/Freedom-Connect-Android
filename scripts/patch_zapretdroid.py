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
    compileSdk 34''')
replace("app/build.gradle",
'''        applicationId "com.zapret.droid"
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName "1.0"''',
'''        applicationId "com.freedomconnect.app"
        minSdk 21
        targetSdk 34
        versionCode 10206
        versionName "1.2.6"''')

replace("app/src/main/AndroidManifest.xml",
'''        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"''',
'''        android:icon="@drawable/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@drawable/ic_launcher"''')
replace("app/src/main/res/values/strings.xml",
'''    <string name="app_name">ZapretDroid</string>''',
'''    <string name="app_name">Freedom Connect</string>''')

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

# Update connection labels without changing the service lifecycle.
replace("app/src/main/java/com/zapret/droid/MainActivity.kt",
'''        btnToggle.text = if (running) "Остановить" else "Запустить"
        tvStatus.text = if (running) "Активен — ${ZapretVpnService.currentStrategyId}" else "Остановлен"''',
'''        btnToggle.text = if (running) "Отключить защиту" else "Включить защиту"
        tvStatus.text = if (running) "Защита активна" else "Защита выключена"''')

# Brand palette: midnight navy with restrained violet/cyan accents.
(root / "app/src/main/res/values/colors.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="bg_dark">#080A12</color>
    <color name="surface_dark">#111624</color>
    <color name="surface_elevated">#192238</color>
    <color name="accent_green">#8B5CF6</color>
    <color name="accent_red">#FB7185</color>
    <color name="text_primary">#F5F7FF</color>
    <color name="text_secondary">#9AA6BD</color>
    <color name="divider">#263149</color>
    <color name="log_text">#B8C6E3</color>
    <color name="purple_200">#C4B5FD</color>
    <color name="purple_500">#8B5CF6</color>
    <color name="purple_700">#6D28D9</color>
    <color name="teal_200">#67E8F9</color>
    <color name="teal_700">#0891B2</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>
</resources>
""", encoding="utf-8")

(root / "app/src/main/res/values/themes.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.ZapretDroid" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="colorPrimary">@color/accent_green</item>
        <item name="colorPrimaryVariant">@color/surface_elevated</item>
        <item name="colorOnPrimary">@color/text_primary</item>
        <item name="colorSecondary">@color/teal_200</item>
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

# A matching scalable launcher mark: shield + stylized F + cyan orbit.
mipmap = root / "app/src/main/res/mipmap-anydpi"
mipmap.mkdir(parents=True, exist_ok=True)
(mipmap / "ic_launcher.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#0B0D18" android:strokeColor="#8B5CF6" android:strokeWidth="3"
        android:pathData="M54,6 L91,21 L91,49 C91,72 76,91 54,103 C32,91 17,72 17,49 L17,21 Z"/>
    <path android:fillColor="#8B5CF6"
        android:pathData="M34,30 L76,30 L76,41 L47,41 L47,50 L69,50 L69,61 L47,61 L47,79 L34,79 Z"/>
    <path android:fillColor="#22D3EE"
        android:pathData="M18,70 C38,89 69,83 91,53 L95,58 C75,93 39,101 15,76 Z"/>
    <path android:fillColor="#C4B5FD" android:pathData="M76,30 L84,30 L76,38 Z"/>
</vector>
""", encoding="utf-8")

drawable = root / "app/src/main/res/drawable"
drawable.mkdir(parents=True, exist_ok=True)
# The manifest uses @drawable/ic_launcher, so update that resource as well.
(drawable / "ic_launcher.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#0B0D18" android:strokeColor="#8B5CF6" android:strokeWidth="3" android:pathData="M54,6 L91,21 L91,49 C91,72 76,91 54,103 C32,91 17,72 17,49 L17,21 Z"/>
    <path android:fillColor="#8B5CF6" android:pathData="M34,30 L76,30 L76,41 L47,41 L47,50 L69,50 L69,61 L47,61 L47,79 L34,79 Z"/>
    <path android:fillColor="#22D3EE" android:pathData="M18,70 C38,89 69,83 91,53 L95,58 C75,93 39,101 15,76 Z"/>
    <path android:fillColor="#C4B5FD" android:pathData="M76,30 L84,30 L76,38 Z"/>
</vector>
""", encoding="utf-8")
(drawable / "fc_hero_background.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient android:angle="0" android:startColor="#1B1732" android:centerColor="#151B2C" android:endColor="#101827" />
    <corners android:radius="30dp" />
    <stroke android:width="1dp" android:color="#3B3560" />
</shape>
""", encoding="utf-8")
(drawable / "fc_orbit_background.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="#17152B" />
    <stroke android:width="2dp" android:color="#7651D8" />
</shape>
""", encoding="utf-8")
(drawable / "fc_button_background.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient android:angle="0" android:startColor="#8B5CF6" android:endColor="#4F46E5" />
    <corners android:radius="18dp" />
</shape>
""", encoding="utf-8")

# Keep every ID consumed by MainActivity; make the home screen calm and obvious.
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
        android:paddingTop="18dp"
        android:paddingEnd="20dp"
        android:paddingBottom="30dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:layout_marginBottom="22dp">
            <ImageView
                android:layout_width="48dp"
                android:layout_height="48dp"
                android:src="@mipmap/ic_launcher"
                android:contentDescription="Freedom Connect" />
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
                    android:textSize="16sp"
                    android:letterSpacing="0.08" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="PRIVATE CONNECTION"
                    android:textColor="@color/text_secondary"
                    android:textSize="10sp"
                    android:letterSpacing="0.16" />
            </LinearLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="LOCAL MODE"
                android:textColor="#67E8F9"
                android:textSize="9sp"
                android:textStyle="bold"
                android:background="@drawable/indicator_inactive"
                android:paddingStart="10dp"
                android:paddingEnd="10dp"
                android:paddingTop="8dp"
                android:paddingBottom="8dp" />
        </LinearLayout>

        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="24dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="30dp"
            app:strokeColor="#34304F"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/fc_hero_background"
                android:gravity="center_horizontal"
                android:orientation="vertical"
                android:paddingStart="22dp"
                android:paddingEnd="22dp"
                android:paddingTop="24dp"
                android:paddingBottom="24dp">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="СТАТУС СОЕДИНЕНИЯ"
                    android:textColor="@color/text_secondary"
                    android:textSize="10sp"
                    android:textStyle="bold"
                    android:letterSpacing="0.18" />
                <FrameLayout
                    android:layout_width="174dp"
                    android:layout_height="174dp"
                    android:layout_marginTop="18dp"
                    android:layout_marginBottom="16dp"
                    android:background="@drawable/fc_orbit_background"
                    android:padding="22dp">
                    <ImageView
                        android:layout_width="match_parent"
                        android:layout_height="match_parent"
                        android:src="@mipmap/ic_launcher"
                        android:contentDescription="Эмблема Freedom Connect" />
                    <View
                        android:id="@+id/statusIndicator"
                        android:layout_width="12dp"
                        android:layout_height="12dp"
                        android:layout_gravity="bottom|end"
                        android:background="@drawable/indicator_inactive" />
                </FrameLayout>
                <TextView
                    android:id="@+id/tvStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Защита выключена"
                    android:textColor="@color/text_primary"
                    android:textSize="23sp"
                    android:textStyle="bold"
                    android:gravity="center" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="7dp"
                    android:text="Локальный обход DPI на этом устройстве"
                    android:textColor="@color/text_secondary"
                    android:textSize="12sp"
                    android:gravity="center" />
                <com.google.android.material.button.MaterialButton
                    android:id="@+id/btnToggle"
                    android:layout_width="match_parent"
                    android:layout_height="58dp"
                    android:layout_marginTop="24dp"
                    android:text="Включить защиту"
                    android:textAllCaps="false"
                    android:textSize="16sp"
                    android:textStyle="bold"
                    android:textColor="#FFFFFF"
                    app:backgroundTint="@color/accent_green"
                    app:cornerRadius="18dp"
                    app:rippleColor="#55FFFFFF" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:text="Без root • без удалённого VPN-сервера"
                    android:textColor="@color/text_secondary"
                    android:textSize="10sp" />
            </LinearLayout>
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="3dp"
            android:layout_marginBottom="11dp"
            android:text="ПРИЛОЖЕНИЯ"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.15" />

        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="23dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="22dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="17dp">
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:gravity="center_vertical"
                    android:orientation="horizontal">
                    <TextView
                        android:layout_width="38dp"
                        android:layout_height="38dp"
                        android:gravity="center"
                        android:text="T"
                        android:textColor="#FFFFFF"
                        android:textStyle="bold"
                        android:textSize="18sp"
                        android:background="@drawable/indicator_inactive" />
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical"
                        android:paddingStart="12dp">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Telegram"
                            android:textColor="@color/text_primary"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Локальный прокси"
                            android:textColor="@color/text_secondary"
                            android:textSize="11sp" />
                    </LinearLayout>
                    <com.google.android.material.switchmaterial.SwitchMaterial
                        android:id="@+id/switchTelegram"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:checked="true"
                        app:thumbTint="@color/accent_green"
                        app:trackTint="@color/divider" />
                </LinearLayout>
                <com.google.android.material.button.MaterialButton
                    android:id="@+id/btnTelegramConnect"
                    android:layout_width="match_parent"
                    android:layout_height="46dp"
                    android:layout_marginTop="12dp"
                    android:text="Подключить прокси в Telegram"
                    android:textAllCaps="false"
                    android:visibility="gone"
                    android:textColor="@color/text_primary"
                    app:backgroundTint="@color/surface_elevated"
                    app:cornerRadius="14dp" />
                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:layout_marginTop="15dp"
                    android:layout_marginBottom="13dp"
                    android:background="@color/divider" />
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
                            android:text="Автозапуск"
                            android:textColor="@color/text_primary"
                            android:textSize="13sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Включать после перезагрузки"
                            android:textColor="@color/text_secondary"
                            android:textSize="11sp" />
                    </LinearLayout>
                    <com.google.android.material.switchmaterial.SwitchMaterial
                        android:id="@+id/switchAutostart"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:checked="false"
                        app:thumbTint="@color/accent_green"
                        app:trackTint="@color/divider" />
                </LinearLayout>
            </LinearLayout>
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="3dp"
            android:layout_marginBottom="11dp"
            android:text="СТРАТЕГИЯ"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.15" />
        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="23dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="22dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="13dp">
                <TextView
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:text="Выбери профиль обхода под свою сеть"
                    android:textColor="@color/text_secondary"
                    android:textSize="11sp"
                    android:paddingStart="4dp"
                    android:paddingTop="4dp"
                    android:paddingBottom="9dp" />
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
            android:layout_marginStart="3dp"
            android:layout_marginBottom="11dp"
            android:text="ЖУРНАЛ"
            android:textColor="@color/text_secondary"
            android:textSize="11sp"
            android:textStyle="bold"
            android:letterSpacing="0.15" />
        <com.google.android.material.card.MaterialCardView
            android:layout_width="match_parent"
            android:layout_height="170dp"
            app:cardBackgroundColor="@color/surface_dark"
            app:cardCornerRadius="20dp"
            app:strokeColor="@color/divider"
            app:strokeWidth="1dp"
            app:cardElevation="0dp">
            <androidx.recyclerview.widget.RecyclerView
                android:id="@+id/rvLogs"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:padding="13dp"
                android:overScrollMode="never" />
        </com.google.android.material.card.MaterialCardView>

        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:gravity="center"
            android:text="FREEDOM CONNECT  •  PRIVATE BY DESIGN"
            android:textColor="@color/text_secondary"
            android:textSize="9sp"
            android:letterSpacing="0.12" />
    </LinearLayout>
</androidx.core.widget.NestedScrollView>
""", encoding="utf-8")

# Use the new matching launcher emblem on Android home screen.
replace("app/src/main/AndroidManifest.xml",
'''        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"''',
'''        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher"''')

# Refresh notification brand.
replace("app/src/main/java/com/zapret/droid/service/ZapretVpnService.kt",
'''            .setContentTitle("ZapretDroid активен")''',
'''            .setContentTitle("Freedom Connect активен")''')

print("Freedom Connect: refreshed premium UI and new shield launcher identity applied.")
