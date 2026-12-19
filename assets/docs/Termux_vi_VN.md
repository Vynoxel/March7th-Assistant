# Hướng dẫn triển khai trên Android bằng Termux

Hướng dẫn này giới thiệu cách chạy March7th Assistant (chế độ Cloud Star Rail) trên thiết bị Android bằng Termux + proot-distro.

> **Chỉ muốn dùng trợ lý trên điện thoại?** Khuyên cài thẳng [bản Android](/assets/docs/Android_vi_VN.md): không cần dòng lệnh, cấp quyền theo hướng dẫn trong app là có thể chạy nền làm nhiệm vụ hằng ngày, Huấn luyện hằng ngày và Tiêu thể lực.

> **Lưu ý**:
> - Hướng dẫn này **chỉ hỗ trợ chế độ game đám mây**, không hỗ trợ client game cục bộ.
> - Cách này **không được khuyên** dùng hằng ngày, chỉ hợp với người thích vọc vạch.
> - Thao tác đòi hỏi bạn có **kiến thức Linux** cơ bản, gặp lỗi cần có khả năng tự xử lý cơ bản.

## Yêu cầu trước

- Thiết bị Android có RAM từ 2G trở lên (khuyên 4G+)
- Kết nối mạng ổn định
- Kiến thức cơ bản về dòng lệnh Linux

## 1. Cài Termux

Vào trang GitHub Releases của Termux để tải gói cài đặt:

> <https://github.com/termux/termux-app/releases/latest>

Chọn gói cài đặt theo kiến trúc thiết bị Android của bạn:

| Hậu tố | Kiến trúc | Giải thích |
|------|------|------|
| `arm64-v8a` | ARM 64-bit | **Điện thoại đời mới hầu hết là kiến trúc này**, không rõ thì chọn cái này |
| `x86_64` | x86 64-bit | Trình giả lập hoặc một số ít máy tính bảng |
| `universal` | Đa năng | Tương thích mọi kiến trúc, dung lượng lớn hơn, thật sự không rõ thì chọn cái này |

> **Lưu ý**: **không hỗ trợ** kiến trúc `armeabi-v7a` (ARM 32-bit), các phụ thuộc cần cho dự án này không cài được trên kiến trúc đó.

> **Lưu ý**: hãy tải APK từ GitHub Releases rồi cài thủ công, **đừng** cài bản cũ từ Google Play.

---

## Cách 1: Triển khai bằng image với proot-distro v5.0 (khuyên dùng)

proot-distro v5.0 hỗ trợ kéo thẳng image Docker, không cần cài phụ thuộc thủ công, một lệnh là triển khai xong.

> **Lưu ý**: cần proot-distro phiên bản **5.0+**. Cài xong có thể kiểm tra phiên bản bằng `proot-distro --help`.

### 2. Cài proot-distro và cấu hình Termux

Trước tiên có thể đổi sang mirror gần bạn để tăng tốc tải về sau:

```bash
termux-change-repo
```

Trong giao diện bật lên chọn **Mirror group**, rồi chọn nhóm mirror phù hợp với khu vực của bạn (người dùng ở Trung Quốc đại lục chọn **Mirrors in Chinese Mainland**).

```bash
pkg install proot-distro
```

Nên giữ wake lock, tránh thiết bị ngủ trong lúc cài khiến Termux bị hệ thống tắt:

```bash
termux-wake-lock
```

### 3. Tạo thư mục dự án và tải tệp cấu hình

Các lệnh dưới đây dành cho bản cài mới. Bản cài cũ chỉ có cấu hình ở `~/march7thassistant/config.yaml` có thể tiếp tục dùng cách gắn cũ; muốn chuyển sang `userdata`, hãy dừng trợ lý trong Termux và sao lưu `~/march7thassistant` trước. Trong thư mục này, sao chép cấu hình cũ thành `userdata/config.yaml`, rồi sao chép nội dung trong `logs/` và `3rdparty/WebBrowser/UserProfile/` lần lượt vào `userdata/logs/` và `userdata/browser/`. Nếu trước đây có lịch sử Bước Nhảy, còn phải sao chép `<UID>.json` và bản sao lưu `.bak` trong `logs/gacha/` vào `userdata/gacha/`. Sao chép xong thì chạy `start-m7a.sh` bản mới, nó sẽ gắn `userdata` đã chuẩn bị.

```bash
mkdir -p march7thassistant/userdata
cd march7thassistant
curl -o userdata/config.yaml https://m7a.top/assets/config/config.example.yaml
```

### 4. Tải script khởi động

```bash
curl -o start-m7a.sh https://m7a.top/assets/scripts/start-m7a.sh
chmod +x start-m7a.sh
```

### 5. Khởi động lần đầu

Lần đầu cần kéo image (có thể khá chậm):

```bash
proot-distro install ghcr.io/moesnow/march7thassistant:latest
```

> **Người dùng ở Trung Quốc đại lục**: nếu tải chậm, có thể dùng mirror của Đại học Nam Kinh:
>
> ```bash
> proot-distro install ghcr.nju.edu.cn/moesnow/march7thassistant:latest
> ```

Sau đó khởi động chương trình:

```bash
./start-m7a.sh
```

Lần chạy đầu tiên, chương trình sẽ tự vào chế độ **đăng nhập bằng mã QR**.

Ảnh mã QR được lưu ở `userdata/logs/qrcode_login.png` (cách gắn cũ là `logs/qrcode_login.png`), dùng **app Miyoushe (米游社)** trên điện thoại quét để đăng nhập.

Cũng có thể xem nội dung mã QR trong đầu ra của terminal, dùng công cụ trực tuyến tạo mã QR từ địa chỉ đó rồi quét để đăng nhập.

Nếu mọi thứ suôn sẻ, bạn sẽ chạy được March7th Assistant trên thiết bị Android!

![Ví dụ chạy thành công trên Termux](termux-success.jpg)

### Cách cập nhật

```bash
proot-distro reset march7thassistant
```

### Chạy lặp

Mặc định, script khởi động sẽ tự thoát sau khi xong nhiệm vụ. Nếu cần chạy lặp (ví dụ chạy hẹn giờ mỗi ngày), sửa `start-m7a.sh`, đổi `MARCH7TH_AFTER_FINISH=Exit` thành `MARCH7TH_AFTER_FINISH=Loop`.

### Chạy nhiệm vụ khác ngoài Chạy toàn bộ

Mặc định chạy **Chạy toàn bộ**, nếu chỉ muốn chạy một nhiệm vụ con, sửa `start-m7a.sh`, bỏ chú thích dòng `-- python main.py daily` ở cuối và đổi thành tên nhiệm vụ cần chạy, đồng thời thêm `\` vào cuối dòng `MARCH7TH_LOG_LEVEL=DEBUG` phía trên:

```bash
  --env MARCH7TH_LOG_LEVEL=DEBUG \
  -- python main.py daily
```

Ví dụ thường gặp:

| Tên nhiệm vụ | Giải thích |
|------|------|
| `daily` | Chỉ chạy Huấn luyện hằng ngày |
| `power` | Chỉ chạy Tiêu thể lực |
| `currencywars` | Chỉ chạy Chiến Tranh Tiền Tệ |
| `divergent` | Chỉ chạy Vũ Trụ Sai Phân |
| `notify` | Thử gửi thông báo |
| `-l` | Xem danh sách nhiệm vụ đầy đủ |

---

## Cách 2: Cài thủ công kiểu truyền thống

Nếu proot-distro của bạn thấp hơn 5.0, hoặc muốn kiểm soát môi trường linh hoạt hơn, có thể dùng cách cài thủ công dưới đây.

### 2. Cấu hình Termux

Cài xong mở Termux, trước tiên có thể đổi sang mirror gần bạn để tăng tốc tải về sau:

```bash
termux-change-repo
```

Trong giao diện bật lên chọn **Mirror group**, rồi chọn nhóm mirror phù hợp với khu vực của bạn (người dùng ở Trung Quốc đại lục chọn **Mirrors in Chinese Mainland**).

Nên giữ wake lock, tránh thiết bị ngủ trong lúc cài khiến Termux bị hệ thống tắt:

```bash
termux-wake-lock
```

### 3. Cài proot-distro và triển khai Debian

```bash
pkg install proot-distro
proot-distro install debian
```

> **Lưu ý**: `proot-distro install debian` không dùng mirror trong nước Trung Quốc, nếu tải rất chậm hoặc kết nối thất bại, có thể thử tải qua proxy, hoặc tự tìm cách cấu hình mirror cho proot-distro.

### 4. Vào container Debian

```bash
proot-distro login debian
```

Vào rồi, người dùng ở Trung Quốc đại lục có thể cấu hình mirror trong nước (ví dụ dùng Alibaba Cloud), người dùng ở nơi khác có thể bỏ qua bước này:

```bash
# Debian 11 trở về trước
sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list

# Debian 12 trở về sau
sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list.d/debian.sources
```

> Không chắc dùng lệnh nào? Có thể chạy cả hai, tệp không tồn tại sẽ tự được bỏ qua.

Cập nhật hệ thống và cấu hình múi giờ (bản gốc dùng giờ Thượng Hải; người dùng Việt Nam có thể dùng `Asia/Ho_Chi_Minh`, nhưng nhớ rằng giờ làm mới của game tính theo server):

```bash
apt update && apt upgrade -y
apt install -y tzdata && ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime
```

### 5. Cài phụ thuộc

Cài các gói cần thiết như Python, trình duyệt Chromium và driver:

```bash
apt install -y python3 python3-pip pipx git chromium chromium-driver
```

Cấu hình mirror pip trong nước (chỉ cần với người dùng ở Trung Quốc đại lục):

```bash
python3 -m pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/
```

Cài uv (công cụ quản lý gói Python):

```bash
pipx install uv
pipx ensurepath
```

> **Lưu ý**: sau khi chạy `pipx ensurepath`, cần gõ `exit` để thoát container Debian, rồi vào lại để biến môi trường có hiệu lực:
>
> ```bash
> exit
> proot-distro login debian
> ```

### 6. Clone dự án và cài phụ thuộc

```bash
git clone https://github.com/moesnow/March7thAssistant --depth 1
cd March7thAssistant
uv sync --only-group docker
uv run --only-group docker python -m tools.i18n compile
```

> **Lưu ý**: clone repo cần truy cập GitHub, nếu gặp vấn đề mạng, có thể thử tải qua proxy, hoặc dùng trang mirror của GitHub.

### 7. Cấu hình biến môi trường

```bash
export MARCH7TH_CLOUD_GAME_ENABLE=true
export MARCH7TH_BROWSER_HEADLESS_ENABLE=true
export MARCH7TH_BROWSER_HEADLESS_RESTART_ON_NOT_LOGGED_IN=false
export MARCH7TH_DOCKER_STARTED=true
export MARCH7TH_LOG_LEVEL=DEBUG
export MARCH7TH_BROWSER_TYPE=chromium
export MARCH7TH_BROWSER_PATH=/usr/bin/chromium
export MARCH7TH_DRIVER_PATH=/usr/bin/chromedriver
```

> **Mẹo**: mỗi lần vào container Debian đều cần đặt lại các biến môi trường này. Có thể ghi các lệnh `export` trên vào tệp `~/.bashrc` để tự nạp:
>
> ```bash
> cat >> ~/.bashrc << 'EOF'
> export MARCH7TH_CLOUD_GAME_ENABLE=true
> export MARCH7TH_BROWSER_HEADLESS_ENABLE=true
> export MARCH7TH_BROWSER_HEADLESS_RESTART_ON_NOT_LOGGED_IN=false
> export MARCH7TH_DOCKER_STARTED=true
> export MARCH7TH_LOG_LEVEL=DEBUG
> export MARCH7TH_BROWSER_TYPE=chromium
> export MARCH7TH_BROWSER_PATH=/usr/bin/chromium
> export MARCH7TH_DRIVER_PATH=/usr/bin/chromedriver
> EOF
> ```

### 8. Chạy

```bash
uv run --only-group docker main.py
```

Lần chạy đầu tiên, chương trình sẽ tự vào chế độ **đăng nhập bằng mã QR**.

Ảnh mã QR được lưu ở `userdata/logs/qrcode_login.png` (cách gắn cũ là `logs/qrcode_login.png`), dùng **app Miyoushe (米游社)** trên điện thoại quét để đăng nhập.

Cũng có thể xem nội dung mã QR trong đầu ra của terminal, dùng công cụ trực tuyến tạo mã QR từ địa chỉ đó rồi quét để đăng nhập.

Nếu mọi thứ suôn sẻ, bạn sẽ chạy được March7th Assistant trên thiết bị Android!

### Cách cập nhật

```bash
cd ~/March7thAssistant
git pull
uv sync --only-group docker
uv run --only-group docker python -m tools.i18n compile
```

### Chạy nhiệm vụ khác ngoài Chạy toàn bộ

Mặc định chạy **Chạy toàn bộ**, nếu chỉ muốn chạy một nhiệm vụ con, có thể chỉ định tên nhiệm vụ sau lệnh:

```bash
uv run --only-group docker main.py daily
```

Ví dụ thường gặp:

| Lệnh | Giải thích |
|------|------|
| `uv run --only-group docker main.py daily` | Chỉ chạy Huấn luyện hằng ngày |
| `uv run --only-group docker main.py power` | Chỉ chạy Tiêu thể lực |
| `uv run --only-group docker main.py currencywars` | Chỉ chạy Chiến Tranh Tiền Tệ |
| `uv run --only-group docker main.py divergent` | Chỉ chạy Vũ Trụ Sai Phân |
| `uv run --only-group docker main.py notify` | Thử gửi thông báo |
| `uv run --only-group docker main.py -l` | Xem danh sách nhiệm vụ đầy đủ |

### Phụ lục: script khởi động nhanh cho cách truyền thống

Nếu không muốn lần nào cũng gõ lệnh, có thể tạo một script khởi động. Chạy trong Termux:

```bash
cat > ~/start-m7a.sh << 'EOF'
#!/bin/bash
proot-distro login debian -- bash -c '
  export MARCH7TH_CLOUD_GAME_ENABLE=true
  export MARCH7TH_BROWSER_HEADLESS_ENABLE=true
  export MARCH7TH_BROWSER_HEADLESS_RESTART_ON_NOT_LOGGED_IN=false
  export MARCH7TH_DOCKER_STARTED=true
  export MARCH7TH_LOG_LEVEL=DEBUG
  export MARCH7TH_BROWSER_TYPE=chromium
  export MARCH7TH_BROWSER_PATH=/usr/bin/chromium
  export MARCH7TH_DRIVER_PATH=/usr/bin/chromedriver
  cd ~/March7thAssistant
  uv run --only-group docker main.py
'
EOF
chmod +x ~/start-m7a.sh
```

Sau đó chỉ cần chạy trong Termux:

```bash
~/start-m7a.sh
```

---

## Sửa tệp cấu hình

Tệp cấu hình bản mới nằm ở `userdata/config.yaml` trong thư mục dự án (cách gắn cũ vẫn dùng `config.yaml`), được tự tạo sau lần chạy đầu. Cách dùng image thì vào `~/march7thassistant` trong Termux, cách dùng mã nguồn thì vào `~/March7thAssistant` trong Debian, rồi sửa bằng trình soạn thảo văn bản:

```bash
vim userdata/config.yaml
```

Ví dụ các mục cấu hình thường dùng:

```yaml
# Thao tác sau khi xong nhiệm vụ: Exit (thoát), Loop (chờ lặp tới lần chạy sau)
after_finish: "Loop"

# Giờ Chạy toàn bộ (định dạng 24 giờ)
run_daily_time: "04:00"
```

Sửa xong nhấn `Esc`, gõ `:wq` để lưu và thoát.

Nếu không quen vim, cũng có thể dùng nano:

```bash
nano userdata/config.yaml
```

Sửa xong nhấn `Ctrl+O` để lưu, `Ctrl+X` để thoát nano.

## Câu hỏi thường gặp

### Q: Bị kẹt ở cửa sổ "等待时间较长" (thời gian chờ khá lâu) thì làm sao?

Một số người dùng Termux sau khi game đám mây khởi động sẽ gặp cửa sổ "等待时间较长，您可以选择继续等待，或退出后重新进入游戏。" (Thời gian chờ khá lâu, bạn có thể tiếp tục chờ, hoặc thoát rồi vào lại game), đồng thời xuất hiện "正在努力重连中1/3" (đang cố kết nối lại 1/3).

Đây là lỗi đã biết ([#1070](https://github.com/moesnow/March7thAssistant/issues/1070)), hiện chỉ xảy ra khi triển khai bằng Termux trên Android, nghi liên quan tới phiên bản Android, phiên bản kernel hoặc hệ điều hành điện thoại, điện thoại đời mới dễ gặp vấn đề tương thích này hơn. Nếu gặp, có thể thử đổi thiết bị hoặc chạy lại chương trình.

### Q: Khi chạy xuất hiện cảnh báo onnxruntime thì làm sao?

Khi chạy có thể thấy cảnh báo kiểu như sau:

```
[W:onnxruntime:Default, device_discovery.cc:325 DiscoverDevicesForPlatform] GPU device discovery failed: ...
[E:onnxruntime:Default, env.cc:227 ThreadMain] pthread_setaffinity_np failed for thread: ...
```

Đây là cảnh báo đã biết của onnxruntime trong môi trường proot, **không ảnh hưởng tới việc chạy bình thường**, có thể bỏ qua.

### Q: Khởi tạo OCR thất bại, báo lỗi OpenVINO thì làm sao?

Khi chạy có thể gặp lỗi kiểu như sau:

```
使用引擎 OpenVINO 初始化 OCR 失败：Exception from src/inference/src/cpp/core.cpp:118:
Exception from src/inference/src/dev/plugin.cpp:54:
could not create a primitive descriptor for the matmul primitive.
```

Lỗi này đến từ thư viện tính toán nền oneDNN của OpenVINO, nghĩa là **không tạo được bộ mô tả tính toán cho phép nhân ma trận** — tức là không tìm được cách thực hiện phép toán ma trận chạy được trên CPU hiện tại.

**Nguyên nhân**: giai đoạn khởi tạo OCR của OpenVINO tự nó không báo lỗi, mà tới lần suy luận đầu tiên mới thực sự kích hoạt việc biên dịch toán tử của oneDNN, lúc đó mới lộ ra vấn đề. proot là giả lập chroot ở không gian người dùng, nó chặn các lời gọi hệ thống, khiến thông tin tập lệnh NEON SIMD của CPU ARM có thể không chính xác hoặc không đầy đủ, oneDNN không tìm được cách thực hiện phép nhân ma trận phù hợp.

Chương trình đã có xử lý dự phòng: khi khởi tạo engine OpenVINO thất bại sẽ tự quay về ONNXRuntime, **không ảnh hưởng tới việc chạy bình thường**, có thể bỏ qua.

### Q: Khi chạy xuất hiện free(): invalid next size khiến chương trình sập thì làm sao?

Khi chạy có thể gặp lỗi kiểu như sau, rồi chương trình kết thúc luôn:

```
free(): invalid next size (fast)
proot info: vpid 1: terminated with signal 6
```

Đây là lỗi do cơ chế phát hiện hỏng bộ nhớ heap của glibc kích hoạt, signal 6 (SIGABRT) nghĩa là tiến trình bị hệ thống chủ động chấm dứt.

**Nguyên nhân**: proot là giả lập chroot ở không gian người dùng, không dùng được swap, bộ nhớ khả dụng của thiết bị Android có hạn. Khi áp lực bộ nhớ lớn, việc cấp phát bộ nhớ có thể bất thường, làm hỏng siêu dữ liệu heap. Ngoài ra, cài đặt thread affinity của onnxruntime sẽ thất bại dưới proot (chính là cảnh báo `pthread_setaffinity_np failed` nói ở trên), khi nhiều luồng chạy đồng thời có thể xảy ra tranh chấp gây hỏng heap.

**Khuyên**: đóng các ứng dụng chạy nền để giải phóng bộ nhớ, hoặc thử chạy lại chương trình.
