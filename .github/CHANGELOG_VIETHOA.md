# Changelog Việt hóa

Chỉ ghi thay đổi của bản Việt hóa. Dòng `- ` mới thêm sẽ lên release kế tiếp, dòng mới ghi trên cùng.

- Máy tính: cửa sổ «Nhật ký nhiệm vụ» nổi trên game cũng hiện tiếng Việt
- Android: dịch 20 câu mới và 7 câu bản gốc đã đổi (đăng nhập/xác minh, đưa game về màn hình ảo, giữ màn hình sáng…), ngày tháng ở trang Phản hồi, 3 dòng log app
- Dịch log của Vũ Trụ Mô Phỏng (Auto_Simulated_Universe) và càn quét bản đồ (Fhoe-Rail) trên trang «Chạy»
- Thuật ngữ theo wiki Việt: Vũ Trụ Sai Phân, Chiết Xuất Phụ Kiện Vị Diện, Kể Chuyện Hư Cấu, Nụ Hoa Ký Ức/Aether/Quý Báu/Hủy Diệt/Bảo Hộ/Săn Bắn/Trù Phú/Tri Thức/Hòa Hợp/Hư Vô, tên trạm Vũ Trụ Sai Phân
- Máy tính: nhật ký trang «Chạy» hiện tiếng Việt (gần 1300 mẫu câu, dùng chung bảng dịch với Android); tên trạm Vũ Trụ Phân Kỳ trong cài đặt ưu tiên
- Máy tính: dịch hộp thoại miễn trừ trách nhiệm lúc mở lần đầu (trước chỉ có tiếng Trung)
- Đồng bộ chạy liên tục: mỗi lượt tự mở lượt kế tiếp, không trông vào lịch của GitHub nữa
- Dịch phần mới của bản gốc: hướng dẫn cấp quyền Shizuku thủ công khi không hiện cửa sổ (Android)
- Đồng bộ bản gốc đáng tin hơn: mỗi lượt tự kiểm tra 5 phút/lần trong gần 6 tiếng (lịch 5 phút của GitHub hay bị bỏ qua)
- Dịch phần mới của bản gốc: tải cập nhật, lỗi thiết bị Android trên bản máy tính
- Dịch phần mới của bản gốc: thông báo kết quả lượt chạy (Android), tiến độ cập nhật, tài liệu PlayCover (macOS)
- Đồng bộ với bản gốc 5 phút một lần thay vì 6 tiếng
- Dịch phần mới của bản gốc: hướng dẫn và kiểm tra môi trường PlayCover (Mac)
- Thuật ngữ theo wiki Việt: Dư Âm Chiến Đấu, Đài Hoa Nhân Tạo, Hư Ảnh Ngưng Đọng, Hang Động Xâm Thực, Vinh Dự Vô Danh, Chứng Nhận Tiếp Tế Đội Tàu, Ngọc Ánh Sao, Sức Mạnh Khai Phá Dự Bị, Vùng Không Biết, Rèn Luyện
- Dịch phần mới của bản gốc v2026.12.12: chế độ PlayCover (macOS), trợ lý AI, changelog
- Android: thêm APK riêng cho điện thoại arm64, nhẹ hơn ~47 MB; app tự chọn đúng bản khi cập nhật
- Android: tải update bị chậm rì (vài chục KB/s) thì tự kết nối lại để lấy lại tốc độ
- Android: tải update bị rớt mạng nhiều lần vẫn tải tiếp, chỉ dừng khi 8 lần liền không nhận thêm được dữ liệu
- Android: tên hiện trong app là «Trợ lý March 7th», tên ngoài màn hình chính giữ «March7th Assistant»
- Thông báo cập nhật (cả lúc đã là bản mới nhất): thẻ «vX (Việt hóa)» ghi thay đổi bản Việt, thẻ bản gốc bên dưới ghi thay đổi của bản gốc
- Android: tên phó bản, nhân vật hiện theo bản dịch (trước là tiếng Trung), «Kết thúc lượt» hiện tiếng Việt
- Đổi cách đánh số bản: `v2026.12.10.1`, `.2`... thay cho `-<số lần build>`
- Sửa thuật ngữ theo bản VN chính thức: Sức Mạnh Khai Phá, Thiết Bị Kết Nối, Phụ Kiện Vị Diện
- Android: dịch nốt log tiếng Trung còn sót (OCR, vào game, nhận thưởng, tiêu thể lực, kết thúc lượt...)
- Tách release note: Việt hóa / bản gốc
- Android: tự resume khi tải update bị rớt mạng (thử lại 5 lần)
- Android: fix lỗi không load được lịch sử cập nhật
- Sync upstream chỉ ra release khi bản gốc lên version mới
- Thêm bản Windows, update trong app lấy từ repo này
- Thêm Docker image `ghcr.io/vynoxel/march7th-assistant`
- Android: thêm link «Trang Việt hóa» trong Cài đặt
- Android: hỗ trợ client VN (`com.HoYoverse.hkrpgvn`)
- Android: update trong app lấy từ repo này, log chạy hiện tiếng Việt
- Android: ký bằng key cố định, cài đè không cần gỡ
- Android: UI tiếng Việt, đổi tên app thành March7th Assistant
- Việt hóa UI máy tính, docs và changelog
