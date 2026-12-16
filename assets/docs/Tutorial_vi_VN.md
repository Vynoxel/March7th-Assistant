# Hướng dẫn sử dụng

> Muốn dùng trên điện thoại Android? Hãy xem [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md). Trang này nói về bản máy tính.

Bài hướng dẫn này bắt đầu từ bước tải về, dẫn bạn từng bước tới mục tiêu "mỗi ngày để Trợ lý March 7th tự làm xong nhiệm vụ hằng ngày". Nếu dùng lần đầu, chỉ cần đọc một lượt từ trên xuống là đủ.

Muốn tra toàn bộ tùy chọn của một cài đặt, hoặc tìm hiểu cách dùng nâng cao như dòng lệnh, thư mục dữ liệu, hãy xem [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md).

## Chuẩn bị trước khi bắt đầu

Trợ lý cần một nơi để chạy game. Lần đầu mở, nó sẽ hỏi bạn chọn kiểu nào, hãy xem kiểu nào hợp với bạn:

| Cách chạy | Game chạy ở đâu | Phù hợp với ai |
|------|------|------|
| Client cục bộ | Honkai: Star Rail cài trên máy tính của bạn | Máy tính Windows, hỗ trợ mọi nhiệm vụ, khuyên dùng nhất |
| Cloud Star Rail | Game đám mây trong trình duyệt | Máy Mac, Linux, hoặc người không muốn tốn card đồ họa, cần có thời lượng game đám mây |
| Thiết bị Android | Điện thoại nối bằng cáp, hoặc trình giả lập Android trên máy tính | Người chỉ muốn Tiêu thể lực, làm Huấn luyện hằng ngày, cần Android 10 trở lên, hỗ trợ server chính thức, server Bilibili, server quốc tế và Cloud Star Rail |
| PlayCover | Bản game iOS chạy qua PlayCover trên Mac | Mac chip Apple Silicon, hỗ trợ Tiêu thể lực, Huấn luyện hằng ngày, Nhận thưởng và Dư Âm Chiến Đấu |

Nếu chọn "Client cục bộ", trước khi bắt đầu hãy kiểm tra mấy việc sau:

1. Dùng Honkai: Star Rail bản PC, đã tự đăng nhập một lần và vào game bình thường.
2. Ngôn ngữ game là Tiếng Trung giản thể.
3. Tắt những thứ che hoặc làm thay đổi hình ảnh game, ví dụ hiển thị FPS, MSI Afterburner, các phần mềm hỗ trợ game, HDR và bộ lọc game của card NVIDIA.

Thường không cần tự chỉnh độ phân giải: khi bật tự động đổi độ phân giải và để trợ lý khởi động game, nó sẽ tự đổi độ phân giải thành 1920×1080 và tắt Auto HDR. Với game đã mở sẵn, khi chạy nhiệm vụ cục bộ nó cũng sẽ thử điều chỉnh; cửa sổ thường cần vừa với vùng khả dụng của màn hình hiện tại. Nếu chỉnh không thành công, hãy vào cài đặt game đổi sang chế độ cửa sổ 1920×1080, không dùng được chế độ cửa sổ thì chọn toàn màn hình.

> Trợ lý thao tác bằng cách "nhìn" hình ảnh game. Nếu hình ảnh bị cửa sổ nổi che, hoặc màu sắc bị bộ lọc thay đổi, nó sẽ nhận nhầm nút và nhiệm vụ sẽ thất bại.

## Tải về và mở

> Dự án này miễn phí và mã nguồn mở, nếu bạn phải trả tiền để mua thì hãy hoàn tiền ngay. Dự án đã bị ảnh hưởng nghiêm trọng vì bị bán lại, thấy ai bán lại xin hãy giúp tố cáo.

### Windows

1. Mở [trang tải về](https://github.com/moesnow/March7thAssistant/releases/latest), cuộn xuống cuối trang.
2. Tải gói đầy đủ có tên kiểu `March7thAssistant_full.zip` hoặc `March7thAssistant_full.7z`.
3. Nhấp chuột phải vào tệp đã tải, chọn "Extract All" (Giải nén tất cả), hoặc dùng phần mềm giải nén như 7-Zip. Hãy giải nén ra một thư mục bạn tìm được, đừng nhấp đúp chạy thẳng trong tệp nén.
4. Mở thư mục vừa giải nén, nhấp đúp `March7th Launcher.exe`.
5. Lần đầu mở sẽ hiện "Tuyên bố miễn trừ trách nhiệm", đọc xong thì bấm đồng ý.

> Trợ lý có tích hợp dịch vụ bên thứ ba [Mirror酱](https://mirrorchyan.com/?source=m7a-tutorial). Nếu tải chậm ở Trung Quốc đại lục, có thể thử [Mirror酱 tải tốc độ cao](https://mirrorchyan.com/zh/download?rid=March7thAssistant&os=&arch=&channel=stable&source=m7a-tutorial).

### macOS

> Lưu ý bản Việt hóa: repo này hiện chỉ build bản Windows và Android. Gói `.dmg` cho macOS là của bản gốc, giao diện chưa có tiếng Việt.

Gói cài hiện hỗ trợ **Mac chip Apple Silicon (dòng M)**, yêu cầu **macOS 15 trở lên** (Mac chip Intel hãy chạy từ mã nguồn theo hướng dẫn ở trang chủ dự án).

1. Mở [trang tải về](https://github.com/moesnow/March7thAssistant/releases/latest), cuộn xuống cuối, tải `March7thAssistant_full_macos_arm64.dmg`.
2. Nhấp đúp mở file `.dmg` vừa tải, kéo "三月七小助手" (tên file thật trên hệ thống không phải tiếng Trung và trong Terminal là `March7th Assistant.app`) vào thư mục "Applications" bên phải.
3. Trong "Applications", nhấp đúp mở "三月七小助手". Lần đầu mở sẽ hiện "Tuyên bố miễn trừ trách nhiệm", đọc xong thì bấm đồng ý.

**Lần đầu mở gặp cảnh báo bảo mật thì làm sao?**

Dự án miễn phí, không mua tài khoản nhà phát triển Apple nên ứng dụng chưa được Apple công chứng. Sau khi tải qua trình duyệt và kéo vào "Applications", macOS gắn nhãn cách ly (`com.apple.quarantine`), lần đầu mở thường gặp một trong hai thông báo:

- **"Không thể xác minh nhà phát triển" / "Apple không thể kiểm tra phần mềm độc hại"**: chặn bảo mật thông thường với ứng dụng mã nguồn mở chưa công chứng.
- **"Đã bị hỏng, không thể mở"**: có thể do cách ly với ứng dụng chưa công chứng, cũng có thể do gói cài **tải chưa đủ hoặc nguồn bất thường** nên hỏng thật. **Hãy xác nhận gói cài từ [GitHub Releases](https://github.com/moesnow/March7thAssistant/releases/latest) chính thức hoặc Mirror酱 (chạy `shasum -a 256 ~/Downloads/March7thAssistant_full_macos_arm64.dmg` trong Terminal và so với mã SHA-256 ghi cạnh file trên trang phát hành, hoặc tải lại)**, rồi mới cho phép ứng dụng.

Hai cách dưới đây chỉ cho phép riêng trợ lý, không cần tắt bảo vệ của hệ thống:

- **Cách 1 (khuyên dùng: xác minh nguồn rồi xóa nhãn cách ly của riêng ứng dụng)**: không cần mật khẩu quản trị.
  1. Mở "Terminal" (nhấn `Command + Space`, gõ `Terminal` rồi Enter).
  2. Dán lệnh dưới đây vào Terminal và nhấn Enter (phải dùng tên file tiếng Anh `March7th Assistant.app`):

```bash
xattr -dr com.apple.quarantine "/Applications/March7th Assistant.app"
```

  3. Không báo lỗi là xong, quay lại "Applications" mở lại "三月七小助手" (nếu vẫn báo hỏng, hãy tải lại gói chính thức và đối chiếu SHA-256). Sau lần đầu, tự cập nhật trong app qua **GitHub** hoặc **Mirror酱** thường không cần chạy lại lệnh này; nếu tự tải DMG cài đè mà lại bị chặn, xác nhận file đầy đủ rồi chạy lại lệnh.
- **Cách 2 (cho phép bằng giao diện, chỉ hợp khi báo "Không thể xác minh nhà phát triển")**: bấm "Xong" đóng thông báo, mở "System Settings" → "Privacy & Security", kéo xuống tìm "三月七小助手" bị chặn (hệ thống không phải tiếng Trung hiện `March7th Assistant`), bấm "Open Anyway" rồi nhập mật khẩu máy. Không thấy nút "Open Anyway" thì xác nhận nguồn và file đầy đủ rồi dùng cách 1.

> Chỉ cần cho phép riêng trợ lý, đừng tắt Gatekeeper ("mọi nguồn") hay tắt System Integrity Protection (SIP) của cả hệ thống.

## Trình hướng dẫn cài đặt lần đầu

Sau khi đồng ý tuyên bố miễn trừ trách nhiệm, trợ lý sẽ mở trình hướng dẫn cài đặt lần đầu. Đi theo nó hết năm bước là xong phần cài đặt cơ bản.

1. **Game chạy ở đâu?** Chọn "Client cục bộ" (trên macOS là "PlayCover"), "Cloud Star Rail" hoặc "Thiết bị Android". Chơi trên máy tính Windows thì chọn Client cục bộ là được.
2. **Tìm game.** Client cục bộ sẽ tự tìm game. Không tìm thấy thì bấm "Chọn StarRail.exe", vào thư mục cài game để chọn nó. Bản Epic cần bật "Khởi động qua Epic". Game đám mây và thiết bị Android ở bước này sẽ chọn trình duyệt hoặc kết nối thiết bị (Mac Apple Silicon chơi game đám mây mặc định nên dùng "Có sẵn trong hệ thống (WebKit)", không cần tải gì là chạy được).
3. **Mỗi ngày muốn trợ lý làm gì?** Bật các nhiệm vụ bạn muốn làm mỗi ngày, rồi chọn phó bản cần cày khi Tiêu thể lực. Cũng có thể bấm các tùy chọn sau "Chọn nhanh" để chọn một nhóm cùng lúc.
4. **Khi nào chạy?** Chọn một trong ba: "Tôi tự bấm bắt đầu", "Chạy hẹn giờ hằng ngày", "Chạy sau khi đăng nhập Windows" (trên macOS chỉ có hai mục đầu). Mục "Sau khi chạy xong" bên dưới có thể chọn tắt máy, ngủ… khi làm xong.
5. **Làm xong thì báo cho bạn thế nào?** Muốn nhận kết quả trên điện thoại thì chọn một kênh gửi thông báo. Không cần thì bỏ qua luôn.

Mỗi bước bấm "Tiếp" đều được lưu, đóng giữa chừng cũng không mất. Cuối cùng bấm "Hoàn tất cài đặt".

Muốn cài đặt lại từ đầu, mở "Cài đặt → Nâng cao → Trình hướng dẫn cài đặt lần đầu". Người dùng nâng cấp từ bản cũ sẽ không tự thấy trình hướng dẫn, cũng mở từ đây.

> Đừng chọn nhầm game: `launcher.exe` là trình khởi chạy, game thật là `StarRail.exe` trong thư mục `Star Rail Game`. Sau này muốn đổi, có thể vào "Cài đặt → Cách chạy → Client cục bộ → Đường dẫn game" để chọn lại.

## Làm quen với giao diện chính

Bên trái cửa sổ chính là thanh bên, các trang hay dùng đều ở đây:

| Thanh bên | Dùng để làm gì |
|------|------|
| Tổng quan | Trang chủ. Xem Sức Mạnh Khai Phá và hôm nay đã làm gì, bấm "Bắt đầu Chạy toàn bộ" |
| Nhiệm vụ | Quyết định từng nhiệm vụ có làm không, làm thế nào, ví dụ Tiêu thể lực cày phó bản nào |
| Chạy | Xem đang làm bước nào, lịch sử chạy trước đây, thêm lịch hẹn giờ |
| Lịch sử Warp | Xem, nhập và xuất lịch sử Warp |
| Hộp công cụ | Các công cụ nhỏ dùng riêng như tự động hội thoại, ảnh chụp game, mã đổi quà |
| Quy trình | Tự ghép các bước tự động hóa, thường không cần dùng |
| Trợ giúp | Chính là tài liệu bạn đang đọc |

Dưới cùng thanh bên là "Khởi động game", "Ủng hộ" và "Cài đặt". Trên cùng thanh bên có ô tìm kiếm: quên mất một cài đặt nằm ở đâu thì nhấn `Ctrl+K`, gõ tên rồi Enter là nhảy tới. Thẻ tài khoản phía trên dùng để quản lý nhiều tài khoản, chỉ chơi một tài khoản thì có thể bỏ qua.

## Bắt đầu chạy

### Chạy toàn bộ

Hay dùng nhất là "Bắt đầu Chạy toàn bộ" ở trang Tổng quan. Nó sẽ làm từ đầu đến cuối theo các nội dung đã bật ở trang "Nhiệm vụ": nhận mã đổi quà, làm Huấn luyện hằng ngày, Tiêu thể lực, đánh nội dung hằng tuần, cuối cùng nhận phần thưởng.

Không cần lo làm trùng. Nội dung hôm nay đã làm xong, hoặc chưa tới giờ làm mới, đều sẽ tự bỏ qua. Nội dung hằng ngày làm mới lúc 4 giờ sáng mỗi ngày, nội dung hằng tuần thường làm mới lúc 4 giờ sáng thứ Hai. Nếu chơi server quốc tế, hãy đổi "Cài đặt → Game và khởi động → Thời gian làm mới game" thành giờ làm mới đã quy đổi theo giờ trên máy tính.

Trước khi bắt đầu có thể nhìn qua mục "Chạy toàn bộ sẽ làm" ở dưới trang Tổng quan, những việc lần này sẽ làm đều được liệt kê theo thứ tự ở đó. Muốn đổi thứ tự, bấm "Sắp xếp lại" ở góc trên bên phải thẻ.

> Client cục bộ mặc định chạy ở cửa sổ chính. Trong lúc chạy trợ lý sẽ điều khiển chuột và bàn phím, thời gian này tạm thời đừng dùng máy tính. Muốn vừa treo máy vừa dùng máy tính, hãy xem [Chạy nền](/assets/docs/Background_vi_VN.md).

Muốn dừng giữa chừng, nhấn `F10`. Muốn tạm dừng một chút, nhấn `F8`, nhấn lần nữa để tiếp tục. Hai phím này có thể đổi trong "Cài đặt → Phím tắt".

### Chỉ làm một việc

Khi không muốn làm hết một lượt, có hai cách:

- **Khởi động nhanh**: trang Tổng quan mặc định có hai nút "Hằng ngày", "Tiêu thể lực" và hai menu "Chiến Tranh Tiền Tệ", "Vũ Trụ Sai Phân", bấm một cái là bắt đầu. Bấm "Sửa" để thêm các thao tác hay dùng của bạn.
- **Chạy một mục**: bấm "Chạy một mục" ở trang Tổng quan, chọn một nhiệm vụ trong danh sách để chạy riêng.

"Hằng ngày" chỉ làm nhóm việc mỗi ngày: mã đổi quà, sự kiện, Dư Âm Chiến Đấu, Tiêu thể lực, Huấn luyện hằng ngày, cuối cùng nhận phần thưởng. Khác với Chạy toàn bộ, nó không xét hôm nay đã làm chưa, mục nào đã bật đều sẽ làm lại một lần.

## Chọn phó bản để cày

Phần này cho bạn biết Sức Mạnh Khai Phá sẽ được tiêu vào đâu. Mở "Nhiệm vụ → Tiêu thể lực → Cày gì", ở đây chia làm ba bước từ trên xuống:

1. **Kế hoạch thể lực**: cày theo phó bản và số lần bạn liệt kê.
2. **Mục tiêu bồi dưỡng**: tự chọn phó bản theo mục tiêu bồi dưỡng đặt trong game.
3. **Phó bản mặc định**: chọn một loại phó bản và tên phó bản, Sức Mạnh Khai Phá còn lại đều cày nó.

Bước trước không dùng được hoặc đã cày xong thì mới tới bước sau. Bên phải mỗi bước đều ghi rõ với cài đặt hiện tại có cày tới nó hay không.

Mới bắt đầu dùng thì chỉ cần chọn phó bản muốn cày ở "Phó bản mặc định" là được, hai bước đầu có thể tạm bỏ qua. Muốn dùng Sức Mạnh Khai Phá Dự Bị hoặc Nhiên Liệu khi không đủ Sức Mạnh Khai Phá, hãy bật ở "Nhiệm vụ → Tiêu thể lực → Khi không đủ Sức Mạnh Khai Phá".

Muốn xem toàn bộ tùy chọn của Tiêu thể lực, xem mục "Tiêu thể lực" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#tiêu-thể-lực).

## Tự động chạy mỗi ngày

Phần này giúp trợ lý mỗi ngày tự bắt đầu làm việc, không cần bạn canh.

### Thêm lịch hẹn giờ

1. Mở "Chạy → Lịch hẹn giờ".
2. Bấm "Thêm lịch hẹn giờ".
3. Nhiệm vụ thường chọn "Chạy toàn bộ", rồi chọn giờ và các ngày trong tuần, bấm xác nhận.

> Đến giờ, trợ lý phải đang mở và máy tính phải đang thức thì lịch mới chạy, giờ đã lỡ sẽ không chạy bù. Khi đóng cửa sổ chọn "Thu nhỏ xuống khay" là được, khay là vùng biểu tượng nhỏ cạnh đồng hồ ở góc dưới bên phải màn hình. Muốn sau này đóng cửa sổ đều tự làm vậy, vào "Cài đặt → Giao diện và cửa sổ → Khi đóng cửa sổ" chọn "Thu nhỏ xuống khay".

### Tắt máy hoặc ngủ sau khi làm xong

Mở "Cài đặt → Sau khi xong nhiệm vụ → Sau khi xong nhiệm vụ", chọn "Tắt máy", "Ngủ"… Các thao tác như tắt máy, ngủ sẽ không làm ngay mà chờ một lúc, còn kịp hủy.

### Tự mở trợ lý sau khi bật máy

Mở "Cài đặt → Nâng cao → Khởi động và quyền → Khởi động khi người dùng đăng nhập". Sau này đăng nhập Windows, trợ lý sẽ tự mở và không hiện cửa sổ xác nhận quyền quản trị viên. Bấm "Cấu hình" để chọn thu nhỏ xuống khay sau khi mở, hoặc bắt đầu nhiệm vụ luôn.

Muốn hoàn toàn không phải đụng vào máy tính, bạn còn cần tự cài Windows tự động đăng nhập khi bật máy.

## Nội dung hằng tuần

Nội dung hằng tuần mặc định không bật hết. Muốn Chạy toàn bộ làm luôn, hãy bật nó ở trang nhiệm vụ tương ứng:

- **Chiến Tranh Tiền Tệ**: sau khi bật "Nhiệm vụ → Chiến Tranh Tiền Tệ → Đưa vào Chạy toàn bộ", Chạy toàn bộ sẽ tự đi đánh khi phần thưởng điểm tuần này chưa nhận đủ. Mặc định dùng Ván cờ ép xung và cấp bậc thấp nhất, Ván cờ ép xung phải mở khóa trong game trước. Muốn cày điểm thăng cấp hoặc leo cấp bậc, chọn trong "Cấu hình nhanh" cùng trang. Chỉ hỗ trợ client PC Tiếng Trung giản thể.
- **Vũ Trụ Sai Phân**: sau khi bật "Nhiệm vụ → Vũ Trụ Sai Phân → Đưa vào Chạy toàn bộ", mỗi tuần tự nhận phần thưởng điểm.
- **Treasures Lightward**: trong "Nhiệm vụ → Treasures Lightward" bật riêng Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu và Ảo Ảnh Tận Thế, rồi sắp xếp đội hình cần dùng. Nên xếp đội hình trước rồi mới giao cho Chạy toàn bộ.
- **Dư Âm Chiến Đấu**: sau khi bật "Nhiệm vụ → Dư Âm Chiến Đấu", ba lượt Dư Âm Chiến Đấu mỗi tuần sẽ được ưu tiên dùng Sức Mạnh Khai Phá để hoàn thành. Có thể chọn đánh boss nào, bắt đầu đánh từ thứ mấy.
- **Càn quét bản đồ**: bật ở "Nhiệm vụ → Càn quét bản đồ". Trước khi dùng hãy mở hết các điểm neo cần thiết, hoàn thành các nhiệm vụ gây cản trở dịch chuyển và tìm đường, và đặt FPS game là 60.

> "Vũ Trụ Mô Phỏng" trong cùng trang đã ngừng bảo trì, gặp vấn đề hãy chuyển sang dùng Vũ Trụ Sai Phân.

Toàn bộ tùy chọn của từng nhiệm vụ, xem mục "Nhiệm vụ" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#nhiệm-vụ).

## Xem kết quả chạy

Trang "Chạy" ở thanh bên chia làm ba phần: Lần chạy hiện tại, Lịch sử chạy và Lịch hẹn giờ.

- **Lần chạy hiện tại**: hiển thị đang làm bước nào. Nếu tạm thời cần dùng máy tính, có thể bấm "Lần này không chạy" ở cuối thẻ, chỉ ảnh hưởng lần này.
- **Lịch sử chạy**: liệt kê kết quả từng lần chạy theo ngày. Bấm vào một bản ghi để xem từng bước có thành công không, lý do thất bại.
- **Lịch hẹn giờ**: những lúc sẽ chạy trong bảy ngày tới đều liệt kê ở đây.

Muốn nhận kết quả trên điện thoại, mở "Cài đặt → Gửi thông báo", chọn một kênh bạn hay dùng trong "Thêm kênh". Ví dụ email (SMTP), hoặc Telegram, Discord… Trang điền thông tin thường có "Xem hướng dẫn", điền theo đó xong bấm "Kiểm thử" để xác nhận nhận được tin nhắn.

## Nhiều tài khoản

Nếu bạn có nhiều tài khoản, trợ lý có thể làm lần lượt cho từng tài khoản theo thứ tự. Hiện chỉ hỗ trợ "Client cục bộ" trên máy tính Windows.

1. Đăng nhập tài khoản thứ nhất trong game, chờ tới khi thấy nhân vật.
2. Bấm thẻ tài khoản trên cùng thanh bên, bấm "Thêm tài khoản", kiểm tra UID, điền một tên ghi chú. Tài khoản server chính thức Trung Quốc còn phải điền "Tài khoản hiển thị trong khung đăng nhập", điền đúng như hiển thị trong khung đăng nhập của game, ví dụ `138******66`. Cuối cùng bấm "Thêm".
3. Trong game đổi sang đăng nhập tài khoản tiếp theo, lặp lại bước 2. Khi đăng xuất tài khoản server chính thức Trung Quốc, nhớ chọn "Đăng xuất và giữ bản ghi đăng nhập".
4. Bật "Chạy luân phiên nhiều tài khoản", rồi bấm "Chạy luân phiên tất cả".

Khi thêm còn phải điền thông tin gì, hai cách đổi tài khoản khác nhau thế nào, xem mục "Tài khoản và luân phiên nhiều tài khoản" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#tài-khoản-và-luân-phiên-nhiều-tài-khoản).

## Gặp sự cố

Khi nhiệm vụ thất bại hoặc trợ lý bấm sai chỗ, hãy kiểm tra theo thứ tự sau:

1. Mở "Lịch sử chạy" ở trang "Chạy", bấm vào lần thất bại, xem lý do thất bại.
2. Mở "Ảnh chụp game" trong "Hộp công cụ", bấm "Chụp cửa sổ game". Xem hình ảnh trợ lý nhìn thấy có đúng không, ví dụ có bị che không, có bị đen màn hình không.
3. Xem [Câu hỏi thường gặp](/assets/docs/FAQ_vi_VN.md), phần lớn vấn đề đều có câu trả lời.
4. Vẫn chưa giải quyết được thì báo cáo lần chạy bị lỗi cho chúng tôi: trong "Lịch sử chạy" bấm vào lần thất bại, rồi bấm "Báo cáo sự cố". Khi trang chủ hiện "Cần xử lý", bấm "Báo cáo sự cố" ở đó cũng được.

Cửa sổ mở ra sẽ liệt kê nội dung sẽ gửi: nhật ký lần chạy này, thông tin máy tính và hình ảnh game lúc xảy ra lỗi. Hình ảnh game đã che UID và thông tin cá nhân, bấm ảnh thu nhỏ để phóng to kiểm tra, không muốn đính kèm thì có thể tắt. Muốn nói thêm thì điền vào "Mô tả thêm", ví dụ bị kẹt ở màn hình nào, trước đây có dùng bình thường không. Đừng điền số QQ hoặc số điện thoại.

Bấm "Báo cáo một chạm", thành công sẽ hiện một mã (ví dụ A7K3-F9QX). Nếu cần phản hồi, bấm "Sao chép mã" và kèm mã này, chúng tôi sẽ tìm được bản ghi lần đó.

Nội dung báo cáo chỉ nhà phát triển xem được, nhật ký và ảnh chụp màn hình thường được lưu 30 ngày. Mỗi lần chạy chỉ báo cáo được một lần, muốn bổ sung tình hình thì gửi mã kèm mô tả cho chúng tôi. Nếu lần nào cũng gặp lỗi, hãy đổi "Cài đặt → Nâng cao → Mức nhật ký" thành "Chi tiết" trước, chạy lại một lần và báo cáo lần đó, chúng tôi sẽ thấy được nhiều chi tiết hơn.

Khi tạm thời không báo cáo được (ví dụ mạng kém), bấm "Xuất gói chẩn đoán" trong cửa sổ này, hoặc xuất ở "Cài đặt → Dữ liệu và sao lưu". Gói chẩn đoán cũng tự động ẩn thông tin nhạy cảm, kiểm tra lại một lượt không có thông tin cá nhân rồi tải lên [GitHub Issues](https://github.com/moesnow/March7thAssistant/issues).

## Cập nhật

- **Windows**: khi có phiên bản mới sẽ hiện thông báo, bấm tải về là được. Cũng có thể bấm "Kiểm tra cập nhật" ở "Cài đặt → Giới thiệu", hoặc nhấp đúp `March7th Updater.exe` trong thư mục. Muốn cập nhật thủ công, tải gói đầy đủ mới, giải nén rồi chép đè toàn bộ tệp vào thư mục cũ; cài đặt của bạn được lưu trong `userdata` ở thư mục đó, chép đè để cập nhật sẽ không mất.
- **macOS**: hỗ trợ tự cập nhật trong app qua **GitHub** hoặc **Mirror酱**: khi có thông báo, bấm "Cập nhật ngay", chương trình tự tải và kiểm tra `.dmg` mới, thoát rồi thay `.app` tại chỗ và mở bản mới. Cũng có thể tự tải `March7thAssistant_full_macos_arm64.dmg` mới ở [trang tải về](https://github.com/moesnow/March7thAssistant/releases/latest), đóng trợ lý rồi kéo vào "Applications" chọn "Replace". Dữ liệu người dùng nằm ở `~/Library/Application Support/March7thAssistant/userdata`, tự cập nhật hay cài đè thủ công đều không mất cài đặt và bản ghi.

## Tài liệu khác

- [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md): giải thích đầy đủ từng trang, từng cài đặt, cùng dòng lệnh và thư mục dữ liệu.
- [Câu hỏi thường gặp](/assets/docs/FAQ_vi_VN.md): cách giải quyết lỗi, nhận diện thất bại, nhiều tài khoản…
- [Chạy nền](/assets/docs/Background_vi_VN.md): vừa treo máy vừa dùng máy tính.
- [Quy trình](/assets/docs/Workflow_vi_VN.md): tự ghép các bước tự động hóa.
- [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md): dùng trực tiếp trên điện thoại Android.
- [Trợ lý AI](/assets/docs/Agent_vi_VN.md): để trợ lý AI giúp bạn điều khiển trợ lý.
- [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md): chạy game trong một màn hình khác, hoàn toàn không chiếm màn hình hiện tại.
- [PlayCover (macOS)](/assets/docs/PlayCover_vi_VN.md): chạy bản game iOS trên Mac Apple Silicon (thử nghiệm).
- [Triển khai Docker](/assets/docs/Docker_vi_VN.md) và [Triển khai Termux trên Android](/assets/docs/Termux_vi_VN.md): chạy bằng game đám mây trên máy chủ hoặc điện thoại.
