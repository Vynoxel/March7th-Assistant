# Việt hóa March7thAssistant

Repo này là bản Việt hóa của [moesnow/March7thAssistant](https://github.com/moesnow/March7thAssistant) (GPL-3.0). Bản gốc **không có tiếng Việt**, nên repo giữ phần tiếng Việt riêng và tự đồng bộ phần còn lại từ bản gốc.

## Phần tiếng Việt

| Đường dẫn | Nội dung |
|---|---|
| `assets/locales/vi_VN/LC_MESSAGES/march7th.po` | Giao diện máy tính (msgid tiếng Trung giản thể) |
| `assets/docs/*_vi_VN.md` | Tài liệu tiếng Việt, gồm cả Changelog |
| `Android/app/src/main/res/values-vi/strings.xml` | Giao diện Android |
| `utils/vi_logs.py` | Bảng dịch nhật ký chạy, dùng chung cho Android và trang «Chạy» của bản máy tính |
| `Android/app/src/main/kotlin/top/m7a/ViAppLog.kt` | Nhật ký do app Android tự ghi |
| `Android/app/src/main/kotlin/top/m7a/ViGameNames.kt` | Tên phó bản, nhân vật trên Android (tự sinh từ file .po) |
| `.github/README.md`, `.github/CHUC_NANG.md`, `.github/CHANGELOG_VIETHOA.md` | README, danh sách chức năng, changelog Việt hóa |

Quy tắc dịch (theo `I18N.md` của bản gốc): giữ nguyên placeholder như `{count}`, `%1$s`; dấu câu nửa độ rộng `, . : ! ?`; thuật ngữ game theo tên tiếng Việt chính thức (Sức Mạnh Khai Phá, Dư Âm Chiến Đấu, Đài Hoa Nhân Tạo, Hư Ảnh Ngưng Đọng, Hang Động Xâm Thực, Vinh Dự Vô Danh, Ngọc Ánh Sao…).

## Tự đồng bộ với bản gốc

`.github/workflows/sync-upstream.yml` kiểm tra repo gốc 5 phút một lần: mỗi lượt chạy tự lặp gần 6 tiếng rồi tự mở lượt kế tiếp, nên chạy liên tục không phụ thuộc lịch của GitHub (lịch chỉ dùng để khởi động lại nếu chuỗi bị đứt). Cũng có thể bấm tay ở tab Actions → "Sync upstream" → "Run workflow". Có commit mới thì lấy nhánh `main` của bản gốc ghi đè lên repo này, commit, rồi tự bắt đầu build. Commit đã đồng bộ ghi ở `.github/sync/UPSTREAM_COMMIT`.

Sau mỗi lần đồng bộ:
- `add_vi_vn.py` đăng ký lại `vi_VN` và dựng lại file .po theo `march7th.pot` mới, giữ mọi chuỗi đã dịch. Chuỗi mới để trống (hiện tiếng Trung) cho tới khi được dịch.
- `patch_android_vi.py` gắn lại các chỉnh sửa riêng: cập nhật trong app lấy từ repo này, client VN, link «Trang Việt hóa», dịch nhật ký, tải lại khi rớt mạng, APK arm64. Nếu bản gốc đổi code ở chỗ cần sửa, script báo lỗi chứ không bỏ qua.
- Các file trong bảng trên, `.github/workflows/`, `.github/sync/` không bị ghi đè. Mọi file khác giống hệt bản gốc.

Chạy tay trên máy: `pip install polib && bash .github/sync/sync_upstream.sh` (chỉ stage, không commit).

## Phát hành

`.github/workflows/android-vi.yml` build APK (bản đầy đủ và bản arm64), bản Windows, bản macOS (.dmg, Apple Silicon) và Docker image, rồi tạo release `v<bản gốc>.<n>`. Lần đồng bộ tự động chỉ ra release khi bản gốc lên số phiên bản mới; sửa phần tiếng Việt (push vào `Android/`, `assets/locales/`, `.github/CHANGELOG_VIETHOA.md`) thì ra release ngay.
