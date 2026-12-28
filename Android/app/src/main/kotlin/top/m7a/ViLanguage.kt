package top.m7a

import android.app.Activity
import android.app.Application
import android.content.Context
import android.content.Intent
import android.content.res.Configuration
import java.util.Locale

private const val PREFS = "vi_language"
private const val KEY_LANGUAGE = "language"

/** Ngôn ngữ của app; chỉ liệt kê ngôn ngữ có đủ chữ trong res/values*. */
internal enum class AppLanguage(val tag: String?) { SYSTEM(null), VIETNAMESE("vi"), CHINESE("zh-CN") }

internal fun Context.appLanguage(): AppLanguage {
    val saved = getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY_LANGUAGE, null)
    return AppLanguage.entries.firstOrNull { it.name == saved } ?: AppLanguage.SYSTEM
}

/** Context gốc cho Application, Activity và Service: mọi chữ lấy từ đó theo ngôn ngữ đã chọn. */
internal fun Context.withAppLanguage(): Context {
    val locale = Locale.forLanguageTag(appLanguage().tag ?: return this)
    Locale.setDefault(locale)
    return createConfigurationContext(Configuration().apply {
        fontScale = 0f // 0 = không đè cỡ chữ của hệ thống
        setLocale(locale)
    })
}

/** Khởi động lại cả tiến trình, vì danh mục phó bản và nhật ký đã nạp vẫn giữ ngôn ngữ cũ. */
internal fun Activity.changeAppLanguage(language: AppLanguage) {
    val saved = getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY_LANGUAGE, language.name).commit()
    if (!saved) return
    startActivity(Intent.makeRestartActivityTask(componentName))
    Runtime.getRuntime().exit(0)
}

class ViApplication : Application() {
    override fun attachBaseContext(base: Context) = super.attachBaseContext(base.withAppLanguage())
}
