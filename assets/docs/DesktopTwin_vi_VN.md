# Phân thân màn hình (thử nghiệm)

<!--
Ghi chú bảo trì (không hiển thị trên trang): bản gốc tiếng Trung có các điểm chưa được kiểm chứng trên máy thật ở giai đoạn nháp, xem bản gốc DesktopTwin.md.
-->

Phân thân màn hình sẽ dùng tài khoản Windows của bạn đăng nhập thêm một desktop độc lập trên máy này, cho game và trợ lý chạy bên trong, hình ảnh hiển thị trong một cửa sổ. Trợ lý điều khiển game trong phân thân, không chiếm chuột, bàn phím và cửa sổ hiện tại của bạn, trong lúc chạy nhiệm vụ vẫn dùng máy tính bình thường.

> Đây là tính năng thử nghiệm, dựa trên "phiên con cục bộ" (local child session) có sẵn của Windows (cùng công nghệ hệ thống với chế độ Picture-in-Picture của Power Automate và phân thân màn hình của BetterGI). Gặp vấn đề, rất hoan nghênh [phản hồi](https://github.com/moesnow/March7thAssistant/issues) kèm nhật ký. Các cách khác không chiếm bàn phím, chuột xem [Chạy nền](/assets/docs/Background_vi_VN.md).

## Điều kiện sử dụng

- Windows 10 hoặc Windows 11 bản **Pro, Enterprise**. Microsoft không hỗ trợ dùng phiên con cục bộ trên bản Home, bản Home kể cả dùng được thì có lỗi cũng khó tìm nguyên nhân.
- Tài khoản Windows hiện tại cần **đặt mật khẩu đăng nhập**. Desktop chính có thể tiếp tục dùng PIN hoặc Windows Hello. Phân thân xác thực bằng mật khẩu tài khoản, có thể lưu trong cửa sổ phân thân để dùng lại.
- Lần đầu dùng cần bật tính năng phiên con cục bộ của Windows bằng quyền quản trị viên. Trợ lý khởi động bình thường sẽ tự xin quyền quản trị viên, không cần thao tác thêm.
- Game dùng client cục bộ và "Khởi động trực tiếp": chọn `StarRail.exe` ở "Cài đặt → Cách chạy → Đường dẫn game", mở rộng ra và ở "Cách khởi động game" chọn "Khởi động trực tiếp". Phân thân tạm chưa hỗ trợ khởi động qua Epic, cũng không dùng Cloud Star Rail.
- Các thành phần hệ thống như Remote Desktop, UAC, đa người dùng chưa bị cắt giảm hay sửa đổi. Hệ thống đã vá remote desktop nhiều người dùng (ví dụ RDPWrap) có thể không dùng được.
- Một máy tính cùng lúc chỉ mở được một phân thân.

## Bắt đầu sử dụng

1. Mở trợ lý, vào "Hộp công cụ → Phân thân màn hình", bấm "Mở". Cũng có thể mở từ menu khay.
2. Đọc giải thích rồi bấm "Khởi động phân thân".
   - Khi trợ lý ở desktop chính đang chạy nhiệm vụ (kể cả nhiệm vụ do dòng lệnh khởi chạy, đang khởi động game, đang chờ thực hiện thao tác sau khi xong) thì không khởi động được, chờ nhiệm vụ kết thúc hoặc dừng nhiệm vụ trước.
   - Đóng game ở desktop chính trước. Game cùng lúc chỉ chạy được ở một desktop.
3. Lần đầu dùng sẽ hỏi có "Bật phiên con cục bộ" không, bấm "Bật". Đây là một cài đặt hệ thống của Windows, bật rồi sẽ được giữ mãi, đăng xuất phân thân cũng không khôi phục lại.
4. Windows có thể yêu cầu xác minh danh tính, hãy nhập mật khẩu của tài khoản hiện tại. Lần đầu đăng nhập phân thân cần chuẩn bị desktop mới, có thể phải chờ một lúc.
5. Đăng nhập xong, cửa sổ sẽ hiển thị desktop phân thân, trợ lý trong phân thân sẽ tự mở, thanh tiêu đề có nhãn "Phân thân màn hình".
6. Sau đó dùng như bình thường, bấm trợ lý trong cửa sổ phân thân để chạy nhiệm vụ, trợ lý sẽ khởi động game trong phân thân và hoàn thành nhiệm vụ.

Độ phân giải desktop phân thân cố định 1920×1080, kéo mép hoặc bốn góc cửa sổ để co giãn theo tỉ lệ 16:9. Cửa sổ có thể thu nhỏ và phóng to, khi phóng to hình ảnh giữ tỉ lệ 16:9; khi cửa sổ đủ rộng (ví dụ phóng to trên màn hình 16:9), các nút ở dưới sẽ xếp dọc sang bên phải hình ảnh để hình ảnh lớn hơn. Khi ẩn hoặc thu nhỏ cửa sổ, phân thân sẽ tự tắt tiếng. Hiện lại cửa sổ thì âm thanh trở về trạng thái trước khi ẩn.

## Các nút trên cửa sổ

| Nút | Tác dụng |
| --- | --- |
| Mở trợ lý | Bấm để mở trợ lý trong phân thân, đã mở thì chuyển sang nó; mở mũi tên thả xuống bên phải để dùng "Chuyển cửa sổ" (kích hoạt lớp chuyển cửa sổ Alt+Tab trong phân thân) và "Hiện màn hình nền" (kích hoạt Win+D trong phân thân), tiện chuyển cửa sổ hoặc về desktop phân thân khi game đang toàn màn hình |
| Bật âm thanh / Tắt âm thanh | Phân thân mới mặc định hiển thị "Bật âm thanh". Bấm để chuyển thành "Tắt âm thanh", bấm lần nữa để khôi phục. Ẩn hoặc thu nhỏ rồi mở lại cửa sổ sẽ giữ lựa chọn thủ công |
| Ẩn | Ẩn cửa sổ và tắt tiếng phân thân, phân thân và nhiệm vụ bên trong vẫn tiếp tục chạy |
| Đăng xuất phân thân | Trợ lý trong phân thân dừng nhiệm vụ và thoát trước, sau đó đăng xuất phân thân, game và ứng dụng bên trong đều bị đóng |
| Kết nối lại | Xuất hiện khi kết nối bị ngắt bất ngờ. Sau khi cửa sổ điều khiển bị buộc kết thúc, mở lại Phân thân màn hình cũng có thể thử kết nối lại phân thân cũ |
| Tài liệu sử dụng | Mở trang này |

Ẩn rồi có thể mở lại cửa sổ phân thân từ những chỗ sau: "Phân thân màn hình (đang chạy)" trong menu khay, "Hộp công cụ → Phân thân màn hình", hoặc "Mở cửa sổ phân thân" trên thanh thông báo phía trên giao diện chính.

Khi đóng thẳng cửa sổ phân thân, sẽ hỏi muốn "Đăng xuất phân thân" hay "Ẩn cửa sổ".

> Tự nhấp đúp trợ lý trong desktop phân thân sẽ không mở trợ lý mới, hãy dùng nút "Mở trợ lý" trên cửa sổ phân thân.

## Trong lúc phân thân đang chạy

### Trợ lý ở desktop chính

Trong lúc phân thân chạy, nhiệm vụ, nhiệm vụ hẹn giờ, cài đặt và quản lý tài khoản đều giao cho trợ lý trong phân thân. Phía trên trợ lý ở desktop chính sẽ báo "Phân thân màn hình đang chạy", các điều khiển nhiệm vụ, cài đặt và tài khoản bị làm mờ, nhật ký vẫn xem được. Đăng xuất phân thân thì tự khôi phục, cài đặt và dữ liệu tài khoản đã sửa trong phân thân cũng được đồng bộ về.

- Nhiệm vụ hẹn giờ do trợ lý trong phân thân chạy đúng giờ, đăng xuất phân thân thì quay về chạy ở desktop chính.
- Ở trang "Chạy" của trợ lý desktop chính, chọn "Lần chạy hiện tại" để xem và sao chép nhật ký phân thân theo thời gian thực. Chọn "Tất cả" để xem thông tin gỡ lỗi, ẩn cửa sổ phân thân vẫn được đồng bộ.
- Khi yêu cầu giao diện chính chạy nhiệm vụ qua lối tắt…, sẽ báo "Không thể khởi động nhiệm vụ khi giao diện chính đang tạm dừng".
- Khi trong phân thân có nhiệm vụ đang chạy, dòng lệnh ở desktop chính (kể cả [Trợ lý AI](/assets/docs/Agent_vi_VN.md)) không khởi động thêm nhiệm vụ được, `--force` cũng không vượt qua được.
- Trước khi thoát trợ lý ở desktop chính, cần đăng xuất phân thân trước.
- Trước khi cài bản cập nhật trợ lý, cần đăng xuất phân thân trước.

### Trợ lý trong phân thân

Trợ lý trong phân thân dùng chung một cấu hình và dữ liệu tài khoản với desktop chính. Tối ưu game (tạm hạ chất lượng hình ảnh, tự đổi độ phân giải và tắt Auto HDR, bật tự động chiến đấu và tốc độ x2 trước khi khởi động), tự cấu hình đường dẫn game, cập nhật game qua trình khởi chạy, cùng quản lý nhiều tài khoản, phương án riêng và luân phiên nhiều tài khoản đều có hiệu lực bình thường trong phân thân.

Để không ảnh hưởng desktop chính, phân thân chỉ giữ các khác biệt sau, bản thân tệp cấu hình không vì vậy mà thay đổi:

- Cách chạy cố định là client cục bộ, chế độ thao tác cố định là cửa sổ chính, không dùng Cloud Star Rail hay thiết bị Android. Thao tác bàn phím, chuột trong phân thân vốn không ảnh hưởng bạn, không cần chế độ nền.
- Trước khi cập nhật game qua trình khởi chạy, cần đóng trình khởi chạy miHoYo đang mở ở desktop chính (kể cả ở khay hệ thống).
- "Sau khi xong nhiệm vụ" trong phân thân chỉ có "Không" và "Thoát". Desktop chính chọn "Thoát" thì phân thân cũng sẽ đóng game trong phân thân sau khi xong nhiệm vụ. Desktop chính chọn thao tác khác thì phân thân xử lý như "Không", lựa chọn gốc của desktop chính được giữ. Tự chọn lại "Thoát" hoặc "Không" trong phân thân sẽ đồng bộ sang desktop chính.
- Không tự kiểm tra cập nhật trợ lý, cũng không cài cập nhật được trong phân thân.

### Khi mất kết nối

Sau khi kết nối phân thân bị ngắt bất ngờ, nhiệm vụ đang chạy trong phân thân sẽ bị dừng. Cửa sổ sẽ hiện "Kết nối phân thân đã bị ngắt", bấm "Kết nối lại" để quay về phân thân cũ, game và trợ lý bên trong vẫn được giữ.

Nếu cửa sổ điều khiển bị buộc kết thúc, mở lại "Phân thân màn hình" rồi bấm "Kết nối lại" cũng được. Kết nối lại desktop cũ xong, trợ lý sẽ được mở lại trong phân thân. Không kết nối được thì bấm "Đăng xuất phân thân" để đóng game và ứng dụng trong phân thân, chờ Windows đăng xuất xong rồi bấm "Khởi động phân thân".

## Lưu ý

- Trong lúc phân thân đang mở, Windows không khởi động lại hay tắt máy được, hãy đăng xuất phân thân trước.
- Khi đăng nhập phân thân, các phần mềm đã cài tự khởi động khi bật máy cũng sẽ khởi động thêm một bản trong phân thân, có thể xung đột với cùng phần mềm đó ở desktop chính (trợ lý tự nó đã xử lý trường hợp này). Nếu không cần, có thể tắt tự khởi động của chúng ở "Startup apps" (Ứng dụng khởi động) trong Task Manager.
- Một số phần mềm không chạy đồng thời ở hai desktop được, ví dụ chính game, trình khởi chạy HoYoverse, và trình duyệt dùng cùng hồ sơ người dùng. Khi phân thân chạy game, desktop chính không mở game được nữa.
- Lần đầu đăng nhập phân thân khá chậm. Khi cần chạy nhiệm vụ nhiều lần, có thể giữ phân thân mở, chỉ ẩn cửa sổ, đỡ phải đăng nhập lại mỗi lần.

## Câu hỏi thường gặp

### Thông báo khi khởi động hoặc kết nối

| Thông báo | Cách xử lý |
| --- | --- |
| Vui lòng kết thúc nhiệm vụ ở desktop chính trước rồi mới kết nối phân thân | Trợ lý hoặc dòng lệnh ở desktop chính đang chạy nhiệm vụ, khởi động game, hoặc đang chờ thực hiện thao tác sau khi xong. Chờ nó kết thúc hoặc dừng nhiệm vụ trước |
| Một trợ lý khác đang dùng Phân thân màn hình | Trợ lý cài ở vị trí khác, hoặc trợ lý trong tài khoản Windows khác đã mở phân thân. Một máy tính cùng lúc chỉ có một phân thân, hãy đăng xuất ở bên đó trước |
| Vui lòng chạy trợ lý bằng quyền quản trị viên | Bật phiên con cục bộ cần quyền quản trị viên, hãy mở lại trợ lý bằng quyền quản trị viên |
| Phiên N đã chiếm Phân thân màn hình. Vui lòng đăng xuất phiên đó rồi thử lại | Trợ lý không xác nhận được phiên đó có kết nối lại được không. Hãy đăng xuất phân thân ở cửa sổ điều khiển cũ trước. Nếu cửa sổ cũ đã thoát, có thể kiểm tra ID phiên ở trang "Users" (Người dùng) trong Task Manager, xác nhận là phân thân rồi đăng xuất |
| Vui lòng khởi động trợ lý bằng tài khoản đang đăng nhập desktop hiện tại | Trợ lý được khởi động bằng tài khoản khác (ví dụ "Run as different user"). Hãy khởi động bằng tài khoản đang đăng nhập Windows |
| Tài khoản đăng nhập phân thân khác với desktop chính | Khi đăng nhập phân thân đã dùng tài khoản khác, hãy đăng nhập bằng tài khoản hiện tại |
| Kết nối phân thân thất bại (RDP 516) | [Kiểm tra kết nối phiên con của máy](#rdp-516) |
| Kết nối phân thân thất bại (RDP 4871) | Windows đã giới hạn kiểu đăng nhập. Khi phát hiện chế độ "Chỉ khách", có thể bấm "Điều chỉnh và thử lại"; cách xử lý cụ thể xem mục "Nhập mật khẩu xong báo không đúng" bên dưới |
| Kết nối phân thân thất bại (mã lỗi RDP khác) | Con số là mã lỗi Windows đưa ra, khi phản hồi hãy gửi kèm. Trước tiên mở lại trợ lý, vẫn thất bại thì khởi động lại máy rồi thử lại. Nếu đã hiện khung đăng nhập và báo sai thông tin xác thực, xem mục "Nhập mật khẩu xong báo không đúng" bên dưới |
| Kết nối phân thân quá thời gian | Không đăng nhập xong trong 90 giây. Lần đầu đăng nhập khá chậm, có thể thử lại; nếu đã hiện cửa sổ nhập mật khẩu, xem nó có bị cửa sổ khác che không |
| Chờ trợ lý trong phân thân khởi động quá thời gian | Bấm "Mở trợ lý" thử lại |
| Danh tính phiên đã thay đổi, vui lòng kiểm tra phân thân trong Windows | Phân thân đã bị đăng xuất hoặc thay thế ở nơi khác (ví dụ đăng xuất trong Task Manager). Đóng cửa sổ phân thân rồi khởi động lại |
| Chờ phân thân đăng xuất quá thời gian | Windows không đăng xuất được phân thân trong 20 giây. Bấm "Đăng xuất phân thân" lần nữa, hoặc đăng xuất ở trang "Users" trong Task Manager |

### RDP 516

516 (0x204) nghĩa là Windows không thiết lập được kết nối RDP tới phiên con của máy. Trước tiên hãy thoát hẳn trợ lý rồi mở lại, vẫn thất bại thì khởi động lại Windows rồi thử lại một lần. Chi tiết xem [giải thích mã lỗi RDP của Microsoft](https://learn.microsoft.com/en-us/windows/win32/termserv/imstscaxevents-ondisconnected).

Chạy các lệnh sau trong PowerShell để xem trạng thái dịch vụ Remote Desktop và DLL mà nó nạp.

```powershell
Get-Service TermService | Select-Object Status, StartType
Get-ItemPropertyValue 'HKLM:\SYSTEM\CurrentControlSet\Services\TermService\Parameters' ServiceDll
```

- Nếu `ServiceDll` trỏ tới DLL bên thứ ba, hoặc hệ thống từng cài các bản vá remote desktop nhiều người dùng như SuperRDP, RDP Wrapper, hãy ưu tiên kiểm tra xung đột bản vá. Có thể dùng chức năng gỡ cài đặt hoặc khôi phục của công cụ gốc để trả lại dịch vụ remote desktop gốc của Windows, khởi động lại rồi thử. Xem [ghi chép tái hiện SuperRDP của BetterGI](https://github.com/babalae/better-genshin-impact/issues/3409#issuecomment-5220177847).
- Nếu không tìm thấy `TermService`, hoặc kiểu khởi động là `Disabled`, hãy kiểm tra xem công cụ cắt giảm hoặc tối ưu hệ thống có gỡ bỏ hay vô hiệu hóa "Remote Desktop Services" không, thử khôi phục cấu hình hệ thống trước khi công cụ đó sửa đổi.

Vẫn báo lỗi thì hãy phản hồi phiên bản trợ lý, phiên bản Windows và số build mà `winver` hiển thị, đầu ra của các lệnh trên, và có từng cài bản vá remote desktop nhiều người dùng hay không. Có thể đồng thời đính kèm sự kiện 226 và 1026 quanh thời điểm báo lỗi trong Event Viewer ở "Applications and Services Logs → Microsoft → Windows → TerminalServices-RDPClient → Operational".

### Thông báo khi chạy nhiệm vụ

| Thông báo | Cách xử lý |
| --- | --- |
| Phân thân màn hình cần khởi động trực tiếp game cục bộ | Ở "Cài đặt → Cách chạy → Đường dẫn game" mở rộng "Cách khởi động game", chọn "Khởi động trực tiếp" |
| Vui lòng điền đường dẫn game cục bộ trong cài đặt trước | Chọn `StarRail.exe` ở "Cài đặt → Cách chạy → Đường dẫn game" |
| Vui lòng đóng game trong phiên desktop khác trước | Game ở desktop chính vẫn đang mở, đóng đi rồi mới chạy nhiệm vụ trong phân thân |
| Vui lòng đóng Phân thân màn hình trước rồi mới cài cập nhật | Đăng xuất phân thân rồi mới cài cập nhật |

### Lần nào kết nối cũng phải nhập mật khẩu

Ở thanh dưới trang giải thích phân thân bấm "Tự động đăng nhập", kiểm tra tên tài khoản Windows. Nếu tên tài khoản trống hoặc cần sửa, có thể điền vào ô nhập tên tài khoản đầy đủ đang hiển thị ở khung đăng nhập hệ thống. Nhập mật khẩu tài khoản và bấm "Lưu mật khẩu". Sau này bấm "Khởi động phân thân" sẽ dùng thông tin xác thực này, desktop chính có thể tiếp tục dùng PIN. Mật khẩu được lưu trong Windows Credential Manager của máy, các chương trình khác chạy bằng danh tính người dùng Windows hiện tại cũng có thể đọc được.

Khi đã lưu mật khẩu, mỗi lần mở "Tự động đăng nhập" đều hiện "Đã lưu mật khẩu phân thân", ô tài khoản ở chế độ chỉ đọc. Bấm "Xóa mật khẩu" sẽ xóa ngay thông tin xác thực này trên máy, cửa sổ lập tức trở lại ô tài khoản và mật khẩu có thể sửa. Cần đổi mật khẩu thì cứ nhập mật khẩu mới rồi lưu. Khi chưa lưu mật khẩu, bấm thẳng "Khởi động phân thân" và đăng nhập theo hướng dẫn của Windows là được.

Nếu Windows vẫn yêu cầu nhập mật khẩu tài khoản, có thể giữ phân thân mở, chỉ ẩn cửa sổ, sau đó tiếp tục chạy nhiệm vụ trong cùng phiên.

### Nhập mật khẩu xong báo không đúng

Nếu hiện "Kết nối phân thân thất bại (RDP 4871)", hoặc Windows báo "The system administrator has restricted the types of logon (network or interactive) that you may use", cũng có thể do kiểu xác thực "Chỉ khách". Trợ lý phát hiện cài đặt này sẽ đưa ra nút "Điều chỉnh và thử lại". Nếu không có nút hoặc điều chỉnh rồi vẫn thất bại, hãy xuất gói chẩn đoán để phản hồi, kiểm tra thêm các giới hạn đăng nhập khác.

Nếu Windows liên tục báo "Your credentials did not work", "The logon attempt failed", trước tiên bấm "Cancel" trong ô mật khẩu, quay về cửa sổ phân thân của trợ lý. Hủy xong có thể hiện "Kết nối phân thân thất bại (RDP 1)".

Khi Windows dùng kiểu xác thực "Chỉ khách", trợ lý sẽ hiện "Điều chỉnh và thử lại" cạnh thông báo lỗi. Đọc ảnh hưởng trong thông báo rồi bấm, trợ lý sẽ đổi kiểu xác thực thành "Cổ điển", xác thực theo danh tính tài khoản thật, và tự kết nối lại phân thân.

Cài đặt này cũng ảnh hưởng tới cách truy cập các tài nguyên như thư mục chia sẻ của máy. Trợ lý sẽ lưu giá trị gốc; cần hoàn tác thì ở trang giải thích khi chưa kết nối phân thân bấm "Khôi phục cài đặt xác thực". Khôi phục xong, phân thân có thể lại không kết nối được. Nếu khi sửa báo thiếu quyền, hãy mở lại trợ lý bằng quyền quản trị viên; nếu cài đặt do tổ chức quản lý, hãy liên hệ quản trị viên.

Với trợ lý bản cũ không có nút này, có thể nhấn `Win + R`, gõ `secpol.msc`, trong "Local Policies → Security Options" tìm "Network access: Sharing and security model for local accounts". Nếu hiện là "Guest only" (Chỉ khách), đổi thành "Classic" (Cổ điển), rồi thoát hẳn trợ lý và mở lại, thử lại một lần.

Nếu không phát hiện chế độ "Chỉ khách", tiếp tục kiểm tra tài khoản Windows:

- Khi dùng tài khoản Microsoft, ở "Settings → Accounts → Sign-in options" tắt mục "For improved security, only allow Windows Hello sign-in for Microsoft accounts on this device" (tên cụ thể theo hệ thống), khởi động lại máy rồi thử.
- Sau khi đổi mật khẩu tài khoản Microsoft trên web, máy có thể chưa đồng bộ mật khẩu mới. Có thể chạy `runas /u:MicrosoftAccount\email_tài_khoản_của_bạn cmd` trong Command Prompt, nhập mật khẩu mới theo hướng dẫn để đồng bộ một lần.
- Vẫn không được thì có thể chuyển sang đăng nhập Windows bằng tài khoản cục bộ.

### Không muốn dùng nữa thì sao

Bấm "Đăng xuất phân thân" là được, mọi thứ trong phân thân sẽ đóng, trợ lý ở desktop chính tự khôi phục. Phiên con cục bộ đã bật là một cài đặt hệ thống của Windows, sẽ tiếp tục được giữ, không ảnh hưởng việc sử dụng hằng ngày.
