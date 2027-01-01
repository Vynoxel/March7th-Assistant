package top.m7a.ui

import androidx.activity.compose.LocalActivity
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.size
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Icon
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import top.m7a.AppLanguage
import top.m7a.R
import top.m7a.appLanguage
import top.m7a.changeAppLanguage

/** Chọn ngôn ngữ của app. Đổi xong app khởi động lại nên bị khóa khi nhiệm vụ đang chạy. */
@Composable
internal fun ViLanguageRow(busy: Boolean) {
    val activity = LocalActivity.current
    val context = LocalContext.current
    val current = remember { context.appLanguage() }
    var menu by remember { mutableStateOf(false) }
    SettingRow(
        tr(R.string.settings_vi_language),
        icon = M7Icons.Web,
        summary = tr(if (busy) R.string.settings_vi_language_busy else R.string.settings_vi_language_summary),
        enabled = !busy,
        onClick = { menu = true },
        trailing = {
            Box {
                OutlinedButton({ menu = true }, enabled = !busy, contentPadding = PaddingValues(start = 12.dp, end = 6.dp)) {
                    Text(languageLabel(current), maxLines = 1)
                    Icon(M7Icons.ExpandMore, null, Modifier.size(18.dp))
                }
                DropdownMenu(menu && !busy, { menu = false }) {
                    for (language in AppLanguage.entries) {
                        DropdownMenuItem(
                            text = { Text(languageLabel(language)) },
                            onClick = {
                                menu = false
                                if (language != current) activity?.changeAppLanguage(language)
                            },
                            leadingIcon = {
                                if (language == current) Icon(M7Icons.Check, null) else Spacer(Modifier.size(24.dp))
                            },
                        )
                    }
                }
            }
        },
    )
}

/** Tên ngôn ngữ luôn viết bằng chính ngôn ngữ đó, để lỡ chọn nhầm vẫn tìm được đường quay lại. */
@Composable
private fun languageLabel(language: AppLanguage): String = when (language) {
    AppLanguage.SYSTEM -> tr(R.string.settings_vi_language_system)
    AppLanguage.VIETNAMESE -> "Tiếng Việt"
    AppLanguage.CHINESE -> "简体中文"
}
