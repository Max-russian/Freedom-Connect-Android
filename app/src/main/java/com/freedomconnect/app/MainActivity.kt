package com.freedomconnect.app

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.net.VpnService
import android.os.Build
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.google.android.material.button.MaterialButton
import com.google.android.material.card.MaterialCardView
import com.google.android.material.switchmaterial.SwitchMaterial

class MainActivity : AppCompatActivity() {

    companion object {
        private const val VPN_REQUEST_CODE = 410
        private const val PREFS = "freedom_connect_settings"
    }

    private val selected = linkedMapOf(
        "discord" to true,
        "youtube" to true,
        "telegram" to false
    )
    private val switches = mutableMapOf<String, SwitchMaterial>()
    private lateinit var statusText: TextView
    private lateinit var powerButton: MaterialButton
    private var vpnActive = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val prefs = getSharedPreferences(PREFS, MODE_PRIVATE)
        selected["discord"] = prefs.getBoolean("discord", true)
        selected["youtube"] = prefs.getBoolean("youtube", true)
        selected["telegram"] = prefs.getBoolean("telegram", false)
        buildScreen()
    }

    private fun buildScreen() {
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.rgb(8, 13, 24))
        }

        val scroll = ScrollView(this)
        val content = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(22), dp(28), dp(22), dp(28))
        }

        val brandRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
        }
        val logo = TextView(this).apply {
            text = "F"
            textSize = 25f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(8, 13, 24))
            typeface = Typeface.DEFAULT_BOLD
            background = rounded(Color.rgb(72, 214, 198), 18)
            layoutParams = LinearLayout.LayoutParams(dp(48), dp(48))
        }
        val brandText = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(13), 0, 0, 0)
        }
        brandText.addView(text("FREEDOM CONNECT", 18f, Color.WHITE, true))
        brandText.addView(text("PRIVATE CONNECTION TOOL", 10f, Color.rgb(147, 162, 184), true))
        brandRow.addView(logo)
        brandRow.addView(brandText)
        content.addView(brandRow)

        val headline = text("Твой интернет.\nТвои правила.", 29f, Color.WHITE, true)
        headline.setPadding(0, dp(30), 0, dp(8))
        content.addView(headline)
        content.addView(text(
            "Выбери приложения, для которых будет подготовлена локальная VPN-служба.",
            14f, Color.rgb(147, 162, 184), false
        ))

        val statusCard = card()
        val statusColumn = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(18), dp(16), dp(18), dp(16))
        }
        statusColumn.addView(text("СОСТОЯНИЕ", 10f, Color.rgb(147, 162, 184), true))
        statusText = text("СЛУЖБА ВЫКЛЮЧЕНА", 15f, Color.WHITE, true)
        statusText.setPadding(0, dp(7), 0, dp(3))
        statusColumn.addView(statusText)
        statusColumn.addView(text(
            "Это тестовый этап. Перенаправление трафика и DPI-обход ещё не подключены.",
            12f, Color.rgb(147, 162, 184), false
        ))
        statusCard.addView(statusColumn)
        val statusParams = LinearLayout.LayoutParams(-1, -2)
        statusParams.topMargin = dp(24)
        content.addView(statusCard, statusParams)

        val section = text("ВЫБЕРИ ПРИЛОЖЕНИЯ", 11f, Color.rgb(147, 162, 184), true)
        section.setPadding(0, dp(26), 0, dp(10))
        content.addView(section)

        addAppCard(content, "discord", "Discord", "Голосовые каналы и чаты", "D", Color.rgb(105, 124, 255))
        addAppCard(content, "youtube", "YouTube", "Видео и трансляции", "▶", Color.rgb(255, 75, 75))
        addAppCard(content, "telegram", "Telegram", "Сообщения и звонки", "➤", Color.rgb(53, 166, 225))

        powerButton = MaterialButton(this).apply {
            text = "ВКЛЮЧИТЬ СЛУЖБУ"
            textSize = 14f
            isAllCaps = false
            cornerRadius = dp(16)
            setTextColor(Color.rgb(8, 13, 24))
            backgroundTintList = android.content.res.ColorStateList.valueOf(Color.rgb(72, 214, 198))
            setOnClickListener {
                if (vpnActive) stopVpn() else requestVpn()
            }
        }
        val powerParams = LinearLayout.LayoutParams(-1, dp(58))
        powerParams.topMargin = dp(22)
        content.addView(powerButton, powerParams)

        val footer = text(
            "FREEDOM CONNECT  •  ANDROID  •  PROTOTYPE",
            10f, Color.rgb(100, 116, 139), true
        )
        footer.gravity = Gravity.CENTER
        footer.setPadding(0, dp(22), 0, dp(4))
        content.addView(footer)

        scroll.addView(content)
        root.addView(scroll, LinearLayout.LayoutParams(-1, 0, 1f))
        setContentView(root)
    }

    private fun addAppCard(
        parent: LinearLayout,
        key: String,
        title: String,
        subtitle: String,
        glyph: String,
        accent: Int
    ) {
        val outer = card()
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(dp(14), dp(12), dp(14), dp(12))
        }
        val icon = TextView(this).apply {
            text = glyph
            textSize = 21f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
            background = rounded(accent, 14)
            layoutParams = LinearLayout.LayoutParams(dp(46), dp(46))
        }
        val labels = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(13), 0, 0, 0)
        }
        labels.addView(text(title, 16f, Color.WHITE, true))
        labels.addView(text(subtitle, 11f, Color.rgb(147, 162, 184), false))
        val toggle = SwitchMaterial(this).apply {
            isChecked = selected[key] == true
            setOnCheckedChangeListener { _, checked ->
                selected[key] = checked
                getSharedPreferences(PREFS, MODE_PRIVATE).edit().putBoolean(key, checked).apply()
            }
        }
        switches[key] = toggle
        row.addView(icon)
        row.addView(labels, LinearLayout.LayoutParams(0, -2, 1f))
        row.addView(toggle)
        outer.addView(row)
        val params = LinearLayout.LayoutParams(-1, -2)
        params.bottomMargin = dp(10)
        parent.addView(outer, params)
    }

    private fun requestVpn() {
        if (!selected.values.any { it }) {
            statusText.text = "ВЫБЕРИ ХОТЯ БЫ ОДНО ПРИЛОЖЕНИЕ"
            return
        }
        val prepareIntent = VpnService.prepare(this)
        if (prepareIntent != null) {
            startActivityForResult(prepareIntent, VPN_REQUEST_CODE)
        } else {
            startVpnService()
        }
    }

    @Deprecated("Deprecated in Android API, kept for minSdk compatibility")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode == VPN_REQUEST_CODE && resultCode == Activity.RESULT_OK) {
            startVpnService()
        } else if (requestCode == VPN_REQUEST_CODE) {
            statusText.text = "РАЗРЕШЕНИЕ VPN НЕ ПОЛУЧЕНО"
        }
    }

    private fun startVpnService() {
        val intent = Intent(this, FreedomVpnService::class.java).apply {
            action = FreedomVpnService.ACTION_START
            putExtra(FreedomVpnService.EXTRA_DISCORD, selected["discord"] == true)
            putExtra(FreedomVpnService.EXTRA_YOUTUBE, selected["youtube"] == true)
            putExtra(FreedomVpnService.EXTRA_TELEGRAM, selected["telegram"] == true)
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            ContextCompat.startForegroundService(this, intent)
        } else {
            startService(intent)
        }
        vpnActive = true
        statusText.text = "ТЕСТОВАЯ VPN-СЛУЖБА ЗАПУЩЕНА"
        powerButton.text = "ВЫКЛЮЧИТЬ СЛУЖБУ"
    }

    private fun stopVpn() {
        val intent = Intent(this, FreedomVpnService::class.java).apply {
            action = FreedomVpnService.ACTION_STOP
        }
        startService(intent)
        vpnActive = false
        statusText.text = "СЛУЖБА ВЫКЛЮЧЕНА"
        powerButton.text = "ВКЛЮЧИТЬ СЛУЖБУ"
    }

    private fun card(): MaterialCardView {
        return MaterialCardView(this).apply {
            radius = dp(18).toFloat()
            cardElevation = 0f
            setCardBackgroundColor(Color.rgb(17, 27, 43))
            strokeWidth = dp(1)
            setStrokeColor(Color.rgb(38, 54, 77))
        }
    }

    private fun text(value: String, size: Float, color: Int, bold: Boolean): TextView {
        return TextView(this).apply {
            text = value
            textSize = size
            setTextColor(color)
            if (bold) typeface = Typeface.DEFAULT_BOLD
        }
    }

    private fun rounded(color: Int, radius: Int): GradientDrawable {
        return GradientDrawable().apply {
            setColor(color)
            cornerRadius = dp(radius).toFloat()
        }
    }

    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()
}
