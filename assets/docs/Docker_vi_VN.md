# Hướng dẫn triển khai bằng Docker

Hướng dẫn này giới thiệu cách triển khai March7th Assistant bằng Docker (chế độ Cloud Star Rail).

> **Lưu ý**:
> - Triển khai bằng Docker chỉ hỗ trợ **chế độ game đám mây**, không hỗ trợ client game cục bộ.
> - Hỗ trợ kiến trúc **linux/amd64** và **linux/arm64** (như Mac Apple Silicon, Raspberry Pi…)

## Yêu cầu trước

- Đã cài [Docker](https://docs.docker.com/get-docker/) và [Docker Compose](https://docs.docker.com/compose/install/) (thường đã có sẵn trong Docker Desktop)
- Máy chủ hoặc máy ảo Linux **kiến trúc amd64/arm64**
- Bộ nhớ khả dụng từ 1G trở lên

> **Về lệnh `docker compose` và `docker-compose`**:
> - Tài liệu này dùng `docker compose` (có dấu cách), đây là cú pháp lệnh của **Docker Compose V2**, chạy dưới dạng plugin của Docker CLI.
> - Nếu chạy mà báo không có lệnh, hãy thử dùng `docker-compose` (có dấu gạch nối), đây là cú pháp lệnh độc lập của **Docker Compose V1**.

## Cách 1: Dùng image dựng sẵn (khuyên dùng)

Image dựng sẵn được lưu trữ ở [GitHub Container Registry](https://ghcr.io/moesnow/march7thassistant), dùng được ngay.

### 1. Tạo thư mục dự án

```bash
mkdir march7thassistant && cd march7thassistant
```

### 2. Tải tệp cấu hình

```bash
mkdir -p userdata
curl -o userdata/config.yaml https://m7a.top/assets/config/config.example.yaml
```

### 3. Tải docker-compose.yml

```bash
curl -o docker-compose.yml https://m7a.top/docker-compose.yml
```

Tải xong, sửa `docker-compose.yml`, chú thích dòng `build: .` và bỏ chú thích dòng `image:`:

```yaml
services:
  march7thassistant:
    container_name: m7a
    # build: .
    image: ghcr.io/moesnow/march7thassistant:latest
    # image: ghcr.nju.edu.cn/moesnow/march7thassistant:latest
    # ...
```

> **Người dùng ở Trung Quốc đại lục**: nếu tải image từ GitHub Container Registry chậm, có thể dùng mirror của Đại học Nam Kinh.

Docker dùng đăng nhập một tài khoản của game đám mây. Thời gian chạy lặp của container được đặt bằng biến môi trường bên dưới; công tắc nhiều tài khoản ở desktop chính của Windows và lịch hẹn giờ trên giao diện đồ họa sẽ không kích hoạt nhiệm vụ trong container.

### 4. Khởi động lần đầu (đăng nhập tài khoản game đám mây)

```bash
docker compose up -d
```

Lần chạy đầu tiên, chương trình sẽ tự chuyển sang chế độ **đăng nhập bằng mã QR**.

Ảnh mã QR được lưu ở `./userdata/logs/qrcode_login.png`, dùng **app Miyoushe (米游社)** trên điện thoại quét để đăng nhập.

Xem nhật ký cũng lấy được nội dung mã QR:

```bash
docker compose logs -f
```

Nhật ký sẽ hiển thị nội dung mã QR (một địa chỉ web), cũng có thể dùng công cụ trực tuyến tạo mã QR từ địa chỉ đó rồi quét để đăng nhập.

### 5. Xem nhật ký

```bash
docker compose logs -f
```

## Cách 2: Tự dựng image

Nếu cần tùy chỉnh hoặc dùng code mới nhất, có thể tự dựng image.

### 1. Clone repo

```bash
git clone https://github.com/moesnow/March7thAssistant.git
cd March7thAssistant
```

### 2. Tạo tệp cấu hình

```bash
mkdir -p userdata
cp assets/config/config.example.yaml userdata/config.yaml
```

### 3. Dựng image

```bash
docker compose build
```

> **Lưu ý**: quá trình dựng sẽ tự tải mô hình OCR và trình duyệt, có thể mất vài phút.
>
> **Người dùng ở Trung Quốc đại lục**: nếu tải chậm, có thể sửa `Dockerfile`, bỏ chú thích các dòng liên quan tới mirror trong nước để tăng tốc:
> - Bỏ chú thích mirror nguồn apt: `sed -i 's/deb.debian.org/mirrors.cloud.tencent.com/g' ...`
> - Bỏ chú thích mirror pip: `-i https://mirrors.cloud.tencent.com/pypi/simple/`
> - Bật tải trình duyệt từ mirror: đổi `ENV MARCH7TH_BROWSER_DOWNLOAD_USE_MIRROR=false` thành `true`

### 4. Khởi động và đăng nhập

Quy trình khởi động và đăng nhập giống Cách 1, xem [Khởi động lần đầu](#4-khởi-động-lần-đầu-đăng-nhập-tài-khoản-game-đám-mây).

## Cách chạy nhiệm vụ mặc định

Khi triển khai bằng Docker đã được cấu hình sẵn **chế độ chạy lặp tự động**, không cần thao tác thủ công:

- **4:00 sáng mỗi ngày** tự Chạy toàn bộ
- Xong nhiệm vụ thì **tự chờ lặp** tới lần chạy tiếp theo
- Container chạy liên tục, không tự thoát

Chạy lặp được bật bằng `after_finish: Loop`, chờ lượt tiếp theo theo giờ chỉ định ở `scheduled_time` (mặc định `4:00`).
`--no-run-immediately` sẽ chờ tới giờ chỉ định tiếp theo rồi mới chạy. Cấu hình lặp thể lực cũ sẽ tự chuyển sang chế độ hẹn giờ, giữ nguyên giờ hẹn đã có; Tiêu thể lực bình thường và kế hoạch thể lực không bị ảnh hưởng.

Nếu muốn thay đổi có thể sửa tệp cấu hình hoặc biến môi trường (xem phần cấu hình biến môi trường bên dưới).

## Chạy nhiệm vụ khác ngoài Chạy toàn bộ

Mặc định, image sẽ dùng lệnh mặc định trong Dockerfile:

```bash
python main.py
```

Lệnh này tương đương với **Chạy toàn bộ**. Nếu chỉ muốn chạy một nhiệm vụ con, có thể thêm `command` vào cấu hình service trong `docker-compose.yml` để ghi đè lệnh mặc định trong Dockerfile.

Ví dụ, chỉ chạy **Huấn luyện hằng ngày** một lần:

```yaml
services:
  march7thassistant:
    container_name: m7a
    build: .
    volumes:
      - ./userdata:/m7a/userdata
    environment:
      - MARCH7TH_LOG_LEVEL=DEBUG
    command: ["python", "main.py", "daily"]
    network_mode: "bridge"
    shm_size: 1g
    restart: "no"
```

Ví dụ thường gặp:

- `command: ["python", "main.py", "daily"]`: chỉ chạy Huấn luyện hằng ngày
- `command: ["python", "main.py", "power"]`: chỉ chạy Tiêu thể lực
- `command: ["python", "main.py", "currencywars"]`: chỉ chạy Chiến Tranh Tiền Tệ
- `command: ["python", "main.py", "divergent"]`: chỉ chạy Vũ Trụ Sai Phân
- `command: ["python", "main.py", "notify"]`: thử gửi thông báo

> **Lưu ý**:
> - Nếu chỉ tạm chạy một nhiệm vụ con một lần, nên đổi luôn `restart: unless-stopped` thành `restart: "no"`, nếu không chạy xong container sẽ tự được khởi động lại và chạy lần nữa.
> - Tên nhiệm vụ giống dòng lệnh của bản desktop; muốn xem danh sách đầy đủ, có thể tạm đổi thành `command: ["python", "main.py", "-l"]` rồi chạy `docker compose up` một lần.
> - Muốn quay lại chế độ Chạy toàn bộ mặc định, xóa cấu hình `command` là được.

## Cấu hình biến môi trường

Triển khai bằng Docker hỗ trợ ghi đè cài đặt trong tệp cấu hình bằng biến môi trường, biến môi trường được ưu tiên hơn tệp cấu hình.

| Biến môi trường | Giải thích | Mặc định |
|---------|------|-------|
| `MARCH7TH_CLOUD_GAME_ENABLE` | Bật chế độ game đám mây | `true` |
| `MARCH7TH_BROWSER_HEADLESS_ENABLE` | Bật chế độ trình duyệt không giao diện | `true` |
| `MARCH7TH_BROWSER_HEADLESS_RESTART_ON_NOT_LOGGED_IN` | Có khởi động lại trình duyệt khi chưa đăng nhập không | `false` |
| `MARCH7TH_BROWSER_DOWNLOAD_USE_MIRROR` | Tải trình duyệt từ mirror | `false` |
| `MARCH7TH_AFTER_FINISH` | Thao tác sau khi xong nhiệm vụ | `Loop` |
| `MARCH7TH_LOG_LEVEL` | Mức nhật ký | - |
| `MARCH7TH_NO_RUN_IMMEDIATELY` | Tắt chạy ngay khi khởi động | `false` |

Ví dụ:

```yaml
services:
  march7thassistant:
    # ...
    environment:
      - MARCH7TH_LOG_LEVEL=DEBUG
```

## Lưu dữ liệu lâu dài

Bản mới chỉ cần gắn `./userdata:/m7a/userdata`. Trên máy chủ, cài đặt nằm ở `userdata/config.yaml`, nhật ký ở `userdata/logs/`, trạng thái đăng nhập game đám mây ở `userdata/browser/`. Lịch sử Bước Nhảy của từng tài khoản lưu ở `userdata/gacha/<UID>.json`.

Các bản triển khai đã gắn riêng `config.yaml`, `logs`, `3rdparty/WebBrowser/UserProfile` có thể tiếp tục dùng tệp Compose cũ. Với bố cục này, lịch sử Bước Nhảy và bản sao lưu của từng tài khoản đều lưu ở `logs/gacha/` trên máy chủ.

Muốn chuyển sang gắn một volume, hãy dừng container và sao lưu trước. Trên máy chủ, sao chép `config.yaml` cũ thành `userdata/config.yaml`, sao chép nhật ký và cấu hình trình duyệt lần lượt vào `userdata/logs/` và `userdata/browser/`. Rồi sao chép `<UID>.json` và bản sao lưu `.bak` trong `logs/gacha/` cũ vào `userdata/gacha/`. Nếu bản ghi cũ vẫn nằm ở `/m7a/warp.json` trong container, phải sao chép nó ra `userdata/gacha/warp.json` trên máy chủ trước khi dựng lại container. Xong thì sửa phần gắn trong Compose rồi khởi động.

## Câu hỏi thường gặp

### Q: Làm sao cập nhật lên bản mới nhất?

```bash
docker compose pull
docker compose up -d
```

### Q: Mất trạng thái đăng nhập thì làm sao?

Khởi động lại container rồi xem nhật ký, quét lại mã QR để đăng nhập:

```bash
docker compose restart
docker compose logs -f
```

### Q: Làm sao xem trạng thái container?

```bash
docker compose ps
```

### Q: Làm sao dừng container?

```bash
docker compose down
```

### Q: Bị kẹt ở "启动浏览器中..." (đang khởi động trình duyệt) thì làm sao?

Nếu khởi động lại vẫn kẹt ở bước khởi động trình duyệt, có thể dừng container, sao lưu thư mục trình duyệt hiện tại, rồi khởi động và quét mã lại. Các lệnh dưới đây dùng cho cách gắn của bản mới.

```bash
docker compose stop
mv ./userdata/browser "./userdata/browser_$(date +%Y%m%d-%H%M%S)"
docker compose up -d
```

### Q: Nội dung nhật ký bị cắt cụt thì làm sao?

Nếu nội dung nhật ký bị cắt cụt, không đầy đủ, rất có thể do container thiếu bộ nhớ nên tiến trình bị hệ thống buộc kết thúc.

Có thể xác nhận bằng cách:

```bash
docker inspect m7a | grep -i oom
```

Nếu thấy:

```text
"OOMKilled": true
```

thì nghĩa là container từng bị hệ thống giết thẳng do thiếu bộ nhớ, nhật ký vì vậy bị cắt cụt.

Có thể thử bật hoặc tăng swap / zram để giảm áp lực bộ nhớ tức thời, hoặc tăng bộ nhớ vật lý để giải quyết tận gốc.

### Q: Báo lỗi "session not created: probably user data directory is already in use"?

Nếu gặp lỗi kiểu như sau:

```
Message: session not created: probably user data directory is already in use, 
please specify a unique value for --user-data-dir argument
```

Thường là do thư mục dữ liệu người dùng của trình duyệt bị chiếm, nguyên nhân có thể gồm:
- Lần trước Chrome thoát bất thường, tệp khóa chưa được dọn
- Vấn đề quyền tệp

Cách giải quyết:

1. Thử khởi động lại vài lần

2. Nếu vẫn bị chiếm, làm theo các bước ở mục "Bị kẹt ở đang khởi động trình duyệt" phía trên để dừng container, sao lưu thư mục trình duyệt và đăng nhập lại.

### Q: Báo lỗi "Message: tab crashed" hoặc lỗi liên quan tới shm?

Nếu gặp lỗi kiểu `Message: tab crashed`, có thể do thiếu bộ nhớ hoặc bộ nhớ chia sẻ (shm).

Trước tiên đảm bảo `docker-compose.yml` đã đặt `shm_size`:

```yaml
services:
  march7thassistant:
    # ...
    shm_size: 1g
```

Nếu vẫn lỗi, có thể thử tăng giá trị này, ví dụ `shm_size: 2g`.
