"""Tiếng Việt cho các dòng nhật ký Android viết thẳng bằng tiếng Trung (không qua bản dịch .po).

android_task._TaskLog chỉ dùng hàm translate() cho dòng hiện trên trang «Nhật ký» khi app chạy
tiếng Việt; lý do lỗi lưu lại và chẩn đoán vẫn giữ nguyên tiếng Trung.
Mỗi mục: mẫu tiếng Trung -> mẫu tiếng Việt, {tên} là phần thay đổi (số, lỗi...), khớp theo tên.
"""
import re

_TABLE = {
    # android_task.py
    "已保存出错时的游戏画面 {n} 张，UID 已遮挡。需要反馈时，点「反馈」一键上报":
        "Đã lưu {n} ảnh màn hình game lúc lỗi, UID đã được che. Nếu cần báo lỗi, bấm «Phản hồi» để báo cáo một chạm",
    "为保护账号隐私，已跳过保存 {n} 张登录或验证页面截图":
        "Để bảo vệ quyền riêng tư tài khoản, đã bỏ qua {n} ảnh chụp trang đăng nhập hoặc xác minh",
    "OCR 运行时就绪，用时 {s} 秒": "Môi trường OCR đã sẵn sàng, mất {s} giây",
    "已创建 1280×720 虚拟屏，display {d}": "Đã tạo màn hình ảo 1280×720, display {d}",
    "游戏画面就绪，用时 {s} 秒": "Hình ảnh game đã sẵn sàng, mất {s} giây",
    "出错时的游戏画面未能保存：{e}": "Không lưu được ảnh màn hình game lúc lỗi: {e}",
    "其中 {n} 张没能用文字识别复查，只遮了固定位置，发出去之前请点开看一眼":
        "Trong đó {n} ảnh không kiểm tra lại được bằng nhận dạng chữ, chỉ che ở vị trí cố định, hãy mở ra xem trước khi gửi",
    "本轮未取得可用的整屏游戏画面，无法保存出错截图":
        "Lượt này không lấy được ảnh toàn màn hình game dùng được, không thể lưu ảnh lỗi",
    "设备服务断连诊断未能取得：{e}": "Không lấy được chẩn đoán mất kết nối dịch vụ thiết bị: {e}",
    "设备端服务不支持保持系统唤醒": "Dịch vụ trên thiết bị không hỗ trợ giữ hệ thống thức",
    "任务已停止": "Nhiệm vụ đã dừng",
    "未能把任务进度交回 App：{e}": "Không gửi được tiến độ nhiệm vụ về app: {e}",
    "已静音游戏，任务结束后恢复": "Đã tắt tiếng game, sẽ bật lại khi nhiệm vụ kết thúc",
    "未能设置游戏静音：{e}": "Không tắt tiếng game được: {e}",
    "设备端连接结束：{e}": "Kết nối với dịch vụ trên thiết bị đã kết thúc: {e}",
    "未能保持系统唤醒：{e}": "Không giữ được hệ thống thức: {e}",
    "系统设置里游戏的声音已被关闭，小助手不会改动它":
        "Âm thanh của game đã bị tắt trong cài đặt hệ thống, trợ lý sẽ không thay đổi nó",
    "这台设备暂不支持关闭屏幕，将保持亮屏继续任务：{e}":
        "Thiết bị này chưa hỗ trợ tắt màn hình, sẽ giữ màn hình sáng và tiếp tục nhiệm vụ: {e}",
    "已关闭实体面板，保持系统唤醒": "Đã tắt màn hình, hệ thống vẫn được giữ thức",
    "设备未关闭屏幕，将保持亮屏继续任务": "Thiết bị không tắt màn hình, sẽ giữ màn hình sáng và tiếp tục nhiệm vụ",
    "游戏音频恢复仍待确认：{e}": "Chưa xác nhận được việc bật lại âm thanh game: {e}",
    # module/game/adb_cloud*.py
    "ADB 云 App 退出后没有回到大厅，改为直接关闭云 App":
        "App cloud không quay về sảnh sau khi thoát, chuyển sang đóng thẳng app cloud",
    "ADB 云 App 暂时无法发送返回键，改为直接关闭云 App":
        "Tạm thời không gửi được phím quay lại cho app cloud, chuyển sang đóng thẳng app cloud",
    "ADB 云 App 没有出现退出确认，改为直接关闭云 App":
        "App cloud không hiện xác nhận thoát, chuyển sang đóng thẳng app cloud",
    "收到停止指令，直接关闭云 App": "Nhận được lệnh dừng, đóng thẳng app cloud",
    "ADB 云 App 没能正常退出云游戏，改为直接关闭云 App：{e}":
        "App cloud không thoát cloud game bình thường được, chuyển sang đóng thẳng app cloud: {e}",
    "ADB 云 App 已点按{t}": "App cloud: đã bấm {t}",
    "ADB 云 App 从排队界面回退到大厅（{d}）": "App cloud quay từ màn hình xếp hàng về sảnh ({d})",
    "ADB 云 App 已退出云游戏": "App cloud đã thoát cloud game",
    "ADB 云 App 排队进度：{p}": "Tiến độ xếp hàng cloud: {p}",
    "ADB 云 App 仍在排队：{p}": "Vẫn đang xếp hàng cloud: {p}",
    "ADB 云 App 仍在排队，等待进度更新": "Vẫn đang xếp hàng cloud, chờ cập nhật tiến độ",
    # module/game/adb_frame_health.py, adb_ready.py
    "后台虚拟屏已有新帧，继续确认游戏画面": "Màn hình ảo ở nền đã có khung hình mới, tiếp tục xác nhận hình ảnh game",
    "检测到小助手进程停顿约 {s} 秒（{d}），疑似在后台被系统省电策略冻结":
        "Phát hiện tiến trình trợ lý bị đứng khoảng {s} giây ({d}), có thể bị chính sách tiết kiệm pin của hệ thống đóng băng ở nền",
    "ADB 启动超时归因为后台进程冻结：{d}": "Quá thời gian khởi động do tiến trình bị đóng băng ở nền: {d}",
    "已连续点按标题进入界面 {n} 次（约 {s} 秒）仍未进入游戏，可能是系统拦截了模拟点按或游戏弹出提示":
        "Đã bấm liên tục vào màn hình tiêu đề {n} lần (khoảng {s} giây) mà vẫn chưa vào game, có thể hệ thống đã chặn thao tác bấm giả lập hoặc game hiện thông báo",
    "已识别到标题文字「{t}」，但 1:1 模板持续失配（{d}），画面可能被系统或游戏助手缩放/降分辨率":
        "Đã nhận dạng được chữ tiêu đề «{t}», nhưng mẫu 1:1 liên tục không khớp ({d}), hình ảnh có thể bị hệ thống hoặc trợ lý game co giãn/giảm độ phân giải",
    "检测到游戏正在下载或校验更新资源{p}，继续等待更新完成":
        "Phát hiện game đang tải hoặc kiểm tra tài nguyên cập nhật{p}, tiếp tục chờ cập nhật xong",
    "检测到小助手在后台停顿累计约 {a} 秒，实际有效等待仅 {b} 秒，已追加一次 {c} 秒解冻恢复窗口":
        "Phát hiện trợ lý bị đứng ở nền tổng cộng khoảng {a} giây, thời gian chờ thực tế chỉ {b} giây, đã cộng thêm một lần {c} giây để chờ phục hồi",
    "检测到应用从后台停顿恢复，当前游戏已就绪（{d}），继续执行任务":
        "Phát hiện app đã phục hồi sau khi bị đứng ở nền, game đã sẵn sàng ({d}), tiếp tục nhiệm vụ",
    # module/game/adb_transport.py
    "ADB 设备端服务 {p} 未在限时内退出": "Dịch vụ trên thiết bị {p} không thoát trong thời hạn",
    "ADB 服务端由 {p} 启动": "Dịch vụ ADB được khởi động bởi {p}",
    "ADB 设备端 JAR 不支持运行保活，请更新或重新构建 JAR":
        "JAR của dịch vụ trên thiết bị không hỗ trợ giữ thức, hãy cập nhật hoặc build lại JAR",
    "已请求 Android 在 ADB 会话期间保持唤醒": "Đã yêu cầu Android giữ thức trong phiên ADB",
    "未能请求 Android 保持唤醒：{e}": "Không yêu cầu được Android giữ thức: {e}",
    "正在请求唤醒 Android 设备": "Đang yêu cầu đánh thức thiết bị Android",
    "ADB 设备端版本不匹配，重新推送 JAR": "Phiên bản dịch vụ trên thiết bị không khớp, đẩy lại JAR",
    "Android 设备已唤醒": "Thiết bị Android đã được đánh thức",
    "无法读取 Android 唤醒状态，已发送唤醒指令，继续按游戏画面确认":
        "Không đọc được trạng thái thức của Android, đã gửi lệnh đánh thức, tiếp tục xác nhận theo hình ảnh game",
    # module/, tasks/, utils/: log lines the Android app can show (taken from their log calls)
    '配置暂时无法写入，本次使用已读取的设置：{a}':
        'Tạm thời không ghi được cấu hình, lần này dùng cài đặt đã đọc: {a}',
    '本账号的部分合并通知未能保存':
        'Không lưu được một phần thông báo gộp của tài khoản này',
    '无法保存总览读数 {a}，本次任务继续':
        'Không lưu được số liệu tổng quan {a}, nhiệm vụ vẫn tiếp tục',
    'ADB 看门狗 {a}：{b}':
        'ADB watchdog {a}: {b}',
    '检测到游戏隐藏任务滞留在其他屏幕，已在原虚拟屏重新启动游戏':
        'Phát hiện tác vụ ẩn của game kẹt ở màn hình khác, đã khởi động lại game trên màn hình ảo cũ',
    'ADB 虚拟屏取帧耗时异常（{a}s > {b}s），已丢弃可能过期的画面':
        'ADB lấy khung hình màn hình ảo chậm bất thường ({a}s > {b}s), đã bỏ khung hình có thể đã cũ',
    '云 App 此前已在其他屏幕运行（非串流），已自动冷启动到后台虚拟屏':
        'App cloud trước đó đang chạy ở màn hình khác (không stream), đã tự khởi động lại vào màn hình ảo ở nền',
    '检测到云游戏大厅排版异常且缺少免费时长信息，已在后台虚拟屏重新冷启动云 App':
        'Phát hiện bố cục sảnh cloud game bất thường và thiếu thông tin thời gian miễn phí, đã khởi động lại app cloud trong màn hình ảo ở nền',
    'Android 游戏窗口已消失，已在原虚拟屏重新启动星铁':
        'Cửa sổ game Android đã biến mất, đã khởi động lại Star Rail trên màn hình ảo cũ',
    '后台虚拟屏画面持续异常，已尝试一次焦点恢复，继续等待游戏画面':
        'Hình ảnh màn hình ảo ở nền bất thường kéo dài, đã thử khôi phục tiêu điểm một lần, tiếp tục chờ hình ảnh game',
    '关闭云·星穹铁道 App 失败：{a}':
        'Không đóng được app Cloud Star Rail: {a}',
    'ADB 云 App 从排队界面回退到大厅（attempts={a}，summary={b}）':
        'App cloud quay từ màn hình xếp hàng về sảnh (attempts={a}, summary={b})',
    '检测到小助手进程停顿约 {a} 秒（阶段={b}，应用状态={c}），疑似在后台被系统省电策略冻结':
        'Tiến trình trợ lý bị đứng khoảng {a} giây (giai đoạn={b}, trạng thái app={c}), có thể bị chế độ tiết kiệm pin của hệ thống đóng băng khi chạy nền',
    '已识别到标题文字「{a}」，但 1:1 模板持续失配（得分={b}，缩放后最佳={c}@{d}，清晰度={e}/{f}），画面可能被系统或游戏助手缩放/降分辨率':
        'Đã nhận ra chữ tiêu đề «{a}» nhưng mẫu 1:1 liên tục không khớp (điểm={b}, tốt nhất sau co giãn={c}@{d}, độ nét={e}/{f}), hình ảnh có thể bị hệ thống hoặc trợ lý game co giãn/hạ độ phân giải',
    '检测到游戏登录网络异常提示（{a}），已点按确认尝试恢复（{b}/{c}）':
        'Phát hiện thông báo lỗi mạng khi đăng nhập game ({a}), đã bấm xác nhận để thử khôi phục ({b}/{c})',
    'ADB 已点按{a}列车补给':
        'ADB đã bấm {a} Chứng Nhận Tiếp Tế Đội Tàu',
    'ADB 已点按标题进入':
        'ADB đã bấm vào màn hình tiêu đề',
    '游戏退出确认已关闭，游戏画面恢复，继续运行':
        'Đã đóng hộp xác nhận thoát game, hình ảnh game đã trở lại, tiếp tục chạy',
    '检测到游戏退出确认，已尝试取消（{a}/3）':
        'Phát hiện hộp xác nhận thoát game, đã thử hủy ({a}/3)',
    'SDK 窗口分类=login_form（检测到登录或安全验证页面），不发送自动点击':
        'Phân loại cửa sổ SDK=login_form (phát hiện trang đăng nhập hoặc xác minh bảo mật), không tự bấm',
    'SDK 窗口分类=auto_loading（自动登录或加载中），继续等待完成':
        'Phân loại cửa sổ SDK=auto_loading (đang tự đăng nhập hoặc đang tải), tiếp tục chờ',
    'SDK 窗口分类=unknown_static（静止约 {a}s / 持续 {b}s），中止等待':
        'Phân loại cửa sổ SDK=unknown_static (đứng yên khoảng {a}s / kéo dài {b}s), dừng chờ',
    'ADB 设备端请求 {a} 在超期停顿后读回已到达的响应 (timeout={b}s, mono={c}s, wall={d}s)':
        'ADB: yêu cầu {a} tới thiết bị đã đọc được phản hồi sau khi bị đứng quá hạn (timeout={b}s, mono={c}s, wall={d}s)',
    'ADB 设备端请求 {a} 超过时限才回包，已多等读完 (timeout={b}s+{c}s, mono={d}s, wall={e}s)':
        'ADB: yêu cầu {a} tới thiết bị trả về quá hạn, đã chờ thêm để đọc hết (timeout={b}s+{c}s, mono={d}s, wall={e}s)',
    '将在{a}秒后开始执行系统操作：{b}':
        'Sẽ thực hiện thao tác hệ thống sau {a} giây: {b}',
    '执行系统操作：{a}':
        'Thực hiện thao tác hệ thống: {a}',
    '指定的路径无效或不存在：{a}':
        'Đường dẫn không hợp lệ hoặc không tồn tại: {a}',
    '激活窗口时发生错误：{a}':
        'Lỗi khi kích hoạt cửa sổ: {a}',
    '执行系统操作时发生错误：{a}, 错误：{b}':
        'Lỗi khi thực hiện thao tác hệ thống: {a}, lỗi: {b}',
    '启动脚本时发生错误：{a}':
        'Lỗi khi chạy script: {a}',
    '已启动PowerShell脚本：{a}':
        'Đã chạy script PowerShell: {a}',
    '已启动Batch脚本：{a}':
        'Đã chạy script Batch: {a}',
    '已启动可执行文件：{a}':
        'Đã chạy file thực thi: {a}',
    '不支持的文件类型：{a}':
        'Loại file không được hỗ trợ: {a}',
    '截图为空，无法计算 RGB 占比':
        'Ảnh chụp trống, không tính được tỉ lệ RGB',
    '当前截图为灰度图，无法按 RGB 计算占比':
        'Ảnh chụp hiện tại là ảnh xám, không tính được tỉ lệ RGB',
    '未找到有效的 crop 区域，截图未修改':
        'Không tìm thấy vùng cắt hợp lệ, ảnh chụp giữ nguyên',
    '寻找图片出错：{a}':
        'Lỗi khi tìm ảnh: {a}',
    '寻找图片并计数出错：{a}':
        'Lỗi khi tìm và đếm ảnh: {a}',
    'OCR识别失败：{a}':
        'Nhận dạng chữ (OCR) thất bại: {a}',
    'YOLO input_size={a}x{b} 与模型输入尺寸 {c}x{d} 不一致，已自动使用模型输入尺寸':
        'YOLO input_size={a}x{b} khác kích thước đầu vào của model {c}x{d}, đã tự dùng kích thước của model',
    'YOLO查找出错：{a}':
        'Lỗi khi tìm bằng YOLO: {a}',
    '无效的 crop 格式，已跳过: index={a}, crop={b}':
        'Định dạng vùng cắt không hợp lệ, đã bỏ qua: index={a}, crop={b}',
    '无效的 crop 区域，已跳过: index={a}, crop={b}':
        'Vùng cắt không hợp lệ, đã bỏ qua: index={a}, crop={b}',
    '截图失败：{a}':
        'Chụp màn hình thất bại: {a}',
    '点击目标 {a} 时截图已过期（{b}s >= {c}s），放弃本次点击等待重新识别':
        'Ảnh chụp đã cũ khi bấm {a} ({b}s >= {c}s), bỏ lần bấm này, chờ nhận dạng lại',
    '点击目标 {a}：慢识别后已通过新帧一致性复核，放行点击（旧帧年龄={b}s，整体变化率={c}，局部变化率={d}）':
        'Bấm {a}: nhận dạng chậm nhưng khung hình mới vẫn khớp, cho phép bấm (tuổi khung cũ={b}s, tỉ lệ thay đổi toàn ảnh={c}, cục bộ={d})',
    '{a}，后台模式暂时无法截图和操作，最多等待 {b} 秒{c}':
        '{a}, chế độ nền tạm thời không chụp và thao tác được, chờ tối đa {b} giây{c}',
    '游戏窗口已恢复，继续执行':
        'Cửa sổ game đã trở lại, tiếp tục',
    '后台输入清理失败：{a}':
        'Dọn thao tác nhập ở nền thất bại: {a}',
    '恢复光标位置失败：{a}':
        'Khôi phục vị trí con trỏ thất bại: {a}',
    '无法显示后台输入提示：{a}':
        'Không hiện được gợi ý thao tác nền: {a}',
    '游戏未及时处理鼠标输入（可能正在加载），已释放本次输入，等待界面确认后重试':
        'Game chưa kịp xử lý chuột (có thể đang tải), đã nhả thao tác này, chờ xác nhận giao diện rồi thử lại',
    '无法启用鼠标保护，改为等待鼠标空闲：{a}':
        'Không bật được bảo vệ chuột, chuyển sang chờ chuột rảnh: {a}',
    '鼠标保护已结束，已释放本次按住状态，请检查界面后继续':
        'Bảo vệ chuột đã kết thúc, đã nhả trạng thái giữ, hãy kiểm tra giao diện rồi tiếp tục',
    '鼠标保护到期后的输入清理失败：{a}':
        'Dọn thao tác nhập sau khi hết bảo vệ chuột thất bại: {a}',
    '{a}结束，但系统未允许恢复原窗口':
        '{a} đã xong nhưng hệ thống không cho khôi phục cửa sổ cũ',
    '后台鼠标手势已中断：{a}；已释放输入，等待界面确认后重试':
        'Thao tác chuột nền bị ngắt: {a}; đã nhả thao tác, chờ xác nhận giao diện rồi thử lại',
    'Bark 通知发送失败':
        'Gửi thông báo Bark thất bại',
    '自定义通知发送失败':
        'Gửi thông báo tùy chỉnh thất bại',
    '钉钉通知发送失败':
        'Gửi thông báo DingTalk thất bại',
    'Discord 通知发送失败':
        'Gửi thông báo Discord thất bại',
    'Go-cqhttp 通知发送失败':
        'Gửi thông báo Go-cqhttp thất bại',
    'Gotify 通知发送失败':
        'Gửi thông báo Gotify thất bại',
    "无效的 chat_type: {a}，使用默认值 '1'":
        "chat_type không hợp lệ: {a}, dùng mặc định '1'",
    'KOOK图片发送失败: {a}':
        'Gửi ảnh KOOK thất bại: {a}',
    'KOOK图片处理失败: {a}':
        'Xử lý ảnh KOOK thất bại: {a}',
    '暂不支持的通知方式: {a}，已跳过':
        'Chưa hỗ trợ kiểu thông báo: {a}, đã bỏ qua',
    '刷新通知渠道失败：{a}':
        'Làm mới kênh thông báo thất bại: {a}',
    '{a} 通知初始化失败: {b}':
        'Khởi tạo thông báo {a} thất bại: {b}',
    'MeoW3 通知发送失败':
        'Gửi thông báo MeoW3 thất bại',
    '通知被过滤（级别：{a}，过滤器：{b}）':
        'Thông báo bị lọc (mức: {a}, bộ lọc: {b})',
    '内容: {a}':
        'Nội dung: {a}',
    '图片合并失败: {a}':
        'Ghép ảnh thất bại: {a}',
    '图片压缩失败: {a}':
        'Nén ảnh thất bại: {a}',
    '准备发送 {a} 通知（级别：{b}，图片：{c}）':
        'Chuẩn bị gửi thông báo {a} (mức: {b}, ảnh: {c})',
    '图片读取失败: {a}':
        'Đọc ảnh thất bại: {a}',
    '{a} 通知发送完成':
        'Đã gửi xong thông báo {a}',
    '图片解析失败: {a}':
        'Phân tích ảnh thất bại: {a}',
    'Pushdeer 通知发送失败':
        'Gửi thông báo Pushdeer thất bại',
    'Pushplus 通知发送失败':
        'Gửi thông báo Pushplus thất bại',
    'Qmsg 通知发送失败':
        'Gửi thông báo Qmsg thất bại',
    '推送结果未保存（{a}）':
        'Không lưu được kết quả gửi thông báo ({a})',
    'ServerChan3 通知发送失败':
        'Gửi thông báo ServerChan3 thất bại',
    'Server酱·Turbo 通知发送失败':
        'Gửi thông báo ServerChan Turbo thất bại',
    'Webhook 通知发送成功':
        'Gửi thông báo Webhook thành công',
    'Webhook 通知发送超时':
        'Gửi thông báo Webhook quá thời gian',
    'Webhook 通知发送失败':
        'Gửi thông báo Webhook thất bại',
    '无法解析 headers JSON，将使用空 headers':
        'Không đọc được JSON headers, sẽ dùng headers rỗng',
    'Windows 通知发送失败：{a}':
        'Gửi thông báo Windows thất bại: {a}',
    'DML 预热完成，耗时 {a} 秒':
        'Làm nóng DML xong, mất {a} giây',
    '可用内存不足，正在从 OpenVINO 降级到 ONNXRuntime(CPU)...':
        'Không đủ bộ nhớ trống, đang hạ từ OpenVINO xuống ONNXRuntime(CPU)...',
    '已因内存不足切换到 ONNXRuntime(CPU) 模式':
        'Đã chuyển sang ONNXRuntime(CPU) do thiếu bộ nhớ',
    'OpenVINO 内存回收：正在重新初始化 OCR 实例...':
        'Thu hồi bộ nhớ OpenVINO: đang khởi tạo lại OCR...',
    'OpenVINO OCR 实例已重新初始化':
        'Đã khởi tạo lại OCR OpenVINO',
    '已自动切换 OCR 加速模式为 CPU':
        'Đã tự chuyển chế độ tăng tốc OCR sang CPU',
    '已降级到 CPU 模式':
        'Đã hạ xuống chế độ CPU',
    'OCR 重试 {a} 次后仍失败: {b}':
        'OCR vẫn lỗi sau {a} lần thử: {b}',
    '可用物理内存不足：{a} GB < {b} GB':
        'Không đủ RAM trống: {a} GB < {b} GB',
    '检查内存失败：{a}':
        'Kiểm tra bộ nhớ thất bại: {a}',
    '检查 Windows 版本失败：{a}，将关闭 DML':
        'Kiểm tra phiên bản Windows thất bại: {a}, sẽ tắt DML',
    '当前环境不满足 OpenVINO CPU 要求，已回退到 ONNXRuntime(CPU): {a}':
        'Môi trường không đáp ứng yêu cầu CPU của OpenVINO, đã quay về ONNXRuntime(CPU): {a}',
    'DML 模式多次失败，尝试降级到 CPU 模式...':
        'DML lỗi nhiều lần, thử hạ xuống chế độ CPU...',
    '获取配置失败：{a}，将使用默认设置':
        'Đọc cấu hình thất bại: {a}, sẽ dùng cài đặt mặc định',
    '保存配置失败：{a}':
        'Lưu cấu hình thất bại: {a}',
    '当前环境不支持 ONNXRuntime(DirectML)，已回退到 CPU 模式':
        'Môi trường không hỗ trợ ONNXRuntime(DirectML), đã quay về chế độ CPU',
    '强制使用 CPU 模式初始化 OCR':
        'Bắt buộc khởi tạo OCR ở chế độ CPU',
    '强制使用 ONNXRuntime(CPU) 初始化 OCR':
        'Bắt buộc khởi tạo OCR bằng ONNXRuntime(CPU)',
    '初始化OCR失败：{a}':
        'Khởi tạo OCR thất bại: {a}',
    '清理OCR资源失败：{a}':
        'Dọn tài nguyên OCR thất bại: {a}',
    'CPU 模式执行成功':
        'Chạy chế độ CPU thành công',
    'DML 预热耗时 {a}s 超过上限 {b}s，判定 DML 不可用，降级到 CPU 模式':
        'Làm nóng DML mất {a}s, quá giới hạn {b}s, coi như DML không dùng được, hạ xuống CPU',
    'OCR 推理耗时较长：{a}s（线程CPU={b}，引擎={c}，尺寸={d}）':
        'OCR xử lý lâu: {a}s (CPU luồng={b}, engine={c}, kích thước={d})',
    'OCR 执行耗时 {a}s 超过阈值 {b}s（连续 {c}/{d} 次）':
        'OCR mất {a}s, quá ngưỡng {b}s (liên tiếp {c}/{d} lần)',
    '未检测到 OpenVINO，已回退到 ONNXRuntime(CPU)':
        'Không tìm thấy OpenVINO, đã quay về ONNXRuntime(CPU)',
    '未知 OCR 模式 {a}，已回退为自动模式':
        'Chế độ OCR không xác định {a}, đã quay về chế độ tự động',
    'DML 预热失败: {a}，降级到 CPU 模式':
        'Làm nóng DML thất bại: {a}, hạ xuống chế độ CPU',
    'DML 连续 {a} 次过慢，降级到 CPU 模式...':
        'DML chậm liên tiếp {a} lần, hạ xuống chế độ CPU...',
    '已切换到 CPU 模式':
        'Đã chuyển sang chế độ CPU',
    'OCR 执行出现编码错误，正在重试 ({a}/{b})':
        'OCR gặp lỗi mã hóa ký tự, đang thử lại ({a}/{b})',
    'OpenVINO 执行失败: {a}，尝试降级到 ONNXRuntime...':
        'OpenVINO chạy lỗi: {a}, thử hạ xuống ONNXRuntime...',
    'CPU 模式仍然失败: {a}':
        'Chế độ CPU vẫn lỗi: {a}',
    'OCR 执行出现 ONNX 错误: {a}，直接降级到 CPU 模式...':
        'OCR gặp lỗi ONNX: {a}, hạ thẳng xuống chế độ CPU...',
    '已切换到 ONNXRuntime 模式':
        'Đã chuyển sang chế độ ONNXRuntime',
    'ONNXRuntime 模式仍然失败: {a}':
        'Chế độ ONNXRuntime vẫn lỗi: {a}',
    '检测到开拓任务前情提要弹窗，已点击稍后再看':
        'Phát hiện popup tóm tắt nhiệm vụ Khai Phá, đã bấm «Xem sau»',
    '{a}未能确认关闭，已停止本次收尾':
        '{a} chưa xác nhận đóng được, đã dừng phần dọn dẹp lần này',
    '检测到疑似监控悬浮窗文字：{a}，这可能导致界面识别失败':
        'Phát hiện chữ có vẻ từ lớp phủ theo dõi: {a}, có thể làm nhận dạng giao diện thất bại',
    '建议关闭帧率/硬件监控悬浮窗（如 FPS、CPU、GPU、RTSS、Afterburner 等）后重试':
        'Nên tắt lớp phủ theo dõi FPS/phần cứng (FPS, CPU, GPU, RTSS, Afterburner...) rồi thử lại',
    '未识别出任何界面，请确保游戏画面干净，按ESC后重试':
        'Không nhận ra giao diện nào, hãy để hình ảnh game sạch, bấm ESC rồi thử lại',
    '当前界面：未知':
        'Giao diện hiện tại: không xác định',
    '请关闭帧率监控HUD、微星小飞机、游戏加加、HDR或N卡游戏滤镜等等任何可能影响游戏画面的软件':
        'Hãy tắt HUD theo dõi FPS, MSI Afterburner, GamePP, HDR, bộ lọc game NVIDIA hay bất kỳ phần mềm nào có thể ảnh hưởng hình ảnh game',
    '你可以通过 工具箱-游戏截图 判断当前游戏画面是否被正确获取':
        'Có thể dùng Hộp công cụ - Chụp màn hình game để xem hình ảnh game có được lấy đúng không',
    '当前界面：{a}':
        'Giao diện hiện tại: {a}',
    '配置文件解析失败：{a}':
        'Đọc file cấu hình thất bại: {a}',
    '使用云·星穹铁道请确保网络正常，浏览器能正常加载游戏画面':
        'Dùng Cloud Star Rail thì cần mạng ổn định và trình duyệt tải được hình ảnh game',
    '切换到：{a}':
        'Chuyển sang: {a}',
    '切换到 {a} 超时，执行超时操作后重新检测':
        'Chuyển sang {a} quá thời gian, xử lý quá hạn rồi kiểm tra lại',
    '切换到 {a} 超时，准备重试':
        'Chuyển sang {a} quá thời gian, chuẩn bị thử lại',
    '停止前释放后台输入失败：{a}':
        'Nhả thao tác nền trước khi dừng thất bại: {a}',
    '日志文件暂时无法写入，本次继续输出到控制台：{a}':
        'Tạm thời không ghi được file log, lần này vẫn in ra console: {a}',
    '已校验新位置，旧副本暂时无法清理：{a} ({b})':
        'Đã kiểm tra vị trí mới, tạm thời chưa dọn được bản cũ: {a} ({b})',
    '本次运行进度未能保存':
        'Không lưu được tiến độ lần chạy này',
    '本次运行记录未能写入，任务继续':
        'Không ghi được bản ghi lần chạy này, nhiệm vụ vẫn tiếp tục',
    '通知附带截图失败，改为发送文字消息：{a}':
        'Không đính kèm được ảnh vào thông báo, chuyển sang gửi chữ: {a}',
    '准备切换到队伍{a}':
        'Chuẩn bị chuyển sang đội {a}',
    '队伍编号 {a} 格式错误，应为数字':
        'Số đội {a} sai định dạng, phải là số',
    '当前已经是队伍{a}了':
        'Đang là đội {a} rồi',
    '切换到队伍{a}成功':
        'Đã chuyển sang đội {a}',
    '{a}待核对：{b}':
        '{a} cần kiểm tra lại: {b}',
    '{a}未完成':
        '{a} chưa xong',
    '{a}失败：{b}':
        '{a} thất bại: {b}',
    '检测到本日活跃度已满提示，跳过后续任务检测':
        'Phát hiện điểm năng động hôm nay đã đầy, bỏ qua kiểm tra nhiệm vụ còn lại',
    '配置文件不存在：{a}':
        'Không có file cấu hình: {a}',
    '每日实训活跃度 {a}/{b}':
        'Điểm năng động Huấn luyện hằng ngày {a}/{b}',
    '培养目标读取未完成：{a}':
        'Đọc mục tiêu bồi dưỡng chưa xong: {a}',
    '识别到副本: {a}':
        'Nhận ra phó bản: {a}',
    '已领取实训档位奖励':
        'Đã nhận thưởng mốc Huấn luyện',
    '开始触屏每日实训':
        'Bắt đầu Huấn luyện hằng ngày (cảm ứng)',
    '已点击领取 {a} 次实训任务卡片':
        'Đã bấm nhận {a} thẻ nhiệm vụ Huấn luyện',
    '本轮无需补做或领取，跳过每日实训':
        'Lượt này không cần làm bù hay nhận thưởng, bỏ qua Huấn luyện hằng ngày',
    '已确认实训档位奖励到账，获得物品弹窗仍未关闭':
        'Đã xác nhận nhận thưởng mốc Huấn luyện, popup vật phẩm vẫn chưa đóng',
    '当前活跃度 {a}/{b}':
        'Điểm năng động hiện tại {a}/{b}',
    '任务卡片的领取按钮连续点击失败，跳过剩余卡片领取':
        'Bấm nút nhận trên thẻ nhiệm vụ thất bại liên tiếp, bỏ qua các thẻ còn lại',
    '任务卡片：{a}，每日实训领奖未开启':
        'Thẻ nhiệm vụ: {a}, chưa bật nhận thưởng Huấn luyện hằng ngày',
    '饰品提取资源不足，结束本副本项':
        'Chiết Xuất Trang Sức không đủ tài nguyên, kết thúc phó bản này',
    '饰品提取已结算 {a} 次':
        'Chiết Xuất Trang Sức đã kết toán {a} lần',
    '饰品提取 · {a}，挑战 {b} 次，使用沉浸器 {c} 个和开拓力 {d} 点':
        'Chiết Xuất Trang Sức · {a}, đánh {b} lần, dùng {c} Thiết Bị Kết Nối và {d} Sức Mạnh Khai Phá',
    '饰品提取查找{a}失败：{b}，检查当前编队':
        'Chiết Xuất Trang Sức không tìm được {a}: {b}, kiểm tra đội hình hiện tại',
    '已确认饰品提取战败，重试 {a}/{b}':
        'Đã xác nhận thua Chiết Xuất Trang Sức, thử lại {a}/{b}',
    '未能确认饰品提取预设编队列表已到顶部，按已到顶继续选择第一队':
        'Chưa xác nhận danh sách đội có sẵn của Chiết Xuất Trang Sức đã lên đầu, coi như đã lên đầu và chọn đội 1',
    '饰品提取角色槽全空，尝试队伍 1':
        'Ô nhân vật Chiết Xuất Trang Sức trống hết, thử đội 1',
    '饰品提取未配置出战队伍，尝试队伍 1':
        'Chiết Xuất Trang Sức chưa đặt đội xuất trận, thử đội 1',
    '已确认副本选中队伍 {a}':
        'Đã xác nhận phó bản chọn đội {a}',
    '已确认本场历战余响无挑战奖励':
        'Đã xác nhận trận Dư Âm Chiến Đấu này không còn phần thưởng',
    '锚点恢复功能暂时禁用':
        'Tạm tắt tính năng khôi phục bằng điểm neo',
    '开始触屏清体力':
        'Bắt đầu tiêu thể lực (cảm ứng)',
    '已确认主世界启用队伍 {a}':
        'Đã xác nhận thế giới chính dùng đội {a}',
    '{a}：已确认当前副本编队可出战，继续挑战':
        '{a}: đã xác nhận đội hình phó bản xuất trận được, tiếp tục đánh',
    '{a}画面已过期（{b}s >= {c}s），等待新画面重新识别':
        'Hình ảnh {a} đã cũ ({b}s >= {c}s), chờ khung hình mới để nhận dạng lại',
    '已点按触屏二倍速按钮':
        'Đã bấm nút tốc độ x2',
    '已结算 {a} 次':
        'Đã kết toán {a} lần',
    '历战余响设为周{a}开始，跳过本次':
        'Dư Âm Chiến Đấu đặt bắt đầu từ thứ {a}, bỏ qua lần này',
    '{a}未开启':
        '{a} chưa bật',
    '生存索引查找副本超时：已耗时 {a}s，最长检查间隔 {b}s':
        'Tìm phó bản trong Chỉ Mục Sinh Tồn quá thời gian: đã mất {a}s, khoảng kiểm tra dài nhất {b}s',
    '生存索引查找副本超时：已超出等待预算 {a}s':
        'Tìm phó bản trong Chỉ Mục Sinh Tồn quá thời gian: đã vượt thời gian chờ {a}s',
    '补充开拓力出现异常，将重新进入生存索引：{a}':
        'Bổ sung Sức Mạnh Khai Phá gặp lỗi, sẽ vào lại Chỉ Mục Sinh Tồn: {a}',
    '开拓力不足，结束本副本项':
        'Không đủ Sức Mạnh Khai Phá, kết thúc phó bản này',
    '生存索引分类点按未送达，重试 {a}/3':
        'Bấm mục phân loại Chỉ Mục Sinh Tồn không tới, thử lại {a}/3',
    '副本进入等待预算已到期，终态复核确认已到达目标副本 {a}':
        'Hết thời gian chờ vào phó bản, kiểm tra cuối xác nhận đã tới phó bản {a}',
    '副本进入终态复核未能取得新画面：{a}':
        'Kiểm tra cuối khi vào phó bản không lấy được khung hình mới: {a}',
    '战斗已结算，未截到确认自动战斗开启的画面':
        'Trận đã kết toán, không chụp được lúc xác nhận bật tự động chiến đấu',
    '{a}：{b}，改用主世界切队':
        '{a}: {b}, chuyển sang đổi đội ở thế giới chính',
    '已确认战败，重试 {a}/{b}':
        'Đã xác nhận thua, thử lại {a}/{b}',
    '获取培养目标副本失败，使用配置的副本：{a}':
        'Không lấy được phó bản mục tiêu bồi dưỡng, dùng phó bản trong cấu hình: {a}',
    '触屏历战余响：{a}':
        'Dư Âm Chiến Đấu (cảm ứng): {a}',
    '使用培养目标副本：{a} · {b}':
        'Dùng phó bản mục tiêu bồi dưỡng: {a} · {b}',
    '触屏清体力：{a}':
        'Tiêu thể lực (cảm ứng): {a}',
    '暂时无法取得副本进入画面，等待恢复：{a}':
        'Tạm thời chưa lấy được hình ảnh vào phó bản, chờ khôi phục: {a}',
    '暂时无法取得战后退出画面，等待恢复：{a}':
        'Tạm thời chưa lấy được hình ảnh thoát sau trận, chờ khôi phục: {a}',
    '战后退出暂未确认，等待新画面：{a}':
        'Chưa xác nhận thoát sau trận, chờ khung hình mới: {a}',
    '暂时无法确认战败退出画面，等待恢复：{a}':
        'Tạm thời chưa xác nhận được màn hình thoát khi thua, chờ khôi phục: {a}',
    '暂时无法确认反造物主战斗教学，等待新画面：{a}':
        'Tạm thời chưa xác nhận được hướng dẫn chiến đấu Anti-Creator, chờ khung hình mới: {a}',
    '反造物主战斗教学暂未确认，等待恢复：{a}':
        'Chưa xác nhận hướng dẫn chiến đấu Anti-Creator, chờ khôi phục: {a}',
    '暂时无法取得可用的 ADB 战斗画面，等待恢复：{a}':
        'Tạm thời chưa có hình ảnh chiến đấu ADB dùng được, chờ khôi phục: {a}',
    '二倍速点按已达 3 次上限，按当前速度继续战斗':
        'Đã bấm tốc độ x2 đủ 3 lần, đánh tiếp ở tốc độ hiện tại',
    '确认仍在编队页，点按开始挑战':
        'Vẫn đang ở trang đội hình, bấm Bắt đầu khiêu chiến',
    '新画面仍在战斗或教学中，取消战败退出并继续观察':
        'Khung hình mới vẫn đang trong trận hoặc hướng dẫn, hủy thoát vì thua và tiếp tục theo dõi',
    '已确认触屏二倍速开启':
        'Đã xác nhận bật tốc độ x2',
    '暂时无法检测战斗倍速，继续等待本场结算':
        'Tạm thời chưa kiểm tra được tốc độ trận, tiếp tục chờ kết toán',
    '暂时无法检测战斗倍速，继续等待本场结算：{a}':
        'Tạm thời chưa kiểm tra được tốc độ trận, tiếp tục chờ kết toán: {a}',
    '已确认触屏自动战斗开启':
        'Đã xác nhận bật tự động chiến đấu',
    '{a} {b}/{c}：坐标={d}，点按回执={e}':
        '{a} {b}/{c}: tọa độ={d}, phản hồi bấm={e}',
    '战败退出 {a}/3：坐标={b}，点按回执={c}':
        'Thoát vì thua {a}/3: tọa độ={b}, phản hồi bấm={c}',
    '关闭反造物主第 {a} 条教学 {b}/6：点按回执={c}':
        'Đóng hướng dẫn Anti-Creator thứ {a} {b}/6: phản hồi bấm={c}',
    '自动战斗点按回执待核对：{a}':
        'Phản hồi bấm tự động chiến đấu cần kiểm tra lại: {a}',
    '自动战斗点按待重试：{a}':
        'Bấm tự động chiến đấu chờ thử lại: {a}',
    '已领取委托奖励':
        'Đã nhận thưởng Ủy thác',
    '已领取邮件奖励':
        'Đã nhận thưởng Thư',
    '已领取支援奖励':
        'Đã nhận thưởng hỗ trợ',
    '开始触屏领奖':
        'Bắt đầu nhận thưởng (cảm ứng)',
    '已确认到账，获得物品弹窗仍未关闭':
        'Đã xác nhận nhận được, popup vật phẩm vẫn chưa đóng',
    '已确认邮件图标无红点':
        'Đã xác nhận biểu tượng Thư không có chấm đỏ',
    '邮箱暂无可领取附件':
        'Hộp thư chưa có quà để nhận',
    '已确认无名勋礼到账，领取后未确认返回':
        'Đã xác nhận nhận Vinh Dự Vô Danh, chưa xác nhận quay lại sau khi nhận',
    '未确认无名勋礼付费档仍锁定，跳过等级奖励':
        'Chưa xác nhận Vinh Dự Vô Danh bản trả phí vẫn khóa, bỏ qua thưởng cấp độ',
    '已确认更多菜单无红点':
        'Đã xác nhận menu Thêm không có chấm đỏ',
    '暂无支援礼盒':
        'Chưa có hộp quà hỗ trợ',
    '委托派遣中，暂无奖励':
        'Ủy thác đang đi, chưa có thưởng',
    '手机菜单暂无无名勋礼':
        'Menu điện thoại chưa có Vinh Dự Vô Danh',
    '已领取短信奖励':
        'Đã nhận thưởng Tin nhắn',
    '已领取无名勋礼{a}':
        'Đã nhận Vinh Dự Vô Danh {a}',
    '短信会话已结束，未出现奖励弹窗':
        'Hội thoại tin nhắn đã hết, không có popup phần thưởng',
    '已确认短信奖励到账，弹窗仍未关闭，停止本次短信处理':
        'Đã xác nhận nhận thưởng Tin nhắn, popup vẫn chưa đóng, dừng xử lý tin nhắn lần này',
    '{a}，尝试返回列表继续其他会话':
        '{a}, thử quay lại danh sách để xử lý hội thoại khác',
    '未识别超时会话标题，停止本次短信处理':
        'Không nhận ra tiêu đề hội thoại quá thời gian, dừng xử lý tin nhắn lần này',
    '本次没有找到符合设置的支援角色，跳过借用':
        'Lần này không tìm thấy nhân vật hỗ trợ khớp cài đặt, bỏ qua mượn',
    '未配置可用的支援角色，跳过借用':
        'Chưa cài nhân vật hỗ trợ dùng được, bỏ qua mượn',
    '本次编队已有支援角色':
        'Đội hình lần này đã có nhân vật hỗ trợ',
    '当前编队没有支援入口，跳过借用':
        'Đội hình hiện tại không có ô hỗ trợ, bỏ qua mượn',
    '已借到支援角色：{a}':
        'Đã mượn nhân vật hỗ trợ: {a}',
    '已合成 1 个微光原核':
        'Đã tổng hợp 1 Lõi Le Lói',
    '微光原核所需材料不足，跳过实训合成':
        'Không đủ nguyên liệu cho Lõi Le Lói, bỏ qua tổng hợp Huấn luyện',
    '已确认合成到账，获得物品弹窗仍未关闭':
        'Đã xác nhận tổng hợp xong, popup vật phẩm vẫn chưa đóng',
    '未能识别到副本信息':
        'Không nhận ra thông tin phó bản',
    '未能识别到掉落物':
        'Không nhận ra vật phẩm rơi',
    '开始获取培养目标':
        'Bắt đầu lấy mục tiêu bồi dưỡng',
    '未能检测到挑战按钮':
        'Không thấy nút khiêu chiến',
    '由于未知原因，未能返回培养目标副本列表页面':
        'Không rõ lý do, chưa quay lại được trang danh sách phó bản mục tiêu bồi dưỡng',
    "未找到与 '{a}' 匹配的副本信息":
        "Không tìm thấy phó bản khớp với '{a}'",
    '培养目标仅识别到侵蚀隧洞/饰品提取，按配置回退至自定义副本':
        'Mục tiêu bồi dưỡng chỉ nhận ra Hang Động Xâm Thực/Chiết Xuất Trang Sức, quay về phó bản tùy chỉnh theo cấu hình',
    '未能识别培养目标入口':
        'Không nhận ra lối vào mục tiêu bồi dưỡng',
    '未检测到任何可进入的培养目标副本':
        'Không thấy phó bản mục tiêu bồi dưỡng nào vào được',
    '查找结束，未找到更多可进入副本':
        'Tìm xong, không còn phó bản nào vào được',
    '尝试点击进入按钮时出错':
        'Lỗi khi thử bấm nút vào',
    '未能获得任何副本信息':
        'Không lấy được thông tin phó bản nào',
    '未能返回培养目标列表页面':
        'Không quay lại được trang danh sách mục tiêu bồi dưỡng',
    '滚动锚点跟踪失败':
        'Bám điểm neo khi cuộn thất bại',
    '目标副本识别错误，{a} 不在任何已知副本列表中':
        'Nhận dạng sai phó bản mục tiêu, {a} không nằm trong danh sách phó bản đã biết',
    '尝试提取拟造花萼副本信息时失败，无法识别特定副本页面':
        'Lấy thông tin phó bản Đài Hoa Nhân Tạo thất bại, không nhận ra trang phó bản cụ thể',
    '尝试提取拟造花萼副本信息时失败，无法获取光锥晋阶材料信息':
        'Lấy thông tin phó bản Đài Hoa Nhân Tạo thất bại, không lấy được nguyên liệu đột phá Nón Ánh Sáng',
    '尝试提取拟造花萼副本信息时失败，无法获取副本地点名称':
        'Lấy thông tin phó bản Đài Hoa Nhân Tạo thất bại, không lấy được tên địa điểm phó bản',
    '兑换已成功并已保存，但确认弹窗未能关闭，已中断本轮兑换':
        'Đổi mã thành công và đã lưu, nhưng không đóng được popup xác nhận, đã dừng đổi mã lượt này',
    '获取最新兑换码':
        'Lấy mã đổi quà mới nhất',
    '当前服务器类型为{a}，找到{b}个有效兑换码，开始尝试兑换':
        'Máy chủ hiện tại là {a}, tìm thấy {b} mã hợp lệ, bắt đầu đổi',
    '完成':
        'Xong',
    '准备使用兑换码':
        'Chuẩn bị dùng mã đổi quà',
    '获取最新兑换码失败: {a}':
        'Lấy mã đổi quà mới nhất thất bại: {a}',
    '无法判断游戏服务器类型，跳过兑换码任务':
        'Không xác định được máy chủ game, bỏ qua Mã đổi quà',
    '没有找到有效的兑换码':
        'Không có mã đổi quà hợp lệ',
    '兑换码列表为空, 跳过任务':
        'Danh sách mã đổi quà trống, bỏ qua',
    '开始使用兑换码: {a} ({b}/{c})':
        'Bắt đầu dùng mã: {a} ({b}/{c})',
    '仍有{a}个兑换码未确认结果，留待下次重试':
        'Còn {a} mã chưa rõ kết quả, để lần sau thử lại',
    '无法解析过期时间: {a}，跳过该兑换码':
        'Không đọc được thời hạn: {a}, bỏ qua mã này',
    '获取兑换码失败: {a}':
        'Lấy mã đổi quà thất bại: {a}',
    '兑换操作已超时，未确认的兑换码留待下次重试':
        'Đổi mã quá thời gian, mã chưa rõ kết quả để lần sau thử lại',
    '复制兑换码失败，未执行粘贴: {a} ({b}/{c})':
        'Sao chép mã thất bại, chưa dán: {a} ({b}/{c})',
    '兑换码使用失败: {a} ({b}/{c})':
        'Dùng mã thất bại: {a} ({b}/{c})',
    '所有兑换码均已处理':
        'Đã xử lý hết mã đổi quà',
    '没有成功使用任何兑换码':
        'Không dùng được mã nào',
    '切换到：手机菜单':
        'Chuyển sang: menu điện thoại',
    '设备剪贴板不可用，跳过兑换码任务：{a}':
        'Clipboard của máy không dùng được, bỏ qua Mã đổi quà: {a}',
    '兑换码使用成功: {a} ({b}/{c})':
        'Dùng mã thành công: {a} ({b}/{c})',
    '兑换结果检测超时: {a} ({b}/{c})':
        'Kiểm tra kết quả đổi mã quá thời gian: {a} ({b}/{c})',
    '历战余响本周剩余奖励次数：{a}/3':
        'Dư Âm Chiến Đấu tuần này còn {a}/3 lần nhận thưởng',
    '已尝试点击开始挑战 {a} 次，按钮仍可见，等待游戏转场':
        'Đã thử bấm Bắt đầu khiêu chiến {a} lần, nút vẫn còn, chờ game chuyển cảnh',
    '正在寻找传送锚点':
        'Đang tìm điểm neo dịch chuyển',
    '饰品提取角色槽全空，尝试固定位置选择第一队':
        'Ô nhân vật Chiết Xuất Trang Sức trống hết, thử chọn đội 1 theo vị trí cố định',
    '当前地图未找到传送锚点，传送至模拟宇宙再试':
        'Bản đồ hiện tại không có điểm neo, dịch chuyển sang Vũ Trụ Mô Phỏng rồi thử lại',
    '未找到可传送的恢复锚点，继续准备副本':
        'Không tìm thấy điểm neo để khôi phục, tiếp tục chuẩn bị phó bản',
    '饰品提取查找队伍 {a} 失败：{b}，返回挑战页检查当前编队':
        'Chiết Xuất Trang Sức không tìm được đội {a}: {b}, quay lại trang khiêu chiến để kiểm tra đội hình',
    '未选中饰品提取预设队伍 {a}，检查当前编队':
        'Chưa chọn được đội có sẵn {a} của Chiết Xuất Trang Sức, kiểm tra đội hình hiện tại',
    '饰品提取当前编队已有角色，继续挑战':
        'Đội hình Chiết Xuất Trang Sức đã có nhân vật, tiếp tục đánh',
    '已确认饰品提取第一队下载角色，继续挑战':
        'Đã xác nhận đội 1 Chiết Xuất Trang Sức đã tải nhân vật, tiếp tục đánh',
    '饰品提取第一队尚未确认下载角色，重新核对并尝试一次':
        'Đội 1 Chiết Xuất Trang Sức chưa xác nhận tải nhân vật, kiểm tra lại và thử một lần',
    '战斗中检测到游戏连接中断，尝试重连（{a}/{b}）':
        'Trong trận phát hiện game mất kết nối, thử kết nối lại ({a}/{b})',
    '进入战斗':
        'Vào trận',
    '未能勾选历战余响的不再弹出，继续确认剧情提示':
        'Không tích được «Không hiện lại» của Dư Âm Chiến Đấu, tiếp tục xác nhận thông báo cốt truyện',
    '暂时无法识别战斗倍速控件：{a}':
        'Tạm thời chưa nhận ra nút tốc độ trận: {a}',
    '饰品提取预设编队列表已回到顶部，按固定位置选择第一队':
        'Danh sách đội có sẵn của Chiết Xuất Trang Sức đã lên đầu, chọn đội 1 theo vị trí cố định',
    '未确认打开支援列表，本次跳过借用支援':
        'Chưa xác nhận mở danh sách hỗ trợ, lần này bỏ qua mượn',
    '找不到支援按钮，本次跳过借用支援':
        'Không thấy nút hỗ trợ, lần này bỏ qua mượn',
    '找不到入队按钮':
        'Không thấy nút vào đội',
    '准备分解四星及以下遗器':
        'Chuẩn bị phân giải Di Vật 4 sao trở xuống',
    '切换到遗器分解界面失败':
        'Chuyển sang màn phân giải Di Vật thất bại',
    '筛选遗器失败':
        'Lọc Di Vật thất bại',
    '分解遗器失败':
        'Phân giải Di Vật thất bại',
    '不存在可分解的遗器':
        'Không có Di Vật nào để phân giải',
    '分解遗器成功':
        'Phân giải Di Vật thành công',
    '筛选遗器成功':
        'Lọc Di Vật thành công',
    '找到支援角色「{a}」，你填的好友名字是「{b}」，{c}。':
        'Tìm thấy nhân vật hỗ trợ «{a}», tên bạn bè bạn điền là «{b}», {c}.',
    '{a} 的连续挑战次数无效，使用 {b}':
        'Số lần đánh liên tiếp của {a} không hợp lệ, dùng {b}',
    '体力计划格式无效，已保留':
        'Kế hoạch thể lực sai định dạng, đã giữ nguyên',
    '体力计划 [{a}/{b}] {c} · {d}，剩余 {e} 次':
        'Kế hoạch thể lực [{a}/{b}] {c} · {d}, còn {e} lần',
    '体力计划已完成':
        'Kế hoạch thể lực đã xong',
    '本次没找到名字对得上的好友。请对照上面的日志和游戏里的好友名字。如果确认小助手读错了，可以把小助手「支援列表」里填的好友名字改成日志里读到的写法，再试一次。':
        'Lần này không tìm thấy bạn bè nào trùng tên. Hãy đối chiếu log bên trên với tên bạn bè trong game. Nếu chắc trợ lý đọc sai, có thể sửa tên bạn bè trong «Danh sách hỗ trợ» theo cách log đọc được rồi thử lại.',
    '体力计划第 {a} 项格式无效，已保留':
        'Mục {a} của kế hoạch thể lực sai định dạng, đã giữ nguyên',
    '体力计划第 {a} 项副本或次数无效，已保留':
        'Mục {a} của kế hoạch thể lực có phó bản hoặc số lần không hợp lệ, đã giữ nguyên',
    '资源不足，保留当前计划的 {a} 次及后续计划':
        'Không đủ tài nguyên, giữ lại {a} lần của kế hoạch hiện tại và các kế hoạch sau',
    '沉浸器：{a}/12':
        'Thiết Bị Kết Nối: {a}/12',
    '沉浸器库存按 0 个安排挑战（{a}）':
        'Xếp lượt đánh với 0 Thiết Bị Kết Nối trong kho ({a})',
    '开拓力由 {a} 补充至 {b}':
        'Sức Mạnh Khai Phá được bổ sung từ {a} lên {b}',
    '补充步骤出现异常（{a}），按已确认的开拓力继续清体力':
        'Bước bổ sung gặp lỗi ({a}), tiêu thể lực theo Sức Mạnh Khai Phá đã xác nhận',
    '补充开拓力弹窗识别画面已过期，等待新画面后再关闭':
        'Hình ảnh nhận dạng popup bổ sung Sức Mạnh Khai Phá đã cũ, chờ khung hình mới rồi đóng',
    '{a}：未能切换到队伍 {b}（{c}：{d}）':
        '{a}: không chuyển được sang đội {b} ({c}: {d})',
    '已领取{a}':
        'Đã nhận {a}',

    # utils/runs.py
    "运行 {a} 的停止原因未能写入：{b}": "Không ghi được lý do dừng của lần chạy {a}: {b}",
}

_FIELD = re.compile(r"\{(\w+)\}")


def _compile(zh, vi):
    parts = _FIELD.split(zh)  # literal, name, literal, name, ...
    regex = "".join(re.escape(p) if i % 2 == 0 else f"(?P<{p}>.*?)" for i, p in enumerate(parts))
    return re.compile(regex + r"\Z", re.S), vi


# Most specific first: a generic "{a}失败：{b}" must not shadow a longer line it also matches.
_RULES = [_compile(zh, vi) for zh, vi in sorted(_TABLE.items(), key=lambda kv: -len(_FIELD.sub("", kv[0])))]


def translate(message):
    """Trả về bản tiếng Việt nếu dòng khớp một mẫu, không thì trả lại nguyên văn."""
    for pattern, vi in _RULES:
        match = pattern.match(message)
        if match:
            return _FIELD.sub(lambda m: match.group(m.group(1)), vi)
    return message


if __name__ == "__main__":  # tự kiểm tra: python android_vi_logs.py
    assert translate("任务已停止") == "Nhiệm vụ đã dừng"
    assert translate("OCR 运行时就绪，用时 1.23 秒") == "Môi trường OCR đã sẵn sàng, mất 1.23 giây"
    assert translate("ADB 云 App 从排队界面回退到大厅（attempts={'a': 1}，summary=x）") == \
        "App cloud quay từ màn hình xếp hàng về sảnh (attempts={'a': 1}, summary=x)"
    assert translate("không khớp") == "không khớp"
    assert translate("ADB 已点按标题进入") == "ADB đã bấm vào màn hình tiêu đề"
    assert translate("强制使用 ONNXRuntime(CPU) 初始化 OCR") == "Bắt buộc khởi tạo OCR bằng ONNXRuntime(CPU)"
    assert translate("饰品提取查找队伍失败：x，检查当前编队") == \
        "Chiết Xuất Trang Sức không tìm được 队伍: x, kiểm tra đội hình hiện tại"
    for zh, vi in _TABLE.items():
        assert set(_FIELD.findall(zh)) == set(_FIELD.findall(vi)), zh
    print("ok", len(_RULES))
