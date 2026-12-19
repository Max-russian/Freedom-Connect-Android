package com.freedomconnect.app

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Intent
import android.content.pm.PackageManager
import android.net.VpnService
import android.os.Build
import android.os.ParcelFileDescriptor
import android.util.Log

class FreedomVpnService : VpnService() {

    companion object {
        const val ACTION_START = "com.freedomconnect.app.START_VPN"
        const val ACTION_STOP = "com.freedomconnect.app.STOP_VPN"
        const val EXTRA_DISCORD = "discord_enabled"
        const val EXTRA_YOUTUBE = "youtube_enabled"
        const val EXTRA_TELEGRAM = "telegram_enabled"

        private const val CHANNEL_ID = "freedom_connect_channel"
        private const val NOTIFICATION_ID = 1001
    }

    private var vpnInterface: ParcelFileDescriptor? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        when (intent?.action) {
            ACTION_START -> startVpn(
                intent.getBooleanExtra(EXTRA_DISCORD, false),
                intent.getBooleanExtra(EXTRA_YOUTUBE, false),
                intent.getBooleanExtra(EXTRA_TELEGRAM, false)
            )
            ACTION_STOP -> stopVpn()
        }
        return START_NOT_STICKY
    }

    private fun startVpn(discord: Boolean, youtube: Boolean, telegram: Boolean) {
        stopVpnInterface()
        createNotificationChannel()

        val notification = buildNotification("Подготовка локального VPN")
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            startForeground(NOTIFICATION_ID, notification)
        } else {
            startForeground(NOTIFICATION_ID, notification)
        }

        try {
            val builder = Builder()
                .setSession("Freedom Connect")
                .addAddress("10.10.0.2", 32)
                .setMtu(1500)

            var addedApps = 0
            if (discord) addedApps += addApplicationIfInstalled(builder, "com.discord")
            if (youtube) addedApps += addApplicationIfInstalled(builder, "com.google.android.youtube")
            if (telegram) addedApps += addApplicationIfInstalled(builder, "org.telegram.messenger")

            if (addedApps == 0) {
                throw IllegalStateException("Выбери хотя бы одно установленное приложение")
            }

            vpnInterface = builder.establish()
                ?: throw IllegalStateException("Android не создал VPN-интерфейс")

            updateNotification("Тестовая служба активна · маршрутизация ещё не подключена")
            Log.i("FreedomConnect", "VPN interface established for $addedApps selected app(s)")
        } catch (error: Exception) {
            Log.e("FreedomConnect", "VPN start failed", error)
            stopVpnInterface()
            stopForeground(true)
            stopSelf()
        }
    }

    private fun addApplicationIfInstalled(builder: Builder, packageName: String): Int {
        return try {
            @Suppress("DEPRECATION")
            packageManager.getApplicationInfo(packageName, 0)
            builder.addAllowedApplication(packageName)
            1
        } catch (_: PackageManager.NameNotFoundException) {
            Log.w("FreedomConnect", "App not installed: $packageName")
            0
        }
    }

    private fun buildNotification(message: String): Notification {
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            Notification.Builder(this, CHANNEL_ID)
                .setContentTitle("Freedom Connect")
                .setContentText(message)
                .setSmallIcon(android.R.drawable.stat_sys_warning)
                .setOngoing(true)
                .build()
        } else {
            @Suppress("DEPRECATION")
            Notification.Builder(this)
                .setContentTitle("Freedom Connect")
                .setContentText(message)
                .setSmallIcon(android.R.drawable.stat_sys_warning)
                .setOngoing(true)
                .build()
        }
    }

    private fun updateNotification(message: String) {
        val manager = getSystemService(NOTIFICATION_SERVICE) as NotificationManager
        manager.notify(NOTIFICATION_ID, buildNotification(message))
    }

    private fun stopVpnInterface() {
        try {
            vpnInterface?.close()
        } catch (error: Exception) {
            Log.e("FreedomConnect", "VPN close failed", error)
        }
        vpnInterface = null
    }

    private fun stopVpn() {
        stopVpnInterface()
        stopForeground(true)
        stopSelf()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "Freedom Connect",
                NotificationManager.IMPORTANCE_LOW
            )
            val manager = getSystemService(NOTIFICATION_SERVICE) as NotificationManager
            manager.createNotificationChannel(channel)
        }
    }

    override fun onDestroy() {
        stopVpnInterface()
        stopForeground(true)
        super.onDestroy()
    }
}
