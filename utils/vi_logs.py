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
        'Chiết Xuất Phụ Kiện Vị Diện không đủ tài nguyên, kết thúc phó bản này',
    '饰品提取已结算 {a} 次':
        'Chiết Xuất Phụ Kiện Vị Diện đã kết toán {a} lần',
    '饰品提取 · {a}，挑战 {b} 次，使用沉浸器 {c} 个和开拓力 {d} 点':
        'Chiết Xuất Phụ Kiện Vị Diện · {a}, đánh {b} lần, dùng {c} Thiết Bị Kết Nối và {d} Sức Mạnh Khai Phá',
    '饰品提取查找{a}失败：{b}，检查当前编队':
        'Chiết Xuất Phụ Kiện Vị Diện không tìm được {a}: {b}, kiểm tra đội hình hiện tại',
    '已确认饰品提取战败，重试 {a}/{b}':
        'Đã xác nhận thua Chiết Xuất Phụ Kiện Vị Diện, thử lại {a}/{b}',
    '未能确认饰品提取预设编队列表已到顶部，按已到顶继续选择第一队':
        'Chưa xác nhận danh sách đội có sẵn của Chiết Xuất Phụ Kiện Vị Diện đã lên đầu, coi như đã lên đầu và chọn đội 1',
    '饰品提取角色槽全空，尝试队伍 1':
        'Ô nhân vật Chiết Xuất Phụ Kiện Vị Diện trống hết, thử đội 1',
    '饰品提取未配置出战队伍，尝试队伍 1':
        'Chiết Xuất Phụ Kiện Vị Diện chưa đặt đội xuất trận, thử đội 1',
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
        'Mục tiêu bồi dưỡng chỉ nhận ra Hang Động Xâm Thực/Chiết Xuất Phụ Kiện Vị Diện, quay về phó bản tùy chỉnh theo cấu hình',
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
        'Ô nhân vật Chiết Xuất Phụ Kiện Vị Diện trống hết, thử chọn đội 1 theo vị trí cố định',
    '当前地图未找到传送锚点，传送至模拟宇宙再试':
        'Bản đồ hiện tại không có điểm neo, dịch chuyển sang Vũ Trụ Mô Phỏng rồi thử lại',
    '未找到可传送的恢复锚点，继续准备副本':
        'Không tìm thấy điểm neo để khôi phục, tiếp tục chuẩn bị phó bản',
    '饰品提取查找队伍 {a} 失败：{b}，返回挑战页检查当前编队':
        'Chiết Xuất Phụ Kiện Vị Diện không tìm được đội {a}: {b}, quay lại trang khiêu chiến để kiểm tra đội hình',
    '未选中饰品提取预设队伍 {a}，检查当前编队':
        'Chưa chọn được đội có sẵn {a} của Chiết Xuất Phụ Kiện Vị Diện, kiểm tra đội hình hiện tại',
    '饰品提取当前编队已有角色，继续挑战':
        'Đội hình Chiết Xuất Phụ Kiện Vị Diện đã có nhân vật, tiếp tục đánh',
    '已确认饰品提取第一队下载角色，继续挑战':
        'Đã xác nhận đội 1 Chiết Xuất Phụ Kiện Vị Diện đã tải nhân vật, tiếp tục đánh',
    '饰品提取第一队尚未确认下载角色，重新核对并尝试一次':
        'Đội 1 Chiết Xuất Phụ Kiện Vị Diện chưa xác nhận tải nhân vật, kiểm tra lại và thử một lần',
    '战斗中检测到游戏连接中断，尝试重连（{a}/{b}）':
        'Trong trận phát hiện game mất kết nối, thử kết nối lại ({a}/{b})',
    '进入战斗':
        'Vào trận',
    '未能勾选历战余响的不再弹出，继续确认剧情提示':
        'Không tích được «Không hiện lại» của Dư Âm Chiến Đấu, tiếp tục xác nhận thông báo cốt truyện',
    '暂时无法识别战斗倍速控件：{a}':
        'Tạm thời chưa nhận ra nút tốc độ trận: {a}',
    '饰品提取预设编队列表已回到顶部，按固定位置选择第一队':
        'Danh sách đội có sẵn của Chiết Xuất Phụ Kiện Vị Diện đã lên đầu, chọn đội 1 theo vị trí cố định',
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
    # app.py
    '桌面分身入口只用于打开分身内的小助手界面': 'Lối vào Phân thân màn hình chỉ dùng để mở giao diện trợ lý trong phân thân',
    '账号设置暂时无法读取（{p1}）': 'Tạm thời không đọc được cài đặt tài khoản ({p1})',

    # app/components/windows_resize.py
    '窗口缩放预览中断，继续调整实际窗口大小：{a}': 'Xem trước khi đổi cỡ cửa sổ bị gián đoạn, tiếp tục đổi cỡ cửa sổ thật: {a}',
    '无法创建窗口缩放预览，使用系统拖动：{a}': 'Không tạo được bản xem trước khi đổi cỡ cửa sổ, dùng kéo của hệ thống: {a}',

    # app/content/run_controller.py
    '无法写入外部任务日志：{a}': 'Không ghi được nhật ký nhiệm vụ bên ngoài: {a}',

    # app/help/blocks.py
    '帮助文档的一个块无法显示，已改用纯文本：{a}: {b}': 'Một khối của tài liệu trợ giúp không hiển thị được, đã chuyển sang chữ thường: {a}: {b}',

    # app/help/sections.py
    '帮助文档的展开内容无法显示：{a}: {b}': 'Không hiển thị được phần mở rộng của tài liệu trợ giúp: {a}: {b}',

    # app/help_interface.py
    '帮助文档无法打开：{a}，{b}: {c}': 'Không mở được tài liệu trợ giúp: {a}, {b}: {c}',
    '帮助文档的位置无法识别：{a}#{b}，{c}': 'Không nhận ra vị trí trong tài liệu trợ giúp: {a}#{b}, {c}',
    '帮助文档的链接无法打开：{a}，{b}': 'Không mở được liên kết trong tài liệu trợ giúp: {a}, {b}',

    # app/main_window.py
    '[config-watch] 检测到配置文件被外部修改，准备重载界面': '[config-watch] Phát hiện file cấu hình bị sửa từ bên ngoài, chuẩn bị tải lại giao diện',
    '恢复自动对话失败，请打开工具箱检查自动对话状态：{a}: {b}': 'Khôi phục Tự động hội thoại thất bại, hãy mở Hộp công cụ kiểm tra trạng thái Tự động hội thoại: {a}: {b}',
    '无法加载长夜主题：{a}': 'Không tải được giao diện Trường Dạ: {a}',
    '无法保存界面主题：{a}': 'Không lưu được giao diện: {a}',
    '切换界面语言失败: {a}\n{b}': 'Đổi ngôn ngữ giao diện thất bại: {a}\n{b}',
    '还原界面语言配置失败\n{a}': 'Khôi phục cấu hình ngôn ngữ giao diện thất bại\n{a}',
    '还原界面文案失败\n{a}': 'Khôi phục chữ trên giao diện thất bại\n{a}',
    '[config-save] 保存窗口状态失败: {a}\n{b}': '[config-save] Lưu trạng thái cửa sổ thất bại: {a}\n{b}',
    '[config-watch] 重新加载配置文件并刷新界面': '[config-watch] Tải lại file cấu hình và làm mới giao diện',
    '[config-save] 主程序退出，保存窗口状态 PID={a}（更新期间此处会与更新器并发写配置）': '[config-save] Chương trình chính thoát, lưu trạng thái cửa sổ PID={a} (trong lúc cập nhật, chỗ này ghi cấu hình cùng lúc với trình cập nhật)',

    # app/navigation.py
    '无法识别的界面链接：{a}': 'Không nhận ra liên kết giao diện: {a}',

    # app/overview_interface.py
    '无法保存「界面主题」按钮的使用记录：{a}': 'Không lưu được lịch sử dùng nút «Giao diện»: {a}',

    # app/run/report.py
    '上报问题出错：{a}: {b}': 'Báo cáo sự cố bị lỗi: {a}: {b}',
    '读不到上报记录：{a}: {b}': 'Không đọc được bản ghi báo cáo: {a}: {b}',

    # app/tools/adb_service.py
    '已安装 adb {a}：{b}': 'Đã cài adb {a}: {b}',
    '下载 adb 失败（{a}）': 'Tải adb thất bại ({a})',
    '下载的 adb 无法运行：{a}': 'adb vừa tải không chạy được: {a}',

    # app/tools/desktop_twin.py
    '桌面分身：无法检查 ForceGuest 策略：{a}': 'Phân thân màn hình: không kiểm tra được chính sách ForceGuest: {a}',
    '桌面分身：经用户确认，将 ForceGuest 从 1 调整为 0，已保存恢复记录': 'Phân thân màn hình: theo xác nhận của người dùng, đã đổi ForceGuest từ 1 thành 0 và lưu bản ghi khôi phục',
    '桌面分身：经用户确认，恢复 ForceGuest 原设置': 'Phân thân màn hình: theo xác nhận của người dùng, khôi phục cài đặt ForceGuest ban đầu',

    # dynamic_guide.py
    '动态攻略：备战页弹窗未关掉，跳过': 'Đội hình gợi ý: cửa sổ bật lên ở trang chuẩn bị chưa đóng, bỏ qua',
    '动态攻略：未找到攻略面板入口（书本图标），跳过': 'Đội hình gợi ý: không tìm thấy lối vào bảng hướng dẫn (biểu tượng quyển sách), bỏ qua',
    '动态攻略：未识别到攻略列表，跳过。当前文字={a}': 'Đội hình gợi ý: không nhận ra danh sách hướng dẫn, bỏ qua. Chữ hiện tại={a}',
    '动态攻略：未识别到「推荐攻略」tab，沿用默认选中项': 'Đội hình gợi ý: không nhận ra tab «Hướng dẫn gợi ý», dùng mục đang chọn mặc định',
    '动态攻略：无法打开第一条攻略，跳过': 'Đội hình gợi ý: không mở được hướng dẫn đầu tiên, bỏ qua',
    '动态攻略：详情页未加载完成，跳过': 'Đội hình gợi ý: trang chi tiết chưa tải xong, bỏ qua',
    '动态攻略：头像配对不完整 front={a} back={b} top1={c} 图尺寸={d}': 'Đội hình gợi ý: ghép ảnh đại diện chưa đủ front={a} back={b} top1={c} cỡ ảnh={d}',
    '动态攻略（每局自动读取）：{a} 核心={b} 前台={c} 后台={d}': 'Đội hình gợi ý (tự đọc mỗi ván): {a} cốt lõi={b} tiền tuyến={c} hậu phương={d}',

    # main.py
    '--account 需要有效的 UID 或名称': '--account cần UID hoặc tên hợp lệ',
    '--account-timeout 必须大于零': '--account-timeout phải lớn hơn 0',
    '--page-task 只能与 routine 一起使用': '--page-task chỉ dùng được cùng routine',
    '--retry-step 必须是当前任务支持重试的步骤': '--retry-step phải là bước mà nhiệm vụ hiện tại hỗ trợ thử lại',
    '--retry-step 只能与 routine 一起使用': '--retry-step chỉ dùng được cùng routine',
    '不能同时指定 TASK 和 --workflow-name': 'Không thể chỉ định cùng lúc TASK và --workflow-name',
    '--workflow-step-path 需要配合 --workflow-name 使用': '--workflow-step-path phải dùng cùng --workflow-name',
    '--run-id 格式无效': '--run-id sai định dạng',
    '任务未能在 {a} 秒内停在安全位置，强制结束进程': 'Nhiệm vụ không dừng ở vị trí an toàn trong {a} giây, buộc kết thúc tiến trình',
    '已有任务正在运行：{a}，本次未执行。请等待其结束后再试，确需同时运行请加 --force': 'Đã có nhiệm vụ đang chạy: {a}, lần này không chạy. Hãy đợi nó kết thúc rồi thử lại, nếu thật sự cần chạy cùng lúc hãy thêm --force',
    '无法取得桌面分身运行锁：{a}': 'Không lấy được khóa chạy của Phân thân màn hình: {a}',
    '运行锁不可用（{a}），无法确认是否已有其他任务在运行，本次照常执行': 'Khóa chạy không dùng được ({a}), không xác định được có nhiệm vụ khác đang chạy không, lần này vẫn chạy bình thường',
    '已按 --force 继续执行，忽略正在运行的{a}': 'Đã chạy tiếp theo --force, bỏ qua {a} đang chạy',
    '首次使用请先打开图形界面 March7th Launcher，阅读并确认免责声明': 'Lần đầu dùng hãy mở giao diện March7th Launcher, đọc và xác nhận lời miễn trừ trách nhiệm',
    '未找到流程「{a}」或步骤路径无效{b}；可用流程：{c}（使用 --list-workflows 查看）': 'Không tìm thấy Quy trình «{a}» hoặc đường dẫn bước không hợp lệ{b}; các Quy trình có: {c} (xem bằng --list-workflows)',
    '未执行「{a}」：{b}': 'Chưa chạy «{a}»: {b}',
    '触屏模式不支持此项任务': 'Chế độ cảm ứng không hỗ trợ nhiệm vụ này',
    '未知任务: {a}': 'Nhiệm vụ không xác định: {a}',
    '输入清理失败: {a}': 'Dọn dẹp thao tác nhập thất bại: {a}',
    '发生错误: 手动强制停止': 'Có lỗi: buộc dừng thủ công',
    '任务已按停止指令结束': 'Nhiệm vụ đã kết thúc theo lệnh dừng',

    # module/accounts/switching.py
    '切换账号：{a}': 'Đổi tài khoản: {a}',
    '登录信息已写回，启动游戏后核对 UID': 'Đã ghi lại thông tin đăng nhập, sau khi mở game sẽ đối chiếu UID',
    '切换账号：{a}（在游戏登录框里选登录记录）': 'Đổi tài khoản: {a} (chọn bản ghi đăng nhập trong khung đăng nhập của game)',
    '登录快照没有更新，保留原来的快照：{a}': 'Ảnh chụp đăng nhập không được cập nhật, giữ ảnh chụp cũ: {a}',

    # module/automation/cdp_input.py
    '获取焦点出错：{a}': 'Lỗi khi lấy tiêu điểm: {a}',
    '鼠标移动出错：{a}': 'Lỗi khi di chuyển chuột: {a}',
    '鼠标拖动出错：{a}': 'Lỗi khi kéo chuột: {a}',
    '鼠标按下出错：{a}': 'Lỗi khi nhấn chuột: {a}',
    '鼠标释放出错：{a}': 'Lỗi khi nhả chuột: {a}',
    '鼠标滚轮出错：{a}': 'Lỗi khi lăn chuột: {a}',
    '未知按键：{a}': 'Phím không xác định: {a}',
    '按键 {a} 出错：{b}': 'Lỗi phím {a}: {b}',
    '按键按下 {a} 出错：{b}': 'Lỗi khi nhấn phím {a}: {b}',
    '按键释放 {a} 出错：{b}': 'Lỗi khi nhả phím {a}: {b}',
    '未知按键': 'Phím không xác định',
    '按键出错：{a}': 'Lỗi phím: {a}',
    '按下鼠标左键出错：{a}': 'Lỗi khi nhấn chuột trái: {a}',
    '云游戏不支持自动输入此字符，已停止填写': 'Game đám mây không hỗ trợ tự nhập ký tự này, đã dừng điền',
    '键盘输入 *** 出错': 'Lỗi nhập bàn phím ***',

    # module/automation/local_input.py
    '鼠标点击出错：{a}': 'Lỗi khi bấm chuột: {a}',
    '键盘按下 {a} 出错：{b}': 'Lỗi khi nhấn phím {a}: {b}',
    '键盘释放 {a} 出错：{b}': 'Lỗi khi nhả phím {a}: {b}',
    '键盘按下 * 出错：{a}': 'Lỗi khi nhấn phím *: {a}',

    # module/docs/reader.py
    '帮助文档 {p1} 无法排版，已保留可读取的原文：{p2}': 'Tài liệu trợ giúp {p1} không dàn trang được, đã giữ nguyên văn đọc được: {p2}',

    # module/docs/state.py
    '无法读写帮助页更新日志的已读状态：{p1}': 'Không đọc/ghi được trạng thái đã đọc của nhật ký cập nhật trong trang trợ giúp: {p1}',

    # module/gacha/fetch.py
    '[gacha] 未发现游戏数据目录': '[gacha] Không tìm thấy thư mục dữ liệu game',
    '[gacha] 缓存目录数={p1} 唯一候选={p2} 首选版本={p3} 来源={p4} 时间={p5} 块={p6} 路径={p7}': '[gacha] Số thư mục cache={p1} ứng viên duy nhất={p2} phiên bản ưu tiên={p3} nguồn={p4} thời gian={p5} khối={p6} đường dẫn={p7}',
    '[gacha] 扫描 {p1} 个游戏目录后未找到跃迁缓存链接': '[gacha] Đã quét {p1} thư mục game mà không tìm thấy liên kết cache Bước Nhảy',
    '[gacha] 接口返回非零状态 retcode={p1} pool={p2} page={p3} message={p4}': '[gacha] Máy chủ trả trạng thái khác 0 retcode={p1} pool={p2} page={p3} message={p4}',

    # module/gacha/stats.py
    '统计已忽略未知卡池：{p1}': 'Thống kê đã bỏ qua banner không xác định: {p1}',

    # module/gacha/update.py
    '[gacha] 首选缓存鉴权失效(retcode={p1})，尝试回退候选 {p2}/{p3} ({p4})': '[gacha] Xác thực cache ưu tiên đã hết hạn (retcode={p1}), thử ứng viên dự phòng {p2}/{p3} ({p4})',

    # module/game/cloud.py
    '页面加载超时，正在刷新重试... ({a}/{b})': 'Tải trang quá thời gian, đang làm mới và thử lại... ({a}/{b})',
    '无窗口模式禁用 Pointer Lock 失败: {a}': 'Chế độ không cửa sổ: tắt Pointer Lock thất bại: {a}',
    '正在使用镜像源，浏览器镜像源：{a}，驱动镜像源：{b}': 'Đang dùng nguồn mirror, mirror trình duyệt: {a}, mirror driver: {b}',
    '正在下载浏览器和驱动...': 'Đang tải trình duyệt và driver...',
    '端口范围 {a}-{b} 均不可用，将使用系统分配的端口 {c}': 'Dải cổng {a}-{b} đều không dùng được, sẽ dùng cổng do hệ thống cấp {c}',
    '端口 {a} 无法绑定（{b}），正在查找可用端口...': 'Không gắn được cổng {a} ({b}), đang tìm cổng trống...',
    '将使用端口 {a} 启动浏览器': 'Sẽ dùng cổng {a} để mở trình duyệt',
    '已关闭正在运行的{a}浏览器': 'Đã đóng trình duyệt {a} đang chạy',
    '已连接到现有浏览器': 'Đã kết nối với trình duyệt có sẵn',
    '连接现有浏览器失败': 'Kết nối với trình duyệt có sẵn thất bại',
    '正在启动 {a} 浏览器': 'Đang mở trình duyệt {a}',
    '处理残留链接失败: {a}, 错误: {b}': 'Xử lý liên kết còn sót thất bại: {a}, lỗi: {b}',
    '浏览器启动失败: {a}': 'Mở trình duyệt thất bại: {a}',
    '删除残留文件失败: {a}, 错误: {b}': 'Xóa file còn sót thất bại: {a}, lỗi: {b}',
    '如果设置了浏览器启动参数，请去掉所有浏览器启动参数后重试': 'Nếu đã đặt tham số khởi động trình duyệt, hãy bỏ hết các tham số đó rồi thử lại',
    '如果仍然存在问题，请更换浏览器重试': 'Nếu vẫn còn lỗi, hãy đổi trình duyệt rồi thử lại',
    '加载初始配置成功': 'Tải cấu hình ban đầu thành công',
    '加载初始配置失败 {a}': 'Tải cấu hình ban đầu thất bại {a}',
    '登录信息保存成功。': 'Lưu thông tin đăng nhập thành công.',
    '保存 cookies 失败: {a}': 'Lưu cookies thất bại: {a}',
    '登录信息加载成功。': 'Tải thông tin đăng nhập thành công.',
    'cookies 文件不存在。': 'File cookies không tồn tại.',
    '加载 cookies 失败: {a}': 'Tải cookies thất bại: {a}',
    '点击进入游戏按钮游戏异常: {a}': 'Lỗi game khi bấm nút vào game: {a}',
    '游戏画面已加载': 'Hình ảnh game đã tải xong',
    '等待游戏画面加载超时，继续尝试': 'Chờ hình ảnh game tải quá thời gian, tiếp tục thử',
    '选择排队队列超时': 'Chọn hàng chờ quá thời gian',
    '检测到选择排队队列界面，配置开启了使用付费时间，选择快速队列': 'Phát hiện màn hình chọn hàng chờ, cấu hình bật dùng thời lượng trả phí, chọn hàng chờ nhanh',
    '当前账号付费时间不足，已切换为免费时间。': 'Thời lượng trả phí của tài khoản không đủ, đã chuyển sang thời lượng miễn phí.',
    '检测到选择排队队列界面，选择普通队列': 'Phát hiện màn hình chọn hàng chờ, chọn hàng chờ thường',
    '正在排队...': 'Đang xếp hàng...',
    '检测到云游戏启动界面，等待播放器出现...': 'Phát hiện màn hình khởi động game đám mây, đợi trình phát xuất hiện...',
    '当前状态: {a}': 'Trạng thái hiện tại: {a}',
    '云游戏已启动，等待游戏画面加载...': 'Game đám mây đã khởi động, đợi hình ảnh game tải xong...',
    '游戏已启动，无需排队，等待游戏画面加载...': 'Game đã khởi động, không cần xếp hàng, đợi hình ảnh game tải xong...',
    '等待排队异常: {a}': 'Lỗi khi chờ xếp hàng: {a}',
    '检测到付费时长耗尽弹窗，正在中断运行': 'Phát hiện cửa sổ hết thời lượng trả phí, đang dừng chạy',
    '已关闭所有后台浏览器': 'Đã đóng mọi trình duyệt chạy nền',
    '清理 chromedriver 进程时发生 psutil 错误：{a}': 'Lỗi psutil khi dọn tiến trình chromedriver: {a}',
    '相关页面和截图已经保存到：{a}': 'Các trang và ảnh chụp liên quan đã được lưu tại: {a}',
    '点击二维码登录按钮失败: {a}': 'Bấm nút đăng nhập bằng mã QR thất bại: {a}',
    '保存二维码失败，尝试截图保存: {a}': 'Lưu mã QR thất bại, thử lưu bằng ảnh chụp màn hình: {a}',
    '保存二维码失败: {a}': 'Lưu mã QR thất bại: {a}',
    '请使用手机米游社 APP 扫描二维码登录': 'Hãy dùng ứng dụng Miyoushe trên điện thoại quét mã QR để đăng nhập',
    '二维码图片位置: {a}': 'Vị trí ảnh mã QR: {a}',
    '二维码登录通知已达上限（{a}次），本轮不再推送': 'Thông báo đăng nhập bằng mã QR đã đạt giới hạn ({a} lần), lượt này không gửi nữa',
    '二维码登录通知已发送（{a}/{b}）': 'Đã gửi thông báo đăng nhập bằng mã QR ({a}/{b})',
    '二维码内容：': 'Nội dung mã QR:',
    '提示：你也可以将该内容自行生成二维码后再扫码登录。': 'Mẹo: bạn cũng có thể tự tạo mã QR từ nội dung này rồi quét để đăng nhập.',
    '发送二维码登录通知失败: {a}': 'Gửi thông báo đăng nhập bằng mã QR thất bại: {a}',
    '解析二维码内容失败: {a}': 'Phân tích nội dung mã QR thất bại: {a}',
    '删除二维码图片失败: {a}': 'Xóa ảnh mã QR thất bại: {a}',
    '扫码成功！请在手机上点击【确认登录】': 'Quét thành công! Hãy bấm [Xác nhận đăng nhập] trên điện thoại',
    '二维码已过期，正在刷新...': 'Mã QR đã hết hạn, đang làm mới...',
    '二维码已刷新，请重新扫描': 'Đã làm mới mã QR, hãy quét lại',
    '保存刷新后的二维码失败: {a}': 'Lưu mã QR sau khi làm mới thất bại: {a}',
    '刷新二维码失败: {a}': 'Làm mới mã QR thất bại: {a}',
    '正在切换到二维码登录...': 'Đang chuyển sang đăng nhập bằng mã QR...',
    '保存二维码截图失败: {a}': 'Lưu ảnh chụp mã QR thất bại: {a}',
    '等待扫码（二维码过期将自动刷新）...': 'Đang chờ quét mã (mã QR hết hạn sẽ tự làm mới)...',
    '等待二维码加载超时': 'Chờ mã QR tải quá thời gian',
    '切换二维码登录失败: {a}': 'Chuyển sang đăng nhập bằng mã QR thất bại: {a}',
    '详细错误:\n{a}': 'Lỗi chi tiết:\n{a}',
    '尝试导出页面失败: {a}': 'Thử xuất trang thất bại: {a}',
    '已切换回主文档': 'Đã chuyển về tài liệu chính',
    '切回主文档失败: {a}': 'Chuyển về tài liệu chính thất bại: {a}',
    '启动或连接浏览器失败 {a}': 'Mở hoặc kết nối trình duyệt thất bại {a}',
    '云游戏尚未进入游戏画面，请先启动游戏': 'Game đám mây chưa vào màn hình game, hãy mở game trước',
    '连接正在运行的云游戏失败: {a}': 'Kết nối với game đám mây đang chạy thất bại: {a}',
    '未登录': 'Chưa đăng nhập',
    '无窗口模式下检测到未登录，将以有窗口模式重启浏览器': 'Chế độ không cửa sổ phát hiện chưa đăng nhập, sẽ mở lại trình duyệt ở chế độ có cửa sổ',
    '请在浏览器中完成登录操作，超时时间：{a} 分钟': 'Hãy hoàn tất đăng nhập trong trình duyệt, thời gian chờ: {a} phút',
    '检测到登录成功': 'Đã phát hiện đăng nhập thành công',
    '登录完成，将重启为无窗口模式': 'Đăng nhập xong, sẽ khởi động lại ở chế độ không cửa sổ',
    '正在检测云游戏剩余时长...': 'Đang kiểm tra thời lượng game đám mây còn lại...',
    '无法识别剩余时长，将继续尝试进入游戏': 'Không nhận ra thời lượng còn lại, sẽ tiếp tục thử vào game',
    '云游戏剩余时长为 0，停止运行': 'Thời lượng game đám mây còn lại là 0, dừng chạy',
    '云游戏剩余时长：{a} 分钟（付费：{b} 分钟，免费：{c} 分钟）': 'Thời lượng game đám mây còn lại: {a} phút (trả phí: {b} phút, miễn phí: {c} phút)',
    '进入云游戏失败: {a}': 'Vào game đám mây thất bại: {a}',
    '进入云游戏成功': 'Vào game đám mây thành công',
    '检测到云游戏浏览器已最小化，视频帧可能停止更新，正在恢复窗口': 'Phát hiện trình duyệt game đám mây đang thu nhỏ, khung hình có thể ngừng cập nhật, đang mở lại cửa sổ',
    '当前平台不支持获取云游戏窗口句柄，将返回 None': 'Nền tảng hiện tại không hỗ trợ lấy handle cửa sổ game đám mây, sẽ trả về None',
    '首次启动未检测到 UID，战斗二倍速将在下次启动时自动配置': 'Lần đầu khởi động không phát hiện UID, tốc độ chiến đấu x2 sẽ được tự cấu hình ở lần khởi động sau',
    '关闭浏览器成功': 'Đóng trình duyệt thành công',
    '检测到由小助手启动的浏览器，已成功关闭': 'Phát hiện trình duyệt do trợ lý mở, đã đóng thành công',
    '检测到由小助手启动的浏览器，关闭失败: {a}': 'Phát hiện trình duyệt do trợ lý mở, đóng thất bại: {a}',

    # module/game/epic.py
    'Epic 启动[识别按钮]：已点击 HoYoPlay 开始游戏，停止按钮操作': 'Khởi động Epic [nhận nút]: đã bấm Bắt đầu game của HoYoPlay, dừng thao tác nút',
    'Epic 启动[打开协议]：通过系统协议请求渠道启动 {a}': 'Khởi động Epic [mở giao thức]: yêu cầu kênh khởi động qua giao thức hệ thống {a}',
    'Epic 启动[等待启动器]：已确认渠道 HoYoPlay 窗口 hwnd={a}': 'Khởi động Epic [chờ trình khởi chạy]: đã xác nhận cửa sổ HoYoPlay hwnd={a}',
    'Epic 启动[等待游戏]：等待星铁窗口': 'Khởi động Epic [chờ game]: đang chờ cửa sổ Star Rail',
    'Epic 启动[完成]：星铁窗口已出现，初始化及登录由现有进入游戏流程确认': 'Khởi động Epic [xong]: cửa sổ Star Rail đã xuất hiện, phần khởi tạo và đăng nhập do quy trình vào game hiện có xác nhận',

    # module/game/launcher.py
    '启动器路径不存在：{a}': 'Đường dẫn trình khởi chạy không tồn tại: {a}',
    '启动器启动：{a}{b}': 'Khởi động trình khởi chạy: {a}{b}',
    '启动启动器时发生错误': 'Có lỗi khi khởi động trình khởi chạy',
    '启动启动器时发生错误：{a}': 'Có lỗi khi khởi động trình khởi chạy: {a}',
    '启动器终止：{a}': 'Kết thúc trình khởi chạy: {a}',
    '终止启动器时发生错误：{a}': 'Có lỗi khi kết thúc trình khởi chạy: {a}',

    # module/game/local.py
    '正在启动触屏模式': 'Đang bật chế độ cảm ứng',
    '游戏已运行，复用现有游戏窗口': 'Game đang chạy, dùng lại cửa sổ game hiện có',
    '游戏路径不存在：{a}': 'Đường dẫn game không tồn tại: {a}',
    '未知的游戏启动方式：{a}': 'Cách khởi động game không xác định: {a}',
    '游戏进程已在运行，等待游戏窗口就绪': 'Tiến trình game đang chạy, chờ cửa sổ game sẵn sàng',
    '游戏启动：{a}': 'Khởi động game: {a}',
    '启动游戏时发生错误': 'Có lỗi khi khởi động game',
    '启动游戏时发生错误：{a}': 'Có lỗi khi khởi động game: {a}',
    '游戏终止：{a}': 'Kết thúc game: {a}',
    '终止游戏时发生错误：{a}': 'Có lỗi khi kết thúc game: {a}',

    # module/game/playcover.py
    'PlayCover 游戏分辨率为 {a}×{b}，截图会缩放到 1280×720，建议在 PlayCover 中设为 1280×720': 'Độ phân giải game PlayCover là {a}×{b}, ảnh chụp sẽ co giãn về 1280×720, nên đặt 1280×720 trong PlayCover',
    '已在后台启动 PlayCover 中的星穹铁道，等待 MaaTools 就绪': 'Đã mở Honkai: Star Rail trong PlayCover ở chế độ nền, đợi MaaTools sẵn sàng',
    '已重新连接 PlayCover 中的游戏': 'Đã kết nối lại với game trong PlayCover',
    '已关闭 PlayCover 中的星穹铁道': 'Đã đóng Honkai: Star Rail trong PlayCover',

    # module/overview/history.py
    '跳过无效的运行记录 {p1}：{p2}': 'Bỏ qua bản ghi chạy không hợp lệ {p1}: {p2}',

    # module/overview/run_data.py
    '无法预览步骤，将按运行记录更新：{p1}': 'Không xem trước được các bước, sẽ cập nhật theo bản ghi chạy: {p1}',

    # module/overview/snapshot.py
    '总览无法读取 {p1}': 'Tổng quan không đọc được {p1}',

    # module/update/helper_app.py
    '备份清理程序启动 PID={a} cwd={b} 备份={c}': 'Chương trình dọn bản sao lưu khởi động PID={a} cwd={b} sao lưu={c}',
    '等待旧版更新器退出超时，跳过旧版更新器备份清理: PID={a}': 'Chờ trình cập nhật cũ thoát quá thời gian, bỏ qua dọn bản sao lưu của trình cập nhật cũ: PID={a}',
    '已清理旧版更新器备份: {a}': 'Đã dọn bản sao lưu của trình cập nhật cũ: {a}',
    '无法删除旧版更新器备份: {a}': 'Không xóa được bản sao lưu của trình cập nhật cũ: {a}',
    'March7th Updater 进程入口 PID={a} cwd={b} argv={c}': 'Điểm vào tiến trình March7th Updater PID={a} cwd={b} argv={c}',

    # module/update/update_handler.py
    '无法删除已有下载文件: {a}': 'Không xóa được file đã tải trước đó: {a}',
    '开始下载: {a} (尝试 {b}/{c})': 'Bắt đầu tải: {a} (lần thử {b}/{c})',
    '下载完成: {a}': 'Tải xong: {a}',
    '下载失败 (第{a}次): {b} — 请检查网络连接是否正常': 'Tải thất bại (lần {a}): {b} — hãy kiểm tra kết nối mạng',
    '{a}秒后重试...': 'Thử lại sau {a} giây...',
    '删除临时下载文件失败: {a}': 'Xóa file tải tạm thất bại: {a}',
    '达到最大重试次数，放弃下载': 'Đã đạt số lần thử tối đa, bỏ tải',
    '解压完成: {a}': 'Giải nén xong: {a}',
    '解压失败: {a}': 'Giải nén thất bại: {a}',
    '覆盖完成: {a}': 'Ghi đè xong: {a}',
    '覆盖失败: {a}': 'Ghi đè thất bại: {a}',
    '清理完成: {a}': 'Dọn dẹp xong: {a}',
    '清理失败: {a}': 'Dọn dẹp thất bại: {a}',

    # module/update/version_check.py
    'Mirror酱 确认已是最新版本: {a}': 'Mirror酱 xác nhận đã là bản mới nhất: {a}',
    'Mirror酱 发现新版本: {a}': 'Mirror酱 phát hiện bản mới: {a}',
    'GitHub Token 包含无效字符': 'GitHub Token có ký tự không hợp lệ',
    'GitHub 更新接口失败: {a}: {b}: {c}': 'Máy chủ cập nhật GitHub lỗi: {a}: {b}: {c}',
    'GitHub 更新接口返回 HTTP 403，改用 GitHub Releases 页面: {a}': 'Máy chủ cập nhật GitHub trả HTTP 403, chuyển sang trang GitHub Releases: {a}',
    'GitHub 发现新版本: {a}': 'GitHub phát hiện bản mới: {a}',
    'GitHub 确认已是最新版本: {a}': 'GitHub xác nhận đã là bản mới nhất: {a}',
    '更新检测使用代理: {a}': 'Kiểm tra cập nhật dùng proxy: {a}',
    'Mirror酱 检测失败: {a}': 'Mirror酱 kiểm tra thất bại: {a}',
    'Mirror酱 检测失败，回退到 GitHub: {a}': 'Mirror酱 kiểm tra thất bại, chuyển về GitHub: {a}',

    # tasks/activity/__init__.py
    '开始检测活动': 'Bắt đầu kiểm tra sự kiện',
    '未检测到任何活动': 'Không phát hiện sự kiện nào',

    # tasks/activity/activitytemplate.py
    '活动使用培养目标副本: {a} - {b}': 'Sự kiện dùng phó bản của mục tiêu bồi dưỡng: {a} - {b}',
    '获取培养目标副本失败: {a}': 'Lấy phó bản của mục tiêu bồi dưỡng thất bại: {a}',

    # tasks/activity/checkInactivity.py
    '检测到{a}奖励': 'Phát hiện thưởng {a}',
    '领取{a}奖励完成': 'Nhận thưởng {a} xong',

    # tasks/activity/doubleactivity.py
    '{a}未执行副本，可能是体力不足，跳过重试': '{a} chưa chạy phó bản, có thể thiếu thể lực, bỏ qua thử lại',
    '{a}副本执行失败，Power.process返回值异常：{b}': '{a} chạy phó bản thất bại, Power.process trả giá trị bất thường: {b}',
    '{a}剩余次数：{b}': '{a} số lần còn lại: {b}',

    # tasks/activity/journey_highlights_notification.py
    '活动日历截图拼接失败，跳过本次提醒': 'Ghép ảnh chụp lịch sự kiện thất bại, bỏ qua lần nhắc này',
    '活动日历滚动次数已达上限，未能获取完整截图，跳过本次提醒': 'Số lần cuộn lịch sự kiện đã đạt giới hạn, không lấy được ảnh chụp đầy đủ, bỏ qua lần nhắc này',
    '未能成功获取活动热点截图': 'Không lấy được ảnh chụp điểm nóng sự kiện',
    '获取奖励指南截图 过程中发生错误: {a}': 'Có lỗi khi lấy ảnh chụp hướng dẫn phần thưởng: {a}',

    # tasks/base/genshin_starRail_fps_unlocker.py
    '没有找到可用更新，请稍后再试': 'Không tìm thấy bản cập nhật dùng được, vui lòng thử lại sau',

    # tasks/base/pythonchecker.py
    '没有在环境变量中找到可用的 Python 路径': 'Không tìm thấy đường dẫn Python dùng được trong biến môi trường',
    '如果已经修改了环境变量，请尝试重启程序，包括图形界面': 'Nếu đã sửa biến môi trường, hãy thử khởi động lại chương trình, kể cả giao diện',
    '可以通过在 cmd 中输入 python -V 自行判断是否成功': 'Có thể tự kiểm tra thành công chưa bằng cách gõ python -V trong cmd',
    '也可卸载后重新运行或在 config.yaml 中手动修改 python_exe_path': 'Cũng có thể gỡ rồi chạy lại, hoặc tự sửa python_exe_path trong config.yaml',
    '== 即将开始自动安装 Python 3.11.5 64bit ==': '== Sắp tự động cài Python 3.11.5 64bit ==',
    '开始下载: {a}': 'Bắt đầu tải: {a}',
    '下载失败: {a}': 'Tải thất bại: {a}',
    '安装完成': 'Cài đặt xong',
    '安装失败: {a}': 'Cài đặt thất bại: {a}',
    '安装完成，请重启程序，包括图形界面': 'Cài đặt xong, hãy khởi động lại chương trình, kể cả giao diện',
    'Python 版本过低: {a} < 3.7': 'Phiên bản Python quá thấp: {a} < 3.7',
    '不支持 32 位 Python': 'Không hỗ trợ Python 32 bit',
    'pip 安装失败': 'Cài pip thất bại',

    # tasks/base/screen_test.py
    '共 {a} 个待测界面': 'Có {a} màn hình cần kiểm tra',
    '测试顺序：{a}': 'Thứ tự kiểm tra: {a}',
    '已验证起点：主界面': 'Đã xác nhận điểm bắt đầu: màn hình chính',
    '[{a}/{b}] {c} 成功（{d}）': '[{a}/{b}] {c} thành công ({d})',
    '[{a}/{b}] {c} 失败（{d}）：{e}': '[{a}/{b}] {c} thất bại ({d}): {e}',
    '无法回到主界面，测试终止': 'Không quay về được màn hình chính, dừng kiểm tra',
    '已验证返回主界面': 'Đã xác nhận quay về màn hình chính',
    '测试结束后无法返回主界面：{a}': 'Kiểm tra xong nhưng không quay về được màn hình chính: {a}',
    '测试完成，成功 {a} 页，失败 {b} 页，未测 {c} 页': 'Kiểm tra xong, thành công {a} trang, thất bại {b} trang, chưa kiểm tra {c} trang',
    '存在不可达界面，跳过剩余': 'Có màn hình không tới được, bỏ qua phần còn lại',

    # tasks/base/universe_expansion.py
    '扩展装置滑动回执暂不可用，先复核当前玩法：{a}': 'Tạm thời chưa có phản hồi trượt của thiết bị mở rộng, kiểm tra lại cách chơi hiện tại trước: {a}',

    # tasks/challenge/apocalyptic.py
    '准备{a}': 'Chuẩn bị {a}',
    '查找第{a}层失败': 'Tìm tầng {a} thất bại',
    '第{a}层星数{b}': 'Tầng {a} được {b} sao',
    '第{a}层挑战失败': 'Khiêu chiến tầng {a} thất bại',
    '开始挑战第{a}层': 'Bắt đầu khiêu chiến tầng {a}',
    '配置队伍失败': 'Thiết lập đội thất bại',
    '开始关卡失败': 'Bắt đầu màn thất bại',
    '战斗完成': 'Chiến đấu xong',
    '战斗失败': 'Chiến đấu thất bại',
    '点击关卡失败': 'Bấm vào màn thất bại',
    '未进入末日幻影普通关两队编队界面': 'Chưa vào màn hình xếp hai đội ở màn thường Ảo Ảnh Tận Thế',
    '选择buff失败': 'Chọn buff thất bại',
    '没有找到{a}对应的节点': 'Không tìm thấy nút tương ứng với {a}',
    '开始挑战': 'Bắt đầu khiêu chiến',
    '进入第{a}间': 'Vào phòng {a}',
    '战斗超时': 'Chiến đấu quá thời gian',
    '尝试开启自动战斗': 'Thử bật tự động chiến đấu',
    '末日幻影奖励领取完成': 'Đã nhận xong thưởng Ảo Ảnh Tận Thế',
    '末日幻影没有发现可领取的奖励': 'Ảo Ảnh Tận Thế không có thưởng để nhận',
    '领取星琼失败': 'Nhận Ngọc Ánh Sao thất bại',

    # tasks/challenge/basechallenge.py
    '星数：{a}': 'Số sao: {a}',
    '{a}未刷新': '{a} chưa làm mới',
    '未等到增益效果选择弹窗': 'Không đợi được cửa sổ chọn hiệu ứng tăng cường',
    '未找到增益选项': 'Không tìm thấy lựa chọn tăng cường',
    '装配效果后弹窗未关闭，重新选择增益': 'Cửa sổ chưa đóng sau khi lắp hiệu ứng, chọn lại tăng cường',
    '增益效果装配失败': 'Lắp hiệu ứng tăng cường thất bại',

    # tasks/challenge/purefiction.py
    '结算后返回虚构叙事失败': 'Sau khi tổng kết không quay về được Kể Chuyện Hư Cấu',

    # tasks/challenge/stellar.py
    '已点击{a}': 'Đã bấm {a}',
    '未发现模式切换入口，按常规模式执行': 'Không thấy lối vào đổi chế độ, chạy theo chế độ thường',
    '已确认{a}': 'Đã xác nhận {a}',
    '星启模式第{a}层星数{b}': 'Chế độ Starward tầng {a} được {b} sao',
    '配置星启节点{a}队伍': 'Thiết lập đội cho nút Starward {a}',
    '配置星启节点{a}增益': 'Thiết lập tăng cường cho nút Starward {a}',
    '已进入星启节点{a}准备画面': 'Đã vào màn hình chuẩn bị nút Starward {a}',
    '点击{a}，等待节点准备画面': 'Bấm {a}, chờ màn hình chuẩn bị nút',
    '{a}星启挑战失败，结束本次挑战': '{a} khiêu chiến Starward thất bại, kết thúc lần khiêu chiến này',
    '{a}星启模式挑战完成': '{a} khiêu chiến chế độ Starward xong',
    '{a}星启模式挑战失败': '{a} khiêu chiến chế độ Starward thất bại',
    '{a}星启模式最高关已满星，跳过挑战': '{a} màn cao nhất chế độ Starward đã đủ sao, bỏ qua khiêu chiến',
    '进入星启节点{a}，执行队伍{b}秘技并开怪': 'Vào nút Starward {a}, dùng Bí kỹ của đội {b} rồi mở trận',

    # tasks/character_export/__init__.py
    '角色面板已导出到 {a}，共 {b} 个角色，{c} 个有警告，{d} 个读取失败': 'Đã xuất bảng nhân vật ra {a}, tổng {b} nhân vật, {c} có cảnh báo, {d} đọc thất bại',
    '读取中断（连续 {a}/{b}）：{c}': 'Đọc bị gián đoạn (liên tiếp {a}/{b}): {c}',
    '顶栏拖过头了，退回一段': 'Thanh trên cùng kéo quá đà, lùi lại một đoạn',
    '{a}（{b}）读取失败，已跳过': '{a} ({b}) đọc thất bại, đã bỏ qua',
    '[{a}] {b}（{c}/{d}）{e} 级 {f} 魂': '[{a}] {b} ({c}/{d}) cấp {e} tinh hồn {f}',

    # tasks/daily/daily.py
    '当前环境不支持{a}，本轮跳过': 'Môi trường hiện tại không hỗ trợ {a}, lượt này bỏ qua',
    '差分宇宙固定次数为 0，跳过执行并记录本轮时间': 'Số lần cố định của Vũ Trụ Sai Phân là 0, bỏ qua và ghi thời gian lượt này',
    '差分宇宙固定次数（{a}）已完成 {b}/{c}，跳过执行': 'Số lần cố định của Vũ Trụ Sai Phân ({a}) đã xong {b}/{c}, bỏ qua',
    '差分宇宙固定次数进度（{a}）：{b}/{c}，继续运行剩余 {d} 次': 'Tiến độ số lần cố định của Vũ Trụ Sai Phân ({a}): {b}/{c}, chạy tiếp {d} lần còn lại',
    '差分宇宙本轮未完成，不计入固定次数，下次将从 {a} {b}/{c} 继续': 'Lượt này Vũ Trụ Sai Phân chưa xong, không tính vào số lần cố định, lần sau sẽ tiếp từ {a} {b}/{c}',
    '差分宇宙固定次数（{a}）已完成 {b}/{c}': 'Số lần cố định của Vũ Trụ Sai Phân ({a}) đã xong {b}/{c}',
    '差分宇宙固定次数已全部完成，记录本轮执行时间': 'Đã xong toàn bộ số lần cố định của Vũ Trụ Sai Phân, ghi thời gian chạy lượt này',
    '收尾领奖': 'Nhận thưởng cuối',
    '今天的实训活跃度已满，不用再领': 'Điểm hoạt động Huấn luyện hôm nay đã đầy, không cần nhận nữa',

    # tasks/daily/ember_exchange.py
    '「{a}」自动购买尚未刷新': '«{a}» tự mua chưa làm mới',
    '余烬兑换每月自动购买尚未刷新': 'Đổi Tàn Lửa tự mua hằng tháng chưa làm mới',
    '准备进行余烬兑换每月购买': 'Chuẩn bị mua hằng tháng ở Đổi Tàn Lửa',
    '「{a}」购买未完成，本次不记录时间': '«{a}» chưa mua xong, lần này không ghi thời gian',
    '检测到未命中商品：{a}，准备下滚后补扫': 'Phát hiện món chưa trúng: {a}, chuẩn bị cuộn xuống quét bổ sung',
    '「{a}」下滚补扫后仍未完成，本次不记录时间': '«{a}» cuộn xuống quét bổ sung vẫn chưa xong, lần này không ghi thời gian',
    '余烬兑换每月自动购买失败: {a}': 'Đổi Tàn Lửa tự mua hằng tháng thất bại: {a}',
    '多次尝试后仍未能从手机菜单进入商店': 'Thử nhiều lần vẫn không vào được cửa hàng từ menu điện thoại',
    '多次尝试后仍未找到兑换商店入口': 'Thử nhiều lần vẫn không tìm thấy lối vào cửa hàng đổi',
    '多次尝试后仍未找到余烬兑换标签': 'Thử nhiều lần vẫn không tìm thấy tab Đổi Tàn Lửa',
    '多次尝试后仍未确认余烬兑换标签已选中': 'Thử nhiều lần vẫn không xác nhận được tab Đổi Tàn Lửa đã được chọn',
    '尚未看到商店，尝试按 ESC 关闭入口动画': 'Chưa thấy cửa hàng, thử nhấn ESC để tắt hoạt ảnh lối vào',
    '「{a}」已售罄，本月视为已处理': '«{a}» đã bán hết, tháng này coi như đã xử lý',
    '尝试购买「{a}」': 'Thử mua «{a}»',
    '点击「{a}」失败': 'Bấm «{a}» thất bại',
    '未进入「{a}」购买界面': 'Chưa vào màn hình mua «{a}»',
    '未找到「{a}」购买界面的确认按钮': 'Không tìm thấy nút xác nhận ở màn hình mua «{a}»',
    '未检测到「{a}」购买成功弹窗': 'Không phát hiện cửa sổ mua thành công «{a}»',
    '「{a}」购买完成': 'Mua «{a}» xong',
    '未找到符合购买条件的「{a}」': 'Không tìm thấy «{a}» đủ điều kiện mua',
    '「{a}」上方区域未识别到“超值”，跳过': 'Vùng phía trên «{a}» không nhận ra chữ "Siêu hời", bỏ qua',
    '「{a}」未识别到可兑换数量，但识别到已售罄，视为本月已处理': '«{a}» không nhận ra số lượng đổi được, nhưng nhận ra đã bán hết, coi như tháng này đã xử lý',
    '「{a}」上方区域未识别到可兑换数量，OCR结果：{b}': 'Vùng phía trên «{a}» không nhận ra số lượng đổi được, kết quả OCR: {b}',
    '检测到「{a}」可兑换：{b}/{c}': 'Phát hiện «{a}» đổi được: {b}/{c}',
    '「{a}」识别到的上限为 {b}，预期为 {c}，跳过': '«{a}» nhận ra giới hạn là {b}, dự kiến là {c}, bỏ qua',
    '「{a}」当前可兑换数量为 0，本月视为已处理': '«{a}» hiện đổi được 0, tháng này coi như đã xử lý',
    '「{a}」当前兑换数量已为 {b}（目标 {c}），无需点击加号': '«{a}» số lượng đổi hiện đã là {b} (mục tiêu {c}), không cần bấm dấu cộng',
    '「{a}」需要点击加号 {b} 次（当前：{c}，目标：{d}）': '«{a}» cần bấm dấu cộng {b} lần (hiện: {c}, mục tiêu: {d})',
    '「{a}」第 {b} 次点击加号时未找到加号按钮（当前：{c}，目标：{d}）': '«{a}» lần bấm dấu cộng thứ {b} không tìm thấy nút dấu cộng (hiện: {c}, mục tiêu: {d})',
    '「{a}」重试点击加号成功，当前兑换数量已达到 {b}/{c}': '«{a}» bấm lại dấu cộng thành công, số lượng đổi đã đạt {b}/{c}',
    '「{a}」重试点击加号成功，当前兑换数量：{b}/{c}': '«{a}» bấm lại dấu cộng thành công, số lượng đổi hiện tại: {b}/{c}',
    '「{a}」点击加号重试已超过上限（{b} 次），共点击 {c} 次，当前识别兑换数量：{d}，目标数量：{e}，按原流程继续': '«{a}» số lần thử lại bấm dấu cộng đã vượt giới hạn ({b} lần), tổng đã bấm {c} lần, số lượng nhận ra hiện tại: {d}, mục tiêu: {e}, tiếp tục theo quy trình cũ',
    '「{a}」点击加号未检测到数量增加（上次：{b}，当前：{c}，目标：{d}），准备重试（{e}/{f}）': '«{a}» bấm dấu cộng nhưng số lượng không tăng (lần trước: {b}, hiện: {c}, mục tiêu: {d}), chuẩn bị thử lại ({e}/{f})',
    '「{a}」点击加号次数已达上限（{b} 次），当前识别兑换数量：{c}，目标数量：{d}，按原流程继续': '«{a}» số lần bấm dấu cộng đã đạt giới hạn ({b} lần), số lượng nhận ra hiện tại: {c}, mục tiêu: {d}, tiếp tục theo quy trình cũ',
    '余烬兑换下滚补扫失败: {a}': 'Đổi Tàn Lửa cuộn xuống quét bổ sung thất bại: {a}',
    '余烬兑换结束后未能回到主界面，请检查当前游戏画面': 'Sau khi Đổi Tàn Lửa xong không quay về được màn hình chính, hãy kiểm tra màn hình game hiện tại',
    '余烬兑换结束后返回主界面失败: {a}': 'Sau khi Đổi Tàn Lửa xong quay về màn hình chính thất bại: {a}',

    # tasks/daily/fight.py
    '锄大地路径不存在: {a}': 'Đường dẫn càn quét bản đồ không tồn tại: {a}',
    '开始安装依赖': 'Bắt đầu cài thư viện phụ thuộc',
    '依赖安装失败': 'Cài thư viện phụ thuộc thất bại',
    '依赖安装成功': 'Cài thư viện phụ thuộc thành công',
    '准备锄大地': 'Chuẩn bị càn quét bản đồ',
    '锄大地功能仅支持 Windows 平台': 'Càn quét bản đồ chỉ hỗ trợ Windows',
    '锄大地不支持无界面模式运行': 'Càn quét bản đồ không chạy được ở chế độ không giao diện',
    '开始锄大地': 'Bắt đầu càn quét bản đồ',
    '锄大地失败': 'Càn quét bản đồ thất bại',
    '锄大地日志路径: {a}': 'Đường dẫn nhật ký càn quét bản đồ: {a}',

    # tasks/daily/photo.py
    '准备拍照': 'Chuẩn bị chụp ảnh',
    '拍照完成': 'Chụp ảnh xong',
    '拍照失败: {a}': 'Chụp ảnh thất bại: {a}',

    # tasks/daily/synthesis.py
    '准备合成材料': 'Chuẩn bị tổng hợp nguyên liệu',
    '合成材料完成': 'Tổng hợp nguyên liệu xong',
    '合成材料失败': 'Tổng hợp nguyên liệu thất bại',
    '合成材料失败: {a}': 'Tổng hợp nguyên liệu thất bại: {a}',
    '未确认合成数量为 1 且只消耗 3 个熄灭原核': 'Chưa xác nhận số lượng tổng hợp là 1 và chỉ tiêu 3 Lõi Tắt Lửa',
    '熄灭原核库存不足，跳过实训合成': 'Không đủ Lõi Tắt Lửa, bỏ qua tổng hợp cho Huấn luyện',
    '准备合成自塑尘脂': 'Chuẩn bị tổng hợp Self-Modeling Resin',
    '自塑尘脂已达上限，无需合成': 'Self-Modeling Resin đã đạt giới hạn, không cần tổng hợp',
    '自塑尘脂合成材料不足，保留本月任务，下次运行重试': 'Không đủ nguyên liệu tổng hợp Self-Modeling Resin, giữ nhiệm vụ tháng này, lần chạy sau thử lại',
    '自塑尘脂合成完成': 'Tổng hợp Self-Modeling Resin xong',
    '自塑尘脂合成失败': 'Tổng hợp Self-Modeling Resin thất bại',
    '自塑尘脂合成失败: {a}': 'Tổng hợp Self-Modeling Resin thất bại: {a}',
    '准备合成消耗品': 'Chuẩn bị tổng hợp vật phẩm tiêu hao',
    '合成消耗品完成': 'Tổng hợp vật phẩm tiêu hao xong',
    '合成消耗品失败': 'Tổng hợp vật phẩm tiêu hao thất bại',
    '合成消耗品失败: {a}': 'Tổng hợp vật phẩm tiêu hao thất bại: {a}',
    '准备使用消耗品': 'Chuẩn bị dùng vật phẩm tiêu hao',
    '使用消耗品完成': 'Dùng vật phẩm tiêu hao xong',
    '没有可用的消耗品，尝试合成': 'Không có vật phẩm tiêu hao dùng được, thử tổng hợp',
    '使用消耗品失败': 'Dùng vật phẩm tiêu hao thất bại',
    '使用消耗品失败: {a}': 'Dùng vật phẩm tiêu hao thất bại: {a}',
    '3星光锥自动叠加缺乏维护，已禁用，跳过执行': 'Tự cộng dồn Nón Ánh Sáng 3 sao thiếu bảo trì, đã tắt, bỏ qua',
    '准备3星光锥自动叠加': 'Chuẩn bị tự cộng dồn Nón Ánh Sáng 3 sao',
    '点击排序按钮': 'Bấm nút sắp xếp',
    '按稀有度排序': 'Sắp xếp theo độ hiếm',
    '升序排序光锥': 'Sắp xếp Nón Ánh Sáng tăng dần',
    '开始叠加3星光锥': 'Bắt đầu cộng dồn Nón Ánh Sáng 3 sao',
    '检测到光锥位置: {a}': 'Phát hiện vị trí Nón Ánh Sáng: {a}',
    '光锥详情检测结果: 3星:{a}, 4星:{b}, 5星:{c}': 'Kết quả kiểm tra chi tiết Nón Ánh Sáng: 3 sao:{a}, 4 sao:{b}, 5 sao:{c}',
    '跳过4星、5星光锥': 'Bỏ qua Nón Ánh Sáng 4 sao, 5 sao',
    '找到3星光锥位置: {a}': 'Tìm thấy vị trí Nón Ánh Sáng 3 sao: {a}',
    '3星光锥叠加完成，继续查找': 'Cộng dồn Nón Ánh Sáng 3 sao xong, tìm tiếp',
    '本光锥未出现叠加结果，继续查找': 'Nón Ánh Sáng này không ra kết quả cộng dồn, tìm tiếp',
    '3星光锥自动叠加失败: {a}': 'Tự cộng dồn Nón Ánh Sáng 3 sao thất bại: {a}',

    # tasks/game/__init__.py
    '开始运行': 'Bắt đầu chạy',
    '切换到游戏窗口': 'Chuyển sang cửa sổ game',
    '暂未连接到正在运行的云游戏，重新连接（{a}/{b}）': 'Chưa kết nối được với game đám mây đang chạy, kết nối lại ({a}/{b})',
    '云游戏会话未就绪，workflow 未执行': 'Phiên game đám mây chưa sẵn sàng, Quy trình chưa chạy',
    '未检测到游戏窗口，workflow 未执行': 'Không phát hiện cửa sổ game, Quy trình chưa chạy',
    '{a}，workflow 未执行': '{a}, Quy trình chưa chạy',
    '切换到游戏窗口失败，workflow 未执行': 'Chuyển sang cửa sổ game thất bại, Quy trình chưa chạy',
    '已关闭 Android 启动时的网络提示，重新检查游戏画面': 'Đã đóng thông báo mạng lúc khởi động Android, kiểm tra lại màn hình game',
    '检测到登录过期，尝试自动登录': 'Phát hiện đăng nhập hết hạn, thử tự đăng nhập',
    '尝试恢复登录网络异常（{a}/6），等待游戏画面变化': 'Mạng gặp sự cố khi thử khôi phục đăng nhập ({a}/6), chờ màn hình game thay đổi',
    '游戏路径更新成功：{a}': 'Cập nhật đường dẫn game thành công: {a}',
    '暂未确认云游戏会话，等待复核：{a}': 'Chưa xác nhận được phiên game đám mây, chờ kiểm tra lại: {a}',
    '尝试启动游戏时发生错误：{a}': 'Có lỗi khi thử khởi động game: {a}',
    '暂未读取到当前游戏路径，沿用已配置的路径。{a}': 'Chưa đọc được đường dẫn game hiện tại, dùng tiếp đường dẫn đã cấu hình. {a}',
    '开始播放音频': 'Bắt đầu phát âm thanh',
    '播放音频完成': 'Phát âm thanh xong',
    '播放音频时发生错误：{a}': 'Có lỗi khi phát âm thanh: {a}',
    '停止运行': 'Dừng chạy',
    '已保留本地游戏现场，等待下一轮定时运行': 'Đã giữ nguyên game trên máy, chờ lượt hẹn giờ kế tiếp',
    '等待正在运行的{a}结束后再开始下一轮': 'Đợi {a} đang chạy kết thúc rồi mới bắt đầu lượt mới',
    '运行锁不可用（{a}），无法确认是否已有其他任务在运行，照常开始下一轮': 'Khóa chạy không dùng được ({a}), không xác định được có nhiệm vụ khác đang chạy không, vẫn bắt đầu lượt mới',
    '未找到米哈游启动器路径': 'Không tìm thấy đường dẫn trình khởi chạy miHoYo',
    '已点击稍后更新启动器按钮': 'Đã bấm nút để cập nhật trình khởi chạy sau',
    '已点击启动器更新按钮，等待更新完成...': 'Đã bấm nút cập nhật trình khởi chạy, đợi cập nhật xong...',
    '等待启动器更新超时': 'Chờ trình khởi chạy cập nhật quá thời gian',
    '启动器更新完成': 'Trình khởi chạy đã cập nhật xong',
    '已点击更新游戏按钮，等待更新完成...': 'Đã bấm nút cập nhật game, đợi cập nhật xong...',
    '检测到重试按钮，正在点击...': 'Phát hiện nút thử lại, đang bấm...',
    '等待游戏更新超时': 'Chờ game cập nhật quá thời gian',
    '游戏更新完成': 'Game đã cập nhật xong',
    '未找到更新游戏按钮，可能已是最新版本': 'Không tìm thấy nút cập nhật game, có thể đã là bản mới nhất',
    '已点击预下载按钮...': 'Đã bấm nút tải trước...',
    '未找到预下载按钮，可能已是最新版本': 'Không tìm thấy nút tải trước, có thể đã là bản mới nhất',
    '未能确认开拓力恢复时间：{a}': 'Không xác định được thời gian hồi Sức Mạnh Khai Phá: {a}',

    # tasks/game/login_switch.py
    '游戏内切换账号：{a}': 'Đổi tài khoản trong game: {a}',
    '启动后在游戏登录框里切换到「{a}」（{b}）': 'Sau khi khởi động, đổi sang «{a}» ({b}) trong khung đăng nhập của game',

    # tasks/game/starrailcontroller.py
    '读取注册表值时发生错误: {a}': 'Có lỗi khi đọc giá trị registry: {a}',
    '写入注册表值时发生错误: {a}': 'Có lỗi khi ghi giá trị registry: {a}',
    '游戏所在显示器的工作区无法容纳 {a}x{b} 的游戏窗口，请移动到更大的显示器或在游戏内切换全屏': 'Vùng làm việc của màn hình chứa game không đủ cho cửa sổ game {a}x{b}, hãy chuyển sang màn hình lớn hơn hoặc đổi sang toàn màn hình trong game',
    '已请求将游戏窗口调整为 {a}x{b}，正在重新检查': 'Đã yêu cầu đổi cửa sổ game thành {a}x{b}, đang kiểm tra lại',
    '游戏分辨率: {a}x{b}，请在游戏设置内手动切换为 {c}x{d} 窗口（没有窗口再选择全屏幕）运行': 'Độ phân giải game: {a}x{b}, hãy tự đổi sang cửa sổ {c}x{d} trong cài đặt game (không có cửa sổ thì chọn toàn màn hình)',
    '将在 {a} 秒后重新检查分辨率（第 {b}/{c} 次）': 'Sẽ kiểm tra lại độ phân giải sau {a} giây (lần {b}/{c})',
    '游戏分辨率: {a}x{b} 请在游戏设置内切换为 {c}x{d} 窗口或全屏运行': 'Độ phân giải game: {a}x{b}, hãy đổi sang cửa sổ {c}x{d} hoặc toàn màn hình trong cài đặt game',
    '桌面分辨率: {a}x{b} 你可能需要更大的显示器或使用 HDMI/VGA 显卡欺骗器': 'Độ phân giải màn hình: {a}x{b}, bạn có thể cần màn hình lớn hơn hoặc dùng bộ giả lập màn hình HDMI/VGA',
    '游戏分辨率: {a}x{b} 请在游戏设置内切换为 {c}:{d} 比例': 'Độ phân giải game: {a}x{b}, hãy đổi sang tỷ lệ {c}:{d} trong cài đặt game',
    '游戏分辨率: {a}x{b} ≠ {c}x{d} 可能出现未预期的错误': 'Độ phân giải game: {a}x{b} ≠ {c}x{d}, có thể xảy ra lỗi không mong muốn',
    '无法读取或修改游戏战斗设置，跳过自动战斗与二倍速检测：{a}': 'Không đọc hoặc sửa được cài đặt chiến đấu của game, bỏ qua kiểm tra tự động chiến đấu và tốc độ x2: {a}',

    # tasks/power/power.py
    '开始清体力': 'Bắt đầu Tiêu thể lực',
    '历战余响本周奖励次数已用完': 'Số lần nhận thưởng Dư Âm Chiến Đấu tuần này đã hết',
    '助燃券速刷不可用，保留剩余计划并回退普通战斗': 'Đánh nhanh bằng phiếu trợ nhiên liệu không dùng được, giữ kế hoạch còn lại và quay về chiến đấu thường',
    '助燃券已确认结算 {a} 次': 'Đã xác nhận tổng kết bằng phiếu trợ nhiên liệu {a} lần',
    '进入副本失败，重试 {a}/2：{b}': 'Vào phó bản thất bại, thử lại {a}/2: {b}',
    '开打前准备失败，重新进入副本 {a}/2：{b}': 'Chuẩn bị trước trận thất bại, vào lại phó bản {a}/2: {b}',
    '开拓力：{a}/300': 'Sức Mạnh Khai Phá: {a}/300',

    # tasks/power/weekly_relic_cleanup.py
    '智能弃置没有找到新的五星遗器': 'Hủy thông minh không tìm thấy Di Vật 5 sao mới',
    '智能弃置已标记 {a} 件遗器': 'Hủy thông minh đã đánh dấu {a} Di Vật',
    '每周清理遗器': 'Dọn Di Vật hằng tuần',
    '没有剩余可分解的遗器': 'Không còn Di Vật nào để phân giải',
    '第 {a} 批分解了 {b} 件遗器': 'Đợt {a} đã phân giải {b} Di Vật',

    # tasks/reward/__init__.py
    '开始领取奖励': 'Bắt đầu nhận thưởng',

    # tasks/reward/assist.py
    '复核支援奖励面板状态失败，准备重试：{a}': 'Kiểm tra lại trạng thái bảng thưởng hỗ trợ thất bại, chuẩn bị thử lại: {a}',
    '收起支援奖励面板的 ESC 未派发（{a}/2）': 'Phím ESC để thu bảng thưởng hỗ trợ chưa được gửi ({a}/2)',
    '支援奖励面板标题识别失败，准备重试：{a}': 'Nhận diện tiêu đề bảng thưởng hỗ trợ thất bại, chuẩn bị thử lại: {a}',

    # tasks/reward/dispatch.py
    '委托暂无可领取奖励': 'Ủy thác chưa có thưởng để nhận',

    # tasks/reward/quest.py
    '任务卡片领取按钮连续点击失败，跳过剩余卡片领取': 'Bấm nút nhận ở thẻ nhiệm vụ liên tục thất bại, bỏ qua các thẻ còn lại',
    '实训未完成：{a}{b}': 'Huấn luyện chưa xong: {a}{b}',
    '实训「{a}」未完成后无法返回实训页：{b}': 'Huấn luyện «{a}» chưa xong và không quay về được trang Huấn luyện: {b}',

    # tasks/reward/rewardtemplate.py
    '{a}奖励完成': 'Thưởng {a} xong',

    # tasks/tool/__init__.py
    '开始捕获图像...': 'Bắt đầu chụp ảnh...',
    '游戏尚未启动': 'Game chưa khởi động',
    '截图完成，耗时 {a} 毫秒': 'Chụp màn hình xong, mất {a} mili giây',
    '截图失败': 'Chụp màn hình thất bại',
    'run_screenshot 发生异常: {a}': 'run_screenshot gặp lỗi: {a}',
    'run_screenshot_from_file 发生异常: {a}': 'run_screenshot_from_file gặp lỗi: {a}',
    '_show_screenshot_window_slot 发生异常: {a}': '_show_screenshot_window_slot gặp lỗi: {a}',
    '_show_error_dialog_slot 发生异常: {a}': '_show_error_dialog_slot gặp lỗi: {a}',

    # tasks/tool/autoplot/_engine.py
    '自动对话已启动': 'Đã bật Tự động hội thoại',
    '自动对话已停止': 'Đã tắt Tự động hội thoại',
    '自动对话本轮检测失败，将自动重试：{a}': 'Tự động hội thoại: lượt kiểm tra này thất bại, sẽ tự thử lại: {a}',

    # tasks/tool/autoplot/_hero_chronicle.py
    '翁法罗斯英雄纪阅读完成：已阅读 {a} 篇未读故事；已读及未解锁故事已跳过': 'Đọc xong Anh Hùng Ký Amphoreus: đã đọc {a} câu chuyện chưa đọc; câu chuyện đã đọc và chưa mở khóa được bỏ qua',
    '翁法罗斯英雄纪：打开第 {a}/12 位英雄': 'Anh Hùng Ký Amphoreus: mở anh hùng thứ {a}/12',
    '翁法罗斯英雄纪：阅读第 {a} 位英雄第 {b} 篇故事': 'Anh Hùng Ký Amphoreus: đọc chuyện thứ {b} của anh hùng thứ {a}',
    '翁法罗斯英雄纪：第 {a} 位英雄没有剩余可阅读的未读篇章，跳过': 'Anh Hùng Ký Amphoreus: anh hùng thứ {a} không còn chương chưa đọc, bỏ qua',
    '翁法罗斯英雄纪翻页无进展，阅读已停止。请检查游戏窗口，重新关闭/开启阅读选项重试': 'Anh Hùng Ký Amphoreus lật trang không tiến triển, đã dừng đọc. Hãy kiểm tra cửa sổ game, tắt/bật lại tùy chọn đọc rồi thử lại',
    '翁法罗斯英雄纪页面无法确认，阅读已停止；没有把未确认的故事标记为完成': 'Không xác nhận được trang Anh Hùng Ký Amphoreus, đã dừng đọc; không đánh dấu xong cho câu chuyện chưa xác nhận',

    # tasks/tool/screenshot.py
    'ScreenshotApp.__init__ 发生异常: {a}': 'ScreenshotApp.__init__ gặp lỗi: {a}',
    'setup_ui 转换图像时发生异常: {a}': 'setup_ui gặp lỗi khi chuyển đổi ảnh: {a}',
    'setup_ui 创建UI时发生异常: {a}': 'setup_ui gặp lỗi khi tạo UI: {a}',

    # tasks/version/__init__.py
    '开始检测更新': 'Bắt đầu kiểm tra cập nhật',
    '发现新版本：{a}  ——→  {b}': 'Phát hiện bản mới: {a}  ——→  {b}',
    '已经是最新版本：{a}': 'Đã là bản mới nhất: {a}',

    # tasks/version/app_update.py
    '开始更新三月七小助手': 'Bắt đầu cập nhật Trợ lý March 7th',
    '当前已是最新版本': 'Hiện đã là bản mới nhất',
    '发现新版本: {a} ({b})': 'Phát hiện bản mới: {a} ({b})',
    '启动更新器': 'Khởi động trình cập nhật',
    '更新失败: {a}': 'Cập nhật thất bại: {a}',

    # tasks/weekly/currency_wars.py
    '货币战争截图或识别暂时失败，重新获取：{a}': 'Chiến Tranh Tiền Tệ: chụp màn hình hoặc nhận diện tạm thời thất bại, lấy lại: {a}',
    '云游戏暂时显示连接中断，等待新画面复核': 'Game đám mây tạm hiện mất kết nối, chờ hình mới để kiểm tra lại',
    '货币战争{a}：{b}': 'Chiến Tranh Tiền Tệ {a}: {b}',
    '{a} {b}暂缓：{c}': '{a} {b} tạm hoãn: {c}',
    '货币战争入口超时，按 ESC 尝试关闭弹窗（{a}/{b}）': 'Lối vào Chiến Tranh Tiền Tệ quá thời gian, nhấn ESC thử đóng cửa sổ bật lên ({a}/{b})',
    '已确认朝露公馆的货币战争交互入口，直接进入': 'Đã xác nhận lối vào tương tác Chiến Tranh Tiền Tệ ở Dinh thự Triêu Lộ, vào thẳng',
    '敌人难度暂未识别，跳过晋升点封顶档调整，沿用当前职级': 'Chưa nhận ra độ khó kẻ địch, bỏ qua chỉnh mức trần điểm thăng hạng, dùng cấp bậc hiện tại',
    '已确认{a}，敌人难度暂未识别，按当前选择继续开局': 'Đã xác nhận {a}, chưa nhận ra độ khó kẻ địch, tiếp tục mở ván theo lựa chọn hiện tại',
    '已确认{a}，敌人难度 {b}': 'Đã xác nhận {a}, độ khó kẻ địch {b}',
    'A4-6 尚未解锁，使用当前最高可选难度 {a}': 'A4-6 chưa mở khóa, dùng độ khó cao nhất chọn được hiện tại {a}',
    '继续{a}存档，使用当前配置的阵容策略': 'Tiếp tục bản lưu {a}, dùng chiến lược đội hình đang cấu hình',
    '结束未完成的货币战争对局并核对结算': 'Kết thúc ván Chiến Tranh Tiền Tệ chưa xong và kiểm tra tổng kết',
    '旧对局结算已完成，准备按设置开新局': 'Đã tổng kết xong ván cũ, chuẩn bị mở ván mới theo cài đặt',
    'A820 已确认节点结算，继续核对原货币战争存档': 'A820 đã xác nhận tổng kết nút, tiếp tục kiểm tra bản lưu Chiến Tranh Tiền Tệ cũ',
    '{a} A820 续局前收起商店': '{a} A820 thu cửa hàng trước khi chơi tiếp',
    '未完成对局设置无法识别，继续当前存档': 'Không nhận ra cài đặt của ván chưa xong, tiếp tục bản lưu hiện tại',
    '职级调整未完成，沿用当前选择继续开局：{a}': 'Chỉnh cấp bậc chưa xong, tiếp tục mở ván theo lựa chọn hiện tại: {a}',
    '货币战争入口暂未推进（{a}/{b}）：{c}': 'Lối vào Chiến Tranh Tiền Tệ chưa tiến triển ({a}/{b}): {c}',
    '暂未确认可进入的货币战争对局，保留当前游戏画面': 'Chưa xác nhận được ván Chiến Tranh Tiền Tệ có thể vào, giữ nguyên màn hình game',
    '{a}，保留该格占用并继续读取其余角色': '{a}, giữ ô đó và đọc tiếp các nhân vật còn lại',
    '{a}已移动到{b}第 {c} 格': '{a} đã chuyển tới ô thứ {c} của {b}',
    '{a}经验暂未确认，重新读取可腾出的格子：{b}': 'Kinh nghiệm {a} chưa xác nhận, đọc lại các ô có thể dọn: {b}',
    '当前阵容可以出战，余下晶矿未开采': 'Đội hình hiện tại ra trận được, phần mỏ tinh thể còn lại chưa khai thác',
    '已确认免费开拓商店启动项或新的备战页面': 'Đã xác nhận mục khởi động Cửa hàng Khai Phá miễn phí hoặc trang chuẩn bị mới',
    '商店已刷新，报价 {a} 金，金币 {b} → {c}': 'Cửa hàng đã làm mới, giá {a} vàng, vàng {b} → {c}',
    '{a} A820 {b}购买未发出，跳过该栏并继续核对商店': '{a} A820 lệnh mua {b} chưa được gửi, bỏ qua ô đó và tiếp tục kiểm tra cửa hàng',
    '已购买{a}{b}，金币 {c} → {d}': 'Đã mua {a}{b}, vàng {c} → {d}',
    '{a} 保留当前商店，首张{b}需{c}金，当前{d}金，停止刷新': '{a} giữ cửa hàng hiện tại, thẻ đầu {b} cần {c} vàng, hiện có {d} vàng, ngừng làm mới',
    '已核对{a}自动合成的卡位变化': 'Đã kiểm tra thay đổi ô do {a} tự ghép',
    '{a}购买已到账，按最新棋盘重新读取星级': '{a} đã mua xong, đọc lại số sao theo bàn cờ mới nhất',
    '本节点已尝试一次重读经验，保留当前棋盘继续': 'Nút này đã thử đọc lại kinh nghiệm một lần, giữ bàn cờ hiện tại và tiếp tục',
    '{a}，按 F {b} 次，金币 {c} → {d}，经验 {e} → {f}': '{a}, nhấn F {b} lần, vàng {c} → {d}, kinh nghiệm {e} → {f}',
    '{a} A820 已确认升 {b}，留 {c} 金恢复利息，其余用于填格和终阵': '{a} A820 đã xác nhận lên {b}, giữ {c} vàng để hồi lãi, phần còn lại dùng lấp ô và đội hình cuối',
    '{a} A820 已按金币和经验核对，每次购买获得 {b} 点经验': '{a} A820 đã đối chiếu theo vàng và kinh nghiệm, mỗi lần mua được {b} điểm kinh nghiệm',
    '{a} A820 经验与扣费已复核，已到账 {b} 次，补买 {c} 次经验': '{a} A820 đã kiểm tra lại kinh nghiệm và tiền trừ, đã nhận {b} lần, mua bù {c} lần kinh nghiệm',
    '{a}装备页已恢复，下一节点重新检查装备': 'Trang trang bị của {a} đã khôi phục, nút sau kiểm tra lại trang bị',
    '{a}拆装未生效，保留原装备和阵容': 'Tháo/lắp {a} không có hiệu lực, giữ trang bị và đội hình cũ',
    '{a}低星版本的装备已返回物品栏，重新规划上阵': 'Trang bị bản ít sao của {a} đã về túi đồ, lên kế hoạch ra trận lại',
    '{a} A820 攻略配装，{b}，{c}': '{a} A820 trang bị theo hướng dẫn, {b}, {c}',
    '{a} A820 好运令牌 {b} → {c}，对{d}使用，获得{e}用{f}': '{a} A820 Thẻ May Mắn {b} → {c}, dùng cho {d}, nhận {e} dùng {f}',
    '{a} A820 好运令牌 {b} → {c}，领取{d}': '{a} A820 Thẻ May Mắn {b} → {c}, nhận {d}',
    '{a} A820 好运令牌续选，已确认{b}入包': '{a} A820 chọn tiếp Thẻ May Mắn, đã xác nhận {b} vào túi',
    '{a} A820 已取消{b}合成，预览 {c} → {d}': '{a} A820 đã hủy ghép {b}, xem trước {c} → {d}',
    '{a} A820 {b}材料已经扣除，成品待识别，继续核对其他配装': '{a} A820 nguyên liệu {b} đã bị trừ, thành phẩm chờ nhận diện, tiếp tục kiểm tra trang bị khác',
    '{a} A820 背包装备 {b} 回执待确认，本节点暂停装备操作': '{a} A820 xác nhận của trang bị trong túi {b} chưa có, nút này tạm dừng thao tác trang bị',
    '{a} A820 已在背包合成{b}': '{a} A820 đã ghép {b} trong túi',
    '{a} A820 {b}的{c}已离开背包，详情未确认穿戴': '{a} A820 {c} của {b} đã rời túi, chi tiết chưa xác nhận đã mặc',
    '{a}的装备已更新（{b}）': 'Trang bị của {a} đã cập nhật ({b})',
    '{a} A820 {b} {c} → {d} 次，已确认{e}到账': '{a} A820 {b} {c} → {d} lần, đã xác nhận nhận {e}',
    '{a} A820 冶金炉次数待核对，保留{b}': '{a} A820 số lần lò luyện chờ kiểm tra, giữ {b}',
    '{a} A820 冶金炉已扣次 {b} → {c}，已收走{d}，新装备待核对': '{a} A820 lò luyện đã trừ lượt {b} → {c}, đã lấy {d}, trang bị mới chờ kiểm tra',
    '{a} A820 冶金炉重铸{b}回执待确认，本节点暂停装备操作': '{a} A820 xác nhận đúc lại {b} ở lò luyện chưa có, nút này tạm dừng thao tác trang bị',
    '{a} A820 冶金炉 {b} → {c} 次，{d} → {e}': '{a} A820 lò luyện {b} → {c} lần, {d} → {e}',
    '{a}的详情暂未打开，继续检查其他角色': 'Chi tiết của {a} chưa mở được, tiếp tục kiểm tra nhân vật khác',
    '未确认{a}的装备目标，跳过本次穿戴': 'Chưa xác nhận mục tiêu trang bị của {a}, bỏ qua lần mặc này',
    '{a}的装备推荐未打开，继续检查其他角色': 'Gợi ý trang bị của {a} chưa mở, tiếp tục kiểm tra nhân vật khác',
    '{a}的装备配方未稳定，继续检查其他装备': 'Công thức trang bị của {a} chưa ổn định, tiếp tục kiểm tra trang bị khác',
    '{a}的装备操作遇到备战转场，本节点先处理新页面': 'Thao tác trang bị của {a} gặp chuyển cảnh chuẩn bị, nút này xử lý trang mới trước',
    '{a}的装备已更新{b}': 'Trang bị của {a} đã cập nhật {b}',
    '游戏提示{a}当前不符合穿戴条件，继续检查其他角色': 'Game báo {a} hiện không đủ điều kiện mặc, tiếp tục kiểm tra nhân vật khác',
    '已从备战棋盘确认{a}装备更新或材料扣除': 'Đã xác nhận từ bàn cờ chuẩn bị: trang bị {a} đã cập nhật hoặc đã trừ nguyên liệu',
    '{a}装备回执暂未确认，保留当前装备与阵容': 'Xác nhận trang bị {a} chưa có, giữ trang bị và đội hình hiện tại',
    '{a}金币暂未稳定，保留本节点经济操作': 'Vàng {a} chưa ổn định, giữ thao tác kinh tế của nút này',
    '{a}已把暂存角色{b}放回{c}第 {d} 格': '{a} đã đặt nhân vật tạm giữ {b} về ô thứ {d} của {c}',
    '{a} A820 暂停部署{b}，重新核对当前阵容并尝试其它角色': '{a} A820 tạm dừng triển khai {b}, kiểm tra lại đội hình hiện tại và thử nhân vật khác',
    '已出售多余角色{a}{b}': 'Đã bán nhân vật thừa {a}{b}',
    '出售期间商店展开，关闭后重新读取棋盘': 'Cửa hàng mở ra trong lúc bán, đóng rồi đọc lại bàn cờ',
    '{a}默认策略已完成本节点的备战尝试，沿用当前阵容': '{a} chiến lược mặc định đã xong lượt chuẩn bị của nút này, giữ đội hình hiện tại',
    '{a}默认策略暂缓{b}：{c}': '{a} chiến lược mặc định tạm hoãn {b}: {c}',
    '{a} A820 {b}已接替{c}，检查退场过渡牌': '{a} A820 {b} đã thay {c}, kiểm tra thẻ chuyển tiếp rời sân',
    '{a} A820 计划出售{b}，{c}': '{a} A820 dự định bán {b}, {c}',
    '{a} A820 人口上限 {b} → {c}，重新检查可上场角色': '{a} A820 giới hạn số người {b} → {c}, kiểm tra lại nhân vật có thể ra trận',
    '{a}人口上限提高到 {b}，重新规划上阵': 'Giới hạn số người của {a} tăng lên {b}, lên kế hoạch ra trận lại',
    '{a}备战优化达到上限，使用当前阵容': '{a} tối ưu chuẩn bị đã đạt giới hạn, dùng đội hình hiện tại',
    '游戏自动战斗已关闭，等待当前战斗结束': 'Tự động chiến đấu trong game đã tắt, chờ trận hiện tại kết thúc',
    '当前战斗耗时较长，重新读取战斗与结算画面': 'Trận hiện tại kéo dài, đọc lại màn hình chiến đấu và tổng kết',
    '暂停投资刷新，按当前选项推进：{a}': 'Tạm dừng làm mới đầu tư, tiến tiếp theo lựa chọn hiện tại: {a}',
    '已确认投资卡免费刷新：{a} → {b}': 'Đã xác nhận làm mới thẻ đầu tư miễn phí: {a} → {b}',
    '{a}：选择「{b}」': '{a}: chọn «{b}»',
    'A820 投资环境已确认：{a}': 'A820 đã xác nhận môi trường đầu tư: {a}',
    'A820 投资已生效：{a}': 'A820 đầu tư đã có hiệu lực: {a}',
    '「{a}」常规点选未推进，改用固定卡位': '«{a}» bấm chọn thường không tiến triển, chuyển sang vị trí thẻ cố định',
    '「{a}」尝试第 {b} 张卡的固定位置': '«{a}» thử vị trí cố định của thẻ thứ {b}',
    'A820 遭遇已免费刷新，剩余次数 {a} → {b}': 'A820 gặp gỡ đã làm mới miễn phí, số lần còn lại {a} → {b}',
    '{a} 前台第 {b} 格{c}{d}，前台相似度 {e}': '{a} ô tiền tuyến thứ {b} {c}{d}, độ giống tiền tuyến {e}',
    '{a} 返回备战重新读取前台（{b}/{c}）': '{a} quay về chuẩn bị để đọc lại tiền tuyến ({b}/{c})',
    '{a} 返回备战暂未确认：{b}': '{a} quay về chuẩn bị chưa xác nhận: {b}',
    '{a} 按固定位置尝试前台第 {b} 格': '{a} thử ô tiền tuyến thứ {b} theo vị trí cố định',
    '暂停光环刷新，读取实际卡片和现有前台：{a}': 'Tạm dừng làm mới hào quang, đọc thẻ thực tế và tiền tuyến hiện có: {a}',
    '跳过光环未推进，尝试选择光环：{a}': 'Bỏ qua hào quang không tiến triển, thử chọn hào quang: {a}',
    '{a} A820 主角光环续局核对，生命 {b}，金币 {c}，部署 {d}/{e}': '{a} A820 kiểm tra Hào Quang Nhân Vật Chính khi chơi tiếp, máu {b}, vàng {c}, triển khai {d}/{e}',
    '{a} A820 保留升难度备选，预计 {b} → {c} 金，刷新另一张': '{a} A820 giữ phương án tăng độ khó, dự kiến {b} → {c} vàng, làm mới thẻ còn lại',
    '{a} A820 无常规光环，采用可确认的难度 +{b} 备选': '{a} A820 không có hào quang thường, dùng phương án độ khó +{b} xác nhận được',
    '{a} A820 主角光环已确认：{b}获得「{c}」': '{a} A820 đã xác nhận Hào Quang Nhân Vật Chính: {b} nhận «{c}»',
    '{a} 梦境交织共舞点选已派发但暂未确认选中，已派发 {b} 次': '{a} Vũ Điệu Mộng Cảnh Đan Xen: lệnh chọn đã gửi nhưng chưa xác nhận được chọn, đã gửi {b} lần',
    '{a} 梦境交织共舞已确认，转到{b}（选卡派发 {c} 次）': '{a} đã xác nhận Vũ Điệu Mộng Cảnh Đan Xen, chuyển sang {b} (gửi chọn thẻ {c} lần)',
    '{a}仍在等待选择，复核后重试：{b}': '{a} vẫn đang chờ chọn, kiểm tra lại rồi thử lại: {b}',
    '双龙吟弹窗已关闭，回到节点 {a} 备战': 'Cửa sổ Song Long Ngâm đã đóng, quay về chuẩn bị ở nút {a}',
    '{a} A820 奇兽花园已确认选择「{b}」并返回对局': '{a} A820 Vườn Kỳ Thú đã xác nhận chọn «{b}» và quay về ván',
    '主角光环「{a}」→「{b}」，金币 {c} → {d}': 'Hào Quang Nhân Vật Chính «{a}» → «{b}», vàng {c} → {d}',
    '{a}，尝试用 ESC 关闭当前弹层': '{a}, thử nhấn ESC đóng lớp bật lên hiện tại',
    '{a}，重新核对茶歇菜单后尝试「{b}」': '{a}, kiểm tra lại thực đơn giờ nghỉ trà rồi thử «{b}»',
    'A820 游戏结算评分：{a}': 'A820 điểm tổng kết game: {a}',
    'A820 游戏结算评分：冲突，留待核对': 'A820 điểm tổng kết game: mâu thuẫn, để kiểm tra sau',
    '整局结算的胜负识别有冲突，沿用先前确认的结果': 'Nhận diện thắng/thua khi tổng kết cả ván bị mâu thuẫn, dùng kết quả đã xác nhận trước đó',
    '操作回执延迟，已确认转到{a}：{b}': 'Phản hồi thao tác chậm, đã xác nhận chuyển sang {a}: {b}',
    '{a} {b}操作暂未完成，重新读取现场：{c}': '{a} thao tác {b} chưa xong, đọc lại hiện trường: {c}',
    '{a}多次恢复未推进，尝试一次 ESC：{b}': '{a} khôi phục nhiều lần không tiến triển, thử ESC một lần: {b}',
    '已确认局内页面切换到{a}，继续当前对局': 'Đã xác nhận trang trong ván chuyển sang {a}, tiếp tục ván hiện tại',
    '{a} {b}，尝试重开（{c}/{d}）': '{a} {b}, thử mở lại ({c}/{d})',
    '{a} {b}，已达重开上限，尝试结束当前对局': '{a} {b}, đã đạt giới hạn mở lại, thử kết thúc ván hiện tại',
    '内部重开新局，已恢复配置阵容并重新挂起推荐攻略读取': 'Mở lại ván mới bên trong, đã khôi phục đội hình cấu hình và treo lại việc đọc hướng dẫn gợi ý',
    '对局内已选推荐攻略第一条：{a} 核心={b}': 'Trong ván đã chọn hướng dẫn gợi ý đầu tiên: {a} cốt lõi={b}',
    '对局内推荐攻略读取失败，沿用启动时的阵容': 'Đọc hướng dẫn gợi ý trong ván thất bại, dùng đội hình lúc khởi động',
    '对局内推荐攻略读取异常，沿用旧阵容：{a}: {b}': 'Đọc hướng dẫn gợi ý trong ván bị lỗi, dùng đội hình cũ: {a}: {b}',
    '已离开货币战争对局，整局结果：{a}': 'Đã rời ván Chiến Tranh Tiền Tệ, kết quả cả ván: {a}',
    'A820 已返回朝露公馆入口，尝试继续标准博弈存档': 'A820 đã quay về lối vào Dinh thự Triêu Lộ, thử tiếp tục bản lưu Ván cờ tiêu chuẩn',
    '货币战争节点 {a}': 'Nút Chiến Tranh Tiền Tệ {a}',
    '节点 {a} 转场较慢，优先推进现有阵容': 'Nút {a} chuyển cảnh chậm, ưu tiên đẩy đội hình hiện có',
    '检测到积分红点，但未能点击进入积分奖励页': 'Phát hiện chấm đỏ điểm, nhưng không bấm vào được trang thưởng điểm',
    '未识别到货币战争积分': 'Không nhận ra điểm Chiến Tranh Tiền Tệ',
    '货币战争积分：{a}/{b}': 'Điểm Chiến Tranh Tiền Tệ: {a}/{b}',
    'A820 策略检测到超频博弈，本局自动使用「连击那刻夏」': 'A820 chiến lược phát hiện Ván cờ ép xung, ván này tự dùng «Anaxa liên kích»',
    '货币战争旧策略 {a} 保存失败，本次使用「{b}」（{c}）。{d}': 'Lưu chiến lược cũ {a} của Chiến Tranh Tiền Tệ thất bại, lần này dùng «{b}» ({c}). {d}',
    '货币战争旧策略 {a} 已自动迁移为「{b}」（{c}）': 'Chiến lược cũ {a} của Chiến Tranh Tiền Tệ đã tự chuyển thành «{b}» ({c})',
    '准备货币战争·入画奇航 ({a})': 'Chuẩn bị Chiến Tranh Tiền Tệ · Du Hành Nhập Họa ({a})',
    '从「{a}」接管当前货币战争对局': 'Tiếp quản ván Chiến Tranh Tiền Tệ hiện tại từ «{a}»',
    '货币战争第 {a} 局': 'Chiến Tranh Tiền Tệ ván {a}',
    '已离开对局，整局胜负仍待核对': 'Đã rời ván, thắng/thua cả ván vẫn chờ kiểm tra',
    '对局已结算但周积分未增加': 'Ván đã tổng kết nhưng điểm tuần không tăng',
    '货币战争已结算，饰品快速提取未完成：{a}': 'Chiến Tranh Tiền Tệ đã tổng kết, Chiết Xuất Phụ Kiện Vị Diện nhanh chưa xong: {a}',
    '货币战争本次运行结束：{a}': 'Chiến Tranh Tiền Tệ kết thúc lần chạy này: {a}',
    '货币战争暂未完成：{a}': 'Chiến Tranh Tiền Tệ tạm chưa xong: {a}',
    '货币战争已尝试 {a} 局，耗时 {b} 秒': 'Chiến Tranh Tiền Tệ đã thử {a} ván, mất {b} giây',
    '货币战争错误截图无法写入：{a}': 'Không ghi được ảnh chụp lỗi Chiến Tranh Tiền Tệ: {a}',
    '使用培养目标副本: {a}': 'Dùng phó bản của mục tiêu bồi dưỡng: {a}',
    '开始位面饰品快速提取 - {a}': 'Bắt đầu Chiết Xuất Phụ Kiện Vị Diện nhanh - {a}',
    '前往饰品提取失败，结束任务': 'Đi tới Chiết Xuất Phụ Kiện Vị Diện thất bại, kết thúc nhiệm vụ',
    '未找到指定副本，结束任务': 'Không tìm thấy phó bản chỉ định, kết thúc nhiệm vụ',
    '饰品提取完成，返回主界面': 'Chiết Xuất Phụ Kiện Vị Diện xong, quay về màn hình chính',
    '饰品提取失败，返回主界面': 'Chiết Xuất Phụ Kiện Vị Diện thất bại, quay về màn hình chính',

    # tasks/weekly/divergent_universe.py
    '检测到积分奖励已由邮件发放，跳过积分检查': 'Phát hiện thưởng điểm đã được gửi qua thư, bỏ qua kiểm tra điểm',
    '未识别到差分宇宙积分': 'Không nhận ra điểm Vũ Trụ Sai Phân',
    '差分宇宙积分：{a} / {b}': 'Điểm Vũ Trụ Sai Phân: {a} / {b}',
    '已达到最高积分 {a}，记录时间': 'Đã đạt điểm tối đa {a}, ghi thời gian',
    '无法解析差分宇宙积分: {a}': 'Không phân tích được điểm Vũ Trụ Sai Phân: {a}',
    '开始「差分宇宙」': 'Bắt đầu «Vũ Trụ Sai Phân»',
    '检测到未结算的对局，放弃并结算中': 'Phát hiện ván chưa tổng kết, đang bỏ và tổng kết',
    '选择常规演算': 'Chọn Suy diễn thường',
    '选择周期演算': 'Chọn Suy diễn chu kỳ',
    '选择关卡失败，结束任务': 'Chọn màn thất bại, kết thúc nhiệm vụ',
    '未找到进入星阶模式按钮，结束任务': 'Không tìm thấy nút vào chế độ Bậc Sao, kết thúc nhiệm vụ',
    '未找到开始对局按钮，结束任务': 'Không tìm thấy nút bắt đầu ván, kết thúc nhiệm vụ',
    '开始对局': 'Bắt đầu ván',
    '选择关卡': 'Chọn màn',
    '周期演算不开启阈值协议，难度 6 视为难度 5': 'Suy diễn chu kỳ không bật giao thức ngưỡng, độ khó 6 coi như độ khó 5',
    '已选择难度 {a} 的关卡': 'Đã chọn màn độ khó {a}',
    '差分宇宙主循环超时（120分钟），强制退出': 'Vòng lặp chính Vũ Trụ Sai Phân quá thời gian (120 phút), buộc thoát',
    '本次差分宇宙用时：{a} 分钟 {b} 秒': 'Lần này Vũ Trụ Sai Phân mất: {a} phút {b} giây',
    '已返回差分宇宙首页': 'Đã quay về trang đầu Vũ Trụ Sai Phân',
    '已记录差分宇宙次数：今日 {a} 次，本周 {b} 次': 'Đã ghi số lần Vũ Trụ Sai Phân: hôm nay {a} lần, tuần này {b} lần',
    '当前阶段 {a}/{b}，第{c}位面，区域：{d}': 'Giai đoạn hiện tại {a}/{b}, vị diện thứ {c}, khu vực: {d}',
    '检测到暂不支持的区域类型': 'Phát hiện loại khu vực chưa hỗ trợ',
    '检测到冒险区域且存在教学弹窗，尝试关闭': 'Phát hiện khu vực phiêu lưu có cửa sổ hướng dẫn, thử đóng',
    '多次尝试关闭冒险教学弹窗失败': 'Thử nhiều lần vẫn không đóng được cửa sổ hướng dẫn phiêu lưu',
    '发现阶段完成但区域未变化，可能存在区域类型显示错误': 'Thấy giai đoạn đã xong nhưng khu vực không đổi, có thể hiển thị sai loại khu vực',
    '事件处理第 {a}/5 轮（超时重试 {b}/3）': 'Xử lý sự kiện vòng {a}/5 (thử lại khi quá thời gian {b}/3)',
    '未检测到任何事件，尝试向前移动后重试': 'Không phát hiện sự kiện nào, thử tiến lên rồi thử lại',
    '未检测到任何事件，事件处理完成': 'Không phát hiện sự kiện nào, xử lý sự kiện xong',
    '检测到 {a} 个事件': 'Phát hiện {a} sự kiện',
    '可能遇到可破坏物遮挡，尝试攻击': 'Có thể bị vật phá hủy được che, thử tấn công',
    '事件交互成功': 'Tương tác sự kiện thành công',
    '中断事件处理，已检测到随意门并成功进入': 'Dừng xử lý sự kiện, đã phát hiện Cửa Tùy Ý và vào thành công',
    '事件连续超时3次，尝试离开关卡': 'Sự kiện quá thời gian 3 lần liền, thử rời màn',
    '事件超时（第 {a}/3 次），重新进入关卡重试': 'Sự kiện quá thời gian (lần {a}/3), vào lại màn để thử lại',
    '事件处理超过5轮，尝试离开关卡': 'Xử lý sự kiện quá 5 vòng, thử rời màn',
    '检测到敌对目标': 'Phát hiện mục tiêu thù địch',
    '未检测到敌对目标': 'Không phát hiện mục tiêu thù địch',
    '尝试进入战斗': 'Thử vào chiến đấu',
    '前进 1 秒接近首领（{a}/5）': 'Tiến 1 giây để lại gần boss ({a}/5)',
    '多次尝试进入战斗失败': 'Thử nhiều lần vẫn không vào được chiến đấu',
    '检测到{a}，尝试点击': 'Phát hiện {a}, thử bấm',
    '尝试离开当前关卡': 'Thử rời màn hiện tại',
    '区域进度已变化：{a}/{b} → {c}/{d}，返回主循环处理': 'Tiến độ khu vực đã thay đổi: {a}/{b} → {c}/{d}, quay về vòng lặp chính xử lý',
    '尝试重新进入当前关卡': 'Thử vào lại màn hiện tại',
    '多次尝试重新进入关卡失败': 'Thử nhiều lần vẫn không vào lại được màn',
    '检测到“当前存档非本周演算进度”提示，点击确认继续进度': 'Phát hiện thông báo "Bản lưu hiện tại không phải tiến độ suy diễn tuần này", bấm xác nhận để tiếp tục tiến độ',
    '成功进入随意门': 'Vào Cửa Tùy Ý thành công',
    '检测到 “{a}” 界面': 'Phát hiện màn hình "{a}"',
    '检测到面具：{a}': 'Phát hiện mặt nạ: {a}',
    '尝试选择面具：{a}': 'Thử chọn mặt nạ: {a}',
    '默认选择中间的面具': 'Mặc định chọn mặt nạ ở giữa',
    '默认选择中间的区域卡片': 'Mặc định chọn thẻ khu vực ở giữa',
    '检测到 “已展开” 选项，尝试点击': 'Phát hiện lựa chọn "Đã mở rộng", thử bấm',
    '未检测到优先可选项，默认选择中间的方程': 'Không phát hiện lựa chọn ưu tiên, mặc định chọn phương trình ở giữa',
    '检测到建议选项，尝试点击': 'Phát hiện lựa chọn gợi ý, thử bấm',
    '未检测到优先可选项，默认选择中间的祝福': 'Không phát hiện lựa chọn ưu tiên, mặc định chọn chúc phúc ở giữa',
    '检测到 “图鉴未收集” 选项，尝试点击': 'Phát hiện lựa chọn "Chưa có trong sổ tay", thử bấm',
    '未检测到优先可选项，默认选择中间的奇物': 'Không phát hiện lựa chọn ưu tiên, mặc định chọn kỳ vật ở giữa',
    '尝试丢弃中间的奇物': 'Thử bỏ kỳ vật ở giữa',
    '奇物损毁：尝试选择奇物': 'Kỳ vật hư hỏng: thử chọn kỳ vật',
    '奇物损毁处理完成，已离开选择界面': 'Xử lý kỳ vật hư hỏng xong, đã rời màn hình chọn',
    '未检测到优先可选项，默认选择中间的奇迹': 'Không phát hiện lựa chọn ưu tiên, mặc định chọn kỳ tích ở giữa',
    '选择 “{a}” 站点卡': 'Chọn thẻ trạm "{a}"',
    '无法点击第 {a} 个存档位，跳过存档': 'Không bấm được ô lưu thứ {a}, bỏ qua lưu',
    '无法确认第 {a} 个存档位已选中，跳过存档': 'Không xác nhận được ô lưu thứ {a} đã được chọn, bỏ qua lưu',
    '找到第 {a} 个空存档位': 'Tìm thấy ô lưu trống thứ {a}',
    '四个存档位都未确认为空，跳过本轮存档': 'Bốn ô lưu đều chưa xác nhận là trống, bỏ qua lưu lượt này',
    '未找到“保存本轮数据”按钮': 'Không tìm thấy nút "Lưu dữ liệu lượt này"',
    '未出现更改存档名窗口': 'Không hiện cửa sổ đổi tên bản lưu',
    '未找到存档确认按钮': 'Không tìm thấy nút xác nhận lưu',
    '点击确认后，未能确认存档完成': 'Sau khi bấm xác nhận, không xác nhận được đã lưu xong',
    '本轮差分宇宙已存档': 'Đã lưu lượt Vũ Trụ Sai Phân này',
    '未找到“记录本次存档”按钮': 'Không tìm thấy nút "Ghi lại bản lưu này"',
    '点击记录存档后，未进入存档管理': 'Sau khi bấm ghi bản lưu, không vào được quản lý bản lưu',
    '无法确认当前界面，停止自动关闭存档管理': 'Không xác nhận được màn hình hiện tại, dừng tự đóng quản lý bản lưu',
    '检测到 “{a}” 的按钮，尝试点击': 'Phát hiện nút "{a}", thử bấm',
    '检测到 “终止战斗并结算” 的按钮，尝试点击': 'Phát hiện nút "Dừng chiến đấu và tổng kết", thử bấm',
    '检测到 “返回主界面” 的按钮，尝试点击': 'Phát hiện nút "Về màn hình chính", thử bấm',
    '存档流程后未找到“返回主界面”，等待下一轮界面识别': 'Sau quy trình lưu không tìm thấy "Về màn hình chính", chờ lượt nhận diện màn hình kế tiếp',
    '本次对局结果：{a}': 'Kết quả ván này: {a}',
    '本次对局结果：未知': 'Kết quả ván này: không rõ',
    '多次点击返回主界面失败，请确认是否已成功返回主界面': 'Bấm về màn hình chính nhiều lần thất bại, hãy xác nhận đã về màn hình chính chưa',
    '检测到 “确认结算” 的按钮，尝试点击': 'Phát hiện nút "Xác nhận tổng kết", thử bấm',

    # tasks/weekly/universe.py
    '未设置 Mirror酱 CDK': 'Chưa đặt CDK Mirror酱',
    'Mirror酱 API 请求失败': 'Gọi API Mirror酱 thất bại',
    '模拟宇宙路径不存在: {a}': 'Đường dẫn Vũ Trụ Mô Phỏng không tồn tại: {a}',
    '开始模拟宇宙': 'Bắt đầu Vũ Trụ Mô Phỏng',
    '准备模拟宇宙': 'Chuẩn bị Vũ Trụ Mô Phỏng',
    '模拟宇宙功能仅支持 Windows 平台': 'Vũ Trụ Mô Phỏng chỉ hỗ trợ Windows',
    '模拟宇宙不支持无界面模式运行': 'Vũ Trụ Mô Phỏng không chạy được ở chế độ không giao diện',
    '模拟宇宙失败': 'Vũ Trụ Mô Phỏng thất bại',
    '模拟宇宙日志路径: {a}': 'Đường dẫn nhật ký Vũ Trụ Mô Phỏng: {a}',
    '未识别到模拟宇宙积分': 'Không nhận ra điểm Vũ Trụ Mô Phỏng',
    '模拟宇宙积分：{a} / {b}': 'Điểm Vũ Trụ Mô Phỏng: {a} / {b}',
    '已达到最高积分 14000，记录时间': 'Đã đạt điểm tối đa 14000, ghi thời gian',
    '无法解析模拟宇宙积分: {a}': 'Không phân tích được điểm Vũ Trụ Mô Phỏng: {a}',

    # tasks/weekly/unknowable.py
    '选队输入回执缺失，等待实际画面确认': 'Thiếu phản hồi nhập khi chọn đội, chờ xác nhận bằng màn hình thực',
    '不可知域任务已中断：{a}；当前对局已保留': 'Nhiệm vụ Vùng Không Biết đã bị gián đoạn: {a}; ván hiện tại được giữ lại',
    '开始模拟宇宙·不可知域': 'Bắt đầu Vũ Trụ Mô Phỏng · Vùng Không Biết',
    '演算倾向：{a}；目标通关 {b} 次': 'Khuynh hướng suy diễn: {a}; mục tiêu qua {b} lần',
    '战败后自动重开已开启，新一局重新计时': 'Đã bật tự mở lại khi thua, ván mới tính giờ lại',
    '第三位面已通关，额外轮次不足，已正常退出；第四位面未挑战，未计入第四位面通关目标': 'Vị diện thứ ba đã qua, không đủ lượt thêm, đã thoát bình thường; vị diện thứ tư chưa khiêu chiến, không tính vào mục tiêu qua vị diện thứ tư',
    '不可知域已通关 {a}/{b} 次': 'Vùng Không Biết đã qua {a}/{b} lần',
    '当前对局无法继续，准备结算并重开（{a}/{b}）：{c}': 'Ván hiện tại không tiếp tục được, chuẩn bị tổng kết rồi mở lại ({a}/{b}): {c}',
    '不可知域完成': 'Vùng Không Biết xong',
    '本次已战败 {a} 次，按配置重新开始不可知域；新一局重新计时': 'Lần này đã thua {a} lần, mở lại Vùng Không Biết theo cấu hình; ván mới tính giờ lại',
    '已确认第四位面战斗胜利': 'Đã xác nhận thắng trận ở vị diện thứ tư',
    '难题等级 {a} 尚未解锁，本轮使用已解锁的最高等级 {b}': 'Cấp độ khó {a} chưa mở khóa, lượt này dùng cấp cao nhất đã mở khóa {b}',
    '本轮难题等级：{a}': 'Cấp độ khó lượt này: {a}',
    '不可知域已有 {a} 名角色，沿用当前编队': 'Vùng Không Biết đã có {a} nhân vật, dùng tiếp đội hình hiện tại',
    '不可知域当前编队为空，尝试预设队伍 {a}': 'Đội hình Vùng Không Biết hiện trống, thử đội cài sẵn {a}',
    '未找到不可知域预设队伍 {a}，尝试固定位置选择第一队': 'Không tìm thấy đội cài sẵn {a} của Vùng Không Biết, thử chọn đội đầu tiên theo vị trí cố định',
    '未能确认不可知域预设编队列表已到顶部，按已到顶继续选择第一队': 'Không xác nhận được danh sách đội cài sẵn của Vùng Không Biết đã lên đầu, coi như đã ở đầu và chọn đội đầu tiên',
    '不可知域预设编队列表已回到顶部，按固定位置选择第一队': 'Danh sách đội cài sẵn của Vùng Không Biết đã về đầu, chọn đội đầu tiên theo vị trí cố định',
    '检测到预设编队命途切换提示，确认切换命途': 'Phát hiện thông báo đổi Vận Mệnh của đội cài sẵn, xác nhận đổi Vận Mệnh',
    '已下载预设队伍 {a}，确认 {b} 名角色可用': 'Đã tải đội cài sẵn {a}, xác nhận {b} nhân vật dùng được',
    '检测到办公室的模拟宇宙交互提示，按交互键快速进入': 'Phát hiện gợi ý tương tác Vũ Trụ Mô Phỏng ở văn phòng, nhấn phím tương tác để vào nhanh',
    '办公室快速入口暂未收到回执，继续使用界面导航：{a}': 'Lối vào nhanh ở văn phòng chưa có phản hồi, tiếp tục dùng điều hướng giao diện: {a}',
    '选择{a}：{b}，优先级 {c}': 'Chọn {a}: {b}, độ ưu tiên {c}',
    '无可替换权杖槽位，已放弃新权杖': 'Không có ô quyền trượng nào để thay, đã bỏ quyền trượng mới',
    '已替换权杖：{a}，原组件由游戏继承': 'Đã thay quyền trượng: {a}, linh kiện cũ do game kế thừa',
    '收起不可知域左上角信息栏输入未确认：{a}': 'Thu thanh thông tin góc trên trái của Vùng Không Biết chưa xác nhận được thao tác: {a}',
    '已收起不可知域左上角信息栏': 'Đã thu thanh thông tin góc trên trái của Vùng Không Biết',
    '未能确认收起不可知域左上角信息栏，继续当前区域流程': 'Không xác nhận được đã thu thanh thông tin góc trên trái của Vùng Không Biết, tiếp tục quy trình khu vực hiện tại',
    '第{a}位面 {b}/{c}：{d}': 'Vị diện thứ {a} {b}/{c}: {d}',
    '不可知域当前步骤复核 {a}/3：{b}': 'Vùng Không Biết kiểm tra lại bước hiện tại {a}/3: {b}',
    '本轮战斗失败，正在结算并返回不可知域主界面': 'Lượt này chiến đấu thất bại, đang tổng kết và quay về màn hình chính Vùng Không Biết',
    '本轮战斗失败，已返回不可知域主界面；{a}': 'Lượt này chiến đấu thất bại, đã quay về màn hình chính Vùng Không Biết; {a}',
    '重进复核后未发现目标提示，尝试下一区域入口，以实际转场确认区域进度': 'Sau khi vào lại kiểm tra không thấy gợi ý mục tiêu, thử lối vào khu vực tiếp theo, xác nhận tiến độ bằng chuyển cảnh thực tế',
    '检测到 1 号位为星神★阿哈，转圈前先尝试切换至 2 号位避免待机动作遮挡视野': 'Phát hiện vị trí 1 là Aeon ★ Aha, trước khi xoay thử đổi sang vị trí 2 để tránh động tác chờ che tầm nhìn',
    '转圈结束，已切回 1 号位': 'Xoay xong, đã đổi lại vị trí 1',
    '转圈结束后切回 1 号位未完成，继续后续流程：{a}': 'Xoay xong nhưng chưa đổi lại được vị trí 1, tiếp tục quy trình sau: {a}',
    '{a}，尝试 A 0.5 秒、W 0.5 秒绕行（{b}/2）': '{a}, thử đi vòng A 0.5 giây, W 0.5 giây ({b}/2)',
    '出口图案暂被遮挡，沿已确认入口的位置继续对准': 'Hình lối ra tạm bị che, tiếp tục căn theo vị trí lối vào đã xác nhận',
    '暂离后触发剧情，正在自动跳过或推进对话': 'Tạm rời xong thì kích hoạt cốt truyện, đang tự bỏ qua hoặc đẩy hội thoại',
    '继续处理本区域剩余事件（已完成 {a} 个）': 'Tiếp tục xử lý các sự kiện còn lại của khu vực này (đã xong {a})',
    '重进后画框暂时无法读取，继续复核：{a}': 'Sau khi vào lại tạm không đọc được khung tranh, tiếp tục kiểm tra: {a}',
    '画框识别失败（{a}/2）：{b}': 'Nhận diện khung tranh thất bại ({a}/2): {b}',
    '左右调整画框位置 10 秒仍未对准，前进 1 秒后继续识别（{a}/2）': 'Chỉnh trái phải vị trí khung tranh 10 giây vẫn chưa căn được, tiến 1 giây rồi nhận diện tiếp ({a}/2)',
    '靠近画框暂未前进，普攻一次尝试清除障碍（{a}/3）': 'Lại gần khung tranh tạm chưa tiến được, đánh thường một lần để phá chướng ngại ({a}/3)',
    '靠近画框时识别暂时不可用：{a}': 'Nhận diện tạm không dùng được khi lại gần khung tranh: {a}',
    '本次调试台流程暂未完成，尝试按 Esc 退出，保留已确认的操作并继续挑战：{a}': 'Quy trình bàn gỡ lỗi lần này chưa xong, thử nhấn Esc thoát, giữ các thao tác đã xác nhận và tiếp tục khiêu chiến: {a}',
    '调试台弹窗暂时无法处理，改用 Esc 尝试退出：{a}': 'Cửa sổ bàn gỡ lỗi tạm không xử lý được, chuyển sang nhấn Esc để thoát: {a}',
    '尝试按 Esc 关闭调试台相关界面（{a}/8）': 'Thử nhấn Esc đóng các màn hình liên quan tới bàn gỡ lỗi ({a}/8)',
    'Esc 输入回执暂时缺失，先检查游戏画面：{a}': 'Tạm thiếu phản hồi phím Esc, kiểm tra màn hình game trước: {a}',
    '{a}，放弃本次造物调试台，继续挑战': '{a}, bỏ Creation Workbench lần này, tiếp tục khiêu chiến',

    # tasks/weekly/unknowable_collection.py
    '庸众集：{a}；本局演算倾向「{b}」': 'Tập Thường Nhân: {a}; khuynh hướng suy diễn ván này «{b}»',
    '庸众集本次连续战败 {a} 次，将重新挑战最前面未通关的关卡': 'Tập Thường Nhân lần này thua liên tiếp {a} lần, sẽ khiêu chiến lại màn chưa qua đầu tiên',
    '开始模拟宇宙·不可知域：庸众集': 'Bắt đầu Vũ Trụ Mô Phỏng · Vùng Không Biết: Tập Thường Nhân',
    '按顺序挑战六个关卡，跳过已打勾的关卡；演算倾向：{a}；保留各关初始构筑，不应用分形档案的难题和次数配置': 'Khiêu chiến sáu màn theo thứ tự, bỏ qua màn đã đánh dấu; khuynh hướng suy diễn: {a}; giữ bộ xây dựng ban đầu của từng màn, không áp dụng cấu hình độ khó và số lần của Hồ Sơ Phân Dạng',
    '庸众集已确认 {a}/{b} 关打勾': 'Tập Thường Nhân đã xác nhận đánh dấu {a}/{b} màn',
    '庸众集当前对局无法继续，准备结算后重开：{a}': 'Ván hiện tại của Tập Thường Nhân không tiếp tục được, chuẩn bị tổng kết rồi mở lại: {a}',
    '庸众集六个关卡均已确认打勾，任务完成': 'Đã xác nhận đánh dấu cả sáu màn của Tập Thường Nhân, nhiệm vụ xong',

    # tasks/weekly/unknowable_workbench.py
    '权杖改装已完成：{a}，消耗 {b} 宇宙碎片': 'Đã cải tạo quyền trượng xong: {a}, tốn {b} Mảnh Vũ Trụ',
    '没有四个可用的同星级组件，跳过本次合成': 'Không có bốn linh kiện cùng số sao dùng được, bỏ qua lần tổng hợp này',
    '没有足够的未标红组件，跳过本次合成': 'Không đủ linh kiện chưa bị đánh đỏ, bỏ qua lần tổng hợp này',
    '调试台组件合成已完成，消耗四个同星级组件': 'Tổng hợp linh kiện ở bàn gỡ lỗi xong, tốn bốn linh kiện cùng số sao',
    '未找到可覆写的低星级灰色词条组件，保留当前构筑继续挑战': 'Không tìm thấy linh kiện từ khóa xám ít sao để ghi đè, giữ bộ xây dựng hiện tại và tiếp tục khiêu chiến',
    '覆写按钮当前不可用，继续挑战': 'Nút ghi đè hiện không dùng được, tiếp tục khiêu chiến',
    '当前可用于覆写的碎片不足，保留改装资金继续挑战': 'Không đủ mảnh để ghi đè, giữ tiền cải tạo và tiếp tục khiêu chiến',
    '组件覆写已完成 {a} 次，消耗 {b} 宇宙碎片': 'Đã ghi đè linh kiện {a} lần, tốn {b} Mảnh Vũ Trụ',

    # tasks/weekly/weekly_reward.py
    '助燃券持有数量已达上限，尝试清理后继续领取周期奖励': 'Số phiếu trợ nhiên liệu đang giữ đã đạt giới hạn, thử dọn rồi tiếp tục nhận thưởng chu kỳ',
    '未能点击关闭周期奖励展示': 'Không bấm đóng được màn hình hiện thưởng chu kỳ',
    '确认清理超额助燃券': 'Xác nhận dọn phiếu trợ nhiên liệu vượt mức',

    # utils/command.py
    '超时停止': 'Quá thời gian, dừng',

    # utils/data_backup.py
    '排查包跳过无法读取的 {p1}（{p2}）': 'Gói chẩn đoán bỏ qua {p1} không đọc được ({p2})',

    # utils/data_migration.py
    '源卷暂时无法清理已校验的旧副本：{p1} ({p2})': 'Ổ nguồn tạm không dọn được bản sao cũ đã kiểm tra: {p1} ({p2})',
    '已保留旧位置残留：{p1}': 'Đã giữ lại phần sót ở vị trí cũ: {p1}',
    '无法记录子进程使用的数据位置：{p1}': 'Không ghi được vị trí dữ liệu mà tiến trình con dùng: {p1}',
    '数据目录：{p1}': 'Thư mục dữ liệu: {p1}',
    '无法保存迁移提示状态：{p1}': 'Không lưu được trạng thái thông báo chuyển dữ liệu: {p1}',

    # utils/desktop_twin_diagnostics.py
    '分身启动日志目录无法确定（{p1}）': 'Không xác định được thư mục nhật ký khởi động của phân thân ({p1})',
    '无法写入桌面分身错误日志（{p1}）': 'Không ghi được nhật ký lỗi của Phân thân màn hình ({p1})',

    # utils/diagnostic_screenshot.py
    '截图文字识别不可用，改用整图打码（{p1}）': 'Nhận diện chữ trong ảnh chụp không dùng được, chuyển sang che toàn ảnh ({p1})',
    '未能导出脱敏失败截图（{p1}）': 'Không xuất được ảnh chụp lỗi đã che ({p1})',

    # utils/external_config.py
    '无法读取上次同步记录，优先保留工具目录中的配置：{a}': 'Không đọc được bản ghi đồng bộ lần trước, ưu tiên giữ cấu hình trong thư mục công cụ: {a}',
    '无法记录外部工具配置的同步状态：{a}': 'Không ghi được trạng thái đồng bộ cấu hình công cụ bên ngoài: {a}',
    '外部工具配置同步失败，本次使用工具目录中的 {a}：{b}': 'Đồng bộ cấu hình công cụ bên ngoài thất bại, lần này dùng {a} trong thư mục công cụ: {b}',
    '未能收回外部工具配置，{a} 仍在工具目录：{b}': 'Không thu về được cấu hình công cụ bên ngoài, {a} vẫn ở trong thư mục công cụ: {b}',

    # utils/registry/star_rail_setting.py
    '游戏内{a}键 {b} 缺少识别模板，使用小助手设置。': 'Phím {a} {b} trong game thiếu mẫu nhận diện, dùng cài đặt của trợ lý.',

    # utils/screenshot_util.py
    '错误截图已保存: {a}': 'Đã lưu ảnh chụp lỗi: {a}',
    '当前软件版本: {a}': 'Phiên bản phần mềm hiện tại: {a}',
    '可以在「运行 → 运行记录」里选中这次运行，点「上报问题」把日志和截图发给开发者': 'Có thể chọn lần chạy này ở «Chạy → Lịch sử chạy», bấm «Báo cáo sự cố» để gửi nhật ký và ảnh chụp cho nhà phát triển',

    # utils/temporary_graphics.py
    '画质设置已被其它来源修改，未覆盖；原始备份保留在 {a}': 'Cài đặt đồ họa đã bị nơi khác sửa, không ghi đè; bản sao lưu gốc vẫn giữ ở {a}',
    '已恢复原有画质配置；运行中的游戏画面需重启游戏后恢复': 'Đã khôi phục cấu hình đồ họa ban đầu; game đang chạy cần khởi động lại mới có hiệu lực',
    '已有未结束或尚未恢复的画质调整，本次跳过降低画质': 'Đã có lần chỉnh đồ họa chưa kết thúc hoặc chưa khôi phục, lần này bỏ qua giảm đồ họa',
    '游戏进程已运行，本次不降低画质': 'Tiến trình game đang chạy, lần này không giảm đồ họa',
    '已临时降低画质，保留帧率、渲染比例、抗锯齿及未知设置': 'Đã tạm giảm đồ họa, giữ nguyên FPS, tỷ lệ kết xuất, khử răng cưa và các cài đặt không rõ',
    '本次跳过降低画质：{a}': 'Lần này bỏ qua giảm đồ họa: {a}',
    '恢复画质失败，备份已保留，将在下次启动助手时重试：{a}': 'Khôi phục đồ họa thất bại, bản sao lưu vẫn giữ, sẽ thử lại khi mở trợ lý lần sau: {a}',
    '恢复上次临时画质失败，备份已保留：{a}': 'Khôi phục đồ họa tạm thời lần trước thất bại, bản sao lưu vẫn giữ: {a}',

    # utils/windows_power.py
    '未能申请 Windows 防自动睡眠：{a}': 'Không xin được chế độ chống tự ngủ của Windows: {a}',
    '未能申请 macOS 防自动睡眠：{a}': 'Không xin được chế độ chống tự ngủ của macOS: {a}',
    '未能清除 Windows 电源请求：{a}': 'Không xóa được yêu cầu nguồn điện của Windows: {a}',
    '未能关闭 Windows 电源请求句柄：{a}': 'Không đóng được handle yêu cầu nguồn điện của Windows: {a}',
    '未能释放 macOS 防自动睡眠：{a}': 'Không nhả được chế độ chống tự ngủ của macOS: {a}',
    # app/content/run_controller.py, app/main_window.py (dòng app tự ghi trên trang «Chạy»)
    '已排队链式任务: {a}': 'Đã xếp hàng nhiệm vụ nối tiếp: {a}',
    '已将旧单一定时迁移为新的定时任务: {a} @ {b}': 'Đã chuyển lịch hẹn giờ đơn cũ thành nhiệm vụ hẹn giờ mới: {a} @ {b}',
    '检查定时任务失败: {a}': 'Kiểm tra nhiệm vụ hẹn giờ thất bại: {a}',
    '计划「{a}」和「{b}」时间相同，没有启动': 'Kế hoạch «{a}» và «{b}» trùng giờ, không khởi động',
    '定时任务触发 ({a} @ {b})': 'Kích hoạt nhiệm vụ hẹn giờ ({a} @ {b})',
    '已有任务在运行，按配置跳过计划任务: {a}': 'Đang có nhiệm vụ chạy, bỏ qua nhiệm vụ theo kế hoạch theo cấu hình: {a}',
    '已有任务在运行，按配置停止当前任务并在其结束后启动: {a}': 'Đang có nhiệm vụ chạy, theo cấu hình sẽ dừng nhiệm vụ hiện tại và khởi động sau khi nó kết thúc: {a}',
    '已有任务不支持停止，已跳过本次计划': 'Nhiệm vụ đang chạy không hỗ trợ dừng, đã bỏ qua lần kế hoạch này',
    '停止当前任务失败: {a}': 'Dừng nhiệm vụ hiện tại thất bại: {a}',
    '启动任务失败: {a}': 'Khởi động nhiệm vụ thất bại: {a}',
    '桌面分身已跳过系统完成后操作': 'Phân thân màn hình đã bỏ qua thao tác hệ thống sau khi xong',
    '任务完成后操作： {a}（将在60秒后执行，可通过停止按钮取消）': 'Thao tác sau khi xong nhiệm vụ: {a} (sẽ chạy sau 60 giây, có thể hủy bằng nút dừng)',
    '开始执行完成后操作: {a}': 'Bắt đầu chạy thao tác sau khi xong: {a}',
    '当前由分身内的小助手运行任务': 'Nhiệm vụ hiện do trợ lý trong phân thân chạy',
    '已取消完成后操作': 'Đã hủy thao tác sau khi xong',
    '开始任务: {a}': 'Bắt đầu nhiệm vụ: {a}',
    '错误: 未找到可执行文件 {a}': 'Lỗi: không tìm thấy file chạy {a}',
    '命令: {a}': 'Lệnh: {a}',
    '任务已停止（用户停止）': 'Nhiệm vụ đã dừng (người dùng dừng)',
    '任务完成，退出码: {a}': 'Nhiệm vụ xong, mã thoát: {a}',
    '任务异常结束，退出码: {a}': 'Nhiệm vụ kết thúc bất thường, mã thoát: {a}',
    '请将`小助手文件夹`加入杀毒软件排除项/白名单/信任区，然后重新解压覆盖一次': 'Hãy thêm `thư mục trợ lý` vào danh sách loại trừ/danh sách trắng/vùng tin cậy của phần mềm diệt virus, rồi giải nén ghi đè lại một lần',
    '具体操作方法可以参考“常见问题”（FAQ）': 'Cách làm cụ thể xem «Câu hỏi thường gặp» (FAQ)',
    '用户请求停止任务...': 'Người dùng yêu cầu dừng nhiệm vụ...',
    '停止当前任务...': 'Đang dừng nhiệm vụ hiện tại...',
    '发送停止清理指令失败: {a}': 'Gửi lệnh dừng và dọn dẹp thất bại: {a}',
    '未收到输入清理回执，强制停止任务': 'Không nhận được phản hồi dọn thao tác nhập, buộc dừng nhiệm vụ',
    '已终止进程树 (PID: {a})': 'Đã kết thúc cây tiến trình (PID: {a})',
    '终止进程树失败: {a}': 'Kết thúc cây tiến trình thất bại: {a}',
    '强制终止进程...': 'Đang buộc kết thúc tiến trình...',
    '任务超时，正在停止...': 'Nhiệm vụ quá thời gian, đang dừng...',
    '发送暂停指令失败: {a}': 'Gửi lệnh tạm dừng thất bại: {a}',
    '暂停指令已发送，脚本将在下一步操作前停下...': 'Đã gửi lệnh tạm dừng, script sẽ dừng trước thao tác kế tiếp...',
    '继续指令已发送，脚本即将恢复执行...': 'Đã gửi lệnh tiếp tục, script sắp chạy tiếp...',
    '任务超时，退出码: {a}': 'Nhiệm vụ quá thời gian, mã thoát: {a}',
    '当前任务失败，按配置继续执行后续链式任务': 'Nhiệm vụ hiện tại thất bại, theo cấu hình tiếp tục chạy các nhiệm vụ nối tiếp',
    '链式任务已中断，未继续执行: {a}': 'Chuỗi nhiệm vụ đã bị ngắt, không chạy tiếp: {a}',
    '已终止进程: {a}': 'Đã kết thúc tiến trình: {a}',
    '终止进程 {a} 失败: {b}': 'Kết thúc tiến trình {a} thất bại: {b}',
    '发送通知失败: {a}, 错误: {b}': 'Gửi thông báo thất bại: {a}, lỗi: {b}',
    '已发送通知: {a}': 'Đã gửi thông báo: {a}',
    '当前任务存在链式后续任务，已跳过完成后操作': 'Nhiệm vụ hiện tại còn nhiệm vụ nối tiếp, đã bỏ qua thao tác sau khi xong',
    '触发完成后操作失败: {a}': 'Kích hoạt thao tác sau khi xong thất bại: {a}',
    '链式启动下一任务: {a}': 'Khởi động nhiệm vụ nối tiếp kế tiếp: {a}',
    '剩余链式任务: {a}': 'Nhiệm vụ nối tiếp còn lại: {a}',
    '链式启动下一任务失败: {a}': 'Khởi động nhiệm vụ nối tiếp kế tiếp thất bại: {a}',
    '链式启动任务失败: {a}': 'Khởi động nhiệm vụ nối tiếp thất bại: {a}',
    '延迟启动任务: {a}': 'Khởi động trễ nhiệm vụ: {a}',
    '延迟启动任务失败: {a}': 'Khởi động trễ nhiệm vụ thất bại: {a}',
    '桌面分身：日志同步启动失败（{a}）': 'Phân thân màn hình: khởi động đồng bộ nhật ký thất bại ({a})',
    '错误: {a}': 'Lỗi: {a}',
    '可尝试将 「设置 → 高级 → OCR 加速模式」 修改为 CPU 后重新运行': 'Có thể thử đổi «Cài đặt → Nâng cao → Chế độ tăng tốc OCR» thành CPU rồi chạy lại',
    '请查看 “帮助-常见问题” 中关于杀毒软件的处理方式，必要时将小助手文件夹加入排除项/白名单': 'Hãy xem cách xử lý phần mềm diệt virus trong «Trợ giúp - Câu hỏi thường gặp», khi cần thì thêm thư mục trợ lý vào danh sách loại trừ/danh sách trắng',
    '执行完成后操作: {a}': 'Chạy thao tác sau khi xong: {a}',
    '进入睡眠失败: {a}': 'Vào chế độ ngủ thất bại: {a}',
    '关闭显示器失败: {a}': 'Tắt màn hình thất bại: {a}',
    '执行完成后操作时出错: {a}': 'Có lỗi khi chạy thao tác sau khi xong: {a}',
    '写入任务控制指令失败：{a}': 'Ghi lệnh điều khiển nhiệm vụ thất bại: {a}',
    '跳过账号失败：{a}': 'Bỏ qua tài khoản thất bại: {a}',
    '变更完成后操作失败：{a}': 'Đổi thao tác sau khi xong thất bại: {a}',
    '本次不自动关闭助手：{a}。': 'Lần này không tự đóng trợ lý: {a}.',
    '全部任务已成功完成，5 秒后关闭助手；启动新任务可取消。': 'Mọi nhiệm vụ đã xong, trợ lý sẽ đóng sau 5 giây; bắt đầu nhiệm vụ mới để hủy.',
    '已取消自动关闭助手：{a}。': 'Đã hủy tự đóng trợ lý: {a}.',
    # Phân thân màn hình và lỗi lẻ (cũng dùng khi lồng trong dòng khác)
    '桌面分身：{a}': 'Phân thân màn hình: {a}',
    '桌面分身：无法切换分身声音（{a}）': 'Phân thân màn hình: không đổi được âm thanh của phân thân ({a})',
    '单次最多发送 {a} 个按键事件': 'Mỗi lần gửi tối đa {a} sự kiện phím',
    '无法初始化 RDP ActiveX 宿主': 'Không khởi tạo được host RDP ActiveX',
    '桌面分身尚未连接': 'Phân thân màn hình chưa kết nối',
    '无法将键盘焦点切换到桌面分身': 'Không chuyển được tiêu điểm bàn phím sang Phân thân màn hình',
    '窗口不在可见桌面内': 'Cửa sổ không nằm trong màn hình nhìn thấy được',
    '无法读取图片：{a}': 'Không đọc được ảnh: {a}',
    '无法读取图标：{a}': 'Không đọc được biểu tượng: {a}',
    '更新记录区间无效': 'Khoảng lịch sử cập nhật không hợp lệ',
    # 3rdparty/Auto_Simulated_Universe/abyss.py
    '等待游戏窗口': 'Đang chờ cửa sổ game',
    '未知界面': 'Màn hình không xác định',

    # 3rdparty/Auto_Simulated_Universe/align_angle.py
    '开始校准': 'Bắt đầu hiệu chỉnh',
    '校准完成': 'Hiệu chỉnh xong',

    # 3rdparty/Auto_Simulated_Universe/diver.py
    '等待游戏窗口，当前窗口：{a}': 'Đang chờ cửa sổ game, cửa sổ hiện tại: {a}',
    '停止运行': 'Dừng chạy',
    '点击 {a}:{b}': 'Bấm {a}:{b}',
    '点击 {a}': 'Bấm {a}',
    '开始分析屏幕截图': 'Bắt đầu phân tích ảnh chụp màn hình',
    '触发 {a}:{b}': 'Kích hoạt {a}:{b}',
    '未找到任何数据': 'Không tìm thấy dữ liệu nào',
    '谁在触发退出：\n{p1}': 'Ai đang kích hoạt thoát:\n{p1}',
    '识别时间:{a}ms': 'Thời gian nhận diện: {a}ms',
    '------本房间可能有事件未处理, 重新看一下事件------': '------Phòng này có thể còn sự kiện chưa xử lý, xem lại sự kiện------',
    '对齐中...': 'Đang căn chỉnh...',
    '对齐完成, event_num: {a}': 'Căn chỉnh xong, event_num: {a}',
    '找不到任何东西, 退出重试!!!(不打冒险)': 'Không tìm thấy gì cả, thoát rồi thử lại!!! (không đánh phiêu lưu)',
    '已完成上限，准备停止运行': 'Đã đạt giới hạn hoàn thành, chuẩn bị dừng chạy',
    '尝试停止运行': 'Thử dừng chạy',
    'F8 已被按下，尝试停止运行': 'Đã nhấn F8, thử dừng chạy',
    '用户终止进程': 'Người dùng kết thúc tiến trình',
    '发生错误，尝试停止运行': 'Có lỗi, thử dừng chạy',

    # 3rdparty/Auto_Simulated_Universe/simul.py
    '欢迎加入模拟宇宙小群，群号：921407322 密码：xyzzyx': 'Mời vào nhóm nhỏ Vũ Trụ Mô Phỏng, số nhóm: 921407322 mật khẩu: xyzzyx',
    '加载地图': 'Đang tải bản đồ',
    '匹配不到任何图标': 'Không khớp được biểu tượng nào',
    '识别到传送点': 'Đã nhận ra điểm dịch chuyển',
    '地图编号：{a}  相似度：{b}': 'Mã bản đồ: {a}  độ giống: {b}',
    '地图文件：': 'File bản đồ:',
    '通关！当前层数:{a}': 'Qua màn! Tầng hiện tại: {a}',
    '地图{a}出现问题,退出程序': 'Bản đồ {a} có vấn đề, thoát chương trình',
    '地图错误': 'Lỗi bản đồ',
    '地图{a}未发现目标,相似度{b}，尝试暂离': 'Bản đồ {a} không thấy mục tiêu, độ giống {b}, thử tạm rời',
    '地图{a}未发现目标,相似度{b}，尝试退出重进': 'Bản đồ {a} không thấy mục tiêu, độ giống {b}, thử thoát rồi vào lại',
    '地图{a}未发现目标,相似度{b}，尝试暂离 DEBUG': 'Bản đồ {a} không thấy mục tiêu, độ giống {b}, thử tạm rời DEBUG',
    '已退出模拟宇宙，自动化结束': 'Đã thoát Vũ Trụ Mô Phỏng, kết thúc tự động',
    '未找到 {a} 命途，尝试翻页': 'Không tìm thấy Vận Mệnh {a}, thử lật trang',
    '未安装依赖库或环境变量未正确设置': 'Chưa cài thư viện phụ thuộc hoặc biến môi trường chưa đặt đúng',

    # 3rdparty/Auto_Simulated_Universe/utils/diver/config.py
    '秘技列表:{a}': 'Danh sách Bí kỹ: {a}',

    # 3rdparty/Auto_Simulated_Universe/utils/diver/ocr.py
    '识别到文本：': 'Chữ nhận ra được:',

    # 3rdparty/Auto_Simulated_Universe/utils/diver/utils.py
    'DPI获取失败': 'Lấy DPI thất bại',
    '分辨率错误 {a} {b} 请设为1920*1080': 'Sai độ phân giải {a} {b}, hãy đặt 1920*1080',
    '点击new: {a}, sub: {b}': 'Bấm new: {a}, sub: {b}',
    '当前层数：{a}': 'Tầng hiện tại: {a}',
    '交互点相似度{a}，位置{b},{c}': 'Độ giống điểm tương tác {a}, vị trí {b},{c}',
    '黑塔相似度{a}，位置{b},{c}': 'Độ giống Herta {a}, vị trí {b},{c}',
    '地图{a}已完成,相似度{b},进入{c}层': 'Bản đồ {a} đã xong, độ giống {b}, vào tầng {c}',
    '大图识别到传送点!': 'Bản đồ lớn nhận ra điểm dịch chuyển!',
    '进入新地图或者进入战斗 {a}': 'Vào bản đồ mới hoặc vào chiến đấu {a}',
    '大图识别到传送点': 'Bản đồ lớn nhận ra điểm dịch chuyển',
    '相似度：{a}': 'Độ giống: {a}',
    '发现事件交互': 'Phát hiện tương tác sự kiện',

    # 3rdparty/Auto_Simulated_Universe/utils/gui/choose.py
    'E: 运行函数时出现错误': 'E: có lỗi khi chạy hàm',

    # 3rdparty/Auto_Simulated_Universe/utils/screenshot.py
    '截图失败！': 'Chụp màn hình thất bại!',

    # 3rdparty/Auto_Simulated_Universe/utils/simul/ocr.py
    '识别结果：': 'Kết quả nhận diện:',

    # 3rdparty/Auto_Simulated_Universe/utils/simul/utils.py
    '分辨率错误': 'Sai độ phân giải',

    # 3rdparty/Fhoe-Rail/fhoe.py
    '当前版本：{a}': 'Phiên bản hiện tại: {a}',
    '版本文件读取错误: {a}': 'Lỗi đọc file phiên bản: {a}',
    '开始运行': 'Bắt đầu chạy',
    '结束运行': 'Kết thúc chạy',
    '区间运行（--range）需要两个参数：起点地图ID 和 终点地图ID，例如 --range 3-5_1 3-5_2': 'Chạy theo khoảng (--range) cần hai tham số: mã bản đồ bắt đầu và mã bản đồ kết thúc, ví dụ --range 3-5_1 3-5_2',
    '单图运行（--map）与区间运行（--range）不能同时使用，请只选一种': 'Chạy một bản đồ (--map) và chạy theo khoảng (--range) không dùng cùng lúc được, hãy chọn một',
    '[单次运行] 临时切换地图版本: {a}': '[Chạy một lần] Tạm đổi phiên bản bản đồ: {a}',
    '检测到 --range，忽略启动模式 {a}，按区间运行处理': 'Phát hiện --range, bỏ qua chế độ khởi động {a}, xử lý theo chạy theo khoảng',
    '[单次运行] 恢复地图版本: {a}': '[Chạy một lần] Khôi phục phiên bản bản đồ: {a}',
    '前面的区域，以后再来探索吧': 'Khu vực phía trước, để sau hãy tới khám phá nhé',
    "下班喽！I'm free!": "Tan ca rồi! I'm free!",
    '10秒后注销': 'Đăng xuất sau 10 giây',
    '关闭指定进程': 'Đóng tiến trình chỉ định',
    'shutdown_type参数不正确': 'Tham số shutdown_type không đúng',
    '开始执行跨日连锄': 'Bắt đầu càn quét liên tục qua ngày',
    '检测到换日，即将从头开锄': 'Phát hiện đã sang ngày mới, sắp càn quét lại từ đầu',
    '等待时间过久，结束跨日连锄，等待时间需要 < 4小时': 'Chờ quá lâu, kết thúc càn quét liên tục qua ngày, thời gian chờ phải < 4 giờ',
    '等待 {a} 秒后游戏换日重锄': 'Chờ {a} giây cho game sang ngày rồi càn quét lại',
    '切换至游戏窗口，请确保1号位角色普攻为远程，黄泉地图1号位为黄泉，银狼LV.999地图1号位为银狼LV.999': 'Chuyển sang cửa sổ game, hãy chắc nhân vật vị trí 1 đánh thường tầm xa; bản đồ Acheron thì vị trí 1 là Acheron, bản đồ Silver Wolf LV.999 thì vị trí 1 là Silver Wolf LV.999',
    '开始运行，请勿移动鼠标和键盘.向着星...呃串台了': 'Bắt đầu chạy, đừng di chuyển chuột và bàn phím. Hướng về các vì sao... ơ nhầm kênh rồi',
    '黑塔：7128；雅利洛：19440；罗浮：42596；匹诺康尼：30996': 'Herta: 7128; Jarilo-VI: 19440; Xianzhou Luofu: 42596; Penacony: 30996',
    '2.0版本单角色锄满100160经验（fhoe当前做不到）': 'Bản 2.0 một nhân vật càn quét đầy được 100160 kinh nghiệm (fhoe hiện chưa làm được)',
    '免费软件，倒卖的曱甴冚家铲，请尊重他人的劳动成果': 'Phần mềm miễn phí, ai bán lại là đồ đáng ghét, hãy tôn trọng công sức của người khác',
    '结束通知发送失败: {a}': 'Gửi thông báo kết thúc thất bại: {a}',
    '请重新运行': 'Hãy chạy lại',

    # 3rdparty/Fhoe-Rail/get_width.py
    '请调整分辨率为1920 x 1080': 'Hãy chỉnh độ phân giải thành 1920 x 1080',
    '错误的分辨率: {a} x {b}': 'Sai độ phân giải: {a} x {b}',
    '您当前使用{a}块屏幕，且缩放比例不一致，请确保游戏运行在主屏幕上': 'Bạn đang dùng {a} màn hình và tỷ lệ thu phóng không giống nhau, hãy đảm bảo game chạy trên màn hình chính',

    # 3rdparty/Fhoe-Rail/utils/config/config.py
    '配置文件不存在，正在初始化': 'File cấu hình không tồn tại, đang khởi tạo',
    '配置文件已存在，路径：{a}': 'File cấu hình đã có, đường dẫn: {a}',
    '初始化配置文件时出现错误: {a}': 'Có lỗi khi khởi tạo file cấu hình: {a}',
    '配置文件格式有误，请检查 JSON 格式是否正确: {a}': 'File cấu hình sai định dạng, hãy kiểm tra JSON có đúng không: {a}',
    '读取配置文件时出现未知错误: {a}': 'Lỗi không rõ khi đọc file cấu hình: {a}',
    '配置文件不完整，正在写入默认配置': 'File cấu hình chưa đầy đủ, đang ghi cấu hình mặc định',

    # 3rdparty/Fhoe-Rail/utils/core/log.py
    'Webhook发送失败: {a}': 'Gửi Webhook thất bại: {a}',

    # 3rdparty/Fhoe-Rail/utils/core/map_info.py
    '初始化地图版本：{a}': 'Khởi tạo phiên bản bản đồ: {a}',
    '地图版本更新为：{a}': 'Phiên bản bản đồ đã cập nhật thành: {a}',
    '地图文件目录不存在：{a}': 'Thư mục file bản đồ không tồn tại: {a}',
    '读取地图文件失败：{a}': 'Đọc file bản đồ thất bại: {a}',
    '处理地图文件失败：{a}': 'Xử lý file bản đồ thất bại: {a}',
    '地图校验：{a}': 'Kiểm tra bản đồ: {a}',

    # 3rdparty/Fhoe-Rail/utils/core/notify.py
    'notify_params JSON 解析失败，已忽略: {a}': 'Phân tích JSON notify_params thất bại, đã bỏ qua: {a}',
    'Webhook 通知发送失败: {a}': 'Gửi thông báo Webhook thất bại: {a}',
    'Windows 桌面通知发送失败: {a}': 'Gửi thông báo trên màn hình Windows thất bại: {a}',
    'webhook 渠道需要配置 webhook_url': 'Kênh webhook cần cấu hình webhook_url',
    '通知发送失败（{a}）: {b}': 'Gửi thông báo thất bại ({a}): {b}',
    '通知发送成功（{a}）: {b}': 'Gửi thông báo thành công ({a}): {b}',

    # 3rdparty/Fhoe-Rail/utils/core/time_utils.py
    '将在 {a}': 'Sẽ vào lúc {a}',
    '需要等待 {a} 秒': 'Cần chờ {a} giây',

    # 3rdparty/Fhoe-Rail/utils/drivers/mouse_event.py
    'DPI获取失败，使用默认比例scale:{a}': 'Lấy DPI thất bại, dùng tỷ lệ mặc định scale: {a}',
    '点击坐标{a}': 'Bấm tọa độ {a}',
    '点击坐标{a}，坐标来源图片匹配度{b}': 'Bấm tọa độ {a}, độ khớp của ảnh nguồn tọa độ {b}',
    '将点击 {a} 次': 'Sẽ bấm {a} lần',

    # 3rdparty/Fhoe-Rail/utils/drivers/screen.py
    '截图区域无效，偏移值错误({a},{b},{c},{d})，将使用窗口截图': 'Vùng chụp không hợp lệ, độ lệch sai ({a},{b},{c},{d}), sẽ chụp theo cửa sổ',
    '截图失败，原因: {a}，等待 {b} 秒后重试': 'Chụp màn hình thất bại, lý do: {a}, chờ {b} giây rồi thử lại',

    # 3rdparty/Fhoe-Rail/utils/drivers/window.py
    '窗口标题: {a}': 'Tiêu đề cửa sổ: {a}',
    '窗口句柄: {a}': 'Handle cửa sổ: {a}',
    '客户端类型: {a}': 'Loại client: {a}',
    '初始化失败，重试中... 错误: {a}': 'Khởi tạo thất bại, đang thử lại... Lỗi: {a}',
    '强激活成功，使用方法: {a}': 'Kích hoạt mạnh thành công, cách dùng: {a}',
    '强激活窗口失败(hwnd={a})，当前前台窗口是 {b}。WebUI 启动时这通常意味着 WebUI 不是管理员，或前台锁没放开': 'Kích hoạt mạnh cửa sổ thất bại (hwnd={a}), cửa sổ phía trước hiện là {b}. Khi chạy từ WebUI, thường là do WebUI không chạy với quyền quản trị, hoặc khóa cửa sổ phía trước chưa được nhả',
    '找到目标窗口: {a}': 'Đã tìm thấy cửa sổ đích: {a}',
    '查找窗口失败，{a}': 'Tìm cửa sổ thất bại, {a}',
    '尝试次数过多，程序退出。': 'Thử quá nhiều lần, chương trình thoát.',
    '窗口不可见或窗口句柄无效，窗口句柄为：{a}，尝试重新查找窗口 {b} 次': 'Cửa sổ không nhìn thấy hoặc handle không hợp lệ, handle: {a}, thử tìm lại cửa sổ {b} lần',
    '未找到星铁窗口，请打开星铁并进入游戏界面，5 秒后自动重试（最长 60 秒）...': 'Không tìm thấy cửa sổ Star Rail, hãy mở Star Rail và vào màn hình game, tự thử lại sau 5 giây (tối đa 60 giây)...',
    '等待窗口超时（60 秒），返回失败': 'Chờ cửa sổ quá thời gian (60 giây), trả về thất bại',
    '激活窗口: {a}': 'Kích hoạt cửa sổ: {a}',
    '窗口强激活失败，尝试下一个: {a}': 'Kích hoạt mạnh cửa sổ thất bại, thử cách tiếp theo: {a}',
    '窗口位置和尺寸: {a}, {b}, {c}, {d}': 'Vị trí và kích thước cửa sổ: {a}, {b}, {c}, {d}',
    '移动鼠标到窗口中心: {a}, {b}': 'Di chuột tới giữa cửa sổ: {a}, {b}',
    '窗口激活失败: {a}': 'Kích hoạt cửa sổ thất bại: {a}',
    '程序启动成功！': 'Chương trình khởi động thành công!',
    '未找到游戏窗口，3 秒后自动重试（最长等待 300 秒）...': 'Không tìm thấy cửa sổ game, tự thử lại sau 3 giây (chờ tối đa 300 giây)...',

    # 3rdparty/Fhoe-Rail/utils/flows/calculated.py
    '检测到地图加载map_load，匹配度{a}': 'Phát hiện đang tải bản đồ map_load, độ khớp {a}',
    '连续检测到主界面，地图加载标记为结束': 'Liên tục phát hiện màn hình chính, đánh dấu tải bản đồ đã xong',
    '连续检测到模拟宇宙积分奖励界面，地图加载标记为结束': 'Liên tục phát hiện màn hình thưởng điểm Vũ Trụ Mô Phỏng, đánh dấu tải bản đồ đã xong',
    '未查询到地图加载状态{a}次，加载图片匹配值{b}': 'Không thấy trạng thái tải bản đồ {a} lần, giá trị khớp của ảnh tải {b}',
    '加载地图超时，已重试{a}次，强制执行下一步': 'Tải bản đồ quá thời gian, đã thử lại {a} lần, buộc chạy bước tiếp theo',
    '地图载毕，用时 {a} 秒': 'Tải bản đồ xong, mất {a} giây',
    '移动模块加载超时，用时 {a} 秒，识别图片匹配值{b}': 'Tải mô-đun di chuyển quá thời gian, mất {a} giây, giá trị khớp ảnh nhận diện {b}',
    '移动模块成功，用时 {a} 秒': 'Mô-đun di chuyển thành công, mất {a} giây',
    '锄地结束！': 'Càn quét xong!',
    '开始判断1号位': 'Bắt đầu kiểm tra vị trí 1',
    '设置1号位为跑图角色': 'Đặt vị trí 1 làm nhân vật chạy bản đồ',

    # 3rdparty/Fhoe-Rail/utils/flows/combat.py
    '地图最后一个fighting:1，改为使用e': 'fighting:1 cuối cùng của bản đồ, đổi sang dùng E',
    '下滑查找零食': 'Cuộn xuống tìm đồ ăn vặt',
    '补E': 'Dùng thêm E',
    '补E结束': 'Dùng thêm E xong',
    '未战斗识别，匹配度{a}，需要{b}': 'Nhận diện không chiến đấu, độ khớp {a}, cần {b}',
    '不在战斗中': 'Không ở trong chiến đấu',
    '开始识别是否进入战斗': 'Bắt đầu nhận diện có vào chiến đấu không',
    '结束识别，识别时长{a}秒，此处可能无敌人': 'Kết thúc nhận diện, mất {a} giây, chỗ này có thể không có kẻ địch',
    '识别到警告，等待怪物开战': 'Nhận ra cảnh báo, chờ quái giao chiến',
    '识别到疑问，等待怪物开战': 'Nhận ra dấu hỏi, chờ quái giao chiến',
    '战斗开始': 'Bắt đầu chiến đấu',
    '识别点位{a}': 'Nhận diện điểm {a}',
    '开启自动战斗': 'Bật tự động chiến đấu',
    '开启自动战斗（通过行动条识别）': 'Bật tự động chiến đấu (nhận diện qua thanh hành động)',
    "开启自动战斗，识别'C'，匹配值：{a}": "Bật tự động chiến đấu, nhận ra 'C', giá trị khớp: {a}",
    '战斗超时': 'Chiến đấu quá thời gian',
    '未进入战斗': 'Không vào chiến đấu',

    # 3rdparty/Fhoe-Rail/utils/flows/handle.py
    "按下'F'，等待{a}秒": "Nhấn 'F', chờ {a} giây",
    "按下'F'，等待主界面检测": "Nhấn 'F', chờ kiểm tra màn hình chính",
    "检测到非正常'F'情况，不执行并跳过'F'": "Phát hiện 'F' bất thường, không chạy và bỏ qua 'F'",
    "检测到非正常'F'情况，继续执行": "Phát hiện 'F' bất thường, tiếp tục chạy",
    "扫描'F'图标": "Quét biểu tượng 'F'",
    "扫描'F'：{a}，匹配度：{b}": "Quét 'F': {a}, độ khớp: {b}",
    '扫描到 梦泡充能': 'Quét thấy Nạp Năng Lượng Bong Bóng Mơ',
    '扫描到 入画': 'Quét thấy Nhập Họa',
    '扫描到 界域定锚': 'Quét thấy Điểm Neo Không Gian',
    '扫描到 筑梦模块': 'Quét thấy Mô-đun Dựng Mơ',
    '扫描到 旁听': 'Quét thấy Dự Thính',
    '扫描到 梦境空间': 'Quét thấy Không Gian Mộng Cảnh',
    '扫描到 前往': 'Quét thấy Đi Tới',
    "扫描到 'F'": "Quét thấy 'F'",
    '扫描失败！': 'Quét thất bại!',
    '今天{a}，尝试购买': 'Hôm nay {a}, thử mua',
    '今天{a}，跳过': 'Hôm nay {a}, bỏ qua',
    '开始设置自动使用秘技消耗品': 'Bắt đầu cài tự dùng vật phẩm Bí kỹ',
    '未找到设置图标': 'Không tìm thấy biểu tượng cài đặt',
    '未找到其他设置选项': 'Không tìm thấy mục cài đặt khác',
    '未找到自动使用消耗品选项': 'Không tìm thấy mục tự dùng vật phẩm tiêu hao',
    '未找到确认按钮': 'Không tìm thấy nút xác nhận',
    '自动使用秘技消耗品设置成功': 'Cài tự dùng vật phẩm Bí kỹ thành công',
    '设置自动使用秘技消耗品失败: {a}': 'Cài tự dùng vật phẩm Bí kỹ thất bại: {a}',

    # 3rdparty/Fhoe-Rail/utils/flows/map.py
    '尝试打开地图 (尝试次数: {a}/{b})': 'Thử mở bản đồ (lần thử: {a}/{b})',
    '传送点已找到，匹配度：{a}': 'Đã tìm thấy điểm dịch chuyển, độ khớp: {a}',
    '传送点查找失败：超时或未达到最低阈值': 'Tìm điểm dịch chuyển thất bại: quá thời gian hoặc chưa đạt ngưỡng tối thiểu',
    '尝试 {a} ，当前阈值：{b}': 'Thử {a}, ngưỡng hiện tại: {b}',
    '开始按照设置相对移动地图': 'Bắt đầu di chuyển bản đồ tương đối theo cài đặt',
    '地图左移': 'Bản đồ sang trái',
    '地图上移': 'Bản đồ lên trên',
    '地图右移': 'Bản đồ sang phải',
    '地图下移': 'Bản đồ xuống dưới',
    '开始按照设置精确移动地图，先定位到地图左上角后移动到目标位置': 'Bắt đầu di chuyển bản đồ chính xác theo cài đặt, định vị góc trên trái rồi đi tới vị trí đích',
    '地图左上移': 'Bản đồ lên trên bên trái',
    '开始移动右侧场景，{a}，当前所需匹配值{b}': 'Bắt đầu di chuyển cảnh bên phải, {a}, giá trị khớp cần hiện tại {b}',
    '地图 {a} 不在白名单中，将跳过此地图。': 'Bản đồ {a} không có trong danh sách cho phép, sẽ bỏ qua bản đồ này.',
    "配置错误：'forbid_map' 应只包含字符串。": "Lỗi cấu hình: 'forbid_map' chỉ được chứa chuỗi.",
    '地图 {a} 在禁止列表中，将跳过此地图。': 'Bản đồ {a} nằm trong danh sách cấm, sẽ bỏ qua bản đồ này.',
    '星球相同，跳过选择星球 {a}': 'Cùng hành tinh, bỏ qua chọn hành tinh {a}',
    '检测到未成功点击星球，尝试重试点击星球，鼠标点击间隔时间 {a}': 'Phát hiện chưa bấm được hành tinh, thử bấm lại, khoảng cách giữa các lần bấm {a}',
    '已在对应楼层，跳过选择楼层': 'Đã ở đúng tầng, bỏ qua chọn tầng',
    "检测到星轨航图，不进行点击'返回'": "Phát hiện Bản Đồ Tinh Quỹ, không bấm 'Quay lại'",
    '找到返回键': 'Đã tìm thấy nút quay lại',
    '按下s打断技能': 'Nhấn s để ngắt kỹ năng',
    '识别点位{a}，匹配度{b}': 'Nhận diện điểm {a}, độ khớp {b}',
    '地图最小化，识别图片匹配度{a}': 'Bản đồ thu nhỏ, độ khớp ảnh nhận diện {a}',

    # 3rdparty/Fhoe-Rail/utils/flows/map_operations.py
    '等待窗口 {a} 初始化完成': 'Chờ cửa sổ {a} khởi tạo xong',
    '自动使用秘技消耗品设置失败，继续执行地图流程': 'Cài tự dùng vật phẩm Bí kỹ thất bại, tiếp tục quy trình bản đồ',
    '区间运行：{a} → {b}，共 {c} 张地图': 'Chạy theo khoảng: {a} → {b}, tổng {c} bản đồ',
    '地图编号 {a} 不存在，请尝试检查地图文件': 'Mã bản đồ {a} không tồn tại, hãy kiểm tra file bản đồ',
    '{a}用时『{b}』,总计:『{c}』': '{a} mất『{b}』, tổng:『{c}』',
    '路线领航员：{a} 感谢她(们)的无私奉献，准备开始路线：{b}': 'Người dẫn đường: {a} cảm ơn sự đóng góp vô tư của cô ấy (họ), chuẩn bị bắt đầu lộ trình: {b}',
    ' config.json 中的 allow_map_buy 为 False ，跳过该图{a}，如果需要开启购买请改为 True 并且【自行确保】能够正常购买对应物品': ' allow_map_buy trong config.json là False, bỏ qua bản đồ {a}, nếu cần bật mua hãy đổi thành True và [tự đảm bảo] mua được vật phẩm tương ứng',
    ' config.json 中的 allow_snack_buy 为 False ，跳过该图{a}，如果需要开启购买请改为 True 并且【自行确保】能够正常购买对应物品': ' allow_snack_buy trong config.json là False, bỏ qua bản đồ {a}, nếu cần bật mua hãy đổi thành True và [tự đảm bảo] mua được vật phẩm tương ứng',
    ' config.json 中的 allow_memory_token 为 False ，跳过该图{a}，如果需要开启请改为 True 并且【自行确保】能够正常获得对应物品': ' allow_memory_token trong config.json là False, bỏ qua bản đồ {a}, nếu cần bật hãy đổi thành True và [tự đảm bảo] nhận được vật phẩm tương ứng',
    'floor目标值{a}在数组{b}中的下标为{c}': 'Giá trị đích của floor {a} có chỉ số {c} trong mảng {b}',
    'floor处理异常: {a}': 'Lỗi xử lý floor: {a}',
    '传送点击（{a}）': 'Bấm dịch chuyển ({a})',
    'F键错误，跳过当前地图': 'Lỗi phím F, bỏ qua bản đồ hiện tại',
    '地图加载前的传送点为 {a}': 'Điểm dịch chuyển trước khi tải bản đồ là {a}',
    '筑梦机关检查通过': 'Kiểm tra cơ quan Dựng Mơ đạt',
    '筑梦机关检查不通过，请将机关调整到正确的位置上': 'Kiểm tra cơ quan Dựng Mơ không đạt, hãy chỉnh cơ quan về đúng vị trí',
    '执行alt': 'Chạy alt',
    'wait={a}s：等待画面静止（兜底 {b}s）': 'wait={a}s: chờ màn hình đứng yên (dự phòng {b}s)',
    '画面已静止 {a}s（帧差均值 {b}），继续': 'Màn hình đã đứng yên {a}s (chênh lệch khung trung bình {b}), tiếp tục',
    'wait 兜底超时（{a}s），按原节奏继续': 'wait dự phòng quá thời gian ({a}s), tiếp tục theo nhịp cũ',
    'wait 截图失败，本样本作废：{a}': 'wait chụp màn hình thất bại, bỏ mẫu này: {a}',
    '返回主界面，准备执行地图步骤': 'Quay về màn hình chính, chuẩn bị chạy các bước bản đồ',
    '执行{a}文件:{b}': 'Chạy file {a}: {b}',

    # 3rdparty/Fhoe-Rail/utils/flows/monthly_pass.py
    '等待至{a}:{b}后识别月卡': 'Chờ tới {a}:{b} rồi nhận diện thẻ tháng',
    '当前时间：{a}': 'Thời gian hiện tại: {a}',
    '目标时间：{a}': 'Thời gian đích: {a}',
    '等待{a}秒后尝试识别点击月卡': 'Chờ {a} giây rồi thử nhận diện và bấm thẻ tháng',
    '月卡检查时间更新至：{a}': 'Thời gian kiểm tra thẻ tháng cập nhật thành: {a}',
    '判断是否存在月卡': 'Kiểm tra có thẻ tháng không',
    '识别到主界面，无月卡，图片匹配度: {a} ({b}, {c})': 'Nhận ra màn hình chính, không có thẻ tháng, độ khớp ảnh: {a} ({b}, {c})',
    '准备点击月卡': 'Chuẩn bị bấm thẻ tháng',
    '月卡识别图缺失或损坏：{a}': 'Ảnh nhận diện thẻ tháng bị thiếu hoặc hỏng: {a}',
    '未识别到月卡图片（{a}），图片匹配度：{b} 需要 > {c}': 'Không nhận ra ảnh thẻ tháng ({a}), độ khớp ảnh: {b} cần > {c}',
    '识别到月卡领取界面（{a}），图片匹配度: {b} {c}': 'Nhận ra màn hình nhận thẻ tháng ({a}), độ khớp ảnh: {b} {c}',
    '找到月卡奖励图标，图片匹配度：{a}': 'Đã tìm thấy biểu tượng thưởng thẻ tháng, độ khớp ảnh: {a}',

    # 3rdparty/Fhoe-Rail/utils/flows/movement.py
    '强制关闭疾跑normal_run:{a}': 'Buộc tắt chạy nhanh normal_run: {a}',
    '进入战斗': 'Vào chiến đấu',
    '上一次疾跑状态: {a}': 'Trạng thái chạy nhanh lần trước: {a}',
    '警告，此处出现系统卡顿，实际多移动{a}秒，可能造成路线错误': 'Cảnh báo, chỗ này hệ thống bị giật, thực tế di chuyển thêm {a} giây, có thể làm sai lộ trình',
    '强制断开疾跑': 'Buộc ngắt chạy nhanh',
    '当前已{a}疾跑': 'Hiện đã {a} chạy nhanh',
    '检测疾跑任务已在运行，跳过启动': 'Phát hiện tác vụ chạy nhanh đang chạy, bỏ qua khởi động',
    '检测任务已停止': 'Tác vụ kiểm tra đã dừng',
    '调用enable_run': 'Gọi enable_run',
    '开启疾跑': 'Bật chạy nhanh',
    '疾跑匹配度: {a}': 'Độ khớp chạy nhanh: {a}',

    # 3rdparty/Fhoe-Rail/utils/flows/orientation.py
    '{a}，计算角度ang:{b}，旋转角度sub:{c}': '{a}, góc tính được ang: {b}, góc xoay sub: {c}',
    '疑似校准错误': 'Có vẻ hiệu chỉnh sai',
    '校准完成，angle: {a}': 'Hiệu chỉnh xong, angle: {a}',
    '校准失败': 'Hiệu chỉnh thất bại',

    # 3rdparty/Fhoe-Rail/utils/flows/puzzle_exit.py
    '检测到“是否放弃游玩？”，确认退出解谜并等待主界面': 'Phát hiện "Có muốn bỏ chơi không?", xác nhận thoát giải đố và chờ màn hình chính',

    # 3rdparty/Fhoe-Rail/utils/flows/report.py
    '结束该阶段的锄地，总计用时 {a}，总计战斗用时 {b}': 'Kết thúc giai đoạn càn quét này, tổng thời gian {a}, tổng thời gian chiến đấu {b}',
    '疾跑节约的时间为 {a}': 'Thời gian tiết kiệm nhờ chạy nhanh là {a}',
    '开始地图：{a}，结束地图：{b}': 'Bản đồ bắt đầu: {a}, bản đồ kết thúc: {b}',
    '战斗次数：{a}': 'Số lần chiến đấu: {a}',
    '未战斗次数：{a}': 'Số lần không chiến đấu: {a}',
    '未战斗次数在非黄泉地图首次锄地参考值：70-80，不作为漏怪标准，漏怪具体请在背包中对材料进行溯源查找': 'Số lần không chiến đấu ở bản đồ không phải Acheron khi càn quét lần đầu tham khảo: 70-80, không dùng làm chuẩn bỏ sót quái, bỏ sót cụ thể hãy truy nguồn nguyên liệu trong túi đồ',
    '奇巧零食使用次数：{a}': 'Số lần dùng Đồ Ăn Vặt Tinh Xảo: {a}',
    '异常战斗识别（战斗时间 < {a} 秒）次数：{b}': 'Số lần nhận diện chiến đấu bất thường (thời gian chiến đấu < {a} giây): {b}',
    '系统卡顿次数：{a}': 'Số lần hệ thống bị giật: {a}',
    '黄泉模式，异常进入战斗：{a}': 'Chế độ Acheron, vào chiến đấu bất thường: {a}',
    '异常 F 键地图：{a}': 'Bản đồ có phím F bất thường: {a}',

    # 3rdparty/Fhoe-Rail/utils/flows/roles/first_role.py
    '1号位角色校验通过：{a}，匹配度{b}': 'Kiểm tra nhân vật vị trí 1 đạt: {a}, độ khớp {b}',

    # 3rdparty/Fhoe-Rail/utils/ui/map_selector.py
    "main_map '{a}' 在地图版本 '{b}' 不可用，本次运行回退为 '{c}'（不修改配置）。": "main_map '{a}' không dùng được ở phiên bản bản đồ '{b}', lần chạy này quay về '{c}' (không sửa cấu hình).",
    '设置完成': 'Cài đặt xong',
    '请配置allowlist_map的值，当前allowlist_map:{a}': 'Hãy cấu hình giá trị allowlist_map, allowlist_map hiện tại: {a}',

    # 3rdparty/Fhoe-Rail/utils/ui/pause.py
    "检测到按下'F7'，即将继续": "Phát hiện nhấn 'F7', sắp tiếp tục",
    "检测到按下'F8'，当前已在暂停，无操作": "Phát hiện nhấn 'F8', hiện đang tạm dừng, không làm gì",
    "检测到按下'F8'暂停，将在下一个检测点自动暂停。按下'F7'继续 或 选中传送点后按下'F9'重新传送至地图": "Phát hiện nhấn 'F8' để tạm dừng, sẽ tự dừng ở điểm kiểm tra tiếp theo. Nhấn 'F7' để tiếp tục hoặc chọn điểm dịch chuyển rồi nhấn 'F9' để dịch chuyển lại tới bản đồ",
    "检测到按下'F9'，即将重新传送至地图": "Phát hiện nhấn 'F9', sắp dịch chuyển lại tới bản đồ",
    "检测到按下'F10'，即将重跑map": "Phát hiện nhấn 'F10', sắp chạy lại map",
    '展示图片：{a}': 'Hiện ảnh: {a}',

    # 3rdparty/Fhoe-Rail/utils/ui/record.py
    '3s后开启录制,F9终止保存': 'Bật ghi sau 3s, F9 để dừng và lưu',
    '中心点坐标': 'Tọa độ điểm giữa',
    '捕捉按键按下:': 'Bắt phím nhấn:',
    '捕捉: space': 'Bắt: space',
    '捕捉: esc': 'Bắt: esc',
    '捕捉: caps': 'Bắt: caps',
    '捕捉X进入战斗': 'Bắt X để vào chiến đấu',
    '捕捉M:': 'Bắt M:',
    '保存': 'Lưu',
    '捕捉:': 'Bắt:',
    '视角相对距离计算完成:': 'Tính xong khoảng cách tương đối của góc nhìn:',
    '校验错误: {a}: {b}': 'Lỗi kiểm tra: {a}: {b}',
    '产物校验通过': 'Kiểm tra sản phẩm đạt',

    # 3rdparty/Fhoe-Rail/utils/ui/setting.py
    '错误的set_config参数: {a}': 'Tham số set_config sai: {a}',
    '地图数据加载失败: {a}': 'Tải dữ liệu bản đồ thất bại: {a}',
    '未找到 {a} 号星球的地图数据': 'Không tìm thấy dữ liệu bản đồ của hành tinh số {a}',
    '已添加子地图 {a} 到列表': 'Đã thêm bản đồ con {a} vào danh sách',

    # 3rdparty/Fhoe-Rail/utils/ui/text_window.py
    '当前环境没有 tkinter，调试窗口 {a} 不可用（已降级）': 'Môi trường hiện tại không có tkinter, cửa sổ gỡ lỗi {a} không dùng được (đã hạ cấp)',

    # 3rdparty/Fhoe-Rail/utils/vision/blackscreen.py
    '当前黑屏，值为{a} < {b}': 'Màn hình đang đen, giá trị {a} < {b}',
    '匹配到{a}，匹配度{b}': 'Khớp được {a}, độ khớp {b}',

    # 3rdparty/Fhoe-Rail/utils/vision/images.py
    '加载图片时发生错误: 路径不存在或文件损坏: {a}': 'Có lỗi khi tải ảnh: đường dẫn không tồn tại hoặc file hỏng: {a}',
    '加载图片时发生错误: {a}': 'Có lỗi khi tải ảnh: {a}',
    '警告: 图片 {a} 加载失败，路径为 {b}': 'Cảnh báo: tải ảnh {a} thất bại, đường dẫn là {b}',

    # 3rdparty/Fhoe-Rail/utils/vision/matcher.py
    '找到图片，匹配值：{a}': 'Đã tìm thấy ảnh, giá trị khớp: {a}',
    '检测到{a}，耗时 {b} 秒': 'Phát hiện {a}, mất {b} giây',
    '检测图片序号为{a}，匹配度{b}，匹配位置为{c}': 'Số thứ tự ảnh phát hiện là {a}, độ khớp {b}, vị trí khớp {c}',
    '在 {a} 秒 的时间内未检测到{b}，相似图片最高匹配值{c}': 'Trong {a} giây không phát hiện {b}, giá trị khớp cao nhất của ảnh gần giống {c}',
    '颜色反转后的匹配值：{a}，反转前匹配值：{b}': 'Giá trị khớp sau khi đảo màu: {a}, trước khi đảo: {b}',
    '超过重试次数，强制认为原图正确': 'Vượt số lần thử lại, buộc coi ảnh gốc là đúng',
    '图片不存在: {a}': 'Ảnh không tồn tại: {a}',
    '阴阳变转': 'Âm dương đảo chuyển',
    '查找图片超时 {a} ，识别模式 {b}，最相似图片匹配值 {c}，所需匹配值 {d}': 'Tìm ảnh quá thời gian {a}, chế độ nhận diện {b}, giá trị khớp của ảnh giống nhất {c}, giá trị khớp cần {d}',

    # 3rdparty/Fhoe-Rail/utils/vision/samples.py
    '图片样本收集已开启（模式：{a}），产物目录：{b}': 'Đã bật thu thập mẫu ảnh (chế độ: {a}), thư mục sản phẩm: {b}',
    '记录图片使用情况失败（不影响跑图）：{a}': 'Ghi tình hình dùng ảnh thất bại (không ảnh hưởng chạy bản đồ): {a}',
    '记录图片样本失败（不影响跑图）：{a}': 'Ghi mẫu ảnh thất bại (không ảnh hưởng chạy bản đồ): {a}',
    '写图片样本报告失败（不影响跑图）：{a}': 'Ghi báo cáo mẫu ảnh thất bại (không ảnh hưởng chạy bản đồ): {a}',
    '样本清单读不出来（{a}），本次从零开始累计：{b}': 'Không đọc được danh sách mẫu ({a}), lần này cộng dồn lại từ đầu: {b}',
    '{a} 被别的程序占着（多半是你正开着它），这次没更新成；{b} 秒内不再重试，关掉它就会自己跟上': '{a} đang bị chương trình khác chiếm (thường là bạn đang mở nó), lần này chưa cập nhật được; trong {b} giây sẽ không thử lại, đóng nó lại là tự cập nhật theo',
    '图片样本已存：{a}': 'Đã lưu mẫu ảnh: {a}',
    '存图片样本失败（{a}）：{b}': 'Lưu mẫu ảnh thất bại ({a}): {b}',
    '已关闭正在运行的后台浏览器': 'Đã đóng trình duyệt chạy nền đang mở',
    # utils/temporary_graphics.py, tasks/game/starrailcontroller.py, module/game/local.py
    '未能终止当前分身会话中的游戏进程：{a}': 'Không kết thúc được tiến trình game trong phiên phân thân hiện tại: {a}',
    '无法记录临时分辨率备份，本次跳过修改游戏分辨率': 'Không ghi được bản sao lưu độ phân giải tạm, lần này bỏ qua đổi độ phân giải game',
    '无法记录临时自动 HDR 备份，本次跳过修改游戏自动 HDR': 'Không ghi được bản sao lưu Auto HDR tạm, lần này bỏ qua đổi Auto HDR của game',
    '无法确认当前游戏分辨率设置，未覆盖；原始备份保留在 {a}': 'Không xác nhận được cài đặt độ phân giải game hiện tại, không ghi đè; bản sao lưu gốc vẫn giữ ở {a}',
    '无法确认当前自动 HDR 设置，未覆盖；原始备份保留在 {a}': 'Không xác nhận được cài đặt Auto HDR hiện tại, không ghi đè; bản sao lưu gốc vẫn giữ ở {a}',
    '已恢复原有游戏分辨率配置': 'Đã khôi phục cấu hình độ phân giải game ban đầu',
    '已恢复原有自动 HDR 配置': 'Đã khôi phục cấu hình Auto HDR ban đầu',
    '显示设置已被用户修改，已保留当前设置；原始备份已归档至 {a}': 'Cài đặt hiển thị đã bị người dùng sửa, đã giữ cài đặt hiện tại; bản sao lưu gốc đã được lưu trữ tại {a}',
    '显示设置已被其它来源修改，未覆盖；任务和游戏结束后将归档备份 {a}': 'Cài đặt hiển thị đã bị nơi khác sửa, không ghi đè; sau khi nhiệm vụ và game kết thúc sẽ lưu trữ bản sao lưu {a}',
    '恢复上次临时显示设置失败，备份已保留：{a}': 'Khôi phục cài đặt hiển thị tạm thời lần trước thất bại, bản sao lưu vẫn giữ: {a}',
    '恢复显示设置失败，备份已保留，将在下次启动助手时重试：{a}': 'Khôi phục cài đặt hiển thị thất bại, bản sao lưu vẫn giữ, sẽ thử lại khi mở trợ lý lần sau: {a}',
    '显示设置已被其它来源修改，未覆盖；游戏退出后将归档备份 {a}': 'Cài đặt hiển thị đã bị nơi khác sửa, không ghi đè; sau khi game thoát sẽ lưu trữ bản sao lưu {a}',
    # cập nhật macOS, trình duyệt WebKit (bản gốc 5d09ce8)
    '当前平台或版本不支持应用内自动更新，已改为打开链接: {a}': 'Nền tảng hoặc phiên bản hiện tại không hỗ trợ tự cập nhật trong app, đã chuyển sang mở liên kết: {a}',
    'Mirror酱 暂未提供当前平台或通道安装包，保留开源渠道更新: {a}': 'Mirror酱 chưa có gói cài cho nền tảng hoặc kênh hiện tại, giữ cập nhật qua kênh mã nguồn mở: {a}',
    '首次使用请先打开图形界面 {a}，阅读并确认免责声明': 'Lần đầu dùng hãy mở giao diện {a}, đọc và xác nhận lời miễn trừ trách nhiệm',
    '已关闭所有后台内置浏览器': 'Đã đóng mọi trình duyệt tích hợp chạy nền',
    '正在使用镜像源直链下载，浏览器镜像源：{a}，驱动镜像源：{b}': 'Đang tải trực tiếp từ nguồn mirror, mirror trình duyệt: {a}, mirror driver: {b}',
    '镜像源直链准备 {a} 驱动失败（{b}），将回退到官方源重试...': 'Chuẩn bị driver {a} từ mirror thất bại ({b}), sẽ quay về nguồn chính thức để thử lại...',
    '镜像源直链下载失败（{a}），将回退到官方源重试...': 'Tải trực tiếp từ mirror thất bại ({a}), sẽ quay về nguồn chính thức để thử lại...',
    '首次源码运行正在编译 macOS 内置 WebKit 浏览器组件...': 'Lần đầu chạy từ mã nguồn, đang biên dịch thành phần trình duyệt WebKit có sẵn của macOS...',
    '当前平台暂不支持应用内自动更新，已改为打开官网下载页: {a}': 'Nền tảng hiện tại chưa hỗ trợ tự cập nhật trong app, đã chuyển sang mở trang tải của trang chủ: {a}',
    'Mirror酱 发现新版本 (macOS): {a}': 'Mirror酱 phát hiện bản mới (macOS): {a}',
    'GitHub 发现新版本 (macOS): {a}': 'GitHub phát hiện bản mới (macOS): {a}',
    'GitHub 发现新版本 {a}，但当前发布暂未包含兼容的 macOS 安装包': 'GitHub phát hiện bản mới {a}, nhưng bản phát hành này chưa có gói cài macOS tương thích',
    '当前平台暂不支持自动更新，请前往官网 {a} 下载最新版本': 'Nền tảng hiện tại chưa hỗ trợ tự cập nhật, hãy lên trang chủ {a} tải bản mới nhất',
    '启动 macOS 更新安装器，程序即将退出并替换为新版本': 'Khởi động trình cài bản cập nhật macOS, chương trình sắp thoát và được thay bằng bản mới',
    '检测到云 App 的退出确认弹窗，已点「继续游戏」继续任务': 'Phát hiện cửa sổ xác nhận thoát của app cloud, đã bấm «Tiếp tục chơi» để chạy tiếp nhiệm vụ',
    # Android: game đám mây bản web, NCNN OCR, lặp lại nhiệm vụ (bản gốc 74524f2)
    'OCR 运行时就绪（{a}，{b} 线程，{c}），用时 {d} 秒': 'Môi trường OCR đã sẵn sàng ({a}, {b} luồng, {c}), mất {d} giây',
    '网页云游戏进入游戏就绪，用时 {a} 秒': 'Game đám mây bản web đã vào game sẵn sàng, mất {a} giây',
    '不支持的运行方式：{a}': 'Cách chạy không được hỗ trợ: {a}',
    '未启用 NCNN OCR，将使用 ONNXRuntime(CPU)：{a}': 'Chưa bật NCNN OCR, sẽ dùng ONNXRuntime(CPU): {a}',
    '{a}循环已完成第 {b} 轮，准备继续下一轮': '{a} lặp lại đã xong lượt thứ {b}, chuẩn bị lượt tiếp theo',
    '{a}循环本轮未完成（连续失败 {b}/{c}）': '{a} lặp lại lượt này chưa xong (thất bại liên tiếp {b}/{c})',
    '启动阶段检测到确认弹窗，已点击确认': 'Lúc khởi động phát hiện hộp xác nhận, đã bấm xác nhận',
    '网页云游戏暂不支持任务：{a}': 'Game đám mây bản web chưa hỗ trợ nhiệm vụ: {a}',
    '{a}连续 {b} 轮未完成，已自动停止循环': '{a} liên tiếp {b} lượt chưa xong, đã tự dừng lặp lại',
    '游戏已进入可操作界面：{a}': 'Game đã vào màn hình điều khiển được: {a}',
    '检测到月卡界面，已点击领取': 'Phát hiện màn hình thẻ tháng, đã bấm nhận',
    '启动阶段检测到「{a}」，已点击': 'Lúc khởi động phát hiện «{a}», đã bấm',
    '网页云游戏收尾异常：{a}': 'Game đám mây bản web dọn dẹp bị lỗi: {a}',
    '检测到「点击进入」，已点击进入游戏': 'Phát hiện «Bấm để vào», đã bấm vào game',
    '检测到「开始游戏」，已点击': 'Phát hiện «Bắt đầu game», đã bấm',
    '{a}未完成：{b}': '{a} chưa xong: {b}',
    '写入剪贴板未确认（{a}）：{b}': 'Ghi clipboard chưa được xác nhận ({a}): {b}',
    '取帧失败核查发现云游戏断线（{a}），尝试重连（1/1）': 'Kiểm tra lỗi lấy khung hình phát hiện game đám mây mất kết nối ({a}), thử kết nối lại (1/1)',
    '网页云游戏初始配置注入成功': 'Đã nạp cấu hình ban đầu cho game đám mây bản web',
    '开局检测到上一轮残留{a}，重新加载官方页清理现场': 'Lúc mở ván phát hiện {a} còn sót từ lượt trước, tải lại trang chính thức để dọn hiện trường',
    '启动器后台点击取消：未找到启动器窗口': 'Hủy bấm nền: không tìm thấy cửa sổ trình khởi chạy',
    '启动器后台输入不支持鼠标拖动': 'Thao tác nền với trình khởi chạy không hỗ trợ kéo chuột',
    '启动器后台输入不支持鼠标滚轮': 'Thao tác nền với trình khởi chạy không hỗ trợ lăn chuột',
    '启动器后台输入不支持键盘按键': 'Thao tác nền với trình khởi chạy không hỗ trợ phím bấm',
    '启动器后台输入不支持无坐标点击': 'Thao tác nền với trình khởi chạy không hỗ trợ bấm mà không có tọa độ',
    '启动器后台输入不支持文本输入': 'Thao tác nền với trình khởi chạy không hỗ trợ nhập chữ',
    '目标图片：{a} 相似度：{b} 匹配阈值：{c}': 'Ảnh cần tìm: {a}, độ giống: {b}, ngưỡng khớp: {c}',
    '目标文字：{a} 相似度：{b}': 'Chữ cần tìm: {a}, độ giống: {b}',
    '目标文字：{a} 未找到匹配文字': 'Chữ cần tìm: {a}, không tìm thấy chữ khớp',
    '目标文字：{a} 距离：{b}': 'Chữ cần tìm: {a}, khoảng cách: {b}',
    '目标内容：{a} 未找到': 'Nội dung cần tìm: {a}, không tìm thấy',
    '未识别出任何文字': 'Không nhận diện được chữ nào',
    'OCR未识别到任何文字': 'OCR không nhận diện được chữ nào',
    '启动器 UIA 命中：{a} 控件={b} 区域={c}': 'UIA của trình khởi chạy tìm thấy: {a}, điều khiển={b}, vùng={c}',
    '启动器 UIA 未找到目标文字：{a}（DOM 已就绪，跳过冗余 OCR）': 'UIA của trình khởi chạy không tìm thấy chữ: {a} (DOM đã sẵn sàng, bỏ qua OCR thừa)',
    '启动器后台操作仅支持 Windows 平台': 'Thao tác nền với trình khởi chạy chỉ hỗ trợ Windows',
    '启动器后台截图失败：{a}': 'Chụp nền trình khởi chạy thất bại: {a}',
    '向启动器窗口发送后台点击被系统拒绝（UIPI 权限不足，请以管理员身份运行）': 'Hệ thống từ chối bấm nền vào trình khởi chạy (thiếu quyền UIPI, hãy chạy bằng quyền quản trị viên)',
    '启动器窗口句柄已失效，取消本次点击': 'Cửa sổ trình khởi chạy không còn hợp lệ, hủy lần bấm này',
    '向启动器窗口发送消息失败：{a}': 'Gửi thông điệp tới cửa sổ trình khởi chạy thất bại: {a}',
    '启动器后台点击 hwnd={a} client=({b}, {c})': 'Bấm nền trình khởi chạy hwnd={a} client=({b}, {c})',
    '启动器点击坐标超出客户区：screen=({a}, {b}), origin={c}, size={d}': 'Tọa độ bấm nằm ngoài cửa sổ trình khởi chạy: screen=({a}, {b}), origin={c}, size={d}',
    'UIA 仅支持 Windows 平台': 'UIA chỉ hỗ trợ Windows',
    '唤醒启动器无障碍树失败：{a}': 'Đánh thức cây trợ năng của trình khởi chạy thất bại: {a}',
    '创建 CUIAutomation 失败：{a}': 'Tạo CUIAutomation thất bại: {a}',
    'CoInitializeEx 失败：{a}': 'CoInitializeEx thất bại: {a}',
    '读取启动器 UIA 树失败：{a}': 'Đọc cây UIA của trình khởi chạy thất bại: {a}',
    '启动器 UIA DoDefaultAction 失败：{a}': 'UIA DoDefaultAction của trình khởi chạy thất bại: {a}',
    'Epic 启动[识别按钮]：已后台点击 HoYoPlay 开始游戏，停止按钮操作': 'Khởi động Epic [nhận diện nút]: đã bấm nền nút bắt đầu game trong HoYoPlay, dừng thao tác nút',
    'Epic 启动[识别按钮]超时：未识别到右下角开始游戏，请确认 HoYoPlay 已登录、星铁页面已打开且无需更新': 'Khởi động Epic [nhận diện nút] quá thời gian: không thấy nút bắt đầu game ở góc dưới bên phải, hãy kiểm tra HoYoPlay đã đăng nhập, đang mở trang Star Rail và không cần cập nhật',
    '收尾核对界面 {a} 出错：{b}': 'Lỗi khi kiểm tra lại màn hình {a}: {b}',
    '角色领取弹窗已处理完成，当前界面：{a}': 'Đã xử lý xong cửa sổ nhận nhân vật, màn hình hiện tại: {a}',
    '角色领取弹窗收尾读取画面暂未就绪：{a}': 'Chưa đọc được hình ảnh khi đóng cửa sổ nhận nhân vật: {a}',
    '角色领取弹窗仍在显示，再次点击领取（{a}/{b}）': 'Cửa sổ nhận nhân vật vẫn còn hiện, bấm nhận lần nữa ({a}/{b})',
    '检测到角色养成补给获得物品弹窗，已点击空白处关闭': 'Phát hiện cửa sổ nhận vật phẩm nâng cấp nhân vật, đã bấm chỗ trống để đóng',
    '检测到角色养成补给获得物品弹窗，已尝试关闭': 'Phát hiện cửa sổ nhận vật phẩm nâng cấp nhân vật, đã thử đóng',
    '检测到角色获取展示界面，已尝试关闭': 'Phát hiện màn hình giới thiệu nhân vật vừa nhận, đã thử đóng',
    '角色领取弹窗收尾已达到本轮上限，交还外层界面识别继续检查': 'Đã hết số lần thử đóng cửa sổ nhận nhân vật trong lượt này, chuyển cho phần nhận diện màn hình kiểm tra tiếp',
    '检测到「交错的旋律」角色领取弹窗，已点击领取': 'Phát hiện cửa sổ nhận nhân vật "Giai điệu đan xen", đã bấm nhận',
    '点击{a}领取后未检测到关闭提示，停止继续领取': 'Đã bấm nhận thưởng {a} nhưng không thấy dòng nhắc đóng, dừng nhận',
    '{a}领取达到最大尝试次数（{b}），停止继续领取': 'Nhận thưởng {a} đã hết số lần thử ({b}), dừng nhận',
    '检测到{a}奖励，但未能点击领取按钮': 'Phát hiện phần thưởng {a} nhưng không bấm được nút nhận',
    '等待启动器窗口超时': 'Chờ cửa sổ trình khởi chạy quá thời gian',
    '检测到启动器可更新已开始下载': 'Phát hiện trình khởi chạy có bản mới, đã bắt đầu tải',
    '检测到游戏可更新已开始下载': 'Phát hiện game có bản mới, đã bắt đầu tải',
    '检测到预下载已开始下载': 'Phát hiện gói tải trước, đã bắt đầu tải',
    '已点击预下载按钮，但等待确认下载按钮超时': 'Đã bấm nút tải trước nhưng chờ nút xác nhận tải quá thời gian',
    '巡星之礼': 'quà đăng nhập (Gift of Odyssey)',
    '巡光之礼': 'quà đăng nhập (Gift of Radiance)',
    '庆典祝礼': 'quà lễ hội',
    '奖励全部领完': 'Đã nhận hết phần thưởng',
    '还有限时项没清完，请到活动内「限时奖励」看进度': 'Còn mục giới hạn chưa làm xong, hãy xem tiến độ ở "限时奖励" (Phần thưởng giới hạn) trong sự kiện',
    '六个关卡都已打勾': 'Cả sáu ải đều đã được đánh dấu',
    '通关 {a} 次': 'Vượt ải {a} lần',
    '打完第三位面，轮次不够没进第四位面': 'Đã xong Vị Diện Thứ Ba, không đủ lượt nên không vào Vị Diện Thứ Tư',
    '二相乐园游梦记尚有部分限时项未自动清完，请检查活动内「限时奖励」进度': 'Planarcadia Reverie còn mục giới hạn chưa tự làm xong, hãy xem tiến độ "限时奖励" (Phần thưởng giới hạn) trong sự kiện',
    '逐光捡金未启用任何模式，请至少启用混沌回忆、虚构叙事或末日幻影中的一个模式': 'Ánh Sáng Kho Báu chưa bật chế độ nào, hãy bật ít nhất một trong Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu hoặc Ảo Ảnh Tận Thế',
    '图片匹配': 'khớp ảnh',
    '已发送网页云游戏控制通道保活信号（via={a}）': 'Đã gửi tín hiệu giữ kết nối cho game đám mây bản web (via={a})',
    '启动网页角色 UID 查询失败（可忽略）：{a}': 'Bắt đầu tra UID nhân vật trên web thất bại (có thể bỏ qua): {a}',
    '发送网页云游戏保活信号失败（可忽略）：{a}': 'Gửi tín hiệu giữ kết nối cho game đám mây bản web thất bại (có thể bỏ qua): {a}',
    '发送网页云游戏保活信号异常（可忽略）：{a}': 'Lỗi khi gửi tín hiệu giữ kết nối cho game đám mây bản web (có thể bỏ qua): {a}',
    '轮询网页角色 UID 失败（可忽略）：{a}': 'Đọc UID nhân vật trên web thất bại (có thể bỏ qua): {a}',
    '已通过网页角色列表获取 UID 并写入云游戏自动战斗与二倍速配置：status={a}': 'Đã lấy UID từ danh sách nhân vật trên web và ghi cấu hình tự động chiến đấu, tốc độ x2 cho game đám mây: status={a}',
    '已写入云游戏自动战斗与二倍速配置：status={a}': 'Đã ghi cấu hình tự động chiến đấu và tốc độ x2 cho game đám mây: status={a}',
    '已写入云游戏自动战斗配置：status={a}（未检测到 UID，跳过二倍速）': 'Đã ghi cấu hình tự động chiến đấu cho game đám mây: status={a} (không thấy UID, bỏ qua tốc độ x2)',
    '未检测到 UID，战斗二倍速将在下次启动时自动配置': 'Không thấy UID, tốc độ chiến đấu x2 sẽ được tự cấu hình ở lần khởi động sau',
    '云游戏 localStorage 读取返回非字符串结果，跳过自动战斗配置同步': 'Đọc localStorage của game đám mây không trả về chuỗi, bỏ qua đồng bộ cấu hình tự động chiến đấu',
    '发送云游戏保活信号失败（可忽略）：{a}': 'Gửi tín hiệu giữ kết nối cho game đám mây thất bại (có thể bỏ qua): {a}',
    '已发送云游戏控制通道保活信号（via={a}）': 'Đã gửi tín hiệu giữ kết nối cho game đám mây (via={a})',
    '云游戏控制通道保活返回异常（可忽略）：{a}': 'Tín hiệu giữ kết nối game đám mây trả về bất thường (có thể bỏ qua): {a}',
    '通过网页接口获取星铁 UID 失败（可忽略）：{a}': 'Lấy UID Star Rail qua web thất bại (có thể bỏ qua): {a}',
    '读取云游戏自动战斗配置失败（可忽略）：{a}': 'Đọc cấu hình tự động chiến đấu của game đám mây thất bại (có thể bỏ qua): {a}',
    '已通过网页角色列表获取 UID，设置战斗二倍速为 {a}': 'Đã lấy UID từ danh sách nhân vật trên web, đặt tốc độ chiến đấu x2 thành {a}',
    '登录前暂未检测到 UID，将在登录后自动获取并配置战斗二倍速': 'Chưa thấy UID trước khi đăng nhập, sẽ tự lấy và cấu hình tốc độ chiến đấu x2 sau khi đăng nhập',
    '发送 WebKit 云游戏保活信号失败（可忽略）：{a}': 'Gửi tín hiệu giữ kết nối cho game đám mây WebKit thất bại (có thể bỏ qua): {a}',
    '已发送 WebKit 云游戏控制通道保活信号（via={a}）': 'Đã gửi tín hiệu giữ kết nối cho game đám mây WebKit (via={a})',
    'WebKit 云游戏控制通道保活返回异常（可忽略）：{a}': 'Tín hiệu giữ kết nối game đám mây WebKit trả về bất thường (có thể bỏ qua): {a}',
    '异步获取星铁 UID 并写入自动战斗配置失败，回退本地写入：{a}': 'Lấy UID Star Rail và ghi cấu hình tự động chiến đấu thất bại, chuyển sang ghi cục bộ: {a}',
    'OpenVINO 已切换至 ONNXRuntime(CPU)。切换前：{a}；切换后：{b}': 'OpenVINO đã chuyển sang ONNXRuntime(CPU). Trước khi chuyển: {a}; sau khi chuyển: {b}',
    '无法读取可用物理内存：{a}': 'Không đọc được dung lượng RAM còn trống: {a}',
    'OCR 初始化': 'khởi tạo OCR',
    'OCR DML 预热': 'khởi động nóng OCR DML',
    '可用内存低于 1 GiB，跳过 OpenVINO，直接使用 ONNXRuntime(CPU)': 'RAM trống dưới 1 GiB, bỏ qua OpenVINO, dùng thẳng ONNXRuntime(CPU)',
    '检测到深渊暂停或结算返回按钮，已尝试退出当前挑战': 'Phát hiện nút tạm dừng hoặc quay lại sau tổng kết, đã thử thoát lượt khiêu chiến hiện tại',
    '已选择预设编队：{a}': 'Đã chọn đội hình đặt sẵn: {a}',
    '预设编队名称为空': 'Tên đội hình đặt sẵn đang trống',
    '未找到「预设编队」标签页': 'Không tìm thấy thẻ "预设编队" (Đội hình đặt sẵn)',
    '未找到预设编队「{a}」': 'Không tìm thấy đội hình đặt sẵn "{a}"',
    '检测到仍停留在准备战斗界面，切换 {a} 号位补近身开怪（第 {b}/8 次）': 'Vẫn ở màn hình chuẩn bị chiến đấu, đổi sang vị trí {a} để áp sát mở trận (lần {b}/8)',
    '检测到入战前首领/提示弹窗，已关闭并重新开怪': 'Phát hiện cửa sổ boss/nhắc nhở trước khi vào trận, đã đóng và mở trận lại',
    '开怪前切换游戏窗口失败（继续尝试）：{a}': 'Chuyển sang cửa sổ game trước khi mở trận thất bại (vẫn thử tiếp): {a}',
    '战斗循环中检测到仍停留在准备战斗界面，切换 {a} 号位补近身开怪（{b}/3）': 'Trong lúc chờ trận vẫn ở màn hình chuẩn bị chiến đấu, đổi sang vị trí {a} để áp sát mở trận ({b}/3)',
    '编队 {a} 原始识别：name={b}, members={c}, top={d}, bottom={e}': 'Đội hình {a} nhận diện thô: name={b}, members={c}, top={d}, bottom={e}',
    '当前账号在多账号模式下使用「共享方案」，已跳过自动同步预设编队以免覆盖其他账号配置；如需按账号自动同步，请在「账号」页将该账号切换为「独立方案」': 'Tài khoản này đang dùng cấu hình chung trong chế độ nhiều tài khoản, đã bỏ qua tự đồng bộ đội hình để không ghi đè cấu hình tài khoản khác; muốn đồng bộ riêng từng tài khoản, hãy đổi tài khoản này sang cấu hình riêng ở trang Tài khoản',
    '同步游戏内预设编队': 'Đồng bộ đội hình đặt sẵn trong game',
    '已同步 {a} 个游戏内预设编队：{b}': 'Đã đồng bộ {a} đội hình đặt sẵn trong game: {b}',
    '未在编队界面识别到预设编队页签': 'Không nhận ra thẻ đội hình đặt sẵn trong màn hình đội hình',
    '未回到 01 号编队页签': 'chưa về được thẻ đội hình 01',
    '编队页翻页达到次数上限，可能存在未扫描编队': 'đã lật trang đội hình hết số lần, có thể còn đội chưa quét',
    '扫描结束时未能确认停留在编队界面': 'quét xong không xác nhận được còn ở màn hình đội hình',
    '扫描达到时间上限': 'đã hết thời gian quét',
    '向左拖动编队页签未稳定': 'thẻ đội hình chưa ổn định sau khi kéo sang trái',
    '向左拖动后未识别到编队页签': 'không nhận ra thẻ đội hình sau khi kéo sang trái',
    '向右拖动编队页签未稳定': 'thẻ đội hình chưa ổn định sau khi kéo sang phải',
    '翻页后未识别到编队页签': 'không nhận ra thẻ đội hình sau khi lật trang',
    '部分编队未完成扫描': 'một số đội hình chưa quét xong',
    '未识别到任何非空的游戏内预设编队，保留原配置不变': 'Không nhận ra đội hình đặt sẵn nào có thành viên trong game, giữ nguyên cấu hình cũ',
    '扫描结果均未通过成员唯一性校验，保留原配置不变': 'Kết quả quét đều có thành viên trùng, giữ nguyên cấu hình cũ',
    '游戏内预设编队扫描不完整（{a}），已保留原有未扫描编队并仅更新已确认的 {b} 个编队': 'Quét đội hình trong game chưa đầy đủ ({a}), giữ các đội cũ chưa quét và chỉ cập nhật {b} đội đã xác nhận',
    '同步结果未通过预设编队库校验（{a}），保留原配置不变': 'Kết quả đồng bộ không hợp lệ với kho đội hình ({a}), giữ nguyên cấu hình cũ',
    '同步游戏内预设编队失败：{a}': 'Đồng bộ đội hình trong game thất bại: {a}',
    '扫描游戏内预设编队达到时间上限，保留已识别结果': 'Quét đội hình trong game đã hết thời gian, giữ kết quả đã nhận diện',
    '预设编队「{a}」包含重复角色 {b}，已跳过以免写入非法配置': 'Đội hình "{a}" có nhân vật trùng {b}, đã bỏ qua để tránh ghi cấu hình sai',
    '编队「{a}」存在重复角色': 'đội hình "{a}" có nhân vật trùng',
    '进入游戏后自动同步预设编队失败，已跳过并继续主流程：{a}': 'Tự đồng bộ đội hình sau khi vào game thất bại, đã bỏ qua và chạy tiếp: {a}',
    '编队 {a} 为空，已忽略': 'Đội hình {a} trống, đã bỏ qua',
    '编队名称「{a}」归一化后重名': 'tên đội hình "{a}" bị trùng sau khi chuẩn hóa',
    '未能选中编队页签 {a}，跳过该页签': 'Không chọn được thẻ đội hình {a}, bỏ qua thẻ này',
    '未能选中编队页签 {a}': 'không chọn được thẻ đội hình {a}',
    '读取编队页签 {a} 失败，已跳过：{b}': 'Đọc thẻ đội hình {a} thất bại, đã bỏ qua: {b}',
    '读取编队页签 {a} 失败': 'đọc thẻ đội hình {a} thất bại',
    '编队 {a} 识别到成员 {b}，但未识别到编队名称，已跳过以免误改原队名': 'Đội hình {a} nhận ra thành viên {b} nhưng không đọc được tên đội, đã bỏ qua để tránh đổi nhầm tên cũ',
    '未识别到编队页签 {a} 的编队名称': 'không đọc được tên đội hình ở thẻ {a}',
    '编队 {a}（「{b}」）识别到重复角色 {c}，已跳过以免写入非法预设': 'Đội hình {a} ("{b}") có nhân vật trùng {c}, đã bỏ qua để tránh ghi sai',
    '编队页签 {a} 识别到重复角色': 'thẻ đội hình {a} có nhân vật trùng',
    '已识别编队 {a}：「{b}」-> {c}': 'Đã nhận diện đội hình {a}: "{b}" -> {c}',
    '编队 {a} 的名称「{b}」与编队 {c} 归一化后重名，本次将按不完整扫描处理并保留无法明确匹配的旧编队': 'Tên "{b}" của đội hình {a} trùng với đội hình {c} sau khi chuẩn hóa, lần này coi như quét chưa đầy đủ và giữ các đội cũ không khớp rõ ràng',
    '编队页签 {a} 与 {b} 名称归一化后重名': 'tên thẻ đội hình {a} và {b} bị trùng sau khi chuẩn hóa',
    '{a}队伍{b}不是有效的预设编队配置': '{a}: đội {b} không phải cấu hình đội hình đặt sẵn hợp lệ',
    '{a}队伍{b}未选择预设编队': '{a}: đội {b} chưa chọn đội hình đặt sẵn',
    '{a}队伍{b}指定的预设编队「{c}」不存在': '{a}: đội hình "{c}" chỉ định cho đội {b} không tồn tại',
    '混沌回忆队伍{a}：{b}': 'Hồi Ức Hỗn Độn đội {a}: {b}',
    '虚构叙事队伍{a}：{b}': 'Kể Chuyện Hư Cấu đội {a}: {b}',
    '末日幻影队伍{a}：{b}': 'Ảo Ảnh Tận Thế đội {a}: {b}',
    '{a} 内存分配失败，资源快照：{b}': 'Không xin được bộ nhớ khi {a}, trạng thái tài nguyên: {b}',
    '{a} 可用内存偏低，资源快照：{b}': 'RAM còn trống ít khi {a}, trạng thái tài nguyên: {b}',
    '{a}不能重复使用同一预设编队「{b}」': '{a} không được dùng trùng đội hình "{b}"',
    '{a}预设编队不能重复使用角色：{b}': 'Các đội hình của {a} không được trùng nhân vật: {b}',
    '开始补全 {a} 个未完整读取的角色': 'Bắt đầu đọc bù {a} nhân vật chưa đọc đủ',
    '[补全] {a}（{b}/{c}）警告 {d} -> {e}': '[Đọc bù] {a} ({b}/{c}) cảnh báo {d} -> {e}',
    '[补全] {a} 补跑结果丢失已确认数据（警告 {b} -> {c}），保留上次结果': '[Đọc bù] {a}: kết quả đọc lại bị mất dữ liệu đã xác nhận (cảnh báo {b} -> {c}), giữ kết quả lần trước',
    '[补全] {a} 警告未减少（{b} -> {c}），保留上次结果': '[Đọc bù] {a}: cảnh báo không giảm ({b} -> {c}), giữ kết quả lần trước',
    '已使用过同类型兑换码': 'Đã dùng mã đổi quà cùng loại',
    '候选光锥格未检测到白色选中框，可能点击未生效，跳过该候选': 'Ô Nón Ánh Sáng không có khung trắng chọn, có thể bấm chưa được, bỏ qua ô này',
    '右侧详情区标题颜色未确认为 3星蓝色，跳过该候选': 'Màu tiêu đề bên phải không phải xanh 3 sao, bỏ qua ô này',
    '3星光锥叠加后返回主界面失败: {a}': 'Về màn hình chính sau khi cộng dồn Nón Ánh Sáng 3 sao thất bại: {a}',
    '已确认稀有度升序并进入 4/5 星光锥区域且无更多可叠加的 3 星光锥，结束扫描': 'Đã tới vùng Nón Ánh Sáng 4/5 sao và không còn Nón Ánh Sáng 3 sao để cộng dồn, kết thúc quét',
    '本光锥未出现叠加结果，继续查找同屏其他光锥': 'Nón Ánh Sáng này không ra kết quả cộng dồn, tìm tiếp cái khác trên màn hình',
    '连续多次未发现可叠加的3星光锥，结束扫描': 'Nhiều lần liên tiếp không thấy Nón Ánh Sáng 3 sao để cộng dồn, kết thúc quét',
    '跳过非3星光锥': 'Bỏ qua Nón Ánh Sáng không phải 3 sao',
    '三星光锥叠影结果未确认，停止继续操作': 'Chưa xác nhận được kết quả cộng dồn Nón Ánh Sáng 3 sao, dừng thao tác',
    '列表已到底部且无更多可叠加的3星光锥，结束扫描': 'Đã tới cuối danh sách và không còn Nón Ánh Sáng 3 sao để cộng dồn, kết thúc quét',
    'relic_bag_cleanup_smart_discard_enable 配置值无效（{a}），仅接受布尔值 true/false，已保持关闭': 'Giá trị relic_bag_cleanup_smart_discard_enable không hợp lệ ({a}), chỉ nhận true/false, giữ ở trạng thái tắt',
    '未出现满包确认弹窗，当前处于已知队伍页或主界面，直接进入遗器清理': 'Không hiện cửa sổ báo đầy túi, đang ở trang đội hoặc màn hình chính, vào thẳng dọn Di Vật',
    '未点到满包确认按钮，且无法确认处于已知队伍页或主界面，放弃自动清理': 'Không bấm được nút xác nhận đầy túi và không rõ đang ở màn hình nào, bỏ tự dọn',
    '满包智能弃置清理失败：{a}': 'Dọn túi đầy bằng hủy thông minh thất bại: {a}',
    '已确认处于主界面，降级为仅清理低星遗器': 'Đã xác nhận ở màn hình chính, chuyển sang chỉ dọn Di Vật ít sao',
    '智能弃置失败后未确认处于主界面，停止降级为低星清理': 'Hủy thông minh thất bại và chưa xác nhận về màn hình chính, không chuyển sang dọn Di Vật ít sao',
    '智能弃置：沿用弹窗当前已勾选的筛选条件': 'Hủy thông minh: dùng điều kiện lọc đang chọn trong cửa sổ',
    '连续多批仍有待分解遗器，停止清理': 'Đã phân giải nhiều đợt mà vẫn còn Di Vật chờ, dừng dọn',
    '满包部分清理后未确认处于主界面，放弃恢复副本': 'Dọn được một phần nhưng chưa xác nhận về màn hình chính, không quay lại phó bản',
    '未找到五星分解产物选项：{a}': 'Không tìm thấy tùy chọn vật phẩm nhận khi phân giải Di Vật 5 sao: {a}',
    '点击五星分解产物后无法确认已选中：{a}': 'Đã bấm vật phẩm phân giải Di Vật 5 sao nhưng không xác nhận được đã chọn: {a}',
    '满包清理后续阶段未完成（{a}），已确认释放 {b} 件遗器空间，尝试返回主界面继续副本': 'Bước sau của dọn túi chưa xong ({a}), đã giải phóng chỗ cho {b} Di Vật, thử về màn hình chính để tiếp tục phó bản',
    '第 {a} 批分解了 {b} 件低星遗器': 'Đợt {a} đã phân giải {b} Di Vật ít sao',
    '没有找到可分解的遗器，未腾出背包空间': 'Không có Di Vật nào phân giải được, túi vẫn chưa có chỗ trống',
    '最高品质（{a}）': 'phẩm chất cao nhất ({a})',
    '差分宇宙单行 OCR 识别失败，本帧按未识别处理：{a}': 'OCR một dòng của Vũ Trụ Sai Phân thất bại, khung hình này coi như không nhận diện được: {a}',
    '攻略收藏数 {a}，选择第 {b} 条': 'Số lượt lưu hướng dẫn {a}, chọn hướng dẫn thứ {b}',
    '未识别到攻略推荐页，跳过自动应用': 'Không nhận ra trang hướng dẫn đề xuất, bỏ qua tự áp dụng',
    '前四条攻略的收藏数未能全部识别，跳过自动应用：{a}': 'Không đọc được hết số lượt lưu của bốn hướng dẫn đầu, bỏ qua tự áp dụng: {a}',
    '未能点击对应攻略的“快速应用”，跳过更换编队': 'Không bấm được "快速应用" (Áp dụng nhanh) của hướng dẫn, bỏ qua đổi đội hình',
    '未识别到更换编队弹窗，跳过编队选择': 'Không nhận ra cửa sổ đổi đội hình, bỏ qua chọn đội hình',
    '已点击“{a}”，等待退出编队选择': 'Đã bấm "{a}", chờ thoát màn hình chọn đội hình',
    '未能点击“{a}”，尝试返回选择方程界面': 'Không bấm được "{a}", thử quay lại màn hình chọn phương trình',
    '未能打开局内攻略，保留当前编队': 'Không mở được hướng dẫn trong ván, giữ đội hình hiện tại',
    '未能返回选择方程界面，停止本次差分宇宙，避免误点': 'Không quay lại được màn hình chọn phương trình, dừng Vũ Trụ Sai Phân lần này để tránh bấm nhầm',
    '{a}识别结果：{b}': 'Kết quả nhận diện {a}: {b}',
    '{a}：按{b}选择第 {c} 张': '{a}: theo {b}, chọn thẻ thứ {c}',
    '选择方程': 'Chọn phương trình',
    '选择祝福': 'Chọn chúc phúc',
    '选择奇物': 'Chọn kỳ vật',
    '未能再次确认“{a}”界面，等待重新识别': 'Không xác nhận lại được màn hình "{a}", chờ nhận diện lại',
    '{a}界面已变化，跳过点击并等待重新识别': 'Màn hình {a} đã đổi, bỏ qua bấm và chờ nhận diện lại',
    '{a}画面已过期或卡片点击失败，等待重新识别': '{a}: hình ảnh đã cũ hoặc bấm thẻ thất bại, chờ nhận diện lại',
    '{a}未能点击确认，等待重新识别': '{a}: không bấm được xác nhận, chờ nhận diện lại',
    '检测到「混沌涟漪」剧情关卡，该剧情尚未适配，任务已停止。请自行完成剧情关卡及后续对话，再重新运行不可知域任务': 'Phát hiện ải cốt truyện "Chaos Ripple" (混沌涟漪), chưa hỗ trợ đoạn này nên nhiệm vụ đã dừng. Hãy tự hoàn thành ải và phần hội thoại sau đó rồi chạy lại Vùng Không Biết',
    '在不可知域主界面未检测到「{a}」（该关卡尚未解锁），前置剧情关卡（{b}）尚未适配，无法自动进入。请先在游戏内手动通关前置剧情关卡解锁「{c}」后再运行不可知域任务': 'Không thấy "{a}" ở màn hình chính Vùng Không Biết (ải chưa mở khóa), các ải cốt truyện trước đó ({b}) chưa được hỗ trợ nên không tự vào được. Hãy tự vượt các ải đó trong game để mở khóa "{c}" rồi chạy lại',
    '在不可知域主界面未检测到「{a}」（该关卡尚未解锁），前置剧情关卡（{b}）尚未适配，无法自动进入或继续。主界面存在「进行中」的剧情关卡进度，请先在游戏内手动点击该关卡继续并通关前置剧情关卡，解锁「{c}」后再运行': 'Không thấy "{a}" ở màn hình chính Vùng Không Biết (ải chưa mở khóa), các ải cốt truyện trước đó ({b}) chưa được hỗ trợ nên không tự vào hay tiếp tục được. Đang có ải cốt truyện đánh dở, hãy tự bấm vào ải đó trong game để đánh tiếp và vượt hết, mở khóa "{c}" rồi chạy lại',
    '暂离后回到不可知域主界面，未检测到「{a}」（该关卡尚未解锁），{b}，无法自动继续前置剧情关卡（{c}）的进度。请先在游戏内手动点击主界面「进行中」关卡的「继续进度」完成当前对局，并手动通关前置剧情关卡解锁「{d}」后再运行': 'Tạm rời rồi về màn hình chính Vùng Không Biết, không thấy "{a}" (ải chưa mở khóa), {b}, không tự tiếp tục được các ải cốt truyện trước đó ({c}). Hãy tự bấm "继续进度" (Tiếp tục tiến độ) ở ải đang dở trong game để đánh xong ván này, rồi vượt các ải cốt truyện để mở khóa "{d}" và chạy lại',
    '编队完成：作战 {a}，战术 {b}': 'Xếp đội xong: tác chiến {a}, chiến thuật {b}',
    '进入战斗（{a}），识别卡槽：': 'Vào trận ({a}), nhận diện ô thẻ:',
    '关闭弹窗：{a}': 'Đóng cửa sổ: {a}',
    '翻页教学弹窗：{a}': 'Lật trang cửa sổ hướng dẫn: {a}',
    '关闭新邦布回归横幅': 'Đóng băng thông báo Bangboo mới',
    '引导点击开启二倍速': 'Theo hướng dẫn, bấm bật tốc độ x2',
    '引导放置 4 星邦布 -> ({a},{b})': 'Theo hướng dẫn, đặt Bangboo 4 sao -> ({a},{b})',
    '处理查看引导：{a}': 'Xử lý hướng dẫn xem: {a}',
    '执行双圆环引导拖拽 ({a},{b}) -> ({c},{d})': 'Kéo theo hướng dẫn hai vòng tròn ({a},{b}) -> ({c},{d})',
    '反向执行双圆环引导拖拽 ({a},{b}) -> ({c},{d})': 'Kéo ngược theo hướng dẫn hai vòng tròn ({a},{b}) -> ({c},{d})',
    '执行双框引导拖拽 ({a},{b}) -> ({c},{d})': 'Kéo theo hướng dẫn hai khung ({a},{b}) -> ({c},{d})',
    '点击局内角色气泡：{a}': 'Bấm bong bóng nhân vật trong ván: {a}',
    '点击引导气泡：{a}': 'Bấm bong bóng hướng dẫn: {a}',
    '触发 Boss 终结技：拖动战术卡 {a} -> ({b},{c})': 'Kích hoạt tuyệt kỹ lên boss: kéo thẻ chiến thuật {a} -> ({b},{c})',
    '接管放置待放 4 星邦布 -> {a}': 'Đặt tiếp Bangboo 4 sao đang chờ -> {a}',
    '放置 4 星召唤邦布 -> (2,2)': 'Đặt Bangboo 4 sao vừa triệu hồi -> (2,2)',
    '4 星合体未弹出金卡 ({a},{b})->({c},{d})': 'Ghép 4 sao nhưng không ra thẻ vàng ({a},{b})->({c},{d})',
    '无尽模式：选择「放弃并结算」': 'Vô tận: chọn "放弃并结算" (Bỏ và tổng kết)',
    '点击底部引导高亮 ({a},{b})': 'Bấm vùng sáng hướng dẫn phía dưới ({a},{b})',
    '引导拖放作战卡 slot{a} -> ({b},{c})': 'Theo hướng dẫn, kéo thẻ tác chiến slot{a} -> ({b},{c})',
    '引导拖放战术卡 {a} -> ({b},{c})': 'Theo hướng dẫn, kéo thẻ chiến thuật {a} -> ({b},{c})',
    '放置 4 星召唤邦布 -> {a}（本局累计 {b} 次）': 'Đặt Bangboo 4 sao vừa triệu hồi -> {a} (ván này đã {b} lần)',
    '召唤 4 星邦布成功（本局累计 {a} 次）': 'Triệu hồi Bangboo 4 sao thành công (ván này đã {a} lần)',
    '合成 3 星 slot{a}: ({b},1)->({c},{d})': 'Ghép 3 sao slot{a}: ({b},1)->({c},{d})',
    '合成 3 星未生效 slot{a}: ({b},1)->({c},{d}) dst_s={e}': 'Ghép 3 sao không có hiệu lực slot{a}: ({b},1)->({c},{d}) dst_s={e}',
    '引导拖放点名邦布 {a}(slot{b}) -> ({c},{d})': 'Theo hướng dẫn, kéo Bangboo được chỉ định {a}(slot{b}) -> ({c},{d})',
    '剧情过场结束，无缝接回战斗（同步棋盘状态）': 'Hết đoạn phim cốt truyện, quay lại trận (đồng bộ bàn cờ)',
    '清理遗留中转合 3 星 slot{a}: ({b},1)->({c},{d})': 'Dọn thẻ còn sót để ghép 3 sao slot{a}: ({b},1)->({c},{d})',
    '未能进入「二相乐园游梦记」活动界面，请确认已解锁「深潜探索」中的「二维市区」并停在大世界或活动内': 'Không vào được sự kiện Planarcadia Reverie, hãy chắc chắn đã mở khóa "二维市区" (Khu Phố 2D) trong "深潜探索" (Lặn Sâu Thám Hiểm) và đang đứng ở thế giới lớn hoặc trong sự kiện',
    '主线 10 关已完成，尾声任务「『嗯呢』乐园交响·回旋」（应邀找到艾莲）需要在「二相乐园-二维市」手动跑图。请手动走完这段剧情对话后，再次运行本任务即可自动完成无尽模式、趣闻、帖子和领奖。': 'Đã xong 10 ải cốt truyện, nhiệm vụ đoạn kết "『嗯呢』乐园交响·回旋" (tìm Ellen) phải tự chạy bản đồ ở "二相乐园-二维市" (Planarcadia - Thành Phố 2D). Hãy tự đi hết đoạn cốt truyện này, rồi chạy lại nhiệm vụ để tự làm nốt vô tận, chuyện vặt, bài đăng và nhận thưởng.',
    '确认无尽模式放弃并结算': 'Xác nhận bỏ và tổng kết chế độ vô tận',
    '与神秘的电脑交互进入活动主界面': 'Tương tác với máy tính bí ẩn để vào màn hình chính sự kiện',
    '点击「『嗯呢』乐园交响！」进入活动': 'Bấm "『嗯呢』乐园交响！" để vào sự kiện',
    '按 Esc 打开手机菜单进入旅情事记': 'Nhấn Esc mở menu điện thoại để vào "旅情事记" (Nhật ký hành trình)',
    '点击电脑对话选项「开始深潜！」': 'Bấm lựa chọn "开始深潜！" (Bắt đầu lặn sâu!) trên máy tính',
    '翻页活动图文教学弹窗': 'Lật trang cửa sổ hướng dẫn của sự kiện',
    '在手机菜单点击「短信」': 'Bấm "短信" (Tin nhắn) trong menu điện thoại',
    '打开艾莲短信': 'Mở tin nhắn của Ellen',
    '按 Esc 打开手机菜单查看艾莲短信': 'Nhấn Esc mở menu điện thoại để xem tin nhắn của Ellen',
    '回复艾莲短信：{a}': 'Trả lời tin nhắn của Ellen: {a}',
    '关闭已结束的艾莲短信弹窗': 'Đóng cửa sổ tin nhắn đã xong của Ellen',
    '地图点击「{a}」前往秘密基地': 'Bấm "{a}" trên bản đồ để tới căn cứ bí mật',
    '任务页点击「前往」': 'Bấm "前往" (Đi tới) ở trang nhiệm vụ',
    '在手机菜单点击「旅情事记」': 'Bấm "旅情事记" (Nhật ký hành trình) trong menu điện thoại',
    '在活动札记选中「二相乐园游梦记」': 'Chọn Planarcadia Reverie trong trang ghi chép sự kiện',
    '检测到艾莲短信（未开启跳过剧情），等待查看并关闭后自动继续...': 'Có tin nhắn của Ellen (chưa bật bỏ qua cốt truyện), chờ bạn xem và đóng rồi tự tiếp tục...',
    '未能回到活动主界面': 'Không về được màn hình chính sự kiện',
    '当前限时奖励进度 {a}/{b}：剧情={c}，无尽3波={d}，4星还缺 {e}，帖子还缺 {f}，基地趣闻还缺 {g}': 'Tiến độ thưởng giới hạn {a}/{b}: cốt truyện={c}, vô tận 3 đợt={d}, còn thiếu 4 sao {e}, bài đăng {f}, chuyện vặt {g}',
    '打开狸狸情报网关键剧情帖': 'Mở bài đăng cốt truyện chính trên 狸狸情报网',
    '奖励领取完成，本次共领取 {a} 项': 'Nhận thưởng xong, lần này nhận {a} mục',
    '未能打开「限时奖励」界面': 'Không mở được màn hình "限时奖励" (Phần thưởng giới hạn)',
    '退出并重进秘密基地电脑刷新角色（第 {a} 次）': 'Thoát rồi vào lại máy tính ở căn cứ bí mật để làm mới nhân vật (lần {a})',
    '进入剧情区域「{a}」': 'Vào khu vực cốt truyện "{a}"',
    '进入无尽模式「二维市区」（第 {a} 轮，目标：第3波={b}，4星还需 {c}）': 'Vào vô tận "二维市区" (Khu Phố 2D) (lượt {a}, mục tiêu: đợt 3={b}, còn cần 4 sao {c})',
    '领取最终限时奖励「名誉传奇绳匠」': 'Nhận phần thưởng giới hạn cuối cùng "名誉传奇绳匠"',
    '已阅读狸狸情报网帖子（本次第 {a} 篇）': 'Đã đọc bài đăng trên 狸狸情报网 (bài thứ {a} lần này)',
    '点击主界面基地趣闻气泡 ({a},{b})': 'Bấm bong bóng chuyện vặt ở màn hình chính ({a},{b})',
    '已完成 1 则基地趣闻（本次累计 {a}/{b}）': 'Đã xem xong 1 chuyện vặt (lần này {a}/{b})',
    '剧情模式三大区域已全部通关': 'Đã vượt hết ba khu vực của chế độ cốt truyện',
    '「{a}」内未找到「开始深潜」（可能已全通），返回深潜探索重新检查': 'Không thấy "开始深潜" (Bắt đầu lặn sâu) trong "{a}" (có thể đã vượt hết), quay lại kiểm tra',
    '剧情战斗结束：{a}（耗时 {b}s，4星召唤 {c} 次）': 'Trận cốt truyện kết thúc: {a} (mất {b}s, triệu hồi 4 sao {c} lần)',
    '无尽模式：开始第 {a} 波': 'Vô tận: bắt đầu đợt {a}',
    '无尽第 {a} 波结束：{b}，本波召唤 4 星 {c} 次（累计 {d}）': 'Vô tận đợt {a} kết thúc: {b}, đợt này triệu hồi 4 sao {c} lần (tổng {d})',
    '领取限时奖励（{a}）': 'Nhận phần thưởng giới hạn ({a})',
    '领取危机悬赏奖励': 'Nhận phần thưởng truy nã khủng hoảng',
    '二相乐园游梦记运行超过设定时限': 'Planarcadia Reverie chạy quá thời gian đã đặt',
    '「二相乐园游梦记」限时奖励与危机悬赏已全部完成并领取！': 'Đã hoàn thành và nhận hết phần thưởng giới hạn, truy nã khủng hoảng của Planarcadia Reverie!',
    '仍有未自动清完的限时项，请检查活动内「限时奖励」进度': 'Vẫn còn mục giới hạn chưa tự làm xong, hãy xem tiến độ "限时奖励" (Phần thưởng giới hạn) trong sự kiện',
    '挑战失败，自动点击重新挑战（第 {a} 次重试）': 'Khiêu chiến thất bại, tự bấm khiêu chiến lại (thử lại lần {a})',
    '剧情关卡连续挑战失败超过 4 次，已停止': 'Ải cốt truyện thất bại liên tiếp quá 4 lần, đã dừng',
    '无尽模式已击退第 {a} 波且 4 星召唤达标，执行结算退出': 'Vô tận đã qua đợt {a} và đủ số lần triệu hồi 4 sao, tổng kết rồi thoát',
    '点击主界面强制引导气泡 ({a},{b})': 'Bấm bong bóng hướng dẫn bắt buộc ở màn hình chính ({a},{b})',
    '点击主界面青色引导框 ({a},{b})': 'Bấm khung hướng dẫn màu xanh ở màn hình chính ({a},{b})',
    '二相乐园游梦记目前支持本地和云游戏的电脑界面': 'Planarcadia Reverie hiện hỗ trợ giao diện PC của game cài trên máy và game đám mây',
    '本地游戏仅支持 Windows，其他平台请使用云游戏': 'Game cài trên máy chỉ hỗ trợ Windows, nền tảng khác hãy dùng game đám mây',
    '无法截取游戏画面，请确认游戏窗口或云游戏会话可用': 'Không chụp được hình ảnh game, hãy kiểm tra cửa sổ game hoặc phiên game đám mây',
    '无法连接正在运行的云游戏，请先进入云游戏后重新运行': 'Không kết nối được game đám mây đang chạy, hãy vào game đám mây trước rồi chạy lại',
    '确认跳过剧情': 'Xác nhận bỏ qua cốt truyện',
    '云游戏尚未连接，请先进入云游戏': 'Game đám mây chưa kết nối, hãy vào game đám mây trước',
    '没有找到星穹铁道窗口，请打开游戏': 'Không tìm thấy cửa sổ Star Rail, hãy mở game',
    '点击剧情跳过按钮': 'Bấm nút bỏ qua cốt truyện',
    '检测到剧情画面（未开启跳过剧情），等待剧情结束后自动继续...': 'Đang có cốt truyện (chưa bật bỏ qua), chờ hết cốt truyện rồi tự tiếp tục...',
    '云游戏截图暂时不可用：{a}': 'Tạm chưa chụp được hình game đám mây: {a}',
    '日志容量检查失败': 'Kiểm tra dung lượng log thất bại',
    '请关闭占用内存较多的程序后重试。': 'Hãy đóng các chương trình tốn nhiều RAM rồi thử lại.',
    '游戏进程已退出，游戏窗口已关闭': 'Tiến trình game đã thoát, cửa sổ game đã đóng',
    '任务执行': 'chạy nhiệm vụ',
    '任务执行时申请内存失败，当前任务已停止。{a}': 'Không xin được bộ nhớ khi chạy nhiệm vụ, nhiệm vụ hiện tại đã dừng. {a}',
    '助手 RSS {a}，系统可用 {b}': 'Trợ lý dùng {a}, hệ thống còn {b}',
    '请关闭占用内存较多的程序，检查系统盘剩余空间后重试。': 'Hãy đóng các chương trình tốn nhiều RAM, kiểm tra dung lượng trống của ổ hệ thống rồi thử lại.',
    '{a}。退出前，{b}曾申请内存失败。{c}': '{a}. Trước khi thoát, bước {b} từng không xin được bộ nhớ. {c}',
    '{a}（此前不久，{b}曾申请内存失败，可能与此有关。{c}）': '{a} (ngay trước đó, bước {b} không xin được bộ nhớ, có thể liên quan. {c})',
    '无法保存节日限定外观：{a}': 'Không lưu được giao diện ngày lễ: {a}',
    '备战选人卡片未完全加载（仅识别到 {a} 张：{b}），暂不勾选与开战': 'Thẻ chọn đội chưa tải hết (mới nhận diện {a} thẻ: {b}), tạm chưa chọn và chưa vào trận',
    '备战选人目标不足 4 张（{a}），暂不点击开始战斗': 'Chưa đủ 4 thẻ cần chọn ({a}), tạm chưa bấm bắt đầu trận',
    '触发 Boss 终结技（第 {a} 次）：拖动战术卡 {b} -> ({c},{d})': 'Kích hoạt tuyệt kỹ lên boss (lần {a}): kéo thẻ chiến thuật {b} -> ({c},{d})',
    '战局摘要[{a}] 耗时={b}s 4星={c} 出兵=[{d}] 战术=[{e}] 泳圈拒放={f} 棋盘=[{g}]': 'Tóm tắt trận[{a}] thời gian={b}s 4 sao={c} ra quân=[{d}] chiến thuật=[{e}] từ chối đặt phao={f} bàn cờ=[{g}]',
    '未能自动完成活动前置任务「『嗯呢』乐园交响·序奏」，请先在游戏内手动完成前置任务「『嗯呢』乐园交响·序奏」并解锁「深潜探索-二维市区」后，再重新运行本任务。': 'Không tự hoàn thành được nhiệm vụ mở đầu "『嗯呢』乐园交响·序奏", hãy tự làm xong nhiệm vụ này trong game và mở khóa "深潜探索-二维市区" (Khu Phố 2D) rồi chạy lại.',
    '未能自动完成活动前置任务「『嗯呢』乐园交响·序奏」（{a}），请先在游戏内手动完成前置任务「『嗯呢』乐园交响·序奏」并解锁「深潜探索-二维市区」后，再重新运行本任务。': 'Không tự hoàn thành được nhiệm vụ mở đầu "『嗯呢』乐园交响·序奏" ({a}), hãy tự làm xong nhiệm vụ này trong game và mở khóa "深潜探索-二维市区" (Khu Phố 2D) rồi chạy lại.',
    '未能自动完成三月七短信对话': 'không tự trả lời xong tin nhắn của March 7th',
    '未能自动交互异容所「奇怪的电视」': 'không tự tương tác được với chiếc TV lạ ở 异容所',
    '未能自动交互异容所「神秘的电脑」': 'không tự tương tác được với máy tính bí ẩn ở 异容所',
    '直行过桥未能触发序奏剧情': 'đi thẳng qua cầu nhưng không kích hoạt được cốt truyện mở đầu',
    '未能完成天桥界域定锚校准传送': 'không dịch chuyển được tới Neo Không Gian ở cầu vượt',
    '与异容所「{a}」交互': 'Tương tác với "{a}" ở 异容所',
    '笔直过桥前往三月七拍照点（第 {a}/{b} 段）': 'Đi thẳng qua cầu tới điểm chụp ảnh của March 7th (đoạn {a}/{b})',
    '在异容所向「{a}」直行（第 {b}/{c} 步）': 'Đi thẳng tới "{a}" ở 异容所 (bước {b}/{c})',
    '过桥成功，已脱离大世界进入序奏剧情': 'Qua cầu thành công, đã vào cốt truyện mở đầu',
    '首次直行过桥未触发剧情，重新执行一次地图校准传送重试': 'Lần đầu qua cầu không kích hoạt cốt truyện, dịch chuyển lại một lần để thử lại',
    '在短信联系人列表点击「艾莲」': 'Bấm Ellen trong danh sách tin nhắn',
    '按 V 打开艾莲短信': 'Nhấn V mở tin nhắn của Ellen',
    '艾莲短信已结束，关闭短信弹窗并等待横幅淡出': 'Tin nhắn của Ellen đã xong, đóng cửa sổ và chờ thông báo biến mất',
    '在短信联系人列表点击「三月七」': 'Bấm March 7th trong danh sách tin nhắn',
    '按 V 打开三月七短信': 'Nhấn V mở tin nhắn của March 7th',
    '三月七短信已结束，关闭短信弹窗并等待横幅淡出': 'Tin nhắn của March 7th đã xong, đóng cửa sổ và chờ thông báo biến mất',
    '关闭已结束的三月七短信弹窗并等待横幅淡出': 'Đóng cửa sổ tin nhắn đã xong của March 7th và chờ thông báo biến mất',
    '处于「为三月七拍照留念」，按 Esc 走地图校准传送至天桥界域定锚': 'Đang ở nhiệm vụ chụp ảnh cho March 7th, nhấn Esc mở bản đồ để dịch chuyển tới Neo Không Gian ở cầu vượt',
    '确认地图传送弹窗': 'Xác nhận cửa sổ dịch chuyển trên bản đồ',
    '地图点击「{a}」': 'Bấm "{a}" trên bản đồ',
    '回退按 {a} 打开艾莲短信': 'Chuyển sang nhấn {a} để mở tin nhắn của Ellen',
    '回退按 {a} 打开三月七短信': 'Chuyển sang nhấn {a} để mở tin nhắn của March 7th',
    '检测到三月七短信（未开启跳过剧情），等待查看并关闭后自动继续...': 'Có tin nhắn của March 7th (chưa bật bỏ qua cốt truyện), chờ bạn xem và đóng rồi tự tiếp tục...',
    '按 Esc 打开手机菜单查看三月七短信': 'Nhấn Esc mở menu điện thoại để xem tin nhắn của March 7th',
    '回复三月七短信：{a}': 'Trả lời tin nhắn của March 7th: {a}',
    '剧情模式剩余区域（{a}）未能进入详情或未找到「开始深潜」，退出深潜探索继续后续步骤': 'Các khu vực cốt truyện còn lại ({a}) không vào được hoặc không thấy nút bắt đầu, thoát ra và làm tiếp các bước sau',
    '点击「{a}」后仍停留在深潜探索列表页（第 {b} 次），跳过该区域': 'Đã bấm "{a}" nhưng vẫn ở trang danh sách (lần {b}), bỏ qua khu vực này',
    '点击「{a}」后仍停留在深潜探索列表页（第 {b} 次），留在列表页重试': 'Đã bấm "{a}" nhưng vẫn ở trang danh sách (lần {b}), thử lại',
    '「{a}」详情页仍未找到「开始深潜」（第 {b} 次），返回深潜探索并跳过该区域': 'Vẫn không thấy nút bắt đầu trong "{a}" (lần {b}), quay lại và bỏ qua khu vực này',
    '「{a}」内未找到「开始深潜」（第 {b} 次），返回深潜探索重新检查': 'Không thấy nút bắt đầu trong "{a}" (lần {b}), quay lại kiểm tra',
    '点击屏幕中央推进主界面趣闻前置对话': 'Bấm giữa màn hình để qua đoạn hội thoại trước chuyện vặt',
    '点击序奏对话选项：{a}': 'Bấm lựa chọn hội thoại mở đầu: {a}',
    '保存公告已读状态失败：{a}': 'Lưu trạng thái đã đọc thông báo thất bại: {a}',
    '[公告 Mirror酱兜底] 获取失败：{a}': '[Thông báo, nguồn dự phòng MirrorChyan] Lấy thất bại: {a}',
    '检查公告失败：{a}': 'Kiểm tra thông báo thất bại: {a}',
    '[公告主源] {a} 获取失败：{b}': '[Thông báo, nguồn chính] Lấy {a} thất bại: {b}',
    '公告外链图片加载失败，仅显示正文：{a}': 'Tải ảnh của thông báo thất bại, chỉ hiện chữ: {a}',
    '主兑换码地址均不可用，尝试从 Mirror酱 更新日志隐藏注释获取兑换码': 'Các địa chỉ chính đều không lấy được mã đổi quà, thử lấy từ MirrorChyan',
    '[Mirror酱兑换码兜底] 获取失败: {a}': '[Mã đổi quà, nguồn dự phòng MirrorChyan] Lấy thất bại: {a}',
    'Mirror酱 更新日志中缺少有效的兑换码隐藏注释': 'MirrorChyan không có mã đổi quà hợp lệ',
    '安装包内置运行库损坏（zipfile.BadZipFile）：{a}': 'Thư viện chạy trong file cài đặt bị hỏng (zipfile.BadZipFile): {a}',
    '安装包内置运行库损坏：{a}': 'Thư viện chạy trong file cài đặt bị hỏng: {a}',
    '安装包运行库完整性诊断：{a}': 'Chẩn đoán tính toàn vẹn thư viện chạy của file cài đặt: {a}',
    '跳过安装包运行库完整性诊断：{a}': 'Bỏ qua chẩn đoán tính toàn vẹn thư viện chạy của file cài đặt: {a}',
    '转动镜头 ({a}, {b})，共 {c} 次': 'Xoay góc nhìn ({a}, {b}), tổng {c} lần',
    '游戏退出确认未能自动取消，任务已中断，请取消退出后重新运行': 'Không tự hủy được hộp xác nhận thoát game, nhiệm vụ đã dừng, hãy hủy thoát rồi chạy lại',
    'B 服隐私政策提示未能自动同意，任务已中断，请在设备屏幕上处理后重新运行': 'Không tự đồng ý được hộp chính sách quyền riêng tư của máy chủ Bilibili, nhiệm vụ đã dừng, hãy xử lý trên màn hình thiết bị rồi chạy lại',
    '游戏需要手动登录，请在 Android 实体屏或模拟器中完成登录后重试': 'Game cần đăng nhập thủ công, hãy đăng nhập trên màn hình Android hoặc trình giả lập rồi thử lại',
    'ADB B 服隐私政策弹窗探测 OCR 不可用：{a}': 'OCR không dùng được khi dò hộp chính sách quyền riêng tư của máy chủ Bilibili qua ADB: {a}',
    '检测到 B 服隐私政策提示，已点按同意（{a}/{b}）': 'Phát hiện hộp chính sách quyền riêng tư của máy chủ Bilibili, đã bấm Đồng ý ({a}/{b})',
    '检测到 B 服隐私政策提示，已尝试同意（{a}/3）': 'Phát hiện hộp chính sách quyền riêng tư của máy chủ Bilibili, đã thử đồng ý ({a}/3)',
    'B 服隐私政策提示暂不同意：{a}': 'Tạm chưa đồng ý hộp chính sách quyền riêng tư của máy chủ Bilibili: {a}',
    '游戏退出确认暂不取消：{a}': 'Tạm chưa hủy hộp xác nhận thoát game: {a}',
    'SDK 弹窗恢复画面暂不可用：{a}': 'Tạm chưa lấy được hình ảnh để xử lý cửa sổ SDK: {a}',
    'SDK 弹窗暂未识别：{a}': 'Tạm chưa nhận diện được cửa sổ SDK: {a}',
    'B 服隐私政策提示已关闭，游戏画面恢复，继续运行': 'Đã đóng hộp chính sách quyền riêng tư của máy chủ Bilibili, hình ảnh game đã trở lại, tiếp tục chạy',
    'Server酱 Max 通知发送失败': 'Gửi thông báo Server酱 Max thất bại',
    'max_retries 必须大于 0': 'max_retries phải lớn hơn 0',
    '节点结算持续 {a} 秒未确认转场，保留当前现场并退出：{b}': 'Màn tổng kết nút kẹt {a} giây không chuyển cảnh, giữ nguyên hiện trạng và thoát: {b}',
    '对局结算持续 {a} 秒未确认转场，保留当前现场并退出：{b}': 'Màn tổng kết ván kẹt {a} giây không chuyển cảnh, giữ nguyên hiện trạng và thoát: {b}',
    '已退出云游戏排队并重置页面状态': 'Đã thoát hàng chờ game đám mây và đặt lại trạng thái trang',
    '已退出云游戏排队': 'Đã thoát hàng chờ game đám mây',
    '重置网页云游戏会话状态失败（可忽略）：{a}': 'Đặt lại phiên game đám mây bản web thất bại (có thể bỏ qua): {a}',
    '关闭浏览器前检查/退出云游戏排队失败（可忽略）: {a}': 'Kiểm tra/thoát hàng chờ game đám mây trước khi đóng trình duyệt thất bại (có thể bỏ qua): {a}',
    '退出云游戏排队未找到目标按钮（{a}），将继续关闭浏览器': 'Không tìm thấy nút để thoát hàng chờ game đám mây ({a}), tiếp tục đóng trình duyệt',
    '关闭前退出云游戏排队失败（可忽略）：{a}': 'Thoát hàng chờ game đám mây trước khi đóng thất bại (có thể bỏ qua): {a}',
    '退出云游戏排队未找到按钮（{a}），继续关闭宿主': 'Không tìm thấy nút để thoát hàng chờ game đám mây ({a}), tiếp tục đóng trình duyệt nhúng',
    '开局检测到上一轮残留队列选择弹窗，重新加载官方页清理现场': 'Lúc mở ván phát hiện cửa sổ chọn hàng chờ còn sót từ lượt trước, tải lại trang chính thức để dọn hiện trường',
    '开局检测到上一轮残留星云币时长确认弹窗，重新加载官方页清理现场': 'Lúc mở ván phát hiện cửa sổ xác nhận dùng thời lượng Xu Tinh Vân còn sót từ lượt trước, tải lại trang chính thức để dọn hiện trường',
    '开局检测到上一轮残留时长不足弹窗，重新加载官方页清理现场': 'Lúc mở ván phát hiện cửa sổ báo thiếu thời lượng còn sót từ lượt trước, tải lại trang chính thức để dọn hiện trường',
    '开局检测到上一轮残留断线弹窗（{a}），重新加载官方页清理现场': 'Lúc mở ván phát hiện cửa sổ mất kết nối còn sót từ lượt trước ({a}), tải lại trang chính thức để dọn hiện trường',
    '串流配置写入 localStorage 后页面设置存储尚未就绪，重载官方页以立即生效': 'Đã ghi cấu hình stream vào localStorage nhưng bộ lưu cài đặt của trang chưa sẵn sàng, tải lại trang chính thức để có hiệu lực ngay',
    '任务运行中检测到云游戏断线（{a}），尝试重连（1/1）': 'Trong lúc chạy nhiệm vụ phát hiện game đám mây mất kết nối ({a}), thử kết nối lại (1/1)',
    '恢复任务前检测到云游戏串流已中断或画面失效，尝试重连（1/1）': 'Trước khi tiếp tục nhiệm vụ phát hiện stream game đám mây đã ngắt hoặc hình không còn hiệu lực, thử kết nối lại (1/1)',
    '取帧失败核查发现已离开游戏串流，尝试重连（1/1）': 'Kiểm tra lỗi lấy khung hình phát hiện đã rời stream game, thử kết nối lại (1/1)',
    '读取云游戏初始 localStorage 配置失败，已跳过：{a}': 'Đọc cấu hình localStorage ban đầu của game đám mây thất bại, đã bỏ qua: {a}',
    '注入网页云游戏初始配置失败（可忽略）：{a}': 'Nạp cấu hình ban đầu cho game đám mây bản web thất bại (có thể bỏ qua): {a}',
    '同步安卓网页云游戏串流配置失败（可忽略）：{a}': 'Đồng bộ cấu hình stream game đám mây bản web trên Android thất bại (có thể bỏ qua): {a}',
    '写入云游戏自动战斗配置失败（可忽略）：{a}': 'Ghi cấu hình tự động chiến đấu của game đám mây thất bại (có thể bỏ qua): {a}',
    '检测到有效云游戏畅玩卡，放行进入游戏': 'Phát hiện thẻ chơi game đám mây còn hiệu lực, cho vào game',
    '断线重连检测到页面仍停留在旧串流或断线状态，重新加载官方页回到大厅': 'Khi kết nối lại phát hiện trang vẫn ở stream cũ hoặc trạng thái mất kết nối, tải lại trang chính thức để về sảnh',
    '排队或进游戏阶段检测到云游戏断线（{a}），尝试重连（1/1）': 'Ở giai đoạn xếp hàng hoặc vào game phát hiện game đám mây mất kết nối ({a}), thử kết nối lại (1/1)',
    '网页云游戏已进入游戏并确认画面就绪': 'Game đám mây bản web đã vào game và xác nhận hình đã sẵn sàng',
    '恢复任务前检测到云游戏画面为黑屏或未出帧，将尝试重连': 'Trước khi tiếp tục nhiệm vụ phát hiện hình game đám mây bị đen hoặc chưa có khung hình, sẽ thử kết nối lại',
    '恢复任务前串流检查异常：{a}': 'Kiểm tra stream trước khi tiếp tục nhiệm vụ bị lỗi: {a}',
    '网页云游戏串流已确认断开': 'Đã xác nhận stream game đám mây bản web bị ngắt',
    '网页云游戏退出未确认：{a}': 'Chưa xác nhận được việc thoát game đám mây bản web: {a}',
    '退出网页云游戏异常：{a}': 'Thoát game đám mây bản web bị lỗi: {a}',
    '页面状态探测超时，正在重试一次（1/1）': 'Dò trạng thái trang quá thời gian, đang thử lại một lần (1/1)',
    '云游戏网页未就绪，正在进行第 {a}/{b} 次重试：{c}': 'Trang game đám mây chưa sẵn sàng, đang thử lại lần {a}/{b}: {c}',
    '云游戏剩余免费时长：{a} 分钟': 'Thời lượng miễn phí game đám mây còn lại: {a} phút',
    '云游戏剩余可用时长：{a} 分钟（免费：{b} 分钟，付费：{c} 分钟）': 'Thời lượng game đám mây dùng được còn lại: {a} phút (miễn phí: {b} phút, trả phí: {c} phút)',
    '开局阶段检测到云游戏网络断线，尝试有限重连（1/1）': 'Lúc mở ván phát hiện game đám mây mất mạng, thử kết nối lại có giới hạn (1/1)',
    '云游戏排队进度：{a}': 'Tiến độ xếp hàng game đám mây: {a}',
    '等待首帧期间检测到云游戏断线，尝试重连（1/1）': 'Trong lúc chờ khung hình đầu tiên phát hiện game đám mây mất kết nối, thử kết nối lại (1/1)',
    '页面脚本执行超时，正在重试一次（1/1）': 'Chạy script trang quá thời gian, đang thử lại một lần (1/1)',
    '等待云游戏首帧超时，重新加载官方页重试一次（1/1）': 'Chờ khung hình đầu tiên của game đám mây quá thời gian, tải lại trang chính thức để thử lại một lần (1/1)',
    '恢复任务前试抓画面失败（{a}），将尝试重连': 'Trước khi tiếp tục nhiệm vụ thử chụp hình thất bại ({a}), sẽ thử kết nối lại',
    '读取云游戏入口状态短暂超时，继续等待页面就绪（上次状态：{a}）': 'Đọc trạng thái lối vào game đám mây tạm quá thời gian, tiếp tục chờ trang sẵn sàng (trạng thái lần trước: {a})',
    '排队/加载阶段读取云游戏状态超时，将继续重试（{a}/{b}）：{c}': 'Ở giai đoạn xếp hàng/tải đọc trạng thái game đám mây quá thời gian, sẽ tiếp tục thử lại ({a}/{b}): {c}',
    'NCNN 初始化失败，已自动回退到 ONNXRuntime(CPU)：{a}': 'Khởi tạo NCNN thất bại, đã tự chuyển về ONNXRuntime(CPU): {a}',
    'NCNN 执行失败: {a}，尝试降级到 ONNXRuntime(CPU)...': 'NCNN chạy thất bại: {a}, thử hạ xuống ONNXRuntime(CPU)...',
    '已切换到 ONNXRuntime(CPU) 模式': 'Đã chuyển sang chế độ ONNXRuntime(CPU)',
}

_FIELD = re.compile(r"\{(\w+)\}")


def _compile(zh, vi):
    parts = _FIELD.split(zh)  # literal, name, literal, name, ...
    regex = "".join(re.escape(p) if i % 2 == 0 else f"(?P<{p}>.*?)" for i, p in enumerate(parts))
    return re.compile(regex + r"\Z", re.S), vi


# Most specific first: a generic "{a}失败：{b}" must not shadow a longer line it also matches.
_RULES = [_compile(zh, vi) for zh, vi in sorted(_TABLE.items(), key=lambda kv: -len(_FIELD.sub("", kv[0])))]


# Auto_Simulated_Universe: "INFO [2026-12-15 10:00:00,123] [simul.py:12] msg"
# Fhoe-Rail: "10:00:00.123 - module.func:12 - VER - msg"
_PREFIX = re.compile(r"((?:DEBUG|INFO|WARNING|ERROR|CRITICAL) \[[^\]]*\] \[[^\]]*\] |\d\d:\d\d:\d\d\.\d+ - \S+ - .*? - )(.*)\Z", re.S)


def translate(message, field=None):
    """Trả về bản tiếng Việt nếu dòng khớp một mẫu, không thì trả lại nguyên văn.

    field: hàm dịch thêm từng giá trị điền vào (vd. tên nhiệm vụ là msgid tiếng Trung), tùy chọn.
    """
    for pattern, vi in _RULES:
        match = pattern.match(message)
        if match:
            fill = field or (lambda value: value)
            return _FIELD.sub(lambda m: fill(match.group(m.group(1))), vi)
    # Lines printed by the bundled tools keep their own prefix (time, level, source); translate the rest.
    prefixed = _PREFIX.match(message)
    if prefixed:
        rest = translate(prefixed.group(2), field)
        if rest != prefixed.group(2):
            return prefixed.group(1) + rest
    return message


# One raw output line as the run overlay shows it: "2026-12-15 20:58:24,842 | INFO | msg" or a box row "|  title  |".
_LOG_LINE = re.compile(r"(\s*(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d:\d\d(?:[.,]\d+)?\s*\|\s*"
                       r"(?:DEBUG|INFO|WARNING|ERROR|CRITICAL)\s*\|\s?)(.*)\Z", re.I | re.S)
_BOX_ROW = re.compile(r"(\s*\|\s*)(.*?)(\s*\|\s*)\Z", re.S)


def translate_line(line, field=None):
    """Dịch một dòng thô (còn giờ và mức log, hoặc là hàng trong khung), giữ nguyên phần đầu."""
    for pattern in (_LOG_LINE, _BOX_ROW):
        match = pattern.match(line)
        if match:
            tail = match.group(3) if pattern is _BOX_ROW else ""
            return match.group(1) + translate(match.group(2), field) + tail
    return translate(line, field)


if __name__ == "__main__":  # tự kiểm tra: python -m utils.vi_logs
    assert translate("任务已停止") == "Nhiệm vụ đã dừng"
    assert translate("OCR 运行时就绪，用时 1.23 秒") == "Môi trường OCR đã sẵn sàng, mất 1.23 giây"
    assert translate("ADB 云 App 从排队界面回退到大厅（attempts={'a': 1}，summary=x）") == \
        "App cloud quay từ màn hình xếp hàng về sảnh (attempts={'a': 1}, summary=x)"
    assert translate("không khớp") == "không khớp"
    assert translate("ADB 已点按标题进入") == "ADB đã bấm vào màn hình tiêu đề"
    assert translate("强制使用 ONNXRuntime(CPU) 初始化 OCR") == "Bắt buộc khởi tạo OCR bằng ONNXRuntime(CPU)"
    assert translate("饰品提取查找队伍失败：x，检查当前编队") == \
        "Chiết Xuất Phụ Kiện Vị Diện không tìm được 队伍: x, kiểm tra đội hình hiện tại"
    for zh, vi in _TABLE.items():
        assert set(_FIELD.findall(zh)) == set(_FIELD.findall(vi)), zh
    assert translate("INFO [2026-12-15 10:00:00,123] [simul.py:12] 当前层数：3") == \
        "INFO [2026-12-15 10:00:00,123] [simul.py:12] Tầng hiện tại: 3"
    assert translate("10:00:00.123 - fhoe.main:12 - v3 - 开始运行") == "10:00:00.123 - fhoe.main:12 - v3 - Bắt đầu chạy"
    assert translate_line("2026-12-15 20:58:51,430 | INFO | 未登录") == "2026-12-15 20:58:51,430 | INFO | Chưa đăng nhập"
    assert translate_line("|              开始运行              |") == "|              Bắt đầu chạy              |"
    print("ok", len(_RULES))
