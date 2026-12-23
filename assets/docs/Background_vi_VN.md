# Chạy nền

Muốn tiếp tục dùng máy tính trong lúc trợ lý chạy nhiệm vụ, có thể chọn một trong năm cách dưới đây:

| Cách | Áp dụng cho | Ảnh hưởng tới bàn phím, chuột của bạn | Độ khó cài đặt |
|------|------|-----------|---------|
| Chế độ nền Windows (khuyên dùng) | Game cục bộ trên Windows | Mượn chuột trong chốc lát khi bấm, xong thì trả lại | Chỉ cần đổi trong cài đặt |
| [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md) (thử nghiệm) | Game cục bộ trên Windows bản Pro, Enterprise | Không chiếm | Mở trong Hộp công cụ, cần mật khẩu đăng nhập tài khoản |
| Cloud Star Rail | Game đám mây | Không chiếm | Bật trong cài đặt |
| [PlayCover](/assets/docs/PlayCover_vi_VN.md) (thử nghiệm) | Bản game iOS trên Mac chip Apple Silicon | Không chiếm | Tự chuẩn bị PlayCover và bản game iOS |
| Desktop nhiều người dùng cục bộ qua Remote (không khuyên dùng) | Game cục bộ trên Windows | Không chiếm desktop hiện tại | Cần vá hệ thống, đã được Phân thân màn hình thay thế |

Thường dùng Chế độ nền Windows là đủ. Khi cần hoàn toàn không chiếm bàn phím, chuột, hãy dùng [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md), các bước bật, thao tác cửa sổ và câu hỏi thường gặp đều có trong trang riêng của nó. Dùng Mac thì chọn Cloud Star Rail hoặc PlayCover: PlayCover chụp màn hình và bấm qua giao diện MaaTools trong tiến trình game, cửa sổ game có thể bị cửa sổ khác che nhưng không được thu nhỏ.

## Chế độ nền Windows (khuyên dùng)

Cửa sổ game nằm sau các cửa sổ khác, trợ lý điều khiển game qua thông điệp cửa sổ, trong lúc chạy nhiệm vụ bạn vẫn dùng máy tính được. Mặc định vẫn là chế độ cửa sổ chính, cần tự bật.

### Cách bật

Chọn "Nền" ở `Cài đặt → Cách chạy → Chế độ thao tác cục bộ`, đọc và xác nhận lời giải thích bật lên, sẽ có hiệu lực từ lần khởi động nhiệm vụ tiếp theo. Tự động hội thoại cần tắt rồi bật lại mới áp dụng.

Cũng có thể sửa trực tiếp tệp cấu hình:

```yaml
local_control_mode: background
background_mouse_protection: false
```

Game đám mây dùng cách nhập riêng, không bị ảnh hưởng bởi cài đặt này.

### Điều kiện sử dụng

- Cửa sổ game có thể nằm sau các cửa sổ khác, nhưng **không được thu nhỏ**: cửa sổ đã thu nhỏ không chụp màn hình được và cũng không xử lý thao tác nhập.
- Trong lúc chạy phải **giữ hệ thống không khóa**: khi hiện màn hình khóa hoặc desktop bảo mật như UAC sẽ không đọc/ghi được con trỏ, thao tác nền sẽ dừng và nêu lý do.
- Khi game chạy bằng quyền quản trị viên, trợ lý cũng cần quyền tương ứng (trợ lý khởi động bình thường sẽ tự xin quyền).
- Chế độ nền bắt buộc dùng ảnh chụp cửa sổ; khi chụp cửa sổ thất bại sẽ dừng nhận diện, không quay về chụp desktop vì có thể dính cả ứng dụng khác.

### Ảnh hưởng tới chuột và bàn phím

- **Bấm và kéo** sẽ mượn con trỏ thật trong chốc lát, xong thì trả về vị trí cũ. Nếu trong lúc đó bạn vẫn đang di chuột, khi trả lại sẽ cộng thêm quãng di chuyển đó, con trỏ quay về vùng bạn đang dùng và tiếp tục di chuyển, không ở lại chỗ bấm; khi các thiết bị định vị tuyệt đối như bảng vẽ, màn hình cảm ứng, remote desktop đã đưa con trỏ về chỗ bạn thì sẽ không di chuyển con trỏ nữa.
- Trước khi thao tác sẽ **chờ chuột rảnh**: gặp nhiễu trước khi nhấn thì thử lại tối đa ba lần, sau đó hiện "Đang chờ chuột rảnh, nhiệm vụ sẽ tự tiếp tục" và chờ, nhiệm vụ sẽ tự tiếp tục, cũng có thể tạm dừng hoặc dừng bình thường. Con trỏ rung nhẹ trong phạm vi 3 pixel không tính là nhiễu.
- **Nhấn phím** không giành cửa sổ chính và tiêu điểm bàn phím, nhưng game chỉ nhận phím khi ở trạng thái "kích hoạt", mỗi lần nhấn phím nền sẽ khiến game tạm cho rằng nó đang được kích hoạt. Ở góc nhìn thế giới lớn, game sẽ khóa con trỏ ở giữa cửa sổ trong khoảng thời gian này, nhấn phím xong thì mở khóa và trả lại con trỏ.
- Danh sách của các nhiệm vụ có sẵn lật trang bằng cách kéo, nên không phải tạm chuyển game lên trước. Nếu quy trình tùy chỉnh dùng thao tác cuộn chuột, khi game không ở trước vẫn sẽ hiện thanh thông báo "Thao tác cuộn cần tạm chuyển game lên trước", tạm chuyển lên trước để cuộn, xong thì khôi phục cửa sổ và con trỏ như trước. Nếu trong lúc đó bạn chủ động chuyển cửa sổ, phần cuộn còn lại sẽ dừng, script giữ nguyên lựa chọn cửa sổ của bạn. Game đã ở trước thì cuộn luôn.
- **Bảo vệ chuột** (tùy chọn): mở rộng "Chế độ thao tác cục bộ", có thể bật "Tạm khóa chuột khi thử lại thất bại" (mặc định tắt). Nó chỉ tạm chặn chuột vật lý khi xung đột lặp lại, vẫn giữ bàn phím và phím tắt tạm dừng, dừng; mỗi lần tối đa hai giây, nhả ngay khi thao tác xong, tạm dừng, dừng hoặc gặp lỗi. Các thao tác nhấn giữ, kéo được bảo vệ mà quá hai giây sẽ nhả trạng thái giữ, nhiệm vụ sẽ xác nhận lại giao diện.
- Đánh thường không kèm tọa độ sẽ nhận biết việc khóa con trỏ ở góc nhìn thế giới lớn, nhấn và nhả ngay tại điểm hiện tại, không dùng lại vị trí bấm của giao diện trước.
- Tự động hội thoại chạy trong giao diện đồ họa: khi chuột đang được dùng hoặc cửa sổ tạm thời không dùng được thì chỉ chờ chốc lát, để lượt kiểm tra sau xử lý, không làm giao diện bị treo.

### Thay đổi trạng thái cửa sổ

- **Chuyển cửa sổ**: chuyển game lên trước hoặc chuyển sang cửa sổ khác đều là thao tác bình thường, không báo lỗi kết thúc nhiệm vụ. Nếu đúng lúc đang nhập, sẽ nhả phím, chuột và bảo vệ tạm thời của lần đó trước, rồi để nhiệm vụ nhận diện lại hình ảnh game; các phím, văn bản, cú bấm và kéo đã gửi đi sẽ không tự phát lại.
- **Thu nhỏ hoặc tạm thời không nhìn thấy**: không gửi bất kỳ thao tác nhập nào, chụp màn hình và nhập chờ tối đa 60 giây kèm nhắc khôi phục cửa sổ game; khôi phục xong tự tiếp tục (lần nhập bị gác lại trong lúc chờ trả về là chưa hoàn thành, không gửi bù), quá thời gian thì dừng nhiệm vụ và ghi rõ lý do (ví dụ "游戏窗口已最小化（已等待 60 秒）" — cửa sổ game đã bị thu nhỏ (đã chờ 60 giây)). Trong cùng một khoảng không dùng được chỉ chờ một lần, thời gian tạm dừng không tính vào thời gian chờ. Chương trình sẽ không tự khôi phục hay kích hoạt cửa sổ game.
- **Tiến trình game thoát**: báo ngay "游戏进程已退出" (tiến trình game đã thoát), không chờ nữa và cũng không nhắc "请恢复窗口" (hãy khôi phục cửa sổ). Ở giai đoạn khởi động game thì đóng game rồi khởi động lại như chế độ cửa sổ chính; khi nhiệm vụ đang chạy thì kết thúc như lỗi thường.
- **Không tìm thấy cửa sổ game nhưng tiến trình vẫn còn** (ví dụ game đang khởi động hoặc tạo lại cửa sổ): cũng chờ tối đa 60 giây, quá thời gian thì xử lý như lỗi thường.
- **Game đang bận tải**: khi thông điệp chuột không được game xử lý trong 0,5 giây, sẽ nhả thao tác nhập lần này và trả về chưa hoàn thành, để nhiệm vụ xác nhận lại giao diện, không vì vậy mà kết thúc nhiệm vụ.
- Trong lúc nhập mà cửa sổ bị di chuyển, đổi kích thước hoặc tọa độ vượt ra ngoài hình ảnh game, cũng nhả thao tác nhập và trả về chưa hoàn thành.

"Chưa hoàn thành" chỉ có nghĩa là lần nhập này chưa được gửi đầy đủ; các thao tác đã gửi đầy đủ, chỉ gặp chuyển cửa sổ hoặc tạm dừng lúc đang chờ kết thúc, vẫn trả về thành công, tránh việc nhiệm vụ thực hiện lại cú bấm hoặc nhấn phím đã có hiệu lực.

### Tạm dừng và dừng

Tạm dừng, dừng sẽ nhả phím và chuột mà phần xử lý đang giữ, kết thúc thao tác tạm ở cửa sổ chính, rồi mới báo lại trạng thái. Sau khi tiếp tục từ tạm dừng sẽ không phát lại thao tác nhấn giữ hoặc kéo đã bị ngắt, hãy xác nhận giao diện hiện tại rồi tiếp tục. Khi giao diện đồ họa dừng nhiệm vụ, sẽ gửi lệnh dừng trước và chờ phản hồi "đã nhả thao tác nhập", rồi mới kết thúc tiến trình; nếu không nhận phản hồi trong thời hạn, vẫn dùng cách buộc kết thúc như cũ và ghi nhật ký. Dòng lệnh `--control <mã lần chạy> stop` dùng cùng bộ lệnh này. Khi luân phiên, dừng sẽ kết thúc cả lượt; muốn tiếp tục các tài khoản sau, chọn "Bỏ qua tài khoản hiện tại" cạnh nút dừng ở trang "Chạy". Có thể xem phần hiển thị hiện tại và nhật ký cũ ở trang "Chạy".

### Hạn chế đã biết

- Các chương trình chạy độc lập như càn quét bản đồ, Vũ Trụ Mô Phỏng bên thứ ba sẽ không vì vậy mà chạy nền được, vẫn phải chạy ở cửa sổ chính theo yêu cầu của các chương trình đó. Riêng việc tự cập nhật, tải trước qua trình khởi chạy miHoYo / HoYoPlay và khởi động bản Epic đều đọc nút và bấm ở chế độ nền, không chiếm cửa sổ chính hay chuột (lần đầu mở, cửa sổ trình khởi chạy có thể hiện lên một lần, sau đó bị che hay thu nhỏ vẫn thao tác được).
- Khi bạn dùng chuột liên tục, các bước cần bấm sẽ cứ chờ chuột rảnh; bảo vệ chuột chỉ chặn chuột vật lý, không đảm bảo bấm được khi bạn thao tác liên tục.
- Nhập văn bản sẽ bấm lại ô nhập vừa định vị gần nhất trong cùng phiên kích hoạt rồi mới gửi ký tự; không hỗ trợ ô gợi ý của bộ gõ, cũng không hỗ trợ nhập thêm vào trình soạn thảo bất kỳ.
- Bóng phần thưởng của Chiến Tranh Tiền Tệ dùng các đoạn quét ngắn, hết mỗi đoạn thì nhả chuột; bước nào chưa hoàn thành thì giữ giai đoạn hiện tại, lượt sau kiểm tra lại, không vào thẳng mua hoặc xuất trận.
- Khi gặp lỗi nhận diện hoặc thao tác, có thể chuyển về chế độ cửa sổ chính trước để xác nhận lỗi có liên quan tới chế độ nền không, rồi gửi phản hồi kèm nhật ký.

## Cloud Star Rail

Sau khi bật `Cloud Star Rail`, các nhiệm vụ như Tiêu thể lực, Huấn luyện hằng ngày, Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân không còn cần cửa sổ cố định, hỗ trợ chạy nền, cũng có thể bật chế độ không cửa sổ; càn quét bản đồ và Vũ Trụ Mô Phỏng vẫn phải giữ toàn màn hình ở cửa sổ chính.

Game đám mây không phụ thuộc cửa sổ game trên máy, cũng có thể chạy trên macOS, Linux, [Docker](/assets/docs/Docker_vi_VN.md) và [Termux Android](/assets/docs/Termux_vi_VN.md), cách bật xem mục "Cloud Star Rail" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#cloud-star-rail). Game đám mây chỉ chạy một tài khoản.

Mac chip Apple Silicon sau khi cài bản macOS, game đám mây mặc định dùng WebKit có sẵn của hệ thống, không cần tải thêm trình duyệt, cũng bật được chế độ không cửa sổ.

## Phân thân màn hình (thử nghiệm)

Các bước bật, thao tác cửa sổ và câu hỏi thường gặp xem trang riêng [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md), ở đây chỉ giới thiệu ngắn gọn.

Bấm "Mở" ở `Hộp công cụ → Phân thân màn hình`, trợ lý sẽ dùng tài khoản Windows của bạn đăng nhập thêm một desktop độc lập trên máy này, game và trợ lý chạy bên trong ở chế độ cửa sổ chính, hình ảnh hiển thị trong một cửa sổ. Khi chạy nhiệm vụ không chiếm chuột, bàn phím và cửa sổ hiện tại của bạn; cửa sổ phân thân có thể ẩn hoặc thu nhỏ, không ảnh hưởng nhiệm vụ. Nó dùng phiên con cục bộ có sẵn của Windows, không cần vá hệ thống như Desktop nhiều người dùng cục bộ qua Remote.

- Cần Windows 10 hoặc Windows 11 bản Pro, Enterprise, tài khoản Windows hiện tại phải đặt mật khẩu đăng nhập.
- Game dùng client cục bộ và chọn "Khởi động trực tiếp", tạm chưa hỗ trợ khởi động qua Epic, cũng không dùng Cloud Star Rail.
- Hệ thống đã vá remote desktop nhiều người dùng (ví dụ RDPWrap) có thể không dùng được.

Phân thân màn hình cũng hỗ trợ quản lý nhiều tài khoản, phương án nhiệm vụ riêng, đổi đăng nhập và chạy luân phiên theo thứ tự; đăng xuất phân thân thì thay đổi được đồng bộ về desktop chính.

## Desktop nhiều người dùng cục bộ qua Remote (không khuyên dùng)

> Từ khi có [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md), thường không cần cách này nữa, không khuyên người dùng mới sử dụng. Nó phải vá hệ thống để một máy tính có thể đăng nhập nhiều người dùng cùng lúc. Cài đặt phức tạp, sau khi cập nhật Windows bản vá thường mất tác dụng, hệ thống đã vá còn có thể không dùng được Phân thân màn hình. Các hướng dẫn bên thứ ba từng được giới thiệu đã hết hiệu lực, phần này chỉ để tham khảo cho người đang dùng cách này.

Cách làm là trên cùng một máy tính, dùng remote desktop của chính máy đó để đăng nhập thêm một phiên người dùng Windows, cho game và trợ lý chạy ở chế độ cửa sổ chính trong phiên đó, hoàn toàn không chiếm bàn phím, chuột của desktop hiện tại.

Khi trợ lý chạy trong phiên remote, hãy giữ kết nối remote desktop, đừng ngắt phiên. Mặc định, sau khi thu nhỏ cửa sổ remote desktop, phiên remote sẽ ngừng vẽ hình ảnh, có thể khiến chụp màn hình thất bại; khi cần thu nhỏ, có thể tạo giá trị DWORD `RemoteDesktop_SuppressWhenMinimized` dưới `HKEY_CURRENT_USER\Software\Microsoft\Terminal Server Client` trong registry của người dùng hiện tại, đặt dữ liệu là `2`, rồi mở lại kết nối remote desktop.

### Dành cho người dùng Windows 11

Bản vá đăng nhập nhiều người dùng cùng lúc có thể dùng [TermsrvPatcher](https://github.com/fabianosrc/TermsrvPatcher), ở Trung Quốc có thể tải bản sao lưu từ [Lanzou](https://wwsj.lanzout.com/i4V8u2np8dna). Tải về và giải nén, tìm `TermsrvPatcher.ps1`, nhấp chuột phải chọn "Run with PowerShell" (Chạy), script sẽ tự hoàn tất việc sửa.

Muốn tự sửa tệp hệ thống, có thể tham khảo [cách sửa tệp](https://www.wyr.me/post/701). Một số thao tác trong đó không áp dụng trên Windows 11, cần dùng chuỗi dưới đây:

- **Chuỗi cần tìm (regex):** `39 81 3C 06 00 00 0F (?:[0-9A-F]{2} ){4}00` (thực tế chỉ cần tìm `39 81 3C 06 00 00 0F`, rồi xác nhận hai số hex phía sau khớp regex)
- **Thay bằng:** `8B 81 38 06 00 00 39 81 3C 06 00 00 75`

Đã cài loại bản vá này mà muốn chuyển sang Phân thân màn hình, hãy dùng chức năng gỡ cài đặt hoặc khôi phục của công cụ gốc để trả lại dịch vụ remote desktop gốc của Windows trước, chi tiết xem phần câu hỏi thường gặp trong [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md).
