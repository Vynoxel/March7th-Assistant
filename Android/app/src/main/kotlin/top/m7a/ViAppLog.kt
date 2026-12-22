package top.m7a

import android.content.Context

/**
 * Tiếng Việt cho các dòng nhật ký app tự ghi bằng tiếng Trung (TaskController.appLog).
 * Chỉ đổi chữ lúc hiển thị; file log và báo lỗi vẫn giữ nguyên văn (IssueReport dò theo tiếng Trung).
 * Dòng từ Python đã được android_vi_logs.py dịch trước khi tới đây.
 */
/** Mã kết quả TaskController ghi sau 「本轮结束：」. */
private val runResults = mapOf(
    "success" to "thành công",
    "stopped" to "đã dừng",
    "task_failed" to "có nhiệm vụ lỗi",
    "runtime_error" to "lỗi khi chạy",
)

private val rules: List<Pair<Regex, (MatchResult) -> String>> = listOf(
    Regex("""检测到非官方签名安装包(?:（(.*)）)?；安装包可能因下载损坏后重新签名或被二次打包""") to { m ->
        val detail = m.groupValues[1].replace("签名 ", "chữ ký ").replace("大小 ", "dung lượng ").replace(" 字节", " byte").replace("，", ", ")
        "Phát hiện bản cài có chữ ký không chính thức" + (if (detail.isEmpty()) "" else " ($detail)") +
            "; file cài đặt có thể bị hỏng khi tải rồi ký lại, hoặc bị đóng gói lại"
    },
    Regex("""未能读取当前安装包签名证书""") to { _ -> "Không đọc được chứng chỉ chữ ký của bản đang cài" },
    Regex("""Python 启动与资源准备耗时 (\d+) ms""") to { m -> "Khởi động Python và chuẩn bị tài nguyên mất ${m.groupValues[1]} ms" },
    Regex("""设备端服务启动耗时 (\d+) ms""") to { m -> "Khởi động dịch vụ trên thiết bị mất ${m.groupValues[1]} ms" },
    Regex("""网页云游戏任务已恢复继续执行""") to { _ -> "Nhiệm vụ game đám mây bản web đã tiếp tục chạy" },
    Regex("""恢复检查完成时应用已不在前台或已锁屏（(.*)），继续保持暂停""") to { m -> "Kiểm tra khôi phục xong nhưng app không còn ở phía trước hoặc đã khóa màn hình (${m.groupValues[1]}), tiếp tục tạm dừng" },
    Regex("""恢复检查中途再次离开前台或锁屏（(.*)），已重新暂停并释放输入""") to { m -> "Đang kiểm tra khôi phục thì lại rời app hoặc khóa màn hình (${m.groupValues[1]}), đã tạm dừng lại và nhả thao tác nhập" },
    Regex("""网页云游戏任务已暂停（(.*)），所有键鼠输入已立即释放""") to { m -> "Nhiệm vụ game đám mây bản web đã tạm dừng (${m.groupValues[1]}), mọi thao tác phím chuột đã được nhả ngay" },
    Regex("""WebView 渲染进程已退出（(.*)）""") to { m -> "Tiến trình hiển thị của WebView đã thoát (${m.groupValues[1]})" },
    Regex("""(.*)；预检结果暂不确定，将通过首次正式连接最终确认""", RegexOption.DOT_MATCHES_ALL) to { m -> "${m.groupValues[1]}; kết quả kiểm tra trước chưa chắc chắn, sẽ xác nhận ở lần kết nối chính thức đầu tiên" },
    Regex("""任务执行失败：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m -> "Chạy nhiệm vụ thất bại: ${m.groupValues[1]}" },
    Regex("""启动设备端服务：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m -> "Khởi động dịch vụ trên thiết bị: ${m.groupValues[1]}" },
    Regex("""启动电池与后台环境：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m -> "Môi trường pin và chạy nền lúc khởi động: ${m.groupValues[1]}" },
    Regex("""任务开始时应用在前台""") to { _ -> "Lúc bắt đầu nhiệm vụ, app đang mở" },
    Regex("""任务开始时应用在后台""") to { _ -> "Lúc bắt đầu nhiệm vụ, app đang chạy nền" },
    Regex("""本轮结束：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m -> "Kết thúc lượt: ${runResults[m.groupValues[1]] ?: m.groupValues[1]}" },
    Regex("""任务清理未确认：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m -> "Chưa xác nhận dọn dẹp nhiệm vụ: ${m.groupValues[1]}" },
    Regex("""Shizuku 服务停止了（Binder 已断开）""") to { _ -> "Dịch vụ Shizuku đã dừng (Binder bị ngắt)" },
    Regex("""已完成上次运行的音频恢复检查""") to { _ -> "Đã kiểm tra khôi phục âm thanh của lần chạy trước" },
    Regex("""上次运行的音频恢复仍待确认：(.*)""", RegexOption.DOT_MATCHES_ALL) to { m ->
        "Chưa xác nhận khôi phục âm thanh của lần chạy trước: ${m.groupValues[1]}"
    },
    Regex("""任务进度无法解析，体力计划保持不变""") to { _ -> "Không đọc được tiến độ nhiệm vụ, giữ nguyên kế hoạch thể lực" },
    Regex("""(应用返回前台|应用进入后台)(?:，后台停留 (\d+) 秒)?，任务状态：([^，]*)(?:，当前步骤：(.*))?""") to { m ->
        val (event, seconds, phase, step) = m.destructured
        buildString {
            append(if (event == "应用返回前台") "App quay lại màn hình chính" else "App chuyển xuống nền")
            if (seconds.isNotEmpty()) append(", đã ở nền $seconds giây")
            append(", trạng thái nhiệm vụ: $phase")
            if (step.isNotEmpty()) append(", bước hiện tại: $step")
        }
    },
)

internal fun viAppLog(message: String): String {
    for ((regex, render) in rules) {
        regex.matchEntire(message)?.let { return render(it) }
    }
    return message
}

internal fun LogEntry.viDisplay(context: Context): LogEntry =
    if (context.resources.configuration.locales[0].language != "vi") this
    else viAppLog(message).let { if (it === message) this else copy(message = it) }
