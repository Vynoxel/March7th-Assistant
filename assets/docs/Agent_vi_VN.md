# Trợ lý AI

Trợ lý March 7th có thể giao cho trợ lý AI điều khiển. Các trợ lý AI chạy được lệnh trên máy như Qwen Office, WorkBuddy, Doubao Work, DeepSeek Harness, Claude Code, Codex, sau khi đọc hướng dẫn sử dụng (Skill) phát hành kèm chương trình, sẽ giúp bạn cài trợ lý, chạy nhiệm vụ, sửa cài đặt, xem nhật ký và tìm lỗi.

> Trợ lý AI chỉ là thêm một cách sử dụng. Không dùng AI, giao diện đồ họa vẫn làm được mọi thao tác. Trước khi dùng, hãy chắc là bạn đang mở **chế độ cục bộ** của ứng dụng máy tính, đừng gửi trong bản web hay sandbox trên cloud.

## Bắt đầu sử dụng

### Chưa cài đặt

Gửi câu dưới đây cho trợ lý AI:

```text
Hãy giúp tôi cài Trợ lý March 7th (March7thAssistant), hướng dẫn xem tại https://m7a.top/assets/agent/skills/march7th-assistant/SKILL.md
```

Trợ lý AI sẽ tải bản chính thức mới nhất từ GitHub, đối chiếu SHA-256 chính thức rồi giải nén vào một thư mục mới (mặc định `~\Games\March7thAssistant`); trên Mac sẽ cài "三月七小助手" vào "Applications". Nó không ghi đè hay xóa bản cài có sẵn.

Cài xong, hãy tự mở `March7th Launcher.exe` (trên Mac là "三月七小助手" trong "Applications"), đọc và xác nhận tuyên bố miễn trừ trách nhiệm, sau đó là có thể để trợ lý AI chạy nhiệm vụ.

### Đã cài đặt

Mở trợ lý, vào "Cài đặt → Giới thiệu → Cộng đồng và công cụ → Trợ lý AI", bấm "Sao chép câu lệnh gợi ý", dán cho trợ lý AI là được. Câu lệnh gợi ý có kèm thư mục cài đặt và số phiên bản trên máy.

Khi khởi động trợ lý AI ngay trong thư mục cài đặt, nó sẽ đọc `AGENTS.md` ở thư mục gốc và tự tìm thấy hướng dẫn này.

### Cài Skill vào trợ lý AI

Với trợ lý AI có hỗ trợ Skill (kỹ năng), có thể sao chép thư mục `assets\agent\skills\march7th-assistant` trong thư mục cài đặt vào thư mục kỹ năng cấp người dùng mà nó sẽ tải (nếu hỗ trợ `~/.agents/skills/` thì ưu tiên đặt ở đây, các thư mục khác như `~/.qwenworkcn/skills/`, `~/.claude/skills/` theo hướng dẫn của trợ lý AI bạn dùng). Với bản cài macOS, thư mục này nằm ở `/Applications/March7th Assistant.app/Contents/Resources/assets/agent/skills/march7th-assistant`.

Sau đó cứ nói "giúp tôi Tiêu thể lực", "xem sao hôm qua thất bại" là được, không cần lần nào cũng đưa hướng dẫn. Nếu trợ lý AI bạn dùng mặc định thu gọn một số kỹ năng đã cài (ví dụ Doubao Work), khi ra lệnh hãy kèm chữ "Trợ lý March 7th" để dễ kích hoạt hơn.

Sao chép xong thì không cần quan tâm nữa: sau khi trợ lý cập nhật và khởi động lại, nó sẽ tự cập nhật bản sao trong thư mục kỹ năng lên phiên bản hiện tại. Nó chỉ cập nhật bản sao đã cài, không tự thêm Skill cho các trợ lý AI khác, xóa đi cũng không khôi phục; nếu bạn đã sửa nội dung bản sao, nó sẽ giữ nguyên, muốn theo bản cập nhật thì sao chép lại một lần.

## Nó giúp được gì

| Bạn có thể nói thế này | Trợ lý AI sẽ làm |
| --- | --- |
| Giúp tôi chạy Huấn luyện hằng ngày | Kiểm tra trạng thái trợ lý trước, rồi chạy Huấn luyện hằng ngày, báo cho bạn đầu ra và kết quả |
| Đổi Tiêu thể lực sang cày phó bản Di Vật | Sửa kế hoạch thể lực theo giải thích cấu hình, có hiệu lực từ lần chạy sau |
| Mỗi sáng 5 giờ tự làm nhiệm vụ hằng ngày | Sửa nhiệm vụ hẹn giờ của chính trợ lý (cần giao diện đồ họa luôn chạy, thu nhỏ xuống khay là được) |
| Cho tài khoản chính và tài khoản phụ lần lượt Tiêu thể lực | Tra các tài khoản tham gia luân phiên, chạy theo thứ tự danh sách và báo kết quả riêng |
| Sao Chạy toàn bộ hôm qua thất bại? | Đọc lịch sử chạy, nhật ký và ảnh chụp lúc thất bại, đối chiếu câu hỏi thường gặp để phân tích nguyên nhân |
| Giúp tôi cập nhật trợ lý | Chạy chức năng cập nhật có sẵn của trợ lý, không dùng gói đầy đủ ghi đè thư mục cài đặt |

## Những việc do bạn quyết định

Trợ lý AI thao tác theo hướng dẫn, những việc dưới đây luôn do chính bạn quyết định:

- **Tuyên bố miễn trừ trách nhiệm**: lần đầu dùng phải do chính bạn đọc và xác nhận trên giao diện đồ họa, trợ lý AI sẽ không bấm thay, cũng không lách bằng cách sửa tệp.
- **Quyền quản trị viên**: mặc định mỗi lần chạy nhiệm vụ sẽ hiện UAC một lần, cần bạn bấm "Yes". Muốn trợ lý AI chạy nhiệm vụ từ xa khi bạn không ở cạnh máy, có thể tự bật "Chạy không cần UAC" (xem bên dưới), trợ lý AI sẽ không bật thay bạn. Trên macOS chạy nhiệm vụ không cần quyền quản trị, không có bước này.
- **Thao tác sau khi xong**: khi trợ lý AI chạy nhiệm vụ, mặc định thêm `--after-finish None`, không thực hiện các thao tác như tắt máy, ngủ mà bạn đã cài, trừ khi bạn yêu cầu rõ.
- **Thông tin nhạy cảm**: CDK Mirror酱, token gửi thông báo, tài khoản… sẽ không xuất hiện trong cuộc trò chuyện; khi cần điền, hãy nhập trên giao diện đồ họa.

Trong lúc chạy, trợ lý sẽ điều khiển bàn phím, chuột và chuyển sang cửa sổ game, đừng dùng máy tính cùng lúc.

## Chạy từ xa: Chạy không cần UAC

Nếu trợ lý AI cài trên máy tính ở nhà, bạn ở ngoài cũng muốn nó giúp làm nhiệm vụ hằng ngày, cày phó bản, sẽ gặp một vấn đề: cửa sổ UAC hiện ra khi chạy nhiệm vụ ("Do you want to allow this app to make changes to your device?") không ai bấm được, nhiệm vụ không khởi động được.

Lúc này có thể bật "Chạy không cần UAC":

1. Mở trợ lý, vào "Cài đặt → Nâng cao", bật "Chạy không cần UAC".
2. Đọc lời giải thích bật lên, xác nhận rồi bật.

Bật xong, trợ lý AI chạy nhiệm vụ sẽ không hiện cửa sổ UAC nữa, các cách dùng khác giữ nguyên. Muốn tắt, quay lại chỗ cũ tắt công tắc là được.

Trước khi bật, hãy hiểu rằng:

- Cửa sổ UAC vốn là một lớp phòng vệ an ninh của Windows. Bật lên rồi, các chương trình khác chạy bằng tài khoản của bạn trên máy này (kể cả lệnh do trợ lý AI chạy) cũng có thể mượn trợ lý để có quyền quản trị viên mà không cần bạn bấm "Yes". Nếu máy bị nhiễm virus, hoặc có người mạo danh trợ lý AI của bạn, thiệt hại có thể lớn hơn. Chỉ nên bật trên máy của chính mình và khi tin tưởng trợ lý AI đang dùng.
- Chỉ có hiệu lực với tài khoản Windows hiện tại và thư mục cài đặt hiện tại. Cập nhật trợ lý không cần bật lại; di chuyển thư mục cài đặt thì cần bật lại.
- Khi chạy từ xa, máy tính phải luôn bật, đã đăng nhập và không khóa màn hình: khi khóa màn hình nhiệm vụ vẫn khởi động được, nhưng trợ lý không điều khiển được game.
- Trước khi xóa trợ lý, hãy tắt công tắc này trước.

Nó được thực hiện bằng một nhiệm vụ trong Task Scheduler tên là `March7thAssistantNoUAC`: không có lịch kích hoạt, chỉ khởi động khi `m7a.exe` chạy nhiệm vụ, và chỉ tài khoản của bạn mới khởi động được nó.

## Lệnh dòng lệnh m7a.exe

Trợ lý AI dùng `m7a.exe` trong thư mục cài đặt. Nó là cùng một chương trình với `March7th Assistant.exe`, tham số giống nhau, nhưng không cần khởi động bằng quyền quản trị viên: các lệnh tra cứu trả về ngay; khi chạy nhiệm vụ mặc định hiện UAC một lần (bật Chạy không cần UAC thì không hiện), đầu ra được chuyển thời gian thực về terminal hiện tại, kết thúc thì trả về mã thoát thật của nhiệm vụ. Bạn cũng có thể dùng nó trong script của mình.

Với bản cài macOS, lối vào dòng lệnh là `"/Applications/March7th Assistant.app/Contents/MacOS/m7a"`, tham số giống nhau; chạy nhiệm vụ không cần nâng quyền, không có chạy không cần UAC, `--detach` chỉ dùng trên Windows.

```powershell
.\m7a.exe --status                           # Trạng thái cài đặt, cấu hình và chạy (JSON)
.\m7a.exe --list --json                      # Tất cả nhiệm vụ
.\m7a.exe daily --after-finish None          # Chạy Huấn luyện hằng ngày, không thực hiện thao tác sau khi xong
.\m7a.exe main --after-finish None --detach  # Khởi động Chạy toàn bộ rồi trả về mã lần chạy ngay
.\m7a.exe --follow latest                    # Theo dõi đầu ra của lần chạy gần nhất cho tới khi kết thúc
.\m7a.exe --control current stop             # Tạm dừng / tiếp tục / dừng nhiệm vụ đang chạy (pause / resume / stop)
.\m7a.exe --report                           # Báo cáo lần chạy gần nhất cho nhà phát triển, trả về mã chẩn đoán
```

Sau `--report` có thể ghi mã lần chạy để chỉ định báo cáo lần nào, `--report-note "mô tả"` để kèm mô tả thêm, `--report-no-frames` để không kèm ảnh chụp. Nội dung báo cáo giống "Báo cáo sự cố" trên giao diện đồ họa, xem mục "Báo cáo sự cố" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#báo-cáo-sự-cố).

| Mã thoát | Ý nghĩa |
| --- | --- |
| 0 | Thành công |
| 1 | Nhiệm vụ thất bại |
| 2 | Tham số sai |
| 3 | Lần đầu dùng, chưa xác nhận tuyên bố miễn trừ trách nhiệm |
| 4 | Đã có nhiệm vụ đang chạy, lần này không thực hiện |
| 5 | Không có quyền quản trị viên (UAC bị hủy, hoặc Chạy không cần UAC không khởi động được nhiệm vụ) |
| 6 | Nhiệm vụ bị lệnh dừng chấm dứt |

Chạy `m7a.exe --status` để tra thư mục dữ liệu `data_dir`, tệp cấu hình `config_file` và thư mục nhật ký `logs_dir`. Mỗi lần chạy để lại bản ghi trong thư mục mà `runs_dir` chỉ tới: `<mã lần chạy>.log` là toàn bộ đầu ra, `<mã lần chạy>.json` là trạng thái, lý do, lỗi và ảnh chụp lúc thất bại.

Lịch sử Bước Nhảy được lưu thành tệp riêng theo UID. Thư mục dữ liệu mặc định hoặc tùy chỉnh dùng `<data_dir>/gacha/<UID>.json`, bố cục cũ dùng `<logs_dir>/gacha/<UID>.json`. Ở trang "Lịch sử Bước Nhảy" của bản desktop, mở "Thêm thao tác" để tìm thư mục dữ liệu hiện tại.

### Chỉ định tài khoản và luân phiên

`m7a.exe` hỗ trợ nhiều tài khoản giống giao diện đồ họa. Điều kiện là đã thêm tài khoản trên giao diện đồ họa và bật "Chạy luân phiên nhiều tài khoản" (xem mục "Tài khoản và luân phiên nhiều tài khoản" trong [Giải thích chức năng và cài đặt](/assets/docs/Reference_vi_VN.md#tài-khoản-và-luân-phiên-nhiều-tài-khoản)), đồng thời dùng cách chạy "Client cục bộ" trên Windows. Dòng lệnh và trợ lý AI không thể thêm tài khoản hay bật công tắc.

Tra `accounts` trong `--status`. `enabled` là công tắc đã lưu, `effective` cho biết môi trường lần này có chạy theo tài khoản được không, `switch_methods.cn` là cách đổi tài khoản server Trung Quốc (`game` là bản ghi đăng nhập của game, `snapshot` là ảnh chụp đăng nhập). `current` là UID đang xem trên giao diện, `list` liệt kê theo thứ tự `uid`, `name`, `rotate` (có tham gia luân phiên không), `server`, `switch_method` mà tài khoản này dùng và `issue`. `issue` là `null` nghĩa là trang tài khoản không phát hiện vấn đề, nội dung ảnh chụp và bản ghi đăng nhập trong game phải tới lúc đổi thật mới được đối chiếu; `no_hint`, `missing`, `stale`, `expired`, `path` lần lượt nghĩa là chưa điền "Tài khoản trong bản ghi đăng nhập", không có ảnh chụp đăng nhập, ảnh chụp cần lưu lại, đăng nhập đã hết hạn, đường dẫn game không hợp lệ hoặc không khớp server. Cài đặt xong thì có thể dùng các lệnh sau.

```powershell
.\m7a.exe daily --account "Nhà Khai Phá · Tài khoản chính" --after-finish None
.\m7a.exe main --account all --after-finish None --detach
.\m7a.exe --control <mã lần chạy cha> skip
```

Thay mã trong ngoặc nhọn bằng mã được trả về lúc khởi động. Tên trùng thì dùng UID; bỏ `--account` sẽ giữ đăng nhập hiện tại. Luân phiên sẽ khởi động lần lượt từng lần chạy con theo thứ tự tham gia, `skip` bỏ qua tài khoản hiện tại, `stop` dừng cả lượt. Mở tệp JSON của mã cha trong `runs_dir`, đọc `status`, `reason` và `run_id` con của từng mục trong `rotation.accounts`. `parent_run_id` của bản ghi con trỏ về bản ghi cha, `steps`, `detail` và nhật ký cùng mã cho biết tài khoản đó chạy tới bước nào.

Gặp `account_login_expired`: nếu dùng bản ghi đăng nhập của game, hãy nhờ chủ tài khoản đăng nhập lại trong game, khi đăng xuất chọn "Đăng xuất và giữ bản ghi đăng nhập"; nếu dùng ảnh chụp đăng nhập, nhờ chủ tài khoản đăng nhập rồi lưu lại ảnh chụp. Bản ghi đăng nhập của game còn bốn lý do: `account_no_login_record` là chưa điền "Tài khoản trong bản ghi đăng nhập", `account_record_missing` là khung đăng nhập game không có bản ghi của tài khoản này, `account_record_ambiguous` là có vài bản ghi đều giống số đã điền, `account_verification` là game yêu cầu xác minh bảo mật, cần chính chủ hoàn tất. `account_mismatch` nghĩa là đối chiếu UID thất bại, `account_server_mismatch` nghĩa là client chọn sai server. `account_no_login`, `stale_snapshot`, `account_switch_failed` lần lượt là thiếu đăng nhập dùng được, ảnh chụp đăng nhập cần lưu lại và đổi tài khoản thất bại. `account_unsupported` hoặc `account_not_found` thì trước tiên kiểm tra cách chạy, công tắc và định danh tài khoản, server Bilibili và chế độ cảm ứng phải chuyển sang dùng ảnh chụp đăng nhập. `account_timeout` nghĩa là tài khoản đó quá thời gian. `child_crashed`, `child_error`, `child_failed`, `child_record_missing` chỉ tới lần chạy con, `rotation_parent_lost`, `rotation_finish_failed` chỉ tới cả lượt. Hãy xem `error` và nhật ký của bản ghi tương ứng trước, rồi quyết định có thử lại không.

Trợ lý AI có thể đặt biến môi trường `M7A_RUN_TRIGGER=ai` chỉ cho lệnh lần này, để lịch sử chạy đánh dấu nguồn từ AI. Lịch hẹn giờ và nhiệm vụ khởi động sẽ ghi lại cách kích hoạt riêng.

Toàn bộ tham số xem `.\m7a.exe --help`, hướng dẫn đầy đủ dành cho trợ lý AI xem [SKILL.md](https://github.com/moesnow/March7thAssistant/blob/main/assets/agent/skills/march7th-assistant/SKILL.md).

## Câu hỏi thường gặp

### Thư mục cài đặt không có m7a.exe

Nghĩa là phiên bản trợ lý khá cũ, `m7a.exe` và "Sao chép câu lệnh gợi ý" được thêm vào cùng tính năng trợ lý AI. Hãy kiểm tra cập nhật trên giao diện đồ họa trước; trước khi cập nhật, trợ lý AI vẫn chạy được nhiệm vụ theo cách thay thế trong hướng dẫn, chỉ là không thấy đầu ra thời gian thực, mã thoát cũng không đáng tin, cần kết hợp nhật ký để đánh giá kết quả.

### Báo cần xác nhận tuyên bố miễn trừ trách nhiệm trước (mã thoát 3)

Lần đầu dùng phải do chính bạn mở `March7th Launcher.exe` (trên Mac là "三月七小助手") và xác nhận tuyên bố miễn trừ trách nhiệm, xác nhận xong mới để trợ lý AI chạy nhiệm vụ.

### Cửa sổ UAC bị hủy (mã thoát 5)

Chạy nhiệm vụ cần quyền quản trị viên, hãy bấm "Yes" ở cửa sổ bật lên. Nếu bạn hay không ở cạnh máy, có thể dùng nhiệm vụ hẹn giờ trên giao diện đồ họa, hoặc bật "Chạy không cần UAC".

Nếu đã bật Chạy không cần UAC mà vẫn hiện UAC hoặc trả về mã thoát 5, hãy tắt rồi bật lại "Chạy không cần UAC" trong "Cài đặt → Nâng cao"; vẫn thất bại thì kiểm tra xem có bị phần mềm bảo mật chặn không.

### Trợ lý AI không tìm thấy trợ lý

Mỗi lần khởi động, trợ lý đều ghi vị trí cài đặt vào `%LOCALAPPDATA%\March7thAssistant\installs.json` (macOS là `~/.local/share/March7thAssistant/installs.json`). Nếu chưa khởi động lần nào, cứ báo thẳng thư mục cài đặt cho trợ lý AI là được.
