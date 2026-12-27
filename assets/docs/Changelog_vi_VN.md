# Nhật ký cập nhật

> Tài liệu này do AI dịch từ bản Tiếng Trung giản thể, gồm toàn bộ các phiên bản tới v2026.12.26. Thay đổi mới hơn (nếu có) vui lòng xem [bản Tiếng Trung giản thể](https://m7a.top/#/assets/docs/Changelog).

## v2026.12.26

Nhà Khai Phá ơi…… xin lỗi nha! 🥺

Hôm qua mải khoe mũ mới với mọi người, phần Bangboo còn chưa kiểm tra xong mà bản cô nương đã vội chạy tới tặng quà Giáng sinh rồi……

Kết quả là có Nhà Khai Phá bị thùng giấy chặn đường, có người đánh không lại Bangboo Răng Cá Mập, còn có người cứ nhảy qua nhảy lại ở màn hình chính, mãi không vào được chế độ vô tận…… Hu hu, đều là lỗi của bản cô nương! 😭

Thế nên bản cô nương đã vội về thi lại rồi! Lần này đến cả đoạn đường đầu phải tự chạy, bản cô nương cũng học được cách tự đi luôn! Dịch chuyển, xem tin nhắn, qua cầu, tìm người nói chuyện, cứ giao hết cho bản cô nương~

Còn nữa còn nữa, mũ Giáng sinh cũng tiện tay sửa một chút……

……Nhìn bản cô nương kiểu đó làm gì! Lần này thật sự có kiểm tra sự kiện đàng hoàng mà! 😤

- "Planarcadia Reverie" thêm tự làm nhiệm vụ mở đầu "『嗯呢』乐园交响·序奏": tự dịch chuyển, xem tin nhắn, qua cầu kích hoạt cốt truyện và tương tác ở 异容所, thất bại thì vẫn nhắc bạn tự làm
- "Planarcadia Reverie" ổn định hơn ở khu thứ hai (nhận diện thùng giấy và kẻ địch, cách ra thẻ và tích lũy đầu trận) và trận boss Bangboo Răng Cá Mập ở khu thứ ba (nhận diện số sao, xếp đội, chiến thuật giai đoạn hai)
- Sửa lỗi "Planarcadia Reverie" cứ quay về màn hình chính lặp vô hạn vì không vào được trang chi tiết khu vực sau khi mở chế độ vô tận
- Sửa lỗi "Planarcadia Reverie" không trừ đủ thời gian tạm dừng, tiếp tục lại dễ bị nhầm là quá thời gian [#1717](https://github.com/moesnow/March7thAssistant/pull/1717) @chuncui24
- Sửa lỗi "Planarcadia Reverie" bấm đi bấm lại cửa sổ tin nhắn sau trận, quá thời gian khi về màn hình chính sau đoạn cốt truyện dài, và bản web Android không nhận ra thế giới mở trước khi vào sự kiện
- Thống nhất phản hồi khi bấm món đồ trang trí Giáng sinh giữa bản máy tính và Android, sửa lỗi bị tối khi giữ và nhấp nháy khi bấm liên tục, bổ sung tuyết trên Ký Ức Linh ở thanh tiêu đề các trang trong chủ đề Trường Dạ trên Android [#1709](https://github.com/moesnow/March7thAssistant/pull/1709) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin tức và hướng dẫn mới nhất](https://space.bilibili.com/3706960664857075)

## v2026.12.25

🎄 Nhà Khai Phá, Giáng sinh vui vẻ!

Hả? Bạn hỏi lần này bản cô nương cập nhật tính năng gì á?

……Bản cô nương đội mũ mới rồi, thế chưa đủ sao? 😤

Rồi rồi, không trêu bạn nữa~ Lần này còn mang tới cho Nhà Khai Phá phần hỗ trợ sự kiện mới được mong chờ bấy lâu "Bangboo đại chiến zombie"! Cứ coi như món quà bản cô nương lén nhét vào chiếc tất Giáng sinh của bạn nhé! 🎁

- Nhiệm vụ chuyên đề thêm sự kiện giới hạn "Planarcadia Reverie": bản máy tính và bản web Android đều tự đánh ải cốt truyện, vô tận, xem chuyện vặt ở căn cứ, bài đăng 狸狸情报网 và nhận thưởng, dừng giữa chừng thì chạy tiếp được; bản máy tính chọn được có bỏ qua cốt truyện hay không
- Trang nhiệm vụ của bản web Android thêm mục "Nhiệm vụ chuyên đề", trang chủ hiện sự kiện giới hạn chưa xong và lời nhắc chờ bạn xử lý, bổ sung phần cần biết trước khi chạy cho "Vũ Trụ Mô Phỏng: Vùng Không Biết"
- Cả ba chủ đề sáng, tối và Trường Dạ của bản máy tính và Android có thêm giao diện Giáng sinh giới hạn (tự bật từ 24 đến 27/12 hằng năm theo giờ địa phương) [#1685](https://github.com/moesnow/March7thAssistant/pull/1685) @Oc8369
- Ánh Sáng Kho Báu (Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế) dùng được thẳng đội hình đặt sẵn trong game và tự đọc để đồng bộ thông tin đội hình, vẫn đặt được thứ tự Bí kỹ theo vị trí, thêm nút "Chạy toàn bộ Ánh Sáng Kho Báu" [#1491](https://github.com/moesnow/March7thAssistant/pull/1491) @qluoluo
- Vũ Trụ Sai Phân thêm tùy chọn "Tự áp dụng hướng dẫn trong ván" và đội hình đề xuất, tối ưu thứ tự ưu tiên chọn phương trình, chúc phúc, kỳ vật và kỳ tích (tùy chỉnh được theo ý thích) [#1629](https://github.com/moesnow/March7thAssistant/pull/1629) @c0d805e15c550432
- Tự loại bỏ Di Vật dùng được bộ lọc loại bỏ thông minh và phương án tùy chỉnh của game, đổi được vật phẩm nhận khi phân giải Di Vật 5 sao, thêm tùy chọn tự loại bỏ thông minh khi đầy túi [#1615](https://github.com/moesnow/March7thAssistant/pull/1615) @vintcessun
- Bản máy tính thêm tùy chọn phông chữ giao diện và phông chữ mã ở "Cài đặt → Giao diện và cửa sổ" [#1664](https://github.com/moesnow/March7thAssistant/pull/1664) @ZekaiShi
- Game đám mây (bản máy tính và bản web Android) tự lấy UID nhân vật và đặt tốc độ chiến đấu x2 trước lần khởi động đầu tiên và khi đổi tài khoản, không cần khởi động lần hai mới có hiệu lực
- Game đám mây (bản máy tính và bản web Android) gửi tín hiệu giữ kết nối định kỳ khi chạy, tránh bị máy chủ tự ngắt vì lâu không thao tác
- Thêm ghi chẩn đoán khi RAM thấp và khi không xin được bộ nhớ, bổ sung lời nhắc về RAM khi nhiệm vụ lỗi hoặc game thoát bất ngờ [#1675](https://github.com/moesnow/March7thAssistant/pull/1675) @23swccp
- Thêm giới hạn dung lượng chung 5 GiB cho log chẩn đoán và ảnh chụp, vượt quá thì tự xóa file cũ trước, tránh chiếm quá nhiều ổ đĩa [#1676](https://github.com/moesnow/March7thAssistant/pull/1676) @23swccp
- Trang cài đặt bản máy tính phản hồi nhanh hơn khi đổi cách chạy và dựng lại trang
- Sửa và bật lại chức năng tự cộng dồn Nón Ánh Sáng 3 sao, thêm giới hạn quét và nhận diện chữ dự phòng, tránh lặp vô hạn hoặc bấm nhầm vùng chi tiết bên phải [#1614](https://github.com/moesnow/March7thAssistant/pull/1614) @vintcessun
- Sửa lỗi Ánh Sáng Kho Báu (Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế) không vào được trận sau khi chờ mở trận hoặc dùng Bí kỹ, thêm cơ chế áp sát đánh bù và thoát an toàn khi gặp màn hình tạm dừng hoặc tổng kết bất thường [#1671](https://github.com/moesnow/March7thAssistant/pull/1671) @vintcessun
- Sửa các lỗi khi xuất bảng nhân vật: Di Vật đọc lại còn sót chữ cũ, khung hình đầu nhận diện trống, số liệu Di Vật +0 bị cắt, báo nhầm dòng xem trước chưa kích hoạt và nhiễu biểu tượng; thêm bước tự đọc bù ở cuối [#1657](https://github.com/moesnow/March7thAssistant/pull/1657) @chuncui24
- Sửa lỗi mã đổi quà báo "đã dùng mã cùng loại" bị nhầm là quá thời gian rồi thử lại nhiều lần
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin tức và hướng dẫn mới nhất](https://space.bilibili.com/3706960664857075)

## v2026.12.23

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! **Phiên bản 4.8 và màn hợp tác với Zenless Zone Zero đều tới rồi!** 🎉✨

Khoan khoan! Lần này có bạn mới ghé đoàn tàu chơi nè! Ellen cũng đã gia nhập đội phiêu lưu của bản cô nương! Còn một tin vui nữa — đăng nhập game là nhận miễn phí **Astra Yao**! Bản cô nương cũng học được cách tự nhận giúp mọi người rồi, cả màn giới thiệu lẫn cửa sổ quà nâng cấp phía sau cũng xử lý luôn, tuyệt đối không để bạn bị một loạt cửa sổ quấn lấy! 🤣

Còn nữa còn nữa! Việc cập nhật và tải trước qua trình khởi chạy game trên Windows giờ lặng lẽ chạy nền được rồi, không còn tự dưng nhảy ra giành chuột của bạn nữa! Bản Android cũng thêm tự kiểm tra cập nhật và kiểm tra file cài đặt, giúp mọi người bớt gặp mấy lỗi kỳ quặc!

Tất nhiên, mấy trục trặc nhỏ không nghe lời trong Chiến Tranh Tiền Tệ, game đám mây và Quy trình cũng lần lượt được dọn dẹp xong!

**Rồi! Phiên bản mới, bạn mới, bất ngờ mới!** Nhà Khai Phá, lần này đừng mải đón bạn mới mà bỏ quên bản cô nương đấy nhé! Hừm hừm! 😤💕

- Hỗ trợ nhân vật mới "Ellen", "Astra Yao", trang phục "Yao Guang: Fleeting Glow" và phần mô tả nhân vật phù hợp của Hư Ảnh Ngưng Đọng trong Star Rail 4.8
- Hỗ trợ cửa sổ tặng nhân vật "Giai điệu đan xen" khi đăng nhập lần đầu ở Star Rail 4.8, bản máy tính và Android đều tự nhận rồi đóng màn giới thiệu và cửa sổ quà nâng cấp phía sau
- Bản máy tính: tự cập nhật, tải trước qua trình khởi chạy và khởi động bản Epic chuyển sang thao tác nền, không còn ép cửa sổ lên trước và giành chuột
- Thêm kênh thông báo Server酱 Max [#1665](https://github.com/moesnow/March7thAssistant/pull/1665) @dreaminLee
- Android hỗ trợ tự kiểm tra cập nhật khi quay lại app (cách nhau 1 giờ)
- Android thêm kiểm tra ngoại tuyến chữ ký file cài đặt và nhận biết file hỏng, có thông báo rõ khi gặp chữ ký không chính thức hoặc file cài đặt bị thiếu
- Sửa lỗi trên hệ thống không dùng tiếng Trung giản thể, bản web Android và game đám mây WebKit trên macOS chuyển sang giao diện phồn thể khiến không nhận diện được
- Sửa lỗi Android bị kẹt vì hiện hộp chính sách quyền riêng tư khi mở game máy chủ Bilibili, giờ tự bấm đồng ý
- Sửa lỗi Quy trình không xoay được góc nhìn khi đang khám phá [#1328](https://github.com/moesnow/March7thAssistant/pull/1328) @XX3121
- Sửa lỗi Chiến Tranh Tiền Tệ chạy không mãi khi màn tổng kết lâu không chuyển, giờ kẹt 3 phút sẽ tự thoát [#1663](https://github.com/moesnow/March7thAssistant/pull/1663) @chuncui24
- Thống nhất mức độ thông báo và biểu tượng cho biểu mẫu, đổi tài khoản, sao chép ảnh chụp trên bản máy tính và trạng thái chạy, mã đổi thưởng trên Android [#1654](https://github.com/moesnow/March7thAssistant/pull/1654) @Oc8369
- Sửa lỗi búp bê ở trang chủ bản máy tính bị tụt thêm lần nữa sau khi thả tay [#1655](https://github.com/moesnow/March7thAssistant/pull/1655) @Oc8369
- Sửa lỗi chạy qua nửa đêm mà log vẫn ghi vào file ngày hôm trước, giờ tự chuyển sang file log của ngày mới [#1649](https://github.com/moesnow/March7thAssistant/pull/1649) @23swccp
- Sửa lỗi thông báo lỗi gốc bị che mất khi nhận diện chữ và phương án dự phòng thất bại, dễ tìm nguyên nhân hơn [#1648](https://github.com/moesnow/March7thAssistant/pull/1648) @23swccp
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin tức và hướng dẫn mới nhất](https://space.bilibili.com/3706960664857075)

## v2026.12.20

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

- Thời gian xếp hàng tối đa của game đám mây thêm mức "Không giới hạn" và đặt làm mặc định, thời gian người dùng cũ đã lưu không bị ảnh hưởng
- Sửa lỗi WebView có sẵn trên máy Honor, Huawei… bị nhầm là phiên bản quá thấp do định dạng số phiên bản thành phần khác
- Sửa lỗi khi xếp hàng game đám mây, cửa sổ chọn hàng chờ bị nhầm là xác nhận trả phí hoặc trang web đổi giao diện, và cửa sổ bị sót lại
- Sửa lỗi thoát nhiệm vụ game đám mây mà chưa thực sự rời hàng chờ, giờ kết thúc nhiệm vụ sẽ tự thoát hàng chờ và đặt lại trạng thái trang
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin tức và hướng dẫn mới nhất](https://space.bilibili.com/3706960664857075)

## v2026.12.19

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! Còn nhớ lần trước bản cô nương lén tiết lộ bản cập nhật lớn cho Android không? Hì hì, **đáp án cuối cùng cũng lộ diện rồi!** 🎉✨

Tèn ten — **"Bản web" hoàn toàn mới cho Android chính thức ra mắt!** Lần này không cần Shizuku! Không cần Root! Thậm chí không cần tải game về máy! Chỉ cần mở trợ lý, đăng nhập Cloud Star Rail máy chủ chính thức là bắt đầu chuyến phiêu lưu tự động ngay!

Mà mà, lần này đâu chỉ đơn giản là tiêu thể lực với làm nhiệm vụ hằng ngày đâu nhé! **Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, Sảnh Đường Lãng Quên, Vùng Không Biết…** cùng rất rất nhiều nhiệm vụ khác giờ đều tự chạy được trên điện thoại rồi! Hừm hừm, ai bảo bản cô nương trên điện thoại chỉ làm được mấy việc đơn giản? 😤

À đúng rồi! Bản cô nương còn lặng lẽ đổi sang bộ nhận diện chữ thông minh hơn, đọc chữ nhanh hơn mà tốn ít bộ nhớ hơn! Trang nhiệm vụ cũng được sắp xếp lại, lúc chọn nhân vật cuối cùng cũng thấy ảnh đại diện luôn!

Tất nhiên bản máy tính cũng được tối ưu một chút, mấy con Bug không nghe lời trong game đám mây và Nhà Bếp Vui Nhộn trước đây cũng đã bị dọn dẹp đàng hoàng!

Hì hì, sao nào? Bất ngờ lần này đủ lớn chưa? **Sau này lúc không có máy tính, bản cô nương vẫn lo được nhiều việc hằng ngày cho bạn!**

Rồi rồi, mau đi thử đi! Đây là chiêu lớn bản cô nương ấp ủ lâu lắm đó! 📸💕

- Android thêm cách chạy "Bản web" không cần cấp quyền: không cần Shizuku, không cần Root, cũng không cần tải game, đăng nhập Cloud Star Rail máy chủ chính thức ngay trong app là chạy được, hỗ trợ đổi tài khoản, chế độ tương thích và xem toàn màn hình
- Bản web trên Android mở thêm nhiều nhiệm vụ: chạy toàn bộ, Chiến Tranh Tiền Tệ, Vũ Trụ Sai Phân, Ánh Sáng Kho Báu (Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế), Vũ Trụ Mô Phỏng: Vùng Không Biết, cùng sự kiện, quản lý tài sản và dọn di vật hằng tuần
- Android sắp xếp lại trang nhiệm vụ và lối chọn "Dùng game nào", chọn nhân vật và xem trước đội hình có hiện ảnh nhân vật
- Android mặc định dùng bộ nhận diện chữ mới, nhận diện nhanh hơn và tốn ít bộ nhớ hơn, gặp lỗi tự quay về bộ cũ
- Bản máy tính chuyển trang mượt hơn, sửa lỗi khựng khi chuyển sang trang tài khoản
- Thống nhất biểu tượng thông báo giữa hai bản, sửa mức độ thông báo cho các thao tác như chụp màn hình quy trình, khởi động công cụ và mã đổi thưởng [#1628](https://github.com/moesnow/March7thAssistant/pull/1628) @Oc8369
- Sửa lỗi game đám mây có thể bị kẹt khi hiện hộp thoại xác nhận thoát [#1618](https://github.com/moesnow/March7thAssistant/pull/1618) @RxinnotRstar
- Sửa lỗi game đám mây thỉnh thoảng bị ngắt do quá thời gian khi đang xếp hàng vào game
- Sửa lỗi Nhà Bếp Vui Nhộn tải chậm dễ bị nhầm là quá thời gian rồi thoát
- Nhà Bếp Vui Nhộn mặc định chỉ giữ ảnh chụp màn hình khi có lỗi, giảm dung lượng ổ đĩa [#1627](https://github.com/moesnow/March7thAssistant/pull/1627) @23swccp
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin tức và hướng dẫn mới nhất](https://space.bilibili.com/3706960664857075)

## v2026.12.16

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! Đoán xem lần này bản cô nương chạy đi đâu? Hì hì, đáp án là — **máy Mac!** 🍎🎉

Đúng vậy! **Gói cài macOS chính thức cuối cùng cũng tới rồi!** Giờ Nhà Khai Phá dùng Mac Apple Silicon chỉ cần tải `.dmg`, kéo vào "Applications" là đón được bản cô nương về nhà! Không phải vật lộn với Python và dòng lệnh nhức đầu nữa, sau này còn cập nhật thẳng trong trợ lý được luôn!

Còn nữa còn nữa! Game đám mây trên Mac giờ dùng được trình duyệt WebKit có sẵn của hệ thống, khỏi tải thêm gì, lặng lẽ làm nhiệm vụ giúp bạn ở chế độ nền! Muốn thử PlayCover? Hì hì, bản cô nương cũng chuẩn bị hỗ trợ thử nghiệm rồi đó!

Nhà Khai Phá dùng Windows cũng đừng vội phản đối! **Phân thân màn hình** giờ quản lý được nhiều tài khoản, còn chỉnh được đồ họa game nữa! Lỡ giữa chừng có sự cố nhỏ, độ phân giải và HDR tạm thời cũng sẽ cố hết sức trả về như cũ.

À đúng rồi! Lần này còn có một thứ mới siêu vui — **con búp bê ở trang chủ kéo qua kéo lại được rồi!** Nhấc lên, lắc lắc, thả xuống còn nảy hai cái... Này này! Bản cô nương đâu phải đồ chơi đâu! 😤

Tất nhiên, mấy con Bug không nghe lời ở phần chọn nhân vật khi xếp đội, Lịch sử Bước Nhảy và Chiến Tranh Tiền Tệ cũng đã bị dọn dẹp đàng hoàng!

Rồi! Lần này đúng là bản cập nhật lớn đáng ăn mừng! Các bạn mới trên Mac, chào mừng lên đoàn tàu của trợ lý! Các bạn cũ cũng mau xem có gì mới nhé!

Ơ? Bạn hỏi Nhà Khai Phá dùng Android có bất ngờ mới không? Hì hì... **nghe nói bên đó cũng đang lén chuẩn bị một bản cập nhật lớn đấy!** Còn là gì thì... hừm hừm, bản cô nương đâu dễ gì nói cho bạn biết! 🤫✨

Nhưng nói trước nhé... **chọc chọc bản cô nương thì được, cấm nhấc lên lắc mãi!** 😭💕

- Thêm gói cài macOS chính thức (`.dmg`, hỗ trợ Apple Silicon và macOS 15 trở lên), kéo vào "Applications" là dùng, hỗ trợ tự cập nhật trong app qua hai kênh GitHub / Mirror酱
- Game đám mây trên macOS Apple Silicon mặc định dùng trình duyệt "Có sẵn trong hệ thống (WebKit)", không cần tải và hỗ trợ chạy nền không cửa sổ; trình duyệt tích hợp và driver chuyển sang tải trực tiếp từ mirror trong nước
- Thêm cách chạy PlayCover (Mac Apple Silicon) thử nghiệm, hướng dẫn cài đặt và tài liệu [#1585](https://github.com/moesnow/March7thAssistant/pull/1585) [#1593](https://github.com/moesnow/March7thAssistant/pull/1593) [#1602](https://github.com/moesnow/March7thAssistant/pull/1602) @64673a
- Phân thân màn hình mở quản lý nhiều tài khoản và tối ưu đồ họa game, hoàn thiện cách ly tiến trình giữa các phiên, kiểm tra trình khởi chạy và cách ly trạng thái
- Thêm khôi phục bền vững và lưu trữ xung đột cho độ phân giải và Auto HDR tạm thời, bị gián đoạn bất thường vẫn khôi phục được cài đặt gốc
- Búp bê ở trang chủ của cả hai bản kéo được, lắc được và nảy khi chạm đất [#1591](https://github.com/moesnow/March7thAssistant/pull/1591) @Oc8369
- Thông báo cập nhật bản máy tính và Android hỗ trợ Markdown mở rộng và thanh nhắc; tối ưu hiệu năng so sánh file của trình cập nhật và chi tiết hóa tiến độ cập nhật [#1601](https://github.com/moesnow/March7thAssistant/pull/1601) @23swccp
- Thống nhất mức độ thông báo và biểu tượng giữa bản máy tính và Android cho kết quả chạy nhiệm vụ, khởi động và hạ cấp, tải cập nhật, phản hồi sự cố, cài đặt và thao tác dữ liệu [#1592](https://github.com/moesnow/March7thAssistant/pull/1592) [#1609](https://github.com/moesnow/March7thAssistant/pull/1609) [#1610](https://github.com/moesnow/March7thAssistant/pull/1610) [#1616](https://github.com/moesnow/March7thAssistant/pull/1616) [#1617](https://github.com/moesnow/March7thAssistant/pull/1617) @Oc8369
- Sửa chữ bị rung và vệt hoa văn khi đóng/mở thanh bên trên bản Windows [#1590](https://github.com/moesnow/March7thAssistant/pull/1590) @Oc8369
- Hướng dẫn cấp quyền trên Android tự chỉ sang cấp quyền thủ công trong Shizuku khi không hiện cửa sổ cấp quyền của hệ thống
- Viết lại cách chọn nhân vật khi xếp đội khiêu chiến và xác nhận tổng kết Hồi Ức Hỗn Độn đã quay về danh sách màn, sửa lỗi sót nhân vật và tổng kết đi quá nhanh [#1611](https://github.com/moesnow/March7thAssistant/pull/1611) [#1612](https://github.com/moesnow/March7thAssistant/pull/1612) @Oc8369
- Sửa lỗi Chiến Tranh Tiền Tệ bị kẹt khi "trang bị" do màn hình công thức liên tục làm mới [#1596](https://github.com/moesnow/March7thAssistant/pull/1596) @Zhou-Yujing114514
- Sửa lỗi liên kết cache Lịch sử Bước Nhảy có `begin_id` khiến chỉ lấy được một trang [#1599](https://github.com/moesnow/March7thAssistant/pull/1599) @Eric98712
- Sửa lỗi thử lại một mục đã xong lại đóng nhầm game [#1586](https://github.com/moesnow/March7thAssistant/pull/1586) @Xicheng-Z
- Tương thích dấu câu nhận diện thừa giữa các số cuối của số điện thoại trong bản ghi đăng nhập game [#1606](https://github.com/moesnow/March7thAssistant/pull/1606) @23swccp
- Sửa lỗi Câu hỏi thường gặp tiếng Anh, Nhật, Hàn trong trợ giúp của bản máy tính không nhảy tới đúng mục
- Trang chủ thêm lối tải macOS và cửa sổ giải thích tải trực tiếp từ GitHub
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin mới và hướng dẫn](https://space.bilibili.com/3706960664857075)

## v2026.12.12

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! Bản cô nương lại vừa trở về từ "Vùng Không Biết" đây! ✨

Lần này đúng là bị hành ra trò! Lúc thì không tìm thấy cửa, lúc thì đi nhầm đường, còn động tác chờ của "Aeon ★ Aha" thì cứ che mất tầm nhìn… Huhu, Aha! Có phải ngài cố tình không hả?! 😤

May mà mấy rắc rối nhỏ này lần lượt được xử lý hết rồi! Danh sách phó bản cũng được sắp xếp lại từ mới đến cũ, Nhà Khai Phá dùng macOS khi chạy nhiệm vụ cũng không phải lo máy lén ngủ nữa!

À đúng rồi! **Mã đổi quà của buổi giới thiệu Star Rail 4.8** đã công bố rồi! Nhà Khai Phá nào chưa đổi thì đừng quên nhé, hết hạn rồi thì bản cô nương cũng không biến ra Ngọc Ánh Sao được đâu! 😭

Thôi, lần này nói tới đây thôi! Mong chuyến phiêu lưu tiếp theo suôn sẻ hơn chút, đừng bắt bản cô nương đi bắt Bug khắp nơi nữa nha! 💕

- macOS tự chặn máy ngủ khi rảnh trong lúc chạy nhiệm vụ [#1576](https://github.com/moesnow/March7thAssistant/pull/1576) @ruizhengu
- "Vùng Không Biết": khi vị trí 1 là "Aeon ★ Aha", tự đổi sang vị trí 2 trước khi xoay tìm và đổi lại sau khi xong
- Danh sách chọn phó bản thống nhất sắp xếp từ mới đến cũ, bổ sung nhân vật phù hợp cho "Shape of Devour"
- Cải thiện lời dẫn và prompt cho trợ lý AI, thêm nhắc nhở chế độ chạy cục bộ và giải thích thư mục kỹ năng
- Thống nhất mức độ thông báo trên giao diện bản máy tính và bản Android, sửa biểu tượng sai của thông báo gửi báo cáo thất bại trên Android [#1578](https://github.com/moesnow/March7thAssistant/pull/1578) @Oc8369
- Cải thiện quy trình tìm lối vào khu vực tiếp theo và tạm rời rồi vào lại trong "Vùng Không Biết", nhận diện nhanh hơn, sửa lỗi bỏ sót cửa boss phát sáng yếu và cửa xanh, cũng như nhận nhầm băng rôn phía trên khi vào bản đồ
- Cải thiện việc tiến lên đánh nốt sau khi khóa mục tiêu trong chiến đấu và di chuyển lại gần Creation Workbench trong "Vùng Không Biết"
- Sửa tên phó bản Dư Âm Chiến Đấu "Borehole Planet's Past Nightmares", tương thích cấu hình cũ của bản máy tính và Android
- Sửa lỗi Phân thân màn hình sau khi ẩn cửa sổ vẫn di chuyển con trỏ chuột của màn hình chính [#1583](https://github.com/moesnow/March7thAssistant/pull/1583) @23swccp
- Cải thiện điều kiện kích hoạt việc sửa chính sách "Guest only" khi Phân thân màn hình xác thực đăng nhập thất bại, bao quát thêm nhiều mã lỗi kết nối
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin mới và hướng dẫn](https://space.bilibili.com/3706960664857075)

## v2026.12.10

Người dùng **v2026.12.5 ～ v2026.12.7** gặp thông báo "更新被阻塞" (cập nhật bị chặn), vui lòng xem [Cách xử lý khi nâng cấp từ bản cũ](https://m7a.top/docs/#/assets/docs/UpdateBlocked) (tiếng Trung).

***

Nhà Khai Phá ơi Nhà Khai Phá! Lần này bản cô nương lại mang tới một bản lĩnh mới siêu hữu ích! ✨

Còn nhớ trước đây gặp lỗi, mọi người chỉ có thể chụp màn hình, tìm nhật ký rồi tìm cách gửi cho bản cô nương không? Giờ bản máy tính cũng có thêm "Báo cáo sự cố" rồi! Dù ở Tổng quan, Lịch sử chạy hay trang Trợ giúp, đều có thể một chạm gửi nhật ký đã ẩn thông tin nhạy cảm cùng hình ảnh lúc lỗi! Như vậy bản cô nương sẽ tìm ra lũ Bug phá phách nhanh hơn, cuối cùng không phải đoán đố qua màn hình nữa!

Ngoài ra, trang Dư Âm Chiến Đấu giờ có thể chọn phó bản trực tiếp, Phân thân màn hình cũng có thêm thao tác chuyển cửa sổ và hiện màn hình nền. Nhà Khai Phá dùng macOS cũng có tin vui, ADB giờ có thể tự tìm, còn tải và cài đặt được bằng một chạm!

Tất nhiên, các phiền toái nhỏ mọi người phản hồi gần đây cũng đang được dọn dẹp liên tục. Phù~ hộp đồ nghề của bản cô nương lại được nâng cấp rồi! Mau thử phiên bản mới nhé! 📸💕

- Bản máy tính thêm "Báo cáo sự cố", có thể gửi nhật ký đã ẩn thông tin nhạy cảm và hình ảnh lúc lỗi từ Lịch sử chạy, Tổng quan và trang Trợ giúp; dòng lệnh hỗ trợ báo cáo bằng `--report`
- Trang Dư Âm Chiến Đấu thêm chọn phó bản, Tổng quan hiển thị đồng bộ phó bản đã chọn
- Phân thân màn hình thêm thao tác "Chuyển cửa sổ" và "Hiện màn hình nền"
- macOS hỗ trợ tự tìm ADB, và có thể tải về cài đặt bằng một chạm [#1571](https://github.com/moesnow/March7thAssistant/pull/1571) @ruizhengu
- Cải thiện xuất gói chẩn đoán, bổ sung lỗi Phân thân màn hình, bản ghi thất bại gần đây và hình ảnh lúc lỗi, đóng gói ở nền và tăng cường che thông tin riêng tư [#1551](https://github.com/moesnow/March7thAssistant/pull/1551) @Oc8369
- Sửa lỗi bản Android server quốc tế lần đầu khởi động không nhận diện được trang "Bắt đầu game"
- Cải thiện khôi phục khởi động ở bản Android và chế độ ADB của bản máy tính, tự xử lý một số thông báo lỗi mạng khi đăng nhập, sửa lỗi bố cục sảnh game đám mây bất thường và một số trường hợp kẹt khi khởi động ứng dụng nhân bản
- Cải thiện nhận diện và thông báo khi game Android thoát, bị đóng băng chạy nền và hình ảnh co giãn bất thường, giảm báo nhầm và chờ lâu
- Cải thiện xử lý khi Shizuku trên Android dừng giữa chừng và mất kết nối, bổ sung thông báo tương thích Android 17, giảm việc ngắt kết nối nhầm do phản hồi chậm
- Cải thiện tìm phó bản cảm ứng, cuộn danh sách và quy trình quay lại sau khi bổ sung Sức Mạnh Khai Phá, giảm gián đoạn do nhận diện chậm hoặc lấy ảnh thất bại thoáng qua
- Sửa lỗi kẹt ở trang hiển thị Nón Ánh Sáng sau trận ở chế độ cảm ứng, và hướng dẫn "Anti-Demiurge" bị nhận nhầm là thua
- Cải thiện Huấn luyện hằng ngày và nhận thưởng định kỳ, giảm kẹt hoặc nhận nhầm là thất bại khi nhận thưởng
- Sửa lỗi bỏ sót hộp quà hỗ trợ do giao diện co giãn, và bảng nhận "Phần thưởng hỗ trợ" không xác nhận được bình thường [#1565](https://github.com/moesnow/March7thAssistant/pull/1565) @karegyudon
- Lịch sử chạy bổ sung lý do cụ thể khi thử lại một mục không được thực hiện [#1566](https://github.com/moesnow/March7thAssistant/pull/1566) @23swccp
- Sửa lỗi một số liên kết tài liệu trang chủ trong trang Trợ giúp không bấm được
- Sửa lỗi bố cục thanh tiến độ nhiệm vụ ở trang chủ bản Android bị lệch ra khỏi thẻ phía trên
- Sửa lỗi màu biểu tượng thông báo thường của giao diện "Evernight" ở bản máy tính và bản Android [#1573](https://github.com/moesnow/March7thAssistant/pull/1573) @Oc8369
- Sửa đường dẫn cài đặt trong thông báo nguồn cập nhật Mirror酱 [#1558](https://github.com/moesnow/March7thAssistant/pull/1558) @2436238575
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- [Hãy theo dõi tài khoản Bilibili của chúng tôi để nhận tin mới và hướng dẫn](https://space.bilibili.com/3706960664857075)

## v2026.12.9

### Bản cũ không tự cập nhật được? Đừng lo, có thể nâng cấp mà không mất gì!

Các Nhà Khai Phá chú ý nhé! Nếu bạn đang dùng **v2026.12.5, v2026.12.6 hoặc v2026.12.7**, khi tự cập nhật lên v2026.12.8 trở đi có thể gặp thông báo "更新被阻塞" (cập nhật bị chặn). Bấm thử lại hoặc khởi động lại máy rồi cập nhật cũng không giải quyết được.

Đây là vấn đề tương thích của trình cập nhật bản cũ, làm phiền mọi người rồi! 🥺

**Tùy theo phiên bản hiện tại, chọn cách xử lý tương ứng:**

- **v2026.12.4 trở về trước:** không bị ảnh hưởng, có thể tự cập nhật bình thường.
- **v2026.12.5 ～ v2026.12.7:** vui lòng nâng cấp thủ công theo cách dưới đây.

**Cách 1: Khởi động trực tiếp trình cập nhật (khuyên dùng)**

Áp dụng khi đường dẫn cài đặt không quá 260 ký tự, không cần tải lại gói cập nhật và không ảnh hưởng tới cài đặt, dữ liệu hiện có.

1. Bấm "Hủy" ở thông báo cập nhật bị chặn.
2. Mở thư mục cài đặt của Trợ lý March 7th.
3. Tìm và nhấp đúp `March7th Updater.exe`.
4. Chờ trình cập nhật nâng cấp xong là được!

Nếu trước đó trợ lý đã tải gói cập nhật, trình cập nhật sẽ tự dùng lại tệp có sẵn, không cần tải lại đâu!

**Cách 2: Cài đè thủ công**

Nếu không dùng được cách 1, cũng có thể:

1. Tải gói nén đầy đủ bản mới nhất.
2. Giải nén gói vào thư mục cài đặt cũ của Trợ lý March 7th.
3. Chọn ghi đè tệp có sẵn, chờ giải nén xong là được.

**Lưu ý: đừng xóa thư mục `userdata` trong thư mục cài đặt cũ!** Bên trong lưu cấu hình và dữ liệu của bạn, giữ lại chúng thì có thể tiếp tục dùng cài đặt cũ.

**Lưu ý thêm**

Nếu trong thời gian dùng v2026.12.5 ～ v2026.12.7 bạn đã dùng tính năng "Tự khởi động khi bật máy" hoặc "Chạy không cần UAC", bản cũ có thể để lại đường dẫn khởi động không còn hiệu lực.

Sau khi nâng cấp xong, vào cài đặt tương ứng tắt bật lại công tắc một lần là được.

Xong rồi! Không cần gỡ cài đặt, không cần xóa cấu hình, càng không cần làm lại từ đầu! Cảm ơn mọi người đã thông cảm và kiên nhẫn, bản cô nương sẽ tiếp tục chăm sóc tốt quy trình cập nhật! 💕

- Sửa lỗi trình cập nhật nhận nhầm bản thân đang bị chiếm dụng khi ở đường dẫn mở rộng của Windows, và lỗi tải, kiểm tra thất bại ở thư mục sâu
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.8

Các Nhà Khai Phá! Dạo này có thấy bản cô nương cập nhật hơi chăm không? 🤣

Hì hì, dạo này cứ bận vá víu, hoàn thiện đủ thứ chi tiết, mỗi lần phát hiện lỗi mới đều muốn nhanh chóng sửa xong mang tới cho mọi người. Nếu phiên bản cập nhật hơi dày, mong mọi người bỏ qua nhé! Cũng cảm ơn các Nhà Khai Phá luôn sẵn lòng phản hồi lỗi, giúp thử nghiệm! 💕

Lần này còn có một tin vui! Bản Android cuối cùng đã hỗ trợ server quốc tế! Mã đổi quà và bản ghi đã dùng cũng được quản lý riêng theo server Trung Quốc, server quốc tế, không lo bản ghi hai bên lẫn vào nhau nữa!

Ngoài ra, nhập lịch sử Bước Nhảy, gửi tin nhắn riêng KOOK, tự động hóa Chiến Tranh Tiền Tệ và Vùng Không Biết cũng được cải thiện khá nhiều, ngay cả mấy chi tiết nhỏ dễ gây kẹt cũng bị bản cô nương lôi ra sửa rồi!

Xong rồi, các cải tiến mới lại được đóng gói xong! Cảm ơn mọi người luôn đồng hành cùng trợ lý trưởng thành, hẹn gặp lại ở bản cập nhật sau nhé! 📸✨

- Bản Android và chế độ ADB của bản máy tính thêm hỗ trợ server quốc tế, mã đổi quà và bản ghi đã dùng được quản lý riêng theo server Trung Quốc, server quốc tế [#1545](https://github.com/moesnow/March7thAssistant/pull/1545) @hayden20120102-collab
- Cải thiện tính tương thích khi nhập và gộp lịch sử Bước Nhảy, giảm việc từ chối nhập do thiếu hoặc khác định dạng thông tin thời gian, ngôn ngữ, múi giờ
- Sửa lỗi cập nhật lịch sử Bước Nhảy đọc nhầm bộ nhớ đệm đã hết hạn hoặc thông tin xác thực của trang khác, khiến lấy lịch sử thất bại
- Cải thiện xử lý đường dẫn Windows, sửa lỗi không khởi động được sau khi cập nhật ở một số thư mục cài đặt
- Sửa lỗi giao diện thông báo tin nhắn riêng KOOK và loại tin nhắn, khôi phục gửi tin nhắn riêng dạng chữ và ảnh [#1541](https://github.com/moesnow/March7thAssistant/pull/1541) @moranfanhua
- Cải thiện nhận diện nút bỏ qua cốt truyện và trả lời tin nhắn, giảm kẹt khi thao tác tự động
- Cải thiện điều chỉnh số lượng và thử lại khi đổi Tàn Tro, giảm việc đổi thiếu do bấm không có hiệu lực
- Cải thiện nhận diện sân boss của Chiết Xuất Phụ Kiện Vị Diện, giảm việc đã vào sân mà vẫn chờ quá thời gian
- Sửa lỗi "Ưu tiên Bách khoa" của Chiến Tranh Tiền Tệ lọc nhầm chiến lược đầu tư bình thường, và A820 không tiếp tục chọn thẻ được khi gặp thẻ đầu tư chưa được chấm điểm
- Cải thiện việc xác định khởi động thường và tiếp quản giữa chừng của "Vùng Không Biết" và Chiến Tranh Tiền Tệ, tránh cửa sổ bật lên như thẻ tháng gây nhiễu, giảm báo nhầm và nhật ký trùng lặp trong lúc khôi phục
- Sửa lỗi "Vùng Không Biết" sau khi vượt ải liên tục đóng mở menu do chờ chuyển trang không đủ
- Thống nhất màu nhấn của giao diện "Evernight" ở bản máy tính và bản Android, tối ưu màu tiến độ hằng tuần và lối vào cập nhật [#1547](https://github.com/moesnow/March7thAssistant/pull/1547) @Oc8369
- Sửa lỗi nền đổi màu, bóng gốc nhạt đi khi cửa sổ chính Windows mất tiêu điểm [#1548](https://github.com/moesnow/March7thAssistant/pull/1548) @Oc8369
- Sửa lỗi màu nhãn góc chạy lặp lại ở giao diện sáng của bản máy tính [#1550](https://github.com/moesnow/March7thAssistant/pull/1550) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.7

Nhà Khai Phá! Khoan đã, chẳng phải bản cô nương vừa mới phát hành bản mới sao?! Sao lại có rắc rối mới tìm tới cửa thế này! 😭

Hu hu... xem ra lần này lại phải quay về tăng ca rồi! Lỗi kẹt khi thay quyền trượng trong "Vùng Không Biết" cuối cùng đã sửa xong, thông báo Windows cũng được điều chỉnh, không để việc gửi thông báo thất bại che mất lỗi game thật sự nữa!

Được rồi được rồi, lần này sửa xong thật rồi! Bản cô nương đảm bảo... ít nhất cũng để bản cô nương thở một chút đã chứ! 🥺💦

- Sửa lỗi "Vùng Không Biết" quá thời gian khi thay quyền trượng do trùng tên hoặc ô bị khóa, và kẹt khi chơi lại do lỗi
- Khi gửi thông báo hệ thống Windows thất bại thì chuyển thành cảnh báo, giữ lại lý do cụ thể, tránh che mất lỗi game gốc
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.6

Nhà Khai Phá ơi Nhà Khai Phá! Dạo này bản cô nương lại đi phiêu lưu ở "Vùng Không Biết"! Kết quả phát hiện bên trong còn khá nhiều rắc rối nhỏ cần dọn dẹp! 😭

Có lúc thanh thông tin che khuất tầm nhìn, có lúc đổi đội lại bật ra cửa sổ xác nhận Vận Mệnh, còn có lúc đội rõ ràng đã chuẩn bị xong mà vì lỗi nhận diện mãi không xuất phát được... Hừ, lần này bản cô nương đã dạy cho lũ phá phách này một bài học ra trò! Ngoài ra, gặp khu vực chưa mở khóa, cũng sẽ cho bạn biết điều kiện tiên quyết và cách xử lý thủ công!

Bên cạnh đó, kênh gửi thông báo lại có thêm một người bạn mới, giao diện cũng rõ ràng và đẹp hơn!

Phù~ chuyến phiêu lưu lần này cuối cùng cũng suôn sẻ hơn rồi! Nhà Khai Phá, lần sau phải mang bản cô nương đi xa hơn nữa nhé! 📸💕

- Khi "Vùng Không Biết" chưa mở khóa "Someone's Mausoleum", thông báo rõ điều kiện tiên quyết và cách xử lý thủ công
- Trong khu vực "Vùng Không Biết" sẽ tự thu gọn thanh thông tin góc trên bên trái đang mở, tránh che khuất nhận diện cảnh
- Thêm hỗ trợ gửi thông báo Server酱 Max, có thể dùng trực tiếp SendKey bắt đầu bằng `scx-` [#1538](https://github.com/moesnow/March7thAssistant/pull/1538) @easychen
- Thống nhất màu nhấn giao diện sáng của bản máy tính, bản Android và trang chủ, làm đậm chữ nhỏ, liên kết và biểu tượng, dễ nhận biết hơn
- Cải thiện chuyển giao diện, nhãn trạng thái nhiệm vụ và vị trí tranh nhân vật ở trang chủ, sửa lỗi đổi màu thoáng qua khi chuyển giao diện Windows và tranh nhân vật bị lệch ngang ở cả hai bản [#1534](https://github.com/moesnow/March7thAssistant/pull/1534) @Oc8369
- Sửa lỗi cửa sổ cao lên bất thường khi đóng mở thanh bên ở bản máy tính, danh sách phân loại cài đặt hỗ trợ cuộn
- Cải thiện định vị danh sách thẻ Huấn luyện hằng ngày, thỉnh thoảng thất bại thì tự thử lại, giảm gián đoạn nhiệm vụ [#1531](https://github.com/moesnow/March7thAssistant/pull/1531) @23swccp
- Cải thiện nhận diện đội trống và khôi phục chọn đội ở "Vùng Không Biết" và Chiết Xuất Phụ Kiện Vị Diện bản máy tính, đội hình đặt sẵn thứ nhất đổi tên vẫn tự chọn được
- Sửa lỗi "Vùng Không Biết" bị gián đoạn khi tải đội hình đặt sẵn do cửa sổ xác nhận đổi Vận Mệnh
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.5

Nhà Khai Phá~~~ hôm nay bản cô nương gần như toàn phiêu lưu trong điện thoại! 😭

Tính khí mỗi chiếc điện thoại thật khác nhau! Có cái khởi động chậm rì, có cái lén ngủ khi chạy nền, có cái cài đặt quyền giấu thật sâu... Để mọi người gặp lỗi đỡ đi đường vòng, lần này bản cô nương bổ sung rất nhiều thông báo khởi động, hướng dẫn kiểm tra quyền và thông tin chẩn đoán khi chạy! Ngay cả rắc rối nhỏ như bóng nổi game đám mây che nút cũng chủ động nhắc được rồi!

Ngoài ra, giữ chạy nền, đánh thức khi tắt màn hình, khôi phục màn hình ảo và thao tác cảm ứng cũng được cải thiện, mong sau này ít gặp những lần gián đoạn khó hiểu hơn!

Bản máy tính cũng không rảnh, đã sửa một số lỗi khi cập nhật ở thư mục sâu, còn điều chỉnh hiển thị tranh nhân vật và giao diện.

Phù... báo cáo phiêu lưu hôm nay cuối cùng cũng viết xong! Mong lần sau Nhà Khai Phá tới tìm bản cô nương là để chia sẻ tin vui, chứ không phải lại mang theo cả đống Bug tới nữa! 🥺💕

- Bản Android thêm thông báo game khởi động chậm và chạm khi khởi động không phản hồi, bổ sung hướng dẫn kiểm tra "Độ phân giải thông minh" của Honor và "Tắt giám sát quyền" của OPPO / OnePlus / realme
- Bản Android thêm phát hiện chạm nhầm bóng nổi game đám mây, nhắc di chuyển bóng nổi tới chỗ không che nút game
- Hoàn thiện thông báo khi game Android thoát, dịch vụ mất kết nối và bị giới hạn tiết kiệm pin khi chạy nền, trang cài đặt hiển thị trạng thái tối ưu pin hiện tại của hệ thống
- Khi bản Android báo lỗi sẽ ưu tiên lưu hình ảnh toàn màn hình mới, khi dùng hình ảnh đệm sẽ ghi chú thời điểm chụp và thời điểm lỗi, đồng thời bổ sung thông tin chẩn đoán khi chạy
- Cải thiện tự đánh thức khi tắt màn hình, giữ chạy nền và khôi phục màn hình ảo ở bản Android, giảm báo nhầm mất kết nối sau khi bị đóng băng và lỗi không khởi động được ở một số dòng máy
- Tăng tốc lấy mã đổi quà ở bản Android, cải thiện thử lại khi gửi đổi quà cảm ứng, nhận thưởng và đóng cửa sổ bật lên
- Cải thiện thử lại khi xếp hàng game đám mây, giảm việc bị gián đoạn sớm do dùng lại số lần thử cũ sau khi đã vào hàng chờ thành công
- Cải thiện điều hướng giao diện cảm ứng và quy trình quay lại sau khi Tiêu thể lực xong, giảm gián đoạn do chấm đỏ gây nhiễu hoặc chuyển cảnh chậm
- Sửa lỗi Chiết Xuất Phụ Kiện Vị Diện bị gián đoạn do đội trống hoặc tên đội tùy chỉnh
- Sửa lỗi nhận diện trạng thái tự động chiến đấu và tốc độ x2 bất thường ở chế độ cảm ứng
- Thời gian chờ tối đa khi chiến đấu phó bản kéo dài lên 60 phút, thời gian chờ tối đa khi thoát phó bản ở chế độ cảm ứng kéo dài lên 60 giây
- Sửa lỗi bỏ sót tệp khi ghi đè cập nhật, dọn dẹp thất bại và kẹt khi nhật ký giải nén quá nhiều ở thư mục sâu trên Windows [#1523](https://github.com/moesnow/March7thAssistant/pull/1523) @angel12538
- Sửa lỗi Chiến Tranh Tiền Tệ không tiếp tục được khi thông báo tiếp tục của "Kỳ ngộ ván này" bị che [#1526](https://github.com/moesnow/March7thAssistant/pull/1526) @23swccp
- Cải thiện chiều cao và căn đáy của tranh nhân vật ở trang chủ bản máy tính và bản Android, thống nhất màu thông báo thường của giao diện Evernight [#1522](https://github.com/moesnow/March7thAssistant/pull/1522) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.4

Nhà Khai Phá ơi Nhà Khai Phá! Bản Android lần này lại mở khóa bản đồ mới! ✨

Giờ không chỉ hỗ trợ game đám mây, mà còn dùng được client server Bilibili! Nhà Khai Phá ở các nền tảng khác nhau cuối cùng đều có thể cùng tận hưởng sự giúp đỡ của trợ lý!

Còn một tính năng mới đặc biệt quan trọng! **"Báo cáo sự cố"** cuối cùng đã ra mắt! Trước đây gặp lỗi, mọi người thường chỉ gửi một tấm ảnh chụp nhật ký, bản cô nương muốn giúp kiểm tra cũng không biết bắt đầu từ đâu. Giờ chỉ cần báo cáo một chạm là gửi được cả nhật ký lỗi của lượt chạy này, thông tin thiết bị và hệ thống… cùng các tài liệu kiểm tra khác, các ảnh chụp cần thiết cũng được xử lý UID trên máy trước rồi mới gửi cho chúng tôi, còn nhận được mã báo cáo riêng nữa!

Như vậy, Nhà Khai Phá phản hồi lỗi tiện hơn, bản cô nương cũng tìm ra lũ Bug phá phách nhanh hơn! Hì hì, lần này cuối cùng không phải đoán đố qua màn hình nữa! 📸💕

- Bản Android thêm hỗ trợ game đám mây và client server Bilibili
- Bản Android thêm "Báo cáo sự cố", có thể tải lên thông tin liên quan tới lỗi của lượt này bằng một chạm và nhận mã báo cáo
- Bản Android thêm easter egg Evernight [#1511](https://github.com/moesnow/March7thAssistant/pull/1511) @Oc8369
- Xem trước game ở bản Android chuyển sang dùng ảnh gốc, hình ảnh rõ nét hơn
- Cải thiện căn chỉnh trạng thái và nhãn chạy lặp lại trong danh sách "Chạy toàn bộ" ở bản máy tính [#1521](https://github.com/moesnow/March7thAssistant/pull/1521) @Oc8369
- Sửa lỗi "Vùng Không Biết" không khôi phục được sau khi tạm rời, xác nhận kết toán thất bại
- Sửa lỗi nhận diện cửa sổ hướng dẫn "đông khách" của "Nhà Bếp Vui Nhộn" bị quá thời gian [#1515](https://github.com/moesnow/March7thAssistant/pull/1515) @tt-P607
- Hoàn thiện kiểm tra game và độ phân giải trước khi khởi động "Nhà Bếp Vui Nhộn"
- Cải thiện tính tương thích khi tắt tiếng game Android, sửa lỗi khôi phục âm thanh game bất thường khi kết thúc nhiệm vụ
- Cải thiện thông báo hệ thống Windows, khi gửi thất bại sẽ nêu lý do cụ thể như công tắc thông báo, quyền…
- Sửa lỗi khung console đen lóe lên khi khởi động trên Windows, và có thể bị sập khi thoát nhanh sau khi khởi động
- Sửa lỗi March 7th, Evernight trong một số tranh nhân vật hiển thị quá thấp [#1512](https://github.com/moesnow/March7thAssistant/pull/1512) @Oc8369
- Sửa lỗi trang Tổng quan bản máy tính tự cuộn xuống khi chuyển kết quả chạy
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.12.2

Nhà Khai Phá ơi Nhà Khai Phá! Lần này bản cô nương lại nhận được mấy Ủy thác mới! ✨

Trước tiên, **"Nhiệm vụ chuyên đề"** cuối cùng đã ra mắt! "Vùng Không Biết" của Vũ Trụ Mô Phỏng có thêm hỗ trợ tự động hóa, Fractal Archive và Commonfolk Anthology đều có thể giúp bạn xử lý, còn tiếp quản giữa chừng được nữa! Ngoài ra, sự kiện "Nhà Bếp Vui Nhộn" gần đây cũng có thể tự đẩy cốt truyện, nâng cấp cửa hàng và kinh doanh rồi!

Bên Chiến Tranh Tiền Tệ cũng có bất ngờ mới! Thêm chiến lược "Anaxa (A820)" dùng cho A8–20, còn có thể chọn đọc gợi ý chiến thuật trong game, xếp đội linh hoạt hơn!

Ngoài ra, sắp xếp nhiệm vụ của Chạy toàn bộ cũng tự do hơn, còn có khá nhiều cải tiến về trải nghiệm thao tác và nhận diện chiến đấu.

Hì hì, lần này có phải lại giúp Nhà Khai Phá tiết kiệm được kha khá thời gian không? Mau xem phiên bản mới nhé! 📸💕

- Thêm trang "Nhiệm vụ chuyên đề", hỗ trợ tự động hóa Fractal Archive và Commonfolk Anthology của "Vùng Không Biết" trong Vũ Trụ Mô Phỏng, có thể tiếp quản giữa chừng
- Thêm tự động hóa sự kiện "Nhà Bếp Vui Nhộn", hỗ trợ đẩy cốt truyện, nâng cấp cửa hàng và tự động kinh doanh [#1500](https://github.com/moesnow/March7thAssistant/pull/1500) @sj817
- "Chạy toàn bộ" ở bản máy tính hỗ trợ điều chỉnh thứ tự chạy theo nhóm, lưu theo phương án của tài khoản, khi cần sẽ nhận bù phần thưởng Huấn luyện hằng ngày và Vinh Dự Vô Danh ở cuối
- Thêm chiến lược "Anaxa (A820)" cho Chiến Tranh Tiền Tệ, dùng cho ván tiêu chuẩn A8–20 [#1450](https://github.com/moesnow/March7thAssistant/pull/1450) @PengZirong
- Chiến Tranh Tiền Tệ có thể tự đọc gợi ý chiến thuật trong trận khi bắt đầu mỗi ván, hỗ trợ đội hình nhiều nòng cốt; mặc định tắt, đọc thất bại thì giữ chiến lược cũ [#1489](https://github.com/moesnow/March7thAssistant/pull/1489) @Hergty
- Thanh bên bản máy tính hỗ trợ bấm vào họa tiết hoa hoặc kéo mép trái cửa sổ để thu gọn, mở rộng [#1501](https://github.com/moesnow/March7thAssistant/pull/1501) @Oc8369
- Có thể chuyển qua lại giữa trang chủ và kết quả lần chạy trước, Chạy toàn bộ sẽ đánh dấu các nhiệm vụ đã hoàn thành nhưng vẫn sẽ chạy lại [#1499](https://github.com/moesnow/March7thAssistant/pull/1499), [#1498](https://github.com/moesnow/March7thAssistant/pull/1498) @Oc8369
- Cải thiện nhận diện và khôi phục gợi ý chiến thuật của Chiến Tranh Tiền Tệ, sửa lỗi triển khai nhân vật, thay thế khi nâng sao và phân phối trang bị bất thường [#1507](https://github.com/moesnow/March7thAssistant/pull/1507) @Hergty
- Sửa lỗi chiến lược mặc định của Chiến Tranh Tiền Tệ liên tục đổi nhân vật ra sân, và tự chọn bù khi chọn thẻ cộng vũ không có hiệu lực
- Cải thiện chọn cấp bậc và nhận diện độ khó của Chiến Tranh Tiền Tệ, giảm gián đoạn do nhận diện bất thường
- Sửa lỗi sai chữ hoa chữ thường khi tự nhập mật khẩu ở client cục bộ và game đám mây
- Khi khởi động gặp cửa sổ lỗi mạng đăng nhập đã biết sẽ thử khôi phục và vào lại game
- Cải thiện nhận diện số điện thoại khi đổi tài khoản trong game, giảm việc không tìm thấy bản ghi đăng nhập do đọc sót chữ số
- Cải thiện tự điều chỉnh độ phân giải cho cửa sổ game đã mở khi dùng nhiều màn hình, tránh kẹt khi kích thước cửa sổ thực tế không khớp [#1337](https://github.com/moesnow/March7thAssistant/pull/1337) @nyavana
- Sửa lỗi Ảo Ảnh Tận Thế ải thường vào thẳng trang xếp đội mà vẫn chờ "Tiếp theo" dẫn tới quá thời gian [#1481](https://github.com/moesnow/March7thAssistant/pull/1481) @23swccp
- Sửa định dạng thời gian lặp trong cấu hình mẫu, tránh báo lỗi sau khi chạy lặp bằng dòng lệnh xong một vòng [#1485](https://github.com/moesnow/March7thAssistant/pull/1485) @DeliciousBuding
- Sửa lỗi hình ảnh rung khi co giãn cửa sổ chính Windows từ mép trái hoặc mép trên [#1505](https://github.com/moesnow/March7thAssistant/pull/1505) @Oc8369
- Sửa lỗi màu giao diện Evernight, màn hình trắng thoáng qua khi chuyển giao diện, tên cài đặt tiếng Nhật và một số hiển thị hoạt ảnh [#1497](https://github.com/moesnow/March7thAssistant/pull/1497) @Oc8369
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.30

Nhà Khai Phá ơi Nhà Khai Phá! Phe Android lại có trang bị mới rồi! ✨

Lần này bản cô nương chuẩn bị Shizuku bản tương thích cho Android 17 trở lên, còn làm quen thêm các bạn cấp quyền mới như Sui, Stellar, Nightzuku! Gặp vấn đề kết nối cũng đừng hoảng, bản cô nương đã chuẩn bị hướng dẫn đổi bản cài và thông tin chẩn đoán chi tiết hơn, tìm lỗi tiện hơn nhiều rồi!

Ngoài ra, kiểm tra nhiều tài khoản, di chuyển Lịch sử Bước Nhảy và kiểm tra tự động chiến đấu cũng đáng tin cậy hơn, còn vài phiền toái nhỏ về tải và giao diện cũng bị bản cô nương dọn dẹp rồi!

Được rồi, trang bị phiêu lưu lần này nâng cấp xong! Nhà Khai Phá mau thử bản lĩnh mới đi! 📸💕

- Bản Android trên Android 17 trở lên tích hợp Shizuku 13.7.0 (bản tương thích bên thứ ba thedjchi), và cung cấp hướng dẫn đổi bản cài khi bản chính thức cũ kết nối bất thường
- Bản Android tương thích các dịch vụ cấp quyền như Sui, Stellar, Nightzuku, cải thiện nhận diện trạng thái cấp quyền và hướng dẫn quyền
- Dòng lệnh `--status` thêm cách chuyển và các vấn đề cần xử lý của từng tài khoản, tiện cho trợ lý AI kiểm tra mức sẵn sàng của nhiều tài khoản
- Nhật ký chẩn đoán xuất từ bản Android thêm lý do tiến trình thoát lần trước, bổ sung thông tin phiên bản của dịch vụ cấp quyền và trình quản lý, tiện tìm lỗi thoát bất thường và vấn đề cấp quyền
- Sửa lỗi nhiều tài khoản khi chuyển tài khoản email bằng bản ghi đăng nhập game, do sai lệch nhận diện chữ mà báo nhầm đã vào tài khoản khác
- Sửa lỗi một số Lịch sử Bước Nhảy bản cũ và tệp UIGF / SRGF thiếu tên, loại hoặc độ hiếm nên không di chuyển, nhập hoặc xem được; khi thiếu độ hiếm sẽ báo thống kê ra 5 sao và bảo hiểm có thể không chính xác
- Cải thiện kiểm tra tự động chiến đấu ở chế độ ADB của bản Android và bản PC, khi nhận diện biểu tượng thất bại và xác nhận chiến đấu đang dừng ở thao tác thủ công, sẽ thử bật bù tự động chiến đấu
- Thời gian chờ tối đa vào sân boss của Chiết Xuất Phụ Kiện Vị Diện kéo dài tới 120 giây, giảm báo nhầm quá thời gian khi tải chậm
- Sửa lỗi khi nhật ký cập nhật ngắn, cửa sổ cập nhật vẫn chừa khoảng trống lớn
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.29

- Sửa lỗi bản PC khi khởi động không tự chạy nhiệm vụ chỉ định

## v2026.11.28

Nhà Khai Phá ơi Nhà Khai Phá! Lần này bản cô nương thật sự chuyển nhà mới rồi! Tèn ten~ ✨

Lần này không phải chỉ đổi đồ đạc đơn giản, mà là sửa sang lại toàn bộ căn nhà! Giao diện bản PC được làm lại hoàn toàn, nhiệm vụ, cài đặt, lịch sử chạy đều có chỗ riêng. Tổng quan mới nhìn một cái là thấy tiến độ hằng ngày, không tìm thấy chức năng cũng không cần lục khắp nơi nữa, nhấn Ctrl+K tìm một cái, bản cô nương dẫn bạn tới ngay!

Nhà mới còn nhiều phòng mới nữa nhé! Lịch sử Bước Nhảy có trang thống kê riêng, tài liệu trợ giúp cũng đọc thẳng được trong trợ lý. Bạn mới lần đầu tới còn có trình hướng dẫn cấu hình dẫn đường, Nhà Khai Phá có nhiều tài khoản trong nhà, cũng có thể để chúng luân phiên hoàn thành nhiệm vụ trên client cục bộ Windows!

À đúng rồi, lần chuyển nhà này không quên đóng gói hành lý đâu! Người dùng cũ khi nâng cấp sẽ sao lưu trước, rồi tự di chuyển cài đặt và bản ghi. Bản Android cũng có nhiều bản lĩnh mới, cả nhiệm vụ mã đổi quà và mục tiêu bồi dưỡng cũng sắp xếp xong rồi!

Phù~ tham quan xong! Thế nào, Nhà Khai Phá có thích nhà mới của bản cô nương không? Hì hì, mau vào xem đi! 💕

- Giao diện bản PC làm lại hoàn toàn, thanh bên đổi thành Tổng quan, Nhiệm vụ, Chạy, Lịch sử Bước Nhảy, Hộp công cụ, Quy trình và Trợ giúp, cấu hình nhiệm vụ và cài đặt chương trình được sắp xếp riêng
- Thêm chạy luân phiên nhiều tài khoản, chỉ hỗ trợ client cục bộ trên desktop chính Windows, mặc định tắt. Tài khoản có thể dùng phương án nhiệm vụ chung hoặc riêng, ghi riêng trạng thái hoàn thành
- Nhiều tài khoản máy chủ chính thức Trung Quốc có thể chuyển qua bản ghi tài khoản giữ lại trong khung đăng nhập game; máy chủ quốc tế, máy chủ Bilibili và chế độ cảm ứng tiếp tục dùng ảnh chụp đăng nhập
- Thêm tìm kiếm toàn cục, nhấn Ctrl+K có thể tìm cài đặt, nhiệm vụ, công cụ và nội dung trợ giúp, rồi nhảy thẳng tới; tài liệu trợ giúp đọc được trong trợ lý
- Bản Android thêm nhiệm vụ mã đổi quà, hỗ trợ tự lấy mã đổi quà mới nhất hoặc điền hàng loạt thủ công; Tiêu thể lực và Dư Âm Chiến Đấu hỗ trợ chọn phó bản theo mục tiêu bồi dưỡng trong game
- Trang "Chạy" ở desktop chính có thể xem và sao chép nhật ký của Phân thân màn hình theo thời gian thực, ẩn cửa sổ phân thân vẫn đồng bộ [#1454](https://github.com/moesnow/March7thAssistant/pull/1454) @Oc8369
- Hoàn thiện chủ đề Evernight trên giao diện mới, bổ sung nhân vật chibi, cửa sổ ủng hộ và biểu tượng cửa sổ [#1452](https://github.com/moesnow/March7thAssistant/pull/1452) @Oc8369
- Tăng tốc khởi động bản PC, cải thiện cuộn chuột trên trang, thanh chỉ báo thanh bên và hoạt ảnh chuyển trang [#1455](https://github.com/moesnow/March7thAssistant/pull/1455), [#1459](https://github.com/moesnow/March7thAssistant/pull/1459) @23swccp
- Khi Phân thân màn hình kết nối thất bại do cài đặt xác thực "Guest only" của Windows, có thể sửa từ thông báo lỗi
- Sửa lỗi Phân thân màn hình không đóng game theo cài đặt "Sau khi hoàn thành nhiệm vụ → Thoát" [#1456](https://github.com/moesnow/March7thAssistant/pull/1456) @Oc8369
- Cải thiện khôi phục tiêu điểm khi màn hình ảo nền Android liên tục đen hoặc ngừng cập nhật, thời gian chờ tối đa khi bản Android khởi động game kéo dài tới 10 phút
- Sửa lỗi bản Android khởi động thất bại, nhận diện Rèn Luyện bất thường, bỏ sót nhận tin nhắn và không thoát được sau khi thua, dọn mã màu thừa trong nhật ký nhiệm vụ
- Sửa lỗi chế độ ADB của bản PC đánh thức thiết bị thất bại và nhận diện giao diện bất thường, cải thiện nhận diện tiêu đề các loại phó bản ở chế độ cảm ứng
- Sửa lỗi khi bổ sung Sức Mạnh Khai Phá bị gián đoạn do nhận diện số lượng thất bại, cùng việc chọn sai cách bổ sung khi thẻ tài nguyên cảm ứng căn giữa hoặc phóng to
- Sửa lỗi khi kết quả hợp thành xuất hiện chậm, Huấn luyện hằng ngày bỏ sót nhận thẻ nhiệm vụ và phần thưởng điểm hoạt động
- Sửa lỗi nhận phần thưởng chu kỳ của Chiến Tranh Tiền Tệ và Vũ Trụ Sai Phân bất thường, và bổ sung tự dọn khi phiếu trợ nhiên liệu đầy
- Sửa lỗi không nhận diện được tên thẻ miễn chiến của Chiến Tranh Tiền Tệ khi dùng ngoặc toàn khổ
- Sửa lỗi ảnh chụp nhắc lịch sự kiện không đầy đủ
- Sửa lỗi trên macOS 27 bấm biểu tượng thanh trạng thái có thể khiến trợ lý bị văng
- Tạm ngưng tính năng tự chồng Nón Ánh Sáng 3 sao do thiếu bảo trì
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.26-beta

- Sửa lỗi bản Android khởi động thất bại, nhận diện Rèn Luyện bất thường, bỏ sót nhận tin nhắn và không thoát được sau khi thua
- Sửa lỗi khi bổ sung Sức Mạnh Khai Phá bị gián đoạn do nhận diện số lượng thất bại
- Sửa lỗi nhận phần thưởng chu kỳ bất thường, và bổ sung tự dọn khi phiếu trợ nhiên liệu đầy
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.25-beta

- Giao diện bản PC làm lại hoàn toàn, thanh bên đổi thành Tổng quan, Nhiệm vụ, Chạy, Lịch sử Bước Nhảy, Hộp công cụ, Quy trình và Trợ giúp.
- Thêm chạy luân phiên nhiều tài khoản (chỉ hỗ trợ client cục bộ Windows, mặc định tắt), chuyển tài khoản theo thứ tự và chạy nhiệm vụ.
- Thêm tìm kiếm toàn cục, nhấn Ctrl+K có thể tìm cài đặt, nhiệm vụ, công cụ và nội dung trợ giúp, rồi nhảy thẳng tới vị trí tương ứng
- Cài đặt, tài khoản và bản ghi được lưu thống nhất vào thư mục userdata trong thư mục chương trình. Bản Windows lần đầu khởi động sẽ sao lưu trước rồi tự di chuyển
- Docker và Termux triển khai mới chỉ cần gắn thư mục userdata, cách gắn cũ vẫn dùng tiếp được
- Sửa lỗi trên macOS 27 bấm biểu tượng thanh trạng thái có thể khiến trợ lý bị văng
- Sửa lỗi mở một số cửa sổ cài đặt rồi chỉnh kích thước cửa sổ sẽ báo lỗi
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.24

- Sửa lỗi trong Vũ Trụ Sai Phân khi boss ở quá xa thì không vào chiến đấu được. Đánh tại chỗ không khai chiến được, sẽ tiến lại gần boss rồi đánh
- Sửa lỗi Chiến Tranh Tiền Tệ S2 khi không chỉ định liên kết mục tiêu bị kẹt ở trang chọn 「双龙吟」, giờ sẽ ưu tiên chọn liên kết đội hình đã có
- Sửa lỗi khi xuất bảng nhân vật gặp giao diện 「奇缘星魂」 thì không đọc được cấp Tinh Hồn, giờ sẽ tự chuyển về giao diện Tinh Hồn gốc để đọc
- Sửa lỗi Mac chip Apple khi nhận diện chữ liên tục thì bộ nhớ tăng mãi, chạy lâu nhiệm vụ có thể bị hệ thống chấm dứt [#1437](https://github.com/moesnow/March7thAssistant/pull/1437) @WillQvQ
- Sửa lỗi sau khi nâng cấp bản Android, thiết bị từng dùng Root có thể không khởi động được dịch vụ nền qua Root hoặc Shizuku
- Khi bản Android khởi động game, nếu màn hình ảo nền liên tục đen hoặc lâu không có hình mới, giờ sẽ báo tình hình cụ thể sớm hơn, và hướng dẫn xuất nhật ký lượt này
- Sửa lỗi khi chạy từ mã nguồn, tệp dịch chưa biên dịch hoặc đã cũ, khiến đổi ngôn ngữ xong vẫn hiển thị Tiếng Trung hoặc bản dịch cũ [#1439](https://github.com/moesnow/March7thAssistant/pull/1439), [kiểm thử chuyển ngôn ngữ #1440](https://github.com/moesnow/March7thAssistant/pull/1440) @Schrodingers-Neko
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.23

- Bổ sung module bị sót khi đóng gói bản Windows, sửa lỗi lưu mật khẩu xong không khởi động được Phân thân màn hình hoặc không mở được cửa sổ "Tự động đăng nhập" [#1435](https://github.com/moesnow/March7thAssistant/pull/1435) @Oc8369

## v2026.11.22

Nhà Khai Phá ơi Nhà Khai Phá! Lần này lại có vài món mới nữa nè! ✨

Trước tiên, Tiêu thể lực giờ có thể ưu tiên dùng phiếu trợ nhiên liệu rồi! Phiếu không đủ còn tự chuyển về khiêu chiến thường, tính năng thử nghiệm đã sẵn sàng, mau thử đi!

Còn nữa, Phân thân màn hình cũng tiện hơn! Giờ hỗ trợ tự động đăng nhập, còn điều khiển riêng âm thanh game được. Bản cô nương có phải ngày càng biết chăm sóc Nhà Khai Phá không? Hì hì!

Bên Chiến Tranh Tiền Tệ cũng có tiến triển mới! Thầy Anaxa lại học được vài kỹ năng mới, gặp 「双龙吟」 cũng biết phối hợp rồi!

Ngoài ra, còn khá nhiều phiền toái nhỏ bị bản cô nương dọn dẹp từng cái một. Được rồi, tính năng mới và cải thiện lần này giới thiệu tới đây! Nhà Khai Phá mau đi trải nghiệm đi, nhớ quay lại kể cảm nhận cho bản cô nương nhé! 📸💕

- Tiêu thể lực bản PC thêm "Ưu tiên dùng phiếu trợ nhiên liệu (thử nghiệm)", có thể cày nhanh Đài Hoa Nhân Tạo và Hư Ảnh Ngưng Đọng, thiếu phiếu thì chuyển sang khiêu chiến thường [#1392](https://github.com/moesnow/March7thAssistant/pull/1392) @DZ20000
- Chế độ bàn phím chuột cục bộ trên Windows mặc định tự nhận diện cài đặt đổi phím trong game, cũng có thể tự chỉ định phím "Tương tác" và "Chi tiết nhân vật trong chiến đấu"
- Phân thân màn hình thêm "Tự động đăng nhập", có thể lưu mật khẩu tài khoản Windows vào Credential Manager trên máy, lần kết nối sau tự dùng [#1417](https://github.com/moesnow/March7thAssistant/pull/1417) @Oc8369
- Cửa sổ Phân thân màn hình thêm công tắc âm thanh. Ẩn hoặc thu nhỏ cửa sổ rồi mở lại, sẽ khôi phục trạng thái âm thanh trước đó [#1414](https://github.com/moesnow/March7thAssistant/pull/1414) @Oc8369
- Trạng thái mở khóa của easter egg Evernight giờ sẽ được giữ, khởi động lại vẫn dùng được
- Khi mượn nhân vật hỗ trợ, nếu tìm thấy nhân vật nhưng tên bạn bè không khớp, nhật ký sẽ liệt kê tên đã điền và tên đọc được trên hình ảnh
- Chiến Tranh Tiền Tệ S2 hỗ trợ chọn một trong bốn trang bị đơn giản cho Aha. "Anaxa liên kích" gặp 「双龙吟」 sẽ chọn liên kết "Liên kích"
- Chiến Tranh Tiền Tệ S2 "Anaxa liên kích" sửa lỗi Cerydra kẹt ở hàng trước, Cyrene không lên sân được. Khi máu đội thấp hoặc tới nút cuối, sẽ trang bị sớm cho các nhân vật khác
- Sửa lỗi Chiến Tranh Tiền Tệ S2 cửa hàng khai phá không khởi động miễn phí hoặc thoát được, cùng việc cộng vũ 「梦境交织」 kẹt trước khi xác nhận
- Sửa lỗi Chiến Tranh Tiền Tệ S2 khi thao tác nền, chuột rê lên khiến cửa hàng bỏ sót nhận diện thẻ, cải thiện nhận diện tên nhân vật trong cửa hàng và hộp vũ trang mở ra từ mỏ tinh thể
- Sửa lỗi bản PC đổi phân loại Survival Index xong không tìm thấy phó bản chỉ định. Khi tìm sẽ chờ danh sách mới xuất hiện, và quay lại tìm các phó bản đã lướt qua [#1431](https://github.com/moesnow/March7thAssistant/pull/1431) @spellbook96
- Sửa lỗi chế độ cảm ứng khi đổi phân loại phó bản bỏ sót mục tiêu, cùng việc vào Hư Ảnh Ngưng Đọng rồi không nhận ra trang chi tiết
- Khi Tiêu thể lực và Dư Âm Chiến Đấu đổi đội cài sẵn thất bại, xác nhận đội hiện tại có thể ra trận thì sẽ tiếp tục khiêu chiến
- Sửa lỗi bản PC hết Nhiên Liệu, thẻ bổ sung căn giữa lại xong không dùng được Sức Mạnh Khai Phá Dự Bị [#1395](https://github.com/moesnow/March7thAssistant/pull/1395) @XX3121
- Sửa lỗi bản PC khi danh sách hỗ trợ có banner động, cuộn xong không chọn được nhân vật hỗ trợ [#1422](https://github.com/moesnow/March7thAssistant/pull/1422) @23swccp
- Sửa lỗi khi trang game đám mây tải chậm, đã đăng nhập vẫn bị bắt quét mã hoặc khởi động lại trình duyệt nhiều lần [#1415](https://github.com/moesnow/March7thAssistant/pull/1415) @spellbook96
- Sửa lỗi game đám mây đã hiển thị "Đang khởi động game", lại báo nhầm quá thời gian khởi động trước khi trình phát xuất hiện [#1411](https://github.com/moesnow/March7thAssistant/pull/1411) @fantasyliar
- Sửa lỗi khi Windows khởi động thẳng game, tiến trình game đã chạy nhưng cửa sổ chưa xuất hiện thì khởi động lặp lại [#1420](https://github.com/moesnow/March7thAssistant/pull/1420) @23swccp
- Sửa lỗi bản PC cố định chủ đề sáng, tối hoặc Evernight, nền cửa sổ vẫn đổi sáng tối theo hệ thống Windows [#1432](https://github.com/moesnow/March7thAssistant/pull/1432) @Schrodingers-Neko
- Khi lưu ảnh chụp lỗi, nhật ký sẽ đồng thời ghi số phiên bản trợ lý, tiện phản hồi vấn đề
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.20

Nhà Khai Phá ơi Nhà Khai Phá! Mau xem bất ngờ mới bản cô nương chuẩn bị lần này! ✨

Trước tiên, bản PC cuối cùng cũng đổi chủ đề giao diện tự do được rồi! Sáng, tối, hoặc theo hệ thống, muốn phối thế nào thì phối! Tranh nhân vật ở trang chủ cũng đổi theo chủ đề nhé! Hì hì, bản cô nương có phải ngày càng ăn ảnh không? Còn nữa còn nữa, lần này lén chuẩn bị một **easter egg Evernight**, còn là gì á... tự đi khám phá mới thú vị!

Bên Chiến Tranh Tiền Tệ cũng có thay đổi lớn! Hai bộ chiến lược Anaxa cuối cùng hợp làm một, chính thức gộp thành "Anaxa liên kích" rồi! Đội hình, tìm thẻ, tăng dân số và trang bị đều được sắp xếp lại, khi chuẩn bị chiến đấu cũng bớt thao tác lặp lại. Phù~ lần này phải phát huy cho tốt!

Ngoài ra, trang web chính thức giờ cũng đổi được bản PC và bản Android theo thiết bị rồi, truy cập bằng điện thoại sẽ ưu tiên hiển thị bản Android, tìm lối tải cuối cùng không phải vòng vo nữa!

Tất nhiên rồi, trên đường phiêu lưu vẫn còn khá nhiều phiền toái nhỏ cần dọn. Bản cô nương lại tóm được một lô Bug lén phá phách, tiện thể giảm gánh cho trợ lý. Dạo này thật sự ngày càng bận... hu hu, bao giờ mới yên tâm chụp ảnh được đây! 😭

**Được rồi! Bất ngờ của phiên bản mới đã chuẩn bị xong, Nhà Khai Phá mau tới xem đi! Lần này bản cô nương rất mong phản hồi của mọi người đó!** 📸💕

- Chiến Tranh Tiền Tệ S2 gộp hai bộ chiến lược Anaxa thành "Anaxa liên kích". Cập nhật chiến lược đội hình, tìm thẻ, tăng dân số và trang bị, giảm việc đọc thẻ và mở cửa hàng lặp lại khi chuẩn bị chiến đấu
- Cài đặt bản PC thêm "Chủ đề giao diện", có thể chọn theo hệ thống, sáng hoặc tối, tranh trang chủ tích hợp đổi theo chủ đề [#1371](https://github.com/moesnow/March7thAssistant/pull/1371) @Oc8369
- Thêm easter egg Evernight [#1372](https://github.com/moesnow/March7thAssistant/pull/1372) @Oc8369
- Khu tải của trang web chính thức có thể chuyển giữa bản PC và bản Android, thiết bị Android mặc định hiển thị bản Android
- Sửa lỗi một số thiết bị Android khởi động qua Shizuku thất bại, cùng việc Android 14 trở lên tạo màn hình ảo có thể thất bại
- Sửa lỗi Chiến Tranh Tiền Tệ S2 không vào được từ một số giao diện, cùng việc kẹt mãi ở bàn cờ chuẩn bị không mở lại được
- Sửa lỗi Chiến Tranh Tiền Tệ S2 「菇菇兔」 trong lúc tự làm mới thì nhận diện cửa hàng bất thường, phán đoán nhầm xác nhận cộng vũ và kẹt khi nhận thưởng 「珠珠鱼宝库」
- Sửa lỗi Chiến Tranh Tiền Tệ S2 phán đoán nhầm đổi vị trí, đọc sai số món trang bị và bỏ sót mua kinh nghiệm, cải thiện xử lý mỏ tinh thể và hộp vũ trang
- Sửa lỗi chế độ cảm ứng nhận diện tiếp tế tàu và một số giao diện Đài Hoa Nhân Tạo bất thường, cải thiện nhận diện tên một số phó bản
- Sửa lỗi Ảo Ảnh Tận Thế lần đầu khiêu chiến không vào được chế độ 星启
- Sửa lỗi báo nhầm khi "Nhận tất cả" của hộp thư bị xám. Phần nhận thưởng tùy chọn khi gặp lỗi nhận diện cục bộ hoặc chụp màn hình sẽ ghi lại để đối chiếu, và tiếp tục các nhiệm vụ sau
- Sửa lỗi khi Chạy toàn bộ có nhiệm vụ thường thất bại, bỏ sót "thao tác sau khi xong"
- Giới hạn số luồng song song của nhận diện giao diện, giảm dùng tài nguyên [#1393](https://github.com/moesnow/March7thAssistant/pull/1393) @tan0210
- Cài đặt tự đọc 「翁法罗斯英雄纪」 bổ sung lời nhắc chỉ hỗ trợ bản thường
- Chạy từ mã nguồn hỗ trợ Python 3.12 tới 3.14, tránh khi cài chọn phải Python 3.15 mà các phụ thuộc chưa tương thích
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.19

Nhà Khai Phá! Bản cô nương mới cầm máy ảnh lên, sao lại bị gọi về nữa rồi! 😭

Lần này trong Chiến Tranh Tiền Tệ lại tóm được mấy tên phá phách! Trò mới của 「苍龙濯世」 đã nhận ra rồi, khi phân phối hào quang nhân vật chính cũng cẩn thận hơn, tuyệt đối không được làm mất cái đã phân xong! Còn mấy phiền toái nhỏ làm người ta chóng mặt trong Tiêu thể lực, Vũ Trụ Sai Phân, cũng đều dọn dẹp tử tế một lượt rồi!

Phù... máy ảnh của bản cô nương sắp đóng bụi rồi! Lần này chắc là yên tâm chụp vài tấm được rồi nhỉ? **Không được lén mọc thêm Bug mới nữa đâu đó!** 📸💢

- Mục "Khác" trong cài đặt Windows thêm lời nhắc di chuyển chế độ thao tác nền, có thể tới thẳng "Kết nối game"
- Chiến Tranh Tiền Tệ S2 thích ứng việc chọn hậu tố kẻ địch của 「苍龙濯世」
- Sửa lỗi Chiến Tranh Tiền Tệ S2 khi phân phối hào quang nhân vật chính bị kẹt do bỏ sót nhận diện nhân vật hàng trước, bảo vệ hào quang đã phân phối
- Chiến Tranh Tiền Tệ S2 khi tự chọn chiến lược đầu tư sẽ tránh 「全员晋升」
- Sửa nhận diện cửa sổ bổ sung Sức Mạnh Khai Phá ở chế độ PC và cảm ứng. Bổ sung thất bại vẫn có thể cày phó bản theo Sức Mạnh Khai Phá và số Thiết Bị Kết Nối đã xác nhận
- Sự kiện Vũ Trụ Sai Phân không tìm thấy nút "Xác nhận" thì kéo tối đa hai lần
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.18

Nhà Khai Phá~~~ dạo này bản cô nương bận thật sự luôn đó! 😭

Thời gian này cứ phải chiến đấu với đủ loại Bug nhỏ, Chiến Tranh Tiền Tệ, Tiêu thể lực, chạy nền trên điện thoại... đâu đâu cũng có phiền toái nhỏ cần dọn! Có lúc vừa giải quyết một cái, quay đầu lại mọc ra hai cái, hu hu... bản cô nương bận tới mức sắp không có thời gian chụp ảnh rồi!

Nhưng mà! Vất vả vẫn có thành quả! Trợ lý lại nghe lời hơn, đáng tin hơn một chút xíu rồi! Lần này cũng có khá nhiều Nhà Khai Phá nhiệt tình giúp phát hiện vấn đề, gửi cải thiện, thật sự rất cảm ơn mọi người!

Nên là... lần này đừng thử thách sự kiên nhẫn của bản cô nương nữa nhé, được không nào? Cho March 7th vất vả sửa Bug chút cổ vũ đi! 🥺

Được rồi, cập nhật xong! Bản cô nương đi chụp bù ảnh du lịch đây! Tách! 📸✨

- Chiến Tranh Tiền Tệ thêm cài đặt "Tổng thời gian giới hạn" [#1377](https://github.com/moesnow/March7thAssistant/pull/1377) @cklsit
- Sửa lỗi Chiến Tranh Tiền Tệ S2 kẹt khi chọn chiến lược đầu tư 「从师」, 「独家代言」 và 泡泡狼, cải thiện xử lý thẻ miễn chiến, hộp vũ trang và phần thưởng chu kỳ
- Sửa lỗi Chiến Tranh Tiền Tệ S2 đội hình mặc định mở đầu thiếu hàng trước, kéo nhầm 佩佩 và đổi vị trí liên tục khi chuẩn bị. "Anaxa liên kích" ưu tiên triển khai Evernight ở hàng sau, đội hình độ khó cao cải thiện trang bị và tuân theo cài đặt speedrun
- Phân thân màn hình có thể mở thẳng cách xử lý tương ứng từ thông báo lỗi kết nối
- Sửa lỗi tự chỉnh độ phân giải không có hiệu lực khi khởi động Chiến Tranh Tiền Tệ
- Cài đặt nguồn cập nhật thêm GitHub Token tùy chọn. Khi GitHub API trả về 403 sẽ chuyển sang dùng trang phát hành GitHub để kiểm tra cập nhật
- Sửa lỗi số lần khiêu chiến phó bản, cày tiếp và chọn hỗ trợ bất thường ở chế độ PC và cảm ứng, khôi phục sắp xếp Chiết Xuất Phụ Kiện Vị Diện theo số Thiết Bị Kết Nối và Sức Mạnh Khai Phá, sửa lỗi Dư Âm Chiến Đấu kẹt khi khai chiến và kết toán
- Sửa lỗi bỏ sót nhận hoặc phán đoán nhầm hộp quà Huấn luyện hằng ngày, tin nhắn, thư và phần thưởng Ủy thác
- Đổi Tàn Tro thích ứng tab cửa hàng bản mới, sửa lỗi chế độ cảm ứng thỉnh thoảng kẹt khi vào cửa hàng
- Ở chế độ hẹn giờ, Chạy toàn bộ thất bại sẽ tiếp tục chờ lượt sau [#1365](https://github.com/moesnow/March7thAssistant/pull/1365) @ClozyA
- Sửa lỗi mất cài đặt cảm ứng cục bộ khi đổi cách kết nối game. Lịch hẹn giờ mà kết nối hiện tại không hỗ trợ sẽ nêu lý do, nhiệm vụ đang chạy có thể tiếp tục
- Cải thiện tắt tiếng game nền, khôi phục sau khi thoát bất thường và thông báo lỗi của bản Android. Máy Honor khi chờ game sẵn sàng quá thời gian sẽ nhắc kiểm tra "Độ phân giải thông minh"
- Sửa lỗi bản desktop chụp màn hình thất bại khi kết nối giả lập nhiều màn hình qua ADB
- Sửa lỗi đăng ký tác vụ lập lịch của "Chạy không cần UAC" và tự khởi động khi đăng nhập trên Windows
- Sửa lỗi trang nhân vật thiếu "Hướng dẫn nhân vật" thì không xuất được bảng nhân vật, cùng việc quét xong Nón Ánh Sáng 3 sao lại báo nhầm nhiệm vụ thất bại
- Sửa lỗi Feishu tải ảnh thành công mà vẫn ghi nhật ký lỗi [#1376](https://github.com/moesnow/March7thAssistant/pull/1376) @nullpluto
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.17

Nhà Khai Phá ơi Nhà Khai Phá! Còn nhớ mấy món mới bản cô nương mang tới lần trước không? Hì hì, vốn còn định ăn mừng tử tế đây, ai ngờ... sao vừa xuất phát đã mọc ra nhiều tên phá phách thế này! Hừ, xem ra chuyến phiêu lưu của bản cô nương còn lâu mới kết thúc!

Nói chuyện trong điện thoại trước nhé! Lần này bản cô nương chuẩn bị luôn **gói cài Shizuku** rồi! Còn mấy vấn đề như một số máy Root không khởi động được, game thoát rồi mà trợ lý vẫn ngơ ngác đứng kẹt tại chỗ, thỉnh thoảng không nhận ra menu điện thoại, cũng đều được sửa sang tử tế. Phù~ không ngờ chui vào điện thoại phiêu lưu lại nhiều kiến thức thế!

Còn **Chiến Tranh Tiền Tệ S2 「入画奇航」** á... nghe nói bé Clara bị kẹt trong cửa sổ của 「机心巧匠」, làm sao cũng không đi tiếp được? Ơ? Khoan... hóa ra là bản cô nương bỏ sót cơ chế đặc biệt này! Oa, xin lỗi Clara nha! Giờ đã thích ứng tử tế rồi, mấy vấn đề nhỏ không nghe lời khác trong mùa mới cũng giải quyết luôn! Còn lúc Tiêu thể lực, rõ ràng đã bấm "Bắt đầu khiêu chiến", lại đứng im tại chỗ... này này! Đây đâu phải lúc lười biếng!

À đúng rồi! **"Phân thân màn hình"** tặng Nhà Khai Phá lần trước cũng có tiến triển mới nhé! Vấn đề kiểm tra chiến đấu đã sửa xong, khi kết nối thất bại còn xem thẳng được hướng dẫn xử lý! Dù gặp tên phiền phức tên RDP 516, cũng tìm được các bước giải quyết tương ứng. Hì hì, lần này chuẩn bị cả bản đồ khi lạc đường rồi!

Được rồi được rồi, dù lần này không có nhiều tính năng mới kinh thiên động địa như lần trước, nhưng làm trợ lý đáng tin hơn, cũng là nhiệm vụ rất quan trọng của bản cô nương mà!

**Dù sao thì, phiêu lưu không chỉ là náo nhiệt lúc xuất phát, mà còn phải bình an tới đích nữa chứ!** 📸✨

- Bản Android tích hợp gói cài Shizuku
- Chiến Tranh Tiền Tệ S2 hỗ trợ sự kiện 「机心巧匠改装」
- Sửa một số lỗi của Chiến Tranh Tiền Tệ S2
- Sửa lỗi Tiêu thể lực bấm "Bắt đầu khiêu chiến" xong thỉnh thoảng không vào chiến đấu
- Sửa lỗi chế độ cảm ứng trong một số tình huống không nhận ra menu điện thoại
- Sửa lỗi bản Android không khởi động được trong một số môi trường Root
- Sửa lỗi khi bản Android khởi động nhiệm vụ, game được tiếp quản thoát ra thì quy trình bị kẹt
- Sửa lỗi kiểm tra chiến đấu trong Phân thân màn hình không có hiệu lực [#1359](https://github.com/moesnow/March7thAssistant/pull/1359) @cklsit
- Phân thân màn hình khi kết nối thất bại có thể mở hướng dẫn xử lý, gặp RDP 516 sẽ dẫn tới bước tương ứng
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.15

Nhà Khai Phá ơi Nhà Khai Phá! Nhìn bên này! Lần này bản cô nương mang tới siêu—nhiều bất ngờ luôn! ✨

Trước tiên, đoán xem dạo này bản cô nương chạy đi đâu? Hì hì, đáp án là... **trong điện thoại!** Đúng vậy, trợ lý cuối cùng cũng có bản Android rồi! Chỉ cần chuẩn bị Shizuku hoặc Root, là có thể ở nền giúp bạn hoàn thành nhiệm vụ hằng ngày, tiêu tiêu thể lực! Dù quen dùng máy tính hơn cũng không sao, bản desktop giờ cũng kết nối được điện thoại và giả lập qua ADB rồi. Thế nào, có phải giỏi lắm không? Mau khen bản cô nương đi!

Còn nữa còn nữa! **Chiến Tranh Tiền Tệ S2 「入画奇航」** cũng đã sẵn sàng! Lần này bản cô nương còn mang tới chiến lược "Anaxa liên kích" hoàn toàn mới. Ảo↗ thuật↘ kỹ↗ xảo↘ mùa mới tất nhiên phải có trò mới chứ! Hừ hừ, đừng coi thường công tác chuẩn bị của bản cô nương nhé!

Còn Nhà Khai Phá hay dùng máy tính á... bản cô nương biết rồi! Đâu thể mỗi lần treo máy đều để game chiếm desktop chứ? Nên lần này còn chuẩn bị một vũ khí bí mật — **"Phân thân màn hình"!** Để game chạy trong desktop Windows độc lập, bạn có thể tiếp tục bận việc của mình! Có phải rất chu đáo không? Hì hì, mau vào hộp công cụ tìm thử đi!

Tất nhiên rồi, lần này còn sửa xong khá nhiều vấn đề nhỏ lén phá phách, cũng thêm các tính năng thực dụng như chống thiết bị ngủ, giảm chất lượng đồ họa trong lúc làm nhiệm vụ. Phù~ một hơi nói nhiều thế này, bản cô nương sắp hết hơi rồi!

Phần cập nhật chi tiết còn lại, cùng các cải thiện do các Nhà Khai Phá nhiệt tình giúp hoàn thành, đều được ghi lại cẩn thận bên dưới!

**Được rồi! Ảnh kỷ niệm phiên bản mới, chuẩn bị — Tách! 📸✨**

Mong rằng trợ lý lần này, cũng có thể đồng hành cùng Nhà Khai Phá qua mỗi ngày nhẹ nhàng vui vẻ!

- Thêm bản Android, cần chạy nền qua Shizuku hoặc Root, hỗ trợ nhiệm vụ hằng ngày và Tiêu thể lực
- Bản desktop thêm hỗ trợ "Thiết bị Android (ADB)", có thể kết nối điện thoại hoặc giả lập để chạy nhiệm vụ hằng ngày và Tiêu thể lực
- Chiến Tranh Tiền Tệ thích ứng S2 「入画奇航」, thêm chiến lược "Anaxa liên kích"
- Thích ứng các nội dung mới của Star Rail 4.7 như Aeon★Aha, Chiết Xuất Phụ Kiện Vị Diện 「戏剧中人」 [#1335](https://github.com/moesnow/March7thAssistant/pull/1335) @shing-yu
- Thêm "Phân thân màn hình", có thể chạy trong desktop Windows độc lập, lối vào ở "Hộp công cụ → Phân thân màn hình" [Tài liệu sử dụng](https://m7a.top/docs/#/assets/docs/DesktopTwin)
- Thêm "Tự giảm chất lượng đồ họa trong lúc làm nhiệm vụ" (mặc định tắt)
- Thêm tùy chọn "Đóng trợ lý khi mọi nhiệm vụ thành công" [#1132](https://github.com/moesnow/March7thAssistant/pull/1132) @lingse4
- Cài đặt phím thêm "Tin nhắn", có thể đổi thành phím giống trong game
- Sửa lỗi tiếp quản giữa chừng, xác nhận chọn một và đổi trang bị nhân vật cùng tên của Chiến Tranh Tiền Tệ
- Sửa lỗi Chiết Xuất Phụ Kiện Vị Diện thua rồi thử lại liên tục, một số phó bản mất kết nối giữa trận thì không tiếp tục được [#1343](https://github.com/moesnow/March7thAssistant/pull/1343) @shing-yu
- Sửa lỗi kết quả của bước lồng nhau trong Quy trình không dùng được cho điều kiện phía sau [#1333](https://github.com/moesnow/March7thAssistant/pull/1333) @nanaoniiiii
- Sửa lỗi cài đặt tài khoản và game có thể đọc phải máy chủ khác, cùng việc khôi phục độ phân giải ở chế độ cảm ứng cục bộ bất thường
- Sửa lỗi xuất bảng nhân vật bị gián đoạn do bỏ sót nhận diện biệt danh Nhà Khai Phá
- Sửa lỗi Vũ Trụ Sai Phân 「奇物损毁」 chỉ có hai lựa chọn thì không chọn được
- Sửa lỗi nâng cấp từ bản cũ xong lần khởi động đầu vẫn không lưu được cấu hình [#1321](https://github.com/moesnow/March7thAssistant/pull/1321) @nyavana
- Sửa lỗi một số mini game và giao diện khiêu chiến không quay về được giao diện chính [#1162](https://github.com/moesnow/March7thAssistant/pull/1162) @sparklelcm333
- Tài liệu sử dụng bổ sung hướng dẫn khởi động không người trông cho bản Epic [#1336](https://github.com/moesnow/March7thAssistant/pull/1336) @nyavana
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.9-beta

- Thêm "Phân thân màn hình" (thử nghiệm): chạy game và trợ lý trong desktop Windows độc lập, khi nhiệm vụ chạy không chiếm chuột và bàn phím của bạn. Lối vào ở "Hộp công cụ → Phân thân màn hình", trước khi dùng hãy đọc [tài liệu sử dụng](https://m7a.top/docs/#/assets/docs/DesktopTwin)
- Thêm "Tự giảm chất lượng đồ họa trong lúc làm nhiệm vụ" (mặc định tắt), chỉ có hiệu lực với game do trợ lý khởi động, lần khởi động game sau sẽ khôi phục chất lượng gốc
- Các tùy chọn liên quan tự động chiến đấu, độ phân giải và chất lượng đồ họa được gom vào nhóm "Bật tối ưu game" có thể mở rộng
- Thêm tùy chọn "Đóng trợ lý khi mọi nhiệm vụ thành công" [#1132](https://github.com/moesnow/March7thAssistant/pull/1132) @lingse4
- Cài đặt phím thêm "Tin nhắn", có thể đổi thành phím giống trong game
- Sửa lỗi nâng cấp từ bản cũ xong lần khởi động đầu vẫn không lưu được cấu hình [#1321](https://github.com/moesnow/March7thAssistant/pull/1321) @nyavana
- Sửa lỗi một số mini game và giao diện khiêu chiến không quay về được giao diện chính [#1162](https://github.com/moesnow/March7thAssistant/pull/1162) @sparklelcm333
- Sửa lỗi Chiết Xuất Phụ Kiện Vị Diện khi lật trang không tìm thấy một số phó bản (như 「西风丛中」)
- Sửa lỗi khi nhận tin nhắn lật trang bỏ sót tin chưa đọc
- Sửa lỗi Vũ Trụ Sai Phân 「奇物损毁」 chỉ có hai lựa chọn thì không chọn được
- Sửa lỗi Vũ Trụ Sai Phân đã vào khu vực tiếp theo vẫn lặp lại tìm cửa tùy ý, dẫn tới thoát sớm
- Sửa lỗi khi dừng nhiệm vụ thỉnh thoảng báo "Chưa nhận được xác nhận dọn dẹp đầu vào" rồi buộc kết thúc
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.11.8

- [AI có cứu được tài khoản khổ sở không? Cho nó xem hết bảng nhân vật rồi mới xếp đội](https://www.bilibili.com/video/BV1ot4z66Eyg/) — bản video giới thiệu cập nhật (tiếng Trung), hoan nghênh like, tặng xu, lưu để ủng hộ!
- Thêm xuất bảng nhân vật, hỗ trợ thuộc tính nhân vật, Nón Ánh Sáng, Tinh Hồn, kỹ năng và Di Vật
- Hồi Ức Hỗn Độn thêm hỗ trợ "chế độ 星启" và xếp đội thứ ba [#1283](https://github.com/moesnow/March7thAssistant/pull/1283) @23swccp
- Ảo Ảnh Tận Thế thêm hỗ trợ "chế độ 星启" và xếp đội thứ ba, hoàn thiện quy trình tiến nút và kết toán [#1284](https://github.com/moesnow/March7thAssistant/pull/1284) @23swccp
- Thêm "Chạy không cần UAC", bật lên thì trợ lý AI hoặc script chạy nhiệm vụ qua `m7a.exe` không cần xác nhận lại quyền quản trị
- Sau khi cập nhật tự đồng bộ Skill đã cài vào trợ lý AI
- Docker hỗ trợ dùng biến môi trường `MARCH7TH_NO_RUN_IMMEDIATELY` để cài khởi động xong thì chờ lịch hẹn giờ trước [#1303](https://github.com/moesnow/March7thAssistant/pull/1303) @StaravenX
- Game đám mây khi chạy riêng càn quét bản đồ hoặc Vũ Trụ Mô Phỏng truyền thống sẽ tự dùng chế độ có cửa sổ [#1314](https://github.com/moesnow/March7thAssistant/pull/1314) @AnonMoi
- Chạy lặp thống nhất đổi thành chế độ hẹn giờ, cấu hình "Theo Sức Mạnh Khai Phá" cũ tự di chuyển
- Tối ưu kéo danh sách và lật trang ải, giảm tình trạng chuyển lên tiền cảnh khi chạy nền
- Sửa lỗi cửa sổ phần thưởng thông quan nhanh 星启 làm gián đoạn quy trình [#1309](https://github.com/moesnow/March7thAssistant/pull/1309) @XX3121
- Sửa lỗi Tự Tạo Nhựa thiếu nguyên liệu thì thử hợp thành liên tục, không báo đúng [#1309](https://github.com/moesnow/March7thAssistant/pull/1309) @XX3121
- Bổ sung nhận diện vật phẩm rơi của 「密伶之径」, sửa lỗi phó bản liên quan không nhận diện được [#1297](https://github.com/moesnow/March7thAssistant/pull/1297) @shing-yu
- Sửa lỗi cập nhật xong lần khởi động lại đầu tiên không lưu được cấu hình [#1304](https://github.com/moesnow/March7thAssistant/pull/1304) @Oc8369
- Sửa lỗi hủy hộp thoại cài đặt tự động đăng nhập tài khoản thì chương trình khay cũng thoát theo [#1307](https://github.com/moesnow/March7thAssistant/pull/1307) @LumiaBlack51
- Sửa lỗi một số danh sách cài đặt Epic và cửa sổ launcher không nhận diện được dẫn tới khởi động game thất bại [#1310](https://github.com/moesnow/March7thAssistant/pull/1310) @nyavana
- Sửa lỗi lưu trạng thái xác nhận tuyên bố miễn trừ trách nhiệm thất bại thì thoát im lặng, và bổ sung nhật ký crash
- Sửa lỗi chỉ cấu hình một ải độ khó cao thì giao diện đồ họa bị crash khi khởi động
- Sửa lỗi khi xuất bảng nhân vật phán đoán nhầm Tinh Hồn chưa tải xong là đầy Tinh Hồn
- Sửa lỗi dọn Di Vật hằng tuần bị gián đoạn do phán đoán số lượng đã chọn bất thường, cùng việc dọn xong không quay về được giao diện chính [#1311](https://github.com/moesnow/March7thAssistant/pull/1311) @23swccp
- Sửa lỗi Ảo Ảnh Tận Thế chế độ thường kết toán xong không quay về trang ải, dẫn tới quy trình quá thời gian bị gián đoạn [#1313](https://github.com/moesnow/March7thAssistant/pull/1313) @XX3121
- Sửa lỗi nhiệm vụ chạy riêng thất bại mà vẫn báo nhầm thành công và kích hoạt thao tác sau khi xong [#1314](https://github.com/moesnow/March7thAssistant/pull/1314) @AnonMoi
- Hoàn thiện xử lý xác nhận sự kiện và thử lại lựa chọn không khả dụng của Vũ Trụ Sai Phân
- Sửa lỗi khi xuất bảng nhân vật phán đoán chuyển giao diện bất thường và đọc sót, đọc sai một số chỉ số
- Sửa lỗi khi chạy Quy trình trong game đám mây không kết nối được phiên game sẵn có

## v2026.10.31
- Thêm chế độ chạy nền trên Windows, hỗ trợ thao tác bàn phím chuột ở nền
- Hỗ trợ kết nối trợ lý AI (Cài đặt → Giới thiệu → Trợ lý AI)
- Lịch hẹn giờ hỗ trợ chạy theo ngày trong tuần, hoàn thiện hiển thị kế hoạch chạy
- Kể Chuyện Hư Cấu thêm hỗ trợ "chế độ 星启" và xếp đội thứ ba [#1282](https://github.com/moesnow/March7thAssistant/pull/1282) @23swccp
- Cửa sổ cập nhật hỗ trợ tổng hợp ghi chú cập nhật qua nhiều phiên bản
- Hỗ trợ khởi động Star Rail bản kênh phân phối qua Epic [#1274](https://github.com/moesnow/March7thAssistant/pull/1274) @23swccp
- Sửa lỗi container khởi động lại liên tục khi thời lượng game đám mây còn lại là 0 [#1276](https://github.com/moesnow/March7thAssistant/pull/1276) @StaravenX
- Tối ưu quy trình dùng mã đổi quà [#1295](https://github.com/moesnow/March7thAssistant/pull/1295) @spellbook96
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.10.16
- Người mới nên xem [Hướng dẫn cài Trợ lý March 7th cầm tay chỉ việc từ con số 0](https://www.bilibili.com/video/BV1DrJt62E1u/) (tiếng Trung), từ tải về, giải nén tới lần khởi động đầu tiên, theo video từng bước hoàn tất cài đặt, hoan nghênh like, tặng xu, lưu để ủng hộ!
- Tự động hội thoại thêm tự đọc 「翁法罗斯英雄纪」, hỗ trợ bỏ qua chương đã đọc và chưa mở khóa (hãy mở mục lục sách đó trước) [#1250](https://github.com/moesnow/March7thAssistant/pull/1250) @long098sdo
- Tự động hội thoại thêm tùy chọn "Nhớ trạng thái công tắc tự động hội thoại", bật lên thì lần khởi động trợ lý sau sẽ khôi phục trạng thái công tắc, mặc định tắt [#1258](https://github.com/moesnow/March7thAssistant/pull/1258) @23swccp
- Hỗ trợ chọn launcher HoYoPlay để cập nhật và tải trước game máy chủ quốc tế [#1253](https://github.com/moesnow/March7thAssistant/pull/1253) @300g-BoHeYou
- Tự khởi động khi bật máy nâng cấp thành tự khởi động khi đăng nhập có thể cấu hình, hỗ trợ chọn có mở giao diện đồ họa không, thu nhỏ xuống khay và nhiệm vụ tự chạy, khi khởi động không bật lời nhắc UAC nữa
- Khi phiếu trợ nhiên liệu đầy sẽ tự dọn và tiếp tục nhận phần thưởng chu kỳ, hỗ trợ Vũ Trụ Sai Phân và Chiến Tranh Tiền Tệ [#1261](https://github.com/moesnow/March7thAssistant/pull/1261) @Welt2000
- Chiến Tranh Tiền Tệ thêm nhận diện kết quả "Kích hoạt trận thăng cấp" và "Thăng cấp thành công" [#1270](https://github.com/moesnow/March7thAssistant/pull/1270) @loader3229
- Sửa lỗi một số ảnh đại diện nhân vật có huy hiệu góc trong danh sách hỗ trợ của bạn bè không nhận diện được [#1259](https://github.com/moesnow/March7thAssistant/pull/1259) @23swccp
- Sửa lỗi Vũ Trụ Sai Phân kẹt ở trang 「奇物损毁」 [#1264](https://github.com/moesnow/March7thAssistant/pull/1264) @XX3121
- Sửa lỗi Vũ Trụ Sai Phân khi tiếp tục tiến độ qua tuần, cửa sổ xác nhận khiến vào lại ải thất bại [#1268](https://github.com/moesnow/March7thAssistant/pull/1268) @08158
- Sửa lỗi khi túi Di Vật đầy rồi tự phân giải, đường quay về giao diện bất thường dẫn tới nhiệm vụ bị gián đoạn [#1267](https://github.com/moesnow/March7thAssistant/pull/1267) @08158
- Tối ưu thông báo mở khóa FPS thất bại: thiếu cấu hình FPS thì báo rõ phải đổi chất lượng hình ảnh thành tùy chỉnh, lỗi khác hiển thị thông tin ngắn gọn và ghi nhật ký đầy đủ [#1262](https://github.com/moesnow/March7thAssistant/pull/1262) @23swccp
- Sửa lỗi ô nhập số hiển thị bất thường trên một số hệ thống, cùng việc khi nhập số thì giá trị tăng bất ngờ
- Sửa lỗi khi tạm dừng nhiệm vụ, gợi ý phím tắt trên cửa sổ nổi không khớp trạng thái thực tế, cùng việc nhấn phím tạm dừng liên tục có thể khôi phục nhầm nhiệm vụ
- Sửa lỗi khởi động qua tự khởi động khi bật máy, giao diện đồ họa chạy lâu có thể bị Task Scheduler đóng
- Sửa lỗi thẻ công tắc hiển thị bất thường khi thiếu một số mục cấu hình
- Tối ưu tốc độ khởi động giao diện và bộ nhớ dùng cho nhật ký khi chạy lâu
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.10.3
- Thêm kênh thông báo bot chính thức QQ
- Sửa lỗi thỉnh thoảng tệp cấu hình bị hỏng hoặc bị đặt lại về mặc định khi cập nhật
- Sửa lỗi tăng tốc OCR GPU (DML) bị hạ nhầm xuống CPU [#1178](https://github.com/moesnow/March7thAssistant/pull/1178) @KiMelody
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.9.30
- Thêm chức năng tạm dừng/tiếp tục nhiệm vụ, hỗ trợ nút, phím tắt toàn cục và hiển thị trạng thái trên cửa sổ nổi nhật ký trong game
- Khu nhật ký nhiệm vụ thêm menu chuột phải, hỗ trợ sao chép/chọn tất cả, xóa nhật ký và mở thư mục nhật ký
- Dòng lệnh hỗ trợ liệt kê và chạy Quy trình tùy chỉnh
- Hỗ trợ phó bản mới của 4.6, thích ứng nhân vật và trang phục còn thiếu [#1240](https://github.com/moesnow/March7thAssistant/pull/1240) @0frostmourne0
- "Tự phân giải Di Vật 4 sao" nâng cấp thành "Dọn Di Vật hằng tuần" [#1234](https://github.com/moesnow/March7thAssistant/pull/1234) @23swccp
- "Dọn Di Vật hằng tuần" thêm cài đặt "Bật loại bỏ thông minh" [#1235](https://github.com/moesnow/March7thAssistant/pull/1235) @23swccp
- Thêm hỗ trợ lưu bản lưu "Vũ Trụ Sai Phân" [#1233](https://github.com/moesnow/March7thAssistant/pull/1233) @23swccp
- Càn quét bản đồ thêm nhóm "Nhận vật phẩm đặc biệt", công tắc token Amphoreus và cấu hình nhanh ba mẫu cài sẵn [#1243](https://github.com/moesnow/March7thAssistant/pull/1243) @smjes3
- Thẻ Mirror酱 CDK thêm nút tra số ngày
- Sửa lỗi nhật ký tiến trình con hiển thị chữ Trung không đầy đủ (lỗi font) [#1242](https://github.com/moesnow/March7thAssistant/pull/1242) @smjes3
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.9.25
- Hỗ trợ nhân vật hợp tác Fate: Tohsaka Rin và Gilgamesh
- Quy trình hỗ trợ kéo chuột [#1221](https://github.com/moesnow/March7thAssistant/pull/1221) @AnonMoi
- Lịch hẹn giờ hỗ trợ thêm Quy trình
- Thêm thông báo đẩy QQ qua Qmsg酱 [#1229](https://github.com/moesnow/March7thAssistant/pull/1229)
- Sửa lỗi thoát khi kết toán và xác nhận mở ván trong vòng lặp Chiến Tranh Tiền Tệ [#1223](https://github.com/moesnow/March7thAssistant/pull/1223) @LumiaBlack51
- Sửa lỗi SMTP ở chế độ văn bản thuần bỏ qua ảnh chụp [#1217](https://github.com/moesnow/March7thAssistant/pull/1217) @23swccp
- Sửa lỗi kiểu chế độ tối của trình chỉnh sửa thẻ trang chủ không có hiệu lực [#1166](https://github.com/moesnow/March7thAssistant/pull/1166) @wha7ev9r
- Sửa cửa sổ xác nhận ở giai đoạn chọn khu vực cuối của mặt nạ tham ăn trong Vũ Trụ Sai Phân
- Sửa lỗi cập nhật xong không khôi phục trạng thái thu nhỏ xuống khay
- Sửa lỗi tệp cấu hình hỏng mà không sao lưu dẫn tới mất cấu hình
- Sửa giữ kết nối game đám mây, thoát khi quá thời gian và nhận diện kết toán khi thua của Chiến Tranh Tiền Tệ [#1226](https://github.com/moesnow/March7thAssistant/pull/1226) @LumiaBlack51
- Sửa lỗi Docker gắn một tệp đơn thì tệp cấu hình không lưu được [#1231](https://github.com/moesnow/March7thAssistant/pull/1231) @lingyezhixing
- Tối ưu bản dịch đa ngôn ngữ, sửa từ ngữ phồn thể và bổ sung văn bản Anh, Nhật, Hàn
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.9.7
- Sửa lỗi tương tác lối vào Chiến Tranh Tiền Tệ bất thường [#1209](https://github.com/moesnow/March7thAssistant/pull/1209) @LumiaBlack51
- Sửa lỗi văng khi khởi động do biến môi trường OpenSSL
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.8.28
- Trước khi khởi động game kiểm tra game đã chạy chưa [#1189](https://github.com/moesnow/March7thAssistant/pull/1189) @girl-dream
- Thông báo email thêm chế độ văn bản thuần [#1173](https://github.com/moesnow/March7thAssistant/pull/1173)
- Sửa lỗi tự động hội thoại mất hiệu lực [#1191](https://github.com/moesnow/March7thAssistant/pull/1191) @FullError11
- Thêm nhận diện vật phẩm rơi của Dư Âm Chiến Đấu mới [#1188](https://github.com/moesnow/March7thAssistant/pull/1188) @shing-yu
- Ngăn chế độ không cửa sổ của game đám mây khóa chuột hệ thống [#1171](https://github.com/moesnow/March7thAssistant/pull/1171) @CisageX
- Sửa lỗi lịch hẹn giờ có mã thoát khác 0 vẫn báo hoàn thành [#1176](https://github.com/moesnow/March7thAssistant/pull/1176) @yJader
- Hỗ trợ giao diện giai đoạn quản lý nhân tài của Vũ Trụ Sai Phân [#1193](https://github.com/moesnow/March7thAssistant/pull/1193) @DipsyHou
- Khi các cổng gỡ lỗi liên tiếp không dùng được thì để hệ thống cấp cổng [#1194](https://github.com/moesnow/March7thAssistant/pull/1194) @LumiaBlack51
- Tối ưu quy trình nhận phần thưởng thành tựu [#1155](https://github.com/moesnow/March7thAssistant/pull/1155) @sparklelcm333
- Loại bỏ các phụ thuộc không hợp lệ và trùng lặp [#1183](https://github.com/moesnow/March7thAssistant/pull/1183) [#1184](https://github.com/moesnow/March7thAssistant/pull/1184) @ZardHju
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.7.26
- Thêm phó bản mới của phiên bản 4.4
- Đồng bộ thay đổi tên banner hợp tác của phiên bản 4.4
- Chiến Tranh Tiền Tệ thêm thích ứng cửa sổ thử thách cầu nguyện
- Chiến Tranh Tiền Tệ thêm thích ứng cửa sổ chọn bạn đồng hành
- Chiến Tranh Tiền Tệ hỗ trợ xử lý tuần tự nhiều cửa sổ liên tiếp
- Thêm tùy chọn giữ lại Kế hoạch thể lực [#1140](https://github.com/moesnow/March7thAssistant/pull/1140) @henry3218
- Tăng giới hạn vòng lặp tìm ải độ khó 1 của Chiến Tranh Tiền Tệ lên 100 lần
- Cập nhật biểu tượng phần thưởng hỗ trợ [#1152](https://github.com/moesnow/March7thAssistant/pull/1152) @sparklelcm333
- Sửa lỗi pygetwindow khiến nền tảng không phải Windows khởi động thất bại [#1127](https://github.com/moesnow/March7thAssistant/pull/1127) @zzy9001
- Tối ưu logic nhận diện cửa sổ vật phẩm rơi và thích ứng phiên bản mới [#1146](https://github.com/moesnow/March7thAssistant/pull/1146) @shing-yu
- Sửa lỗi khởi động Chrome và thử tự tăng cổng gỡ lỗi [#1144](https://github.com/moesnow/March7thAssistant/pull/1144) @CodingAQ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.6.8
- Hỗ trợ phó bản và nhân vật mới của 4.3 [#1109](https://github.com/moesnow/March7thAssistant/pull/1109) @shing-yu
- Thêm phím tắt toàn cục bật tắt tự động hội thoại
- Hỗ trợ xử lý giao diện xem sau
- Thêm nút hướng dẫn cấu hình cho các cách thông báo đẩy và tối ưu thứ tự
- Sửa xử lý quá thời gian đăng nhập game đám mây [#1115](https://github.com/moesnow/March7thAssistant/pull/1115) @shing-yu
- Sửa nhận diện cửa sổ nhiệm vụ khai phá mới [#1106](https://github.com/moesnow/March7thAssistant/pull/1106) @loader3229
- Sửa thích ứng chế độ tối của cửa sổ chỉnh thẻ trang chủ và Quy trình
- Sửa lỗi trên hai màn hình DPI khác nhau lấy độ phân giải logic thay vì độ phân giải vật lý
- Sửa xử lý bấm nút xác nhận khi giao diện túi đồ thêm hết thời gian
- Sửa lỗi có chấm đỏ thì không chuyển được sang hợp thành nguyên liệu
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.5.27
- Hỗ trợ Nhà Khai Phá · Hân Hoan [#1085](https://github.com/moesnow/March7thAssistant/pull/1085) @shing-yu
- Hỗ trợ Chiết Xuất Phụ Kiện Vị Diện tự đổi đội [#938](https://github.com/moesnow/March7thAssistant/pull/938) @alex3236
- Game đám mây hỗ trợ dùng thời lượng trả phí và xử lý chiến đấu quá thời gian [#1051](https://github.com/moesnow/March7thAssistant/pull/1051) [#1059](https://github.com/moesnow/March7thAssistant/pull/1059) @shing-yu
- Thông báo Telegram hỗ trợ nhóm Topics
- Thông báo Bark thêm tham số base_url hỗ trợ địa chỉ máy chủ tùy chỉnh
- Thông báo ứng dụng WeCom thêm hỗ trợ URL tùy chỉnh [#1072](https://github.com/moesnow/March7thAssistant/pull/1072) @shing-yu
- Thêm hỗ trợ cửa sổ tự đổi góc nhìn [#1084](https://github.com/moesnow/March7thAssistant/pull/1084) @shing-yu
- Cập nhật cấu hình vật phẩm rơi của phó bản, sửa lỗi một số phó bản mới không nhận diện được [#1081](https://github.com/moesnow/March7thAssistant/pull/1081) @g60cBQ
- Tối ưu logic nhận diện trang bị của Chiến Tranh Tiền Tệ, chiến lược Aglaea và Seele hỗ trợ nhận diện trang bị nâng cao [#1054](https://github.com/moesnow/March7thAssistant/pull/1054) @loader3229
- Sửa lỗi khởi động nhanh Vũ Trụ Mô Phỏng thực tế chạy loại không khớp mô tả
- Sửa vấn đề tương thích cấu hình build CI [#1065](https://github.com/moesnow/March7thAssistant/pull/1065) @sparklelcm333
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.5.12
- Chiến Tranh Tiền Tệ thêm chiến lược "Seele" (bản thử nghiệm)
- Thêm hằng tháng tự hợp thành Tự Tạo Nhựa, đổi Vé Tàu Sao Đặc Biệt, Vé Tàu Sao và các hàng siêu hời khác
- Hỗ trợ chủ động hoàn thành nhiệm vụ phái đi Ủy thác của Huấn luyện hằng ngày
- Hỗ trợ trang phục 「幽梦翩跹」 của Castorice [#1048](https://github.com/moesnow/March7thAssistant/issues/1048) @shing-yu
- Tối ưu kiểu trang trợ giúp [#1044](https://github.com/moesnow/March7thAssistant/issues/1044) @Because66666
- Sửa lỗi hộp thông báo mở khóa sớm Dư Âm Chiến Đấu ảnh hưởng nhận diện [#1047](https://github.com/moesnow/March7thAssistant/issues/1047) @shing-yu
- Tối ưu logic đóng trình duyệt trên Linux/macOS [#1033](https://github.com/moesnow/March7thAssistant/issues/1033) @shing-yu @stelahaveno
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.5.6
- Thêm nhiệm vụ "Hằng ngày" (gộp Huấn luyện hằng ngày và thể lực) cùng công tắc tổng "Tiêu thể lực"
- "Lịch hẹn giờ" thêm hỗ trợ khởi động nối tiếp
- "Quy trình" thêm hỗ trợ bước dừng quy trình
- Thêm chức năng "Chế độ gỡ lỗi", hỗ trợ vẽ khung phạm vi nhận diện theo thời gian thực trên Windows
- Thêm hỗ trợ đổi phím bật/tắt "Tự động chiến đấu"
- Tối ưu chức năng tự động hội thoại
- Tối ưu trang trợ giúp hỗ trợ sao chép và tự xuống dòng [#1035](https://github.com/moesnow/March7thAssistant/issues/1035) @Because66666
- Vũ Trụ Sai Phân giờ sẽ ghi số lần chạy hôm nay và trong tuần
- Sửa lỗi thao tác nhấn của "Quy trình" tự nhả ra và ảnh mẫu không hỗ trợ đường dẫn có chữ Trung
- Sửa lỗi game đã khởi động thì không kiểm tra độ phân giải có đúng không
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.5.1
- Thêm chức năng "Quy trình", hỗ trợ tạo quy trình tự động đơn giản
- Hỗ trợ khiêu chiến liên tục Chiết Xuất Phụ Kiện Vị Diện và Dư Âm Chiến Đấu [#1014](https://github.com/moesnow/March7thAssistant/issues/1014) @CL4R3T
- Sửa hỗ trợ BetterGI của chương trình bên ngoài trong lịch hẹn giờ [#1011](https://github.com/moesnow/March7thAssistant/pull/1011) @Daydreamer114
- Tối ưu hiệu năng chụp màn hình của game đám mây, tăng độ ổn định của nhiệm vụ Vũ Trụ Sai Phân
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.4.27
- Hỗ trợ nhân vật và phó bản mới của 4.2
- Tối ưu chiến lược Aglaea cho A840
- Sửa một số lỗi đã biết của Chiến Tranh Tiền Tệ
- Cập nhật hướng dẫn sử dụng và câu hỏi thường gặp cho phù hợp phiên bản hiện tại
- Tối ưu chức năng tự động hội thoại, tăng độ ổn định, thêm hỗ trợ tin nhắn
- Mục tiêu bồi dưỡng hỗ trợ chuyển sang phó bản tùy chỉnh khi mục tiêu chỉ còn Di Vật
- Thêm thông báo điểm nóng sự kiện, gồm số ngày còn lại và tình trạng hoàn thành [#1007](https://github.com/moesnow/March7thAssistant/pull/1007) @g60cBQ
- Chương trình cập nhật hỗ trợ tham số dòng lệnh để tự thoát khi đã là bản mới nhất [#1006](https://github.com/moesnow/March7thAssistant/pull/1006) @xinjiajuan
- Thêm quy trình làm việc mã nguồn bằng uv [#1003](https://github.com/moesnow/March7thAssistant/pull/1003) @Bot1822
- Sửa lỗi không vào được giao diện sự kiện và thị thực du hành
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.4.23
- Càn quét bản đồ ([Fhoe-Rail](https://github.com/linruowuyin/Fhoe-Rail/)) đã hỗ trợ Planarcadia rồi~
- Chiến Tranh Tiền Tệ thêm tùy chọn "Cấp bậc hiện tại"
- Tối ưu logic xử lý ải sự kiện của Vũ Trụ Sai Phân
- Lấy mục tiêu bồi dưỡng thêm phương án "Nhận diện vật phẩm rơi", gặp bất thường có thể thử chuyển sang [#948](https://github.com/moesnow/March7thAssistant/pull/948) @g60cBQ
- Thêm cấu hình chế độ OCR, hỗ trợ nhiều lựa chọn tăng tốc, và tối ưu dùng bộ nhớ
- Sửa lỗi Vũ Trụ Sai Phân bất thường do các mốc điểm chu kỳ sắp được gộp
- Sửa lỗi túi đầy thì liên tục thử phân giải Di Vật
- Sửa lỗi không vào được trang "Thư"
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.4.20
- Chiến Tranh Tiền Tệ thêm chọn cấp bậc
- Chiến Tranh Tiền Tệ thêm chiến lược Aglaea
- Chiến Tranh Tiền Tệ hỗ trợ Nhà Khai Phá • Ký Ức (cần tự cấu hình tên)
- Giờ Vũ Trụ Sai Phân khi thiếu đội sẽ tự thử chọn đội 1
- Thêm chức năng nhận phần thưởng tin nhắn [#964](https://github.com/moesnow/March7thAssistant/pull/964) @g60cBQ
- Cập nhật thêm hỗ trợ tự cấu hình proxy
- Trang chủ thêm nút chỉnh sửa hỗ trợ thẻ tùy chỉnh
- Thêm tham số dòng lệnh cho phép khởi động mà không chạy ngay [#970](https://github.com/moesnow/March7thAssistant/pull/970) @sgpublic
- Sửa lỗi nhận diện OCR sai một số chữ [#966](https://github.com/moesnow/March7thAssistant/pull/966) [#988](https://github.com/moesnow/March7thAssistant/pull/988) @JackyTang1
- Tối ưu đỉnh bộ nhớ khi chạy, giảm tình trạng tràn bộ nhớ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.4.14
- Hỗ trợ hiển thị nhật ký trong game
- Vũ Trụ Sai Phân hỗ trợ ải loại sự kiện
- Vũ Trụ Sai Phân hỗ trợ tùy chỉnh thứ tự ưu tiên chọn trạm
- Vũ Trụ Sai Phân có thể chọn chế độ Bậc Sao [#953](https://github.com/moesnow/March7thAssistant/pull/953) @JackyTang1
- Giao diện đồ họa đổi ngôn ngữ xong hỗ trợ tải lại nóng & thẻ tùy chọn cài đặt hỗ trợ cuộn ngang [#962](https://github.com/moesnow/March7thAssistant/pull/962) @360NENZ
- Tối ưu và sửa một số lỗi đã biết của Vũ Trụ Sai Phân
- Sửa lỗi sao chép liên kết từ Lịch sử Bước Nhảy xong không dùng được trong mini program
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.4.9
- Thích ứng Vũ Trụ Sai Phân - 乐园漫记
- Chiến Tranh Tiền Tệ thêm chế độ speedrun
- Thích ứng cửa sổ 「专家邀请函」 của Chiến Tranh Tiền Tệ
- Game đám mây hỗ trợ kiểm tra thời lượng còn lại [#931](https://github.com/moesnow/March7thAssistant/pull/931) @awsl1110
- Tự đổi đội hỗ trợ mọi số đội cài sẵn [#937](https://github.com/moesnow/March7thAssistant/pull/937) @Alex3236
- Tối ưu và sửa một số lỗi đã biết của Chiến Tranh Tiền Tệ
- Tối ưu và sửa một số lỗi đã biết của Vũ Trụ Sai Phân
- Giao diện đồ họa hỗ trợ tùy chỉnh nhớ kích thước hoặc vị trí cửa sổ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.3.25
- Hỗ trợ các ải mới của phiên bản 4.1
- Hỗ trợ gộp thông báo khi đẩy tin
- Sửa lỗi thỉnh thoảng không bỏ qua cốt truyện đúng cách
- Sửa lỗi máy chủ bilibili không vào được game
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.3.13
- Kế hoạch thể lực và lịch hẹn giờ thêm chức năng sắp xếp
- Cho phép cấu hình đội ra trận khác nhau cho từng phó bản [#913](https://github.com/moesnow/March7thAssistant/pull/913) @g60cBQ
- Giao diện cấu hình tham số thông báo đẩy thêm mô tả chữ chi tiết
- Tối ưu cách chụp màn hình cho môi trường nhiều màn hình và vấn đề bị cửa sổ nổi che
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.3.7
- Hỗ trợ trang phục của Yao Guang, Sparkle, Ruan Mei [#905](https://github.com/moesnow/March7thAssistant/pull/905) @0frostmourne0
- Cập nhật tùy chọn cấu hình Vũ Trụ Sai Phân giờ mặc định tắt tăng tốc GPU
- Sửa lỗi trong điều kiện cụ thể sẽ kích hoạt lặp lại cùng một lịch hẹn giờ
- Sửa lỗi cài đường dẫn game xong nút khởi động game ở thanh bên không có hiệu lực ngay
- Sửa lỗi khi Ánh Sáng Kho Báu chọn nhân vật, cửa sổ đổi Vận Mệnh cản trở quy trình phía sau [#907](https://github.com/moesnow/March7thAssistant/pull/907) @g60cBQ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.2.28
- Thích ứng môi trường đầu tư mới của Chiến Tranh Tiền Tệ phiên bản 4.0
- Thích ứng giao diện hỗ trợ cho phép thay nhân vật đã có trong đội [#900](https://github.com/moesnow/March7thAssistant/pull/900) @g60cBQ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.2.21
- Hỗ trợ các ải mới của phiên bản 4.0
- Thích ứng giao diện hỗ trợ mới của phiên bản 4.0 [#882](https://github.com/moesnow/March7thAssistant/pull/882) @g60cBQ
- Thích ứng giao diện phần thưởng Ủy thác mới của phiên bản 4.0
- Thích ứng giao diện xếp đội Chiết Xuất Phụ Kiện Vị Diện mới của phiên bản 4.0 [#896](https://github.com/moesnow/March7thAssistant/pull/896) @g60cBQ
- Thêm bản dịch bản địa hóa của phiên bản mới [#883](https://github.com/moesnow/March7thAssistant/pull/883) @g60cBQ
- Bổ sung một số bản dịch bản địa hóa bị sót [#868](https://github.com/moesnow/March7thAssistant/pull/868) @loader3229
- Đăng nhập game đám mây bằng mã QR hỗ trợ thông báo đẩy [#893](https://github.com/moesnow/March7thAssistant/pull/893) @architect9331
- Sửa lỗi yêu cầu khi lấy Lịch sử Bước Nhảy
- Sửa lỗi chọn bất thường ở giai đoạn tiếp tế của Chiến Tranh Tiền Tệ
- Sửa lỗi mục tiêu bồi dưỡng không nhận diện đúng Đài Hoa Nhân Tạo (Vàng) [#888](https://github.com/moesnow/March7thAssistant/pull/888) @g60cBQ
- Sửa lỗi ngôn ngữ không phải Tiếng Trung giản thể đổi loại phó bản xong làm Tiêu thể lực lỗi [#881](https://github.com/moesnow/March7thAssistant/pull/881)
- Sửa lỗi nhận diện OCR bất thường khi chạy qua docker trên macOS [#891](https://github.com/moesnow/March7thAssistant/issues/891)
- Sửa lỗi sau khi hệ thống ngủ hoặc ngủ đông, chế độ lặp không chạy đúng giờ
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.2.9
- Hỗ trợ mã đổi quà định dạng chữ Trung
- Giao diện đồ họa hỗ trợ đa ngôn ngữ [#856](https://github.com/moesnow/March7thAssistant/pull/856) @hohofught
- Thêm hỗ trợ tự hợp thành Nón Ánh Sáng 3 sao [#854](https://github.com/moesnow/March7thAssistant/pull/854) @vintcessun
- Sửa lỗi thỉnh thoảng lấy phó bản mục tiêu bồi dưỡng bị lỗi [#857](https://github.com/moesnow/March7thAssistant/pull/857) @g60cBQ
- Sửa một số lỗi dịch bản địa hóa @loader3229 @g60cBQ @hohofught
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết

## v2026.1.21
- Hỗ trợ Chiến Tranh Tiền Tệ nhận phần thưởng điểm xong tự dùng Thiết Bị Kết Nối Sâu
- Thêm hỗ trợ thông báo đẩy MeoW [#850](https://github.com/moesnow/March7thAssistant/pull/850) @pboymt
- Tối ưu hiệu năng, độ ổn định và sửa một số lỗi đã biết
- Lưu ý: vì bản cập nhật v2026.1.18 có bug, cần [tải thủ công](https://github.com/moesnow/March7thAssistant/releases/tag/v2026.1.21) để chép đè cập nhật lên bản mới!!!
- [Nếu đã có Mirror酱 CDK có thể bấm đây để tải tốc độ cao](https://mirrorchyan.com/zh/download?rid=March7thAssistant&os=&arch=&channel=stable&source=m7a-release)

## v2026.1.19
- Nâng cấp tối ưu toàn diện giao diện đồ họa
- Thêm tính năng tự kiểm tra và bật tốc độ x2 trong chiến đấu trước khi khởi động game
- Chạy từ mã nguồn thích ứng macOS/Linux và hỗ trợ [triển khai Docker](https://m7a.top/#/assets/docs/Docker)
- Menu chuột phải ở khay thêm tùy chọn cài đặt
- Chế độ không cửa sổ của game đám mây hỗ trợ đăng nhập bằng mã QR
- Xếp hàng game đám mây thêm gợi ý thời gian chờ dự kiến
- Nâng cấp engine suy luận và mô hình OCR
- Tối ưu thông báo lỗi khi "Không tìm thấy tệp thực thi" [Cách giải quyết](https://m7a.top/#/assets/docs/FAQ)
- Sửa lỗi kế hoạch bồi dưỡng chạy Chiết Xuất Phụ Kiện Vị Diện khi không đủ tài nguyên
- Sửa lỗi nhận diện OCR bất thường một số chữ
- Sửa lỗi khi khôi phục từ khay, cửa sổ nhật ký hiển thị trống bất thường
- Sửa lỗi mã QR hết hạn không làm mới đúng cách [#843](https://github.com/moesnow/March7thAssistant/pull/843) @eloay

## v2025.12.31
- Hỗ trợ tự cập nhật game qua launcher miHoYo (bật trong "Cài đặt → Chương trình")
- Lịch hẹn giờ hỗ trợ thêm việc tải trước game qua launcher
- Giờ cùng một đường dẫn chỉ khởi động một phiên bản giao diện đồ họa
- Sửa thêm lỗi nhận diện OCR bất thường một số chữ [#828](https://github.com/moesnow/March7thAssistant/pull/828) @loader3229
- Sửa lỗi game đám mây không chọn hàng đợi xếp hàng [#830](https://github.com/moesnow/March7thAssistant/pull/830) @loader3229
- Sửa lỗi thỉnh thoảng không chuyển được cửa sổ chương trình lên tiền cảnh
- Sửa lỗi đổi chủ đề xong khôi phục từ khay phải tải lại giao diện

## v2025.12.26
- Chạy hẹn giờ hỗ trợ thêm nhiều lịch hẹn giờ và chương trình bên ngoài
- Tối ưu logic xử lý khi không tìm thấy mã đổi quà nào
- Điều chỉnh phạm vi thời gian xếp hàng tối đa cho phép trong cài đặt game đám mây
- Sửa lỗi khởi động bất thường do giao diện đăng nhập máy chủ Bilibili thay đổi UI
- Sửa lỗi trong một số trường hợp nhận phần thưởng Huấn luyện hằng ngày lại báo nhầm chưa hoàn thành [#820](https://github.com/moesnow/March7thAssistant/pull/820) @g60cBQ
- Sửa lỗi mục tiêu bồi dưỡng vẫn tiếp tục chạy khi không nhận diện được phó bản [#819](https://github.com/moesnow/March7thAssistant/pull/819) @g60cBQ

## v2025.12.21
- Hỗ trợ The Dahlia và March 7th · 冬去煦至 [#813](https://github.com/moesnow/March7thAssistant/pull/813) @loader3229
- Thêm chức năng nhận phần thưởng thành tựu [#811](https://github.com/moesnow/March7thAssistant/pull/811) @g60cBQ
- Thêm chức năng tự lấy mã đổi quà và nhận
- Khôi phục hỗ trợ chế độ cảm ứng
- Tối ưu logic kích hoạt nhiệm vụ chạy hẹn giờ
- Tối ưu Chiến Tranh Tiền Tệ hỗ trợ xử lý ván chưa kết toán
- Gói đầy đủ giờ tích hợp trình duyệt chuyên dụng cho game đám mây [#815](https://github.com/moesnow/March7thAssistant/pull/815) @Patrick16262
- Sửa lỗi người dùng quay lại không nhận diện đúng trang sự kiện
- Sửa lỗi trong tình huống cụ thể Kế hoạch thể lực phán đoán sai là không chạy được
- Sửa lỗi bật kế hoạch bồi dưỡng xong số lần khiêu chiến liên tục phó bản bị sai
- Sửa lỗi clipboard mất tác dụng khi Cloud Star Rail chạy nền [#816](https://github.com/moesnow/March7thAssistant/pull/816) @Patrick16262
- Sửa lỗi dùng game đám mây không khởi động nhanh được càn quét bản đồ

## v2025.12.16
- Thêm giao diện nhật ký và tối ưu cách chạy nhiệm vụ
- Giao diện đồ họa thêm hỗ trợ cuộn bằng cảm ứng [#799](https://github.com/moesnow/March7thAssistant/pull/799) @g60cBQ
- Giao diện đồ họa hỗ trợ thu nhỏ xuống khay
- Tải game đám mây dùng nguồn mirror trong nước để tăng tốc [#792](https://github.com/moesnow/March7thAssistant/pull/792) @Patrick16262
- Tối ưu và sửa một số lỗi của game đám mây [#800](https://github.com/moesnow/March7thAssistant/pull/800) [#804](https://github.com/moesnow/March7thAssistant/pull/804) @Patrick16262
- Tối ưu thông báo WebHook hỗ trợ thêm mục cấu hình
- Sửa lỗi chức năng chủ đề tự động không chạy bình thường
- Sửa lỗi chọn sai loại khi chạy phần thưởng điểm Vũ Trụ Sai Phân
- Sửa lỗi giao diện nhật ký hiển thị bất thường khi ngôn ngữ không phải Tiếng Trung

## v2025.12.13

- Hỗ trợ Kế hoạch thể lực
- Tối ưu giao diện cài đặt
- Sự kiện nhân đôi hỗ trợ đọc kế hoạch bồi dưỡng [#751](https://github.com/moesnow/March7thAssistant/pull/751) @g60cBQ
- Giờ khi xác định Huấn luyện hằng ngày hoàn thành sẽ nhận thưởng ngay
- Chiết Xuất Phụ Kiện Vị Diện chưa cấu hình nhân vật thì tự chọn đội đầu tiên [#788](https://github.com/moesnow/March7thAssistant/pull/788) @g60cBQ
- Chức năng mở khóa FPS và tự đổi độ phân giải thích ứng máy chủ quốc tế
- Tệp cấu hình thay đổi thì tự tải lại giao diện đồ họa

## v2025.12.10

- Tối ưu và sửa một số lỗi của Chiến Tranh Tiền Tệ
- Tên phó bản và nhân vật trong đội hỗ trợ nhập thủ công và tự hoàn thành theo thời gian thực
- Hỗ trợ cấu hình mức thông báo (ví dụ chỉ đẩy thông báo lỗi)
- Trước khi đẩy thông báo sẽ nén ảnh chụp để giảm dung lượng
- Thêm hỗ trợ thông báo đẩy KOOK, WebHook
- Thêm hỗ trợ mã hóa cho thông báo Bark
- Thêm tự dọn các tệp nhật ký quá 30 ngày

## v2025.12.8

- Hỗ trợ Chiến Tranh Tiền Tệ
- Sửa một số lỗi bất thường của Chiến Tranh Tiền Tệ
- Lịch sử Bước Nhảy hỗ trợ nhập và xuất định dạng UIGF
- Trước khi Tiêu thể lực sẽ dịch chuyển tới một điểm neo bất kỳ [#760](https://github.com/moesnow/March7thAssistant/pull/760) @Xuan-cc
- Tối ưu và sửa một số lỗi của game đám mây [#763](https://github.com/moesnow/March7thAssistant/pull/763) @Patrick16262
- Sau khi hoàn thành nhiệm vụ thêm hỗ trợ tắt màn hình
- Khi xóa Lịch sử Bước Nhảy thêm cửa sổ xác nhận lần hai
- Sửa lỗi trích xuất thông tin phó bản Đài Hoa Nhân Tạo của mục tiêu bồi dưỡng thất bại [#764](https://github.com/moesnow/March7thAssistant/pull/764) @g60cBQ
- Sửa lỗi chạy script ps1 sau khi hoàn thành nhiệm vụ thất bại [#759](https://github.com/moesnow/March7thAssistant/pull/759) @0frostmourne0

## v2025.12.1

- Hỗ trợ Cloud Star Rail [#750](https://github.com/moesnow/March7thAssistant/pull/750)
- Hỗ trợ chọn phó bản động theo mục tiêu bồi dưỡng [#751](https://github.com/moesnow/March7thAssistant/pull/751)
- Huấn luyện hằng ngày giờ sẽ đọc tình trạng hoàn thành nhiệm vụ và điều chỉnh việc chạy nhiệm vụ [#753](https://github.com/moesnow/March7thAssistant/pull/753)
- Cách thông báo bot WeCom hỗ trợ gửi ảnh [#742](https://github.com/moesnow/March7thAssistant/pull/742)
- Sửa lỗi trong tình huống cụ thể Ánh Sáng Kho Báu không chọn đúng nhân vật [#747](https://github.com/moesnow/March7thAssistant/pull/747)
- Sửa lỗi văng khi chọn script sau khi hoàn thành nhiệm vụ
- Sửa lỗi thỉnh thoảng không kết thúc được tiến trình game
- Sửa lỗi UI thay đổi khiến kiểm tra tự động chiến đấu của Vũ Trụ Sai Phân và Vũ Trụ Mô Phỏng bất thường
- Tối ưu thứ tự chạy nhiệm vụ khi Chạy toàn bộ
- Tối ưu một số vấn đề của chương trình cập nhật
- Tối ưu quy trình tự động đăng nhập

## v2025.11.11

- Đổi chu kỳ của nhiệm vụ "Ưu tiên chạy Vũ Trụ Sai Phân một lần" thành hai tuần một lần
- Khi gửi thông báo bằng SMTP hỗ trợ không dùng tên người dùng [#730](https://github.com/moesnow/March7thAssistant/pull/730) [#738](https://github.com/moesnow/March7thAssistant/pull/738)
- Sửa lỗi nhận diện boss tuần mới của 3.7 bất thường [#728](https://github.com/moesnow/March7thAssistant/pull/728)
- Sửa lỗi nhận diện lối vào mã đổi quà bất thường [#734](https://github.com/moesnow/March7thAssistant/pull/734)
- Sửa lỗi bấm bất thường ở giao diện chọn nhân vật hỗ trợ trong điều kiện cụ thể

## v2025.11.6

- Hỗ trợ ải và nhân vật mới của phiên bản 3.7 [#725](https://github.com/moesnow/March7thAssistant/pull/725)
- Thêm hỗ trợ khiêu chiến liên tục cho một số loại phó bản
- Viết lại công cụ tự động hội thoại, thêm tùy chọn cấu hình và sửa lỗi [#720](https://github.com/moesnow/March7thAssistant/pull/720)
- Câu hỏi thường gặp thêm vấn đề liên quan nhiều màn hình và cách giải quyết
- Sửa lỗi kẹt ở giao diện đăng nhập nhiều tài khoản [#723](https://github.com/moesnow/March7thAssistant/pull/723)
- Sửa lỗi bất thường do UI đi tới Vũ Trụ Mô Phỏng thay đổi
- Sửa lỗi bất thường do UI giao diện sự kiện thay đổi
- Sửa lỗi bất thường do UI hỗ trợ của Vũ Trụ Sai Phân thay đổi
- Sửa lỗi ngày chạy Dư Âm Chiến Đấu hiển thị sai trong giao diện cài đặt
- Tối ưu bố cục giao diện đồ họa

## v2025.10.15

- Hỗ trợ nhân vật mới của phiên bản 3.6
- Tối ưu quá trình tự động đăng nhập và thích ứng máy chủ quốc tế [#706](https://github.com/moesnow/March7thAssistant/pull/706)
- Hỗ trợ tiếp tục khiêu chiến phó bản khi trong đội có nhân vật gục [#705](https://github.com/moesnow/March7thAssistant/pull/705)
- Kéo dài một số thời gian chờ để tối ưu trải nghiệm dùng ổ cứng HDD [#701](https://github.com/moesnow/March7thAssistant/pull/701)
- Thêm tùy chọn "Tạm dừng chương trình sau khi thành công" và "Thoát ngay khi thất bại" [#704](https://github.com/moesnow/March7thAssistant/pull/704) [#709](https://github.com/moesnow/March7thAssistant/pull/709)
- Sửa lỗi tải xuống bất thường mà một số người dùng có thể gặp
- Tối ưu chương trình tải xuống hỗ trợ tự dùng proxy hệ thống
- Tối ưu thông báo lỗi của chức năng đặt lại tệp cấu hình

## v2025.9.25

- Hỗ trợ ải và nhân vật mới của phiên bản 3.6
- Tối ưu quy trình "Hợp thành nguyên liệu" hằng ngày, và hỗ trợ tắt trong cài đặt
- Hỗ trợ để trống tên bạn bè trong "Danh sách hỗ trợ", khi đó chỉ tìm nhân vật đã chọn
- Sửa lỗi cấu hình nhân vật hỗ trợ "Sunday" xong thỉnh thoảng nhận diện tên bạn bè bất thường
- Sửa lỗi thỉnh thoảng văng khi "Lịch sử Bước Nhảy" cập nhật dữ liệu
- Tối ưu giải thích tùy chọn "Khởi động khi người dùng đăng nhập"
- Sửa lỗi nhận diện sai tên nhiều phó bản

## v2025.9.10

- Hỗ trợ ải và nhân vật mới của phiên bản 3.5 [#687](https://github.com/moesnow/March7thAssistant/pull/687)
- Sửa lỗi nhận diện sai tên nhiều phó bản
- Sửa lỗi nhận diện hộp thư bất thường

## v2025.8.13

- Hỗ trợ ải và nhân vật mới của phiên bản 3.5 [#671](https://github.com/moesnow/March7thAssistant/pull/671)
- Sửa lỗi nhận diện sai tên nhiều phó bản

## v2025.7.20

- Hỗ trợ nhân vật hợp tác Fate [#640](https://github.com/moesnow/March7thAssistant/pull/640)
- Lịch sử Bước Nhảy hỗ trợ Bước Nhảy hợp tác
- Thêm hỗ trợ đổi phím bản đồ và Bước Nhảy [#635](https://github.com/moesnow/March7thAssistant/pull/635)
- "Tự động hội thoại" hỗ trợ "Tự bỏ qua hội thoại" [#639](https://github.com/moesnow/March7thAssistant/pull/639)
- Chức năng quản lý nhiều tài khoản hỗ trợ xóa registry [#636](https://github.com/moesnow/March7thAssistant/pull/636)
- Sửa lỗi do sự kiện Planar Fissure gây ra [#643](https://github.com/moesnow/March7thAssistant/pull/643)
- Sửa lỗi do thoát Vũ Trụ Mô Phỏng gây ra
- Sửa lỗi tự động hội thoại không hỗ trợ lựa chọn

## v2025.7.8

- Hỗ trợ ải và nhân vật mới của phiên bản 3.4 [#616](https://github.com/moesnow/March7thAssistant/pull/616)
- Sửa lỗi không vào được phó bản 「溟簇之形」

## v2025.6.14

- Hỗ trợ ải và nhân vật mới của phiên bản 3.3 [#580](https://github.com/moesnow/March7thAssistant/pull/580) [#597](https://github.com/moesnow/March7thAssistant/pull/597)
- Hỗ trợ xuất Lịch sử Bước Nhảy thành tệp Excel [#574](https://github.com/moesnow/March7thAssistant/pull/574)
- Hỗ trợ đổi số lần khiêu chiến Đài Hoa Nhân Tạo mỗi lượt [#592](https://github.com/moesnow/March7thAssistant/pull/592)
- Thanh trượt trên trang cài đặt thêm nút để điều khiển chính xác hơn [#591](https://github.com/moesnow/March7thAssistant/pull/591)
- Sửa ảnh tạm rời của Vũ Trụ Sai Phân [#594](https://github.com/moesnow/March7thAssistant/pull/594)
- Sửa lỗi dữ liệu Bước Nhảy có bất thường thì không xuất được Excel
- Sửa lỗi một số tùy chọn khiến giao diện đồ họa bị văng
- Sửa lỗi thông báo Gotify bất thường
- Vũ Trụ Mô Phỏng (Auto_Simulated_Universe) v8.04
- Vũ Trụ Mô Phỏng hỗ trợ cập nhật qua Mirror酱

## v2025.4.18

- Thích ứng biểu tượng sự kiện kỷ niệm hai năm
- Hỗ trợ Castorice [#548](https://github.com/moesnow/March7thAssistant/pull/548)
- Hỗ trợ cấu hình bắt đầu chạy Dư Âm Chiến Đấu (boss tuần) từ thứ mấy [#479](https://github.com/moesnow/March7thAssistant/pull/479)
- Khi số lượng Di Vật đạt giới hạn, sẽ phân giải Di Vật 4 sao trước [#524](https://github.com/moesnow/March7thAssistant/pull/524)
- OneBot hỗ trợ gửi đồng thời tin nhắn riêng và tin nhắn nhóm [#540](https://github.com/moesnow/March7thAssistant/pull/540)
- Càn quét bản đồ thêm mục cài đặt ưu tiên Amphoreus [#547](https://github.com/moesnow/March7thAssistant/pull/547)
- Tối ưu trải nghiệm dùng Mirror酱, thêm thông báo lỗi như CDK hết hạn
- Sửa thông báo Feishu, Gotify, OneBot [#520](https://github.com/moesnow/March7thAssistant/pull/520) [#517](https://github.com/moesnow/March7thAssistant/pull/517)
- Sửa lỗi khi chưa hoàn thành hết nhiệm vụ hằng ngày có thể không nhận đúng phần thưởng
- Sửa lỗi văng khi hệ thống không hỗ trợ chủ đề tự động [#525](https://github.com/moesnow/March7thAssistant/pull/525)
- Sửa lỗi văng do giờ của lịch hẹn giờ đọc cài đặt khu vực trên máy [#512](https://github.com/moesnow/March7thAssistant/pull/512)

## v2025.3.7

- Vũ Trụ Mô Phỏng (Auto_Simulated_Universe) thích ứng Vũ Trụ Sai Phân phiên bản mới
- Hỗ trợ ải và nhân vật mới của phiên bản 3.1 [#486](https://github.com/moesnow/March7thAssistant/pull/486)
- Hỗ trợ chạy chương trình hoặc script chỉ định sau khi hoàn thành nhiệm vụ [#453](https://github.com/moesnow/March7thAssistant/pull/453)
- Hỗ trợ mỗi tuần ưu tiên chạy Vũ Trụ Sai Phân một lần (Cài đặt - Vũ Trụ)
- Kết nối nền tảng phân phối ứng dụng bên thứ ba Mirror酱 (Giới thiệu → Nguồn cập nhật)
- Sửa lỗi một số phó bản bất thường sau khi cài mục tiêu bồi dưỡng
- Sửa lỗi không vào được giao diện Vũ Trụ Mô Phỏng cổ điển
- Sửa lỗi không hợp thành được vật phẩm tiêu hao [#482](https://github.com/moesnow/March7thAssistant/issues/482)
- Chế độ cảm ứng tạm thời không dùng được [#487](https://github.com/moesnow/March7thAssistant/issues/487)

## v2025.1.20

- Hỗ trợ ải và nhân vật mới của phiên bản 3.0 [#442](https://github.com/moesnow/March7thAssistant/pull/442)
- Hỗ trợ cách thông báo "Matrix" [#440](https://github.com/moesnow/March7thAssistant/pull/440)
- Đổi giới hạn Sức Mạnh Khai Phá thành 300 [#447](https://github.com/moesnow/March7thAssistant/pull/447)
- Sửa lỗi không nhận diện được số lượng Thiết Bị Kết Nối [#441](https://github.com/moesnow/March7thAssistant/issues/441)
- Sửa lỗi không cập nhật được Lịch sử Bước Nhảy
- Tối ưu tính chuẩn mực của một phần mã [#443](https://github.com/moesnow/March7thAssistant/pull/443)

## v2024.12.18

### Cập nhật
- Khi bật "Bật Planar Fissure", nếu có số lần nhân đôi thì thể lực ưu tiên "Chiết Xuất Phụ Kiện Vị Diện"
- Hỗ trợ bật tắt mọi cách thông báo đẩy trong giao diện đồ họa, và sửa các mục cấu hình tương ứng
- Tối ưu thông báo lỗi của "Mở khóa FPS" và "Chế độ cảm ứng" (cần đổi chất lượng hình ảnh game thành tùy chỉnh)
- Khi bật "Bật kiểm tra tự động chiến đấu", trước khi khởi động game sẽ thử kiểm tra và sửa giá trị registry tương ứng

## v2024.12.12

### Cập nhật
- Hỗ trợ khởi động game ở "Chế độ cảm ứng (UI di động của game đám mây)" (Hộp công cụ)
- Tùy chọn "Nhận phần thưởng nhập vai" đổi thành "Nhận phần thưởng nhập vai/Chạy Chiết Xuất Phụ Kiện Vị Diện" (nhận phần thưởng điểm xong sẽ tự chạy Chiết Xuất Phụ Kiện Vị Diện)
- Sửa lỗi đổi hình nền mới 「愿今夜无梦」 xong không vào được hộp thư
- Sửa lỗi không nhận diện và bỏ qua được hộp thông báo khiêu chiến nhanh của Ảo Ảnh Tận Thế [#406](https://github.com/moesnow/March7thAssistant/issues/406) 

## v2.7.0

### Tính năng mới
- Hỗ trợ "Sunday", "Lingsha"
- Hỗ trợ Ảo Ảnh Tận Thế [#397](https://github.com/moesnow/March7thAssistant/pull/397) 
- Hỗ trợ tự chạy sau khi bật máy (Cài đặt — Khác)
- Chế độ lặp mỗi lần khởi động sẽ tải lại tệp cấu hình
- Thêm tùy chọn "Chụp màn hình trên nhiều màn hình" (Cài đặt — Khác) [#392](https://github.com/moesnow/March7thAssistant/pull/392) 
- Hỗ trợ tự lấy đường dẫn game cài qua launcher miHoYo
- Tối ưu thông báo lỗi khi thiếu chương trình chính

### Sửa lỗi
- "Nhiệm vụ hằng ngày" bị xóa sai mỗi lần khởi động
- Trạng thái "Tự động hội thoại" không thay đổi và tốc độ quá chậm
- Giảm ngưỡng khớp ảnh đại diện nhân vật [#356](https://github.com/moesnow/March7thAssistant/issues/356)

## v2.6.3

### Tính năng mới
- Hỗ trợ ải và nhân vật mới của phiên bản 2.6 (Rappa)
- Mục cấu hình "Tên phó bản" hỗ trợ nhập thủ công
- Hỗ trợ tự thử lại sau khi khiêu chiến thất bại do gục [#385](https://github.com/moesnow/March7thAssistant/pull/385)
- Hỗ trợ tự dùng hàng loạt mã đổi quà (Hộp công cụ)
- "Lịch sử Bước Nhảy" hỗ trợ "Cập nhật dữ liệu đầy đủ" (dùng để sửa dữ liệu Bước Nhảy sai)
- Chế độ lặp hỗ trợ "Theo Sức Mạnh Khai Phá" (chế độ cũ) và "Lịch hẹn giờ" (giờ chỉ định)
- Hỗ trợ cách thông báo "Server酱3" [#377](https://github.com/moesnow/March7thAssistant/pull/377)

### Sửa lỗi
- Đổi API Lịch sử Bước Nhảy
- Sửa tệp cấu hình thủ công bị giao diện đồ họa ghi đè [#341](https://github.com/moesnow/March7thAssistant/issues/341) [#379](https://github.com/moesnow/March7thAssistant/issues/379)
- Cửa sổ game ở màn hình phụ của hệ nhiều màn hình thì ảnh chụp đen hoàn toàn hoặc lệch tọa độ [#378](https://github.com/moesnow/March7thAssistant/pull/378) [#384](https://github.com/moesnow/March7thAssistant/pull/384)
- Ở chủ đề tối, lần đầu khởi động chương trình thì màu nền danh sách tài khoản bất thường
- Có sự kiện 「花藏繁生」 nhưng chưa bật thì rơi vào vòng lặp vô hạn

## v2.5.4

### Tính năng mới
- Hỗ trợ ải mới của phiên bản 2.5
- Làm lại chức năng hỗ trợ (hỗ trợ chỉ định nhân vật cụ thể của bạn bè cụ thể và hỗ trợ dùng cho Chiết Xuất Phụ Kiện Vị Diện, cần cấu hình lại)
- Hỗ trợ "Jade", "Jiaoqiu", "Feixiao", "Moze"
- Hỗ trợ máy chủ Bilibili khởi động xong tự bấm "Đăng nhập" [#321](https://github.com/moesnow/March7thAssistant/discussions/321)
- "Sau khi hoàn thành nhiệm vụ" thêm tùy chọn "Khởi động lại"

### Sửa lỗi
- Nhận diện OCR một số chữ bất thường
- Kiểm tra tự động đăng nhập bất thường [#336](https://github.com/moesnow/March7thAssistant/issues/336)
- Chức năng hỗ trợ bất thường trên màn hình độ phân giải cao [#329](https://github.com/moesnow/March7thAssistant/issues/329)
- Sửa Đài Hoa Nhân Tạo (Đỏ) lệch dòng [#328](https://github.com/moesnow/March7thAssistant/issues/328)
- Kéo dài thời gian Ánh Sáng Kho Báu chờ tải cảnh [#322](https://github.com/moesnow/March7thAssistant/issues/322)
- Tối ưu logic bắt đầu khiêu chiến của Chiết Xuất Phụ Kiện Vị Diện [#325](https://github.com/moesnow/March7thAssistant/issues/325)
- Tối ưu thông báo lỗi "Khởi động thất bại"

## v2.4.0

### Tính năng mới
- Hỗ trợ Vũ Trụ Sai Phân và Chiết Xuất Phụ Kiện Vị Diện
- Hỗ trợ ải "Nụ Trí Thức • Nhà Hát Lớn Penacony"
- Hỗ trợ "Yunli", "March 7th (Số Ảo)", "Nhà Khai Phá (Số Ảo)"
- Feishu hỗ trợ gửi ảnh chụp [#310](https://github.com/moesnow/March7thAssistant/pull/310)

### Sửa lỗi
- Lỗi kẹt ở trang hợp thành nguyên liệu bản mới [#231](https://github.com/moesnow/March7thAssistant/issues/231)

## v2.3.0

### Tính năng mới
- Thích ứng lối vào mới của Vũ Trụ Mô Phỏng (cần mở khóa Vũ Trụ Sai Phân trước)
- Hỗ trợ ải mới của phiên bản 2.3 [#277](https://github.com/moesnow/March7thAssistant/pull/277)
- Hỗ trợ máy chủ Bilibili [#269](https://github.com/moesnow/March7thAssistant/pull/269)
- Hỗ trợ thao tác tài khoản máy chủ quốc tế [#268](https://github.com/moesnow/March7thAssistant/pull/268)
- Hỗ trợ Ánh Sáng Kho Báu và chọn nhân vật hỗ trợ "Firefly"
- Hỗ trợ xác định đường dẫn cài đặt mặc định của launcher miHoYo

### Sửa lỗi
- Hỗ trợ vào đúng giao diện bản đồ khi đang ở sa bàn thành phố
- Cửa sổ sau khi Hồi Ức Hỗn Độn làm mới có khả năng gây thất bại
- Lỗi PAC [#276](https://github.com/moesnow/March7thAssistant/pull/276)

## v2.2.0

### Tính năng mới
- Hỗ trợ ải mới của phiên bản 2.2
- Hỗ trợ Ánh Sáng Kho Báu và chọn nhân vật hỗ trợ "Aventurine" và "Robin"
- Hỗ trợ cấu hình Vận Mệnh và độ khó của Vũ Trụ Mô Phỏng trong cài đặt [#223](https://github.com/moesnow/March7thAssistant/pull/223)
- Hỗ trợ cấu hình tùy chọn mua của càn quét bản đồ trong cài đặt [#238](https://github.com/moesnow/March7thAssistant/pull/238)
- Cài đặt thêm chức năng quản lý nhiều tài khoản [#224](https://github.com/moesnow/March7thAssistant/pull/224)
- Hỗ trợ thử tự động đăng nhập khi đăng nhập hết hạn [#237](https://github.com/moesnow/March7thAssistant/pull/237)
- Mặc định lưu ảnh mẫu vào bộ nhớ đệm [#244](https://github.com/moesnow/March7thAssistant/pull/244)
- Lịch sử Bước Nhảy thêm nút "Xóa"
- Thích ứng kiểu mới của giao diện nhân vật hỗ trợ

### Sửa lỗi
- Không chuyển được sang giao diện "Thị thực du hành" và "Ủy thác" [#247](https://github.com/moesnow/March7thAssistant/pull/247)
- Một số nhân vật khai chiến thất bại trong kỳ Kể Chuyện Hư Cấu mới nhất [#242](https://github.com/moesnow/March7thAssistant/pull/242)
- Không nhận được phần thưởng "Hỗ trợ" và 「巡星之礼」
- Trong trường hợp đặc biệt Lịch sử Bước Nhảy không hiển thị bình thường và văng

## v2.1.1

### Tính năng mới
- Tự động hội thoại thích ứng giao diện tay cầm [#208](https://github.com/moesnow/March7thAssistant/pull/208)
- Cách thông báo Telegram hỗ trợ cấu hình proxy hoặc dùng PAC [#219](https://github.com/moesnow/March7thAssistant/pull/219) [#222](https://github.com/moesnow/March7thAssistant/pull/222)
- Cách thông báo email hỗ trợ outlook [#220](https://github.com/moesnow/March7thAssistant/pull/220)

### Sửa lỗi
- Chạy càn quét bản đồ từ mã nguồn [#211](https://github.com/moesnow/March7thAssistant/pull/211)
- Nhận diện OCR một số chữ bất thường

## v2.1.0

### Tính năng mới
- Hỗ trợ phó bản và sự kiện mới của 2.1
- Phần thưởng Ủy thác đổi thành nhận một chạm
- "Đài Hoa Nhân Tạo (Đỏ)" đổi sang tìm theo địa điểm
- Gộp công tắc các sự kiện điểm danh
- Hỗ trợ Ánh Sáng Kho Báu và chọn nhân vật hỗ trợ "Acheron" và "Gallagher"

### Sửa lỗi
- Chấm đỏ khiến Ánh Sáng Kho Báu phán đoán phòng thứ hai thất bại
- Nhiệm vụ hợp thành không hoàn thành được do giao diện thay đổi
- "Đài Hoa Nhân Tạo (Đỏ)" tương thích ngược

## v2.0.7

### Tính năng mới
- Hỗ trợ tùy chỉnh định dạng thông báo đẩy
- Hồi Ức Hỗn Độn phát hiện nhân vật gục thì tự thử lại
- Tối ưu một số logic chạy
- Chạy toàn bộ kết thúc thì đẩy Sức Mạnh Khai Phá còn lại và thời gian hồi đầy dự kiến (khi chưa bật lặp) [#197](https://github.com/moesnow/March7thAssistant/pull/197)

### Sửa lỗi
- Bấm biểu tượng trên menu điện thoại bất thường

## v2.0.6

### Tính năng mới
- Hỗ trợ tùy chỉnh số Thiết Bị Kết Nối hợp thành mỗi ngày [#165](https://github.com/moesnow/March7thAssistant/pull/165)
- Thêm nút xem nhanh nhật ký [#150](https://github.com/moesnow/March7thAssistant/pull/150)
- Trước khi Tiêu thể lực trong "Chạy toàn bộ" thêm một lần "Kiểm tra phần thưởng Ủy thác" [#171](https://github.com/moesnow/March7thAssistant/pull/171)

### Sửa lỗi
- Giảm tốc độ cuộn khi tìm phó bản
- Một số người dùng báo lỗi "'cmd' is not recognized as an internal or external command..." khiến không khởi động được game
- Phán đoán trạng thái toàn màn hình bất thường ở một số độ phân giải [#183](https://github.com/moesnow/March7thAssistant/pull/183)

### Khác
- Bấm khởi động nhanh Vũ Trụ Mô Phỏng ở trang chủ giờ cũng sẽ nhận phần thưởng tuần
- Gỡ các nút như cập nhật càn quét bản đồ và Vũ Trụ Mô Phỏng trong cài đặt (hãy chạy các chức năng tương ứng từ trang chủ)

## v2.0.5

### Tính năng mới
- "Sau khi hoàn thành nhiệm vụ" thêm tùy chọn "Đăng xuất"
- Hộp công cụ thêm mở khóa FPS [#161](https://github.com/moesnow/March7thAssistant/pull/161)
- Tùy chọn "Bật tự đổi độ phân giải" đổi thành "Bật tự đổi độ phân giải và tắt Auto HDR" [#156](https://github.com/moesnow/March7thAssistant/pull/156)
- Thêm cách thông báo [OneBot](https://onebot.dev) (bot QQ)
- Cách thông báo ứng dụng WeCom hỗ trợ gửi ảnh

### Sửa lỗi
- Trong một số trường hợp mở khóa FPS thất bại
- Trong một số trường hợp không gửi được thông báo gotify
- Biểu tượng theo dõi nhiệm vụ khiến giao diện bản đồ không nhận diện được
- Nhiều chấm đỏ khiến Vũ Trụ Mô Phỏng nhận phần thưởng tuần thất bại
- Mở khóa nhanh hoạt ảnh hướng dẫn khiến Kể Chuyện Hư Cấu bất thường
- Nền March 7th ở trang chủ bị mờ khi tỉ lệ co giãn cao
- Một launcher sửa mục registry độ phân giải khiến đọc registry bị lỗi

## v2.0.4

### Tính năng mới
- Xuất Lịch sử Bước Nhảy và phân tích đơn giản (hỗ trợ nhập và xuất định dạng dữ liệu [SRGF](https://uigf.org/zh/standards/srgf.html))
- Hỗ trợ Ánh Sáng Kho Báu và chọn nhân vật hỗ trợ "Sparkle"

### Sửa lỗi
- Tình huống đặc biệt khiến tải xuống thất bại

## v2.0.3

### Tính năng mới
- Hỗ trợ mọi hình nền điện thoại
- "Tự động cốt truyện" đổi tên thành "Tự động hội thoại"
- Tên phó bản thêm tùy chọn "Không (bỏ qua)"
- Hỗ trợ độ phân giải 16:9 lớn hơn hoặc bằng 1920*1080 (tính năng thử nghiệm)

### Sửa lỗi
- Phán đoán giao diện bản đồ thất bại
- "Tự đổi độ phân giải" mất hiệu lực
- Tắt tùy chọn "Bật tự đổi độ phân giải" khiến không khởi động được game

## v2.0.2

### Tính năng mới
- Tối ưu giao diện xếp đội
- Một số module trang chủ hỗ trợ nhiều tùy chọn (càn quét bản đồ, Vũ Trụ Mô Phỏng, Ánh Sáng Kho Báu)
- Hỗ trợ đặt lại tệp cấu hình của càn quét bản đồ và Vũ Trụ Mô Phỏng
- Thêm tùy chọn "Giờ làm mới game", "Bật tự đổi độ phân giải", "Bật tự cấu hình đường dẫn game"
- Một số giao diện hỗ trợ kết nối lại khi mất mạng

### Sửa lỗi
- Hỗ trợ nhận diện giao diện bản đồ 3D
- Thích ứng cửa sổ mới khi vào lần đầu sau khi Hồi Ức Hỗn Độn làm mới

## v2.0.1

### Tính năng mới
- Thêm chức năng "Tự phân giải Di Vật 4 sao trở xuống" sau khi hoàn thành phó bản Di Vật (mặc định tắt)
- Thêm chức năng "Tự động cốt truyện" (bật trong hộp công cụ ở thanh bên)
- Thêm nút "Khởi động game" (bạn có thể dùng trợ lý như một launcher)
- Hỗ trợ tự đổi độ phân giải, và khôi phục độ phân giải gốc sau khi khởi động game
- Hỗ trợ cách thông báo tùy chỉnh [#136](https://github.com/moesnow/March7thAssistant/pull/136)

### Sửa lỗi
- Chương trình cập nhật chép đè thất bại
- Ở trạng thái bất thường Dư Âm Chiến Đấu không đánh đủ 3 lần
- Đường dẫn có dấu cách khiến cập nhật nhảy sang trình duyệt
- Chương trình cập nhật xóa nhầm thư mục Fhoe-Rail\map (gặp vấn đề này thì tự bấm cập nhật riêng một lần là được)

## v2.0.0

### Tính năng mới
- Hỗ trợ ải mới của phiên bản 2.0
- Hỗ trợ ải "mở khóa sớm có thời hạn"
- Hỗ trợ chọn "Khu vực ưu tiên của Đài Hoa Nhân Tạo (Vàng)"
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Dr. Ratio", "Black Swan", "Misha"

### Sửa lỗi
- Nhận diện OCR ải 「焦炙之形」 bất thường trên một số máy
- Giảm yêu cầu ngưỡng của "Đài Hoa Nhân Tạo (Đỏ)"
- Nguyên liệu hợp thành của "Dùng 「Máy Hợp Thành Vạn Năng」 1 lần" đổi thành 「微光原核」
- Chuyển sang "Ký Ức" bất thường sau khi cập nhật phiên bản
- Chuyển sang "Ánh Sáng Kho Báu" bất thường sau khi cập nhật phiên bản
- Sự kiện điểm danh đọc ảnh thất bại

## v1.7.7

### Tính năng mới
- SMTP hỗ trợ gửi ảnh chụp [#114](https://github.com/moesnow/March7thAssistant/pull/114)
- Hỗ trợ cách thông báo gotify [#112](https://github.com/moesnow/March7thAssistant/pull/112)
- Thêm tùy chọn "Bật dùng nhân vật hỗ trợ" (mặc định bật) [#121](https://github.com/moesnow/March7thAssistant/issues/121)
- Sửa giải thích "Nhân vật hỗ trợ của bạn bè chỉ định" (điền tên người dùng hay UID đều được)

### Sửa lỗi
- Mở nhiều phiên Remote Desktop sẽ chấm dứt nhầm tiến trình game của người dùng khác [#113](https://github.com/moesnow/March7thAssistant/pull/113) [#35](https://github.com/moesnow/March7thAssistant/issues/35)
- Nhận diện OCR một số chữ bất thường (như vấn đề liên quan Đài Hoa Nhân Tạo của RapidOCR)
- Đường dẫn có ngoặc Tiếng Anh khiến giải nén thất bại
- Vũ Trụ Mô Phỏng hoàn thành xong không nhận được phần thưởng

## v1.7.6

### Tính năng mới
- Hỗ trợ các sự kiện 「花藏繁生」, 「异器盈界」, Planar Fissure (mặc định tắt)

## v1.7.5

### Tính năng mới
- Hỗ trợ Kể Chuyện Hư Cấu (phạm vi ải mặc định 3-4)

## v1.7.4

### Tính năng mới
- Hỗ trợ tải gói đầy đủ khi cập nhật (mặc định bật, Cài đặt → Giới thiệu)
- Hỗ trợ tham gia kênh cập nhật bản xem trước (Cài đặt → Giới thiệu)
- Khi cập nhật hỗ trợ gọi aria2 để tải đa luồng (nhanh hơn đồng thời giảm tình trạng gián đoạn tải)
- Khi cập nhật không dùng thư mục tạm của hệ thống nữa (tiện thêm vào danh sách trắng của phần mềm diệt virus [#86](https://github.com/moesnow/March7thAssistant/discussions/86#discussioncomment-7966897))

### Sửa lỗi
- Khiêu chiến lặp phó bản chạy bất thường

## v1.7.3

### Tính năng mới
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Argenti"
- Hỗ trợ tắt "Bật kiểm tra tự động chiến đấu" (Cài đặt → Phím)
- Thời gian "Kiểm tra tự động chiến đấu" đổi thành không giới hạn (sửa tạm [#96](https://github.com/moesnow/March7thAssistant/pull/96))

### Sửa lỗi
- Sảnh Đường Lãng Quên đổi đội xong không đổi thứ tự dùng Bí kỹ
- Sảnh Đường Lãng Quên khiêu chiến thất bại thì thử khiêu chiến tầng tiếp theo

## v1.7.2

### Tính năng mới
- Hỗ trợ tắt Huấn luyện hằng ngày (có thể kết hợp chạy Vũ Trụ Mô Phỏng mỗi ngày một lần để đạt 500 điểm hoạt động)
- Hỗ trợ Dư Âm Chiến Đấu mới 「蛀星的旧靥」
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Ruan Mei"

### Sửa lỗi
- Dịch chuyển tới Sảnh Đường Lãng Quên có xác suất nhỏ bấm nhầm vào biểu tượng Tín Dụng [#91](https://github.com/moesnow/March7thAssistant/pull/91)

## v1.7.1


### Sửa lỗi
- Càn quét bản đồ và Vũ Trụ Mô Phỏng chạy bất thường

## v1.7.0

### Tính năng mới
- Thích ứng nhiệm vụ mới của Huấn luyện hằng ngày
- Thích ứng giao diện mới của Hồi Ức Hỗn Độn (sau khi thông quan tầng 7 lần đầu cần tự hoàn thành hoạt ảnh hướng dẫn)
- Giao diện chọn nhân vật của Hồi Ức Hỗn Độn hỗ trợ cuộn để tìm
- Hồi Ức Hỗn Độn khiêu chiến thất bại thì tự đổi đội
- Phạm vi ải mặc định của Hồi Ức Hỗn Độn đổi thành 7-12
- Số đội hỗ trợ đổi thành 3-7
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Hanya" và "Xueyi"
- Cấu hình mặc định của thông báo DingTalk thêm tham số secret

### Sửa lỗi
- Hồi Ức Hỗn Độn hoàn thành xong nhận phần thưởng thất bại

## v1.6.9

### Tính năng mới
- Thích ứng việc tầng 1-5 của Hồi Ức Hỗn Độn đổi thành một BOSS duy nhất

### Sửa lỗi
- Thiếu độ trễ sau khi cuộn khiến vị trí nhận diện của một số giao diện bị lệch (lần nữa)
- Gỡ một phần mã kiểm thử

## v1.6.8


### Sửa lỗi
- Sai tên cấu hình tần suất chạy Vũ Trụ Mô Phỏng

## v1.6.7

### Tính năng mới
- Hỗ trợ Sức Mạnh Khai Phá ưu tiên hợp thành Thiết Bị Kết Nối (mặc định tắt)
- Vũ Trụ Mô Phỏng hỗ trợ đổi tần suất chạy (mặc định mỗi tuần một lần)

### Sửa lỗi
- Thiếu độ trễ sau khi cuộn khiến vị trí nhận diện của một số giao diện bị lệch

## v1.6.6

### Tính năng mới
- Hỗ trợ chạy riêng nhiệm vụ "Huấn luyện hằng ngày" và "Tiêu thể lực"
- Trước khi cập nhật Fhoe-Rail sẽ tự xóa thư mục map cũ

### Sửa lỗi
- Tự lưu đội hình khiến "Ký Ức" và "Hồi Ức Hỗn Độn" không chạy bình thường
- Tên một số phó bản có chữ hiếm thỉnh thoảng nhận diện sai

## v1.6.5

### Tính năng mới
- Hỗ trợ chạy Vũ Trụ Mô Phỏng ở chế độ tích hợp (mặc định)
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Topaz & Numby", "Guinaifen" và "Huohuo"
- Thêm phó bản 「幽府之形」 và 「幽冥之径」
- Hỗ trợ trường hợp thể lực Đài Hoa Nhân Tạo dưới 60 [#31](https://github.com/moesnow/March7thAssistant/pull/31)
- Hỗ trợ lấy đường dẫn game từ lối tắt trong "Start Menu" [#29](https://github.com/moesnow/March7thAssistant/pull/29)

### Sửa lỗi
- Tự lấy đường dẫn game từ launcher
- Logic thử lại sai sau khi chọn "Dùng vật phẩm tiêu hao" thất bại [#41](https://github.com/moesnow/March7thAssistant/pull/41)

## v1.6.4

### Tính năng mới
- Hỗ trợ tùy chỉnh số lần chạy Vũ Trụ Mô Phỏng mỗi tuần
- Hỗ trợ hoàn thành "Thông quan 1 khu vực của 「Vũ Trụ Mô Phỏng」 (thế giới bất kỳ)"
- Thêm kiểm tra tính toàn vẹn của Vũ Trụ Mô Phỏng [#27](https://github.com/moesnow/March7thAssistant/pull/27)
- Hỗ trợ "Nhà Khai Phá (Caelus) • Hủy Diệt" và "Nhà Khai Phá (Caelus) • Bảo Hộ" [#26](https://github.com/moesnow/March7thAssistant/pull/26)

### Sửa lỗi
- Sửa lỗi "Thoát game thất bại" (hoàn tác thay đổi thử nghiệm)

## v1.6.3

### Tính năng mới
- Hỗ trợ hoàn thành một phần Huấn luyện hằng ngày qua "Dùng thử Himeko" (thử nghiệm)
- Hỗ trợ hoàn thành một phần Huấn luyện hằng ngày qua "Ký Ức I" (thử nghiệm)
- Được Python 3.12.0 hỗ trợ mạnh mẽ
- Thích ứng các thay đổi mới nhất của Fhoe-Rail

### Sửa lỗi
- Sửa "Thời gian chờ" thành số thập phân khiến giao diện đồ họa crash khi khởi động
- Không nhận được phần thưởng ngày cuối của 「巡光之礼」 và 「巡星之礼」
### Khác
- Tối ưu độ ổn định của các chức năng hiện có
- Giờ chỉ dừng tiến trình game của người dùng hiện tại (thử nghiệm)

## v1.6.2

### Tính năng mới
- Hỗ trợ dùng "Sức Mạnh Khai Phá Dự Bị" và "Nhiên Liệu"
- Hỗ trợ nhận phần thưởng sự kiện 「巡光之礼」
- go-cqhttp hỗ trợ gửi ảnh chụp [#21](https://github.com/moesnow/March7thAssistant/pull/21)

### Sửa lỗi
- Có xác suất cực nhỏ nhận diện Sức Mạnh Khai Phá thành chữ "米"
### Khác
- Gỡ các mục cấu hình power_total, dispatch_count, ocr_path
- Trước khi dùng vật phẩm tiêu hao sẽ lọc theo loại trước để tránh túi đồ quá nhiều vật phẩm
- Nâng cấp [PaddleOCR-json_v.1.3.1](https://github.com/hiroi-sora/PaddleOCR-json/releases/tag/v1.3.1), tương thích Win7 x64
- Hỗ trợ [RapidOCR-json_v0.2.0](https://github.com/hiroi-sora/RapidOCR-json/releases/download/v0.2.0/RapidOCR-json_v0.2.0.7z), tương thích CPU không có tập lệnh AVX (tự xác định)

## v1.6.1

### Tính năng mới
- Cài sẵn "Tên phó bản" (kèm giải thích)
- Hỗ trợ "Jingliu" và "Nhà Khai Phá (Stelle) • Hủy Diệt"
- Hỗ trợ nhận phần thưởng sự kiện 「巡星之礼」
- Hỗ trợ nhận diện giao diện "Mở Vinh Dự Vô Danh"

### Sửa lỗi
- Thông báo PushPlus [#14](https://github.com/moesnow/March7thAssistant/pull/14)
### Khác
- Hỗ trợ xác định trạng thái hình nền điện thoại
- Hỗ trợ xác định đã mua 「无名客的荣勋」 chưa
- Cấu hình đội đổi sang vào từ giao diện điện thoại thay vì phím

## v1.6.0

### Tính năng mới
- Hoàn thành Hồi Ức Hỗn Độn xong tự nhận phần thưởng Ngọc Ánh Sao
- Hỗ trợ chạy càn quét bản đồ ở chế độ tích hợp (mặc định)
- Giao diện đồ họa thêm chức năng kiểm tra thông báo đẩy
- Bổ sung đầy đủ các mục cấu hình cần cho phần lớn cách thông báo (khuyên dùng Bark, Server酱, email Smtp)
- Hỗ trợ lấy đường dẫn game từ launcher chính thức [#10](https://github.com/moesnow/March7thAssistant/pull/10)

### Sửa lỗi
- Windows Terminal bản mới báo "Lỗi 2147942402 (0x80070002)" [#12](https://github.com/moesnow/March7thAssistant/pull/12)
- Máy cấu hình thấp thỉnh thoảng kiểm tra trạng thái Ủy thác bất thường
- Tối ưu thông báo lỗi "Đã xảy ra lỗi: None"
- Bật cài đặt hệ thống "Hiển thị màu nhấn" khiến giao diện đồ họa hiển thị bất thường [#11](https://github.com/moesnow/March7thAssistant/pull/11)
### Khác
- Dùng đa luồng rút ngắn đáng kể thời gian tải giao diện đồ họa [#11](https://github.com/moesnow/March7thAssistant/pull/11)
- Tối ưu kiểm tra phiên bản Python và cài đặt phụ thuộc
- Tích hợp sẵn "Hướng dẫn sử dụng", bản web hiển thị đẹp hơn

## v1.5.0

### Tính năng mới
- Tối ưu cách hiển thị "Tên phó bản", "Huấn luyện hôm nay" trong giao diện đồ họa
- Thử hỗ trợ màn hình khởi động máy chủ quốc tế (Tiếng Trung giản thể)
- Gộp các chức năng như "Thoát game", "Tự tắt máy" thành "Sau khi hoàn thành nhiệm vụ", mặc định "Không"
- Chạy lặp khởi động lúc 4 giờ giờ sẽ trễ ngẫu nhiên 0-10 phút mới chạy

### Sửa lỗi
- Khi cập nhật không tự đóng giao diện đồ họa (tệp bị chiếm khiến cập nhật thất bại)
- Thư mục làm việc không đúng nên không chạy được (thường gặp khi dùng Task Scheduler)
### Khác
- Tự đo tốc độ và chọn nguồn mirror nhanh nhất
- Giờ chức năng "Hết thời gian" có thể buộc dừng đúng các nhiệm vụ con "Càn quét bản đồ", "Vũ Trụ Mô Phỏng"
- Ưu tiên dùng Windows Terminal thay vì conhost
- Ngừng dùng các mục cài đặt như "python_path", "pip_mirror", "github_mirror"

## v1.4.2

### Tính năng mới
- Tích hợp dự án tự động càn quét bản đồ [Fhoe-Rail](https://github.com/linruowuyin/Fhoe-Rail), hỗ trợ cập nhật riêng trong giao diện cài đặt, hoan nghênh tặng tác giả một Star
- Điều chỉnh cấu trúc thư mục, khuyên tự cập nhật thủ công lần này, cập nhật tự động sẽ không gỡ các tệp không còn dùng

## v1.4.1.1


### Sửa lỗi
- Thỉnh thoảng không nhận được thẻ tháng
- Tự lấy đường dẫn Python từ biến môi trường thất bại
- Vấn đề thông báo pushplus (lần nữa)

## v1.4.1

### Tính năng mới
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Fu Xuan" và "Lynx"
- Thêm tùy chọn để bật tắt huấn luyện "Hoàn thành 1 lần 「Sảnh Đường Lãng Quên」" (mặc định tắt)
- Hỗ trợ phát âm báo sau khi hoàn thành nhiệm vụ (mặc định tắt)
- Hỗ trợ thông báo gốc Windows (mặc định bật)
- Tối ưu một số thông báo lỗi

### Sửa lỗi
- Càn quét bản đồ bản gốc khởi động báo lỗi
- Vấn đề thông báo pushplus

## v1.4.0

### Tính năng mới
- Hỗ trợ tự tắt máy sau khi hoàn thành nhiệm vụ (mặc định tắt)
- Tối ưu thanh điều hướng giao diện đồ họa
- Giao diện đồ họa hỗ trợ chế độ tối

### Sửa lỗi
- Kéo dài thời gian chờ sau khi bấm dịch chuyển tới phó bản

## v1.3.5

### Tính năng mới
- Hỗ trợ đổi phím Bí kỹ trong giao diện đồ họa [#4](https://github.com/moesnow/March7thAssistant/pull/4)
- Hỗ trợ nhập tệp cấu hình trong giao diện đồ họa [#4](https://github.com/moesnow/March7thAssistant/pull/4)
- Hỗ trợ dùng nhân vật hỗ trợ của bạn bè chỉ định [#5](https://github.com/moesnow/March7thAssistant/pull/5)
- Quá trình tải xuống hỗ trợ hiển thị thanh tiến độ

### Sửa lỗi
- Đổi hình nền điện thoại khiến kiểm tra Ủy thác thất bại

## v1.3.4.2

### Tính năng mới
- Tệp cấu hình thêm mục đổi phím Bí kỹ [#3](https://github.com/moesnow/March7thAssistant/pull/3)

### Sửa lỗi
- Banner sự kiện Planar Fissure khiến không tự vào được văn phòng Herta
- Ẩn mục cài đặt "Sức Mạnh Khai Phá cần cho phó bản" trong giao diện đồ họa để tránh sửa nhầm
- Thử giải quyết việc kẹt ở nhiệm vụ hằng ngày "Hoàn thành 1 lần 「Sảnh Đường Lãng Quên」"
- Thử giải quyết việc tự động chiến đấu không tự bật

## v1.3.4.1


### Sửa lỗi
- Đổi lệnh powershell sang chạy bằng cmd
- Một số vấn đề khi tự cài Python, giờ đã cài bình thường được (thử nghiệm)

## v1.3.4

### Tính năng mới
- Hỗ trợ Sảnh Đường Lãng Quên và chọn nhân vật hỗ trợ "Dan Heng • Imbibitor Lunae"
- Hỗ trợ mở giao diện đồ họa bản gốc của Vũ Trụ Mô Phỏng và càn quét bản đồ trong cài đặt (dùng để cài Vận Mệnh...)
- Hỗ trợ tự tải và cài Python, PaddleOCR-json (thử nghiệm)
- Tối ưu chức năng cập nhật của Trợ lý March 7th và Vũ Trụ Mô Phỏng (thử nghiệm)

### Sửa lỗi
- Chạy game ở chế độ cửa sổ dưới độ phân giải không phải 4K khiến chức năng bất thường

## v1.3.3.1

### Tính năng mới
- Hỗ trợ tự kiểm tra và lưu đường dẫn game sau khi game khởi động
- Cập nhật câu hỏi thường gặp (FAQ)

## v1.3.3

### Tính năng mới
- Hỗ trợ cài đặt có nhận phần thưởng Vinh Dự Vô Danh không (mặc định tắt)
- Thêm nhiều kiểm tra lỗi hơn
- Cập nhật câu hỏi thường gặp (FAQ)

## v1.3.2

### Tính năng mới
- Hỗ trợ tự bật "Tự động chiến đấu"
- Hỗ trợ nhận diện trạng thái chạy của càn quét bản đồ và Vũ Trụ Mô Phỏng
- Hỗ trợ nhận diện việc cần khởi động lại do game cập nhật
- Hỗ trợ khởi động game khi launcher chính thức đang mở
- Script của càn quét bản đồ và Vũ Trụ Mô Phỏng gặp lỗi giờ sẽ dừng ngay

### Sửa lỗi
- Chạy nhiệm vụ xong mà giao diện đồ họa chưa đóng, sửa cấu hình khiến thời gian và trạng thái hằng ngày bị ghi đè
- Khởi động game xong không ở giao diện chính thì bị xác định khởi động thất bại (giờ hỗ trợ mọi giao diện đã biết)

## v1.3.1

### Tính năng mới
- Hỗ trợ "Nhận phần thưởng nhập vai" của Vũ Trụ Mô Phỏng, bật trong cài đặt, mặc định tắt
- Hỗ trợ cập nhật riêng phiên bản Vũ Trụ Mô Phỏng (thử nghiệm)
- Giao diện đồ họa hỗ trợ tự cập nhật phiên bản (thử nghiệm)
- Giao diện đồ họa hỗ trợ kiểm tra cập nhật thủ công
- Giao diện đồ họa thêm các trang con như "Nhật ký cập nhật", "Câu hỏi thường gặp"

### Sửa lỗi
- Tối ưu ảnh chụp thông báo sau khi Vũ Trụ Mô Phỏng hoàn thành

## v1.3.0.2

### Tính năng mới
- Khôi phục tùy chọn dùng nhân vật hỗ trợ (borrow_character_enable) đã gỡ trong v1.3.0
- Tên phó bản đặt là "Không" nghĩa là dù có nhiệm vụ huấn luyện tương ứng cũng sẽ không làm

### Sửa lỗi
- v1.3.0 kiểm tra số sao Hồi Ức Hỗn Độn bất thường

## v1.3.0.1


### Sửa lỗi
- v1.3.0 tệp cấu hình tạo qua giao diện đồ họa không đúng

## v1.3.0

### Tính năng mới
- Hỗ trợ nhận diện nội dung Huấn luyện hằng ngày và thử hoàn thành, thay vì làm hết một lượt [Bấm xem nhiệm vụ được hỗ trợ](https://github.com/moesnow/March7thAssistant#%E6%AF%8F%E6%97%A5%E5%AE%9E%E8%AE%AD)
- Thêm tùy chọn mỗi tuần ưu tiên hoàn thành ba lần 「Dư Âm Chiến Đấu」 (mặc định tắt)
- Tên phó bản (instance_names) đổi sang cài riêng theo loại phó bản, đồng thời cũng dùng cho nhiệm vụ huấn luyện "Hoàn thành 1 lần xxx"
- Gỡ các tùy chọn cấu hình "Dùng nhân vật hỗ trợ", "Bắt buộc dùng nhân vật hỗ trợ", "Bật chụp ảnh hằng ngày" và "Bật hợp thành/dùng nguyên liệu/vật phẩm tiêu hao hằng ngày"
- Trước khi chạy Vũ Trụ Mô Phỏng hằng tuần sẽ kiểm tra một lượt các phần thưởng có thể nhận

### Sửa lỗi
- Thử giải quyết việc nhận diện tên phó bản thất bại với xác suất thấp
- Giải quyết triệt để việc kiểm tra Huấn luyện hằng ngày đã hoàn thành hết chưa không đáng tin

## v1.2.6

### Tính năng mới
- Hỗ trợ thêm loại phó bản: Hang Động Xâm Thực, Hư Ảnh Ngưng Đọng, Đài Hoa Nhân Tạo (Vàng), Đài Hoa Nhân Tạo (Đỏ)
- Chức năng chụp ảnh màn hình trong cài đặt hỗ trợ nhận diện chữ OCR, có thể dùng để sao chép tên phó bản

## v1.2.5

### Tính năng mới
- Tích hợp lệnh càn quét bản đồ


### Sửa lỗi
- Sức Mạnh Khai Phá thỉnh thoảng nhận diện thành "1240" thay vì "/240"
- Kiểm tra Huấn luyện hằng ngày đã hoàn thành hết chưa thất bại

## v1.2.4

### Tính năng mới
- Giao diện đồ họa hỗ trợ hiển thị nhật ký cập nhật
- Cập nhật Vũ Trụ Mô Phỏng [Auto_Simulated_Universe  v5.30](https://github.com/CHNZYX/Auto_Simulated_Universe/tree/f17c5db33a42d7f6e6204cb3e6e83ec2fd208e5e)


### Sửa lỗi
- Các bất thường do nhiều thay đổi UI của phiên bản 1.3

## v1.2.3

### Tính năng mới
- Hồi Ức Hỗn Độn hỗ trợ kiểm tra số sao mỗi ải
- Tên phó bản hỗ trợ viết tắt, ví dụ 【睿治之径】


### Sửa lỗi
- Thỉnh thoảng bấm quá nhanh khiến nhận phần thưởng huấn luyện thất bại
- Chuột ở góc trên trái màn hình kích hoạt chính sách an toàn khiến bấm mất tác dụng
- Thỉnh thoảng chuyển giao diện quá chậm khiến vị trí bấm nhận diện vật phẩm tiêu hao bị lệch
- Ảnh mẫu kiểm tra phần thưởng Vinh Dự Vô Danh bị sai
- Giảm một số yêu cầu ngưỡng, tăng tỉ lệ thao tác thành công
- Gỡ một số kiểm tra giao diện thừa, tăng tốc độ

## v1.2.2

### Features
- feat: add Bailu and Kafka
Thích ứng Bailu và Kafka
- feat: forgottenhall support melee character
Hồi Ức Hỗn Độn hỗ trợ nhân vật cận chiến khai chiến
- feat: add take_screenshot to gui
Cài đặt giao diện đồ họa thêm chức năng chụp ảnh màn hình
- feat: add check update to gui
Giao diện đồ họa kiểm tra cập nhật khi khởi động
- feat: add tip when start

### Fixes
- fix: use consumables when repeat
Hiệu ứng vật phẩm tiêu hao chưa hết khiến không dùng được
- fix: check_update option not available
Công tắc kiểm tra cập nhật không dùng được
- fix: avoid trailblaze_power overflow
Tiêu thể lực một lần trước và sau Vũ Trụ Mô Phỏng để tránh tràn
- fix: space cause text ocr fail
Thỉnh thoảng nhận diện ra dấu cách khiến phán đoán chữ thất bại
- fix: exit function

## v1.2.1

### Features
- feat: auto change team
Có thể tự đổi đội trước khi đánh phó bản và càn quét bản đồ
- feat: add submodule Auto_Simulated_Universe
Thêm submodule Vũ Trụ Mô Phỏng

### Fixes
- fix: switch window problem
Cửa sổ game thỉnh thoảng không chuyển lên tiền cảnh được
- fix: same borrow character
Nhân vật hỗ trợ trùng với nhân vật trong đội gốc

## v1.2.0

### Features
- feat: graphical user interface
Thêm giao diện đồ họa người dùng
