# Hướng dẫn sử dụng bản Android

<!--
Ghi chú bảo trì (không hiển thị trên trang): bản dịch tiếng Việt của Android.md. App Android hiện chỉ có giao diện tiếng Trung, nên tên nút được ghi kèm chữ Hán gốc trong ngoặc để người dùng dò theo.
-->

> **Lưu ý:** app Android hiện chỉ có giao diện Tiếng Trung giản thể. Trong tài liệu này, tên nút và mục trên app được ghi kèm chữ Hán gốc trong ngoặc, ví dụ "Bắt đầu (开始)", để bạn dò theo trên màn hình.

Trợ lý March 7th bản Android được cài thẳng trên điện thoại. Sau khi bắt đầu nhiệm vụ, game sẽ chạy trong một **màn hình ảo chạy nền không nhìn thấy được**, trợ lý thay bạn làm nhiệm vụ hằng ngày, Huấn luyện hằng ngày và Tiêu thể lực, trong lúc đó điện thoại vẫn nhắn tin, xem video bình thường.

Cả quá trình chỉ có ba bước: **cài app → cấp quyền theo hướng dẫn (chỉ một lần) → chọn nhiệm vụ rồi bấm bắt đầu**. Lần cài đặt đầu tiên mất khoảng 5～10 phút, sau đó mỗi lần chỉ cần bấm "Bắt đầu (开始)" là xong.

> Bản Android vẫn đang được hoàn thiện, khi chạy có thể gặp lỗi, chúng tôi sẽ dần cải thiện qua các bản cập nhật sau. Gặp lỗi thì bấm "Báo cáo sự cố (上报问题)" trong thông báo lỗi để gửi bản ghi của lượt này cho chúng tôi bằng một chạm, chi tiết xem mục "Gặp sự cố thì làm sao" bên dưới.

## Làm được gì

- **Hằng ngày (日常)** (khuyên dùng): làm một lượt mã đổi quà → Dư Âm Chiến Đấu → Tiêu thể lực → nhận phần thưởng → Huấn luyện hằng ngày. Một bước chưa xong thì các bước sau vẫn tiếp tục bình thường.
- **Huấn luyện hằng ngày (每日实训)**: làm bù các nhiệm vụ huấn luyện chưa xong, nhận điểm năng động và hộp quà.
- **Tiêu thể lực (清体力)**: tiêu Sức Mạnh Khai Phá vào phó bản bạn chọn, có thể kết hợp kế hoạch thể lực, mục tiêu bồi dưỡng, Sức Mạnh Khai Phá Dự Bị, Nhiên Liệu và nhân vật hỗ trợ.
- **Mã đổi quà (兑换码)**: một chạm lấy mã đổi quà mới nhất từ livestream, sự kiện rồi đổi lần lượt, cũng có thể tự điền.

"Nhận phần thưởng" gồm Ủy thác, thư, hỗ trợ, Huấn luyện hằng ngày, Vinh Dự Vô Danh, mã đổi quà và tin nhắn, có thể bật tắt từng mục trong cài đặt. Bật mã đổi quà thì trợ lý sẽ tự lấy mã mới nhất, khi đổi sẽ ghi đè nội dung trong clipboard của điện thoại.

Các nhiệm vụ khác như Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, càn quét bản đồ, Treasures Lightward, cùng các tính năng như tự chạy theo lịch hẹn giờ, gửi thông báo tới QQ / WeChat, hiện chỉ có [bản máy tính](/assets/docs/Tutorial_vi_VN.md) hỗ trợ. Bản Android mỗi lần cần bạn tự bấm "Bắt đầu (开始)".

## Chuẩn bị trước khi dùng

Đối chiếu mấy điều dưới đây trước, đủ hết rồi mới đọc tiếp:

- **Android 10 trở lên**, điện thoại hoặc máy tính bảng 64-bit (điện thoại mấy năm gần đây gần như đều là 64-bit). Phiên bản hệ thống xem ở "Cài đặt → Giới thiệu điện thoại".
  - "HarmonyOS NEXT" (HarmonyOS thuần) của Huawei không cài được ứng dụng Android, tạm thời không dùng được.
- **Đã cài Honkai: Star Rail server chính thức Trung Quốc, server Bilibili, server quốc tế hoặc Cloud Star Rail**, và đã tự mở một lần: đăng nhập tài khoản, tải xong tài nguyên (Cloud Star Rail không cần tải), đặt ngôn ngữ văn bản trong game là **Tiếng Trung giản thể**, vào được game và điều khiển nhân vật.
- **Cấp quyền được bằng Shizuku hoặc Root** (chọn một). Trợ lý cần nhờ chúng mới khởi động game ở nền và bấm thay bạn được:
  - **Android 11 trở lên**: khởi động Shizuku bằng "Gỡ lỗi không dây", **toàn bộ chỉ cần điện thoại**, cần kết nối Wi‑Fi.
  - **Android 10**: hệ thống không có gỡ lỗi không dây, khởi động Shizuku phải nối cáp với máy tính một lần, và **mỗi lần khởi động lại điện thoại đều phải nối máy tính để khởi động lại**.
  - Điện thoại đã Root (Magisk, KernelSU…) có thể dùng thẳng Root, không cần Shizuku.
- Chừa khoảng **150 MB** dung lượng để cài trợ lý.

> **Shizuku là gì?** Một công cụ miễn phí, mã nguồn mở, nhờ chức năng gỡ lỗi có sẵn của Android để ứng dụng thường có quyền cao hơn bình thường, **không cần Root và không sửa hệ thống**. Trợ lý có tích hợp sẵn gói cài Shizuku: Android 16 trở xuống dùng bản chính thức 13.6.0, Android 17 trở lên dùng bản tương thích 13.7.0 do thedjchi duy trì (nhánh bên thứ ba), bấm vài cái theo hướng dẫn là cài xong.

## Bước 1: Tải về và cài đặt

1. Mở [trang tải về chính thức](https://m7a.top/#download) bằng trình duyệt trên điện thoại, chọn "Điện thoại Android (安卓手机)", tải gói cài (APK, khoảng 150 MB) từ một kênh bất kỳ:
   - **Mirror酱**: tải tốc độ cao ở Trung Quốc, cần mua CDK, doanh thu chia với nhà phát triển.
   - **GitHub**: miễn phí, tên tệp là `March7thAssistant_full_android.apk`. Truy cập từ Trung Quốc đại lục có thể rất chậm, thậm chí không kết nối được.
2. Tải xong thì mở gói cài. Nếu hệ thống báo "không cho phép cài ứng dụng không rõ nguồn gốc", hãy cho phép trình duyệt (hoặc trình quản lý tệp) cài ứng dụng theo hướng dẫn, quay lại rồi bấm cài lần nữa.
3. Một số điện thoại sẽ báo "ứng dụng rủi ro", "chưa được kiểm tra", hoặc bị "chế độ thuần" (pure mode) chặn, đó là vì trợ lý không được tải từ cửa hàng ứng dụng. Xác nhận gói cài đến từ trang chính thức hoặc GitHub rồi cho phép cài theo hướng dẫn của hệ thống là được.
4. Nếu khi cài báo "Cài đặt thất bại", "Gói cài không chứa chứng chỉ nào", "Gói cài không có file chữ ký", nghĩa là gói cài tải chưa đủ hoặc bị hỏng khi tải (gói cài chính thức đều có chữ ký). Xóa file APK đã tải rồi tải lại; nếu lặp lại nhiều lần thì đổi trình duyệt hoặc mạng.

> Trợ lý March 7th hoàn toàn miễn phí, nếu bạn phải trả tiền để có nó, hãy hoàn tiền ngay và tố cáo người bán.

## Bước 2: Cấp quyền

Lần đầu mở trợ lý, trang chủ sẽ báo "Hãy cấp quyền trước (先完成授权)". Bấm "Đi cấp quyền (去完成授权)" ở dưới để vào "Hướng dẫn cấp quyền (权限引导)", chọn cách cấp quyền ở phía trên: **không có Root thì chọn Shizuku**, đã Root có thể chọn Root.

### Cách 1: Shizuku (không cần Root, khuyên dùng)

Trang hướng dẫn sẽ dẫn bạn làm lần lượt ba việc, xong một bước sẽ tự sang bước sau.

#### 1. Cài Shizuku

Bấm "Cài ngoại tuyến (离线安装)", dùng gói cài Shizuku mà trợ lý chọn theo phiên bản Android. Nếu hệ thống yêu cầu cấp quyền, cho phép trợ lý "cài ứng dụng không rõ nguồn gốc", quay lại rồi bấm "Cài ngoại tuyến (离线安装)" lần nữa. Cũng có thể bấm "Trang phát hành chính thức (官方发布页)" (Android 17 trở lên là "Trang phát hành bản tương thích (兼容版发布页)") để tự tải về cài. Trên Android 17, nếu đã có bản chính thức cũ mà không kết nối được, hoặc đang cài bản 13.5 trở về trước (mở game một lúc là dịch vụ dừng), hãy gỡ đi rồi cài bản tương thích, sau đó ghép đôi, khởi động và cấp quyền lại, chi tiết xem [hướng dẫn Shizuku](/assets/docs/Shizuku_vi_VN.md).

#### 2. Khởi động dịch vụ Shizuku

Trang hướng dẫn sẽ hiển thị cách tương ứng theo phiên bản hệ thống điện thoại của bạn ("本机是 Android ××，按下面的方式启动" — máy này là Android ××, khởi động theo cách dưới đây).

> **Cài lần đầu, hoặc làm theo mà bị kẹt?** [Hướng dẫn kích hoạt Shizuku](/assets/docs/Shizuku_vi_VN.md) giải thích từng bước theo hãng điện thoại (Xiaomi, vivo, OPPO, Honor, Huawei…) cách mở tùy chọn nhà phát triển, ghép đôi gỡ lỗi không dây và khởi động qua máy tính, đồng thời tổng hợp cách xử lý các lỗi thường gặp như ghép đôi thất bại, dịch vụ dừng.

**Android 11 trở lên (chỉ dùng điện thoại):**

1. **Mở tùy chọn nhà phát triển.** Vào "Cài đặt → Giới thiệu điện thoại", bấm liên tục "Số bản dựng" 7 lần, cho tới khi báo đã vào chế độ nhà phát triển. Vị trí ở mỗi hãng hơi khác: Xiaomi / Redmi bấm "Phiên bản OS" ở "Cài đặt → Thiết bị của tôi → Tất cả thông số" (hệ thống cũ là "Phiên bản MIUI"). Không tìm thấy thì có thể tìm "số bản dựng" trong ô tìm kiếm ở đầu Cài đặt.
2. **Bật gỡ lỗi không dây.** Kết nối Wi‑Fi, vào "Tùy chọn nhà phát triển" (vị trí thường gặp là "Cài đặt → Hệ thống → Tùy chọn nhà phát triển", Xiaomi ở "Cài đặt → Cài đặt bổ sung → Tùy chọn nhà phát triển"), bật "Gỡ lỗi không dây".
3. **Bắt đầu ghép đôi trong Shizuku.** Bấm "Mở Shizuku (打开 Shizuku)" trên trang hướng dẫn, ở mục "Khởi động qua gỡ lỗi không dây" bấm "Ghép đôi". Shizuku yêu cầu quyền thông báo thì hãy cho phép, mã ghép đôi phải được nhập trong thông báo của nó.
4. **Lấy mã ghép đôi.** Quay về "Tùy chọn nhà phát triển → Gỡ lỗi không dây", bấm "Ghép đôi thiết bị bằng mã ghép đôi", màn hình sẽ hiện mã ghép đôi gồm 6 chữ số.
5. **Nhập mã ghép đôi.** Kéo thanh thông báo từ đầu màn hình xuống, nhập 6 chữ số này vào thông báo của Shizuku. Báo ghép đôi thành công là được.
6. **Khởi động dịch vụ.** Quay lại Shizuku bấm "Khởi động", thấy "Đang chạy" là thành công.

Ghép đôi chỉ cần làm một lần. **Khởi động lại điện thoại thì Shizuku sẽ dừng**, lúc đó mở Shizuku bấm "Khởi động" lần nữa là được; nếu báo chưa bật gỡ lỗi không dây, hãy kết nối Wi‑Fi trước, vào tùy chọn nhà phát triển bật "Gỡ lỗi không dây" rồi khởi động.

**Android 10 (cần máy tính):**

1. Mở tùy chọn nhà phát triển (cách như trên), bật "Gỡ lỗi USB" trong "Tùy chọn nhà phát triển".
2. Nối điện thoại với máy tính bằng cáp, khi điện thoại hiện "Cho phép gỡ lỗi USB?", đánh dấu "Luôn cho phép" rồi bấm "OK".
3. Máy tính cần có adb: chưa có thì tải SDK Platform-Tools từ [trang chính thức của Android](https://developer.android.com/tools/releases/platform-tools) rồi giải nén (máy Windows chọn bản dành cho Windows).
4. Mở Shizuku, ở mục "Khởi động qua kết nối máy tính" bấm "Xem lệnh", mở dòng lệnh trong thư mục chứa Platform-Tools trên máy tính và chạy lệnh được hiển thị.
5. Shizuku hiện "Đang chạy" là có thể rút cáp.

Android 10 không có gỡ lỗi không dây, **mỗi lần khởi động lại điện thoại đều phải nối máy tính chạy lại một lần**.

#### 3. Cho phép trợ lý dùng Shizuku

Quay lại trợ lý, bấm "Cấp quyền (授权)", trong cửa sổ bật lên chọn "Luôn cho phép". Không có cửa sổ thì ở trang chủ Shizuku bấm "Đã cấp quyền cho X ứng dụng", tự bật công tắc của Trợ lý March 7th (三月七小助手).

Thấy "Quyền đã sẵn sàng (权限已就绪)" là xong, bấm "Về trang chủ (回到首页)".

### Cách 2: Root

Bấm "Kiểm tra Root (检查 Root)", trong cửa sổ bật lên của ứng dụng quản lý Root (như Magisk, KernelSU) cho phép Trợ lý March 7th dùng quyền superuser, báo "Đã có quyền Root (已获得 Root 权限)" là được. Không có phản ứng thì vào ứng dụng quản lý Root tự cho phép, rồi bấm "Kiểm tra Root (检查 Root)" lần nữa. Gặp vấn đề thì chuyển sang dùng Shizuku.

## Bước 3: Chọn nhiệm vụ, bắt đầu chạy

1. Bấm "Nhiệm vụ (任务)" ở dưới, chọn một nhiệm vụ cần chạy. Lần đầu dùng khuyên chọn "Hằng ngày (日常)". Nếu chọn "Mã đổi quà (兑换码)", bấm "Lấy mã đổi quà mới nhất (获取最新兑换码)" bên dưới (cũng có thể tự điền), rồi bấm "Bắt đầu đổi (开始兑换)".
2. Ở "Cài đặt (设置)" bên dưới, điều chỉnh việc cần làm, ví dụ Tiêu thể lực cày phó bản nào ("Loại phó bản (副本类型)" và "Tên phó bản (副本名称)"), có dùng Sức Mạnh Khai Phá Dự Bị không. Bật "Bật mục tiêu bồi dưỡng (启用培养目标)" thì Tiêu thể lực và Dư Âm Chiến Đấu sẽ đọc mục tiêu bồi dưỡng trong game trước, chọn phó bản theo mục tiêu, không đọc được thì mới cày phó bản bạn chọn. Các cài đặt này dùng chung cho Hằng ngày, Huấn luyện hằng ngày và Tiêu thể lực, sửa một lần là được.
3. Nếu điện thoại cài server Bilibili, server quốc tế hoặc Cloud Star Rail, vào "Cài đặt → Game → Client game (设置 → 游戏 → 游戏客户端)" chọn bản tương ứng; cài đặt liên quan tới Cloud Star Rail xem mục "Dùng Cloud Star Rail" bên dưới.
4. Quay về "Trang chủ (首页)" bấm "Bắt đầu Hằng ngày (开始日常)" (chữ trên nút đổi theo nhiệm vụ đã chọn). Android 13 trở lên lần đầu bắt đầu sẽ hỏi có cho phép thông báo không, nên cho phép, như vậy có thể xem tiến độ trên thanh thông báo và dừng bất cứ lúc nào.
5. Tiếp theo giao cho March 7th:
   - Đầu tiên chuẩn bị môi trường chạy, thường chỉ vài giây.
   - Sau đó khởi động game, mất khoảng một đến hai phút. Trong lúc này **hình ảnh game sẽ lóe lên trên màn hình điện thoại vài giây**, đó là hiện tượng bình thường do màn hình đăng nhập gây ra, đừng chạm vào màn hình, nó sẽ tự quay về nền. Cloud Star Rail sẽ không lóe lên, nhưng có thể phải xếp hàng, trang chủ sẽ hiển thị thời gian chờ ước tính.
   - Game quay về màn hình ảo chạy nền rồi mới bắt đầu làm nhiệm vụ, lúc này điện thoại dùng bình thường được. Muốn xem trong game đang làm gì, có thể mở rộng "Hình ảnh game (游戏画面)" ở trang chủ.
6. Xong thì trang chủ hiện "Hằng ngày đã hoàn thành (日常已完成)", kết quả từng bước nằm trong "Kết quả lượt này (本轮结果)", chi tiết điểm năng động và phần thưởng ở trang "Nhật ký (日志)".

Muốn dừng giữa chừng, bấm "Dừng (停止)" ở trang chủ hoặc trên thanh thông báo. Trợ lý sẽ làm xong bước đang dở rồi mới dừng, sau đó giải phóng màn hình ảo.

> Nếu game dừng ở màn hình đăng nhập chờ bạn nhập tài khoản, trang chủ sẽ báo "Game đang chờ đăng nhập (游戏正在等待登录)". Hoàn tất đăng nhập trên màn hình điện thoại là được; không đăng nhập được thì bấm "Dừng (停止)" trước, tự mở game đăng nhập xong rồi bắt đầu lại.

## Dùng Cloud Star Rail

Nếu điện thoại cài Cloud Star Rail, vào "Cài đặt → Game → Client game (设置 → 游戏 → 游戏客户端)" chọn "Cloud Star Rail (云·星穹铁道)". Trước khi bắt đầu hãy tự mở nó một lần và đăng nhập tài khoản. Khi client chọn trong cài đặt không có trên điện thoại, hoặc máy đang cài bản khác, bấm bắt đầu thì trang chủ sẽ báo, bấm một cái là đổi sang bản đó (khi đổi server với nhiệm vụ "Mã đổi quà" sẽ xóa danh sách cũ trước, rồi vào trang nhiệm vụ để lấy lại hoặc điền lại).

Chọn xong, mục "Game (游戏)" sẽ có thêm ba mục:

- "Dùng thời lượng trả phí (使用付费时长)": khi xếp hàng dùng thời lượng Nebula Coin để đi đường nhanh, hết thời lượng miễn phí cũng sẽ tiếp tục tiêu thời lượng Nebula Coin. Mặc định tắt, trước khi bật sẽ xác nhận lại một lần.
- "Thời gian xếp hàng tối đa (最长排队时间)": xếp hàng quá thời gian này thì dừng lượt này, mặc định 60 phút. Khi xếp hàng, trang chủ sẽ hiển thị thời gian chờ ước tính.
- "Cho phép dùng dữ liệu di động (允许使用移动数据)": khi điện thoại không kết nối Wi‑Fi, Cloud Star Rail sẽ báo đang dùng dữ liệu di động. Mặc định tắt, lúc đó trợ lý sẽ dừng lượt này; bật lên thì tiếp tục chơi bằng dữ liệu di động. Game đám mây khá tốn dữ liệu, nên dùng khi có Wi‑Fi.

Trong lúc chạy sẽ tiêu thời lượng game đám mây. Sau mỗi lượt, kể cả khi dừng giữa chừng hoặc gặp lỗi, trợ lý đều sẽ thoát game đám mây và đóng Cloud Star Rail, không để nó tiếp tục chiếm thời lượng.

## Lưu ý trong lúc chạy

- **Giữ màn hình mở khóa, đừng bấm nút nguồn.** Khóa màn hình hoặc tắt màn hình thì thao tác chạm không tới được game, nhiệm vụ sẽ bị kẹt. Muốn tiết kiệm pin, bật "Tắt màn hình khi game sẵn sàng (游戏就绪后关闭屏幕)" trong "Cài đặt (设置)": chỉ tắt hiển thị màn hình, nhiệm vụ vẫn chạy bình thường, xong sẽ tự bật sáng.
- **Đừng "dọn dẹp tất cả" trong danh sách ứng dụng gần đây**, nó sẽ kết thúc luôn cả game đang chạy nền.
- **Đặt chế độ tiết kiệm pin của trợ lý và game là "Không hạn chế" và cho phép tự khởi động**, tránh bị hệ thống kết thúc giữa chừng. Ở "Cài đặt → Chạy nền và tiết kiệm pin (设置 → 后台运行与省电)" của trợ lý có thể mở thẳng trang cài đặt hệ thống của trợ lý.
- **Điện thoại Xiaomi, Redmi (MIUI / HyperOS)**: bật "Gỡ lỗi USB (Cài đặt bảo mật)" trong "Tùy chọn nhà phát triển", nếu không hệ thống sẽ chặn thao tác chạm giả lập của trợ lý. Khi bật, hệ thống sẽ yêu cầu đăng nhập tài khoản Xiaomi và lắp thẻ SIM.
- **Điện thoại OPPO, OnePlus, realme (ColorOS / realme UI)**: nếu khi chạy bấm không có tác dụng, cứ kẹt ở màn hình tiêu đề, hãy bật "Tắt giám sát quyền" ở cuối "Tùy chọn nhà phát triển" và khởi động lại Shizuku; từ ColorOS 16.0.7 mục này đổi tên thành "Tắt tối ưu hóa hệ thống" và giao diện tiếng Trung có thể bị ẩn, cần tạm đổi ngôn ngữ hệ thống sang tiếng Anh rồi bật `Disable system optimization` ở cuối `Developer options` (phía trên `Autofill`) (ở cửa sổ bật lên bấm `Turn on anyway` ở dưới cùng), bật xong đổi lại ngôn ngữ và khởi động lại Shizuku, chi tiết xem [Hướng dẫn kích hoạt Shizuku](/assets/docs/Shizuku_vi_VN.md).
- **Trong lúc chạy đừng đăng nhập cùng tài khoản trên thiết bị khác**, nếu không sẽ bị đá ra.
- Không muốn nghe tiếng game, có thể bật "Tắt tiếng game khi chạy (运行时静音游戏)" trong "Cài đặt (设置)", chỉ tắt tiếng game, không ảnh hưởng ứng dụng khác.
- Khi chạy khá tốn pin, điện thoại cũng sẽ nóng lên, nên vừa sạc vừa chạy.

## Gặp sự cố thì làm sao

Khi nhiệm vụ chưa xong, trang chủ sẽ hiển thị lý do và cách xử lý, làm theo xong rồi bắt đầu lại; trong "Câu hỏi thường gặp (常见问题)" ở trang "Nhật ký (日志)" cũng liệt kê các bước xử lý đủ loại lỗi. Mấy lỗi hay gặp nhất:

- **Dịch vụ phía thiết bị chưa khởi động thành công**: mở Shizuku, xác nhận nó hiển thị "Đang chạy" (điện thoại đã khởi động lại thì phải khởi động lại), rồi quay về hướng dẫn cấp quyền xác nhận trạng thái là "Đã sẵn sàng (已就绪)". Shizuku không khởi động được thì kiểm tra theo hiện tượng tương ứng trong [Hướng dẫn kích hoạt Shizuku](/assets/docs/Shizuku_vi_VN.md).
- **Hệ thống chặn thao tác chạm giả lập / chạm vào hình ảnh game không phản hồi**: trước tiên xác nhận trong game không có cửa sổ bật lên che màn hình, rồi theo hãng mà bật công tắc tương ứng trong "Tùy chọn nhà phát triển" và khởi động lại dịch vụ Shizuku:
  - Điện thoại Xiaomi, Redmi: bật "Gỡ lỗi USB (Cài đặt bảo mật)".
  - Điện thoại OPPO, OnePlus, realme: bật "Tắt giám sát quyền"; ColorOS 16.0.7 trở lên không tìm thấy mục này thì tạm đổi ngôn ngữ hệ thống sang tiếng Anh, bật `Disable system optimization` ở cuối `Developer options` (phía trên `Autofill`) (ở cửa sổ bật lên bấm `Turn on anyway` ở dưới cùng), bật xong đổi lại ngôn ngữ và khởi động lại Shizuku.
  - Điện thoại vivo, iQOO: nếu máy có "Giả lập chạm qua USB", hãy bật nó.
- **Điện thoại đang khóa màn hình / điện thoại đã tắt màn hình**: mở khóa rồi bắt đầu lại, trong lúc chạy đừng khóa màn hình; muốn tắt màn hình tiết kiệm pin thì dùng "Tắt màn hình khi game sẵn sàng (游戏就绪后关闭屏幕)".
- **Cần bạn đăng nhập game trước**: mở game trên điện thoại hoàn tất đăng nhập, vào tới màn hình điều khiển được nhân vật, rồi quay lại trợ lý bắt đầu lại.
- **Không tìm thấy game**: cài client Honkai: Star Rail tương ứng trước, tự mở một lần, hoàn tất đăng nhập và tải tài nguyên.
- **Chờ game sẵn sàng quá thời gian**: mở game xem có cần đăng nhập hay cập nhật không; xác nhận đã tắt các cài đặt làm thay đổi hình ảnh hoặc độ phân giải như chế độ tiết kiệm pin, chế độ bảo vệ mắt. Điện thoại Honor tìm và tắt "Độ phân giải thông minh" trong cài đặt hệ thống; điện thoại OPPO, OnePlus, realme nếu cứ đứng ở màn hình tiêu đề bấm không được, hãy bật "Tắt giám sát quyền / Tắt tối ưu hóa hệ thống" như mục "chạm vào hình ảnh game không phản hồi" ở trên và khởi động lại Shizuku.
- **Lần chạy trước bị dừng bất ngờ**: trợ lý đã bị hệ thống kết thúc. Đặt chế độ tiết kiệm pin của trợ lý và game là "Không hạn chế" và cho phép tự khởi động, đừng dọn dẹp tất cả trong danh sách ứng dụng gần đây.
- **Game đã thoát**: game thoát bất ngờ khi đang chạy, có thể do hệ thống dọn ứng dụng chạy nền, cũng có thể do game tự văng. Khuyên bấm "Báo cáo sự cố (上报问题)" để gửi bản ghi lượt này cho chúng tôi trước, rồi bắt đầu lại; nếu lặp lại nhiều lần, đừng dọn dẹp tất cả trong danh sách ứng dụng gần đây, và trong cài đặt hệ thống của điện thoại hãy gỡ giới hạn chạy nền cho game và trợ lý (như chế độ pin "Không hạn chế", "Cho phép tiêu hao pin cao khi chạy nền" của vivo, "Cho phép hoạt động nền" của OPPO, tắt "Tự động quản lý" ở "Quản lý khởi động ứng dụng" của Honor…) và cho phép tự khởi động.
- **Lượt trước chưa thoát hẳn**: đợi mười mấy giây rồi bắt đầu; vẫn không được thì dừng dịch vụ trong Shizuku rồi khởi động lại, hoặc khởi động lại điện thoại.

Vẫn không giải quyết được thì báo cáo bản ghi lượt này cho chúng tôi:

1. Bấm "Báo cáo sự cố (上报问题)" trong thông báo lỗi ở trang chủ để vào trang "Phản hồi sự cố (反馈问题)". Cũng có thể vào bằng cách bấm "Phản hồi (反馈)" ở góc trên bên phải trang "Nhật ký (日志)".
2. Xem qua nội dung sẽ gửi: nhật ký lượt này, kiểu máy và phiên bản hệ thống, cùng hình ảnh game lúc xảy ra lỗi. Hình ảnh game đã che UID, bấm ảnh thu nhỏ để phóng to kiểm tra, không muốn đính kèm thì có thể tắt.
3. Muốn nói thêm thì điền vào "Mô tả thêm (补充说明)", ví dụ bị kẹt ở màn hình nào, trước đây có dùng bình thường không. Đừng điền số QQ hoặc số điện thoại.
4. Bấm "Báo cáo một chạm (一键上报)". Thành công sẽ hiện một mã (ví dụ A7K3-F9QX). Nếu cần phản hồi, bấm "Sao chép mã (复制编号)" và kèm mã này, chúng tôi sẽ tìm được bản ghi lần đó.

Nội dung báo cáo chỉ nhà phát triển xem được, nhật ký và ảnh chụp màn hình thường được lưu 30 ngày. Báo cáo là của lượt gần nhất, nên phải báo cáo trước khi bắt đầu lại; mỗi lượt chỉ báo cáo được một lần, muốn bổ sung tình hình thì gửi mã kèm mô tả cho chúng tôi. Các mã đã báo cáo có thể tìm trong "Lịch sử báo cáo (上报记录)" ở cuối trang phản hồi.

Khi mạng kém, tạm thời không báo cáo được, có thể bấm "Lưu vào điện thoại (保存到手机)" để đóng gói bản ghi lượt này thành tệp, rồi tải lên [GitHub Issues](https://github.com/moesnow/March7thAssistant/issues).

## Cập nhật

Khi có phiên bản mới, đầu trang chủ sẽ hiện "Có phiên bản mới (有新版本)", bấm vào là vào trang cập nhật. Cũng có thể ở mục "Giới thiệu (关于)" cuối "Cài đặt (设置)" bấm "Cập nhật ứng dụng (应用更新)", rồi bấm "Kiểm tra cập nhật (检查更新)":

- Nguồn tải có thể chọn **GitHub** (miễn phí) hoặc **Mirror酱** (tốc độ cao ở Trung Quốc, cần điền CDK), hai kênh là cùng một gói cài.
- Tải xong bấm "Cài cập nhật (安装更新)", xác nhận trong trình cài đặt của hệ thống là được, cài đặt cũ được giữ nguyên. Không cài được khi nhiệm vụ đang chạy, chờ nhiệm vụ kết thúc rồi cài.
- "Kênh phiên bản (版本渠道)" mặc định là "Bản chính thức (正式版)", thường không cần đổi.

## Câu hỏi thường gặp

### Q: Bản Android và bản máy tính khác nhau thế nào?

Bản Android hiện hỗ trợ Hằng ngày, Huấn luyện hằng ngày, Tiêu thể lực và mã đổi quà, mỗi lần cần tự bấm bắt đầu. Bản máy tính đầy đủ hơn: làm được Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, càn quét bản đồ, Treasures Lightward…, còn hỗ trợ tự chạy theo lịch hẹn giờ và gửi thông báo. Có thể dùng kết hợp cả hai, tải bản máy tính xem [trang chính thức](https://m7a.top/#download).

### Q: Có nhất thiết phải dùng máy tính không?

Android 11 trở lên thì không cần, dùng gỡ lỗi không dây của Shizuku là cấp quyền được ngay trên điện thoại. Android 10 khởi động Shizuku cần nối máy tính một lần, sau đó mỗi lần khởi động lại điện thoại đều phải nối lại.

### Q: Trong lúc chạy điện thoại có làm việc khác được không?

Được. Game chạy trong màn hình ảo chạy nền, màn hình điện thoại dùng bình thường, xem video, nhắn tin đều không vấn đề. Chỉ là đừng khóa màn hình, đừng bấm nút nguồn, cũng đừng dọn dẹp tất cả trong danh sách ứng dụng gần đây. Hiệu năng điện thoại có hạn, cùng lúc chơi game nặng khác có thể bị giật.

### Q: Dùng trợ lý có rủi ro không?

Có. Tuyên bố chơi game công bằng của Honkai: Star Rail cấm dùng script và các công cụ bên thứ ba, vi phạm có thể bị trừ phần thưởng thậm chí khóa tài khoản. Bản Android cũng hoàn thành nhiệm vụ bằng cách nhận diện hình ảnh game và giả lập chạm, hãy tìm hiểu rủi ro rồi tự quyết định có dùng hay không.

### Q: Server Bilibili, server quốc tế hoặc trình giả lập trên máy tính có dùng được không?

Bản Android hiện hỗ trợ server chính thức Trung Quốc, server Bilibili, server quốc tế và Cloud Star Rail, chọn bản đã cài trên điện thoại ở "Client game (游戏客户端)". Trình giả lập trên máy tính có thể kết nối bằng chế độ "Thiết bị Android (ADB)" của bản máy tính, xem mục tiếp theo.

### Q: Có thu thập dữ liệu của tôi không?

Bản Android mặc định bật "Thu thập dữ liệu sử dụng ẩn danh (匿名使用数据收集)", dùng mã cài đặt tạo ngẫu nhiên để thống kê mức độ hoạt động. Nội dung gửi đi là phiên bản app, phiên bản hệ thống, hãng và kiểu máy, kiến trúc CPU, cùng thống kê loại nhiệm vụ, cách cấp quyền, client game, kết quả, thời gian và bước bị lỗi…, không chứa tài khoản game. Không muốn tham gia thì có thể tắt ở "Cài đặt → Giới thiệu (设置 → 关于)", tắt rồi sẽ xóa dữ liệu chưa gửi.

Nhật ký và ảnh chụp màn hình chỉ được gửi khi bạn bấm "Báo cáo một chạm (一键上报)" hoặc "Chia sẻ cho… (分享给…)", tắt thu thập dữ liệu sử dụng vẫn báo cáo được như thường.

## Cách khác: dùng máy tính điều khiển điện thoại hoặc trình giả lập

Nếu bạn có máy tính Windows, cũng có thể để Trợ lý [bản máy tính](/assets/docs/Tutorial_vi_VN.md) kết nối điện thoại hoặc trình giả lập (như MuMu) qua ADB để chạy Hằng ngày, Huấn luyện hằng ngày và Tiêu thể lực, điện thoại không cần cài Shizuku, còn có thể kết hợp lịch hẹn giờ của bản máy tính.

1. **Chuẩn bị thiết bị.**
   - Điện thoại: bật "Gỡ lỗi USB" trong tùy chọn nhà phát triển, nối cáp với máy tính, khi điện thoại hiện "Cho phép gỡ lỗi USB?" đánh dấu "Luôn cho phép" rồi bấm "OK". Xiaomi, Redmi còn phải bật "Gỡ lỗi USB (Cài đặt bảo mật)".
   - Trình giả lập: nên đặt độ phân giải trong cài đặt trình giả lập là 1280×720 (màn hình ngang, 240 DPI), khởi động lại trình giả lập.
2. Mở trợ lý bản máy tính, vào "Cài đặt → Cách chạy", chọn "Thiết bị Android".
3. Ở "Thiết bị Android" bấm "Làm mới" để tìm thiết bị; máy tính chưa có adb thì bấm "Tải adb". Trình giả lập thì bấm "Kết nối thủ công" và nhập địa chỉ, MuMu mặc định là `127.0.0.1:16384`.
4. Ở "Client game" chọn game đã cài trên thiết bị: server chính thức, server Bilibili, server quốc tế hoặc Cloud Star Rail. Khi chọn Cloud Star Rail, phía dưới cùng trang còn cài được thời lượng trả phí, thời gian chờ xếp hàng tối đa và có cho phép dùng dữ liệu di động không.
5. Ở "Kiểm tra môi trường" bấm "Bắt đầu kiểm tra", xử lý các mục chưa đạt theo hướng dẫn. Đạt hết rồi thì có thể chạy nhiệm vụ ở trang chủ.

Nếu thích vọc vạch, còn có thể chạy trợ lý ở chế độ game đám mây trong Termux, xem [Triển khai Termux trên Android](/assets/docs/Termux_vi_VN.md). Cách này cần kiến thức Linux nhất định, không khuyên người mới dùng.
