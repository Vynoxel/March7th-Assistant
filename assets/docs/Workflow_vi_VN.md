# Hướng dẫn sử dụng Quy trình

## Dùng trong trường hợp nào

Quy trình phù hợp với những việc như sau:

- Bấm lặp đi lặp lại ở một giao diện cố định.
- Tự động hóa đơn giản cần rẽ nhánh theo điều kiện.
- Kết hợp các thao tác như kiểm tra lặp, chuyển giao diện, nhấn phím, chờ, gửi thông báo.
- Muốn ghép các thao tác rời rạc thành một quy trình nhỏ dùng lại được nhiều lần.

Các nhiệm vụ có sẵn như Tiêu thể lực, Huấn luyện hằng ngày, Vũ Trụ Sai Phân có thể chạy trực tiếp bằng `Chạy một mục` ở trang Tổng quan, hoặc thêm vào `Khởi động nhanh`.

Quy trình phù hợp hơn để làm "logic bổ sung tùy chỉnh".

## Khái niệm cơ bản

Một quy trình gồm nhiều bước, các bước được sắp xếp theo cấu trúc cây.

- Bước thường: chạy theo thứ tự, ví dụ bấm theo ảnh, bấm theo chữ, chờ, nhấn phím.
- Bước chuột: hỗ trợ bấm tọa độ cố định, cũng hỗ trợ giữ chuột trái kéo từ điểm đầu đến điểm cuối.
- Bước điều khiển: có thể chứa bước con, hiện hỗ trợ `if`, `for`, `while`.
- Bước điều khiển vòng lặp: có thể dùng `break` và `continue` bên trong vòng lặp.

Bạn có thể hiểu nó như một "trình soạn script nhỏ" trực quan, nhưng không cần tự viết code.

## Mở ở đâu

Mở trợ lý, vào mục "Quy trình" ở thanh điều hướng bên trái.

Giao diện chia làm hai phần chính:

- Nửa trên: danh sách quy trình, các thao tác chạy, dừng, nhập/xuất, chụp mẫu ảnh…
- Nửa dưới: cây bước, dùng để sửa cấu trúc các bước trong quy trình hiện tại.

## Tạo quy trình đầu tiên

### Tạo quy trình mới

Bấm "Tạo quy trình mới", nhập một cái tên dễ nhận biết.

Các quy trình mẫu chính thức thường là chỉ đọc, chỉ xem được, không sửa trực tiếp được;

quy trình do bạn tự tạo thì có thể sửa, đổi tên, xóa, xuất.

### Thêm bước

Bấm "Thêm bước" để thêm một bước mới ở cấp hiện tại.

Nếu đang chọn một bước điều khiển như `if`, `for`, `while`, bạn còn có thể bấm "Thêm bước con" để gắn bước mới vào bên dưới nút đó.

### Sửa và đổi thứ tự

- Nhấp đúp vào bước, hoặc bấm "Sửa bước", để sửa bước hiện tại.
- Bấm "Lên", "Xuống" để đổi thứ tự các bước cùng cấp.
- Nhấp chuột phải vào cây bước để chạy cả quy trình hoặc chỉ chạy bước đang chọn.

## Các bước thường dùng

### Bấm theo ảnh

Dùng khi trên giao diện có nút, biểu tượng, hộp thông báo ổn định.

Các mục cài đặt thường dùng:

- Đường dẫn mẫu: ảnh mẫu cần khớp.
- Ngưỡng ảnh: độ chính xác khi khớp.
- Vùng nhận diện: chỉ tìm ảnh trong vùng chỉ định, giúp giảm nhận nhầm.
- Số lần thử lại: số lần thử lại khi không tìm thấy.
- Thao tác bấm: bấm, nhấn xuống, thả ra.
- Thời lượng nhấn: chỉ điền khi cần nhấn giữ; để trống hoặc 0 thì giữ cách bấm mặc định.

### Bấm theo chữ

Dùng khi chữ trên nút khá ổn định nhưng kiểu biểu tượng dễ thay đổi.

Các mục cài đặt thường dùng:

- Chữ cần tìm: chữ để OCR nhận diện.
- Dùng khớp chứa: dùng khi trước/sau chữ cần tìm có thể có thêm nội dung khác.
- Vùng nhận diện: giới hạn phạm vi nhận diện OCR.
- Số lần thử lại: thử lại khi không tìm thấy.
- Thao tác bấm, thời lượng nhấn: giống Bấm theo ảnh.

### Bấm theo tọa độ

Dùng khi vị trí mục tiêu cố định nhưng không có ảnh hoặc chữ ổn định để nhận diện.

Cách làm thường là dùng công cụ chụp màn hình khoanh một vùng trước, rồi sao chép tọa độ vùng đó vào bước.

### Kéo chuột

Dùng để kéo danh sách trong menu, hoặc giữ chuột trái di chuyển trong giao diện game.

- Điểm bắt đầu kéo, điểm kết thúc kéo dùng tọa độ chuẩn hóa tương đối với cửa sổ game, ví dụ `100 / 1920, 540 / 1080`.
- Thời lượng kéo từ 0 đến 60 giây, quyết định tốc độ di chuyển từ điểm đầu đến điểm cuối; thời lượng càng lớn, di chuyển càng chậm.
- Khi chạy sẽ di chuyển tới điểm đầu, nhấn chuột trái, di chuyển tới điểm cuối rồi mới thả ra.
- Chế độ game đám mây bị giới hạn khóa con trỏ của trình duyệt nên tạm thời không hỗ trợ xoay góc nhìn bằng bước này; kéo menu vẫn cần kiểm chứng trong game thực tế.

### Tìm ảnh / Tìm chữ

Hai loại bước này tự nó không bấm, chỉ kiểm tra xem mục tiêu có tồn tại hay không.

Chúng thường dùng làm điều kiện cho `if` hoặc `while`, ví dụ:

- Chỉ tiếp tục bấm khi phát hiện "Bắt đầu khiêu chiến".
- Tiếp tục lặp chờ khi chưa phát hiện một ảnh thông báo nào đó.

### Chờ

Bước trì hoãn đơn giản nhất, dùng để đệm thời gian trước khi chuyển giao diện, phát hoạt ảnh, hoặc nút xuất hiện.

### Nhấn phím

Dùng để giả lập nhấn phím, có thể chọn bấm, nhấn xuống, thả ra, và cài thời lượng nhấn.

### Chuyển giao diện

Bước này gọi logic chuyển giao diện có sẵn của trợ lý.

Đích đến không phải điền tùy ý, mà là các giao diện đã được định nghĩa trong chương trình và có thể chủ động chuyển tới từ giao diện chính `main`.

Nếu một giao diện không có trong danh sách thả xuống, nghĩa là phiên bản hiện tại không hỗ trợ chuyển thẳng tới đó.

### Phát âm thanh / Gửi thông báo

Hai loại bước này phù hợp để nhắc bạn ở các thời điểm quan trọng:

- Phát âm thanh: phát âm báo trên máy.
- Gửi thông báo: gửi tin nhắn văn bản tới kênh thông báo bạn đang cài đặt, có thể kèm ảnh chụp màn hình.

## Cách dùng bước điều khiển

### if

Khi điều kiện đúng, chạy các bước con bên dưới nó.

Phù hợp với logic kiểu "nếu thấy nút nào đó thì bấm nó".

### for

Lặp các bước con theo số lần cố định.

Nếu số lần lặp là 0 nghĩa là lặp vô hạn, bạn cần tự kết thúc bằng điều kiện, nút dừng hoặc `break`.

### while

Chừng nào điều kiện còn đúng thì tiếp tục chạy các bước con.

Nên đặt thêm số lần lặp tối đa hợp lý, tránh trường hợp điều kiện bất thường khiến chạy mãi không thoát ra được.

### break / continue

Hai bước này chỉ đặt được bên trong vòng lặp:

- `break`: kết thúc vòng lặp hiện tại.
- `continue`: bỏ qua các bước còn lại của lượt này, bắt đầu ngay lượt lặp tiếp theo.

Nếu đặt chúng bên ngoài vòng lặp, nhật ký chạy sẽ báo bước đó không hợp lệ.

## Cách chụp mẫu và lấy tọa độ

### Chụp mẫu ảnh

Bấm "Chụp mẫu ảnh", chương trình sẽ mở cửa sổ chụp màn hình.

Khoanh vùng xong thì lưu, mẫu sẽ tự được đặt vào thư mục tài nguyên riêng của quy trình hiện tại.

Tài nguyên được lưu cùng quy trình, khi xuất quy trình cũng được đóng gói kèm theo.

### Điền vùng nhận diện thế nào

Nếu bạn đã khoanh vùng bằng công cụ chụp màn hình, thường có thể dán thẳng biểu thức tọa độ được tạo ra vào "Vùng nhận diện".

Không điền thì mặc định tìm trên toàn màn hình.

Để tăng độ ổn định, nên thu nhỏ vùng nhận diện hết mức có thể, chỉ bao phủ vị trí mục tiêu có thể xuất hiện.

## Chạy và gỡ lỗi

### Chạy quy trình

Bấm "Chạy quy trình" sẽ chạy toàn bộ các bước trong quy trình hiện tại.

Quy trình khởi chạy từ trang "Quy trình" sẽ hiện ở trang "Chạy", tại đây có thể xem bước hiện tại hoặc dừng quy trình.

### Chạy bước đã chọn

Sau khi chọn một bước trong cây bước, có thể chọn "Chạy bước đã chọn" trong menu chuột phải.

Tính năng này rất hữu ích để gỡ lỗi xem một nút có nhận diện đúng ảnh, chữ hoặc tọa độ hay không.

### Chạy bằng dòng lệnh

Quy trình cũng có thể chạy bằng dòng lệnh, không cần giao diện, tiện cho việc kết nối với Task Scheduler của hệ thống, script hoặc công cụ lập lịch khác:

```bash
# Liệt kê tên tất cả quy trình có thể dùng
March7th Assistant.exe --list-workflows

# Chạy cả quy trình
March7th Assistant.exe --workflow-name "Tên quy trình"

# Chỉ chạy bước chỉ định (ý nghĩa đường dẫn bước xem bên dưới)
March7th Assistant.exe --workflow-name "Tên quy trình" --workflow-step-path 1/1
```

#### Chỉ chạy bước chỉ định

`--workflow-step-path` dùng để chỉ chạy một bước trong quy trình, hiệu quả giống hệt "Chạy bước đã chọn" trong menu chuột phải của cây bước trên giao diện.

**Cách viết đường dẫn**: đường dẫn tương ứng với vị trí cấp bậc trong cây bước, là các số thứ tự **bắt đầu từ 0** ngăn cách bằng `/`. Đoạn đầu tiên là số thứ tự của bước cấp cao nhất; nếu mục tiêu nằm bên trong bước điều khiển (if / for / while) thì dùng đoạn tiếp theo để đi sâu vào trong.

Lấy cây bước này làm ví dụ:

```text
0  Bấm theo ảnh
1  if
   0  Chờ
   1  Bấm theo chữ
2  Chờ
```

| Lệnh | Thực tế chạy |
| --- | --- |
| `--workflow-step-path 2` | Chỉ chạy bước thứ 3 ở cấp cao nhất "Chờ" |
| `--workflow-step-path 1` | Chạy cả khối if (cùng toàn bộ bước con bên trong) |
| `--workflow-step-path 1/1` | Chỉ chạy "Bấm theo chữ" bên trong if |

**Lưu ý về cách hoạt động**:

- Chỉ chạy đúng bước đã chọn, không tự chạy các bước trước nó. Nếu bước đó phụ thuộc trạng thái trước
  (ví dụ cần mở một giao diện nào đó trước), hãy tự đảm bảo game đang ở đúng trạng thái, đặc biệt khi gỡ lỗi.
- Tên nhiệm vụ trong nhật ký khi chạy sẽ hiện là "Tên quy trình - Tiêu đề bước", tiện xác nhận đang chạy bước nào.
- Đường dẫn sai (có ký tự không phải số, số âm, vượt quá cấp) sẽ báo lỗi và thoát ngay, kèm danh sách quy trình có thể dùng.
- Dấu ngăn cách `/` và `\` là như nhau, dấu ngăn cách ở đầu và cuối sẽ bị bỏ qua.

**Lưu ý khác**:

- Tên quy trình lấy theo danh sách mà `--list-workflows` liệt kê, nếu có dấu cách hoặc ký tự đặc biệt hãy đặt trong dấu ngoặc kép.
- Trước khi chạy sẽ tự kiểm tra và chuyển sang cửa sổ game; game chưa khởi động hoặc tên quy trình sai sẽ báo lỗi và thoát ngay.
- Chạy `March7th Assistant.exe -h` để xem tất cả tham số.

### Xem nhật ký thế nào

Khi chạy, nên chú ý phần hiển thị ở trang Chạy:

- Đang chạy tới bước thứ mấy.
- Kiểm tra điều kiện có thành công không.
- Đã đạt số lần lặp tối đa chưa.
- Có xảy ra lỗi, không tìm thấy mẫu, không nhận diện được chữ cần tìm… hay không.

## Nhập, xuất và thư mục tài nguyên

Quy trình được lưu dưới dạng thư mục, thường gồm:

- `workflow.yaml`: phần cấu trúc chính của quy trình.
- `templates/`: tài nguyên ảnh mẫu.

Bạn có thể dùng "Xuất quy trình" để đóng gói cả quy trình thành tệp zip rồi chia sẻ cho người khác;

cũng có thể dùng "Nhập quy trình" để khôi phục vào trợ lý của mình.

## Một ví dụ đơn giản

Dưới đây là một hướng làm rất phổ biến:

1. `if` kiểm tra chữ "Bắt đầu khiêu chiến".
2. Khi điều kiện đúng, bước con chạy "Bấm theo chữ: Bắt đầu khiêu chiến".
3. `wait` chờ 1 giây.
4. `while` kiểm tra xem thông báo kết toán nào đó chưa xuất hiện.
5. Trong thân vòng lặp mỗi lần chờ 1 giây, chạy tối đa một số lần nhất định.
6. Nhận diện được kết toán thì phát âm thanh hoặc gửi thông báo.

Hãy làm quy trình ngắn, nhỏ trước, xác nhận từng bước đều ổn định, rồi mới dần thêm nhánh và vòng lặp vào, tỉ lệ thành công thường cao hơn.

## Lời khuyên thường gặp

- Ưu tiên dùng vùng nhận diện nhỏ, đừng mặc định tìm ảnh hay OCR toàn màn hình.
- Ảnh mẫu nên cắt chỉ giữ lại đặc điểm ổn định, tránh chụp cả nền động vào.
- Trường hợp nào nhận diện được chữ thì có thể ưu tiên thử "Bấm theo chữ".
- Khi gỡ lỗi một bước, ưu tiên dùng "Chạy bước đã chọn", đừng lần nào cũng chạy cả quy trình.
- Nếu kết quả nhận diện không ổn định, hãy vào "Hộp công cụ → Ảnh chụp game" xác nhận hình ảnh chương trình lấy được có đúng không.
- Nếu bạn chỉ muốn tự động hoàn thành các nhiệm vụ có sẵn, không nên bắt đầu bằng Quy trình, chi phí bảo trì sẽ cao hơn.
