# PlayCover (thử nghiệm)

Cách chạy PlayCover cho phép chạy thẳng Honkai: Star Rail bản iOS trên Mac chip Apple Silicon. Trợ lý chụp màn hình và bấm qua giao diện MaaTools bên trong tiến trình game, không chiếm chuột, cũng không đưa game lên phía trước, nên khi nhiệm vụ chạy bạn vẫn dùng máy tính bình thường.

> Đây là tính năng thử nghiệm, chỉ hỗ trợ Mac chip Apple Silicon (dòng M), không hỗ trợ Mac Intel. PlayCover có giao diện MaaTools và bản game iOS do người dùng tự chuẩn bị; lỗi văng hoặc không tương thích do bản thân PlayCover, do game cập nhật bản lớn, cũng như thay đổi giao diện MaaTools phía upstream, không thuộc phạm vi bảo trì của trợ lý.

## Điều kiện sử dụng

- **Mac chip Apple Silicon (macOS 15 trở lên)**: tải thẳng gói cài `March7thAssistant_full_macos_arm64.dmg` ở [Releases](https://github.com/moesnow/March7thAssistant/releases/latest) là dùng được, không cần cài Python (lần đầu mở gặp cảnh báo chưa công chứng thì xem [Hướng dẫn sử dụng](/assets/docs/Tutorial_vi_VN.md#macos)). Gói này là của bản gốc, giao diện chưa có tiếng Việt. Nếu hệ thống thấp hơn macOS 15 hoặc muốn tự gỡ lỗi, vẫn có thể chạy từ mã nguồn bằng Python 3.12–3.14 theo [README dự án](/README.md).
- **PlayCover có giao diện MaaTools**: hãy cài nhánh [hguandl/PlayCover](https://github.com/hguandl/PlayCover/releases). PlayCover bản gốc chính thức không có giao diện MaaTools nên không dùng được.
- **Honkai: Star Rail bản iOS**: PlayCover cần gói cài `.ipa` đã giải mã, không chạy thẳng được gói gốc từ App Store. Hãy tự chuẩn bị file `.ipa` đã giải mã của máy chủ tương ứng (máy chủ Trung Quốc hoặc quốc tế, máy chủ quốc tế chưa được kiểm tra kỹ trên máy thật) rồi kéo vào PlayCover để cài; đặt ngôn ngữ trong game là Tiếng Trung giản thể, và tự mở, đăng nhập vào game một lần. Khi game cập nhật bản lớn, cần tự lấy bản `.ipa` giải mã mới rồi kéo vào PlayCover để cài đè.
- **Cài đặt game trong PlayCover**: trong PlayCover, nhấp chuột phải vào game, mở cài đặt game, bật MaaTools, đặt độ phân giải 1280×720 (bắt buộc 16:9) và tắt ánh xạ phím. Sau khi bật MaaTools hoặc đổi cổng, cần thoát hẳn rồi mở lại game mới có hiệu lực.

## Bắt đầu sử dụng

1. Mở trợ lý. Lần đầu mở sẽ vào trình hướng dẫn cấu hình, cũng có thể vào "Cài đặt → Cách chạy" bất cứ lúc nào để chọn "PlayCover" làm cách chạy.
2. Ở bước "Chuẩn bị PlayCover" của trình hướng dẫn, hoặc ở "Cài đặt → Cách chạy → PlayCover → Kiểm tra môi trường", bấm "Bắt đầu kiểm tra". Kiểm tra môi trường lần lượt đối chiếu chip, PlayCover, client game, công tắc và cổng MaaTools, và kết nối game. Cả quá trình không mở game và không bấm vào màn hình. Khi game chưa chạy, việc bỏ qua mục "Kết nối game" là bình thường; nếu muốn xác nhận trước là kết nối được MaaTools, có thể mở game trong PlayCover rồi kiểm tra lại.
3. Kiểm tra không báo lỗi thì vào trang "Nhiệm vụ" chọn các việc hằng ngày và phó bản muốn làm, quay về Tổng quan bấm "Bắt đầu chạy toàn bộ".

Đường dẫn game và cổng đều không cần tự điền. Trợ lý tự chọn bản Honkai: Star Rail đang chạy; khi không bản nào chạy, sẽ dùng client duy nhất được cài trong PlayCover và tự mở nó ở chế độ nền khi bắt đầu nhiệm vụ. Cổng MaaTools được đọc thẳng từ cài đặt game mà PlayCover lưu, đọc không được thì kết nối theo cổng mặc định `1717`. Nếu cài cả bản máy chủ Trung Quốc lẫn bản quốc tế, hãy chỉ mở bản muốn chạy trước khi chạy nhiệm vụ.

Nếu quen dùng dòng lệnh, có thể ghi thẳng `control_backend: playcover` vào file cấu hình rồi chạy:

- **Dùng gói cài**: file cấu hình ở `~/Library/Application Support/March7thAssistant/userdata/config.yaml`, chạy `"/Applications/March7th Assistant.app/Contents/MacOS/m7a"` trong Terminal (Chạy toàn bộ, dùng `-h` để xem mọi lệnh con).
- **Chạy từ mã nguồn**: file cấu hình ở `userdata/config.yaml` trong thư mục repo, chạy `python main.py` (khi dùng `uv` thì là `uv run python main.py`).

## Giới hạn khi chạy

- **Nhiệm vụ hỗ trợ**: giống thiết bị Android, hỗ trợ Tiêu thể lực (gồm kế hoạch thể lực, mục tiêu bồi dưỡng và phó bản mặc định), Dư Âm Chiến Đấu, Huấn luyện hằng ngày và Nhận thưởng. Sự kiện, Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, Vũ Trụ Mô Phỏng, càn quét bản đồ, Treasures Lightward, tự động hội thoại, mở khóa FPS và luân phiên nhiều tài khoản tạm chưa hỗ trợ.
- **Thứ tự chạy toàn bộ cố định**: giống thiết bị Android, không điều chỉnh được thứ tự.
- **Không được thu nhỏ cửa sổ**: trong lúc chạy nhiệm vụ, cửa sổ game có thể bị cửa sổ khác che, cũng có thể đặt ở màn hình khác hoặc màn hình ảo, nhưng không được thu nhỏ hay ẩn. Khi thu nhỏ, PlayCover không cập nhật hình ảnh và không nhận thao tác bấm, trợ lý phát hiện được sẽ dừng nhiệm vụ và nhắc mở lại cửa sổ.
- **Không hỗ trợ nhập chữ và mã đổi quà**: giống chế độ cảm ứng, không hỗ trợ nhập chữ, cũng tạm chưa hỗ trợ mã đổi quà.
- **Sau khi xong nhiệm vụ**: mặc định một lượt nhiệm vụ xong chỉ ngắt kết nối, game vẫn chạy. Khi ở "Cài đặt → Sau khi xong nhiệm vụ → Khi hoàn thành nhiệm vụ" chọn "Thoát", trợ lý sẽ báo game tự thoát, quá thời gian mới kết thúc tiến trình.

## Câu hỏi thường gặp

| Thông báo | Cách xử lý |
| --- | --- |
| Cách chạy PlayCover chỉ hỗ trợ Mac chip Apple Silicon | Mac Intel không hỗ trợ PlayCover, hãy chuyển sang "Cloud Star Rail" hoặc "Thiết bị Android" |
| Cổng MaaTools chưa mở / Game đã chạy nhưng không kết nối được cổng MaaTools | Sau khi bật MaaTools hoặc đổi cổng, phải thoát hẳn game rồi mở lại. Nếu trong cài đặt game không thấy MaaTools, nghĩa là bản đã cài không phải nhánh [hguandl/PlayCover](https://github.com/hguandl/PlayCover/releases) |
| Dịch vụ trên cổng không phải MaaTools / Trên cổng đang chạy ứng dụng khác | Cổng MaaTools bị chương trình khác hoặc một ứng dụng PlayCover khác chiếm. Đóng ứng dụng bị xung đột, hoặc đổi cổng cho một trong hai ứng dụng trong PlayCover rồi khởi động lại game |
| Độ phân giải game trong PlayCover cần tỷ lệ 16:9 | Trong cài đặt game của PlayCover, đổi độ phân giải thành 1280×720, thoát hẳn rồi mở lại game |
| Cửa sổ Honkai: Star Rail đang bị thu nhỏ hoặc ẩn | Mở lại cửa sổ game rồi thử lại. Trong lúc chạy có thể che cửa sổ hoặc chuyển sang màn hình khác, đừng thu nhỏ |
| Cài cả bản máy chủ Trung Quốc lẫn bản quốc tế / Hai bản game đang chạy cùng lúc | Trợ lý không biết nên điều khiển bản nào. Chỉ để mở bản muốn chạy, đóng bản kia rồi chạy hoặc kiểm tra lại |
| Nhận diện thất bại hoặc bấm sai vị trí | Kiểm tra ngôn ngữ trong game là Tiếng Trung giản thể, đã tắt ánh xạ phím trong PlayCover, và độ phân giải là 16:9 |
