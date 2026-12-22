"""Bản tiếng Việt cho các bài hướng dẫn cấu hình kênh thông báo (module/channel_tutorials.py).

Dịch theo từng dòng: bản gốc sửa hay thêm dòng nào thì chỉ dòng đó hiện tiếng Trung cho tới khi dịch.
Liệt kê dòng chưa dịch: python -m module.vi_channel_tutorials
"""
import re

_WRAP = re.compile(r"((?:<(?:li|p|h4)>)?)(.*?)((?:</(?:li|p|h4)>)?)")
_BOLD = re.compile(r"<b>((?:第 \d+ 步：|Q：).*)</b>")
_CJK = re.compile("[\u4e00-\u9fff]")

_LINES = {
    '一、什么是企业微信机器人？':
        '1. Bot WeCom là gì?',
    '企业微信机器人可以通过 Webhook 向企业微信群发送消息通知。':
        'Bot WeCom (企业微信) gửi thông báo vào nhóm chat WeCom qua Webhook.',
    '二、配置步骤':
        '2. Các bước cấu hình',
    '第 1 步：创建群机器人':
        'Bước 1: Tạo bot trong nhóm',
    '打开企业微信电脑客户端':
        'Mở WeCom trên máy tính',
    '进入一个群聊，点击右上角「...」':
        'Vào một nhóm chat, bấm "..." ở góc trên bên phải',
    '点击「群机器人」→「添加」':
        'Bấm "Bot nhóm" (群机器人) → "Thêm" (添加)',
    '设置机器人名称（如：游戏助手）':
        'Đặt tên bot (ví dụ: Trợ lý game)',
    '点击「添加」完成创建':
        'Bấm "Thêm" (添加) để tạo xong',
    '复制 Webhook 地址中的 <b>key</b> 参数':
        'Sao chép tham số <b>key</b> trong địa chỉ Webhook',
    '第 2 步：配置到 March7thAssistant':
        'Bước 2: Cấu hình vào March7thAssistant',
    '在本软件中，找到「消息推送」设置':
        'Trong phần mềm này, tìm mục cài đặt "Gửi thông báo"',
    '开启「启用消息推送」总开关':
        'Bật công tắc tổng "Bật gửi thông báo"',
    '找到「企业微信机器人」通知，开启开关':
        'Tìm thông báo "Bot WeCom" và bật công tắc',
    '点击「机器人 Key」右侧的「修改」按钮，粘贴 key':
        'Bấm nút "Sửa" bên phải "Key của bot", dán key vào',
    '点击下方的「发送消息」按钮测试':
        'Bấm nút "Gửi tin nhắn" bên dưới để thử',
    '<div class="tip">💡 <b>提示</b>：Webhook 地址格式类似 <code>https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx</code>，其中 <code>xxx</code> 就是 key。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Địa chỉ Webhook có dạng <code>https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx</code>, trong đó <code>xxx</code> chính là key.</div>',
    '三、常见问题':
        '3. Câu hỏi thường gặp',
    'Q：提示安全限制？':
        'Hỏi: Báo bị giới hạn bảo mật?',
    'A：企业微信机器人可能有 IP 白名单限制，请在机器人设置中添加服务器 IP。':
        'Đáp: Bot WeCom có thể giới hạn theo danh sách IP cho phép, hãy thêm IP máy chủ trong phần cài đặt bot.',
    '一、什么是 QQ 官方机器人？':
        '1. Bot chính thức QQ là gì?',
    'QQ 官方机器人是 QQ 开放平台提供的官方能力，只需 <b>AppID + AppSecret</b> 两个字段即可主动推送消息，无需部署 NapCat / Lagrange 等第三方协议端（OneBot），无封号风险。':
        'Bot chính thức QQ là tính năng do Nền tảng mở QQ cung cấp, chỉ cần hai mục <b>AppID + AppSecret</b> là chủ động gửi được tin nhắn, không cần cài phần mềm bên thứ ba như NapCat / Lagrange (OneBot) và không lo bị khóa tài khoản.',
    '二、前置准备':
        '2. Chuẩn bị trước',
    '访问 <a href="https://q.qq.com/">QQ 开放平台</a>，注册并创建机器人':
        'Vào <a href="https://q.qq.com/">Nền tảng mở QQ</a>, đăng ký và tạo bot',
    '在「开发设置」中获取 <b>AppID</b> 与 <b>AppSecret</b>':
        'Lấy <b>AppID</b> và <b>AppSecret</b> trong "Cài đặt phát triển" (开发设置)',
    '三、获取 openid / group_openid':
        '3. Lấy openid / group_openid',
    '收件方标识 <code>openid</code> / <code>group_openid</code> 不是 QQ 号，也无法通过接口查询，只能在机器人收到事件时获取。推荐使用参数列表下方的「自动绑定收件标识」：':
        'Mã người nhận <code>openid</code> / <code>group_openid</code> không phải số QQ và cũng không tra được qua API, chỉ lấy được khi bot nhận sự kiện. Nên dùng "Tự động liên kết mã người nhận" bên dưới danh sách tham số:',
    '<b>绑定单聊</b>：点击后 60 秒内用 QQ 私聊机器人发送指定验证码，或直接添加机器人为好友':
        '<b>Liên kết chat riêng</b>: sau khi bấm, trong 60 giây dùng QQ nhắn riêng cho bot mã xác minh được cấp, hoặc kết bạn thẳng với bot',
    '<b>绑定群聊</b>：点击后 60 秒内在目标群中 @ 机器人发送指定验证码，或将机器人拉进目标群':
        '<b>Liên kết chat nhóm</b>: sau khi bấm, trong 60 giây @ bot trong nhóm cần nhận và gửi mã xác minh được cấp, hoặc mời bot vào nhóm đó',
    '也可以手动填写：单聊对应 <code>C2C_MESSAGE_CREATE</code> / <code>FRIEND_ADD</code> 事件中的 openid，群聊对应 <code>GROUP_AT_MESSAGE_CREATE</code> / <code>GROUP_ADD_ROBOT</code> 事件中的 group_openid。':
        'Cũng có thể điền tay: chat riêng dùng openid trong sự kiện <code>C2C_MESSAGE_CREATE</code> / <code>FRIEND_ADD</code>, chat nhóm dùng group_openid trong sự kiện <code>GROUP_AT_MESSAGE_CREATE</code> / <code>GROUP_ADD_ROBOT</code>.',
    '二者可只填一个，也可同时填写（同时推送）。':
        'Có thể chỉ điền một trong hai, hoặc điền cả hai (gửi tới cả hai nơi).',
    '四、配置到 March7thAssistant':
        '4. Cấu hình vào March7thAssistant',
    '找到「QQ 官方机器人」通知，开启开关':
        'Tìm thông báo "Bot chính thức QQ" và bật công tắc',
    '填写「机器人 AppID」「机器人 AppSecret」':
        'Điền "AppID của bot" và "AppSecret của bot"',
    '点击「绑定单聊」或「绑定群聊」自动获取收件标识（也可手动填写）':
        'Bấm "Liên kết chat riêng" hoặc "Liên kết chat nhóm" để tự lấy mã người nhận (cũng có thể điền tay)',
    '<div class="tip">💡 <b>提示</b>：推送截图会自动走官方分片上传并以图片消息发送，无需额外配置。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Ảnh chụp màn hình được tự tải lên theo cách chính thức và gửi dưới dạng tin nhắn ảnh, không cần cấu hình thêm.</div>',
    '<div class="warning">⚠️ <b>注意</b>：AppSecret 属于敏感凭证，请勿泄露给他人或发布到公开场合。</div>':
        '<div class="warning">⚠️ <b>Lưu ý</b>: AppSecret là thông tin nhạy cảm, đừng để lộ cho người khác hay đăng ở nơi công khai.</div>',
    '五、常见问题':
        '5. Câu hỏi thường gặp',
    'Q：提示 40034105 主动消息发送失败？':
        'Hỏi: Báo lỗi 40034105 gửi tin chủ động thất bại?',
    'A：一般是当月主动消息额度已用完或触发了发送频控，稍后再试即可；若持续出现，可到开放平台检查机器人状态与消息权限。':
        'Đáp: Thường do đã hết hạn mức tin chủ động của tháng hoặc gửi quá dày, chờ một lúc rồi thử lại; nếu vẫn bị, hãy lên nền tảng mở kiểm tra trạng thái và quyền nhắn tin của bot.',
    'Q：提示 invalid appid or secret？':
        'Hỏi: Báo invalid appid or secret?',
    'A：AppID 或 AppSecret 填写错误，请与开放平台「开发设置」中的内容核对。':
        'Đáp: AppID hoặc AppSecret bị sai, hãy đối chiếu với nội dung trong "Cài đặt phát triển" (开发设置) trên nền tảng mở.',
    'Q：发送成功但 QQ 没收到？':
        'Hỏi: Báo gửi thành công nhưng QQ không nhận được?',
    'A：请确认 openid / group_openid 是否正确，以及机器人是否已入群或与你建立过会话。':
        'Đáp: Hãy kiểm tra openid / group_openid có đúng không, và bot đã vào nhóm hoặc đã từng trò chuyện với bạn chưa.',
    '一、什么是 SMTP？':
        '1. SMTP là gì?',
    'SMTP 是电子邮件传输协议，通过配置 SMTP 可以将通知发送到你的邮箱。支持 QQ 邮箱、163 邮箱、Gmail 等主流邮箱服务。':
        'SMTP là giao thức gửi email, cấu hình SMTP thì thông báo sẽ được gửi vào hộp thư của bạn. Hỗ trợ các dịch vụ email phổ biến như QQ Mail, 163 Mail, Gmail.',
    '二、以 QQ 邮箱为例的配置步骤':
        '2. Các bước cấu hình (lấy QQ Mail làm ví dụ)',
    '第 1 步：获取 QQ 邮箱授权码':
        'Bước 1: Lấy mã ủy quyền của QQ Mail',
    '登录 <a href="https://mail.qq.com/">QQ 邮箱网页版</a>':
        'Đăng nhập <a href="https://mail.qq.com/">QQ Mail bản web</a>',
    '点击「设置」→「账户」':
        'Bấm "Cài đặt" (设置) → "Tài khoản" (账户)',
    '向下滚动找到「POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务」':
        'Cuộn xuống tìm "Dịch vụ POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV"',
    '开启「POP3/SMTP服务」或「IMAP/SMTP服务」':
        'Bật "Dịch vụ POP3/SMTP" hoặc "Dịch vụ IMAP/SMTP"',
    '按照提示发送短信验证':
        'Làm theo hướng dẫn để gửi SMS xác minh',
    '验证成功后会获得一个 <b>授权码</b>（不是 QQ 密码！）':
        'Xác minh xong sẽ nhận được một <b>mã ủy quyền</b> (授权码, không phải mật khẩu QQ!)',
    '复制这个授权码':
        'Sao chép mã ủy quyền này',
    '找到「SMTP」通知，开启开关':
        'Tìm thông báo "SMTP" và bật công tắc',
    '填写以下信息：':
        'Điền các thông tin sau:',
    '<b>SMTP 服务器</b>：<code>smtp.qq.com</code>':
        '<b>Máy chủ SMTP</b>: <code>smtp.qq.com</code>',
    '<b>用户名/邮箱</b>：你的 QQ 邮箱地址（如 123456@qq.com）':
        '<b>Tên người dùng/Email</b>: địa chỉ QQ Mail của bạn (ví dụ 123456@qq.com)',
    '<b>密码/授权码</b>：刚才获取的授权码':
        '<b>Mật khẩu/Mã ủy quyền</b>: mã ủy quyền vừa lấy',
    '三、其他常用邮箱配置':
        '3. Cấu hình cho các email phổ biến khác',
    '<tr><th>邮箱</th><th>SMTP 服务器</th><th>端口</th></tr>':
        '<tr><th>Email</th><th>Máy chủ SMTP</th><th>Cổng</th></tr>',
    '<tr><td>QQ 邮箱</td><td>smtp.qq.com</td><td>465</td></tr>':
        '<tr><td>QQ Mail</td><td>smtp.qq.com</td><td>465</td></tr>',
    '<tr><td>163 邮箱</td><td>smtp.163.com</td><td>465</td></tr>':
        '<tr><td>163 Mail</td><td>smtp.163.com</td><td>465</td></tr>',
    '<tr><td>126 邮箱</td><td>smtp.126.com</td><td>465</td></tr>':
        '<tr><td>126 Mail</td><td>smtp.126.com</td><td>465</td></tr>',
    '<div class="warning">⚠️ <b>注意</b>：大多数邮箱需要使用「授权码」而不是登录密码。163/126 邮箱也需要在设置中开启 SMTP 并获取授权码。</div>':
        '<div class="warning">⚠️ <b>Lưu ý</b>: Đa số dịch vụ email yêu cầu dùng "mã ủy quyền" chứ không phải mật khẩu đăng nhập. 163/126 Mail cũng phải bật SMTP trong cài đặt rồi lấy mã ủy quyền.</div>',
    '四、常见问题':
        '4. Câu hỏi thường gặp',
    'Q：提示认证失败？':
        'Hỏi: Báo xác thực thất bại?',
    'A：请确保使用的是授权码而不是邮箱密码。部分邮箱（如 163）可能需要开启「客户端授权密码」。':
        'Đáp: Hãy chắc chắn bạn dùng mã ủy quyền chứ không phải mật khẩu email. Một số email (như 163) có thể cần bật "Mật khẩu ủy quyền cho ứng dụng" (客户端授权密码).',
    'Q：发送成功但收不到邮件？':
        'Hỏi: Báo gửi thành công nhưng không nhận được email?',
    'A：请检查垃圾邮件文件夹，或者确认收件人地址是否正确。':
        'Đáp: Hãy xem trong thư mục thư rác, hoặc kiểm tra lại địa chỉ người nhận.',
    '一、什么是飞书机器人？':
        '1. Bot Feishu là gì?',
    '飞书机器人可以通过 Webhook 向飞书群发送消息通知。':
        'Bot Feishu (飞书) gửi thông báo vào nhóm Feishu qua Webhook.',
    '第 1 步：创建飞书群':
        'Bước 1: Tạo nhóm Feishu',
    '打开飞书，创建一个群或使用已有群':
        'Mở Feishu, tạo một nhóm hoặc dùng nhóm có sẵn',
    '第 2 步：添加自定义机器人':
        'Bước 2: Thêm bot tùy chỉnh',
    '点击群右上角「...」→「设置」':
        'Bấm "..." ở góc trên bên phải nhóm → "Cài đặt" (设置)',
    '点击「群机器人」→「添加机器人」':
        'Bấm "Bot nhóm" (群机器人) → "Thêm bot" (添加机器人)',
    '选择「自定义机器人」':
        'Chọn "Bot tùy chỉnh" (自定义机器人)',
    '点击「添加」':
        'Bấm "Thêm" (添加)',
    '复制 <b>Webhook 地址</b>':
        'Sao chép <b>địa chỉ Webhook</b>',
    '如果设置了安全校验，记住关键词或签名密钥':
        'Nếu có đặt kiểm tra bảo mật, hãy nhớ từ khóa hoặc khóa ký',
    '第 3 步：配置到 March7thAssistant':
        'Bước 3: Cấu hình vào March7thAssistant',
    '找到「飞书」通知，开启开关':
        'Tìm thông báo "Feishu" và bật công tắc',
    '点击「Webhook 地址」右侧的「修改」按钮，粘贴地址':
        'Bấm nút "Sửa" bên phải "Địa chỉ Webhook", dán địa chỉ vào',
    '如果设置了关键词校验，填入「关键词」':
        'Nếu có đặt kiểm tra từ khóa, điền vào "Từ khóa"',
    '<div class="tip">💡 <b>提示</b>：Webhook 地址格式类似 <code>https://open.feishu.cn/open-apis/bot/v2/hook/xxx</code></div>':
        '<div class="tip">💡 <b>Mẹo</b>: Địa chỉ Webhook có dạng <code>https://open.feishu.cn/open-apis/bot/v2/hook/xxx</code></div>',
    '一、什么是 Telegram？':
        '1. Telegram là gì?',
    'Telegram 是一款跨平台的即时通讯软件，支持手机和电脑。通过配置 Telegram Bot，可以让 March7thAssistant 自动向你发送任务完成通知。':
        'Telegram là ứng dụng nhắn tin đa nền tảng, dùng được trên điện thoại và máy tính. Khi cấu hình Telegram Bot, March7thAssistant sẽ tự gửi cho bạn thông báo lúc xong nhiệm vụ.',
    '第 1 步：创建 Telegram Bot':
        'Bước 1: Tạo Telegram Bot',
    '打开 Telegram，搜索 <b>@BotFather</b>（注意认准官方蓝色认证标志）':
        'Mở Telegram, tìm <b>@BotFather</b> (nhớ chọn đúng tài khoản có dấu xác minh màu xanh)',
    '点击「开始」或发送 <code>/start</code>':
        'Bấm "Bắt đầu" (Start) hoặc gửi <code>/start</code>',
    '发送 <code>/newbot</code> 创建新机器人':
        'Gửi <code>/newbot</code> để tạo bot mới',
    '按提示输入机器人的<b>名称</b>（如：我的通知机器人）':
        'Nhập <b>tên</b> bot theo hướng dẫn (ví dụ: Bot thông báo của tôi)',
    '输入机器人的<b>用户名</b>（必须以 bot 结尾，如：my_notify_bot）':
        'Nhập <b>tên người dùng</b> của bot (phải kết thúc bằng bot, ví dụ: my_notify_bot)',
    '创建成功后，BotFather 会发送一条包含 <b>Token</b> 的消息':
        'Tạo xong, BotFather sẽ gửi một tin nhắn có chứa <b>Token</b>',
    '复制这个 Token（格式类似：<code>123456789:ABCdefGHIjklMNOpqrsTUVwxyz</code>）':
        'Sao chép Token này (có dạng: <code>123456789:ABCdefGHIjklMNOpqrsTUVwxyz</code>)',
    '第 2 步：获取你的用户 ID':
        'Bước 2: Lấy ID người dùng của bạn',
    '在 Telegram 中搜索 <b>@userinfobot</b>':
        'Tìm <b>@userinfobot</b> trong Telegram',
    '机器人会回复你的用户信息，其中 <b>Id</b> 就是你的用户 ID（一串数字）':
        'Bot sẽ trả lời thông tin của bạn, trong đó <b>Id</b> chính là ID người dùng (một dãy số)',
    '复制这个 ID':
        'Sao chép ID này',
    '找到 Telegram 通知，开启开关':
        'Tìm thông báo Telegram và bật công tắc',
    '点击「机器人令牌」右侧的「修改」按钮，粘贴第 1 步获取的 Token':
        'Bấm nút "Sửa" bên phải "Token bot", dán Token đã lấy ở bước 1',
    '点击「用户/群组 ID」右侧的「修改」按钮，粘贴第 2 步获取的用户 ID':
        'Bấm nút "Sửa" bên phải "ID người dùng/nhóm", dán ID người dùng đã lấy ở bước 2',
    '点击下方的「发送消息」按钮测试是否配置成功':
        'Bấm nút "Gửi tin nhắn" bên dưới để thử xem đã cấu hình đúng chưa',
    '<div class="tip">💡 <b>提示</b>：如果你在中国大陆使用，可能需要配置代理才能访问 Telegram。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Nếu mạng của bạn chặn Telegram (ví dụ ở Trung Quốc đại lục), có thể phải cấu hình proxy mới truy cập được.</div>',
    'Q：发送测试消息后没有收到通知？':
        'Hỏi: Gửi tin thử xong mà không nhận được thông báo?',
    'A：请检查以下几点：':
        'Đáp: Hãy kiểm tra các điểm sau:',
    '是否已经给机器人发送过 /start（必须先启动机器人）':
        'Đã gửi /start cho bot chưa (phải khởi động bot trước)',
    'Token 是否复制完整（注意不要多复制空格）':
        'Đã sao chép đủ Token chưa (chú ý đừng dính thêm dấu cách)',
    '用户 ID 是否正确':
        'ID người dùng có đúng không',
    '是否需要配置代理才能访问 Telegram':
        'Có cần cấu hình proxy để truy cập Telegram không',
    'Q：如何发送到群组？':
        'Hỏi: Làm sao để gửi vào nhóm?',
    'A：将机器人添加到群组，然后将群组 ID（以 - 开头）填入「用户/群组 ID」即可。':
        'Đáp: Thêm bot vào nhóm, rồi điền ID nhóm (bắt đầu bằng dấu -) vào "ID người dùng/nhóm" là được.',
    '四、参考链接':
        '4. Liên kết tham khảo',
    '<a href="https://core.telegram.org/bots#how-do-i-create-a-bot">Telegram Bot 官方文档</a>':
        '<a href="https://core.telegram.org/bots#how-do-i-create-a-bot">Tài liệu chính thức của Telegram Bot</a>',
    '一、什么是钉钉机器人？':
        '1. Bot DingTalk là gì?',
    '钉钉机器人可以通过 Webhook 向钉钉群发送消息通知。适合团队协作场景。':
        'Bot DingTalk (钉钉) gửi thông báo vào nhóm DingTalk qua Webhook. Hợp với làm việc nhóm.',
    '第 1 步：创建钉钉群':
        'Bước 1: Tạo nhóm DingTalk',
    '打开钉钉，创建一个群或使用已有群':
        'Mở DingTalk, tạo một nhóm hoặc dùng nhóm có sẵn',
    '确保你有群管理权限':
        'Đảm bảo bạn có quyền quản lý nhóm',
    '点击群右上角「...」→「智能群助手」':
        'Bấm "..." ở góc trên bên phải nhóm → "Trợ lý nhóm thông minh" (智能群助手)',
    '点击「添加机器人」→「自定义（通过 Webhook 接入）」':
        'Bấm "Thêm bot" (添加机器人) → "Tùy chỉnh (kết nối qua Webhook)" (自定义)',
    '安全设置选择「自定义关键词」，填入关键词（如：通知）':
        'Ở cài đặt bảo mật chọn "Từ khóa tùy chỉnh" (自定义关键词), điền từ khóa (ví dụ: 通知)',
    '点击「完成」后会显示 Webhook 地址':
        'Bấm "Xong" (完成) sẽ hiện địa chỉ Webhook',
    '从 Webhook 地址中提取 Token（URL 最后的那段字符串）':
        'Lấy Token từ địa chỉ Webhook (đoạn ký tự ở cuối URL)',
    '找到「钉钉」通知，开启开关':
        'Tìm thông báo "DingTalk" và bật công tắc',
    '点击「机器人令牌」右侧的「修改」按钮，粘贴提取的 Token':
        'Bấm nút "Sửa" bên phải "Token bot", dán Token vừa lấy',
    '<div class="warning">⚠️ <b>注意</b>：如果设置了「加签」安全方式，需要同时填写「加签密钥」。建议使用「自定义关键词」方式更简单。</div>':
        '<div class="warning">⚠️ <b>Lưu ý</b>: Nếu chọn cách bảo mật "Ký" (加签) thì phải điền thêm "Khóa ký". Nên dùng "Từ khóa tùy chỉnh" cho đơn giản.</div>',
    'Q：提示消息发送失败？':
        'Hỏi: Báo gửi tin nhắn thất bại?',
    'A：请检查关键词设置是否匹配，Token 是否正确。':
        'Đáp: Hãy kiểm tra từ khóa có khớp không và Token có đúng không.',
    '一、什么是 Server酱³？':
        '1. Server酱³ là gì?',
    'Server酱³ 是 Server酱 的最新版本，通过专属 APP 接收推送通知，体验更好。':
        'Server酱³ là phiên bản mới nhất của Server酱, nhận thông báo qua ứng dụng riêng, dùng tiện hơn.',
    '第 1 步：下载 APP':
        'Bước 1: Tải ứng dụng',
    '访问 <a href="https://sc3.ft07.com/">Server酱³ 官网</a>':
        'Vào <a href="https://sc3.ft07.com/">trang chủ Server酱³</a>',
    '下载并安装 Server酱³ APP（支持 iOS 和 Android）':
        'Tải và cài ứng dụng Server酱³ (hỗ trợ iOS và Android)',
    '打开 APP 并注册登录':
        'Mở ứng dụng, đăng ký và đăng nhập',
    '第 2 步：获取 SendKey':
        'Bước 2: Lấy SendKey',
    '在 APP 中进入「设置」页面':
        'Trong ứng dụng, vào trang "Cài đặt" (设置)',
    '找到「SendKey」并复制':
        'Tìm "SendKey" và sao chép',
    '或者在网页版登录后获取':
        'Hoặc đăng nhập bản web để lấy',
    '找到「Server酱³」通知，开启开关':
        'Tìm thông báo "Server酱³" và bật công tắc',
    '点击「SendKey」右侧的「修改」按钮，粘贴刚才获取的 SendKey':
        'Bấm nút "Sửa" bên phải "SendKey", dán SendKey vừa lấy',
    '<div class="tip">💡 <b>提示</b>：Server酱³ 的推送速度比 Turbo 版更快，建议优先使用。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Server酱³ gửi nhanh hơn bản Turbo, nên ưu tiên dùng.</div>',
    'Q：APP 收不到通知？':
        'Hỏi: Ứng dụng không nhận được thông báo?',
    'A：请检查手机的通知权限设置，确保 Server酱³ APP 有通知权限。':
        'Đáp: Hãy kiểm tra quyền thông báo trên điện thoại, đảm bảo ứng dụng Server酱³ được phép gửi thông báo.',
    '<a href="https://sc3.ft07.com/">Server酱³ 官网</a>':
        '<a href="https://sc3.ft07.com/">Trang chủ Server酱³</a>',
    '一、什么是 Server酱 Max？':
        '1. Server酱 Max là gì?',
    'Server酱 Max（SCMax）是新一代独立 App 推送服务，支持 iOS 和 Android，通过专属 App 接收通知，支持 Markdown、通知栏摘要和标签分类。':
        'Server酱 Max (SCMax) là dịch vụ gửi thông báo thế hệ mới qua ứng dụng riêng, có trên iOS và Android, hỗ trợ Markdown, tóm tắt trên thanh thông báo và phân loại bằng thẻ.',
    '第 1 步：注册并安装 App':
        'Bước 1: Đăng ký và cài ứng dụng',
    '访问 <a href="https://max.ft07.com/">Server酱 Max 官网</a> 登录控制台':
        'Vào <a href="https://max.ft07.com/">trang chủ Server酱 Max</a> và đăng nhập bảng điều khiển',
    '下载并安装 Server酱 Max App（支持 iOS 和 Android）':
        'Tải và cài ứng dụng Server酱 Max (hỗ trợ iOS và Android)',
    '在控制台进入 <a href="https://max.ft07.com/keys">Key 管理</a>':
        'Trong bảng điều khiển, vào <a href="https://max.ft07.com/keys">Quản lý Key</a>',
    '复制以 <code>scx-</code> 开头的 SendKey':
        'Sao chép SendKey bắt đầu bằng <code>scx-</code>',
    '在「添加渠道」中选择「Server酱 Max」':
        'Trong "Thêm kênh", chọn "Server酱 Max"',
    '在「SendKey」输入框中粘贴刚才获取的 SendKey':
        'Dán SendKey vừa lấy vào ô "SendKey"',
    '可选：点击下方的「发送测试」按钮测试，确认能收到消息':
        'Không bắt buộc: bấm nút "Gửi thử" bên dưới để chắc chắn nhận được tin nhắn',
    '点击「保存」按钮完成添加并启用渠道':
        'Bấm nút "Lưu" để thêm xong và bật kênh',
    '<div class="tip">💡 <b>提示</b>：通知栏摘要和标签为可选参数，不填也能正常推送。发送测试只使用当前表单内容，不会保存配置，测试完成后仍需点击「保存」。SendKey 属于敏感凭证，请勿泄露给他人。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Tóm tắt trên thanh thông báo và thẻ là tham số không bắt buộc, bỏ trống vẫn gửi bình thường. Gửi thử chỉ dùng nội dung đang điền, không lưu cấu hình, thử xong vẫn phải bấm "Lưu". SendKey là thông tin nhạy cảm, đừng để lộ cho người khác.</div>',
    'Q：发送测试后 App 没收到？':
        'Hỏi: Gửi thử xong mà ứng dụng không nhận được?',
    'A：请检查手机的通知权限设置，并确认是否已在 App 内登录对应账号。':
        'Đáp: Hãy kiểm tra quyền thông báo trên điện thoại và xem đã đăng nhập đúng tài khoản trong ứng dụng chưa.',
    '<a href="https://doc.max.ft07.com/api/">Server酱 Max API 文档</a>':
        '<a href="https://doc.max.ft07.com/api/">Tài liệu API Server酱 Max</a>',
    '一、什么是 OneBot？':
        '1. OneBot là gì?',
    'OneBot 是一个聊天机器人应用接口标准，支持多种 QQ 机器人实现（如 Lagrange、NapCat 等）。通过配置 OneBot，可以让机器人向你或群组发送通知。':
        'OneBot là chuẩn giao tiếp cho bot chat, hỗ trợ nhiều phần mềm bot QQ (như Lagrange, NapCat). Khi cấu hình OneBot, bot sẽ gửi thông báo cho bạn hoặc vào nhóm.',
    '你需要先部署一个 OneBot 服务端，常见选择：':
        'Trước tiên bạn cần cài một máy chủ OneBot, các lựa chọn phổ biến:',
    '<b>Lagrange.Core</b>（推荐，持续维护）':
        '<b>Lagrange.Core</b> (nên dùng, vẫn được duy trì)',
    '<b>NapCatQQ</b>（基于 NTQQ 的实现）':
        '<b>NapCatQQ</b> (dựa trên NTQQ)',
    '<b>OpenShamrock</b>（Android QQ 协议）':
        '<b>OpenShamrock</b> (giao thức QQ trên Android)',
    '三、以 Lagrange 为例的配置步骤':
        '3. Các bước cấu hình (lấy Lagrange làm ví dụ)',
    '第 1 步：下载并部署 Lagrange':
        'Bước 1: Tải và cài Lagrange',
    '访问 <a href="https://github.com/LagrangeDev/Lagrange.Core/releases">Lagrange Releases</a>':
        'Vào <a href="https://github.com/LagrangeDev/Lagrange.Core/releases">Lagrange Releases</a>',
    '下载对应系统的版本':
        'Tải bản phù hợp với hệ điều hành',
    '解压并运行程序':
        'Giải nén và chạy chương trình',
    '使用 QQ 扫码登录':
        'Dùng QQ quét mã để đăng nhập',
    '第 2 步：配置 Lagrange':
        'Bước 2: Cấu hình Lagrange',
    '编辑 Lagrange 的配置文件':
        'Sửa file cấu hình của Lagrange',
    '在 Implementations 中添加 HTTP 服务端口（如 3000）':
        'Thêm cổng dịch vụ HTTP trong Implementations (ví dụ 3000)',
    '重启 Lagrange 使配置生效':
        'Khởi động lại Lagrange để áp dụng cấu hình',
    '找到「OneBot」通知，开启开关':
        'Tìm thông báo "OneBot" và bật công tắc',
    '<b>服务地址</b>：<code>http://127.0.0.1:3000</code>（根据实际端口修改）':
        '<b>Địa chỉ dịch vụ</b>: <code>http://127.0.0.1:3000</code> (sửa theo cổng thực tế)',
    '<b>私聊用户 ID</b>：你的 QQ 号（用于私聊通知）':
        '<b>ID người dùng chat riêng</b>: số QQ của bạn (để nhận thông báo riêng)',
    '或 <b>群组 ID</b>：目标群号（用于群聊通知）':
        'Hoặc <b>ID nhóm</b>: số nhóm cần gửi (để nhận thông báo trong nhóm)',
    '<div class="tip">💡 <b>提示</b>：QQ 号可以在 QQ 设置中查看，群号可以在群设置中查看。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Số QQ xem trong cài đặt QQ, số nhóm xem trong cài đặt nhóm.</div>',
    'Q：连接失败？':
        'Hỏi: Kết nối thất bại?',
    'A：请确保 OneBot 服务端正在运行，并且端口号填写正确。':
        'Đáp: Hãy chắc chắn máy chủ OneBot đang chạy và điền đúng số cổng.',
    'A：检查用户 ID 或群组 ID 是否正确，以及机器人是否在该群中。':
        'Đáp: Kiểm tra ID người dùng hoặc ID nhóm có đúng không, và bot có trong nhóm đó không.',
    '一、什么是 Server酱？':
        '1. Server酱 là gì?',
    'Server酱（ServerChan）是一个将服务器消息推送到微信的服务。Turbo版是升级版，速度更快、更稳定。':
        'Server酱 (ServerChan) là dịch vụ gửi tin từ máy chủ tới WeChat. Bản Turbo là bản nâng cấp, nhanh và ổn định hơn.',
    '第 1 步：注册并登录':
        'Bước 1: Đăng ký và đăng nhập',
    '访问 <a href="https://sct.ftqq.com/">Server酱 Turbo版官网</a>':
        'Vào <a href="https://sct.ftqq.com/">trang chủ Server酱 Turbo</a>',
    '点击右上角「登录」，使用 GitHub 账号登录':
        'Bấm "Đăng nhập" (登录) ở góc trên bên phải, đăng nhập bằng tài khoản GitHub',
    '登录后进入控制台':
        'Đăng nhập xong thì vào bảng điều khiển',
    '登录后，在首页可以看到你的 <b>SendKey</b>':
        'Đăng nhập xong sẽ thấy <b>SendKey</b> của bạn ở trang chủ',
    '如果没有显示，点击「Key & API」查看':
        'Nếu không thấy, bấm "Key & API" để xem',
    '复制这个 SendKey':
        'Sao chép SendKey này',
    '找到「Server酱·Turbo版」通知，开启开关':
        'Tìm thông báo "Server酱·Turbo" và bật công tắc',
    '第 4 步：关注公众号接收消息':
        'Bước 4: Theo dõi tài khoản công khai để nhận tin',
    '微信搜索公众号「方糖」或扫描官网二维码':
        'Tìm tài khoản công khai "方糖" trên WeChat hoặc quét mã QR ở trang chủ',
    '关注后即可在微信接收推送消息':
        'Theo dõi xong là nhận được thông báo trong WeChat',
    '<div class="tip">💡 <b>提示</b>：免费版每天有发送次数限制，如需更多次数可付费升级。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Bản miễn phí giới hạn số lần gửi mỗi ngày, cần nhiều hơn thì trả phí để nâng cấp.</div>',
    'Q：发送测试后微信没收到？':
        'Hỏi: Gửi thử xong mà WeChat không nhận được?',
    'A：请确保已关注「方糖」公众号，并检查 SendKey 是否正确。':
        'Đáp: Hãy chắc chắn đã theo dõi tài khoản công khai "方糖" và kiểm tra SendKey có đúng không.',
    'Q：提示发送失败？':
        'Hỏi: Báo gửi thất bại?',
    'A：可能是达到每日发送上限，请登录官网查看配额。':
        'Đáp: Có thể đã hết số lần gửi trong ngày, hãy đăng nhập trang chủ để xem hạn mức.',
    '<a href="https://sct.ftqq.com/">Server酱 Turbo版官网</a>':
        '<a href="https://sct.ftqq.com/">Trang chủ Server酱 Turbo</a>',
    '一、什么是 Bark？':
        '1. Bark là gì?',
    'Bark 是一款 iOS 端的推送通知工具，通过简单的 API 调用即可将消息推送到你的 iPhone 或 iPad 上。':
        'Bark là công cụ nhận thông báo trên iOS, chỉ cần gọi API đơn giản là gửi được tin tới iPhone hoặc iPad của bạn.',
    '第 1 步：下载 Bark APP':
        'Bước 1: Tải ứng dụng Bark',
    '在 App Store 搜索「Bark」并下载安装':
        'Tìm "Bark" trên App Store rồi tải và cài',
    '打开 APP，允许通知权限':
        'Mở ứng dụng, cho phép quyền thông báo',
    '第 2 步：获取推送密钥':
        'Bước 2: Lấy khóa thông báo',
    '打开 Bark APP':
        'Mở ứng dụng Bark',
    '首页会显示你的 <b>推送密钥</b>（一串字母和数字）':
        'Trang chủ sẽ hiện <b>khóa thông báo</b> của bạn (một dãy chữ và số)',
    '点击「复制」按钮复制这个密钥':
        'Bấm nút "Sao chép" (复制) để sao chép khóa này',
    '找到「Bark」通知，开启开关':
        'Tìm thông báo "Bark" và bật công tắc',
    '点击「推送密钥」右侧的「修改」按钮，粘贴刚才复制的密钥':
        'Bấm nút "Sửa" bên phải "Khóa thông báo", dán khóa vừa sao chép',
    '<div class="tip">💡 <b>提示</b>：Bark 仅支持 iOS 设备。如果你使用的是 Android 手机，请选择其他推送方式。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Bark chỉ hỗ trợ thiết bị iOS. Nếu bạn dùng điện thoại Android, hãy chọn kênh khác.</div>',
    '三、可选配置说明':
        '3. Các mục cấu hình không bắt buộc',
    '<b>分组名</b>：对通知进行分组显示':
        '<b>Tên nhóm</b>: gom thông báo theo nhóm',
    '<b>提示音</b>：自定义通知提示音（可在 Bark APP 中查看可用音效）':
        '<b>Âm báo</b>: đổi âm thanh thông báo (xem các âm có sẵn trong ứng dụng Bark)',
    '<b>跳转链接</b>：点击通知后跳转的网址':
        '<b>Liên kết chuyển tới</b>: trang web mở ra khi bấm vào thông báo',
    '<b>服务地址</b>：如果你自建了 Bark 服务端，可以在此填写':
        '<b>Địa chỉ dịch vụ</b>: điền vào đây nếu bạn tự dựng máy chủ Bark',
    'Q：发送测试后 iPhone 没收到？':
        'Hỏi: Gửi thử xong mà iPhone không nhận được?',
    'A：请检查：':
        'Đáp: Hãy kiểm tra:',
    'Bark APP 的通知权限是否开启':
        'Quyền thông báo của ứng dụng Bark đã bật chưa',
    '手机是否开启了勿扰模式':
        'Điện thoại có đang bật chế độ Không làm phiền không',
    '推送密钥是否复制正确':
        'Đã sao chép đúng khóa thông báo chưa',
    '五、参考链接':
        '5. Liên kết tham khảo',
    '<a href="https://bark.day/">Bark 官网</a>':
        '<a href="https://bark.day/">Trang chủ Bark</a>',
    '一、什么是企业微信应用？':
        '1. Ứng dụng WeCom là gì?',
    '企业微信应用可以通过企业微信 API 向指定用户或全员发送应用消息。相比机器人方式，功能更强大。':
        'Ứng dụng WeCom gửi tin ứng dụng tới người dùng chỉ định hoặc tất cả mọi người qua API WeCom. Mạnh hơn so với dùng bot.',
    '第 1 步：创建自建应用':
        'Bước 1: Tạo ứng dụng tự dựng',
    '登录 <a href="https://work.weixin.qq.com/">企业微信管理后台</a>':
        'Đăng nhập <a href="https://work.weixin.qq.com/">trang quản trị WeCom</a>',
    '进入「应用管理」→「自建」':
        'Vào "Quản lý ứng dụng" (应用管理) → "Tự dựng" (自建)',
    '点击「创建应用」':
        'Bấm "Tạo ứng dụng" (创建应用)',
    '填写应用名称和 Logo':
        'Điền tên ứng dụng và logo',
    '设置可见范围（选择接收通知的人员）':
        'Đặt phạm vi hiển thị (chọn người nhận thông báo)',
    '创建完成后记录 <b>AgentId</b>':
        'Tạo xong thì ghi lại <b>AgentId</b>',
    '第 2 步：获取企业 ID 和应用密钥':
        'Bước 2: Lấy ID doanh nghiệp và khóa bí mật ứng dụng',
    '在管理后台「我的企业」→「企业信息」中获取 <b>企业 ID</b>':
        'Trong trang quản trị, vào "Doanh nghiệp của tôi" (我的企业) → "Thông tin doanh nghiệp" (企业信息) để lấy <b>ID doanh nghiệp</b>',
    '在应用详情页获取 <b>Secret</b>（应用密钥）':
        'Lấy <b>Secret</b> (khóa bí mật ứng dụng) ở trang chi tiết ứng dụng',
    '找到「企业微信应用」通知，开启开关':
        'Tìm thông báo "Ứng dụng WeCom" và bật công tắc',
    '依次填入：企业 ID、应用密钥、AgentId':
        'Điền lần lượt: ID doanh nghiệp, khóa bí mật ứng dụng, AgentId',
    '接收用户填 <code>@all</code> 表示全员，或填指定用户 ID':
        'Người nhận điền <code>@all</code> để gửi cho tất cả, hoặc điền ID người dùng cụ thể',
    'Q：提示 IP 不在白名单？':
        'Hỏi: Báo IP không có trong danh sách cho phép?',
    'A：在应用设置中添加服务器的公网 IP 到白名单。如果无法获取公网 IP，可以使用「自定义 API 地址」通过反代绕过。':
        'Đáp: Thêm IP công cộng của máy chủ vào danh sách cho phép trong cài đặt ứng dụng. Nếu không lấy được IP công cộng, có thể dùng "Địa chỉ API tùy chỉnh" để đi qua proxy ngược.',
    '一、什么是 Pushplus？':
        '1. Pushplus là gì?',
    'Pushplus 是一个消息推送平台，支持将消息推送到微信、邮箱、短信等多种渠道。':
        'Pushplus là nền tảng gửi thông báo, hỗ trợ gửi tới WeChat, email, SMS và nhiều kênh khác.',
    '访问 <a href="https://www.pushplus.plus/">Pushplus 官网</a>':
        'Vào <a href="https://www.pushplus.plus/">trang chủ Pushplus</a>',
    '使用微信扫码登录':
        'Dùng WeChat quét mã để đăng nhập',
    '第 2 步：获取 Token':
        'Bước 2: Lấy Token',
    '在控制台首页可以看到你的 <b>Token</b>':
        '<b>Token</b> của bạn nằm ở trang chủ bảng điều khiển',
    '点击「复制」按钮复制这个 Token':
        'Bấm nút "Sao chép" (复制) để sao chép Token này',
    '第 3 步：关注公众号':
        'Bước 3: Theo dõi tài khoản công khai',
    '微信搜索「pushplus推送加」公众号':
        'Tìm tài khoản công khai "pushplus推送加" trên WeChat',
    '关注公众号以接收推送消息':
        'Theo dõi tài khoản đó để nhận thông báo',
    '第 4 步：配置到 March7thAssistant':
        'Bước 4: Cấu hình vào March7thAssistant',
    '找到「Pushplus」通知，开启开关':
        'Tìm thông báo "Pushplus" và bật công tắc',
    '点击「推送令牌」右侧的「修改」按钮，粘贴 Token':
        'Bấm nút "Sửa" bên phải "Token thông báo", dán Token vào',
    '<div class="tip">💡 <b>提示</b>：免费版每天有发送次数限制，可在官网查看详细配额。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Bản miễn phí giới hạn số lần gửi mỗi ngày, xem hạn mức chi tiết ở trang chủ.</div>',
    'Q：微信收不到通知？':
        'Hỏi: WeChat không nhận được thông báo?',
    'A：请确保已关注「pushplus推送加」公众号，并在公众号内绑定账号。':
        'Đáp: Hãy chắc chắn đã theo dõi tài khoản công khai "pushplus推送加" và đã liên kết tài khoản trong đó.',
    '一、什么是 Discord Webhook？':
        '1. Discord Webhook là gì?',
    'Discord Webhook 可以让你的服务器频道自动接收消息通知，无需创建机器人。':
        'Discord Webhook giúp kênh trong máy chủ của bạn tự nhận thông báo mà không cần tạo bot.',
    '第 1 步：创建 Webhook':
        'Bước 1: Tạo Webhook',
    '打开 Discord，进入你的服务器':
        'Mở Discord, vào máy chủ của bạn',
    '右键点击要接收通知的频道':
        'Bấm chuột phải vào kênh muốn nhận thông báo',
    '选择「编辑频道」':
        'Chọn "Chỉnh sửa kênh"',
    '点击左侧的「整合」':
        'Bấm "Tích hợp" ở bên trái',
    '点击「Webhook」→「新建 Webhook」':
        'Bấm "Webhook" → "Webhook mới"',
    '设置 Webhook 名称和头像':
        'Đặt tên và ảnh đại diện cho Webhook',
    '点击「复制 Webhook 地址」':
        'Bấm "Sao chép URL Webhook"',
    '找到「Discord」通知，开启开关':
        'Tìm thông báo "Discord" và bật công tắc',
    '<div class="tip">💡 <b>提示</b>：Webhook 地址格式类似 <code>https://discord.com/api/webhooks/xxx/xxx</code></div>':
        '<div class="tip">💡 <b>Mẹo</b>: Địa chỉ Webhook có dạng <code>https://discord.com/api/webhooks/xxx/xxx</code></div>',
    '三、可选配置':
        '3. Cấu hình không bắt buộc',
    '<b>显示用户名</b>：自定义消息显示的用户名':
        '<b>Tên hiển thị</b>: tên người gửi hiện trên tin nhắn',
    '<b>头像地址</b>：自定义消息头像的图片 URL':
        '<b>Địa chỉ ảnh đại diện</b>: URL ảnh đại diện hiện trên tin nhắn',
    '<b>消息颜色</b>：嵌入消息的侧边颜色（十六进制，如 0x3498db）':
        '<b>Màu tin nhắn</b>: màu cạnh bên của tin nhắn nhúng (mã hex, ví dụ 0x3498db)',
    '一、什么是 MeoW？':
        '1. MeoW là gì?',
    'MeoW 是一款专为 HarmonyOS NEXT 设备设计的推送服务。':
        'MeoW là dịch vụ gửi thông báo dành riêng cho thiết bị HarmonyOS NEXT.',
    '第 1 步：下载 MeoW APP':
        'Bước 1: Tải ứng dụng MeoW',
    '在鸿蒙应用市场搜索「MeoW」并下载':
        'Tìm "MeoW" trên kho ứng dụng HarmonyOS rồi tải về',
    '记住你在 APP 中设置的昵称':
        'Nhớ biệt danh bạn đặt trong ứng dụng',
    '找到「MeoW」通知，开启开关':
        'Tìm thông báo "MeoW" và bật công tắc',
    '点击「昵称」右侧的「修改」按钮，填入你的 MeoW 昵称':
        'Bấm nút "Sửa" bên phải "Biệt danh", điền biệt danh MeoW của bạn',
    '<div class="tip">💡 <b>提示</b>：MeoW 仅支持 HarmonyOS NEXT 设备。其他设备请选择其他推送方式。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: MeoW chỉ hỗ trợ thiết bị HarmonyOS NEXT. Thiết bị khác hãy chọn kênh khác.</div>',
    '一、什么是 Gotify？':
        '1. Gotify là gì?',
    'Gotify 是一个自托管的推送通知服务器，适合有自己服务器的用户。你需要自己部署 Gotify 服务端。':
        'Gotify là máy chủ thông báo tự dựng, hợp với người có máy chủ riêng. Bạn phải tự cài máy chủ Gotify.',
    '二、部署 Gotify 服务端（如果已有服务端可跳过）':
        '2. Cài máy chủ Gotify (đã có thì bỏ qua)',
    '<b>使用 Docker 部署（推荐）：</b>':
        '<b>Cài bằng Docker (nên dùng):</b>',
    '确保服务器已安装 Docker':
        'Đảm bảo máy chủ đã cài Docker',
    '运行命令：<code>docker run -d --name gotify -p 8080:80 gotify/server</code>':
        'Chạy lệnh: <code>docker run -d --name gotify -p 8080:80 gotify/server</code>',
    '访问 <code>http://你的服务器IP:8080</code>':
        'Vào <code>http://IP-máy-chủ:8080</code>',
    '默认管理员账号：admin / admin':
        'Tài khoản quản trị mặc định: admin / admin',
    '登录后请立即修改密码':
        'Đăng nhập xong hãy đổi mật khẩu ngay',
    '三、配置步骤':
        '3. Các bước cấu hình',
    '第 1 步：创建应用':
        'Bước 1: Tạo ứng dụng',
    '登录 Gotify 管理界面':
        'Đăng nhập trang quản lý Gotify',
    '点击「Apps」标签':
        'Bấm thẻ "Apps"',
    '点击「Create Application」':
        'Bấm "Create Application"',
    '填写应用名称（如：March7thAssistant）':
        'Điền tên ứng dụng (ví dụ: March7thAssistant)',
    '创建后会显示 <b>Token</b>，复制它':
        'Tạo xong sẽ hiện <b>Token</b>, hãy sao chép',
    '找到「Gotify」通知，开启开关':
        'Tìm thông báo "Gotify" và bật công tắc',
    '<b>服务地址</b>：你的 Gotify 服务器地址（如 http://192.168.1.100:8080）':
        '<b>Địa chỉ dịch vụ</b>: địa chỉ máy chủ Gotify của bạn (ví dụ http://192.168.1.100:8080)',
    '<b>访问令牌</b>：刚才创建的应用 Token':
        '<b>Token truy cập</b>: Token của ứng dụng vừa tạo',
    '<div class="tip">💡 <b>提示</b>：Gotify 有 Android 客户端，可以在 Google Play 下载。iOS 用户可以使用 Web 推送。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Gotify có ứng dụng Android, tải trên Google Play. Người dùng iOS có thể dùng thông báo web.</div>',
    '一、什么是 KOOK？':
        '1. KOOK là gì?',
    'KOOK（原开黑啦）是一款游戏语音社交软件，支持机器人推送通知。':
        'KOOK (trước đây là 开黑啦) là ứng dụng trò chuyện thoại cho game thủ, hỗ trợ gửi thông báo qua bot.',
    '第 1 步：创建 KOOK 机器人':
        'Bước 1: Tạo bot KOOK',
    '访问 <a href="https://developer.kookapp.cn/">KOOK 开发者平台</a>':
        'Vào <a href="https://developer.kookapp.cn/">trang nhà phát triển KOOK</a>',
    '登录你的 KOOK 账号':
        'Đăng nhập tài khoản KOOK của bạn',
    '点击「新建应用」':
        'Bấm "Tạo ứng dụng mới" (新建应用)',
    '填写应用名称，选择图标':
        'Điền tên ứng dụng, chọn biểu tượng',
    '在「机器人」页面开启「机器人」功能':
        'Ở trang "Bot" (机器人), bật chức năng "Bot"',
    '复制 <b>Token</b>（在「机器人」页面）':
        'Sao chép <b>Token</b> (ở trang "Bot")',
    '第 2 步：邀请机器人到服务器':
        'Bước 2: Mời bot vào máy chủ',
    '在应用详情页，点击「邀请链接」':
        'Ở trang chi tiết ứng dụng, bấm "Liên kết mời" (邀请链接)',
    '选择你要添加机器人的服务器':
        'Chọn máy chủ muốn thêm bot',
    '完成授权':
        'Hoàn tất cấp quyền',
    '第 3 步：获取目标 ID':
        'Bước 3: Lấy ID đích',
    '如果要私聊：在 KOOK 设置中获取你的用户 ID':
        'Nếu muốn chat riêng: lấy ID người dùng của bạn trong cài đặt KOOK',
    '如果要频道消息：右键点击频道 → 复制 ID（需开启开发者模式）':
        'Nếu muốn gửi vào kênh: bấm chuột phải vào kênh → Sao chép ID (phải bật chế độ nhà phát triển)',
    '找到「KOOK」通知，开启开关':
        'Tìm thông báo "KOOK" và bật công tắc',
    '填写 Token 和目标 ID':
        'Điền Token và ID đích',
    '聊天类型：1 为私聊，9 为频道':
        'Loại chat: 1 là chat riêng, 9 là kênh',
    '一、什么是 Qmsg？':
        '1. Qmsg là gì?',
    'Qmsg 酱是一个基于 QQ 的消息推送服务，可以把程序通知发送到指定 QQ 或群聊场景。':
        'Qmsg酱 là dịch vụ gửi thông báo qua QQ, gửi được thông báo của chương trình tới số QQ hoặc nhóm chỉ định.',
    '第 1 步：注册并获取 Key':
        'Bước 1: Đăng ký và lấy Key',
    '访问 <a href="https://qmsg.zendee.cn/">Qmsg 酱官网</a>':
        'Vào <a href="https://qmsg.zendee.cn/">trang chủ Qmsg酱</a>',
    '登录或注册账号后，进入控制台':
        'Đăng nhập hoặc đăng ký xong thì vào bảng điều khiển',
    '创建或查看你的推送 Key，并复制保存':
        'Tạo hoặc xem Key thông báo của bạn, rồi sao chép lưu lại',
    '第 2 步：确认接收目标':
        'Bước 2: Xác nhận nơi nhận',
    '默认情况下，消息会发送到该 Key 绑定的 QQ':
        'Mặc định tin nhắn được gửi tới số QQ liên kết với Key đó',
    '如果需要发送给其他 QQ，可额外填写「QQ 号」参数':
        'Nếu cần gửi cho số QQ khác, điền thêm tham số "Số QQ"',
    '如需群发等其他能力，可按实际需要填写「发送模式」':
        'Nếu cần gửi vào nhóm hoặc cách khác, điền "Chế độ gửi" theo nhu cầu',
    '找到「Qmsg」通知，开启开关':
        'Tìm thông báo "Qmsg" và bật công tắc',
    '点击「推送密钥」右侧的「修改」按钮，粘贴获取的 Key':
        'Bấm nút "Sửa" bên phải "Khóa thông báo", dán Key vừa lấy',
    '如有需要，填写「QQ 号」和「发送模式」':
        'Nếu cần, điền "Số QQ" và "Chế độ gửi"',
    '<div class="tip">💡 <b>提示</b>：如果只给当前 Key 绑定的默认 QQ 发送消息，通常只需要填写 Key 即可。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Nếu chỉ gửi cho số QQ mặc định liên kết với Key hiện tại thì thường chỉ cần điền Key.</div>',
    '三、参考链接':
        '3. Liên kết tham khảo',
    '<a href="https://qmsg.zendee.cn/api.html">Qmsg 酱接口文档</a>':
        '<a href="https://qmsg.zendee.cn/api.html">Tài liệu API Qmsg酱</a>',
    '一、什么是 Matrix？':
        '1. Matrix là gì?',
    'Matrix 是一个开放的去中心化通讯协议，支持端到端加密。你可以使用 Element 等客户端来接收通知。':
        'Matrix là giao thức nhắn tin mở, phi tập trung, hỗ trợ mã hóa đầu cuối. Bạn có thể nhận thông báo bằng ứng dụng như Element.',
    '第 1 步：注册 Matrix 账号':
        'Bước 1: Đăng ký tài khoản Matrix',
    '访问 <a href="https://app.element.io/">Element Web</a> 或下载 Element 客户端':
        'Vào <a href="https://app.element.io/">Element Web</a> hoặc tải ứng dụng Element',
    '点击「创建账号」注册一个新账号':
        'Bấm "Tạo tài khoản" (Create account) để đăng ký tài khoản mới',
    '选择一个服务器（推荐 matrix.org）':
        'Chọn một máy chủ (nên dùng matrix.org)',
    '完成注册并登录':
        'Đăng ký xong thì đăng nhập',
    '第 2 步：创建房间':
        'Bước 2: Tạo phòng',
    '登录后，点击左侧的「+」创建新房间':
        'Đăng nhập xong, bấm "+" ở bên trái để tạo phòng mới',
    '设置房间名称（如：通知接收）':
        'Đặt tên phòng (ví dụ: Nhận thông báo)',
    '将房间设置为「私密」':
        'Đặt phòng thành "Riêng tư" (Private)',
    '创建完成后，点击房间名称 →「设置」→「高级」':
        'Tạo xong, bấm tên phòng → "Cài đặt" (Settings) → "Nâng cao" (Advanced)',
    '复制「内部房间 ID」（格式类似：<code>!abc123:matrix.org</code>）':
        'Sao chép "ID phòng nội bộ" (Internal room ID, có dạng: <code>!abc123:matrix.org</code>)',
    '第 3 步：获取 Access Token':
        'Bước 3: Lấy Access Token',
    '在 Element 中，点击右上角头像 →「所有设置」':
        'Trong Element, bấm ảnh đại diện ở góc trên → "Tất cả cài đặt" (All settings)',
    '点击「帮助 & 关于」':
        'Bấm "Trợ giúp & Giới thiệu" (Help & About)',
    '向下滚动找到「访问令牌」':
        'Cuộn xuống tìm "Token truy cập" (Access Token)',
    '点击「生成新令牌」并复制':
        'Bấm tạo token mới rồi sao chép',
    '第 4 步：获取设备 ID':
        'Bước 4: Lấy ID thiết bị',
    '在同一页面中，找到「会话 ID」或「设备 ID」':
        'Cũng ở trang đó, tìm "ID phiên" (Session ID) hoặc "ID thiết bị" (Device ID)',
    '复制这个 ID（通常是 10 位大写字母或数字）':
        'Sao chép ID này (thường là 10 chữ cái in hoa hoặc chữ số)',
    '第 5 步：配置到 March7thAssistant':
        'Bước 5: Cấu hình vào March7thAssistant',
    '找到 Matrix 通知，开启开关':
        'Tìm thông báo Matrix và bật công tắc',
    '依次填入服务器地址、设备 ID、用户 ID、访问令牌、房间 ID':
        'Điền lần lượt địa chỉ máy chủ, ID thiết bị, ID người dùng, Token truy cập, ID phòng',
    '<div class="tip">💡 <b>提示</b>：用户 ID 格式为 <code>@username:server.org</code>，可以在「设置」→「常规」中查看。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: ID người dùng có dạng <code>@username:server.org</code>, xem trong "Cài đặt" → "Chung" (General).</div>',
    'A：Access Token 可能已过期，请重新生成一个。':
        'Đáp: Access Token có thể đã hết hạn, hãy tạo cái mới.',
    'Q：消息发送成功但收不到？':
        'Hỏi: Báo gửi thành công nhưng không nhận được?',
    'A：确保你已经加入了目标房间，并且房间 ID 格式正确（以 ! 开头）。':
        'Đáp: Hãy chắc chắn bạn đã vào phòng cần nhận và ID phòng đúng định dạng (bắt đầu bằng !).',
    '<a href="https://element.io/">Element 官网</a>':
        '<a href="https://element.io/">Trang chủ Element</a>',
    '一、什么是 Pushdeer？':
        '1. Pushdeer là gì?',
    'Pushdeer 是一个开源的推送服务，支持 iOS 和 Android。可以使用官方服务或自建服务。':
        'Pushdeer là dịch vụ thông báo mã nguồn mở, hỗ trợ iOS và Android. Có thể dùng dịch vụ chính thức hoặc tự dựng.',
    '第 1 步：下载 Pushdeer APP':
        'Bước 1: Tải ứng dụng Pushdeer',
    'iOS 用户在 App Store 搜索「Pushdeer」下载':
        'Người dùng iOS tìm "Pushdeer" trên App Store để tải',
    'Android 用户访问 <a href="https://github.com/easychen/pushdeer/releases">GitHub Releases</a> 下载':
        'Người dùng Android vào <a href="https://github.com/easychen/pushdeer/releases">GitHub Releases</a> để tải',
    '打开 APP 并登录':
        'Mở ứng dụng và đăng nhập',
    '打开 Pushdeer APP':
        'Mở ứng dụng Pushdeer',
    '进入「Key」页面':
        'Vào trang "Key"',
    '点击「生成新 Key」或复制已有的 Key':
        'Bấm "Tạo Key mới" (生成新 Key) hoặc sao chép Key có sẵn',
    '这就是你的推送 Token':
        'Đây chính là Token thông báo của bạn',
    '找到「Pushdeer」通知，开启开关':
        'Tìm thông báo "Pushdeer" và bật công tắc',
    '<div class="tip">💡 <b>提示</b>：如果使用自建服务，需要填写「服务地址」。</div>':
        '<div class="tip">💡 <b>Mẹo</b>: Nếu dùng dịch vụ tự dựng thì phải điền "Địa chỉ dịch vụ".</div>',
    '<b>重要提示</b>：Go-cqhttp 项目已于 2023 年停止维护，不再推荐使用。建议改用 <b>OneBot</b> 配合 Lagrange 或 NapCat。':
        '<b>Quan trọng</b>: Go-cqhttp đã ngừng phát triển từ năm 2023, không nên dùng nữa. Nên chuyển sang <b>OneBot</b> cùng Lagrange hoặc NapCat.',
    '一、什么是 Go-cqhttp？':
        '1. Go-cqhttp là gì?',
    'Go-cqhttp 是一个基于 Mirai 的 QQ 机器人框架，曾经是最流行的 QQ 机器人方案之一。由于项目已停止维护，建议迁移到 OneBot 方案。':
        'Go-cqhttp là khung bot QQ dựa trên Mirai, từng là một trong những giải pháp bot QQ phổ biến nhất. Vì dự án đã ngừng phát triển, nên chuyển sang OneBot.',
    '二、如果仍在使用，配置步骤如下':
        '2. Nếu vẫn đang dùng, cấu hình như sau',
    '第 1 步：确保 Go-cqhttp 正在运行':
        'Bước 1: Đảm bảo Go-cqhttp đang chạy',
    'Go-cqhttp 服务端必须正在运行':
        'Máy chủ Go-cqhttp phải đang chạy',
    '已配置好 HTTP 服务端口':
        'Đã cấu hình cổng dịch vụ HTTP',
    '找到「Go-cqhttp」通知，开启开关':
        'Tìm thông báo "Go-cqhttp" và bật công tắc',
    '<b>服务地址</b>：Go-cqhttp 的 HTTP 端点（如 http://127.0.0.1:5700）':
        '<b>Địa chỉ dịch vụ</b>: địa chỉ HTTP của Go-cqhttp (ví dụ http://127.0.0.1:5700)',
    '<b>消息类型</b>：private（私聊）或 group（群聊）':
        '<b>Loại tin nhắn</b>: private (chat riêng) hoặc group (chat nhóm)',
    '<b>用户 ID</b>：私聊时填写 QQ 号':
        '<b>ID người dùng</b>: điền số QQ khi chat riêng',
    '<b>群组 ID</b>：群聊时填写群号':
        '<b>ID nhóm</b>: điền số nhóm khi chat nhóm',
    '三、建议迁移':
        '3. Nên chuyển đổi',
    '由于 Go-cqhttp 已停止维护，建议迁移到以下方案：':
        'Vì Go-cqhttp đã ngừng phát triển, nên chuyển sang một trong các giải pháp sau:',
    '<b>Lagrange.Core</b>：持续维护，兼容性好':
        '<b>Lagrange.Core</b>: vẫn được duy trì, tương thích tốt',
    '<b>NapCatQQ</b>：基于新版 QQ 协议':
        '<b>NapCatQQ</b>: dựa trên giao thức QQ mới',
    '迁移后在本软件中选择「OneBot」推送方式即可。':
        'Chuyển xong thì chọn cách gửi "OneBot" trong phần mềm này là được.',
    '一、什么是 Webhook？':
        '1. Webhook là gì?',
    'Webhook 是一种通用的 HTTP 回调方式，可以将通知发送到任何支持 HTTP 请求的服务。适合高级用户或需要对接自定义服务的场景。':
        'Webhook là cách gọi HTTP dùng chung, gửi được thông báo tới mọi dịch vụ nhận yêu cầu HTTP. Hợp với người dùng nâng cao hoặc cần kết nối dịch vụ riêng.',
    '二、基本概念':
        '2. Khái niệm cơ bản',
    '<b>接收地址</b>：你要发送通知的目标 URL':
        '<b>Địa chỉ nhận</b>: URL bạn muốn gửi thông báo tới',
    '<b>请求方法</b>：通常是 POST（创建数据）或 GET（获取数据）':
        '<b>Phương thức yêu cầu</b>: thường là POST (tạo dữ liệu) hoặc GET (lấy dữ liệu)',
    '<b>请求头</b>：附加的 HTTP 头信息，用于认证等':
        '<b>Header yêu cầu</b>: thông tin header HTTP kèm theo, dùng để xác thực v.v.',
    '<b>请求体</b>：发送的数据内容':
        '<b>Body yêu cầu</b>: nội dung dữ liệu gửi đi',
    '第 1 步：准备接收端':
        'Bước 1: Chuẩn bị bên nhận',
    '你需要有一个能够接收 HTTP 请求的服务，例如：':
        'Bạn cần có một dịch vụ nhận được yêu cầu HTTP, ví dụ:',
    '自建服务器 API':
        'API trên máy chủ tự dựng',
    '其他支持 Webhook 的服务':
        'Dịch vụ khác có hỗ trợ Webhook',
    '找到「Webhook」通知，开启开关':
        'Tìm thông báo "Webhook" và bật công tắc',
    '<b>接收地址</b>：你的 Webhook 接收 URL':
        '<b>Địa chỉ nhận</b>: URL nhận Webhook của bạn',
    '<b>请求方法</b>：默认 POST，通常不需要修改':
        '<b>Phương thức yêu cầu</b>: mặc định POST, thường không cần sửa',
    '<b>请求头</b>：如需认证，填入 JSON 格式的请求头':
        '<b>Header yêu cầu</b>: nếu cần xác thực, điền header ở định dạng JSON',
    '<b>请求体</b>：自定义发送的数据模板':
        '<b>Body yêu cầu</b>: mẫu dữ liệu gửi đi do bạn tự đặt',
    '四、占位符说明':
        '4. Giải thích biến thay thế',
    '<tr><th>占位符</th><th>说明</th></tr>':
        '<tr><th>Biến</th><th>Ý nghĩa</th></tr>',
    '<tr><td><code>{title}</code></td><td>通知标题</td></tr>':
        '<tr><td><code>{title}</code></td><td>Tiêu đề thông báo</td></tr>',
    '<tr><td><code>{content}</code></td><td>通知内容</td></tr>':
        '<tr><td><code>{content}</code></td><td>Nội dung thông báo</td></tr>',
    '<tr><td><code>{image}</code></td><td>图片（Base64 编码）</td></tr>':
        '<tr><td><code>{image}</code></td><td>Ảnh (mã hóa Base64)</td></tr>',
    '五、示例配置':
        '5. Cấu hình mẫu',
    '请求头示例（JSON）：':
        'Header mẫu (JSON):',
    '请求体示例（JSON）：':
        'Body mẫu (JSON):',
    '一、什么是自定义通知？':
        '1. Thông báo tùy chỉnh là gì?',
    '自定义通知允许你完全自定义 HTTP 请求，适合对接不被内置支持的服务或 API。':
        'Thông báo tùy chỉnh cho phép bạn tự đặt toàn bộ yêu cầu HTTP, hợp để kết nối dịch vụ hoặc API chưa được hỗ trợ sẵn.',
    '第 1 步：了解目标 API':
        'Bước 1: Tìm hiểu API cần gọi',
    '首先需要了解你要对接的 API 的请求格式，包括：':
        'Trước tiên cần biết định dạng yêu cầu của API bạn muốn kết nối, gồm:',
    '请求地址':
        'Địa chỉ yêu cầu',
    '请求方法（GET 或 POST）':
        'Phương thức yêu cầu (GET hoặc POST)',
    '数据格式（表单或 JSON）':
        'Định dạng dữ liệu (biểu mẫu hoặc JSON)',
    '是否需要认证':
        'Có cần xác thực không',
    '找到「自定义通知」，开启开关':
        'Tìm "Thông báo tùy chỉnh" và bật công tắc',
    '<b>请求地址</b>：API 端点 URL':
        '<b>Địa chỉ yêu cầu</b>: URL của API',
    '<b>请求方法</b>：get 或 post':
        '<b>Phương thức yêu cầu</b>: get hoặc post',
    '<b>数据类型</b>：data（表单）或 json':
        '<b>Kiểu dữ liệu</b>: data (biểu mẫu) hoặc json',
    '<b>数据模板</b>：请求体内容':
        '<b>Mẫu dữ liệu</b>: nội dung body yêu cầu',
    '三、占位符说明':
        '3. Giải thích biến thay thế',
    '<tr><td><code>{message}</code></td><td>通知标题和内容的组合</td></tr>':
        '<tr><td><code>{message}</code></td><td>Tiêu đề và nội dung thông báo ghép lại</td></tr>',
    '四、示例：对接 OneBot API':
        '4. Ví dụ: kết nối API OneBot',
    '请求地址：<code>http://127.0.0.1:3000/send_private_msg?user_id=123456</code>':
        'Địa chỉ yêu cầu: <code>http://127.0.0.1:3000/send_private_msg?user_id=123456</code>',
    '请求方法：<code>get</code>':
        'Phương thức yêu cầu: <code>get</code>',
    '数据类型：<code>data</code>':
        'Kiểu dữ liệu: <code>data</code>',
    '数据模板：<code>message={message}</code>':
        'Mẫu dữ liệu: <code>message={message}</code>',
}


def _translate_line(line):
    head, core, tail = _WRAP.fullmatch(line).groups()
    if bold := _BOLD.fullmatch(core):
        head, core, tail = head + "<b>", bold[1], "</b>" + tail
    return head + _LINES.get(core, core) + tail


def translate(html):
    return "\n".join(_translate_line(line) for line in html.split("\n"))


if __name__ == "__main__":
    from module.channel_tutorials import TUTORIALS

    missing = [line for html in TUTORIALS.values() for line in html.split("\n")
               if _CJK.search(line) and _translate_line(line) == line]
    print("\n".join(missing) or "ok")
    raise SystemExit(bool(missing))
