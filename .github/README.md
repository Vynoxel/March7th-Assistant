<div align="center">
  <img src="../assets/screenshot/March7th.png" width="180">
  <h1>March7th Assistant · Tiếng Việt</h1>

  Trợ lý tự làm nhiệm vụ hằng ngày, hằng tuần trong Honkai: Star Rail<br/>
  Windows · Android · macOS · Docker

  [![Bản mới nhất](https://img.shields.io/github/v/release/Vynoxel/March7th-Assistant?label=b%E1%BA%A3n%20m%E1%BB%9Bi%20nh%E1%BA%A5t&color=f18cb9)](https://github.com/Vynoxel/March7th-Assistant/releases/latest)
  [![Giấy phép GPL-3.0](https://img.shields.io/badge/gi%E1%BA%A5y%20ph%C3%A9p-GPL--3.0-blue)](../LICENSE)

  **[Tải về](#tải-về)** · **[Hướng dẫn máy tính](../assets/docs/Tutorial_vi_VN.md)** · **[Hướng dẫn Android](../assets/docs/Android_vi_VN.md)** · **[Câu hỏi thường gặp](../assets/docs/FAQ_vi_VN.md)**

  **Tiếng Việt** | [简体中文](../README.md) | [繁體中文](../README_TW.md) | [English](../README_EN.md) | [日本語](../README_JA.md) | [한국어](../README_KR.md)
</div>

> Đây là **bản Việt hóa** của [moesnow/March7thAssistant](https://github.com/moesnow/March7thAssistant), miễn phí và mã nguồn mở. Mọi tính năng là công của tác giả gốc, repo này dịch sang tiếng Việt và thêm vài thứ cho người chơi Việt Nam. Không phải bản chính thức.

## Đọc trước khi dùng

- **Chữ trong game phải để Tiếng Trung giản thể (简体中文).** Trợ lý đọc chữ trên màn hình game nên bắt buộc như vậy. Tiếng Việt chỉ là giao diện của trợ lý; giọng nói trong game để tiếng nào cũng được.
- **Có rủi ro bị khóa tài khoản.** Quy định của game cấm công cụ tự động. Trợ lý chỉ nhìn hình rồi bấm, không sửa file game, nhưng bạn vẫn nên cân nhắc trước khi dùng.
- **Trợ lý hoàn toàn miễn phí.** Ai bán cho bạn thì hãy đòi lại tiền.

## Tải về

Tất cả nằm ở [bản phát hành mới nhất](https://github.com/Vynoxel/March7th-Assistant/releases/latest), phần **Assets**:

| Thiết bị | Tải file | Cài đặt |
|---|---|---|
| **Windows** | `March7thAssistant_full.7z` (hoặc `.zip`) | Giải nén, bấm đúp `March7th Launcher.exe` |
| **Điện thoại Android** (10 trở lên) | `March7thAssistant_full_android_arm64.apk` | Mở file để cài, rồi làm theo [hướng dẫn Android](../assets/docs/Android_vi_VN.md) |
| **Trình giả lập Android x86** | `March7thAssistant_full_android.apk` | Như trên |
| **Mac chip Apple** (macOS 15 trở lên) | `March7thAssistant_full_macos_arm64.dmg` | Kéo vào «Applications»; lần đầu bị chặn thì xem [mục macOS](../assets/docs/Tutorial_vi_VN.md#macos) |
| **Docker** | `docker pull ghcr.io/vynoxel/march7th-assistant:latest` | Xem [hướng dẫn Docker](../assets/docs/Docker_vi_VN.md), đổi tên image thành image này |

- **Đang dùng bản gốc trên Android?** Phải gỡ bản gốc trước rồi mới cài được, vì hai bản có chữ ký khác nhau. Gỡ app sẽ mất cài đặt cũ.
- **Android báo gói cài không có chữ ký?** File tải bị thiếu hoặc hỏng, xóa đi tải lại.
- **Từ lần sau** cứ cập nhật ngay trong app, app tự lấy bản Việt hóa từ repo này.
- **App chưa hiện tiếng Việt?** Trên Android vào «Cài đặt → Giao diện → Ngôn ngữ ứng dụng» (设置 → 外观 → 应用语言). Trên máy tính chọn trong mục ngôn ngữ ở phần cài đặt.

## Dùng cách nào thì hợp?

| Bạn chơi | Windows | Android | Cloud Star Rail |
|---|---|---|---|
| **Máy chủ Việt Nam** (3T Online) | ✅ Đủ nhiệm vụ (xem lưu ý) | ✅ Nhiệm vụ hằng ngày, cần Shizuku hoặc Root | ❌ |
| **Máy chủ quốc tế** | ✅ Đủ nhiệm vụ | ✅ Nhiệm vụ hằng ngày, cần Shizuku hoặc Root | ❌ |
| **Máy chủ chính thức Trung Quốc** | ✅ Đủ nhiệm vụ | ✅ Hằng ngày qua Shizuku/Root, hoặc gần đủ nhiệm vụ bằng «Bản web» | ✅ Windows, Android, macOS, Docker |

**Lưu ý cho máy chủ Việt Nam trên Windows:** bản gốc chỉ được làm cho máy chủ Trung Quốc và quốc tế, nên trợ lý có thể không tự tìm thấy game. Khi đó hãy chỉ tay tới file `StarRail.exe` ở mục «Đường dẫn game» trong cài đặt. Gặp lỗi riêng của máy chủ Việt Nam thì báo ở [Issues của repo này](https://github.com/Vynoxel/March7th-Assistant/issues).

Trên Android, game chạy trong màn hình ảo ở nền nên bạn vẫn dùng điện thoại bình thường. «Bản web» thì không cần Shizuku hay Root, nhưng phải để app mở và màn hình sáng.

## Làm được gì

| Nhiệm vụ | Windows | Android: game trên máy | Android: Bản web |
|---|:---:|:---:|:---:|
| Tiêu thể lực, Dư Âm Chiến Đấu | ✅ | ✅ | ✅ |
| Huấn luyện hằng ngày, Nhận thưởng, Ủy thác | ✅ | ✅ | ✅ |
| Mã đổi quà | ✅ | ✅ | ✅ |
| Vũ Trụ Sai Phân, Chiến Tranh Tiền Tệ | ✅ | – | ✅ |
| Hồi Ức Hỗn Độn, Kể Chuyện Hư Cấu, Ảo Ảnh Tận Thế | ✅ | – | ✅ |
| Vùng Không Biết, sự kiện giới hạn | ✅ | – | ✅ |
| Vũ Trụ Mô Phỏng, càn quét bản đồ | ✅ | – | – |
| Hẹn giờ chạy, gửi thông báo (Telegram, Discord…) | ✅ | – | – |
| Luân phiên nhiều tài khoản | ✅ | – | – |

Bản Windows còn có tự động hội thoại, mở khóa FPS, xuất lịch sử Bước Nhảy, và tự đóng game hoặc tắt máy khi xong. Danh sách đầy đủ ở [CHUC_NANG.md](CHUC_NANG.md), giải thích từng cài đặt ở [Chi tiết tính năng](../assets/docs/Reference_vi_VN.md).

## Hình ảnh

![Giao diện tiếng Việt trên máy tính](../assets/screenshot/README_vi_VN.png)

![Giao diện tiếng Việt trên Android](../assets/screenshot/README_Android_vi_VN.png)

## Khác gì bản gốc

- Tiếng Việt ở giao diện, nhật ký chạy, tài liệu và thông báo cập nhật, dùng thuật ngữ của game bản Việt.
- Android nhận được game **máy chủ Việt Nam** và có mục chọn ngôn ngữ trong app.
- Có APK riêng cho điện thoại, nhẹ hơn khoảng 50 MB; rớt mạng khi tải thì tự tải tiếp.
- Tự theo dõi bản gốc vài phút một lần. Bản gốc ra phiên bản mới thì bản Việt hóa ra sau khi dịch xong.

Số phiên bản có dạng `v2026.12.26.2`: lần phát hành thứ 2 dựa trên bản gốc `v2026.12.26`. Xem [thay đổi của bản Việt hóa](CHANGELOG_VIETHOA.md) và [changelog bản gốc đã dịch](../assets/docs/Changelog_vi_VN.md).

## Cần giúp?

| Vấn đề | Xem hoặc báo ở đâu |
|---|---|
| Cài đặt, cách dùng | [Máy tính](../assets/docs/Tutorial_vi_VN.md) · [Android](../assets/docs/Android_vi_VN.md) · [Shizuku theo từng hãng điện thoại](../assets/docs/Shizuku_vi_VN.md) |
| Lỗi hay gặp | [Câu hỏi thường gặp](../assets/docs/FAQ_vi_VN.md) |
| Dịch sai, chữ khó hiểu, còn sót tiếng Trung | [Issues của repo này](https://github.com/Vynoxel/March7th-Assistant/issues) |
| Trợ lý chạy sai, kẹt, văng | [Issues của bản gốc](https://github.com/moesnow/March7thAssistant/issues), nên viết tiếng Trung hoặc tiếng Anh |

<details>
<summary><b>Điều khiển bằng trợ lý AI</b></summary>

<br/>

Các trợ lý AI chạy được lệnh trên máy tính (Claude Code, Codex…) có thể chạy nhiệm vụ, sửa cài đặt và xem nhật ký giúp bạn. Trong app, vào «Cài đặt → Giới thiệu → Cộng đồng và công cụ → Trợ lý AI», bấm «Sao chép prompt» rồi dán cho trợ lý AI. Chi tiết ở [Tài liệu trợ lý AI](../assets/docs/Agent_vi_VN.md).

</details>

<details>
<summary><b>Chạy từ mã nguồn</b></summary>

<br/>

Chỉ dành cho người rành kỹ thuật. Cần Python 3.12 đến 3.14 và [uv](https://docs.astral.sh/uv/). Trên Windows nên mở terminal bằng quyền quản trị.

```cmd
git clone --recurse-submodules https://github.com/Vynoxel/March7th-Assistant
cd March7th-Assistant
uv sync
uv run python -m tools.i18n compile

# Mở giao diện
uv run python app.py

# Chạy toàn bộ, hoặc xem các lệnh khác
uv run python main.py
uv run python main.py -h
```

Cập nhật: `git pull`, `git submodule update --init --recursive`, rồi chạy lại hai lệnh `uv` đầu tiên. Không dùng `uv` thì thay `uv sync` bằng `pip install -r requirements.txt` và bỏ `uv run` ở các lệnh còn lại.

Cách Việt hóa và đồng bộ hoạt động ra sao xem [VIETHOA.md](../VIETHOA.md). Muốn góp code cho tính năng thì gửi về [bản gốc](https://github.com/moesnow/March7thAssistant/pulls), đọc trước [Hướng dẫn đóng góp](CONTRIBUTING.md).

</details>

## Tác giả và giấy phép

- **Bản gốc:** [moesnow](https://github.com/moesnow) và [những người đóng góp](https://github.com/moesnow/March7thAssistant/graphs/contributors) của [March7thAssistant (三月七小助手)](https://github.com/moesnow/March7thAssistant). Toàn bộ tính năng, mã nguồn và hình ảnh thuộc về họ. Thấy hữu ích thì hãy ghé tặng bản gốc một ⭐.
- **Bản Việt hóa:** [Vynoxel](https://github.com/Vynoxel).
- **Giấy phép:** [GPL-3.0](../LICENSE), giống bản gốc. Chia sẻ lại hay chỉnh sửa thì giữ nguyên ghi công và giấy phép.

Bản gốc dùng các dự án [Auto_Simulated_Universe](https://github.com/CHNZYX/Auto_Simulated_Universe) (Vũ Trụ Mô Phỏng), [Fhoe-Rail](https://github.com/linruowuyin/Fhoe-Rail) (càn quét bản đồ), [RapidOCR](https://github.com/RapidAI/RapidOCR) (nhận diện chữ), [PyQt-Fluent-Widgets](https://github.com/zhiyiYo/PyQt-Fluent-Widgets) (giao diện), cùng OpenCV, PyAutoGUI, ONNX Runtime, OpenVINO và nhiều thư viện khác. Cảm ơn tất cả.

Muốn ủng hộ tác giả gốc một ly cà phê, bạn quét mã WeChat này:

<img src="../assets/app/images/sponsor.jpg" alt="Mã ủng hộ tác giả gốc" width="260">
