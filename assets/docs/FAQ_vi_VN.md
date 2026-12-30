# Câu hỏi thường gặp

[Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin mới và hướng dẫn~](https://space.bilibili.com/3706960664857075)

### Q: Trợ lý luôn cập nhật thất bại / tốc độ tải chậm, phải làm sao?

A: March7thAssistant có tích hợp dịch vụ bên thứ ba [Mirror酱](https://mirrorchyan.com/?source=m7a-faq) (một nền tảng phân phối nội dung trả phí cho cộng đồng mã nguồn mở).

Họ cung cấp miễn phí giao diện kiểm tra cập nhật cho chúng tôi, nhưng việc tải về thì trả phí, người dùng phải trả tiền để dùng.

Tuy vậy, kể cả không mua dịch vụ tải của Mirror酱, sau khi phát hiện cập nhật bạn vẫn có thể chọn tải từ nguồn nước ngoài (GitHub) ở "Cài đặt → Cập nhật → Nguồn cập nhật"~

Nếu bạn mua và điền CDK, khi cập nhật sẽ không phải vật lộn với môi trường mạng của mình nữa, tải nhanh và ổn định hơn!

Đồng thời CDK cũng dùng được cho các dự án khác có tích hợp Mirror酱, ví dụ MAA.

[Tải lần đầu có thể bấm vào đây để tải tốc độ cao qua Mirror酱](https://mirrorchyan.com/zh/download?rid=March7thAssistant&os=windows&arch=&channel=stable&source=m7a-faq), gói cài macOS thì vào [trang tải macOS của Mirror酱](https://mirrorchyan.com/zh/download?rid=March7thAssistant&os=macos&arch=arm64&channel=stable&source=m7a-faq)

### Q: Có dùng trợ lý trên điện thoại được không?

A: Điện thoại Android có thể cài thẳng bản Android (cần điện thoại 64-bit Android 10 trở lên), game chạy trong màn hình ảo chạy nền, trong lúc chạy vẫn dùng điện thoại bình thường.

Dùng game cài trên điện thoại thì cần cấp quyền qua Shizuku (không cần Root) hoặc Root, từ Android 11 trở lên làm được toàn bộ chỉ bằng điện thoại; hỗ trợ Hằng ngày, Huấn luyện hằng ngày, Tiêu thể lực và Mã đổi quà, trên máy chủ Việt Nam, quốc tế, chính thức Trung Quốc, Bilibili và app Cloud Star Rail (chữ trong game phải là Tiếng Trung giản thể).

Dùng "Bản web" thì không cần cấp quyền và làm được nhiều nhiệm vụ hơn, nhưng chỉ nhận tài khoản máy chủ chính thức Trung Quốc và phải để app mở trong lúc chạy.

Các bước tải về và cấp quyền xem [Hướng dẫn sử dụng bản Android](/assets/docs/Android_vi_VN.md). iPhone tạm thời chưa hỗ trợ.

### Q: Trợ lý khởi động chậm / không tìm thấy tệp thực thi / khởi động tiến trình thất bại / luôn bị phần mềm diệt virus xóa, phải làm sao?

A: Hãy thêm `thư mục của trợ lý` vào danh sách loại trừ / danh sách trắng / vùng tin cậy của phần mềm diệt virus, rồi giải nén chép đè lại một lần.

Windows Defender: `Virus & threat protection` (Bảo vệ khỏi virus và mối đe dọa) → `Manage settings` (Quản lý cài đặt) → `Add or remove exclusions` (Thêm hoặc xóa loại trừ), có thể tham khảo hình minh họa ở [#373](https://github.com/moesnow/March7thAssistant/issues/373)

(Lưu ý: có thể còn cần vào `App & browser control` (Kiểm soát ứng dụng và trình duyệt) → `Smart App Control settings` (Cài đặt Kiểm soát ứng dụng thông minh) → chuyển sang `Off` (Tắt))

Phần mềm bảo mật Huorong: `Giao diện chính` → `Menu góc trên bên phải` → `Vùng tin cậy`, có thể tham khảo hình minh họa trong [hướng dẫn](https://cs.xunyou.com/html/282/15252.shtml)

### Q: macOS lần đầu mở báo "Không thể xác minh nhà phát triển" hoặc "Đã bị hỏng, không thể mở" thì làm sao?

A: Dự án là phần mềm miễn phí mã nguồn mở, không mua tài khoản nhà phát triển Apple nên chưa được Apple công chứng. Sau khi tải gói cài qua trình duyệt và kéo vào "Applications", macOS gắn nhãn cách ly tải về (`com.apple.quarantine`), lần đầu mở có thể gặp hai thông báo:

- **"Không thể xác minh nhà phát triển" / "Apple không thể kiểm tra phần mềm độc hại"**: chặn bảo mật thông thường với ứng dụng mã nguồn mở chưa công chứng.
- **"Đã bị hỏng, không thể mở"**: có thể do cách ly ứng dụng chưa công chứng, cũng có thể do gói cài **tải chưa đủ hoặc nguồn bất thường** nên hỏng thật. **Hãy xác nhận gói cài từ [GitHub Releases](https://github.com/moesnow/March7thAssistant/releases/latest) chính thức hoặc Mirror酱 (chạy `shasum -a 256 ~/Downloads/March7thAssistant_full_macos_arm64.dmg` trong Terminal rồi so với mã SHA-256 ghi cạnh file trên trang phát hành, hoặc tải lại)**, xác nhận nguồn và tính toàn vẹn rồi mới cho phép riêng ứng dụng.

Hãy chắc đã kéo "三月七小助手" (tên file thật trên hệ thống không phải tiếng Trung và trong Terminal là `March7th Assistant.app`) vào thư mục "Applications", rồi chọn một trong hai cách:

1. **Cách 1 (khuyên dùng: xác minh nguồn rồi xóa nhãn cách ly của riêng ứng dụng)**: không cần mật khẩu quản trị. Nhấn `Command + Space` mở "Terminal", dán và chạy lệnh dưới đây (đường dẫn phải giữ tên tiếng Anh `March7th Assistant.app`), không báo lỗi thì mở lại "三月七小助手" (nếu vẫn báo hỏng, hãy tải lại và đối chiếu SHA-256):

```bash
xattr -dr com.apple.quarantine "/Applications/March7th Assistant.app"
```

2. **Cách 2 (cho phép bằng giao diện, chỉ hợp khi báo "Không thể xác minh nhà phát triển")**: bấm "Xong" đóng thông báo. Mở "System Settings" → "Privacy & Security", kéo xuống tìm "三月七小助手" bị chặn (hệ thống không phải tiếng Trung hiện `March7th Assistant`), bấm "Open Anyway", nhập mật khẩu máy để xác nhận. Không thấy nút "Open Anyway" thì xác nhận nguồn và file đầy đủ rồi dùng cách 1.

Lưu ý: chỉ cần xóa thuộc tính cách ly của riêng ứng dụng này, đừng tắt Gatekeeper của cả hệ thống hay tắt System Integrity Protection (SIP). Sau lần cho phép đầu, các lần nâng cấp bằng tự cập nhật trong trợ lý không cần xóa nhãn cách ly nữa; nếu tự tải DMG cài đè mà lại bị chặn, xác nhận file đầy đủ rồi chạy lại lệnh `xattr` ở trên. Nếu báo hệ thống quá cũ hoặc không chạy được trên Mac này, hãy xác nhận máy là Apple Silicon (chip dòng M) và hệ thống là macOS 15 trở lên.

### Q: Bản cài macOS cập nhật thế nào? Dữ liệu và nhật ký lưu ở đâu? Nâng cấp có mất dữ liệu không?

A: Bản cài macOS (hệ thống tiếng Trung hiện "三月七小助手", đường dẫn thật là `/Applications/March7th Assistant.app`) hỗ trợ tự cập nhật trong app qua **GitHub** hoặc **Mirror酱**: khi có bản mới bấm "Cập nhật ngay", chương trình tự tải và kiểm tra tính toàn vẹn của gói cài, thoát rồi thay `.app` tại chỗ và mở bản mới (nếu ứng dụng ở thư mục cần quyền quản trị, sẽ hiện hộp cấp quyền của macOS). Cũng có thể tự tải `.dmg` mới, đóng trợ lý rồi kéo vào "Applications" chọn "Replace".

Cấu hình, lịch sử chạy, lịch sử Bước Nhảy, nhật ký và các dữ liệu người dùng khác đều lưu tại:

```text
~/Library/Application Support/March7thAssistant/userdata
```

Vì dữ liệu người dùng tách khỏi gói ứng dụng, dù tự cập nhật trong app hay kéo vào cài đè thủ công cũng không mất cài đặt và bản ghi nào. Lưu ý: vì ứng dụng dùng chữ ký Ad-hoc miễn phí, sau khi nâng cấp nếu dùng chế độ PlayCover mà thấy quyền Trợ năng hoặc Ghi màn hình mất hiệu lực, hãy mở "System Settings" → "Privacy & Security" và tick lại một lần.

Trong Finder, `~/Library` mặc định bị ẩn, bình thường không cần tự tìm thư mục: mở "Cài đặt → Dữ liệu và sao lưu" của trợ lý, bấm "Mở thư mục" bên phải "Thư mục dữ liệu" là tới; xem nhật ký chạy thì ở trang "Chạy" bấm "Mở thư mục nhật ký". Mac Apple Silicon chơi game đám mây mặc định dùng "Có sẵn trong hệ thống (WebKit)", không cần tải thêm trình duyệt; nếu đổi sang trình duyệt tích hợp/Chrome/Edge hoặc công cụ ADB, các thành phần liên quan lưu ở thư mục `WebBrowser` và `PlatformTools` cùng cấp. Nếu chạy trợ lý từ mã nguồn, dữ liệu vẫn lưu ở `userdata` trong thư mục repo.

### Q: Sau khi bật bộ lọc, hiển thị FPS hoặc phần mềm đo hiệu năng, sao luôn nhận diện thất bại / báo chuyển giao diện thất bại?

A: Các phần mềm này phủ thêm chữ hoặc hiệu ứng lên hình ảnh game, khiến nhận diện hình ảnh và OCR của trợ lý bị sai.

Các thứ hay gây ảnh hưởng gồm: `bộ lọc game của card NVIDIA`, `HDR`, `HUD đo FPS`, `MSI Afterburner`, `RTSS`, các phần mềm hỗ trợ game,

cùng đủ loại cửa sổ nổi hiển thị `FPS / CPU / GPU`.

Ngoài ra, phần mềm đi kèm của một số hãng laptop/bo mạch chủ cũng có tính năng tương tự, ví dụ `chế độ bảo vệ mắt`, `chế độ màu rực rỡ`, `tăng cường game`, `tối ưu màu sắc`, `chế độ cảnh`…

Những tính năng này kể cả không có cửa sổ nổi rõ ràng cũng có thể trực tiếp thay đổi màu sắc, độ sáng, độ tương phản của hình ảnh.

Hãy tắt hẳn các bộ lọc, phần mềm giám sát phần cứng và đo hiệu năng này rồi thử lại.

Có những bộ lọc hoặc tăng cường hình ảnh do bạn đã nhìn quen nên lại khó phát hiện nhất;

nếu không thấy rất nhiều người dùng khác cùng báo lỗi giống vậy, thường nên ưu tiên kiểm tra môi trường trên máy tính của chính bạn.

Nếu trong nhật ký có thông báo kiểu `检测到疑似监控悬浮窗文字` (phát hiện chữ nghi là cửa sổ nổi giám sát), gần như chắc chắn là vấn đề này.

Bạn cũng có thể mở `Hộp công cụ → Ảnh chụp game` của trợ lý để kiểm tra hình ảnh chương trình thực sự nhận được có sạch không, có bị cửa sổ nổi che không.

### Q: Sao Vũ Trụ Sai Phân / Vũ Trụ Mô Phỏng / Chiết Xuất Phụ Kiện Vị Diện không chọn nhân vật / tự chọn nhân vật XXX, làm sao đổi nhân vật?

A: Các tính năng trên dùng đội hình mà game tự ghi nhớ, nếu phát hiện thiếu nhân vật sẽ tự thử chọn "Đội 1".

Muốn đổi nhân vật, có thể tự xếp đội trước, vào giao diện tương ứng một lần, rồi thoát ra kiểm tra xem đội hình game ghi nhớ đã cập nhật chưa là được.

### Q: Sao không tự động chiến đấu / không tương tác được cửa không gian / nhân vật chạy lung tung?

A: Phần lớn vấn đề này do `cài đặt phím không khớp với mặc định mà trợ lý giả định`, có thể kiểm tra theo thứ tự sau:

1. Trước tiên kiểm tra phím trong game ở `Cài đặt → Game và khởi động → Phím trong game` của trợ lý. Client cục bộ trên Windows mặc định đọc từ registry của game, cũng có thể tự điền. Tương tác (mặc định `F`) và chi tiết nhân vật trong trận (mặc định `C`) hỗ trợ chữ cái, số trên bàn phím chính, phím cách và F1–F12. Di chuyển nhân vật hãy giữ `WASD`.

2. Sau đó kiểm tra `Cài đặt → Game và khởi động → Bật kiểm tra tự động chiến đấu và tốc độ x2` của trợ lý đã bật chưa.

3. Nếu chỉ lỗi ở tự động chiến đấu, kiểm tra thêm `Cài đặt → Chức năng chiến đấu → Giữ cài đặt tự động chiến đấu` trong game có phải là "Có" không; nếu cần, có thể tự bật tự động chiến đấu một lần rồi thử lại.

### Q: Bắt đầu chạy rồi thì không được đụng bàn phím, chuột và chuyển xuống nền nữa à?

A: Game cục bộ mặc định dùng chế độ cửa sổ chính, trong lúc chạy đừng thao tác bàn phím, chuột. Nếu muốn vừa dùng máy tính vừa chạy, có thể chọn:

- **Chế độ nền Windows (khuyên dùng)**: chọn "Nền" ở `Cài đặt → Cách chạy → Chế độ thao tác cục bộ`, xác nhận lời giải thích, sẽ có hiệu lực từ lần khởi động nhiệm vụ tiếp theo (tự động hội thoại cần tắt bật lại một lần). Cửa sổ game có thể nằm sau các cửa sổ khác nhưng không được thu nhỏ, trong lúc chạy phải giữ hệ thống không khóa; bấm và kéo sẽ tạm mượn chuột trong chốc lát, khi bạn đang di chuột thì nhiệm vụ sẽ chờ, các nhiệm vụ có sẵn lật trang bằng cách kéo, không cần tạm chuyển lên trước.
- **Cloud Star Rail**: các nhiệm vụ như Tiêu thể lực, Huấn luyện hằng ngày, Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân hỗ trợ chạy nền; càn quét bản đồ và Vũ Trụ Mô Phỏng vẫn cần toàn màn hình ở cửa sổ chính.
- **Phân thân màn hình (thử nghiệm)**: bấm "Mở" ở `Hộp công cụ → Phân thân màn hình`, game và trợ lý chạy trong một desktop Windows độc lập, hoàn toàn không chiếm bàn phím, chuột của desktop hiện tại, cửa sổ phân thân có thể ẩn hoặc thu nhỏ; cần Windows 10/11 bản Pro hoặc Enterprise, tài khoản phải đặt mật khẩu đăng nhập, chi tiết xem [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md).
- **Desktop nhiều người dùng cục bộ qua Remote (không khuyên dùng)**: chạy trong một phiên người dùng Windows khác, cần vá hệ thống, có Phân thân màn hình rồi thì thường không cần nữa.

Giải thích chi tiết bốn cách xem [Chạy nền](/assets/docs/Background_vi_VN.md).

### Q: Tài khoản báo "đăng nhập hết hạn", khôi phục thế nào?

A: Khi dùng "Bản ghi đăng nhập của game", đăng nhập lại tài khoản này trong game, khi đăng xuất chọn "Đăng xuất và giữ bản ghi đăng nhập". Khi dùng "Ảnh chụp đăng nhập", đăng nhập tài khoản này ở client tương ứng, thấy nhân vật rồi vào trang tài khoản kiểm tra UID, bấm "Lưu lại" ở "Ảnh chụp đăng nhập game". Nếu đã bật "Tự điền tài khoản mật khẩu khi đăng nhập hết hạn", lần sau gặp đăng nhập hết hạn trợ lý sẽ thử tự điền.

### Q: Không tìm thấy tài khoản trong bản ghi đăng nhập của game thì làm sao?

A: Khi không tìm thấy tài khoản khớp, trợ lý sẽ dừng việc đổi tài khoản. Mở danh sách tài khoản trong khung đăng nhập của game, nếu trong danh sách không có tài khoản này, hãy đăng nhập một lần trong game, khi đăng xuất chọn "Đăng xuất và giữ bản ghi đăng nhập".

Nếu danh sách đã có bản ghi, hãy điền theo đó ở "Tài khoản trong bản ghi đăng nhập" trong chi tiết tài khoản, ví dụ `138******66`. Cũng có thể điền số điện thoại hoặc địa chỉ email đầy đủ, trợ lý chỉ lưu dạng đã che. Tài khoản đăng nhập bằng quét mã có biểu tượng khác, cứ điền theo số đang hiển thị là được.

Trợ lý chỉ so sánh phần lộ ra ở hai bên dấu sao. Nếu cả hai bản ghi đều khớp, nó sẽ dừng đổi tài khoản. Hãy điền đủ phần đầu và phần cuối nhìn thấy trong danh sách rồi chạy lại.

### Q: Gặp xác minh bảo mật khi đổi tài khoản thì làm sao?

A: Khi gặp xác minh bảo mật, thanh trượt, hoặc trang đăng nhập cần tự điền số điện thoại, mã xác minh, trợ lý sẽ lập tức dừng thao tác với tài khoản hiện tại, giữ nguyên màn hình game và gửi thông báo cho bạn. Hãy hoàn tất xác minh hoặc đăng nhập trong game, rồi chạy lại tài khoản này. Khi đổi tài khoản, trợ lý sẽ không bấm "Đăng xuất và xóa bản ghi đăng nhập", cũng không bấm nút xóa bên phải danh sách tài khoản.

### Q: Sao báo UID đăng nhập không khớp?

A: Lưu ảnh chụp quá sớm có thể đọc phải UID của lần đăng nhập trước, cũng có thể đã chọn nhầm client. Trợ lý sẽ dừng nhiệm vụ của tài khoản này, giữ nguyên trạng thái hoàn thành cũ. Ở client đúng, thấy nhân vật rồi thì lưu lại, rồi chạy lại tài khoản này.

### Q: Khi luân phiên có một tài khoản đổi thất bại, các tài khoản sau còn chạy không?

A: Có. Vào "Lịch sử chạy" của trang "Chạy" mở cả lượt, rồi chọn tài khoản thất bại để xem lý do cụ thể. Nếu báo game vẫn đang chạy, hãy thoát game bình thường trước; nếu báo server của client không khớp, chọn đúng `StarRail.exe` cho tài khoản đó; nếu ảnh chụp bị thiếu hoặc hỏng, đăng nhập trong game rồi lưu lại.

### Q: Sao tài khoản A đã làm xong mà nhiệm vụ của tài khoản B vẫn hiện chưa hoàn thành?

A: Phương án chung quyết định làm những nhiệm vụ nào, mỗi tài khoản ghi riêng mình đã làm tới bước nào. Lần đầu bật nhiều tài khoản, các tài khoản liệt kê trong hộp xác nhận sẽ kế thừa trạng thái hoàn thành cũ, các tài khoản khác bắt đầu từ trạng thái trống. Ở cuối chi tiết tài khoản có thể xem bản ghi 7 ngày gần nhất theo giờ làm mới của tài khoản đó.

### Q: Dòng lệnh m7a.exe và trợ lý AI có chạy nhiều tài khoản được không?

A: Được. Trước tiên trên giao diện đồ họa hãy thêm tài khoản và bật công tắc theo mục "Tài khoản và luân phiên nhiều tài khoản" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#tài-khoản-và-luân-phiên-nhiều-tài-khoản), sau đó `m7a.exe main --account all` sẽ cho các tài khoản tham gia luân phiên lần lượt Chạy toàn bộ, `--account <UID hoặc tên ghi chú>` chỉ chạy một tài khoản. Dòng lệnh và trợ lý AI không thể thêm tài khoản hay bật công tắc. Nếu báo "按账号运行需要…" (chạy theo tài khoản cần…), hãy xác nhận đang chạy trên Windows, "Cài đặt → Cách chạy" đang chọn "Client cục bộ", và đã bật "Chạy luân phiên nhiều tài khoản".

### Q: Sao đổi máy tính rồi lại báo phải lưu lại mật khẩu?

A: Mật khẩu đã lưu được mã hóa bởi người dùng Windows trên máy cũ. Sau khi đổi máy hoặc đổi người dùng Windows, hãy bấm "Điền tài khoản mật khẩu" ở trang tài khoản, lưu lại bằng người dùng hiện tại và bật tự điền nếu cần.

### Q: Tệp tài khoản của phiên bản cũ đi đâu rồi?

A: Sau khi nâng cấp, lần đầu mở danh sách ở trang tài khoản Windows có quyền ghi, các tệp `<UID>.reg`, `<UID>.name` cũ sẽ được chuyển thành ảnh chụp và ghi chú trong thư mục con của tài khoản. Bản gốc trước khi chuyển được dời vào một thư mục trong `userdata\backup` có tên kết thúc bằng thời điểm chuyển. Tệp `.acc` cũ sẽ bị xóa sau khi chuyển và kiểm tra thành công; bản gốc chuyển thất bại sẽ giữ nguyên chỗ cũ. Với thư mục dữ liệu tùy chỉnh, có thể xem vị trí thực tế ở "Cài đặt → Dữ liệu và sao lưu".

### Q: Chạy toàn bộ dùng để làm gì?

A: `Chạy toàn bộ` sẽ dựa trên các công tắc và trạng thái làm mới hiện tại để tự xử lý các nội dung đã bật, thường gồm:

mã đổi quà, Huấn luyện hằng ngày, sự kiện, Dư Âm Chiến Đấu, Tiêu thể lực, phần thưởng điểm Chiến Tranh Tiền Tệ, phần thưởng điểm Vũ Trụ Sai Phân,

càn quét bản đồ, Vũ Trụ Mô Phỏng / Vũ Trụ Sai Phân, Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế, và cuối cùng là nhận phần thưởng.

Nội dung đã hoàn thành hoặc chưa làm mới sẽ tự bỏ qua. Mặc định nội dung hằng ngày làm mới lúc 4 giờ sáng mỗi ngày, nội dung hằng tuần thường làm mới lúc 4 giờ sáng thứ Hai.

### Q: Báo không tìm thấy cửa sổ thì làm sao?

A: Hãy kiểm tra xem đã đặt ngôn ngữ trong game là Tiếng Trung giản thể chưa.

### Q: Thiếu phó bản mới thêm? Ánh Sáng Kho Báu thiếu nhân vật mới?

A: Trước tiên hãy đảm bảo đang dùng bản mới nhất, nếu vẫn thiếu phó bản, sửa tệp `assets\config\instance_names.json` để tự thêm.

Nếu `Hồi Ức Hỗn Độn / Kể Chuyện Hư Cấu / Ảo Ảnh Tận Thế / Hỗ trợ` thiếu nhân vật mới,

có thể ở giao diện tương ứng dùng nút `Chụp cửa sổ game` trong `Ảnh chụp game` của Hộp công cụ, đánh dấu ảnh đại diện nhân vật, bấm `保存所选截图` (Lưu ảnh chụp đã chọn),

đặt vào `assets\images\share\character`, và sửa tệp `assets\config\character_names.json`.

Đồng thời rất hoan nghênh tải lên [Issue](https://github.com/moesnow/March7thAssistant/issues) ở dạng `không nén ảnh`, ví dụ gói nén, hoặc gửi [PR](https://github.com/moesnow/March7thAssistant/pulls) cũng được.

### Q: Trong lúc chạy bộ nhớ tăng liên tục / game đột nhiên không phản hồi hoặc văng / hệ thống sập khởi động lại, phải làm sao?

A: Nếu bộ nhớ dùng cao bất thường, chương trình văng không rõ lý do, hoặc hình ảnh game bất thường giữa chừng, hãy ưu tiên kiểm tra tính tương thích của chế độ tăng tốc OCR.

Trợ lý mặc định dùng tăng tốc GPU ONNXRuntime DirectML trên Windows 10 18362 trở lên;

ở môi trường không hỗ trợ DirectML (như Linux, một số thiết bị ARM), nếu phát hiện OpenVINO sẽ tự dùng suy luận CPU OpenVINO.

**Phiên bản hiện tại đã áp dụng cách né tạm thời cho vấn đề runtime cache của OpenVINO CPU**, thường không cần dựng lại engine định kỳ để kìm mức tăng bộ nhớ nữa,

và khi bộ nhớ vật lý khả dụng dưới 1GB sẽ tự chuyển sang ONNXRuntime CPU; nhưng nếu máy có rất ít bộ nhớ hoặc hệ thống quá tải, vẫn có thể dao động rõ rệt.

**Khuyên trước tiên hãy tự chuyển chế độ tăng tốc OCR sang `CPU (ONNXRuntime)`** (Cài đặt → Nâng cao → Chế độ tăng tốc OCR),

chuyển xong chạy lại, quan sát bộ nhớ và độ ổn định có cải thiện không. Nếu vấn đề biến mất, nghĩa là chế độ cũ không tương thích với môi trường hiện tại, cứ giữ ONNXRuntime CPU là được.

Nếu khi dùng tăng tốc GPU DirectML bị văng hoặc nhận diện bất thường, cũng nên quay về `CPU (ONNXRuntime)` để kiểm tra trước.

### Q: Nhấp đúp khởi động thì cửa sổ lóe lên rồi tắt / giao diện đồ họa hoàn toàn không mở / chạy lệnh trong terminal thì cửa sổ lóe lên rồi tắt, phải làm sao?

A: Mấy hiện tượng này thường có thể kiểm tra cùng nhau.

Nếu bạn nhấp đúp thẳng vào `March7th Launcher.exe` hoặc tệp thực thi khác, thấy cửa sổ terminal lóe lên rồi tắt, giao diện đồ họa hoàn toàn không mở,

nên chuyển sang khởi động thủ công bằng terminal, như vậy dễ thấy thông báo lỗi cụ thể hơn.

Hãy mở PowerShell, Windows Terminal hoặc CMD bằng `quyền quản trị viên`, rồi vào thư mục trợ lý chạy lệnh tương ứng.

Ví dụ có thể thử trước:

PowerShell dùng:

```powershell
& '.\March7th Launcher.exe' -S
```

CMD dùng:

```cmd
"March7th Launcher.exe" -S
```

Nếu hệ thống của bạn hỗ trợ [Sudo for Windows](https://learn.microsoft.com/windows/advanced-settings/sudo/), cũng có thể dùng thẳng `sudo`.

Theo tài liệu của Microsoft, `Sudo for Windows` chỉ có trên Windows 11 bản 24H2 trở lên, trước khi dùng còn cần bật trong cài đặt hệ thống.

Nếu khởi động bằng terminal mà thấy thông báo lỗi, hãy ưu tiên kiểm tra theo nội dung lỗi;

nguyên nhân thường gặp vẫn là thiếu quyền, phần mềm diệt virus xóa nhầm tệp, thư viện phụ thuộc bị chặn, hoặc thư mục làm việc không đúng.

Nếu giao diện đồ họa văng mà terminal cũng không thấy lỗi, hãy xem `crash.log` trong thư mục `logs_dir` do `m7a.exe --status` trả về (mặc định là `userdata\logs\crash.log`): trong đó ghi lại các ngoại lệ chưa được bắt và thông tin sập. Nếu chỉ có "图形界面启动" (giao diện đồ họa khởi động) mà không có "图形界面退出" (giao diện đồ họa thoát) tương ứng, nghĩa là chương trình bị chương trình bên ngoài như phần mềm diệt virus kết thúc, hoặc xảy ra sự cố sập không bắt được.
