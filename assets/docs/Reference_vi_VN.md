# Giải thích chức năng và cài đặt

Trang này sắp xếp theo vị trí trên giao diện trợ lý: mỗi trang ở thanh bên một mục, mỗi phân loại trong "Cài đặt" một mục, tên thẻ giống trên giao diện. Trong Trợ giúp, nhấn `Ctrl+K` rồi tìm tên thẻ là nhảy thẳng tới phần giải thích tương ứng.

Lần đầu dùng hãy xem [Hướng dẫn sử dụng](/assets/docs/Tutorial_vi_VN.md) trước. Dùng trực tiếp trên điện thoại xem [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md).

## Cách chạy và nền tảng hỗ trợ

| Nền tảng | Game cục bộ | Game đám mây | Thiết bị di động |
|------|---------|--------|--------|
| Windows | ✅ | ✅ | ✅ (ADB) |
| macOS | ❌ | ✅ | ✅ (ADB), ⚠️ (PlayCover, thử nghiệm) |
| Linux | ❌ | ✅ | ✅ (ADB) |
| Docker | ❌ | ✅ | ❌ |
| Android | ❌ | ✅ (Termux) | ✅ (bản Android) |

Windows và macOS (Apple Silicon, macOS 15 trở lên) đều có gói cài dùng ngay, cách tải và mở lần đầu xem [Hướng dẫn sử dụng](/assets/docs/Tutorial_vi_VN.md#tải-về-và-mở); người dùng Mac Intel và Linux có thể chạy từ mã nguồn hoặc [triển khai bằng Docker](/assets/docs/Docker_vi_VN.md).

**Client cục bộ** chỉ hỗ trợ Windows, bắt buộc dùng client bản PC, chạy game ở chế độ cửa sổ độ phân giải 1920×1080, không dùng được chế độ cửa sổ thì mới chọn toàn màn hình. Ngôn ngữ trong game bắt buộc là Tiếng Trung giản thể. Hãy tắt các phần mềm có thể che hoặc thay đổi hình ảnh như HUD đo FPS, MSI Afterburner, phần mềm hỗ trợ game, HDR, bộ lọc game của card NVIDIA.

**Cloud Star Rail** hỗ trợ Windows, macOS, Linux và Android. Điện thoại Android khuyên dùng thẳng [bản Android](/assets/docs/Android_vi_VN.md), muốn chạy game đám mây trong Termux có thể tham khảo [Triển khai Termux trên Android](/assets/docs/Termux_vi_VN.md). Bật Cloud Star Rail rồi, các nhiệm vụ như Tiêu thể lực, Huấn luyện hằng ngày, Vũ Trụ Sai Phân không còn cần cửa sổ cố định, có thể chạy nền. Càn quét bản đồ và Vũ Trụ Mô Phỏng vẫn phải giữ toàn màn hình ở cửa sổ chính.

**Thiết bị di động** nghĩa là game chạy trên điện thoại, máy tính bảng Android, trình giả lập hoặc PlayCover trên macOS, hỗ trợ Tiêu thể lực, Dư Âm Chiến Đấu, Huấn luyện hằng ngày và nhận phần thưởng, các nhiệm vụ khác như Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, càn quét bản đồ tạm chưa hỗ trợ. Hiện có ba cách dùng, dùng chung một quy trình di động, các nhiệm vụ hỗ trợ về cơ bản giống nhau:

- **Bản Android**: cài thẳng trên điện thoại hoặc máy tính bảng Android, nhờ Shizuku hoặc Root để chạy game ở nền, hoặc dùng "Bản web" không cần cấp quyền, chi tiết xem [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md).
- **"Thiết bị Android" của bản máy tính**: ở "Cài đặt → Cách chạy" của bản máy tính chọn "Thiết bị Android", kết nối điện thoại hoặc trình giả lập (như MuMu) qua ADB. Điện thoại không cần cài Shizuku, còn kết hợp được lịch hẹn giờ của bản máy tính. Cách kết nối xem mục "Thiết bị Android" bên dưới.
- **"PlayCover" trên macOS (thử nghiệm)**: trên Mac chip Apple Silicon, chạy bản game iOS qua PlayCover có giao diện MaaTools, dùng lại cùng quy trình di động (tạm chưa hỗ trợ mã đổi quà), không chiếm chuột. Chi tiết xem [PlayCover (macOS)](/assets/docs/PlayCover_vi_VN.md).

Bản Android và "Thiết bị Android" của bản máy tính đều cần Android 10 trở lên, đã cài Honkai: Star Rail (server chính thức, server Bilibili, server quốc tế hoặc Cloud Star Rail), ngôn ngữ game đặt là Tiếng Trung giản thể và đã tự đăng nhập một lần. Trình giả lập nên đặt độ phân giải là 1280×720 (màn hình ngang, 240 DPI).

Game cục bộ muốn vừa dùng máy tính vừa chạy, có thể chọn "Nền" ở "Cài đặt → Cách chạy → Client cục bộ → Chế độ thao tác cục bộ". Khi cần hoàn toàn không chiếm desktop hiện tại, khuyên dùng [Phân thân màn hình](/assets/docs/DesktopTwin_vi_VN.md) (thử nghiệm, cần Windows bản Pro hoặc Enterprise). Chi tiết xem [Chạy nền](/assets/docs/Background_vi_VN.md).

## Tổng quan

Tổng quan là trang đầu tiên bạn thấy khi mở trợ lý.

- **Khu chào hỏi** hiển thị trạng thái chạy hiện tại. Khi sẵn sàng thì bấm "Bắt đầu Chạy toàn bộ", hoặc bấm "Chạy một mục" để chọn nhiệm vụ mà cách kết nối hiện tại hỗ trợ. Chạy xong có thể xem kết quả, thử lại hoặc chạy tiếp, bấm "Về trang chủ" cạnh nút chính để chọn lại nhiệm vụ. Bấm "Về kết quả chạy" để quay lại trang kết quả vừa rồi. Khi lần chạy chưa hoàn thành, khu chào hỏi hiện "Cần xử lý", bấm "Báo cáo sự cố" để gửi lần chạy này cho nhà phát triển, xem mục "Báo cáo sự cố" bên dưới. Nhấp chuột phải vào khu chào hỏi để đổi hình nền, khôi phục hình nền mặc định, hoặc hiện/ẩn nhân vật chibi.
- **Sức Mạnh Khai Phá**: tính từ giá trị ghi lần trước, ước tính hồi 1 điểm mỗi 6 phút, có thể lệch vài điểm so với trong game. Phải chạy Tiêu thể lực một lần mới hiển thị.
- **Huấn luyện hằng ngày, nội dung hằng tuần tuần này và lần chạy hẹn giờ tiếp theo**: nhìn qua là biết hôm nay và tuần này còn gì.
- **Chạy toàn bộ sẽ làm** liệt kê kế hoạch lần chạy tiếp theo theo thứ tự. "Hôm nay đã xong ↻" nghĩa là hôm nay đã làm, lần Chạy toàn bộ tiếp theo vẫn sẽ chạy. Nhiệm vụ hằng tuần "Tuần này đã xong" sẽ bị bỏ qua, cho tới lần làm mới tuần tiếp theo. Mở liên kết ở dưới để xem các mục chưa bật hoặc đã ngừng. "Sắp xếp lại" ở góc trên bên phải dùng để đổi thứ tự các mục, xem mục "Sắp xếp lại" bên dưới.
- **Khởi động nhanh**: mặc định có hai nút khởi động một chạm "Hằng ngày", "Tiêu thể lực", và hai menu thả xuống "Chiến Tranh Tiền Tệ", "Vũ Trụ Sai Phân", chỉ hiện các thao tác mà cách kết nối hiện tại hỗ trợ. Bấm "Sửa" để thêm thao tác hay dùng, đổi tên, chọn biểu tượng có sẵn, đổi thứ tự, hoặc gom nhiều thao tác vào một menu, bấm "Lưu" mới có hiệu lực.
- **Đề xuất kiểm tra**: nhắc các cài đặt có thể cần điều chỉnh, bấm "Đi cài đặt" là nhảy thẳng tới đó.

## Nhiệm vụ

Trang "Nhiệm vụ" liệt kê toàn bộ nhiệm vụ theo nhóm "Mỗi ngày", "Mỗi tuần", "Theo tháng và khác". Mục "Đưa vào Chạy toàn bộ" ở đầu mỗi trang nhiệm vụ quyết định Chạy toàn bộ có làm nó hay không. Bật nhiều tài khoản rồi, các cài đặt khác với phương án chung sẽ được đánh dấu "Riêng tài khoản này", xem mục "Tài khoản và luân phiên nhiều tài khoản" bên dưới.

### Chạy toàn bộ gồm những gì

`Chạy toàn bộ` là lối vào được khuyên dùng nhất, hợp cho việc treo máy hằng ngày. Nó chỉ chạy các nội dung đã bật và đã làm mới, xử lý lần lượt theo thứ tự dưới đây:

mã đổi quà, dọn Di Vật hằng tuần, mục tiêu bồi dưỡng, tra huấn luyện hỗ trợ, sự kiện, Dư Âm Chiến Đấu, Tiêu thể lực, hợp thành Tự Tạo Nhựa (自塑尘脂), đổi Tàn Tro, phần thưởng điểm Chiến Tranh Tiền Tệ, phần thưởng điểm Vũ Trụ Sai Phân, càn quét bản đồ, Vũ Trụ Mô Phỏng (hoặc Vũ Trụ Sai Phân số lần cố định), Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế, chồng Nón Ánh Sáng 3 sao, nhận thưởng hằng ngày, Huấn luyện hằng ngày.

Nhiệm vụ chưa bật sẽ tự bỏ qua. Nhiệm vụ đã xác định là hoàn thành và chưa làm mới sang chu kỳ tiếp theo cũng không chạy lặp lại. Giờ làm mới mặc định là 4 giờ sáng mỗi ngày, có thể sửa ở "Cài đặt → Game và khởi động → Thời gian làm mới game". Nội dung hằng tuần thường làm mới lúc 4 giờ sáng thứ Hai.

`Hằng ngày` bỏ qua trạng thái làm mới của nhóm nội dung này, xử lý lần lượt theo cài đặt hiện tại: mã đổi quà, dọn Di Vật hằng tuần, mục tiêu bồi dưỡng, tra huấn luyện hỗ trợ, sự kiện, Dư Âm Chiến Đấu, Tiêu thể lực, cuối cùng nhận phần thưởng và hoàn thành Huấn luyện hằng ngày. Chỉ các nội dung chưa bật mới bị bỏ qua.

#### Sắp xếp lại

Muốn làm xong nhiệm vụ hằng ngày trước rồi mới chạy nội dung hằng tuần tốn thời gian, có thể bấm "Sắp xếp lại" ở góc trên bên phải mục "Chạy toàn bộ sẽ làm" ở Tổng quan, dùng Lên, Xuống sắp xếp xong rồi bấm "Lưu". Thứ tự cũng như các cài đặt nhiệm vụ khác, được lưu theo phương án của tài khoản hiện tại; "Khôi phục mặc định" quay về thứ tự mặc định ở trên.

- Các mục từ mã đổi quà tới Tiêu thể lực gọi chung là "Chuẩn bị hằng ngày", di chuyển cả nhóm: tra huấn luyện hỗ trợ sẽ xem Huấn luyện hằng ngày có cần mượn nhân vật hỗ trợ không, sự kiện, Dư Âm Chiến Đấu và Tiêu thể lực dựa vào đó để quyết định có mượn không, dọn Di Vật hằng tuần và mục tiêu bồi dưỡng cũng phải làm xong trước khi đánh.
- Huấn luyện hằng ngày luôn nằm sau Chuẩn bị hằng ngày, vì các nhiệm vụ huấn luyện như tiêu Sức Mạnh Khai Phá, mượn nhân vật hỗ trợ phải chờ Tiêu thể lực xong.
- Khi Huấn luyện hằng ngày hoặc nhận thưởng hằng ngày được xếp trước nhiệm vụ khác, cuối Chạy toàn bộ sẽ thêm một mục "Nhận thưởng kết thúc", nhận lại phần thưởng Huấn luyện và Vinh Dự Vô Danh mà các nhiệm vụ sau tiện tay hoàn thành.
- Nhiệm vụ xếp trước dùng Sức Mạnh Khai Phá trước. Ví dụ khi bật "Tự chạy Chiết Xuất Phụ Kiện Vị Diện nhanh", xếp phần thưởng điểm Chiến Tranh Tiền Tệ trước Chuẩn bị hằng ngày thì Sức Mạnh Khai Phá sẽ được dùng cho Chiết Xuất Phụ Kiện Vị Diện trước.

Khi cách chạy là "Thiết bị Android", "PlayCover" hoặc dùng app bản Android, thứ tự Chạy toàn bộ cố định, không điều chỉnh được.

### Tiêu thể lực

Tiêu thể lực tiêu Sức Mạnh Khai Phá theo thứ tự trong "Cày gì", số lần khiêu chiến tự tính, các tùy chọn như Sức Mạnh Khai Phá Dự Bị, Nhiên Liệu và nhân vật hỗ trợ cũng có hiệu lực cùng lúc.

Nếu tắt công tắc ở "Nhiệm vụ → Tiêu thể lực → Đưa vào Chạy toàn bộ", `Chạy toàn bộ` và `Hằng ngày` sẽ bỏ qua cả Dư Âm Chiến Đấu lẫn Tiêu thể lực. Chạy riêng `Tiêu thể lực` không bị ảnh hưởng bởi công tắc này.

#### Cày gì

Ở đây chia làm ba bước từ trên xuống. Bước trước không dùng được hoặc đã cày xong thì mới tới bước sau, bên phải mỗi bước ghi rõ với cài đặt hiện tại có cày tới nó không:

1. **Kế hoạch thể lực**: cày theo phó bản và số lần trong danh sách. Khi không đánh dấu "Xong kế hoạch rồi cày tiếp", cày xong kế hoạch là dừng.
2. **Mục tiêu bồi dưỡng**: bật "Bật mục tiêu bồi dưỡng" thì tự khớp phó bản Vết Tích hoặc Di Vật theo mục tiêu bồi dưỡng trong game. Chưa bật hoặc không nhận diện được mục tiêu bồi dưỡng thì bỏ qua, quay về phó bản mặc định.
3. **Phó bản mặc định**: dùng "Loại phó bản" và "Tên phó bản" để chọn phó bản cần cày, chương trình tự tính số lần theo Sức Mạnh Khai Phá.

Nếu phát hiện sự kiện nhân đôi như `位面分裂` (Planar Fissure), sẽ dùng phó bản đã chọn cho loại tương ứng trong "Tên phó bản" để hoàn thành.

Chi tiết mục tiêu bồi dưỡng:

- "Phương án nhận diện": nhận diện tên phó bản sẽ vào trang khiêu chiến đọc thông tin phó bản, nhận diện vật phẩm rơi thì khớp phó bản theo vật phẩm rơi trong danh sách. Nhận diện bất thường thì có thể thử cách còn lại.
- "Số lần Chiết Xuất Phụ Kiện Vị Diện mỗi tuần": số lần chạy Chiết Xuất Phụ Kiện Vị Diện sau khi đủ tài nguyên mục tiêu, thời gian còn lại cày Hang Động Xâm Thực.
- "Chỉ dùng phó bản tùy chỉnh khi nhận diện được Hang Động Xâm Thực/Chiết Xuất Phụ Kiện Vị Diện": khi mục tiêu bồi dưỡng chỉ gồm hai loại phó bản này, chuyển sang cày phó bản mặc định bạn đã cấu hình.

#### Khi không đủ Sức Mạnh Khai Phá

- "Dùng Sức Mạnh Khai Phá Dự Bị": mỗi mục phó bản bổ sung tối đa một lần, số lượng theo cửa sổ bật lên trong game.
- "Dùng Nhiên Liệu": khi bật cùng Sức Mạnh Khai Phá Dự Bị, dùng hết Sức Mạnh Khai Phá Dự Bị mới dùng Nhiên Liệu.
- "Ưu tiên dùng vé trợ nhiên (thử nghiệm)": ở bản máy tính, Đài Hoa Nhân Tạo và Hư Ảnh Ngưng Đọng ưu tiên cày nhanh, sẽ giữ lại huấn luyện hỗ trợ, không đủ vé thì chuyển sang khiêu chiến thường.

#### Chiến đấu và nhân vật hỗ trợ

Các thẻ này nằm trong nhóm "Chiến đấu và nâng cao", mặc định thu gọn:

- "Bật dùng nhân vật hỗ trợ": thử dùng nhân vật hỗ trợ khi cần. "Bắt buộc dùng nhân vật hỗ trợ": lần nào đánh phó bản cũng ưu tiên dùng, kể cả khi yêu cầu của Huấn luyện hằng ngày đã hoàn thành.
- "Danh sách hỗ trợ", "Số lần cuộn tìm": cấu hình nhân vật hỗ trợ cần tìm, và cuộn tìm tối đa bao nhiêu lần trong danh sách hỗ trợ.
- "Tự đổi đội": tự đổi sang đội chỉ định trước khi đánh phó bản.
- "Dịch chuyển tới điểm neo bất kỳ trước khi Tiêu thể lực": dịch chuyển một lần trước khi vào phó bản.
- "Số lần khiêu chiến liên tiếp tối đa của phó bản": thường giữ mặc định là được.

### Huấn luyện hằng ngày

`Huấn luyện hằng ngày` sẽ nhận diện các nhiệm vụ huấn luyện chưa xong trước, rồi thử tự hoàn thành. Từng loại huấn luyện có tự hoàn thành được không, xem [Bảng nhiệm vụ Huấn luyện hằng ngày](/assets/docs/TasksTable_vi_VN.md).

Trang này còn có hai cách hoàn thành bổ sung:

- "Hoàn thành nhiệm vụ bằng "hợp thành nguyên liệu"": hãy đảm bảo trong túi có đủ "熄灭原核" (Extinguished Core) để hợp thành "微光原核" (Glimmering Core).
- "Hoàn thành nhiệm vụ bằng "Hồi Ức 1"": hãy mở khóa Hồi Ức Hỗn Độn và cấu hình đội ở "Đội Hồi Ức 1" trước, rồi mới bật tùy chọn này.

### Sự kiện

Bật lên sẽ kiểm tra các sự kiện sau:

- "Điểm danh hằng ngày": tự nhận "Vé Tàu Sao Đặc Biệt" hoặc "Ngọc Ánh Sao", gồm các quà đăng nhập theo sự kiện và quà lễ hội.
- "花藏繁生" (Garden of Plenty), "异器盈界" (Realm of the Strange), "位面分裂" (Planar Fissure): khi có số lần nhân đôi, Sức Mạnh Khai Phá lần lượt được ưu tiên dùng cho Đài Hoa Nhân Tạo, Hang Động Xâm Thực và Chiết Xuất Phụ Kiện Vị Diện.
- "Thông báo điểm nóng sự kiện": mỗi lần chạy gửi một thông báo kèm ảnh chụp điểm nóng sự kiện.

### Nhận phần thưởng

Đánh dấu nội dung cần nhận: Ủy thác, thư, hỗ trợ, Huấn luyện hằng ngày, Vinh Dự Vô Danh, mã đổi quà, thành tựu và tin nhắn. Mã đổi quà cũng có thể tự nhập hoặc đổi hàng loạt trong "Hộp công cụ".

### Càn quét bản đồ

Càn quét bản đồ dùng dự án [Fhoe-Rail](https://github.com/linruowuyin/Fhoe-Rail). Menu chạy của trang càn quét bản đồ có "Khởi động nhanh", "Chạy bản gốc", "Cập nhật càn quét bản đồ", cùng đặt lại tệp cấu hình, mở thư mục chương trình và mở trang chủ dự án. Khi cần tiếp tục từ bản đồ bị gián đoạn, dùng "Chạy bản gốc" để mở giao diện riêng của Fhoe-Rail, rồi chọn chế độ tương ứng trong đó.

- "Cấu hình nhanh": càn quét với nhân vật tầm xa ở vị trí 1, càn quét với Acheron ở vị trí 1, hoặc chỉ lấy vật phẩm đặc biệt.
- "Bản đồ và đội hình": tự đổi đội, phiên bản bản đồ (mặc định (chạy nhanh), dành riêng Acheron, lấy vật phẩm đặc biệt), hành tinh ưu tiên.
- "Nhận vật phẩm đặc biệt": bật "Bật "Nhận vật phẩm đặc biệt"" thì ba mục dưới đây sẽ được ghi vào cấu hình của Fhoe-Rail, khi tắt thì hoàn toàn không can thiệp cài đặt bên đó. Ba mục là "Mua đồ ăn vặt Bí kỹ và hợp thành đồ ăn vặt" (hằng ngày), "Mua token và bưu kiện quá hạn" (hằng tuần mua bưu kiện quá hạn của Xianzhou và token Edenia của Penacony) và "Nhận token ký ức Amphoreus" (hằng tuần thu thập tinh thể ký ức).
- "Chiến đấu và nâng cao": chế độ chạy (tích hợp hoặc mã nguồn, chế độ mã nguồn cần máy có môi trường Python dùng được) và thời gian chờ tối đa của càn quét bản đồ (giờ).

Trước khi dùng hãy mở hết các điểm neo cần thiết, và hoàn thành các nhiệm vụ gây cản trở dịch chuyển hoặc tìm đường. Mô hình nữ trưởng thành đánh xa không dịch chuyển thường ổn định hơn, ví dụ Asta, March 7th; các nhân vật như Acheron có thể kết hợp phiên bản bản đồ dành riêng.

> Yêu cầu FPS 60, các cài đặt đồ họa khác thường ảnh hưởng không nhiều.
>
> Lộ trình chạy bản đồ đều do cộng đồng tự nguyện ghi lại thủ công, nếu bạn hứng thú, rất hoan nghênh tải lên lộ trình đã tối ưu hoặc lộ trình bản đồ phiên bản mới, giảm gánh nặng cho người bảo trì.

### Dư Âm Chiến Đấu

Bật lên thì Chạy toàn bộ sẽ ưu tiên dùng Sức Mạnh Khai Phá hoàn thành ba lượt `Dư Âm Chiến Đấu` mỗi tuần.

- "Phó bản Dư Âm Chiến Đấu": chọn mỗi tuần đánh boss nào. Khi bật `Nhiệm vụ → Tiêu thể lực → Cày gì → Bật mục tiêu bồi dưỡng`, mục tiêu bồi dưỡng có Dư Âm Chiến Đấu thì đánh nó, không có mới đánh boss chọn ở đây.
- "Bắt đầu Dư Âm Chiến Đấu từ thứ mấy": hoãn ngày bắt đầu đánh. Ví dụ chọn thứ Năm, thứ Hai tới thứ Tư không đánh, thứ Năm tới Chủ nhật mới đánh.

### Chiến Tranh Tiền Tệ

Phiên bản hiện tại hỗ trợ `货币战争·入画奇航` (Chiến Tranh Tiền Tệ mùa hiện tại), hãy dùng client bản PC Tiếng Trung giản thể. Trong menu "Chiến Tranh Tiền Tệ" của Khởi động nhanh ở Tổng quan, có thể chọn "Chạy một lần", "Chạy lặp" hoặc "Tiếp quản giữa chừng". Cũng có thể khởi chạy `Chiến Tranh Tiền Tệ`, `Chiến Tranh Tiền Tệ lặp` hoặc `Chiến Tranh Tiền Tệ tiếp quản giữa chừng` từ "Chạy một mục".

Bật "Đưa vào Chạy toàn bộ" thì Chạy toàn bộ sẽ kiểm tra theo logic hằng tuần xem phần thưởng điểm đã nhận hết chưa, chưa hết thì tự vào Chiến Tranh Tiền Tệ để xử lý điểm tuần này.

Cấu hình thường dùng:

- "Cấu hình nhanh" có "Cày điểm tuần", "Cày điểm thăng cấp", "Leo cấp bậc". Cày điểm thăng cấp dùng Ván cờ ép xung A4-6, chưa mở khóa thì dùng mức cao nhất đã mở khóa.
- "Loại": Ván cờ tiêu chuẩn hoặc Ván cờ ép xung. Mặc định dùng Ván cờ ép xung, phải mở khóa trong game trước.
- "Độ khó cấp bậc": cấp bậc hiện tại, cấp bậc thấp nhất, cấp bậc cao nhất hoặc mức trần điểm thăng cấp, mặc định cấp bậc thấp nhất.
- "Tự chạy Chiết Xuất Phụ Kiện Vị Diện nhanh": sau khi nhận phần thưởng điểm, tự dùng Thiết Bị Kết Nối Sâu (深度沉浸器) để Chiết Xuất Phụ Kiện Vị Diện nhanh.
- "Thứ tự ưu tiên lựa chọn đầu tư": thứ tự chọn môi trường đầu tư và chiến lược đầu tư.
- "Ván chưa xong": khi gặp ván chưa đánh xong, chọn kết toán rồi bắt đầu ván mới, hoặc tiếp tục tiến độ theo chiến lược hiện tại.
- "Bật chế độ speedrun" trong "Chiến đấu và nâng cao" chỉ xử lý trang bị ở nút boss; "Tổng thời gian giới hạn" là số phút của một lần chạy, 0 nghĩa là không giới hạn.

"Chiến lược Chiến Tranh Tiền Tệ" có thể chọn "Chiến lược chung (chỉ nên dùng ở độ khó thấp nhất)", "Anaxa liên kích" hoặc "Anaxa (A820)":

- **Chiến lược chung (chỉ nên dùng ở độ khó thấp nhất)**: chỉ nên dùng để cày điểm tuần ở độ khó thấp nhất; muốn đánh độ khó cao hơn, hãy dùng "Cấu hình nhanh" hoặc đổi chiến lược đội hình. Ưu tiên cho nhân vật giá cao ra trận, cùng giá thì ưu tiên sao cao, đầu tư ưu tiên bách khoa cố định. Ở 1-1 nhận xong phần thưởng miễn phí mà vẫn thiếu hàng trước, có thể mua thêm một nhân vật hàng trước từ cửa hàng. Bổ sung thất bại thì thử bỏ cuộc và kết toán, tối đa chơi lại hai lần.
- **Anaxa liên kích**: xếp đội theo hướng dẫn Anaxa trong mộng, hướng tới độ khó cao, cũng dùng được cho độ khó thấp. Nhân vật ngoài đội hình không chiếm ghế dự bị, Vị diện thứ nhất chỉ giữ một thẻ nhân vật chuyển tiếp. Khi Anaxa 2 sao (từ Vị diện thứ hai trở đi 1 sao là được), Sparkle và bốn liên kích đã đủ, sẽ không làm mới cửa hàng liên tục để lên sao nữa, ưu tiên tăng dân số và bổ sung hỗ trợ quan trọng. Khi chưa có Anaxa, mỗi nút làm mới cửa hàng tối đa hai lần; sau cấp 9 chỉ làm mới cửa hàng để lên 3 sao khi còn thiếu trong vòng hai thẻ. Trang bị ưu tiên cho Anaxa, Cyrene và Castorice, Anaxa mặc đủ ba món rồi, các nhân vật khác để tới nút cuối hoặc khi máu đội dưới 90 mới trang bị.

Các chiến lược khác của bản cũ không còn trong danh sách. Nếu cấu hình vẫn là chiến lược cũ, trang sẽ báo "Vui lòng cập nhật chiến lược Chiến Tranh Tiền Tệ", có thể đổi thẳng sang Anaxa liên kích; chạy thẳng Chiến Tranh Tiền Tệ cũng sẽ tự đổi sang Anaxa liên kích.

### Vũ Trụ Sai Phân

Phiên bản hiện tại hỗ trợ `差分宇宙·乐园漫记` (Vũ Trụ Sai Phân mùa hiện tại). Trong menu "Vũ Trụ Sai Phân" của Khởi động nhanh ở Tổng quan, có thể chọn "Chạy một lần", "Chạy lặp" hoặc "Tiếp quản giữa chừng". Cũng có thể khởi chạy `Vũ Trụ Sai Phân`, `Vũ Trụ Sai Phân lặp` hoặc `Vũ Trụ Sai Phân tiếp quản giữa chừng` từ "Chạy một mục".

Bật "Đưa vào Chạy toàn bộ" thì Chạy toàn bộ sẽ kiểm tra phần thưởng điểm theo logic hằng tuần, chưa nhận hết thì tự vào Vũ Trụ Sai Phân để xử lý điểm tuần này. Cấu hình của nhóm "Phần thưởng điểm":

- "Loại": Suy diễn thường hoặc Suy diễn chu kỳ, mặc định Suy diễn chu kỳ.
- "Cấp độ khó": 1 tới 6, số càng lớn càng khó, 6 tương ứng chế độ Bậc Sao của Suy diễn thường, mặc định 5.
- "Thứ tự ưu tiên trạm": tùy chỉnh thứ tự trạm khi "Chọn trạm tiếp theo".
- "Tự chạy Chiết Xuất Phụ Kiện Vị Diện": sau khi nhận phần thưởng điểm tự Chiết Xuất Phụ Kiện Vị Diện, tiêu hao Thiết Bị Kết Nối.
- "Bật chế độ tương thích hiệu năng thấp": chỉ nên bật trên thiết bị yếu, có thể tăng tỉ lệ thành công khi tương tác sự kiện và cửa không gian. Game đám mây bắt buộc dùng chế độ này.
- "Tự ghi bản lưu Vũ Trụ Sai Phân": khám phá thành công thì lưu vào ô lưu trống đầu tiên, đầy ô lưu thì bỏ qua.

Nhóm "Vũ Trụ Mô Phỏng (công cụ ngoài, đã ngừng bảo trì)" thường dùng để cày lặp kinh nghiệm Di Vật và 灵之珠泪 (thay cho nguyên liệu rơi từ kẻ địch), cho tới giới hạn tuần (100 quái tinh anh). Nó dùng dự án [Auto_Simulated_Universe](https://github.com/CHNZYX/Auto_Simulated_Universe), hiện đang ngừng bảo trì, gặp vấn đề nên chuyển sang dùng Vũ Trụ Sai Phân. Các mục cấu hình gồm:

- "Chế độ chạy": tích hợp hoặc mã nguồn, chỉ có hiệu lực với Vũ Trụ Mô Phỏng. Chọn mã nguồn thì máy cần môi trường Python dùng được.
- "Loại": Vũ Trụ Sai Phân hoặc Vũ Trụ Mô Phỏng; "Loại khi chọn Vũ Trụ Sai Phân": Suy diễn thường hoặc Suy diễn chu kỳ.
- "Tần suất chạy": mỗi tuần hoặc mỗi ngày; "Số lần chạy": dừng giữa chừng không tính, 0 nghĩa là dùng logic gốc của Vũ Trụ Mô Phỏng.
- "Tự nhận phần thưởng nhập vai Vũ Trụ Mô Phỏng".
- "Vận Mệnh", "Độ khó" và "Bật tăng tốc GPU cho Vũ Trụ Mô Phỏng", đều chỉ có hiệu lực với Vũ Trụ Mô Phỏng. Tăng tốc GPU lỗi hoặc không ổn định thì hãy tắt.
- "Thời gian chờ tối đa Vũ Trụ Mô Phỏng/Vũ Trụ Sai Phân": quá số giờ đặt ra thì buộc dừng.

### Ánh Sáng Kho Báu

Ánh Sáng Kho Báu chia làm ba loại khiêu chiến: `Hồi Ức Hỗn Độn`, `Kể Chuyện Hư Cấu` và `Ảo Ảnh Tận Thế`. Mỗi loại đều bật riêng được, và cấu hình riêng phạm vi ải và đội hình. Chạy toàn bộ sẽ xử lý lần lượt theo công tắc và cấu hình của bạn sau khi nội dung hằng tuần làm mới. Chỉ muốn đánh riêng một loại thì chọn khiêu chiến tương ứng ở "Chạy một mục" của Tổng quan là được.

Nên xếp đội hình trước, rồi mới để Chạy toàn bộ tiếp quản nội dung hằng tuần.

### Quản lý tài sản

- "Đổi hằng tháng": mỗi tháng tự hợp thành 2 Tự Tạo Nhựa (自塑尘脂) (thành công thì ghi thời gian, làm mới vào ngày 1 hằng tháng), và mỗi tháng tự mua Vé Tàu Sao Đặc Biệt, Vé Tàu Sao và Dấu Chân Định Mệnh ở cửa hàng đổi Tàn Tro.
- "Xử lý tài sản": "Bật "Tự chồng Nón Ánh Sáng 3 sao"" chồng các Nón Ánh Sáng 3 sao lại, tiết kiệm chỗ trong túi.
- "Dọn Di Vật" (mặc định thu gọn): "Dọn Di Vật hằng tuần" phân giải Di Vật 4 sao trở xuống vào ngày đã chọn mỗi tuần, mở rộng ra có thể bật "Bật loại bỏ thông minh", lọc theo điều kiện không khớp nhân vật đề xuất, chỉ số phụ 0 lần; "Tự phân giải Di Vật khi đầy túi" phân giải Di Vật 4 sao trở xuống khi túi Di Vật đầy.

## Nhiệm vụ chuyên đề

Sự kiện có thời hạn và các chế độ chơi nhận hết phần thưởng rồi thì không cần mở nữa được đặt ở trang "Nhiệm vụ chuyên đề" trên thanh bên, ví dụ [Vũ Trụ Mô Phỏng: Vùng Không Biết](/assets/docs/Unknowable_vi_VN.md). Chúng không thuộc Chạy toàn bộ, khi cần thì chạy riêng ở đây, cũng có thể thêm vào Khởi động nhanh và lịch hẹn giờ.

- Bên trái chia nhóm theo trạng thái: "Đang tiến hành" ở trên; các nhiệm vụ đánh dấu đã nhận hết và sự kiện có thời hạn đã kết thúc được gom vào "Đã nhận hết · Đã kết thúc", mặc định thu gọn.
- Bên phải là giải thích của nhiệm vụ đang chọn, kết quả lần chạy trước, lưu ý trước khi chạy và cài đặt. Trong lưu ý trước khi chạy, mục có dấu tích là điều kiện chương trình đã kiểm tra, dấu chéo là phải sửa trước, dấu chấm tròn là cần bạn tự xác nhận.
- Nhận hết phần thưởng rồi thì bấm "Đánh dấu đã nhận hết"; muốn chạy lại thì mở nó ra, hoặc bấm "Khôi phục về đang tiến hành". Khi bật nhiều tài khoản, "Đã nhận hết" được ghi riêng theo tài khoản.

## Chạy

Mở "Chạy" ở thanh bên, có thể chuyển qua lại giữa ba phần.

### Lần chạy hiện tại

Hiển thị tài khoản, bước đang chạy và thời gian đã dùng. Nhật ký mặc định hiển thị "Thông tin quan trọng", chọn "Tất cả" để xem đầu ra chi tiết, chọn "Cảnh báo và lỗi" để tập trung xem bất thường. Bấm "Mở thư mục nhật ký" để tìm toàn bộ đầu ra.

Khi tạm thời muốn giữ máy để dùng, bấm "Lần này không chạy" ở cuối thẻ lần chạy hiện tại, nó chỉ ảnh hưởng lần chạy này. Khi chạy luân phiên, nút dừng sẽ kết thúc cả lượt, mũi tên bên cạnh có thể chọn "Bỏ qua tài khoản hiện tại" để tiếp tục tài khoản kế tiếp.

### Lịch sử chạy

Liệt kê kết quả chạy theo ngày. Bấm một bản ghi để xem các bước, lý do thất bại và nhật ký. Khi chạy luân phiên, bấm ảnh đại diện tài khoản để xem bản ghi con của tài khoản đó, rồi bấm "Xem cả lượt" để quay lại.

Khi một bước thất bại, trợ lý sẽ lưu ngay hình ảnh game lúc xảy ra lỗi, mỗi lần chạy giữ tối đa 3 ảnh. Ảnh chụp lỗi quá 30 ngày sẽ tự bị xóa.

#### Báo cáo sự cố

Chạy xong, chọn một bản ghi rồi bấm "Báo cáo sự cố" để gửi lần chạy này cho nhà phát triển, đổi lại một mã chẩn đoán. "Báo cáo sự cố" khi khu chào hỏi ở trang chủ hiện "Cần xử lý", và "Báo cáo sự cố" trong "Không tìm thấy câu trả lời?" ở trang "Trợ giúp", đều mở cùng một cửa sổ, mặc định là lần chạy gần nhất.

- Nội dung gửi đi: nhật ký lần chạy này, nội dung gần đây của `crash.log`, `config_diag.log`, `desktop-twin.log`, cài đặt đã ẩn thông tin nhạy cảm, phiên bản hệ thống, độ phân giải và tỉ lệ co giãn màn hình, cách chạy, client game, phiên bản trợ lý, cùng hình ảnh game lúc xảy ra lỗi.
- Dùng cùng quy tắc ẩn thông tin nhạy cảm với "Xuất gói chẩn đoán": không chứa mật khẩu và số điện thoại, tên tài khoản, đường dẫn tệp sẽ được thay bằng dấu sao; hình ảnh game che UID và thông tin cá nhân, nhận diện được màn hình đăng nhập hoặc không nhận diện được chữ thì làm mờ cả ảnh. Không muốn đính kèm hình ảnh game thì có thể tắt công tắc.
- "Mô tả thêm" tối đa 300 ký tự, các thông tin cá nhân như UID trong đó cũng sẽ được ẩn.
- Bấm "Báo cáo một chạm" rồi đóng cửa sổ vẫn tiếp tục tải lên, tải xong sẽ hiện mã. Bản ghi đã báo cáo thì nút sẽ hiển thị "Đã báo cáo · mã", bấm một cái là sao chép mã. Mỗi lần chạy chỉ báo cáo được một lần.
- Nội dung báo cáo chỉ nhà phát triển xem được, nhật ký và ảnh chụp màn hình thường được lưu 30 ngày.
- Khi không báo cáo được, cửa sổ sẽ nêu lý do, có thể chuyển sang "Xuất gói chẩn đoán" rồi tải tệp lên [GitHub Issues](https://github.com/moesnow/March7thAssistant/issues).
- Dòng lệnh dùng `m7a.exe --report` để báo cáo lần chạy gần nhất, `m7a.exe --report <mã lần chạy>` để báo cáo lần chỉ định. `--report-note "mô tả"` để kèm mô tả thêm, `--report-no-frames` để không kèm ảnh chụp, thêm `--json` để xuất kết quả một dòng JSON.

### Lịch hẹn giờ

Hiển thị kế hoạch bảy ngày tính từ hôm nay. Bấm "Thêm lịch hẹn giờ" để cài nhiệm vụ, các ngày trong tuần và giờ. Giao diện đồ họa cần luôn chạy, có thể thu nhỏ xuống khay.

Lịch hẹn giờ hỗ trợ:

- Khởi chạy nhiệm vụ có sẵn, ví dụ `Chạy toàn bộ`, `Tiêu thể lực`, `Chiến Tranh Tiền Tệ`.
- Khởi chạy chương trình hoặc script bên ngoài.
- Chọn bất kỳ mấy ngày từ thứ Hai tới Chủ nhật để khởi chạy đúng giờ, mặc định chạy mỗi ngày.
- Đặt thời gian buộc dừng cho từng lịch.
- Xong thì gửi thông báo, thực hiện thao tác sau khi xong, hoặc tự kết thúc tiến trình chỉ định.

Bật nhiều tài khoản rồi, các nhiệm vụ có sẵn hỗ trợ luân phiên có thể chọn "Luân phiên tất cả tài khoản", cũng có thể chỉ định một tài khoản. Khi tài khoản chỉ định đã bị xóa hoặc đã tắt nhiều tài khoản, sẽ bỏ qua lịch này và nêu lý do.

Quy tắc kích hoạt:

- Khởi chạy đúng giờ lấy lúc phút của giờ hệ thống thay đổi làm điểm kích hoạt. Phút mà giao diện đồ họa khởi động sẽ không chạy lịch hẹn giờ, bắt đầu khớp từ phút sau. Ví dụ khởi động lúc 04:00:20 hoặc khởi động lại giao diện sau khi cập nhật, lịch 04:00 hôm đó sẽ không chạy bù, hãy khởi động trước giờ hẹn.
- Lịch thường khởi chạy quanh đầu phút. Khi hệ thống bận khiến việc kiểm tra bị hoãn sang phút sau, các lịch đã lỡ sẽ không chạy bù. "Chạy ngay" không bị các giới hạn này.
- Ngày trong tuần được xác định theo ngày trên máy. Cùng một giờ có thể cấu hình lịch cho các ngày khác nhau, các ngày trùng nhau sẽ báo xung đột. Nhiệm vụ nối tiếp chạy theo nhiệm vụ trước, không xét ngày riêng.
- Bấm "Thêm → Sao chép một bản" ở bên phải lịch sẽ mở cửa sổ điền sẵn nội dung giống hệt, sửa giờ hoặc ngày xong bấm "Xác nhận" mới thêm mới. Bản sao được đặt sau lịch gốc và các nhiệm vụ nối tiếp của nó.

Khi cần treo máy lâu dài, có thể kiểm tra giờ chạy tiếp theo ở đây.

## Lịch sử Bước Nhảy

Trợ lý đọc trang lịch sử Bước Nhảy trong game, không thay đổi dữ liệu game.

1. Trong game mở "Bước Nhảy" → "Xem chi tiết" → "Lịch sử Bước Nhảy", chờ trang lịch sử tải xong.
2. Quay về trang "Lịch sử Bước Nhảy" bấm "Cập nhật lịch sử". Lần đầu sẽ đọc toàn bộ lịch sử, có thể mất một hai phút.

Trang hiển thị riêng theo tài khoản (UID) tiến độ bảo hiểm của từng banner, phân bố ra 5 sao, tỉ lệ ra và bảng chi tiết. Menu "Nhập / Xuất" có thể nhập tệp UIGF / SRGF, xuất UIGF, SRGF hoặc Excel. Trong "Thêm thao tác" có thể sao chép liên kết Bước Nhảy, mở thư mục dữ liệu, hoặc xóa lịch sử của một UID. Liên kết Bước Nhảy có chứa thông tin đăng nhập tạm thời, chỉ gửi cho công cụ bạn tin tưởng.

Lịch sử Bước Nhảy được lưu riêng theo tài khoản ở `userdata/gacha/<UID>.json`. Khi dùng thư mục dữ liệu tùy chỉnh, vị trí là `gacha/<UID>.json` trong thư mục đó; khi giữ bố cục cũ, vị trí là `logs/gacha/<UID>.json` trong thư mục chương trình. Lần đầu mở "Lịch sử Bước Nhảy" sẽ sắp xếp `warp.json` cũ theo UID, và giữ bản sao lưu `.bak` của tệp gốc cạnh bản ghi mới. Khi tệp cũ bị hỏng hoặc nội dung xung đột, trang sẽ báo lý do, và có nút mở thư mục chứa tệp.

## Hộp công cụ

Các công cụ trong hộp công cụ được mở riêng khi cần, công cụ dùng được sẽ thay đổi theo cách kết nối.

- **Hỗ trợ chơi game**: bật "Tự động hội thoại" thì sẽ tự xử lý hội thoại cốt truyện, bấm "Tùy chọn" để cài bỏ qua, nhớ trạng thái công tắc và phím tắt, Cloud Star Rail không hỗ trợ tự động hội thoại. "Mở khóa FPS" có thể chuyển giữa 60 và 120 FPS. "Chế độ cảm ứng" khởi động game với giao diện di động qua [chương trình bên thứ ba](https://github.com/winTEuser/Genshin_StarRail_fps_unlocker).
- **Tìm lỗi**: ở "Ảnh chụp game" bấm "Chụp cửa sổ game" để kiểm tra hình ảnh lấy được, hoặc bấm "Chọn ảnh thủ công" để mở ảnh trên máy, cả hai nguồn đều có thể khoanh vùng chữ để nhận diện OCR (OCR là nhận ra chữ từ hình ảnh). "Kiểm tra khả năng chuyển giao diện" sẽ đi qua các giao diện có thể tới được, kiểm tra việc chuyển có bình thường không.
- **Dữ liệu**: trong "Mã đổi quà" nhập hoặc lấy mã đổi quà, có thể xem, xóa bản ghi đã dùng và đổi hàng loạt. "Xuất bảng nhân vật" sẽ đọc thuộc tính, Nón Ánh Sáng, Tinh Hồn, cấp kỹ năng và Di Vật của toàn bộ nhân vật.
- **Nâng cao**: trên Windows bấm "Mở" ở "Phân thân màn hình" để chạy game và trợ lý trong desktop độc lập. Mở lại trong lúc đang chạy thì có thể xem hình ảnh phân thân hoặc đăng xuất phân thân.

Khi gặp lỗi nhận diện hình ảnh, việc đầu tiên nên làm là mở "Ảnh chụp game" để kiểm tra hình ảnh lấy được có đúng không.

### Xuất bảng nhân vật

Kết quả xuất mặc định lưu ở `userdata/exports/characters.json`, đường dẫn thực tế xem `characters_file` trong đầu ra của `m7a.exe --status`. Khi chạy từ mã nguồn cũng có thể chạy `python main.py character_export`.

Hiện chỉ hỗ trợ client game Tiếng Trung giản thể. Nhân vật chính giữ tên do người chơi đặt; nhân vật chính và March 7th chỉ đọc Vận Mệnh hiện tại. Quá trình xuất có thể tạm dừng hoặc dừng, dừng giữa chừng sẽ giữ `characters.partial.json`, `characters.json` của lần trước không bị ảnh hưởng.

Phần trăm trong JSON được lưu theo giá trị hiển thị trong game, ví dụ `81.1` nghĩa là `81.1%`. `complete` cho biết đã đi hết chưa, `failed` ghi các nhân vật bị bỏ qua, `warnings` của từng nhân vật ghi các vấn đề vẫn chưa giải quyết sau khi đọc lại. Khi chưa đi hết hoặc có nhân vật bị bỏ qua, nhiệm vụ sẽ báo thất bại, hãy kết hợp các trường này và nhật ký để kiểm tra kết quả.

## Tài khoản và luân phiên nhiều tài khoản

Luân phiên nhiều tài khoản dùng được trên Windows (kể cả Phân thân màn hình), và "Cài đặt → Cách chạy" phải chọn "Client cục bộ". Cloud Star Rail, thiết bị Android, macOS và Linux vẫn chạy theo một tài khoản.

### Cách chuyển tài khoản máy chủ Trung Quốc

"Cách chuyển tài khoản máy chủ Trung Quốc" ở bên trái trang tài khoản áp dụng cho mọi tài khoản máy chủ Trung Quốc. Cài mới mặc định dùng "Bản ghi đăng nhập game". Nếu trước khi cập nhật đã lưu tài khoản ở trang tài khoản, sau khi cập nhật sẽ tiếp tục dùng "Ảnh chụp đăng nhập".

- **Bản ghi đăng nhập game**: chỉ hỗ trợ giao diện PC của máy chủ chính thức Trung Quốc. Trợ lý sẽ đóng rồi khởi động lại game, ở trang tiêu đề bấm "Đăng xuất" (登出) bên phải, xác nhận đã chọn "Thoát và giữ bản ghi đăng nhập" (退出并保留登录记录) rồi bấm "Thoát" (退出). Sau đó mở danh sách tài khoản của khung đăng nhập, bấm số của tài khoản mục tiêu, rồi bấm "Vào game" (进入游戏), đối chiếu tài khoản trong banner chào mừng. Vào game xong còn đối chiếu UID. Cách này không ghi registry, cũng không lưu ảnh chụp đăng nhập.
- **Ảnh chụp đăng nhập**: máy chủ Bilibili và chế độ cảm ứng hãy chọn cách này, tài khoản máy chủ quốc tế luôn dùng nó. Trợ lý đóng game trước, ghi lại thông tin đăng nhập của tài khoản kế tiếp vào registry (nơi Windows lưu cài đặt của chương trình), rồi khởi động game và đối chiếu UID. Chất lượng đồ họa, độ phân giải và phím bấm giữ nguyên, đối chiếu thành công thì ảnh chụp sẽ tự cập nhật khi kết thúc chạy. Khi nhiều tài khoản máy chủ Trung Quốc luân phiên bằng ảnh chụp, trạng thái đăng nhập có thể hết hạn sau vài ngày, khuyên dùng bản ghi đăng nhập game trên giao diện PC của máy chủ chính thức Trung Quốc.

Khi đổi từ bản ghi đăng nhập game về ảnh chụp đăng nhập, ảnh chụp cũ có thể đã hết hạn, việc ghi lại còn ghi đè bản ghi đăng nhập mà game đang giữ. Hãy đăng nhập lần lượt từng tài khoản máy chủ Trung Quốc trong game, thấy nhân vật rồi vào "Ảnh chụp đăng nhập game" trong chi tiết tài khoản bấm "Lưu lại". Khi tài khoản hiển thị "Cần lưu lại ảnh chụp", trợ lý sẽ không chuyển sang nó.

### Thêm tài khoản và bắt đầu luân phiên

1. Trong game đăng nhập tài khoản đầu tiên, chờ tới khi thấy nhân vật. Mở thẻ tài khoản ở đầu thanh bên, bấm "Thêm tài khoản", đối chiếu UID đã che và điền tên ghi chú. Khi dùng "Bản ghi đăng nhập game", còn phải điền "Tài khoản hiển thị trong khung đăng nhập", ví dụ `138******66`. Cũng có thể điền đầy đủ số điện thoại hoặc địa chỉ email, trợ lý chỉ lưu dạng đã che. Bấm "Thêm" để lưu. Thêm quá sớm có thể đọc phải UID của tài khoản trước.
2. Lần lượt đăng nhập và thêm các tài khoản còn lại. Khi dùng bản ghi đăng nhập game, mỗi tài khoản máy chủ Trung Quốc cần luân phiên đều phải đăng nhập trong game một lần, khi đăng xuất chọn "Thoát và giữ bản ghi đăng nhập". Sau đó có thể sửa tài khoản đã điền ở "Tài khoản trong bản ghi đăng nhập" của chi tiết tài khoản. Tài khoản của client khác có thể dùng menu cạnh "Thêm tài khoản" chọn "Nhập từ client game khác…", rồi chọn `StarRail.exe` của client đó.
3. Bật "Chạy luân phiên nhiều tài khoản". Hộp xác nhận sẽ cho biết tài khoản nào kế thừa trạng thái hoàn thành hiện có, các tài khoản khác bắt đầu từ chưa hoàn thành. Kéo tài khoản bên trái để đổi thứ tự, trong chi tiết tài khoản bật tắt "Tham gia luân phiên". Bấm "Luân phiên chạy tất cả" là bắt đầu.
4. Ở "Phương án nhiệm vụ" chọn "Phương án chung" hoặc "Phương án riêng". Phương án chung dùng chung cho mọi tài khoản dùng nó. Phương án riêng chỉ ghi các cài đặt tài khoản này đã sửa, các cài đặt khác vẫn theo phương án chung. "Riêng tài khoản này" ở trang nhiệm vụ đánh dấu chỗ khác biệt, trang tài khoản có thể khôi phục về dùng chung. Mỗi tài khoản ghi riêng trạng thái hoàn thành hôm nay và Kế hoạch thể lực còn lại.

### Client, giờ làm mới và lịch sử chạy

Máy chủ Trung Quốc và máy chủ quốc tế dùng client khác nhau. Có thể chọn `StarRail.exe` của tài khoản này ở "Client game" trong chi tiết tài khoản, khôi phục mặc định thì dùng "Cài đặt → Cách chạy → Đường dẫn game". Ở "Giờ làm mới hằng ngày của game" chọn số giờ đã quy đổi sang giờ máy, hoặc theo "Cài đặt → Game và khởi động → Giờ làm mới game". 7 ngày gần nhất được thống kê theo ngày game của tài khoản đó, bấm ngày có bản ghi để xem lần chạy đó.

Mỗi lần đổi sang tài khoản khác, đều phải dành thời gian một lần khởi động lại game cho tới khi thấy nhân vật. Dùng bản ghi đăng nhập game còn cần thêm hơn chục giây thao tác khung đăng nhập. Nếu hiện đã là tài khoản mục tiêu, trợ lý sẽ đối chiếu UID ngay. Trong luân phiên, tài khoản nào thất bại sẽ để lại lý do, và tiếp tục các tài khoản sau.

Cài đặt xong, ngoài bấm "Luân phiên chạy tất cả", còn có thể chọn "Luân phiên tất cả tài khoản" hoặc chỉ định một tài khoản trong lịch hẹn giờ. Lối vào dòng lệnh `m7a.exe` và trợ lý AI cũng chạy được theo tài khoản: `m7a.exe main --account all` để các tài khoản tham gia luân phiên lần lượt hoàn thành Chạy toàn bộ, `--account <UID hoặc tên ghi chú>` chỉ chạy một tài khoản, bỏ `--account` thì dùng tài khoản đang đăng nhập trong game. Tài khoản vẫn phải thêm trong giao diện đồ họa, xem chi tiết mục "Chỉ định tài khoản và luân phiên" trong [Trợ lý AI](/assets/docs/Agent_vi_VN.md).

### Tự điền khi đăng nhập hết hạn

Muốn tự điền tài khoản mật khẩu khi đăng nhập hết hạn, trước tiên lưu thông tin đăng nhập ở "Điền tài khoản mật khẩu", rồi bật "Tự điền tài khoản mật khẩu khi đăng nhập hết hạn". Thông tin đăng nhập được Windows DPAPI mã hóa và lưu ở `secret.bin` trong thư mục của tài khoản đó, chỉ người dùng Windows hiện tại giải mã được, đổi máy hoặc đổi người dùng Windows thì phải lưu lại. Tự điền vào khung đăng nhập game có rủi ro điền nhầm và người khác mượn máy này để đăng nhập hộ, gặp mã xác minh vẫn phải tự xử lý.

## Cài đặt

Ở cuối thanh bên mở "Cài đặt", chọn danh mục bên trái, cũng có thể tìm thẳng theo tên cài đặt. Công tắc và chi tiết của Tiêu thể lực, nhận thưởng, nội dung hằng tuần đều ở trang "Nhiệm vụ", không ở đây.

### Cách chạy

"Nơi chạy game" ở trên cùng: trên Windows và Linux hiện "Client cục bộ", "Cloud Star Rail", "Thiết bị Android" (trong đó "Client cục bộ" chỉ chọn được trên Windows, trên Linux bị làm mờ); trên macOS thì "PlayCover" (thử nghiệm) thay cho "Client cục bộ" (chỉ chọn được trên Mac chip Apple Silicon, trên Mac Intel bị làm mờ). "Cloud Star Rail" và "Thiết bị Android" chọn được trên Windows, macOS (kể cả Mac Intel) và Linux. Bên dưới chỉ hiển thị cài đặt của cách đã chọn.

#### Client cục bộ

- "Đường dẫn game": khởi động game một lần rồi mới mở trợ lý, thường sẽ tự cấu hình. Khi chọn thủ công chú ý đừng chọn nhầm launcher `miHoYo Launcher\launcher.exe`, bản thân game thật sự là `Star Rail Game\StarRail.exe`.
- "Cách khởi động game": bản Epic hãy chọn `StarRail.exe` tương ứng, mở rộng "Đường dẫn game", chuyển "Cách khởi động game" sang "Khởi động qua Epic". Trước khi chạy không người trông, hãy khởi động Epic Games Launcher với quyền quản trị và đăng nhập, để HoYoPlay không bật hộp xác nhận UAC khi khởi động. Nếu Epic đang chạy, hãy thoát nó từ khay hệ thống trước, rồi bấm chuột phải vào lối tắt của nó, chọn "Run as administrator".
- "Bật tự cấu hình đường dẫn game": tự nhận diện đường dẫn từ lối tắt, launcher chính thức hoặc tiến trình game đang chạy, hỗ trợ máy chủ Trung Quốc và quốc tế.
- "Ưu tiên chụp màn hình nền": mặc định bật, có thể giảm ảnh hưởng của cửa sổ nổi, lớp phủ... tới nhận diện ảnh chụp.
- "Chế độ thao tác cục bộ": "Tiền cảnh" hoặc "Nền", có hiệu lực lần khởi động nhiệm vụ sau. Chế độ nền khi gặp nhiễu chuột sẽ chờ rồi thử lại, xem chi tiết ở [Chạy nền](/assets/docs/Background_vi_VN.md).
- "Khóa chuột tạm thời khi thử lại thất bại": chỉ bảo vệ các thao tác chuột cần thiết, bàn phím và phím tắt tạm dừng vẫn dùng bình thường.

#### Cloud Star Rail

Chọn rồi, trợ lý chuyển sang dùng trình duyệt điều khiển game đám mây, thực hiện các nhiệm vụ tự động như Tiêu thể lực. Cấu hình thường dùng:

- "Loại trình duyệt": Mac chip Apple Silicon mặc định nên dùng "Có sẵn trong hệ thống (WebKit)", không cần tải thêm trình duyệt là chạy được, và hỗ trợ sẵn chạy nền không cửa sổ; Windows, Linux và Mac Intel nên giữ mặc định "Tích hợp (Chrome For Testing)".
- "Dùng mirror trong nước để tải trình duyệt và driver", "Lưu dữ liệu trình duyệt (trạng thái đăng nhập game và dữ liệu cục bộ)" (khi chọn "Có sẵn trong hệ thống (WebKit)" thì không cần tải, chỉ cần quan tâm có lưu dữ liệu trình duyệt hay không).
- "Tỉ lệ thu phóng hình ảnh trình duyệt (DPI)": khi màn hình không phải 1920×1080, hình ảnh game đám mây có thể không phủ kín, có thể chỉnh giá trị này (có hiệu lực khi dùng Chrome / Edge / trình duyệt tích hợp).
- "Tham số khởi động trình duyệt": thêm tham số khởi động cho trình duyệt (có hiệu lực khi dùng Chrome / Edge / trình duyệt tích hợp).
- "Chạy toàn màn hình", "Dùng thời lượng trả phí" (dùng thời lượng trả phí để khỏi xếp hàng), "Thời gian xếp hàng tối đa (phút)", "Thời gian chờ đăng nhập (phút)".
- "Bật chế độ không cửa sổ (chạy nền)": không hỗ trợ Vũ Trụ Mô Phỏng (không gồm Vũ Trụ Sai Phân) và càn quét bản đồ. Muốn treo nền làm nhiệm vụ hằng ngày và Tiêu thể lực thì mục này rất quan trọng.
- "Tự chuyển sang chế độ có cửa sổ khi chưa đăng nhập": bật lên, khi chế độ không cửa sổ phát hiện chưa đăng nhập sẽ chuyển sang chế độ có cửa sổ (chế độ WebKit có sẵn của macOS thì tạm hiện thẳng cửa sổ đăng nhập) để bạn đăng nhập, đăng nhập xong tự quay lại chạy nền không cửa sổ; tắt thì sẽ thử đăng nhập bằng mã QR ở chế độ không cửa sổ.

#### Thiết bị Android

Chọn rồi, trợ lý kết nối điện thoại Android hoặc giả lập qua ADB (công cụ gỡ lỗi Android), chạy nhiệm vụ hằng ngày, Huấn luyện hằng ngày và Tiêu thể lực trên thiết bị.

Thiết bị cần Android 10 trở lên, đã cài "Honkai: Star Rail" (máy chủ chính thức, máy chủ Bilibili, máy chủ quốc tế hoặc Cloud Star Rail), ngôn ngữ game đặt là Tiếng Trung giản thể và đã đăng nhập thủ công một lần. Điện thoại hãy bật `USB 调试` (gỡ lỗi USB) trong tùy chọn nhà phát triển (Xiaomi, Redmi còn cần bật `USB 调试（安全设置）`), rồi nối máy tính bằng dây cáp. Giả lập thì nhập địa chỉ thủ công trong "Thiết bị Android" để kết nối, MuMu mặc định là `127.0.0.1:16384`.

Ở "Client game" chọn game cài trên thiết bị: máy chủ chính thức, máy chủ Bilibili, máy chủ quốc tế hoặc Cloud Star Rail. Khi chọn Cloud Star Rail, phía dưới trang này sẽ thêm nhóm "Cloud Star Rail", chỉ có ba mục: "Dùng thời lượng trả phí", "Thời gian xếp hàng tối đa (phút)" (dùng chung với game đám mây trên trình duyệt), và "Cho phép dùng dữ liệu di động" (khi thiết bị không kết nối Wi‑Fi có tiếp tục dùng dữ liệu di động để chơi không, mặc định không cho phép, lúc đó sẽ dừng nhiệm vụ lần này). Sau mỗi lượt nhiệm vụ kết thúc, kể cả khi lỗi hoặc bị dừng, trợ lý đều sẽ thoát game đám mây và đóng Cloud Star Rail.

Kết nối rồi, trước tiên vào "Kiểm tra môi trường" bấm "Bắt đầu kiểm tra", xử lý các mục chưa đạt theo hướng dẫn. Kiểm tra môi trường sẽ chiếm thiết bị, hãy chờ nhiệm vụ kết thúc rồi mới kiểm tra. Đường dẫn adb, số serial thiết bị, loại thiết bị và thời lượng chạm trong "Cài đặt nâng cao" thường không cần sửa. Các bước chi tiết xem [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md).

#### PlayCover

Cách chạy thử nghiệm, chỉ hỗ trợ Mac chip Apple Silicon. Chọn rồi, trợ lý kết nối với Honkai: Star Rail bản iOS qua PlayCover có giao diện MaaTools, chạy Tiêu thể lực, Dư Âm Chiến Đấu, Huấn luyện hằng ngày và nhận phần thưởng (tạm chưa hỗ trợ mã đổi quà và nhập chữ).

Client game và cổng được nhận tự động, không cần tự điền. Trước khi dùng, hãy bật MaaTools trong cài đặt game của PlayCover, đặt độ phân giải 1280×720 và tắt ánh xạ phím, ngôn ngữ trong game đặt Tiếng Trung giản thể và đã tự đăng nhập một lần. Chọn xong thì vào "Kiểm tra môi trường" bấm "Bắt đầu kiểm tra", xử lý các mục chưa đạt theo hướng dẫn (không mở game; khi nhiệm vụ đang chạy hãy đợi xong rồi mới kiểm tra). Trong lúc chạy nhiệm vụ, cửa sổ game có thể bị che nhưng không được thu nhỏ. Chi tiết xem [PlayCover (macOS)](/assets/docs/PlayCover_vi_VN.md).

### Game và khởi động

**Khởi động game**

- "Giờ làm mới game": dùng để xác định làm mới hằng ngày và trạng thái nhiệm vụ, mặc định 4 giờ sáng. Máy chủ quốc tế hãy quy đổi sang giờ trên máy tính.
- "Thời gian chờ khởi động game (phút)".
- "Cập nhật game qua launcher": bật khi muốn cập nhật hoặc tải trước game qua launcher miHoYo, và điền "Đường dẫn launcher", "Loại launcher" (launcher miHoYo hoặc HoYoPlay) và "Thời gian chờ cập nhật game (giờ)".

**Tối ưu game**

- "Bật tối ưu game": công tắc tổng của mấy mục dưới đây.
- "Bật kiểm tra tự động chiến đấu và tốc độ x2": khi chiến đấu thì kiểm tra và bật bù tự động chiến đấu và tốc độ x2, luôn bật trong các cảnh chiến đấu tích hợp như Tiêu thể lực.
- "Bật tự đổi độ phân giải và tắt Auto HDR": khi chạy nhiệm vụ cục bộ, trợ lý thử chỉnh cửa sổ game về 1920×1080. Game đã mở chỉ được chỉnh khi cửa sổ thường đặt vừa vùng khả dụng của màn hình hiện tại. Khi trợ lý khởi động game cho nhiệm vụ sẽ tắt Auto HDR.
- "Tự giảm chất lượng đồ họa trong lúc làm nhiệm vụ": mặc định tắt, chỉ chỉnh game cục bộ trên Windows do trợ lý khởi động, chất lượng được khôi phục có hiệu lực sau khi khởi động lại game.

**Phím trong game**

"Tự nhận diện phím game" sẽ đọc cài đặt phím của client cục bộ trên Windows, không đọc được thì dùng các phím dưới đây: tương tác, chi tiết nhân vật trong chiến đấu, Bí kỹ, bản đồ, Bước Nhảy, tin nhắn và tự động chiến đấu. Trong đó "Bí kỹ" chỉ có hiệu lực với các nhiệm vụ tích hợp như Tiêu thể lực và Ánh Sáng Kho Báu. Phím của Vũ Trụ Mô Phỏng và càn quét bản đồ, hãy xem tài liệu và tệp cấu hình riêng của dự án bên thứ ba tương ứng.

### Sau khi xong nhiệm vụ

- "Sau khi hoàn thành nhiệm vụ": có thể chọn không làm gì, thoát, tắt máy, ngủ, ngủ đông, khởi động lại, đăng xuất, tắt màn hình, chạy script, lặp... Trong đó "Thoát" nghĩa là thoát game; "Chạy script" cần điền đường dẫn ở "Đường dẫn script hoặc chương trình (có hiệu lực khi chọn chạy script)"; tắt máy, ngủ... sẽ báo trước và chờ một lúc, tiện cho bạn hủy.
- "Tạm dừng chương trình sau khi thành công": tích chọn thì, trừ chế độ lặp, chạy thành công sẽ tạm dừng chương trình.
- "Thoát ngay khi thất bại": tích chọn thì thất bại sẽ thoát ngay, không tích thì thất bại sẽ tạm dừng chương trình.
- "Đóng trợ lý khi mọi nhiệm vụ thành công": chuỗi nhiệm vụ thành công hết thì đóng sau 5 giây, có thể dùng cùng thoát game.
- "Âm báo": phát âm báo khi hoàn thành nhiệm vụ.

### Thông báo đẩy

Bật "Bật thông báo đẩy" rồi, ở "Thêm kênh" chọn kênh và điền thông tin cần thiết. Trang điền của nhiều kênh có "Xem hướng dẫn". Lưu xong có thể kiểm tra, sửa, tắt hoặc xóa ở "Kênh đã thêm"; "Kiểm tra thông báo đẩy" sẽ gửi mỗi kênh đang bật một tin thử. Các kênh hỗ trợ gồm:

- Thông báo gốc Windows
- Telegram
- Matrix
- Server酱 Max
- Server酱·Turbo 版
- Server酱³
- Bark
- SMTP (email)
- OneBot
- Bot chính thức QQ
- Go-cqhttp
- DingTalk
- Pushplus
- Qmsg
- Bot WeCom / Ứng dụng WeCom
- Gotify
- Discord
- Pushdeer
- Feishu
- MeoW
- KOOK
- Webhook
- Thông báo tùy chỉnh

Nhóm "Nội dung đẩy":

- "Mức thông báo": đẩy mọi thông báo, hoặc chỉ đẩy thông báo lỗi.
- "Gộp thông báo": bật lên, khi Chạy toàn bộ kết thúc sẽ gộp mọi thông báo thành một tin để gửi.
- "Đẩy hình ảnh": tắt thì không đính kèm ảnh chụp nữa.
- "Định dạng thông báo đẩy": cài tiêu đề và nội dung thông báo.

Telegram, Matrix, SMTP, OneBot, WeCom, Feishu, KOOK, Webhook... hỗ trợ nội dung thông báo phong phú hơn, có gửi được ảnh hay không thì tùy vào khả năng của kênh tương ứng và cấu hình của bạn.

### Phím tắt

Các phím tắt toàn cục ở đây dùng được cả khi game hoặc trợ lý không ở trên cùng:

- "Dừng nhiệm vụ (phím tắt toàn cục, hỗ trợ nền)": mặc định `F10`.
- "Tạm dừng/Tiếp tục nhiệm vụ (phím tắt toàn cục, hỗ trợ nền)": mặc định `F8`, chỉ có hiệu lực với nhiệm vụ tích hợp.
- "Tự động hội thoại (phím tắt toàn cục, hỗ trợ nền)": mặc định `F9`.

Các phím trong game như Bí kỹ, bản đồ, Bước Nhảy ở "Cài đặt → Game và khởi động → Phím trong game".

### Giao diện và cửa sổ

- "Ngôn ngữ giao diện": đổi xong có hiệu lực ngay.
- "Chủ đề giao diện": theo hệ thống, sáng hoặc tối.
- "Phông chữ giao diện": chọn phông chữ cho giao diện hoặc theo hệ thống; khởi động lại mới có hiệu lực.
- "Phông chữ mã": chọn phông chữ cho nhật ký, khối mã trong phần trợ giúp và thông báo khi chạy, hoặc theo hệ thống; khởi động lại mới có hiệu lực.
- "Ảnh nền khu chào hỏi": ảnh nền tự chọn cho khu chào hỏi ở Tổng quan, để trống thì dùng quỹ đạo sao của chủ đề hiện tại.
- "Hiển thị nhân vật chibi": hiển thị nhân vật chibi ở khu chào hỏi của Tổng quan.
- "Khi đóng cửa sổ": hỏi, thu nhỏ xuống khay hoặc đóng chương trình. Khi cần lịch hẹn giờ chạy đúng giờ, hãy chọn thu nhỏ xuống khay.
- "Nhớ cửa sổ": khi khởi động khôi phục kích thước cửa sổ, vị trí, cả hai, hoặc không nhớ gì.

### Cập nhật

- **Windows**: khi hiện cửa sổ phiên bản mới, bấm tải về là được. Cũng có thể vào "Cài đặt → Giới thiệu" bấm "Kiểm tra cập nhật", hoặc tự bấm đúp `March7th Updater.exe`. Khi cập nhật thủ công, hãy tải gói đầy đủ có tên dạng `March7thAssistant_full.zip` hoặc `March7thAssistant_full.7z`, giải nén rồi chép đè toàn bộ tệp vào thư mục phiên bản cũ là được.
- **Bản cài macOS (`.app`)**: hỗ trợ tự cập nhật trong app (kênh mã nguồn mở GitHub và kênh tốc độ cao Mirror酱). Khi hiện cửa sổ bản mới bấm "Cập nhật ngay" là tự tải, kiểm tra tính toàn vẹn, thay gói ứng dụng và mở bản mới (thư mục cần quyền hệ thống thì sẽ hiện hộp cấp quyền quản trị), không mất dữ liệu người dùng, tự cập nhật xong cũng không cần xóa lại nhãn cách ly; cũng có thể chạy `"/Applications/March7th Assistant.app/Contents/MacOS/m7a" app_update` trong Terminal để cập nhật. Muốn cập nhật thủ công, tải `March7thAssistant_full_macos_arm64.dmg` mới ở GitHub Releases, đóng trợ lý rồi kéo vào "Applications" chọn "Replace" (DMG tự tải nếu lại bị hệ thống chặn, xóa lại nhãn cách ly theo [Hướng dẫn sử dụng](/assets/docs/Tutorial_vi_VN.md#macos)). Chạy từ mã nguồn thì chỉ kiểm tra phiên bản và mở trang phát hành.

Cài đặt của mục này:

- "Nguồn cập nhật": Windows và bản cài macOS đều hỗ trợ nguồn nước ngoài (GitHub) hoặc Mirror酱; chạy từ mã nguồn hoặc Linux chỉ kiểm tra qua GitHub và hướng dẫn tải thủ công.
- "Kiểm tra cập nhật khi khởi động".
- "Tải gói đầy đủ khi cập nhật" (chỉ Windows): cập nhật sẽ kèm các thành phần phụ thuộc, nên giữ bật. Tắt thì phải tự cập nhật thủ công các thành phần phụ thuộc, có thể gặp lỗi bất ngờ. Bản cài macOS luôn nâng cấp bằng cách thay nguyên `.dmg` đầy đủ.
- "Proxy tải về": để trống thì dùng proxy hệ thống.
- "GitHub Token", "Mirror酱 CDK" (CDK Mirror酱 hỗ trợ Windows và bản cài macOS): không bắt buộc.

### Dữ liệu và sao lưu

#### Dữ liệu lưu ở đâu

- **Windows và chạy từ mã nguồn**: cài mới mặc định lưu cài đặt, tài khoản, Quy trình và các bản ghi trong thư mục `userdata` của thư mục chương trình (hoặc thư mục repo). Windows và macOS chạy từ mã nguồn khi nâng cấp từ bố cục cũ sẽ sao lưu trước rồi mới di chuyển; các bản cài cũ có sẵn trên Linux vẫn dùng vị trí cũ.
- **Bản cài macOS (`.app`)**: vì gói ứng dụng (`/Applications/March7th Assistant.app`) là thư mục chỉ đọc, dữ liệu người dùng tách hẳn khỏi chương trình, mặc định lưu ở `~/Library/Application Support/March7thAssistant/userdata`; mặc định dùng "Có sẵn trong hệ thống (WebKit)" chơi game đám mây không cần tải thêm trình duyệt, nếu đổi sang trình duyệt tích hợp/Chrome/Edge hoặc công cụ ADB, các thành phần liên quan lưu ở thư mục `WebBrowser` và `PlatformTools` cùng cấp. Cập nhật đè `.app` không mất cài đặt và bản ghi.

Có thể mở thư mục dữ liệu đang dùng bất cứ lúc nào ở "Thư mục dữ liệu".

Muốn tự chuyển sang vị trí mới, trước tiên dừng trợ lý, chép thư mục cài đặt cũ sang chỗ khác. Windows hoặc chạy từ mã nguồn có thể khởi động bằng `--data-dir ./userdata` (bản cài macOS mặc định đã dùng `~/Library/Application Support/March7thAssistant/userdata`, không cần thêm tham số), ở "Cài đặt → Dữ liệu và sao lưu → Nhập từ thư mục bản cũ" chọn thư mục cài đặt cũ vừa chép. Nhật ký, ảnh chụp màn hình và dữ liệu trình duyệt game đám mây cần chép riêng vào `userdata/logs/`, `userdata/screenshots/` và `userdata/browser/` khi trợ lý đã đóng.

Muốn dùng riêng một thư mục dữ liệu khác, có thể chỉ định `--data-dir "D:\M7A-data"` (macOS như `--data-dir ~/M7A-data`) hoặc đặt biến môi trường `M7A_DATA_DIR`. Với bản cài macOS, đường dẫn tương đối được tính từ `~/Library/Application Support/March7thAssistant`, và không được trỏ vào bên trong gói `.app`. Thư mục chỉ định rõ ràng sẽ được dùng ngay, dữ liệu cũ có thể chép sang qua "Nhập từ thư mục bản cũ".

Vị trí lưu Lịch sử Bước Nhảy xem mục "Lịch sử Bước Nhảy" ở trên.

#### Sao lưu, khôi phục và gói chẩn đoán

- "Sao lưu dữ liệu": đóng gói cài đặt, tài khoản, Quy trình và các bản ghi thành một tệp zip, không gồm nhật ký và dữ liệu trình duyệt game đám mây.
- "Khôi phục từ bản sao lưu": trước khi khôi phục sẽ tự sao lưu dữ liệu hiện tại, khôi phục xong cần khởi động lại trợ lý.
- "Nhập từ thư mục bản cũ": chọn thư mục trợ lý trước đây, chép cài đặt, tài khoản, Quy trình và bản ghi trong đó sang, trước khi nhập sẽ tự sao lưu dữ liệu hiện tại.
- "Xuất gói chẩn đoán" sẽ thu thập cài đặt đã ẩn thông tin nhạy cảm, nhật ký của lần chạy gần nhất, cùng nhật ký, lịch sử chạy và ảnh chụp tương ứng của lần thất bại gần nhất (gồm hình ảnh lỗi được lưu khi một bước thất bại). Hai lần chạy giống nhau thì chỉ giữ một bản nhật ký. Nhiệm vụ dừng thủ công và chưa thực hiện không tính là thất bại. Muốn gửi thẳng cho nhà phát triển, dùng "Báo cáo sự cố" trong "Lịch sử chạy" tiện hơn, xem mục "Báo cáo sự cố" ở trên; gói chẩn đoán phù hợp khi tạm thời chưa báo cáo được, hoặc muốn tự kiểm tra nội dung trước.
- Khi chạy luân phiên nhiều tài khoản sẽ giữ bản tóm tắt cả lượt và các nhiệm vụ con thất bại tương ứng. Lần thất bại của lượt trước được ghi trong lúc chạy lặp sẽ được đánh dấu riêng. Ảnh chụp bản cũ chỉ được xuất khi xác định được thuộc nhiệm vụ nào.
- Nhật ký crash `crash.log`, nhật ký chẩn đoán cấu hình `config_diag.log` và nhật ký lỗi Phân thân màn hình `desktop-twin.log` đều thu thập tệp hiện tại và một tệp xoay vòng gần nhất (ví dụ `crash.1.log`). Kể cả khi phân thân kết nối thất bại trước khi nhiệm vụ bắt đầu, vẫn thu thập được nhật ký phân thân đã có.
- Khi xuất sẽ ẩn mật khẩu, Token, Cookie, khóa đẩy thông báo, mã đổi quà và thông tin tài khoản cũng như thiết bị nhận diện được, lọc bỏ kết quả nhận diện OCR thô. Ảnh chụp được che vùng nhạy cảm ngay trên máy, nhận diện được màn hình đăng nhập hoặc không nhận diện được chữ thì làm mờ cả ảnh, thiếu ảnh chụp hoặc xử lý thất bại thì bỏ qua. Tệp gốc giữ nguyên. Ẩn tự động có thể bỏ sót thông tin cá nhân, trước khi chia sẻ hãy kiểm tra nhật ký và ảnh chụp.

### Nâng cao

- "Trình hướng dẫn cấu hình lần đầu": đặt lại vị trí game, các nhiệm vụ cần làm mỗi ngày, giờ chạy và thông báo. Người dùng mới đồng ý tuyên bố miễn trừ trách nhiệm xong, trình hướng dẫn sẽ hiện khi mở cửa sổ chính bình thường; nếu lần này khởi động kèm nhiệm vụ hoặc thu nhỏ xuống khay, thì lần mở bình thường sau mới hiện. Người dùng cũ nâng cấp sẽ không tự bật trình hướng dẫn.
- "Mức nhật ký": thường giữ mặc định "Gọn". Khi gặp bất thường hãy đổi thành "Chi tiết", tiện cho việc tìm lỗi.
- "Chế độ tăng tốc OCR": OCR là chức năng trợ lý nhận ra chữ từ hình ảnh game, nên giữ "Tự động" trước.
- "Bật chế độ gỡ lỗi": vẽ khung phạm vi nhận diện theo thời gian thực trên màn hình (cửa sổ nổi trong suốt), dùng để gỡ lỗi hiệu quả nhận diện, chỉ có hiệu lực trên Windows.

Các lựa chọn của "Chế độ tăng tốc OCR":

- "Tự động" (mặc định): Windows 10 18362 trở lên ưu tiên dùng tăng tốc GPU ONNXRuntime (DirectML); nếu không, phát hiện OpenVINO thì dùng OpenVINO CPU, đều không thỏa thì quay về ONNXRuntime CPU. DirectML liên tục quá chậm sẽ tự hạ xuống CPU.
- "ONNXRuntime (DirectML)": bắt buộc dùng tăng tốc GPU DirectML, môi trường không hỗ trợ thì tự quay về.
- "OpenVINO (CPU)": bắt buộc dùng suy luận CPU OpenVINO, trong tình huống chỉ có CPU thường nhanh hơn ONNXRuntime CPU. Khi bộ nhớ vật lý khả dụng dưới 1GB, sẽ tự hạ xuống ONNXRuntime CPU.
- "ONNXRuntime (CPU)": bắt buộc dùng suy luận CPU ONNXRuntime, tương thích tốt nhất, dùng bộ nhớ ổn định nhất. Khi gặp nhận diện bất thường, văng app hoặc dùng quá nhiều bộ nhớ, có thể tự chuyển sang mục này.

Nhóm "Khởi động và quyền":

- "Khởi động khi người dùng đăng nhập": đăng nhập Windows xong tự khởi động trợ lý, quyền quản trị được lấy âm thầm qua Task Scheduler, khi khởi động không bật cửa sổ UAC. Bấm "Cấu hình" để chọn sau khi khởi động có mở giao diện đồ họa không, có thu nhỏ xuống khay không, và nhiệm vụ tự chạy; khi không mở giao diện đồ họa, sẽ bật cửa sổ dòng lệnh chạy các nhiệm vụ đã chọn, giống như tự chạy bản dòng lệnh. Muốn hoàn toàn không người trông, thường còn cần tự cấu hình đăng nhập tự động của Windows. Bản cũ lần đầu dùng hãy bấm "Nâng cấp lên bản mới", để dọn các tác vụ lập lịch cũ.
- "Chạy không cần UAC": bật lên, trợ lý AI hoặc script chạy nhiệm vụ qua `m7a.exe` sẽ không bật cửa sổ xác nhận UAC nữa, phù hợp khi người không ở trước máy, để trợ lý AI chạy nhiệm vụ từ xa (do Task Scheduler khởi động với quyền quản trị). Trước khi bật sẽ có hộp thoại giải thích rủi ro: các chương trình khác chạy bằng tài khoản của bạn trên máy này, cũng có thể nhờ trợ lý mà có quyền quản trị, khuyên chỉ bật trên máy của chính bạn, và khi tin tưởng trợ lý AI đang dùng. Cập nhật trợ lý không cần bật lại, di chuyển thư mục cài đặt thì phải bật lại. Xem chi tiết ở [Trợ lý AI](/assets/docs/Agent_vi_VN.md).

"Thu thập dữ liệu sử dụng ẩn danh" trong nhóm "Quyền riêng tư" mặc định bật, dùng để giúp nhà phát triển hiểu tình hình sử dụng chương trình, cải thiện chức năng.

### Giới thiệu

Hiển thị phiên bản hiện tại, có thể kiểm tra cập nhật, mở trang chủ dự án. Trong "Cộng đồng và công cụ" có:

- "Trợ lý AI": gửi prompt cho các trợ lý AI chạy trên máy như Qwen Office, WorkBuddy, Doubao Work, DeepSeek Harness, Claude Code, Codex, để nó điều khiển Trợ lý March 7th, xem chi tiết ở [Trợ lý AI](/assets/docs/Agent_vi_VN.md).
- "Bilibili": theo dõi tài khoản Bilibili, nhận tin mới nhất và hướng dẫn.
- "Nhóm QQ": tham gia nhóm trao đổi của người dùng.

## Khởi động bằng dòng lệnh

Khi cần kết hợp Task Scheduler của hệ thống để chạy định kỳ, hoặc muốn chạy thẳng Chạy toàn bộ, có thể dùng `March7th Assistant.exe`. `March7th Launcher.exe` cũng hỗ trợ tham số dòng lệnh, có thể mở giao diện đồ họa đồng thời tự bắt đầu nhiệm vụ chỉ định.

Khi chạy qua terminal, hãy dùng PowerShell, Windows Terminal hoặc CMD mở ở "chế độ quản trị". Hệ thống hỗ trợ `Sudo for Windows` cũng có thể dùng `sudo` để chạy lệnh. Theo tài liệu của Microsoft, `Sudo for Windows` chỉ có trên Windows 11 phiên bản 24H2 trở lên, trước khi dùng còn phải bật trong cài đặt hệ thống, xem chi tiết ở [Sudo for Windows](https://learn.microsoft.com/en-us/windows/advanced-settings/sudo/).

Ví dụ thường dùng:

```
March7th Launcher.exe -h        # Xem trợ giúp
March7th Launcher.exe daily     # Mở giao diện đồ họa và chạy Huấn luyện hằng ngày
March7th Launcher.exe main -e   # Tự thoát chương trình sau khi nhiệm vụ hoàn thành bình thường
```

Tên nhiệm vụ thường gặp gồm: `main` (Chạy toàn bộ), `routine` (nhiệm vụ hằng ngày), `daily` (Huấn luyện hằng ngày), `power` (Tiêu thể lực), `currencywars` (Chiến Tranh Tiền Tệ)... Khi chỉ nhớ muốn chạy nhiệm vụ nào mà quên tên tham số, chạy `March7th Launcher.exe -l` để xem danh sách mới nhất.

Để trợ lý AI hoặc script chạy nhiệm vụ, tra trạng thái, hãy dùng `m7a.exe`, xem chi tiết ở [Trợ lý AI](/assets/docs/Agent_vi_VN.md). Lối vào dòng lệnh của bản cài macOS nằm ở `"/Applications/March7th Assistant.app/Contents/MacOS/m7a"`, hỗ trợ cùng tham số nhiệm vụ và các lệnh như `--status`.

## Các tệp trong thư mục chương trình

Thư mục sau khi giải nén thường có ít nhất các tệp và thư mục sau:

- `March7th Launcher.exe`: giao diện đồ họa, bình thường bấm đúp vào nó.
- `March7th Assistant.exe`: bản dòng lệnh.
- `March7th Updater.exe`: chương trình cập nhật.
- `assets`, `libraries`, `3rdparty`: tài nguyên và thành phần chương trình cần để chạy, đừng xóa.
- `userdata`: cài đặt, tài khoản và bản ghi của bạn, xuất hiện sau lần chạy đầu tiên.

Bản cài macOS đóng gói các tài nguyên chương trình ở trên vào bên trong `March7th Assistant.app` (hệ thống tiếng Trung giản thể/phồn thể hiện "三月七小助手"), bình thường chỉ cần mở nó trong "Applications"; dữ liệu người dùng lưu chung ở `~/Library/Application Support/March7thAssistant/userdata`.
