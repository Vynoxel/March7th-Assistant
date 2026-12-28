# Hướng dẫn kích hoạt Shizuku

Hướng dẫn này viết cho người dùng điện thoại chưa từng đụng tới tùy chọn nhà phát triển, gỡ lỗi USB và ADB: bắt đầu từ lần đầu mở cài đặt điện thoại, từng bước khởi động Shizuku, cuối cùng cấp quyền cho Trợ lý March 7th. Mục "Bước 2: Chọn dùng game nào và chuẩn bị" trong [Hướng dẫn bản Android](/assets/docs/Android_vi_VN.md) là bản rút gọn, làm theo mà bị kẹt thì quay lại đây đối chiếu theo hãng điện thoại và hiện tượng bạn gặp.

Hướng dẫn ưu tiên giới thiệu HyperOS của Xiaomi / Redmi, OriginOS của vivo / iQOO, dòng ColorOS của OPPO / OnePlus / realme, cùng MagicOS của Honor, HarmonyOS / EMUI của Huawei; phía sau bổ sung Lenovo, nubia / RedMagic, Samsung và các thiết bị khác.

> **Về tên menu:** hướng dẫn gốc viết theo giao diện Tiếng Trung. Tên menu Tiếng Việt dưới đây là cách dịch tham khảo, máy của bạn có thể hiển thị hơi khác; khi không thấy, hãy dùng ô tìm kiếm trong Cài đặt. Giao diện của Trợ lý March 7th bản Android hiện chỉ có Tiếng Trung, nên các nút của trợ lý được ghi kèm chữ gốc, ví dụ "Đi hoàn tất cấp quyền (去完成授权)".

Bạn không cần học lập trình. Tìm hãng điện thoại của mình trước, chỉ làm phần chuẩn bị tương ứng, rồi làm theo một cách khởi động là được. Nếu quen xem video hơn, có thể xem [Video hướng dẫn](#video-hướng-dẫn) bên dưới trước, rồi quay lại bản chữ để đối chiếu với máy của mình.

> **Cuối cùng phải thấy hai kết quả:**
>
> 1. Trang chủ Shizuku hiển thị "Đang chạy" hoặc "Shizuku đang chạy" (Shizuku is running).
> 2. Hướng dẫn quyền của Trợ lý March 7th hiển thị "Quyền đã sẵn sàng (权限已就绪)".
>
> Chỉ thấy "Đã cài đặt xong" hoặc "Ghép nối thành công" thì vẫn chưa xong.

---

## Video hướng dẫn

Bài này có bản video đi kèm, đi qua từ chọn lộ trình, cài đặt, mở tùy chọn nhà phát triển, tới ghép nối không dây, khởi động bằng máy tính, cấp quyền và các vấn đề thường gặp, có thể xem đối chiếu với bài này. Video bằng Tiếng Trung.

Video: [《Shizuku 激活保姆级教程｜从开发者选项到 App 授权，一期走完》](https://www.bilibili.com/video/BV1MT14zpEv6/)  
Kênh: 三月七小助手｜Mã BV: `BV1MT14zpEv6`

| Thời gian | Nội dung chính | Tương ứng bài này |
| --- | --- | --- |
| [00:00～00:46](https://www.bilibili.com/video/BV1MT14zpEv6/) | Mở đầu: hai kết quả phải thấy khi làm xong | Lưu ý đầu bài, phần kiểm tra hoàn tất ở chương 6 |
| [00:46～01:22](https://www.bilibili.com/video/BV1MT14zpEv6/?t=46) | Chọn lộ trình: Cách A, Cách B, đã Root | Chương 1 |
| [01:22～02:01](https://www.bilibili.com/video/BV1MT14zpEv6/?t=82) | Cài Shizuku: trang phát hành chính thức, gói cài tích hợp trong trợ lý | Chương 2 |
| [02:01～03:28](https://www.bilibili.com/video/BV1MT14zpEv6/?t=121) | Mở tùy chọn nhà phát triển: bấm liên tục số phiên bản, rồi tra nhanh theo hãng | Chương 3 |
| [03:28～04:40](https://www.bilibili.com/video/BV1MT14zpEv6/?t=208) | Cách A: ghép nối gỡ lỗi không dây | Chương 4 |
| [04:40～05:23](https://www.bilibili.com/video/BV1MT14zpEv6/?t=280) | Khởi động dịch vụ, cấp quyền cho trợ lý | 4.6, 4.7 và chương 6 |
| [05:23～06:47](https://www.bilibili.com/video/BV1MT14zpEv6/?t=323) | Cách B: máy tính và cáp USB (lấy Windows làm ví dụ) | Chương 5 |
| [06:47～hết](https://www.bilibili.com/video/BV1MT14zpEv6/?t=407) | Sau khi khởi động lại và các vấn đề thường gặp | Chương 7, 8 |

Nếu liên kết không tự nhảy tới mốc thời gian, mở video rồi kéo thanh tiến độ tới thời gian trong bảng là được.

### Khi xem video, chú ý hai điều

1. **Hình điện thoại trong video là hình minh họa.** Shizuku được vẽ theo giao diện Tiếng Trung bản 13.6, chữ và đường dẫn menu của các hãng khớp với bài này; vị trí và hình dạng nút thì lấy theo những gì máy bạn hiển thị.
2. **Video chỉ nói luồng chính.** Các tình huống chỉ xuất hiện trên một số máy, ví dụ ColorOS không tìm thấy "Tắt giám sát quyền" thì tạm chuyển sang Tiếng Anh, Auto Blocker của Samsung, Linux báo no permissions, hãy xử lý theo chương tương ứng trong bài.

## Mục lục

1. [Xác định lộ trình của bạn trước](#_1-xác-định-lộ-trình-của-bạn-trước)
2. [Chuẩn bị: hiểu vài thuật ngữ, cài Shizuku](#_2-chuẩn-bị-hiểu-vài-thuật-ngữ-cài-shizuku)
3. [Mở tùy chọn nhà phát triển theo hãng](#_3-mở-tùy-chọn-nhà-phát-triển-theo-hãng)
   - [Xiaomi / Redmi / POCO: HyperOS, MIUI](#_31-xiaomi-redmi-poco-hyperos-miui)
   - [vivo / iQOO: OriginOS, Funtouch OS](#_32-vivo-iqoo-originos-funtouch-os)
   - [OPPO / OnePlus / realme: ColorOS, OxygenOS, realme UI](#_33-oppo-oneplus-realme-coloros-oxygenos-realme-ui)
   - [Honor: MagicOS, Magic UI](#_34-honor-magicos-magic-ui)
   - [Huawei: HarmonyOS, EMUI](#_35-huawei-phân-biệt-rõ-hai-trường-hợp-harmonyos-emui-trước)
   - [Lenovo, nubia / RedMagic, Samsung...](#_36-lenovo-nubia-redmagic-samsung-và-các-android-khác)
4. [Cách A: chỉ dùng điện thoại, kích hoạt qua gỡ lỗi không dây](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây)
5. [Cách B: kích hoạt qua máy tính và cáp USB](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb)
6. [Bước cuối: cấp quyền cho Trợ lý March 7th](#_6-bước-cuối-cho-phép-trợ-lý-march-7th-dùng-shizuku)
7. [Dùng lại về sau, khởi động lại điện thoại, tránh mất hiệu lực khi chạy nền](#_7-dùng-lại-về-sau-khởi-động-lại-điện-thoại-tránh-mất-hiệu-lực-khi-chạy-nền)
8. [Gặp vấn đề: tra theo hiện tượng](#_8-gặp-vấn-đề-tra-theo-hiện-tượng)
9. [Điện thoại đã Root](#_9-điện-thoại-đã-root)
10. [Tài liệu tham khảo](#_10-tài-liệu-tham-khảo)

## 1. Xác định lộ trình của bạn trước

Trước tiên tìm "Cài đặt" có biểu tượng bánh răng trên màn hình chính, vào "Giới thiệu về điện thoại / Thông tin điện thoại / Thiết bị của tôi". Máy tính bảng có thể gọi là "Giới thiệu về máy tính bảng".

**Xác nhận thiết bị trước:** Trợ lý bản Android yêu cầu Android 10 trở lên, điện thoại hoặc máy tính bảng 64-bit. Thiết bị Android 9 hoặc cũ hơn, dù chạy được một số phiên bản Shizuku, cũng không đáp ứng yêu cầu sử dụng hiện tại của trợ lý, xem chi tiết ở [Chuẩn bị trước khi dùng](/assets/docs/Android_vi_VN.md#chuẩn-bị-trước-khi-dùng) trong hướng dẫn bản Android.

Ở đây có thể hiển thị cùng lúc hai cái tên:

- **Tên hệ thống của hãng**: ví dụ HyperOS, OriginOS, ColorOS, MagicOS.
- **Phiên bản Android**: ví dụ Android 12, Android 15, Android 16.

Đó là hai thứ khác nhau. Đừng hiểu "HyperOS 3" là "Android 3". Nếu trang đầu không ghi phiên bản Android, bấm tiếp "Thông tin phiên bản" hoặc "Tất cả thông số".

| Tình trạng thực tế của bạn | Chọn cách nào | Cần chuẩn bị gì |
| --- | --- | --- |
| Android 11 trở lên, và trong tùy chọn nhà phát triển có "Gỡ lỗi không dây" | **Cách A: chỉ dùng điện thoại** | Một điện thoại, một Wi-Fi kết nối được |
| Android 10 | **Cách B: máy tính USB** | Điện thoại, cáp hỗ trợ truyền dữ liệu, máy tính |
| Android 11 trở lên, nhưng hệ thống không có "Gỡ lỗi không dây" | **Cách B: máy tính USB** | Như trên |
| Ghép nối không dây cứ thất bại, đã kiểm tra theo các bước xử lý lỗi | **Cách B: máy tính USB** | Như trên; không cần tiếp tục ghép nối đi ghép nối lại |
| Huawei HarmonyOS 2～4.3 / một số EMUI | **Ưu tiên làm theo chương riêng của Huawei, dùng máy tính USB** | Các hệ thống này thường không có lối vào gỡ lỗi không dây tiêu chuẩn |
| Huawei HarmonyOS NEXT / hệ thống gốc HarmonyOS 5 trở lên | [Xem phạm vi áp dụng của Huawei trước](#_35-huawei-phân-biệt-rõ-hai-trường-hợp-harmonyos-emui-trước) | Bài này không có quy trình kích hoạt Shizuku gốc áp dụng thẳng được |
| Điện thoại đã Root, và bạn biết mình dùng trình quản lý Root nào | Trợ lý có thể dùng thẳng quyền Root; muốn dùng Shizuku xem [Lộ trình khi đã có Root](#_9-điện-thoại-đã-root) | Quyền Root sẵn có |

**Chỉ chọn một lộ trình khởi động.** Cách không dây thành công rồi thì không cần làm cách máy tính nữa; cách máy tính thành công rồi cũng không cần ghép nối không dây nữa.

Điều kiện phiên bản của gỡ lỗi không dây Android xem [tài liệu chính thức của Android][S2]; phạm vi hệ thống Huawei thiếu gỡ lỗi không dây xem [giải thích chính thức của Huawei][S15].

## 2. Chuẩn bị: hiểu vài thuật ngữ, cài Shizuku

### 2.1 Mấy thuật ngữ này rốt cuộc nghĩa là gì

| Thuật ngữ | Nghĩa trong hướng dẫn này |
| --- | --- |
| Shizuku | Một công cụ cài thêm trên điện thoại. Sau khi khởi động, nó cho phép các ứng dụng bạn cấp quyền được dùng quyền gỡ lỗi Android |
| Kích hoạt / khởi động dịch vụ | Làm cho Shizuku thật sự bắt đầu hoạt động; không phải trả tiền, cũng không phải nhập mã đăng ký |
| Tùy chọn nhà phát triển | Một nhóm cài đặt gỡ lỗi mặc định bị ẩn trong cài đặt điện thoại, hướng dẫn sẽ dạy bạn làm nó hiện ra |
| Gỡ lỗi USB | Cho phép các kết nối gỡ lỗi đã được bạn xác nhận, là công tắc hướng dẫn này sẽ dùng |
| Gỡ lỗi không dây | Kết nối gỡ lỗi qua Wi-Fi; cách không dây thông thường cần Android 11 trở lên, và hãng còn giữ lối vào này |
| Ghép nối | Để điện thoại nhận ra Shizuku, thường chỉ cần làm lần đầu |
| Mã ghép nối | Dãy số thường gồm 6 chữ số do gỡ lỗi không dây tạo tạm thời; không phải mật khẩu khóa màn hình, cũng không phải mật khẩu Wi-Fi |
| Cấp quyền | Sau khi Shizuku đã chạy, cho phép "Trợ lý March 7th" dùng nó |
| ADB / adb | Công cụ nhỏ để máy tính giao tiếp với điện thoại Android, lộ trình máy tính sẽ dạy bạn tải và dùng |
| Nền | Trạng thái ứng dụng cũ vẫn tiếp tục hoạt động khi bạn chuyển sang ứng dụng khác |

Có thể nhớ cả quy trình thế này: **cài công cụ trước → cho công cụ bắt đầu hoạt động → cho phép trợ lý dùng công cụ.**

### 2.2 Chuẩn bị những thứ này trước lần làm đầu tiên

1. Để điện thoại đủ pin, giữ máy mở khóa trong lúc thao tác.
2. Nhớ mật khẩu khóa màn hình của máy. Một số hệ thống sẽ hỏi nó khi bật tùy chọn nhà phát triển.
3. Cách không dây thì chuẩn bị một Wi-Fi trước. Router ở nhà được, điểm phát sóng của một điện thoại khác cũng được; **là máy này kết nối vào điểm phát sóng của máy kia**.
4. Cách máy tính thì chuẩn bị một cáp USB truyền được dữ liệu. Cáp sạc được chưa chắc truyền được dữ liệu.
5. Dành cho mình vài phút, làm xong một lộ trình theo thứ tự trước, không cần đồng thời sửa các cài đặt khác.

Gỡ lỗi không dây dùng mạng nội bộ. Tải phần mềm thì cần mạng; bản thân việc ghép nối không cần mua dữ liệu, quét mã trả phí hay nhân viên hỗ trợ từ xa. Dùng Wi-Fi gia đình là dễ thao tác nhất.

### 2.3 Ưu tiên dùng gói cài tích hợp trong trợ lý

Trợ lý có sẵn gói cài Shizuku, không cần đi tìm ở nơi khác: Android 16 trở xuống dùng bản chính thức 13.6.0, Android 17 trở lên dùng bản tương thích 13.7.0 do thedjchi bảo trì (nhánh bên thứ ba).

1. Mở "Trợ lý March 7th".
2. Ở trang chủ tìm "Hoàn tất cấp quyền trước (先完成授权)", bấm "Đi hoàn tất cấp quyền (去完成授权)".
3. Vào "Hướng dẫn quyền (权限引导)" rồi chọn **Shizuku**.
4. Ở bước "Cài Shizuku (安装 Shizuku)", bấm "Cài ngoại tuyến (离线安装)".
5. Nếu hệ thống báo cần cấp quyền, vào trang quyền của hệ thống, chỉ cho phép **Trợ lý March 7th** cài ứng dụng không rõ nguồn gốc, rồi quay lại trợ lý, bấm "Cài ngoại tuyến (离线安装)" thêm lần nữa.
6. Ở màn hình cài đặt của hệ thống bấm "Cài đặt", chờ tới khi cài xong.
7. Mở Shizuku. Lần đầu trang chủ hiển thị chưa chạy là bình thường, chương sau mới bắt đầu kích hoạt.

Đã cài sẵn Shizuku hoạt động bình thường thì có thể mở nó ra làm tiếp luôn. Bản chính thức cũ gặp vấn đề trên Android 17 thì đổi sang bản tương thích theo mục 8.9.

### 2.4 Cũng có thể tự tải Shizuku

Khi cài ngoại tuyến thất bại, hoặc muốn tự tải, Android 16 trở xuống có thể bấm "Trang phát hành chính thức (官方发布页)" trong hướng dẫn quyền, hoặc dùng các lối vào chính thức bên dưới; Android 17 trở lên thì nút là "Trang phát hành bản tương thích (兼容版发布页)", trỏ tới [trang phát hành thedjchi 13.7.0](https://github.com/thedjchi/Shizuku/releases/tag/v13.7.0-thedjchi).

- [Trang web chính thức của Shizuku][S5]
- [Trang phát hành GitHub chính thức của Shizuku][S6]

Cách làm trên điện thoại:

1. Dùng trình duyệt mở trang phát hành hợp với phiên bản Android của mình.
2. Ở lối tải chọn GitHub; vào trang phát hành rồi tìm **Assets**, bấm mở nó.
3. Tải gói cài Shizuku có tên tệp kết thúc bằng **`.apk`**.
4. Đừng chọn "Source code (zip)" hoặc "Source code (tar.gz)", đó là mã nguồn cho nhà phát triển.
5. Tải xong thì bấm vào gói cài. Không tìm thấy thì mở lịch sử "Tải xuống" của trình duyệt, hoặc "Quản lý tệp → Tải xuống" của điện thoại.
6. Nếu hệ thống báo không cho cài ứng dụng không rõ nguồn gốc, chỉ cho phép trình duyệt hoặc trình quản lý tệp đang dùng để cài, rồi quay lại làm tiếp.
7. Xong thì mở Shizuku.

**Chọn phiên bản:** ưu tiên dùng gói tích hợp mà trợ lý chọn theo phiên bản Android. Đã có bản hoạt động bình thường thì có thể làm theo bài này trước; đừng vì hướng dẫn cũ của người khác ghi một phiên bản nào đó mà gỡ ra cài lại. Khác biệt phiên bản trên Android 17 xem mục 8.9. Lệnh khởi động trên máy tính phải lấy theo lệnh do **Shizuku bạn đang cài** hiển thị, xem chi tiết ở [mục 5.6](#_56-lấy-lệnh-khởi-động-riêng-cho-điện-thoại-này-trên-chính-điện-thoại-của-bạn).

## 3. Mở tùy chọn nhà phát triển theo hãng

**Chương này chỉ đọc phần của hãng mình.** Làm xong thì theo gợi ý nhảy tới Cách A hoặc Cách B.

"Bấm liên tục 7 lần" dưới đây nghĩa là: bấm liên tục vài lần vào **cùng một dòng chữ phiên bản**, thấy thông báo như "Đã bật chế độ nhà phát triển", "Bạn đã ở chế độ nhà phát triển" thì dừng. Một số hệ thống cần số lần hơi khác, lấy theo thông báo trên màn hình.

Nếu hệ thống hỏi mật khẩu, nhập mật khẩu thường dùng để mở khóa máy. Không phải bắt bạn đăng ký tài khoản nhà phát triển mới.

### 3.1 Xiaomi / Redmi / POCO: HyperOS, MIUI

#### Bước 1: làm tùy chọn nhà phát triển hiện ra

1. Mở "Cài đặt".
2. Bấm "Thiết bị của tôi" hoặc "Giới thiệu về điện thoại".
3. Nếu trang có sẵn "Phiên bản OS", bấm liên tục vào dòng này; nếu không có, vào "Tất cả thông số" trước.
4. Tìm **"Phiên bản OS"**, bấm liên tục cho tới khi có thông báo đã vào chế độ nhà phát triển.
5. Trên MIUI cũ, vị trí tương ứng có thể là "Tất cả thông số → Phiên bản MIUI", thứ cần bấm là **Phiên bản MIUI**.
6. Quay về trang ngoài cùng của Cài đặt.
7. Bấm "Cài đặt bổ sung".
8. Kéo xuống tìm "Tùy chọn nhà phát triển", bấm vào.
9. Nếu công tắc tổng ở trên cùng đang tắt, bật nó lên.

Không tìm thấy thì tìm "Tùy chọn nhà phát triển" ở ô tìm kiếm trên cùng của Cài đặt. Nếu vẫn không có kết quả, quay lại xác nhận dòng vừa bấm là **Phiên bản OS / MIUI**; dòng "Phiên bản Android" có thể chỉ mở easter egg.

Đường dẫn dựa theo [giải thích chính thức của Xiaomi về tùy chọn nhà phát triển][S7], cũng có thể đối chiếu [video hướng dẫn 02:23～02:32][V2].

#### Bước 2: bật công tắc gỡ lỗi

1. Trong tùy chọn nhà phát triển kéo xuống tìm nhóm "Gỡ lỗi".
2. Bật **"Gỡ lỗi USB"**.
3. Có cảnh báo đếm ngược thì chờ đếm ngược xong, đọc rồi xác nhận.
4. March 7th cần mô phỏng chạm: kiểm tra tiếp **"Gỡ lỗi USB (Cài đặt bảo mật)"**, máy có mục này thì bật lên, và hoàn tất các xác nhận hệ thống yêu cầu.
5. Nếu hệ thống yêu cầu đăng nhập tài khoản Xiaomi, xác minh qua mạng hoặc lắp thẻ SIM, hãy làm theo yêu cầu thực tế máy hiển thị; không phải phiên bản nào cũng có điều kiện xác minh giống nhau.
6. Android 11 trở lên thì tìm tiếp "Gỡ lỗi không dây". Tìm thấy thì vào [Cách A](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây); Android 10 hoặc không tìm thấy lối vào này, vào [Cách B](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

**"Gỡ lỗi USB" và "Gỡ lỗi USB (Cài đặt bảo mật)" là hai công tắc.** Cái trước đã bật không có nghĩa là cái sau cũng bật. Quan hệ giữa cài đặt bảo mật bổ sung và mô phỏng chạm xem [sổ tay Shizuku][S1] và mục [Lưu ý trong lúc chạy](/assets/docs/Android_vi_VN.md#lưu-ý-trong-lúc-chạy) của hướng dẫn bản Android.

#### Hai vấn đề người dùng Xiaomi hay gặp nhất

- **Shizuku cứ không tìm thấy dịch vụ ghép nối:** theo [cài đặt chạy nền](#_73-chỉ-khi-chuyển-sang-nền-là-thất-bại-không-tìm-thấy-dịch-vụ-hoặc-hay-mất-kết-nối-mới-kiểm-tra-các-cài-đặt-này) đổi chế độ tiết kiệm pin của Shizuku thành "Không hạn chế", rồi thử lại.
- **Vừa bấm "Nhập mã ghép nối" trong thông báo là thất bại:** MIUI cũ có thể kiểm tra "Quản lý thông báo → Cài đặt hiển thị thông báo → Kiểu gốc". Có mục này thì đổi sang rồi ghép nối lại; HyperOS không có mục này thì bỏ qua, chuyển sang lộ trình máy tính là được. Xem [sổ tay Shizuku][S1].

Kích hoạt Shizuku không cần mở khóa Bootloader (trình nạp khởi động, còn gọi là khóa BL), cũng không cần bật "Mở khóa OEM". **Khi thao tác vẫn cần mở khóa màn hình bình thường.** Đừng bê nguyên cách "Tắt tối ưu hóa hệ thống" của hãng khác sang Xiaomi.

### 3.2 vivo / iQOO: OriginOS, Funtouch OS

#### Bước 1: mở tùy chọn nhà phát triển

1. Mở "Cài đặt".
2. Bấm "Giới thiệu về điện thoại". Máy tính bảng có thể gọi là "Giới thiệu về máy tính bảng".
3. Vào "Thông tin phiên bản".
4. Tìm **"Số phiên bản phần mềm"**, bấm liên tục khoảng 7 lần, cho tới khi có thông báo đã bật chế độ nhà phát triển.
5. Quay về trang chính của Cài đặt.
6. Vào "Quản lý hệ thống và nâng cấp", tìm "Tùy chọn nhà phát triển".
7. Một số hệ thống cũ đặt nhóm này ở "Quản lý hệ thống" hoặc "Cài đặt khác"; cũng có thể tìm "Tùy chọn nhà phát triển" trong Cài đặt.
8. Giữ công tắc tổng trên cùng bật, tìm và bật "Gỡ lỗi USB".

Lối vào mới ở trên dựa theo [sổ tay sử dụng chính thức vivo X200][S8]. Máy cũ nếu không có "Giới thiệu về điện thoại → Thông tin phiên bản", hãy kiểm tra "Thiết bị của tôi → Thêm thông số → Số phiên bản phần mềm".

Tên tương ứng thường gặp trên giao diện Tiếng Anh của Funtouch OS bản quốc tế là:

**Settings → About phone → Software information → Build number**; tùy chọn nhà phát triển ở **System → Developer options**. Cụ thể lấy theo menu trên máy. Xem [sổ tay sử dụng vivo bản quốc tế][S9].

#### Bước 2: chọn cách khởi động

1. Trong tùy chọn nhà phát triển tìm "Gỡ lỗi không dây".
2. Tìm thấy thì kết nối Wi-Fi trước, rồi vào [Cách A](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây).
3. Android 10 hoặc không có lối vào này, vào [Cách B](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

#### Người dùng vivo cần chú ý thêm

- Khi ghép nối, chuyển sang cài đặt rồi cứ không tìm thấy dịch vụ, hãy ưu tiên bật "Cho phép tiêu thụ điện năng cao khi chạy nền / Cho phép chạy nền" cho Shizuku, thao tác cụ thể xem [cài đặt chạy nền](#_73-chỉ-khi-chuyển-sang-nền-là-thất-bại-không-tìm-thấy-dịch-vụ-hoặc-hay-mất-kết-nối-mới-kiểm-tra-các-cài-đặt-này).
- **"Mô phỏng nhấn qua USB" giải quyết vấn đề quyền chạm về sau.** Chỉ khi Shizuku đã chạy, trợ lý đã được cấp quyền, mà vẫn báo không thể mô phỏng chạm, mới kiểm tra xem trong tùy chọn nhà phát triển có nó không; có thì bật rồi thử lại. Tùy chọn này chỉ có trên một số máy vivo, xem [giải thích vấn đề chính thức của NetEase Airtest][S11].
- Không có "Mô phỏng nhấn qua USB" thì bỏ qua, không cần vì tìm nó mà sửa các cài đặt không liên quan như bàn phím an toàn, bảo vệ thanh toán.

### 3.3 OPPO / OnePlus / realme: ColorOS, OxygenOS, realme UI

#### Bước 1: mở tùy chọn nhà phát triển

1. Mở "Cài đặt".
2. Bấm "Giới thiệu về máy" hoặc "Giới thiệu về điện thoại".
3. Vào "Thông tin phiên bản" hoặc "Phiên bản".
4. Tìm **"Số bản dựng"**, bấm liên tục khoảng 7 lần vào dòng này.
5. Giao diện Tiếng Anh có thể ghi **Build number, Version number hoặc Version No.**, bên cạnh thường là một dãy dài số và chữ.
6. Nhập mật khẩu khóa màn hình theo yêu cầu, chờ tới khi có thông báo đã bật chế độ nhà phát triển.
7. Quay về trang chính của Cài đặt, vào "Hệ thống và cập nhật → Tùy chọn nhà phát triển".
8. Bản cũ có thể nằm trong "Cài đặt khác" hoặc "Cài đặt hệ thống". Không tìm thấy thì tìm thẳng "Tùy chọn nhà phát triển".
9. Giữ công tắc tổng trên cùng bật, bật "Gỡ lỗi USB".

OPPO chính thức đưa ra lối vào khác nhau cho hệ thống mới và cũ, xem [giải thích tùy chọn nhà phát triển][S12] và [giải thích gỡ lỗi USB][S13]; lối vào tương ứng của realme xem [hỗ trợ chính thức của realme][S14].

#### Bước 2: ghép nối, khởi động theo quy trình chung trước

Trong tùy chọn nhà phát triển tìm "Gỡ lỗi không dây", làm theo [Cách A](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây). Không có "Gỡ lỗi không dây" thì đi [Cách B](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

**Nếu đã hiển thị đang chạy, cũng không có cảnh báo như quyền ADB bị hạn chế, hãy đi cấp quyền cho trợ lý trước, không cần vì muốn bật đủ các công tắc trong hướng dẫn mà tiếp tục sửa hệ thống.**

#### Bước 3: gặp "Quyền ADB bị hạn chế / Nhà sản xuất đã hạn chế quyền" hoặc chạm không có tác dụng, xử lý theo tên đầy đủ của công tắc

Dòng ColorOS dễ đọc ngược nhất ở bước này. Dù trang chủ Shizuku đã hiển thị "Đang chạy", một số firmware khi chưa mở công tắc này vẫn khiến mô phỏng chạm ở nền không phản hồi (ví dụ cứ kẹt ở màn hình tiêu đề bấm không được). Hãy xem **tên đầy đủ** máy hiển thị:

| Tên bạn thấy | Nên đặt thế nào |
| --- | --- |
| Giám sát quyền / Permission monitoring | **Tắt** |
| Tắt giám sát quyền / Vô hiệu hóa giám sát quyền / Disable permission monitoring | **Bật** |
| Tắt tối ưu hóa hệ thống / Disable system optimization / Disable system optimisation | **Bật**, chỉ dùng cho firmware gặp vấn đề quyền tương ứng và có tùy chọn này |

"Tắt giám sát quyền" đã có chữ "Tắt" ở trước, nên phải **bật** công tắc này thì mới dừng việc chặn quyền bổ sung. Không phải thấy chữ "giám sát" là cứ tắt hết.

Giao diện cũ có thể đối chiếu [video thao tác thực tế chính thức của MAA 02:10～02:19][M1]; giao diện mới và chuyện đổi tên có [bản ghi vấn đề gốc của Shizuku #2149][S16] hỗ trợ đối chiếu.

#### Không tìm thấy "Tắt giám sát quyền" thì làm sao

Kiểm tra theo thứ tự này:

1. Trước tiên tìm "Tắt tối ưu hóa hệ thống" hoặc tên đầy đủ tương tự trong tùy chọn nhà phát triển.
2. Tìm thấy thì xử lý theo bảng trên, không cần đổi ngôn ngữ.
3. **Thật sự không tìm thấy, và Shizuku báo lỗi quyền hoặc trợ lý chạm không phản hồi khi chạy**, mới thử tạm chuyển sang Tiếng Anh.
4. Trước khi chuyển, tìm "Ngôn ngữ" trong Cài đặt, tìm trang "Ngôn ngữ và khu vực" hiện tại, nhớ cách quay lại.
5. Đổi ngôn ngữ hiển thị hệ thống thành **English**. Có hệ thống phải "Thêm ngôn ngữ" trước, rồi đặt Tiếng Anh làm ngôn ngữ hệ thống hoặc chuyển lên đầu.
6. Quay về **Settings**, tìm **Developer options**. Cũng có thể nằm dưới **System & update**, **System & updates** hoặc **Additional settings**.
7. Kéo xuống cuối (thường ở trên **Autofill**), tìm **Disable system optimization / Disable system optimisation**, bật nó.
8. Khi hệ thống bật thông báo về ảnh hưởng tới pin, chức năng và bảo vệ an toàn, bấm **Turn on anyway** ở dưới cùng (đừng bấm Not now ở trên). Không tìm thấy đúng tên thì dừng nhánh này, giữ lại thông tin lỗi, đừng bật các công tắc khác có tên na ná.
9. Quay lại trang ngôn ngữ **Language & region** hoặc **Languages & region**, đổi ngôn ngữ hiển thị về lại Tiếng Việt, không ảnh hưởng công tắc đã bật.
10. Quay lại Shizuku thử khởi động lại; nếu dịch vụ vốn đã chạy mà chạm hoặc quyền vẫn không thay đổi, làm theo [mục 7.5](#_75-khi-hướng-dẫn-bảo-bạn-khởi-động-lại-dịch-vụ-shizuku-bấm-cụ-thể-thế-nào) "Dừng Shizuku → khởi động lại", rồi quay về trợ lý kiểm tra lại cấp quyền và thử lại.

Cách này xuất hiện trong báo cáo gốc của các firmware cụ thể như OnePlus Ace 6 / ColorOS 16.0.7, video thao tác thực tế chính thức của MAA cũng có bước chuyển Tiếng Anh. Một số phiên bản ColorOS mới hơn đã hiển thị thẳng tùy chọn tương ứng, nên **không bắt mọi người phải chuyển Tiếng Anh**. Xem [vấn đề Shizuku #2149][S16], [#374][S17] và [video thao tác MAA 03:08～03:53][M2].

Công tắc cấp hệ thống này khác với việc "chỉ hủy tối ưu hóa pin cho Shizuku". Khởi động được bình thường thì ưu tiên giữ nguyên cài đặt cũ.

### 3.4 Honor: MagicOS, Magic UI

1. Mở "Cài đặt".
2. Vào "Giới thiệu về điện thoại"; máy tính bảng thì vào "Giới thiệu về máy tính bảng".
3. Tìm "Số bản dựng", bấm liên tục khoảng 7 lần.
4. Nhập mật khẩu khóa màn hình theo yêu cầu, thấy thông báo đã bật chế độ nhà phát triển thì quay lại.
5. Vào "Hệ thống và cập nhật".
6. Bấm **"Tùy chọn nhà phát triển"** (bản Tiếng Trung của Honor hay dùng chữ "开发人员选项", cùng loại lối vào với "开发者选项").
7. Giữ công tắc tổng bật, bật "Gỡ lỗi USB".
8. Trong trang tìm "Gỡ lỗi không dây": có thì làm theo [Cách A](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây); không có thì làm theo [Cách B](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

Lối vào nhà phát triển ở trên dựa theo [hỗ trợ chính thức của Honor][S18].

**Hai cái tên cần phân biệt:**

- Bài này dùng **gỡ lỗi USB / gỡ lỗi không dây / ADB**.
- **HDB** là một chức năng kết nối khác do trợ lý điện thoại (HiSuite) dùng. Bật HDB không có nghĩa là Shizuku đã khởi động, cũng không cần cài riêng trợ lý điện thoại của Honor để ghép nối không dây.

Nếu Shizuku hay biến mất khi ghép nối, hoặc chuyển sang cài đặt là không tìm thấy dịch vụ, hãy theo [cài đặt chạy nền](#_73-chỉ-khi-chuyển-sang-nền-là-thất-bại-không-tìm-thấy-dịch-vụ-hoặc-hay-mất-kết-nối-mới-kiểm-tra-các-cài-đặt-này) tắt "Tự động quản lý" cho nó, cho phép hoạt động nền.

Nếu ở cách USB công tắc gỡ lỗi tự tắt, chỉ sạc thì không kết nối được, hãy kiểm tra máy có mục "Cho phép gỡ lỗi ADB ở chế độ 'Chỉ sạc'" không. Có mục này và đúng triệu chứng này thì mới bật; ghép nối không dây không cần kẹt lại vì tìm nó. Tham khảo [trả lời trên cộng đồng Honor][S19].

### 3.5 Huawei: phân biệt rõ hai trường hợp HarmonyOS / EMUI trước

#### Trường hợp 1: HarmonyOS 2～4.3 / EMUI hỗ trợ ứng dụng Android gốc

[Giải thích chính thức của Huawei][S15] chỉ rõ: các hệ thống này không có mục cài đặt gỡ lỗi không dây, khuyên dùng gỡ lỗi USB có dây.

Vì vậy, khi không tìm thấy "Gỡ lỗi không dây", **đi thẳng lộ trình máy tính USB**, không cần cứ tìm cái menu không tồn tại này.

1. Mở "Cài đặt → Giới thiệu về điện thoại / Giới thiệu về máy tính bảng".
2. Bấm liên tục "Số bản dựng"; một số giao diện HarmonyOS hiển thị là "Phiên bản HarmonyOS / Số phiên bản HarmonyOS", thấy thông báo đã bật chế độ nhà phát triển thì dừng.
3. Nếu cần xác minh mật khẩu, nhập mật khẩu khóa màn hình của máy.
4. Quay về Cài đặt, vào "Hệ thống và cập nhật → Tùy chọn nhà phát triển".
5. Bật "Gỡ lỗi USB".
6. Tìm **"Cho phép gỡ lỗi ADB ở chế độ 'Chỉ sạc'"**, máy có mục này thì bật. Nó giúp tránh việc gỡ lỗi bị tắt ở chế độ sạc.
7. Vào [Cách B: máy tính USB](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

Nếu công tắc gỡ lỗi USB không bật được, trước tiên xác nhận đang ở không gian chính của chủ máy, rồi kiểm tra cáp và chế độ kết nối. Hạn chế của chế độ quản lý từ nhà sản xuất nên do chủ thiết bị hoặc quản trị viên xử lý, đừng làm theo các hướng dẫn không rõ ràng để lách quản lý. Xem [xử lý lỗi gỡ lỗi USB của Huawei][S20], [lối vào tùy chọn nhà phát triển][S21].

#### Trường hợp 2: HarmonyOS NEXT / hệ thống gốc HarmonyOS 5 trở lên

**Lộ trình Shizuku bản gốc + Android ADB của hướng dẫn này không áp dụng cho môi trường gốc của nó.**

Một số hệ thống hiện chạy được một số APK qua môi trường tương thích như "卓易通" (Zhuoyitong), nhưng đó là một lớp môi trường chạy khác; ứng dụng Android cài vào môi trường tương thích không có nghĩa là đã có quyền Shizuku cho hệ thống điện thoại gốc. Xem [giải thích chính thức của Huawei][S22].

Hiện chưa có cách kích hoạt Shizuku gốc nào đã được xác minh, người mới làm theo được, trợ lý bản Android tạm thời cũng không dùng được trên loại hệ thống này. Hãy chuyển sang thiết bị khác đáp ứng [yêu cầu bản Android](/assets/docs/Android_vi_VN.md#chuẩn-bị-trước-khi-dùng), hoặc dùng [bản PC](/assets/docs/Tutorial_vi_VN.md); đừng vì hướng dẫn này mà hạ cấp, flash ROM.

### 3.6 Lenovo, nubia / RedMagic, Samsung và các Android khác

Dưới đây là các lối vào bổ sung. Các hệ thống phổ biến ở trên đã có chương riêng đầy đủ; ở đây đưa ra điểm bắt đầu theo tài liệu hỗ trợ công khai của hãng, **khi menu của firmware mới thay đổi, hãy dùng tìm kiếm trong Cài đặt trước, chọn lộ trình theo lối vào "Gỡ lỗi không dây" thực tế**.

| Hệ thống / Hãng | Hiện tùy chọn nhà phát triển | Vào cài đặt gỡ lỗi | Nguồn |
| --- | --- | --- | --- |
| Máy tính bảng Lenovo Xiaoxin ZUI | Cài đặt → Giới thiệu về máy tính bảng, bấm liên tục "Số phiên bản ZUI" khoảng 7 lần | Cài đặt → Cài đặt chung → Tùy chọn nhà phát triển; một số mẫu nằm dưới "Hệ thống" | [Cơ sở kiến thức chính thức của Lenovo][S23] |
| nubia / RedMagic | Cài đặt → Giới thiệu về điện thoại, bấm liên tục "Số bản dựng" khoảng 7 lần | Cài đặt → Cài đặt nâng cao → Tùy chọn nhà phát triển → Gỡ lỗi USB | [Câu hỏi thường gặp chính thức của RedMagic][S24] |
| Samsung One UI | Cài đặt → Thông tin điện thoại → Thông tin phần mềm, bấm liên tục "Số hiệu bản tạo (Build number)" khoảng 7 lần | Quay về cuối trang chính Cài đặt → Tùy chọn nhà phát triển | [Giải thích chính thức của Samsung][S25] |
| Google Pixel / hệ thống gần Android gốc | Cài đặt → Giới thiệu về điện thoại, bấm liên tục "Số bản dựng (Build number)" khoảng 7 lần | Cài đặt → Hệ thống → Tùy chọn cho nhà phát triển; bản cũ có thể phải bấm "Nâng cao" trước | [Giải thích tùy chọn nhà phát triển của Android][S26] |

Bảng Lenovo dùng đường dẫn ZUI chính thức, không đảm bảo tên trong mỗi bản ZUXOS hoàn toàn giống nhau; đường dẫn chính thức của RedMagic cũng không có nghĩa là đã thử thực tế từng bản firmware Nebula AIOS / MyOS / REDMAGIC OS.

Vào tùy chọn nhà phát triển rồi:

1. Giữ công tắc tổng bật.
2. Bật "Gỡ lỗi USB".
3. Tìm thấy "Gỡ lỗi không dây" thì dùng [Cách A](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây).
4. Android 10 hoặc thiếu mục này thì dùng [Cách B](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb).

Samsung nếu báo rõ lệnh USB bị "Auto Blocker / Trình chặn tự động" chặn, thì mới kiểm tra theo [xử lý lỗi liên quan Samsung](#_86-samsung-báo-auto-blocker-chặn-cài-đặt-hoặc-thao-tác-usb); không cần sửa nó ngay từ đầu.

## 4. Cách A: chỉ dùng điện thoại, kích hoạt qua gỡ lỗi không dây

**Áp dụng: Android 11 trở lên, và máy có "Gỡ lỗi không dây".**

Làm xong phần chuẩn bị tùy chọn nhà phát triển của hãng mình trước. Mọi thao tác dưới đây đều làm trên **cùng một điện thoại sẽ chạy trợ lý**.

Chương này chia quy trình ghép nối chính thức và giao diện bản gốc hiện tại thành các bước nhỏ; các lối vào liên quan có thể đối chiếu [mã nguồn giao diện Tiếng Trung của Shizuku][S27], [sổ tay chính thức][S1], cả đoạn quy trình cũng có thể xem [video hướng dẫn 03:28～05:23][V1].

### 4.1 Xác nhận điện thoại đã kết nối Wi-Fi

1. Mở "Cài đặt → WLAN / Wi-Fi".
2. Bấm vào mạng muốn dùng, nhập mật khẩu Wi-Fi để kết nối.
3. Chờ bên cạnh tên mạng hiện "Đã kết nối".
4. Tạm thời đừng đổi mạng trong lúc ghép nối.

Thanh trạng thái chỉ có "4G / 5G" thì chưa tính là đã kết nối Wi-Fi. Nhà không có router, có thể nhờ một điện thoại khác phát điểm truy cập, rồi cho máy hiện tại kết nối vào.

### 4.2 Bấm "Ghép nối" trong Shizuku trước

1. Mở **Shizuku**. Có thể mở từ màn hình chính, cũng có thể bấm "Mở Shizuku (打开 Shizuku)" trong hướng dẫn quyền của trợ lý.
2. Tìm thẻ có tiêu đề "Khởi động qua gỡ lỗi không dây" (Start via Wireless debugging).
3. Bấm **"Ghép nối" (Pairing)** trong thẻ.
4. Nếu hệ thống hỏi có cho phép Shizuku gửi thông báo không, chọn "Cho phép".
5. Nếu trang báo thông báo bị tắt, bấm "Cài đặt thông báo", bật "Cho phép thông báo", rồi quay lại trang hướng dẫn ghép nối.

**Phải bật quyền thông báo.** Shizuku bản gốc trên điện thoại thông thường nhận mã ghép nối qua ô nhập trong thông báo. Không phải cấp quyền "đọc toàn bộ thông báo", cũng không phải bật "Quyền truy cập thông báo".

### 4.3 Vào "Gỡ lỗi không dây" của hệ thống điện thoại

1. Trong hướng dẫn ghép nối của Shizuku bấm "Tùy chọn nhà phát triển" (Developer options); cũng có thể tự quay lại lối vào trong cài đặt hệ thống.
2. Xác nhận "Gỡ lỗi USB" đang bật.
3. Kéo xuống tìm **"Gỡ lỗi không dây"**.
4. Bật công tắc bên phải nó.
5. Nếu hỏi "Cho phép gỡ lỗi không dây trên mạng này?", bấm "Cho phép". Nếu đây là Wi-Fi gia đình quen thuộc, có thể tích "Luôn cho phép trên mạng này".
6. **Bấm thêm vào dòng có chữ "Gỡ lỗi không dây", để vào trang chi tiết.**

Bước này có hai thao tác khác nhau: **công tắc nhỏ bên phải để bật chức năng, chữ bên trái để vào trang tiếp theo.** Nếu bạn chỉ thấy một công tắc, không thấy nút ghép nối, thường là vì chưa bấm vào trong.

### 4.4 Mở cửa sổ mã ghép nối sáu chữ số

1. Ở trang chi tiết gỡ lỗi không dây tìm **"Ghép nối thiết bị bằng mã ghép nối"**, bấm vào.
2. Đừng chọn "Ghép nối thiết bị bằng mã QR".
3. Màn hình sẽ hiện một cửa sổ, có chữ như "Mã ghép nối Wi-Fi", bên dưới thường là **6 chữ số**.
4. Nhớ 6 chữ số này, hoặc chép ra giấy trước.
5. **Giữ cửa sổ này mở. Lúc này đừng bấm quay lại, đừng bấm hủy, cũng đừng về màn hình chính.**

Trong cửa sổ có thể còn hiển thị địa chỉ IP và cổng, ví dụ `192.168.x.x:12345`. Bước ghép nối qua thông báo thông thường dùng **mã ghép nối sáu chữ số**, không phải số cổng sau dấu hai chấm.

Mã ghép nối chỉ có hiệu lực trong lượt hiện tại. Đừng nhập số trong video, cũng đừng nhập mã cũ trên ảnh chụp lần trước.

### 4.5 Giữ cửa sổ ghép nối mở, kéo thông báo xuống để nhập số

1. Đặt ngón tay ở **mép trên cùng** màn hình, vuốt xuống để kéo thanh thông báo ra.
2. Nếu kéo ra chỉ có các nút Wi-Fi, Bluetooth, độ sáng... mà không có thông báo, hãy thu lại, rồi kéo xuống từ phía trên ở bên kia màn hình. Một số hệ thống chia trung tâm điều khiển và thông báo ra hai bên.
3. Tìm thông báo từ **Shizuku**.
4. Nó có thể hiển thị "Đang tìm dịch vụ ghép nối" trước; tìm thấy rồi sẽ hiện **"Nhập mã ghép nối"**.
5. Nếu thông báo chỉ hiển thị một dòng, bấm mũi tên nhỏ hoặc nút mở rộng bên phải.
6. Bấm "Nhập mã ghép nối", nhập 6 chữ số vừa ghi lại.
7. Bấm mũi tên gửi / nút xác nhận cạnh ô nhập.
8. Chờ thông báo hiển thị "Ghép nối thành công".

**Đừng vì điền mã mà chuyển về trang chủ Shizuku tìm ô nhập trước.** Ở lại phía trên cửa sổ mã ghép nối của hệ thống, kéo thông báo xuống để nhập, là cách ít bị mất lượt ghép nối giữa chừng nhất.

Nếu vừa mở ô nhập đã thất bại, hoặc thông báo cứ không tìm thấy dịch vụ ghép nối, chuyển tới [xử lý vấn đề ghép nối](#_82-không-có-thông-báo-ghép-nối-shizuku-không-tìm-thấy-ô-nhập), không cần cài lại phần mềm.

### 4.6 Ghép nối thành công rồi, còn phải khởi động thật sự

1. Thấy "Ghép nối thành công" rồi, giờ có thể đóng cửa sổ mã ghép nối.
2. Quay về trang chủ Shizuku.
3. Trong thẻ **"Khởi động qua gỡ lỗi không dây"** bấm **"Khởi động" (Start)**.
4. Màn hình có thể hiện nhiều chữ Tiếng Anh và số, đó là nhật ký khởi động. Cứ chờ nó xong, không cần nhập gì.
5. Quay về trang chủ, xác nhận trên cùng hiển thị **"Shizuku đang chạy"** hoặc trạng thái chạy tương tự.

Danh sách "Thiết bị đã ghép nối" xuất hiện `shizuku` chỉ cho biết quan hệ ghép nối đã được lập. **Trang chủ hiển thị đang chạy, mới có nghĩa là dịch vụ khởi động thành công.**

### 4.7 Giờ đi cấp quyền cho trợ lý

Shizuku hiển thị đang chạy rồi thì vào thẳng [Chương 6: cấp quyền cho Trợ lý March 7th](#_6-bước-cuối-cho-phép-trợ-lý-march-7th-dùng-shizuku).

Không cần làm lộ trình máy tính bên dưới nữa.

## 5. Cách B: kích hoạt qua máy tính và cáp USB

**Áp dụng: Android 10, thiết bị không có gỡ lỗi không dây, thiết bị làm cách không dây thất bại nhiều lần.**

Lộ trình này dùng máy tính giúp điện thoại khởi động Shizuku một lần. Xong rồi, trợ lý vẫn chạy trên điện thoại; không phải để trợ lý bản PC điều khiển điện thoại suốt.

Chuẩn bị:

- Máy tính Windows / Mac / Linux của chính bạn hoặc đáng tin cậy.
- Một cáp USB hỗ trợ truyền dữ liệu.
- Shizuku đã cài trên điện thoại.
- Tùy chọn nhà phát triển và gỡ lỗi USB của máy đã bật.

### 5.1 Windows: tải và giải nén công cụ

1. **Trên trình duyệt máy tính** mở [trang tải SDK Platform-Tools chính thức của Google][S28].
2. Bấm **Download SDK Platform-Tools for Windows** (tải SDK Platform-Tools cho Windows).
3. Nếu hiện cửa sổ điều khoản, đọc và xác nhận rồi tải.
4. Tìm tệp ZIP đã tải. Cạnh lịch sử tải xuống của trình duyệt thường có "Hiển thị trong thư mục".
5. Bấm chuột phải vào ZIP, chọn "Extract All" (Giải nén tất cả), rồi bấm "Extract".
6. Mở thư mục vừa giải nén, vào tiếp **`platform-tools`**.
7. Xác nhận bên trong thấy **`adb.exe`**. Nếu hệ thống ẩn phần mở rộng, có thể chỉ hiển thị `adb`, loại là Application.

**Không cần tải cả bộ Android Studio, cũng không cần bấm đúp adb.exe.** Bấm đúp có thể chỉ chớp một cửa sổ đen, hướng dẫn này sẽ chạy nó trong cửa sổ lệnh ở bước sau.

### 5.2 Windows: mở PowerShell trong đúng thư mục

1. Giữ thư mục chứa `adb.exe` vừa rồi đang mở.
2. Bấm vào **thanh địa chỉ hiển thị đường dẫn thư mục ở phía trên** trình quản lý tệp, không phải ô tìm kiếm bên phải.
3. Xóa nội dung cũ trong thanh địa chỉ, nhập `powershell`.
4. Nhấn phím **Enter**.
5. Một cửa sổ lệnh sẽ mở. "Cửa sổ máy tính" nói ở phần sau chính là nó, tạm thời đừng đóng.
6. Sao chép dòng dưới đây, dán vào cửa sổ, rồi nhấn Enter:

```powershell
.\adb.exe version
```

Thấy **Android Debug Bridge version** và số phiên bản, nghĩa là vị trí đúng, công cụ cũng chạy được.

Nếu báo "không tìm thấy `.\adb.exe`", quay lại mục trước kiểm tra: phải mở cửa sổ ở đúng tầng thư mục thật sự chứa `adb.exe`, chứ không phải tệp ZIP bên ngoài hay thư mục tải xuống.

### 5.3 Mac: tải công cụ và mở Terminal

Người dùng Windows chuyển thẳng tới [mục 5.4](#_54-kết-nối-điện-thoại-để-máy-tính-nhận-ra-nó).

1. Trên Mac mở [trang tải Platform-Tools chính thức][S28], chọn bản Mac.
2. Tải xong bấm đúp ZIP, giải nén ra thư mục `platform-tools`.
3. Nhấn **Command + Space**, tìm "Terminal", mở ra.
4. Trong Terminal nhập `cd `, chú ý sau chữ có **một dấu cách**, khoan nhấn Enter.
5. Kéo thư mục `platform-tools` trong Finder vào Terminal. Cửa sổ sẽ tự điền đường dẫn thư mục.
6. Nhấn Enter, để vào thư mục này.
7. Nhập dòng dưới đây, nhấn Enter:

```bash
./adb version
```

Thấy **Android Debug Bridge version** là có thể làm tiếp.

Lệnh Windows phía sau bắt đầu bằng `.\adb.exe`, trên Mac tương ứng là **`./adb`**.

Người dùng Linux cũng tải bản Linux chính thức, giải nén, mở terminal trong `platform-tools`, dùng `./adb`. Nếu xuất hiện `no permissions`, xem [xử lý quyền USB trên Linux](#_87-linux-báo-no-permissions).

### 5.4 Kết nối điện thoại, để máy tính nhận ra nó

1. Giữ điện thoại mở khóa.
2. Xác nhận "Tùy chọn nhà phát triển" và "Gỡ lỗi USB" đã bật.
3. Dùng cáp nối điện thoại với máy tính.
4. Nếu trên điện thoại hiện menu "Mục đích USB", giữ chế độ hiện tại trước; nếu sau đó máy tính không nhận ra, thử "Truyền tệp".
5. Chạy lệnh tương ứng trong cửa sổ máy tính vừa rồi:

Windows:

```powershell
.\adb.exe devices
```

Mac / Linux:

```bash
./adb devices
```

6. **Nhìn ngay màn hình điện thoại.** Lần đầu thường sẽ hiện cửa sổ "Cho phép gỡ lỗi USB?".
7. Xác nhận đó là máy tính bạn vừa cắm vào, bấm "Cho phép / OK". Nếu đây là máy tính đáng tin cậy của mình, có thể tích "Luôn cho phép từ máy tính này".
8. Chạy lại lệnh `devices` y như vậy trên máy tính một lần nữa.

Khi thành công, đầu ra trông như:

```text
List of devices attached
mã-thiết-bị-ví-dụ    device
```

Dãy mã thiết bị phía trước mỗi điện thoại một khác, không cần giống ví dụ. **Quan trọng là phía sau là `device`.**

### 5.5 Xác nhận trạng thái thiết bị trước, đừng bỏ qua

| Đầu ra máy tính | Ý nghĩa | Làm gì tiếp |
| --- | --- | --- |
| Sau mã là `device` | Kết nối đã dùng được | Tiếp tục mục sau để khởi động Shizuku |
| `unauthorized` | Điện thoại chưa cho phép máy tính này gỡ lỗi | Xem cửa sổ bật lên trên điện thoại, cho phép rồi chạy lại `devices` |
| `offline` | Đã thấy thiết bị, nhưng kết nối chưa hoạt động bình thường | Mở khóa điện thoại, rút cắm lại cáp, rồi thử lại |
| Chỉ có tiêu đề, bên dưới trống | Máy tính chưa nhận ra điện thoại | Đổi cáp / cổng USB, xác nhận gỡ lỗi USB; khi cần xem xử lý driver |
| `more than one device/emulator` | Đang kết nối cùng lúc nhiều thiết bị hoặc giả lập | Thoát giả lập, rút các thiết bị khác trước, chỉ giữ điện thoại hiện tại |

`device` chỉ cho biết máy tính đã giao tiếp được với điện thoại, **chưa phải Shizuku đã khởi động**. Mục sau mới là thao tác khởi động.

Cơ chế xác nhận kết nối và cấp quyền dựa theo [tài liệu ADB của Google][S2].

### 5.6 Lấy lệnh khởi động "riêng cho điện thoại này" trên chính điện thoại của bạn

1. Mở **Shizuku** trên điện thoại.
2. Tìm **"Khởi động bằng cách kết nối máy tính"** (Start by connecting to a computer), có bản phía sau còn ghi "dùng adb".
3. Bấm **"Xem lệnh"** (View command).
4. Bấm "Sao chép" hoặc "Gửi", lấy **nguyên một dòng lệnh đầy đủ** hiển thị trong cửa sổ.
5. Chuyển dòng chữ này sang máy tính của mình. Có thể dùng cách như công cụ truyền tệp của bạn, ghi chú đồng bộ, rồi sao chép lại trên máy tính.
6. Đừng sao chép đường dẫn trên ảnh chụp của người khác; trong đó có thư mục liên quan tới **lần cài đặt này trên máy này**.
7. Trên máy tính chỉ sửa phần đầu:

| Hệ điều hành máy tính | Đổi `adb` ở đầu lệnh điện thoại thành |
| --- | --- |
| Windows PowerShell | `.\adb.exe` |
| Terminal Mac / Linux | `./adb` |

**Phần còn lại giữ nguyên, kể cả dấu cách, dấu gạch chéo, chữ hoa chữ thường.**

Ví dụ, khi điện thoại bản cũ hơn hiển thị dòng này:

```text
adb shell sh /sdcard/Android/data/moe.shizuku.privileged.api/start.sh
```

Trên Windows tương ứng là:

```powershell
.\adb.exe shell sh /sdcard/Android/data/moe.shizuku.privileged.api/start.sh
```

**Trên đây chỉ là ví dụ của bản cũ hơn. Điện thoại thực tế hiển thị lệnh khác thì dùng lệnh điện thoại hiển thị.**

Shizuku 13.6.0 đã chuyển sang dùng `libshizuku.so` trong thư mục cài đặt, khác với `start.sh` của bản cũ. Trang web chính thức cũ vẫn giữ lệnh cũ, nên "điện thoại của mình → Xem lệnh" đáng tin hơn chép một dòng cố định trên mạng. [Ghi chú phát hành 13.6.0][S3] [Mã nguồn khởi động 13.6.0][S29] [Mã nguồn khởi động 13.5.4][S30]

### 5.7 Chạy lệnh, kiểm tra điện thoại

1. Dán lệnh đầy đủ đã sửa phần đầu vào cùng cửa sổ trên máy tính.
2. Nhấn Enter.
3. Chờ đầu ra kết thúc, trong lúc đó giữ điện thoại kết nối.
4. Xem trang chủ Shizuku trên điện thoại.
5. Hiển thị **"Shizuku đang chạy"** là thành công.
6. Lúc này có thể thử rút cáp, rồi xem lại xem vẫn hiển thị đang chạy không.
7. Chạy bình thường thì vào [cấp quyền cho March 7th](#_6-bước-cuối-cho-phép-trợ-lý-march-7th-dùng-shizuku).

Nếu rút cáp là dừng ngay, xem công tắc gỡ lỗi "Chỉ sạc" của Huawei / Honor, và [xử lý dịch vụ bị dừng](#_74-dịch-vụ-khởi-động-xong-thì-dừng-rất-nhanh). Không cần cài lại trợ lý.

**Thiết bị Android 10 thông thường không Root: mỗi lần khởi động lại điện thoại, cần kết nối máy tính khởi động lại một lần; không cần tải lại công cụ.**

## 6. Bước cuối: cho phép Trợ lý March 7th dùng Shizuku

Điều kiện: trang chủ Shizuku đã hiển thị đang chạy.

1. Quay về "Trợ lý March 7th".
2. Ở trang chủ bấm "Đi hoàn tất cấp quyền (去完成授权)".
3. Trong hướng dẫn quyền, xác nhận đã chọn **Shizuku**.
4. Khi hai mục cài đặt và dịch vụ đã sẵn sàng, ở bước cho phép trợ lý dùng Shizuku bấm **"Cấp quyền (授权)"**.
5. Khi cửa sổ cấp quyền của Shizuku bật lên, xác nhận ứng dụng yêu cầu là "Trợ lý March 7th" (三月七小助手).
6. Bấm **"Luôn cho phép"** (Allow all the time).
7. Quay về trợ lý, thấy **"Quyền đã sẵn sàng (权限已就绪)"**.
8. Bấm "Về trang chủ (回到首页)".

Nếu không có cửa sổ bật lên:

1. Mở Shizuku.
2. Bấm vào dòng hiển thị "Đã cấp quyền cho X ứng dụng" ở trang chủ, vào "Quản lý ứng dụng" (Application management).
3. Tìm "三月七小助手" (Trợ lý March 7th), bật công tắc bên cạnh.
4. Quay về trợ lý xem lại trạng thái quyền.
5. Khi danh sách không có March 7th, hãy quay về March 7th bấm "Cấp quyền (授权)" một lần để nó gửi yêu cầu, rồi kiểm tra lại danh sách.

### Kiểm tra hoàn tất

- Trang chủ Shizuku hiển thị đang chạy.
- Trong Shizuku, Trợ lý March 7th đã được cấp quyền.
- Hướng dẫn quyền của March 7th hiển thị "Quyền đã sẵn sàng (权限已就绪)".

Hoàn tất cả ba mục này, **phần kích hoạt và cấp quyền Shizuku đã xong**.

Nếu sau đó game chưa đăng nhập, phiên bản game không đúng, màn hình ảo bị kẹt, hãy xem tiếp hướng dẫn chạy hoặc nhật ký của chính March 7th; các vấn đề này phải xử lý theo lỗi cụ thể, không cần quay lại từ đầu ghép nối lại.

## 7. Dùng lại về sau, khởi động lại điện thoại, tránh mất hiệu lực khi chạy nền

### 7.1 Lần dùng thứ hai, rốt cuộc có phải làm lại từ đầu không

Mở Shizuku xem trang chủ trước, rồi mới quyết định làm gì.

| Tình trạng bạn đang thấy | Nên làm gì |
| --- | --- |
| Shizuku vẫn đang chạy, March 7th cũng đã được cấp quyền | Dùng thẳng trợ lý |
| Shizuku không chạy, trước đây khởi động bằng gỡ lỗi không dây | Kết nối Wi-Fi, xác nhận gỡ lỗi không dây đã bật, quay về Shizuku bấm "Khởi động" |
| Shizuku không chạy, trước đây khởi động bằng máy tính USB | Kết nối máy tính, xác nhận `devices` là `device`, chạy lại lệnh khởi động Shizuku của máy này |
| Bấm khởi động không dây thì đòi ghép nối lại, hoặc bản ghi ghép nối đã bị xóa | Làm lại [các bước ghép nối ở mục 4.2～4.6](#_4-cách-a-chỉ-dùng-điện-thoại-kích-hoạt-qua-gỡ-lỗi-không-dây) |
| Shizuku đang chạy, March 7th vẫn báo chưa cấp quyền | Tới [chương 6](#_6-bước-cuối-cho-phép-trợ-lý-march-7th-dùng-shizuku), kiểm tra công tắc cấp quyền của March 7th |

**Khởi động lại dịch vụ, ghép nối lại, cài lại, là ba việc khác nhau.** Sau khi khởi động lại điện thoại bình thường, thường không cần cài lại Shizuku, cũng không cần xóa ghép nối cũ trước.

#### Vì sao có người khởi động lại máy thì tự khôi phục, có người thì không

Ghi chú phát hành Shizuku v13.6.0 đã thêm hỗ trợ **tự khởi động không cần Root trên Android 13 trở lên, trong môi trường Wi-Fi tin cậy**; thực tế có khôi phục được không còn phụ thuộc cách khởi động trước đó, quyền hệ thống, người dùng chủ máy và hành vi chạy nền của hãng. Vì vậy, bài này thống nhất dùng cách "**khởi động lại máy thì xem trang chủ trước; không chạy thì mới khởi động**". [Ghi chú phiên bản][S3] [Logic khởi động][S39]

Đừng hiểu "Cho phép tự khởi động nền" trong cài đặt là "chắc chắn kích hoạt Shizuku tự động mãi mãi". Chúng giải quyết các vấn đề khác nhau. Thiết bị thông thường không Root dùng Shizuku bản cũ, thiết bị thông thường không Root chạy Android 10, cùng các thiết bị chưa đáp ứng điều kiện của bản mới, vẫn phải khởi động thủ công.

### 7.2 Dùng xong có rút cáp, đổi mạng, tắt gỡ lỗi được không

- **Khởi động bằng máy tính USB thành công rồi, thường có thể rút cáp.** Lấy việc rút cáp xong trang chủ Shizuku vẫn hiển thị đang chạy làm chuẩn.
- **Đổi Wi-Fi hoặc rời Wi-Fi, hệ thống có thể tắt gỡ lỗi không dây.** Khi cần khởi động không dây lần nữa, kết nối lại Wi-Fi, và kiểm tra công tắc.
- **Kết nối gỡ lỗi không dây kết thúc, không nhất thiết là dịch vụ Shizuku đã dừng.** Căn cứ vẫn là trang chủ Shizuku; đừng chỉ nhìn thông báo hệ thống mà cài lại.
- **Khi cần tiếp tục dùng Shizuku, giữ tùy chọn nhà phát triển và gỡ lỗi USB.** Một số hệ thống tắt các công tắc này sẽ khiến dịch vụ dừng.
- **Nếu sau này không dùng nữa,** có thể ở trang chủ Shizuku bấm "Đã cấp quyền cho X ứng dụng", thu hồi quyền của March 7th trong "Quản lý ứng dụng", rồi tắt các công tắc gỡ lỗi không cần.

Sự khác nhau giữa kết nối gỡ lỗi, thay đổi mạng và dịch vụ dừng dựa theo [sổ tay sử dụng Shizuku][S1] và [lời nhắc trên giao diện hiện tại][S27].

### 7.3 Chỉ khi chuyển sang nền là thất bại, không tìm thấy dịch vụ hoặc hay mất kết nối, mới kiểm tra các cài đặt này

Mục đích của các thao tác dưới đây là để điện thoại đừng hạn chế Shizuku ngay khi bạn chuyển sang trang cài đặt. Đã dùng ổn định thì có thể bỏ qua.

**Trước tiên học cách mở "Thông tin ứng dụng":**

1. Quay về màn hình chính, tìm biểu tượng Shizuku.
2. Nhấn giữ biểu tượng, khoan buông tay.
3. Hiện menu nhỏ rồi, bấm "Thông tin ứng dụng", "Chi tiết ứng dụng", hoặc chữ `i` trong vòng tròn.
4. Nếu menu này không có lối vào, mở "Cài đặt → Ứng dụng / Quản lý ứng dụng", tìm Shizuku trong danh sách.

Cài đặt pin, cài đặt thông báo của ứng dụng nhắc tới phía sau, nhiều cái đều vào được từ đây.

#### Xiaomi / Redmi: bỏ hạn chế tiết kiệm pin khi chạy nền của Shizuku

1. Tìm "Pin" trong cài đặt, vào cài đặt tiêu thụ pin của Shizuku; một số máy vào được từ thông tin ứng dụng của Shizuku.
2. Trong "Trình tiết kiệm pin / Sử dụng pin", chọn **"Không hạn chế"**, Tiếng Anh có thể hiển thị `No restrictions`.
3. Tìm "Tự khởi động" hoặc "Tự khởi động nền" trong cài đặt.
4. Trong danh sách ứng dụng, chỉ bật cho phép tự khởi động cho Shizuku.
5. Quay về Shizuku, làm lại bước ghép nối hoặc khởi động vừa thất bại.

Đường dẫn tự khởi động thường gặp là "Cài đặt → Ứng dụng / Cài đặt ứng dụng → Quyền / Quản lý quyền → Tự khởi động nền". Menu thay đổi theo máy. Tham khảo [giải thích tự khởi động nền của Xiaomi][S31], [giải thích mạng nền và tiết kiệm pin của Xiaomi][S32].

#### vivo / iQOO: cho phép Shizuku chạy nền

1. Mở "Cài đặt → Pin".
2. Tìm "Quản lý tiêu thụ pin nền" hoặc "Tiêu thụ điện năng cao khi chạy nền".
3. Tìm Shizuku, chọn **"Cho phép tiêu thụ điện năng cao khi chạy nền / Cho phép chạy nền"**.
4. Nếu trong cài đặt có "Ứng dụng và quyền → Quản lý quyền → Quyền → Tự khởi động", bật cho Shizuku; cũng có thể tìm thẳng "Tự khởi động".
5. Quay về Shizuku thử lại.

Cái tên "Cho phép tiêu thụ điện năng cao khi chạy nền" là hỏi có cho phép nó ở lại làm việc ở nền không, không phải bắt bạn xả hết pin điện thoại. Nhóm đường dẫn này lấy từ giải thích quản lý nền của bộ phận chăm sóc khách hàng chính thức vivo, hệ thống mới hơn có thể đổi tên; không tìm thấy thì xem quản lý pin từ thông tin ứng dụng. [Giải thích chính thức của vivo][S10]

#### OPPO / OnePlus / realme: cho phép hoạt động nền

1. Vào "Thông tin ứng dụng" của Shizuku.
2. Tìm "Quản lý tiêu thụ pin / Mức sử dụng pin".
3. Bật **"Cho phép hoạt động nền"**; một số bản có thể dùng cách diễn đạt khác như "Cho phép chạy nền".
4. Nếu cùng trang có "Cho phép tự khởi động / Cho phép khởi động tự động", cũng bật cho Shizuku.
5. Nếu thông tin ứng dụng không có, tìm "Quản lý tiêu thụ pin của ứng dụng" trong cài đặt, tìm Shizuku rồi cài đặt.

Đường dẫn trên một số máy realme là "Cài đặt → Pin → Quản lý tiêu thụ pin của ứng dụng". Tham khảo [giải thích quản lý nền chính thức của realme][S34] và [ví dụ cài đặt nền ứng dụng trên OPPO][S38]; tài liệu sau là tài liệu thích ứng OPPO do Huawei cung cấp cho ứng dụng của họ, bài này chỉ mượn đường dẫn menu hệ thống, ứng dụng được chọn vẫn là Shizuku.

#### Honor: tắt "Tự động quản lý" của Shizuku, chuyển sang cho phép thủ công

1. Tìm **"Quản lý khởi động ứng dụng"** ở ô tìm kiếm trên cùng của cài đặt.
2. Vào trong rồi tìm Shizuku.
3. Tắt **"Tự động quản lý"** bên cạnh Shizuku.
4. Trong cửa sổ quản lý thủ công hiện ra sau đó, bật **"Cho phép hoạt động nền"**.
5. Nếu cùng cửa sổ có "Cho phép tự khởi động", "Cho phép khởi động liên kết", cũng bật, rồi bấm "OK".

Ở đây tắt "Tự động quản lý" là để bạn tự quyết định nó có được chạy hay không, **không phải tắt Shizuku**.

Nếu vẫn bị chế độ tiết kiệm pin hạn chế:

1. Tìm "Tối ưu hóa pin" trong cài đặt.
2. Chuyển bộ lọc danh sách sang "Tất cả ứng dụng", rồi tìm Shizuku.
3. Vào trong rồi chọn **"Không cho phép"**.

Hãy đọc kỹ tiêu đề: "Không cho phép" ở đây là **không cho phép hệ thống tối ưu hóa pin với Shizuku**, không phải không cho phép Shizuku làm việc. Tham khảo [giải thích chạy nền của Honor][S33], [giải thích quản lý khởi động của Honor][S40].

#### Hãng khác

Trước tiên tìm các tùy chọn như "Pin", "Chạy nền", "Không hạn chế" từ thông tin ứng dụng của Shizuku. Nếu điện thoại hỗ trợ khóa thẻ đa nhiệm, có thể khóa thẻ Shizuku lại, tránh "dọn dẹp một chạm" đóng nhầm; các hệ thống khác nhau có thể làm bằng cách nhấn giữ thẻ, menu thẻ hoặc vuốt xuống.

**Khóa nền không phải công tắc đảm bảo chạy mãi mãi.** Vẫn cần xác nhận qua trạng thái trang chủ.

Khi bản thân March 7th chạy nhiệm vụ, cũng có thể cần quyền chạy nền. Có thể vào "Chạy nền và tiết kiệm pin (后台运行与省电)" trong "Cài đặt (设置)" của trợ lý, xử lý theo giải thích trong ứng dụng; nếu là game bị dọn, thì kiểm tra riêng cho game đó, không cần đổi mọi ứng dụng trên điện thoại sang không hạn chế. Xem mục [Lưu ý trong lúc chạy](/assets/docs/Android_vi_VN.md#lưu-ý-trong-lúc-chạy) của hướng dẫn bản Android.

### 7.4 Dịch vụ khởi động xong thì dừng rất nhanh

Kiểm tra theo thứ tự này:

1. Trước tiên xác nhận không tắt nhầm công tắc tổng "Tùy chọn nhà phát triển" hoặc "Gỡ lỗi USB".
2. Xem việc dừng có luôn xảy ra sau khi khóa màn hình, chuyển sang nền hoặc dọn dẹp một chạm không. Nếu có, xử lý hạn chế chạy nền của Shizuku theo [mục 7.3](#_73-chỉ-khi-chuyển-sang-nền-là-thất-bại-không-tìm-thấy-dịch-vụ-hoặc-hay-mất-kết-nối-mới-kiểm-tra-các-cài-đặt-này).
3. Nếu là Huawei / Honor rút cáp xong thì dừng, quay lại chương của hãng tương ứng kiểm tra các công tắc kiểu "Cho phép gỡ lỗi ADB ở chế độ chỉ sạc"; chỉ cài khi máy có mục đó.
4. Nếu là lâu không dùng rồi quyền gỡ lỗi cứ mất hiệu lực, tìm **"Tắt tính năng hết hạn ủy quyền ADB / Disable adb authorization timeout"** trong tùy chọn nhà phát triển. Có tùy chọn này thì có thể bật rồi theo dõi. Nó ảnh hưởng thời hạn ủy quyền của kết nối gỡ lỗi đã tin cậy, không phải mục bắt buộc khi kích hoạt lần đầu trên mọi máy.
5. Khởi động lại Shizuku một lần, quay về trợ lý kiểm tra quyền đã khôi phục chưa.

Nếu Shizuku vẫn hiển thị đang chạy, chỉ nhiệm vụ của March 7th dừng, thì xem tiếp nhật ký và cài đặt nền của trợ lý; đó là hai hướng xử lý khác với dịch vụ Shizuku bị dừng. [Giải thích xử lý lỗi Shizuku][S1]

### 7.5 Khi hướng dẫn bảo bạn "khởi động lại dịch vụ Shizuku", bấm cụ thể thế nào

Đây là khởi động lại dịch vụ của chính Shizuku, không phải khởi động lại cả điện thoại.

1. Nếu trợ lý đang chạy nhiệm vụ, dừng nhiệm vụ trước.
2. Mở **trang chủ Shizuku**.
3. Bấm **`⋮` (ba chấm / menu thêm)** ở góc trên bên phải.
4. Bấm **"Dừng Shizuku"** (Stop Shizuku).
5. Khi hiện lời nhắc xác nhận kiểu "Dịch vụ Shizuku sẽ bị dừng", bấm "OK".
6. Xác nhận trang chủ chuyển sang chưa chạy, rồi khởi động theo cách cũ: người dùng không dây quay lại thẻ gỡ lỗi không dây bấm "Khởi động"; người dùng máy tính kết nối lại máy tính chạy lệnh khởi động của máy này.
7. Thấy đang chạy rồi, quay về March 7th kiểm tra trạng thái cấp quyền.

Nếu trang chủ vốn đã hiển thị chưa chạy, làm thẳng bước 6 là được. Không cần xóa dữ liệu ứng dụng, cũng không cần gỡ Shizuku.

Vị trí menu và thao tác xác nhận của "Dừng Shizuku" đã được đối chiếu với giao diện và mã nguồn bản gốc. [Định nghĩa menu][S42] [Thao tác trang chủ][S41] [Tên Tiếng Trung][S27]

## 8. Gặp vấn đề: tra theo hiện tượng

**Trước tiên tìm hiện tượng trên màn hình của bạn, không cần làm hết mọi thứ bên dưới.** Mỗi lần chỉ sửa một cài đặt liên quan, rồi thử lại bước vừa thất bại.

### 8.1 Không tìm thấy tùy chọn nhà phát triển, hoặc không có gỡ lỗi không dây

| Hiện tượng | Làm gì trước |
| --- | --- |
| Bấm liên tục thì hiện hình Android hoặc easter egg | Bấm sai chỗ; quay lại chương của hãng, bấm số phiên bản OS / phần mềm / bản dựng |
| Hiển thị "Bạn đã ở chế độ nhà phát triển" | Đã bật rồi; quay lại cài đặt tìm "Tùy chọn nhà phát triển", không cần bấm tiếp |
| Công tắc gỡ lỗi không dây màu xám | Kết nối Wi-Fi trước, kiểm tra công tắc tổng của tùy chọn nhà phát triển đã bật chưa |
| Android 10 không tìm thấy gỡ lỗi không dây | Là bình thường, đi [cách máy tính USB](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb) |
| Huawei HarmonyOS 2～4.3 / EMUI không có gỡ lỗi không dây | Đi [chương riêng của Huawei](#_35-huawei-phân-biệt-rõ-hai-trường-hợp-harmonyos-emui-trước) và cách máy tính USB |
| Android 11 trở lên vẫn không có gỡ lỗi không dây | Phiên bản hệ thống đáp ứng điều kiện, cũng không có nghĩa hãng chắc chắn cung cấp lối vào; tìm kiếm xác nhận rồi đi máy tính USB |
| Công tắc hiển thị bị quản trị viên hạn chế | Kiểm tra có đang ở hồ sơ công việc, chế độ trẻ em, khách hoặc không gian không phải của chủ máy không; dùng không gian chủ máy có quyền quản lý, thiết bị do tổ chức quản lý thì liên hệ người quản lý |

Điều kiện hệ thống và khác biệt giữa các hãng của gỡ lỗi không dây tham khảo [tài liệu chính thức của Android][S2], [giải thích chính thức của Huawei][S15]. Tùy chọn nhà phát triển của Huawei còn có thể bị ảnh hưởng bởi trạng thái chủ máy / không gian chính. [Xử lý lỗi gỡ lỗi USB của Huawei][S20]

### 8.2 Không có thông báo ghép nối Shizuku, không tìm thấy ô nhập

#### Trường hợp A: thanh thông báo hoàn toàn không có Shizuku

1. Quay về Shizuku, ở khu "Khởi động qua gỡ lỗi không dây" bấm "Ghép nối" một lần.
2. Nếu hiện lời nhắc "Cài đặt thông báo / Cho phép thông báo", bấm vào và cho phép.
3. Không có cửa sổ bật lên thì vào "Thông tin ứng dụng → Quản lý thông báo" của Shizuku, bật "Cho phép thông báo"; nếu có loại thông báo riêng "Ghép nối gỡ lỗi không dây", cũng bật.
4. Quay về Shizuku, bấm "Ghép nối" lần nữa.
5. Chuyển sang tùy chọn nhà phát triển, mở lại cửa sổ "Ghép nối thiết bị bằng mã ghép nối".
6. Giữ cửa sổ mã sáu chữ số không đóng, rồi kéo từ đỉnh màn hình xuống xem thông báo.

Ở đây cần **cho phép Shizuku gửi thông báo**. Không cần bật quyền đặc biệt kiểu "Đọc toàn bộ thông báo / Quyền truy cập thông báo". [Văn bản giao diện ghép nối hiện tại][S27]

#### Trường hợp B: thấy thông báo, nhưng không nhập được số

1. Nếu thông báo chỉ có một dòng, bấm mũi tên nhỏ bên phải, mở rộng cả thông báo.
2. Bấm nút "Nhập mã ghép nối" hoặc vùng nhập.
3. Nhập sáu chữ số hiện tại, rồi bấm mũi tên gửi / xác nhận.
4. Nếu kéo xuống chỉ thấy các nút lớn như Wi-Fi, Bluetooth, thì đang mở trung tâm điều khiển; thu lại rồi kéo xuống từ phía trên bên kia màn hình, tìm trung tâm thông báo.
5. MIUI cũ nếu vẫn không nhập được, kiểm tra kiểu thông báo gốc theo [chương Xiaomi](#_31-xiaomi-redmi-poco-hyperos-miui).

Đừng thoát cửa sổ mã ghép nối, chạy sang trang chủ Shizuku tìm một ô nhập "IP + cổng" chung. Bài này dùng **cách ghép nối qua thông báo** trên giao diện điện thoại thông thường của bản gốc chính thức.

#### Trường hợp C: cứ hiển thị "Đang tìm dịch vụ ghép nối"

1. Xác nhận điện thoại đã kết nối Wi-Fi.
2. Xác nhận cửa sổ nhỏ **"Ghép nối thiết bị bằng mã ghép nối"** của hệ thống vẫn còn trên màn hình. Chỉ mở trang lớn "Gỡ lỗi không dây" thường là chưa đủ.
3. Cho phép Shizuku chạy nền, nhất là với điện thoại hạn chế nó khi chuyển sang cài đặt, xem [mục 7.3](#_73-chỉ-khi-chuyển-sang-nền-là-thất-bại-không-tìm-thấy-dịch-vụ-hoặc-hay-mất-kết-nối-mới-kiểm-tra-các-cài-đặt-này).
4. Vẫn không có kết quả, đóng cửa sổ mã sáu chữ số, tắt rồi bật lại "Gỡ lỗi không dây", rồi mở lại cửa sổ mã sáu chữ số.
5. Quay lại thông báo, dùng mã ghép nối mới của lượt này; đừng tiếp tục nhập mã cũ ghi lại lần trước.
6. Nếu ở mạng bị hạn chế như công ty, trường học, đổi sang Wi-Fi gia đình của mình hoặc điểm phát sóng của điện thoại khác rồi thử lại.
7. Vẫn thất bại thì dùng [cách máy tính USB](#_5-cách-b-kích-hoạt-qua-máy-tính-và-cáp-usb). Cách này không cần làm ghép nối không dây thành công trước.

Thứ tự trên kết hợp giải thích của Shizuku về việc tìm dịch vụ ở nền, và giải thích của Android về hạn chế tìm kiếm trong mạng không dây. [Sổ tay Shizuku][S1] [Gỡ lỗi không dây Android][S2]

#### Trường hợp D: nhập xong là "Ghép nối thất bại" ngay, hoặc bàn phím vừa bật lên thì cửa sổ biến mất

1. Xác nhận đã nhập **mã ghép nối sáu chữ số** của lần này, không phải số cổng.
2. Đóng cửa sổ ghép nối cũ, rồi tạo lại một lần nữa; mã cũ và mã mới không dùng lẫn được.
3. Giữ cửa sổ ghép nối của hệ thống, nhập thẳng qua thông báo, không mở ứng dụng toàn màn hình khác ở giữa.
4. Hệ thống Xiaomi bản cũ thì kiểm tra kiểu thông báo; các hệ thống khác thì kiểm tra quyền thông báo và chạy nền trước.
5. Một số hệ thống có thể dùng cửa sổ nhỏ để giữ cửa sổ ghép nối trên màn hình; đoạn ColorOS trong video tham khảo có minh họa dùng cửa sổ nhỏ hỗ trợ. Nhưng lối vào cửa sổ nhỏ thay đổi theo hệ thống, đây không phải bước điện thoại nào cũng phải làm.
6. Nếu hệ thống cứ để việc nhập và cửa sổ ghép nối làm gián đoạn lẫn nhau, đi thẳng máy tính USB, tránh thử lại vô hạn ở cùng một bước.

### 8.3 Đã hiển thị "Ghép nối thành công", sao Shizuku vẫn chưa chạy

"Ghép nối thành công" chỉ cho biết nó có tư cách lập kết nối gỡ lỗi. Tiếp theo còn phải:

1. Đóng cửa sổ nhỏ mã ghép nối của hệ thống.
2. Quay về trang chủ Shizuku.
3. Ở khu "Khởi động qua gỡ lỗi không dây" bấm **"Khởi động"**.
4. Chờ nhật ký khởi động xong.
5. Quay về trang chủ, xem có hiện "Đang chạy" không.

Nếu giai đoạn khởi động cứ tìm mãi:

1. Lúc này cần kiểm tra **công tắc tổng gỡ lỗi không dây** có còn bật không, điện thoại có còn kết nối Wi-Fi không.
2. Thiết bị đã ghép nối vẫn còn thì có thể bấm thẳng "Khởi động" lần nữa trước; không cần xóa ghép nối trước.
3. Chỉ khi kết nối báo rõ ghép nối / xác thực thất bại, hoặc bản ghi ghép nối bị mất, mới ghép nối lại.
4. Liên tục không khởi động được thì có thể chuyển sang máy tính USB.

Bước tiếp theo sau khi ghép nối cũng được ghi trong lời báo thành công của chính Shizuku bản gốc. [Văn bản giao diện][S27]

### 8.4 Đã chạy mà báo quyền bị hạn chế, hoặc trợ lý không chạm được màn hình

Kiểm tra theo hai lớp:

1. Ở trang chủ Shizuku bấm "Đã cấp quyền cho X ứng dụng", trong "Quản lý ứng dụng" xác nhận công tắc của March 7th đã bật.
2. Rồi kiểm tra theo hãng các quyền gỡ lỗi bổ sung khớp với lỗi báo:

| Hãng | Công tắc cần kiểm tra |
| --- | --- |
| Xiaomi / Redmi / POCO | Ngoài "Gỡ lỗi USB", còn có **"Gỡ lỗi USB (Cài đặt bảo mật)"** |
| OPPO / OnePlus / realme | Theo [bảng đối chiếu công tắc ở mục 3.3](#bước-3-gặp-quyền-adb-bị-hạn-chế-nhà-sản-xuất-đã-hạn-chế-quyền-hoặc-chạm-không-có-tác-dụng-xử-lý-theo-tên-đầy-đủ-của-công-tắc), nhận ra hướng ngược nhau của "Giám sát quyền" và "Tắt giám sát quyền" |
| Dòng ColorOS mới | Chỉ khi hạn chế quyền tương ứng vẫn còn, mới kiểm tra "Tắt tối ưu hóa hệ thống / Disable system optimization"; khi cần thì đổi ngôn ngữ để tìm như trong bài |
| vivo / iQOO | Máy có **"Mô phỏng nhấn qua USB"** thì xử lý theo [chương riêng vivo](#_32-vivo-iqoo-originos-funtouch-os); không phải máy nào cũng có |

Chỉnh xong thì khởi động lại Shizuku theo [mục 7.5](#_75-khi-hướng-dẫn-bảo-bạn-khởi-động-lại-dịch-vụ-shizuku-bấm-cụ-thể-thế-nào), rồi quay về trợ lý thử lại. Cùng một câu "không dùng được", có thể là vấn đề cấp quyền, quyền gỡ lỗi, trạng thái game hoặc tương thích ứng dụng, **hãy giữ lại toàn bộ thông báo lỗi**, đừng chỉ dựa vào hãng điện thoại mà đổi hết mọi công tắc an toàn. [Hạn chế từ hãng của Shizuku][S1] [Giải thích hạn chế nhập của Airtest][S11] [Phản hồi gốc về ColorOS][S16]

### 8.5 Cách máy tính USB thất bại

#### "'adb' is not recognized as an internal or external command" / "adb không được nhận dạng là lệnh"

1. Trên Windows, theo [mục 5.2](#_52-windows-mở-powershell-trong-đúng-thư-mục) mở lại PowerShell từ **thư mục platform-tools chứa `adb.exe`**.
2. Lệnh cần nhập là `.\adb.exe devices`, đừng bỏ sót `.\` ở đầu.
3. Mac / Linux nhập `./adb devices`, và xác nhận terminal đã vào thư mục platform-tools sau khi giải nén.
4. Cho bước "tra thiết bị" chạy được trước, rồi mới dán lệnh khởi động Shizuku.

#### Chỉ có "List of devices attached", bên dưới trống

1. Mở khóa màn hình điện thoại, xác nhận "Gỡ lỗi USB" đã bật.
2. Rút cáp ra, cắm lại.
3. Để ý cửa sổ cấp quyền gỡ lỗi USB trên điện thoại, xuất hiện thì bấm cho phép.
4. Đổi một cáp chắc chắn truyền được tệp, rồi đổi cổng USB trên máy tính; ưu tiên cắm thẳng vào máy tính, tạm chưa qua hub.
5. Nếu điện thoại chỉ có thông báo đang sạc, có thể bấm thông báo USB, thử chuyển sang chế độ "Truyền tệp". Đây là cách xử lý kết nối, không có nghĩa ADB luôn phải dùng chế độ này.
6. Windows vẫn không nhận ra, bấm chuột phải vào nút Start, mở "Device Manager" (Trình quản lý thiết bị), xem có thiết bị Android hoặc thiết bị không xác định có dấu chấm than vàng không.
7. Khi cần driver, tìm driver của hãng từ kênh hỗ trợ chính thức của hãng điện thoại hoặc [danh mục driver OEM của Google][S36]. Cài xong thì kết nối lại, chạy `devices`.

Đừng coi Google USB Driver là driver dùng chung cho mọi điện thoại; nó không giống driver riêng của từng hãng. Mac thường không cần driver USB của hãng, vấn đề quyền USB trên Linux xem mục riêng bên dưới. [Giải thích kết nối USB chính thức][S37] [Giải thích driver OEM][S36]

#### Sau thiết bị hiển thị unauthorized

1. Giữ điện thoại sáng màn hình và mở khóa.
2. Xem cửa sổ "Cho phép gỡ lỗi USB?", xác nhận đang kết nối với máy tính của mình, bấm cho phép.
3. Không có cửa sổ thì rút cắm cáp một lần, rồi quan sát.
4. Vẫn không xuất hiện, có thể bấm "Thu hồi ủy quyền gỡ lỗi USB" trong tùy chọn nhà phát triển, rồi kết nối lại và cho phép. Chú ý: việc này khiến các máy tính đã tin cậy trước đó cũng phải xác nhận lại; ghép nối không dây cũng có thể phải làm lại.
5. Máy tính chạy lại `devices` một lần nữa, cho tới khi sau thiết bị chuyển thành `device`.

#### Sau thiết bị hiển thị offline

Trước tiên mở khóa, rút cắm, bật lại gỡ lỗi USB. Vẫn không được thì chạy từng dòng trong terminal cũ:

Windows:

```powershell
.\adb.exe kill-server
.\adb.exe start-server
.\adb.exe devices
```

Mac / Linux:

```bash
./adb kill-server
./adb start-server
./adb devices
```

Mỗi dòng nhập xong nhấn Enter một lần. Ở đây khởi động lại dịch vụ kết nối ADB trên máy tính, không xóa nội dung điện thoại; các công cụ khác đang dùng dịch vụ ADB này sẽ tạm mất kết nối.

#### Báo more than one device/emulator

Máy tính đang kết nối cùng lúc nhiều điện thoại, giả lập, hoặc cùng một điện thoại còn có một kết nối gỡ lỗi khác. Trước tiên đóng giả lập, rút các điện thoại khác, rồi tra lại.

Nếu danh sách vẫn còn kết nối không dây của cùng điện thoại, muốn lần khởi động này đi rõ ràng qua USB, có thể thêm `-d` khi chạy lệnh khởi động. Ví dụ Windows đổi `.\adb.exe shell` ở đầu lệnh thành `.\adb.exe -d shell`, Mac / Linux đổi `./adb shell` thành `./adb -d shell`; phần sau vẫn giữ nguyên nội dung đầy đủ do điện thoại hiển thị. `-d` nghĩa là chọn kết nối USB. Nó dùng để chọn đích chạy lệnh, danh sách `devices` vẫn có thể hiển thị các kết nối khác.

#### Báo không tìm thấy start.sh / libshizuku.so / No such file or directory

1. Quay về Shizuku đang cài trên điện thoại.
2. Bấm lại "Khởi động bằng cách kết nối máy tính → Xem lệnh".
3. Sao chép lại đầy đủ, nhất là đoạn đường dẫn dài ở giữa.
4. Theo hệ điều hành máy tính chỉ thay `adb` ở đầu; đừng tự sửa đường dẫn.
5. Nếu bạn vừa cập nhật, cài lại Shizuku, đường dẫn cũ có thể đã thay đổi, lệnh trong ghi chú cũ không dùng tiếp được.

Đừng sao chép đường dẫn `/data/app/…` từ điện thoại người khác. Mỗi người mỗi khác. [Mã nguồn tạo lệnh của phiên bản hiện tại][S29]

### 8.6 Samsung báo "Auto Blocker" chặn cài đặt hoặc thao tác USB

Chỉ xử lý khi bạn gặp đúng thông báo này:

1. Xác nhận gói cài đến từ Shizuku chính thức hoặc lối vào tích hợp của March 7th, máy tính cũng là của mình.
2. Mở "Cài đặt → Bảo mật và quyền riêng tư".
3. Tìm "Auto Blocker / Trình chặn tự động".
4. Xem giải thích trên trang; nếu xác nhận chính nó đang chặn việc cài đặt hoặc thao tác gỡ lỗi USB hiện tại, tạm tắt theo hướng dẫn của hệ thống, rồi thử lại.
5. Sau đó nếu bật lại, một số cài đặt hoặc lệnh USB có thể lại bị hạn chế; không thể hứa "bật lại rồi thì mọi gỡ lỗi hoàn toàn không bị ảnh hưởng".

Samsung chính thức liệt kê rõ hạn chế của tính năng này với việc cài ứng dụng không rõ nguồn gốc và lệnh USB; không phải máy Samsung nào cũng phải đổi tùy chọn này. [Giải thích chính thức của Samsung][S35]

### 8.7 Linux báo no permissions

Điều này nghĩa là máy tính đã thấy thiết bị USB, nhưng người dùng Linux hiện tại không có quyền truy cập nó. Không phải lỗi mã ghép nối Shizuku.

**Ubuntu / hệ thống tương tự dùng apt** có thể tham khảo yêu cầu chính thức của Android, kiểm tra nhóm người dùng `plugdev` và quy tắc `udev` cho thiết bị Android. Các lệnh dưới đây chỉ dùng cho loại hệ thống này:

```bash
sudo usermod -aG plugdev "$LOGNAME"
sudo apt-get install android-sdk-platform-tools-common
```

1. Chạy theo thứ tự. Khi hỏi mật khẩu thì nhập mật khẩu đăng nhập máy tính Linux; terminal có thể không hiện dấu sao khi nhập mật khẩu, đây là bình thường.
2. Khi cài đặt hỏi có tiếp tục không, đọc tên gói rồi xác nhận.
3. Đăng xuất phiên đăng nhập Linux hiện tại, rồi đăng nhập lại, để thay đổi nhóm người dùng có hiệu lực; chỉ đóng terminal thường là chưa đủ.
4. Rút cắm điện thoại, vào lại thư mục platform-tools chạy `./adb devices`.

Các bản phân phối khác dùng cách cấu hình Android USB / udev riêng, đừng chép nguyên lệnh quản lý gói của Ubuntu. Cũng đừng vì lách quyền thiết bị mà đổi mọi thao tác ADB hằng ngày thành `sudo adb`. [Giải thích cấu hình Linux chính thức của Android][S37]

### 8.8 Vẫn thất bại, làm sao để mô tả vấn đề rõ ràng

Khi phản hồi lên [GitHub Issues](https://github.com/moesnow/March7thAssistant/issues), sao chép đoạn dưới đây vào tin nhắn nhờ hỗ trợ, điền được bao nhiêu thì điền:

```text
Hãng và mẫu điện thoại:
Tên hệ thống và số phiên bản đầy đủ:
Phiên bản Android:
Phiên bản Shizuku:
Phiên bản Trợ lý March 7th:
Cách đã dùng: không dây / Windows USB / Mac USB / Linux USB / đã có Root
Giai đoạn bị kẹt: cài đặt / tùy chọn nhà phát triển / ghép nối / khởi động / cấp quyền trợ lý / chạy nhiệm vụ
Trang chủ Shizuku hiện đang hiển thị:
Nội dung lỗi đầy đủ:
Tôi đã thử:
```

Tốt nhất đính kèm hai ảnh chụp "trang chủ Shizuku" và "cửa sổ báo lỗi". Chỉ ghi "không dùng được" hoặc "máy tôi cũng là hãng X", rất khó đoán là bước nào. Vấn đề xảy ra khi trợ lý chạy nhiệm vụ, thì vào trang "Nhật ký (日志)" của trợ lý bấm "Xuất (导出)", đính kèm cả tệp nhật ký.

Trong ảnh chụp có thể che số điện thoại, tài khoản, số serial thiết bị và nội dung thông báo không liên quan tới vấn đề; nhờ hỗ trợ không cần cung cấp mật khẩu khóa màn hình hay mã ghép nối của lần đó.

### 8.9 Android 17

Shizuku chính thức 13.6.0 trên Android 17 có thể gặp các vấn đề như danh sách ứng dụng được cấp quyền trống, khởi động qua gỡ lỗi không dây xong thì văng. **Danh sách cấp quyền trống không có nghĩa là chưa cấp quyền, hãy lấy trạng thái hiển thị trong "Hướng dẫn quyền (权限引导)" của trợ lý làm chuẩn.** Đã hiển thị "Quyền đã sẵn sàng (权限已就绪)" và dùng bình thường thì không cần đổi bản cài.

**Shizuku 13.5 và các bản cũ hơn (cùng một số nhánh sửa từ bản cũ) thì khác: trên Android 17, mở game ít lâu sau, dịch vụ Shizuku sẽ tự dừng**, trợ lý cũng mất kết nối theo. Trước khi bắt đầu hiển thị "Quyền đã sẵn sàng (权限已就绪)" cũng vậy, thử lại cũng vô ích. Khi trợ lý phát hiện loại phiên bản này, sẽ nhắc đổi bản cài ở trang chủ và "Hướng dẫn quyền (权限引导)", hãy đổi thẳng sang bản tương thích theo các bước dưới đây.

Trên Android 17 trở lên, trợ lý tích hợp **Shizuku 13.7.0 (nhánh thedjchi, bên thứ ba bảo trì)**. Khi bạn đang cài bản cũ nói ở trên, hoặc bản chính thức vẫn không kết nối được:

1. Trước tiên gỡ Shizuku bản gốc ở trang thông tin ứng dụng của hệ thống. "Gỡ bản gốc (卸载原版)" trong lời nhắc của trợ lý chỉ mở trang này, do bạn xác nhận gỡ.
2. Quay về "Hướng dẫn quyền (权限引导)" của trợ lý, bấm "Cài ngoại tuyến (离线安装)". Bản gốc và bản tương thích cùng tên gói, khác chữ ký, không gỡ trước sẽ báo xung đột cài đặt.
3. Đổi xong thì ghép nối, khởi động lại Shizuku, rồi quay về trợ lý cấp quyền.

Trang chủ bản thedjchi hiển thị phiên bản dịch vụ vẫn là **13.6**, phiên bản gói cài thấy trong "About" mới là **13.7.0-thedjchi**, hai cái không khớp là bình thường. Nguồn gốc và giải thích phiên bản xem [trang phát hành thedjchi 13.7.0](https://github.com/thedjchi/Shizuku/releases/tag/v13.7.0-thedjchi).

## 9. Điện thoại đã Root

**Chương này chỉ dành cho người dùng đã Root xong.** Không biết Root là gì thì tiếp tục dùng cách không dây hoặc máy tính ở trên.

Điện thoại đã Root có thể chọn thẳng **Root** ở đầu hướng dẫn quyền của trợ lý, không cần Shizuku, các bước xem mục [B. Root](/assets/docs/Android_vi_VN.md#b-root) trong hướng dẫn bản Android. Khi cách Root gặp vấn đề, muốn chuyển sang Shizuku, có thể dùng Root để khởi động Shizuku:

1. Mở Shizuku.
2. Tìm mục "Khởi động (cho thiết bị đã root)" (Start for rooted devices), bấm "Khởi động".
3. Khi trình quản lý Root hiện có trên điện thoại bật cửa sổ cấp quyền, xác nhận bên yêu cầu là Shizuku, rồi cho phép.
4. Chờ trang chủ Shizuku hiển thị đang chạy.
5. Tiếp tục [chương 6](#_6-bước-cuối-cho-phép-trợ-lý-march-7th-dùng-shizuku), cấp quyền cho March 7th.

Trong cài đặt của Shizuku bản gốc còn có tùy chọn "Khởi động khi bật máy (root)". Nó dành cho thiết bị đã có Root; đừng nhầm tùy chọn này là nút kích hoạt khi bật máy vạn năng cho điện thoại thông thường không Root. [Sổ tay sử dụng chính thức][S1] [Văn bản cài đặt hiện tại][S27]

## 10. Tài liệu tham khảo

Bài này được tổng hợp dựa trên hướng dẫn chính thức, ghi chú phát hành và mã nguồn của Shizuku, tài liệu công cụ chính thức của Android, tài liệu hỗ trợ chính thức của các hãng điện thoại, cùng video thao tác thực tế chính thức của MAA, tài liệu được đối chiếu vào tháng 11 năm 2026. **Đây là hướng dẫn thao tác đã đối chiếu chéo tài liệu, không phải danh sách tương thích đã thử thực tế từng máy.** Cùng một hãng mà khác mẫu, phiên bản hệ thống, khu vực và ngôn ngữ, menu đều có thể khác, hãy lấy tên hiển thị trên máy của mình làm chuẩn; các công tắc đặc biệt chỉ xuất hiện trên một vài máy, đều được đặt ở phần hiện tượng tương ứng để xử lý. Phần lớn tài liệu nguồn bằng Tiếng Trung.

### 10.1 Quy trình chung và tài liệu phiên bản

- [S1｜Sổ tay người dùng chính thức của Shizuku][S1]: ghép nối không dây, khởi động bằng máy tính, hạn chế gỡ lỗi của hãng và lỗi thường gặp. Một phần lệnh và giải thích khởi động lại trên trang đã cũ, bài này đối chiếu thêm với phiên bản hiện tại.
- [S2｜Google: Android Debug Bridge (ADB)][S2]: ủy quyền USB, trạng thái thiết bị, gỡ lỗi không dây và chọn thiết bị đích.
- [S3｜Ghi chú phát hành Shizuku v13.6.0][S3]: lệnh khởi động bản mới và tự khởi động không cần Root có điều kiện.
- [S4｜Trợ lý March 7th: hướng dẫn bản Android][S4]: yêu cầu thiết bị, cài ngoại tuyến, nút cấp quyền, quyền sẵn sàng và cài đặt chạy.
- [S5｜Lối tải chính thức của Shizuku][S5], [S6｜Trang phát hành GitHub chính thức][S6].
- [S26｜Google: Tùy chọn nhà phát triển trên thiết bị][S26]: số bản dựng, cài đặt nhà phát triển và gỡ lỗi USB.
- [S27｜Văn bản giao diện Tiếng Trung của Shizuku v13.6.0][S27]: căn cứ nguyên văn của thông báo ghép nối, nút và lời nhắc.
- [S28｜Google: Tải SDK Platform-Tools][S28].
- [S29｜Mã nguồn lệnh khởi động Shizuku v13.6.0][S29], [S30｜Mã nguồn lệnh khởi động v13.5.4][S30]: khác biệt đường dẫn lệnh cũ và mới.
- [S36｜Google: Driver USB OEM][S36], [S37｜Kết nối thiết bị thật và cấu hình quyền Linux][S37].
- [S39｜Mã nguồn xử lý khi bật máy của Shizuku v13.6.0][S39]: điều kiện tự khôi phục; không phải hứa mọi thiết bị đều tự khôi phục được.
- [S41｜Thao tác menu trang chủ][S41], [S42｜Định nghĩa menu][S42]: vị trí và quy trình xác nhận của "Dừng Shizuku".

### 10.2 Lối vào, hạn chế và tài liệu chạy nền của các hãng

- **Xiaomi / Redmi:** [S7｜Tùy chọn nhà phát triển][S7], [S31｜Tự khởi động nền][S31], [S32｜Hạn chế mạng nền và pin][S32].
- **vivo / iQOO:** [S8｜Sổ tay sử dụng vivo X200][S8], [S9｜Sổ tay sử dụng Tiếng Anh bản quốc tế][S9], [S10｜Cài đặt chạy nền][S10]. Trang chăm sóc khách hàng bản cũ dùng để minh họa biến thể menu, không có nghĩa mọi firmware mới đều giữ tên hoàn toàn giống nhau.
- **Hạn chế chạm tự động:** [S11｜NetEase Airtest: câu hỏi thường gặp về kết nối Android][S11]. Bài này chỉ dùng các hạn chế của hãng liên quan tới ADB / mô phỏng chạm, không bê nguyên các cài đặt chuyên dụng khác của công cụ đó.
- **OPPO / realme:** [S12｜Tùy chọn nhà phát triển OPPO][S12], [S13｜Gỡ lỗi USB OPPO][S13], [S14｜Tùy chọn nhà phát triển realme][S14], [S34｜Cài đặt nền realme][S34], [S38｜Ví dụ cài đặt nền OPPO][S38].
- **Firmware ColorOS đặc biệt:** [S16｜Vấn đề Shizuku #2149][S16], [S17｜Thảo luận tiếp theo của vấn đề #374][S17], [M1｜Video thao tác thực tế chính thức của MAA][M1] (giao diện cũ và chuyển Tiếng Anh). Đây là phản hồi thiết bị gốc và minh họa trên một vài máy, không phải đảm bảo sản phẩm thống nhất cho mọi OPPO / OnePlus / realme.
- **Honor:** [S18｜Gỡ lỗi USB và tùy chọn nhà phát triển][S18], [S19｜Thảo luận xử lý lỗi ADB chỉ sạc][S19], [S33｜Chạy nền ứng dụng][S33], [S40｜Quản lý khởi động ứng dụng][S40]. S19 là trả lời cộng đồng cho một máy cũ cụ thể, bài này chỉ dùng làm hướng xử lý khi máy đã có công tắc tương ứng.
- **Huawei:** [S15｜Phạm vi không hỗ trợ gỡ lỗi không dây][S15], [S20｜Xử lý lỗi gỡ lỗi USB][S20], [S21｜Lối vào tùy chọn nhà phát triển][S21], [S22｜Cài ứng dụng và môi trường tương thích trên HarmonyOS 5 trở lên][S22].
- **Khác:** [S23｜Tùy chọn nhà phát triển máy tính bảng Lenovo Xiaoxin][S23], [S24｜Câu hỏi thường gặp RedMagic][S24], [S25｜Tùy chọn nhà phát triển Samsung][S25], [S35｜Samsung Auto Blocker][S35].

---

**Làm xong thì kiểm tra lại một lượt: Shizuku đang chạy, Trợ lý March 7th đã được cấp quyền, hướng dẫn quyền hiển thị "Quyền đã sẵn sàng (权限已就绪)".**

[S1]: https://shizuku.rikka.app/zh-hans/guide/setup/
[S2]: https://developer.android.google.cn/tools/adb?hl=vi
[S3]: https://github.com/RikkaApps/Shizuku/releases/tag/v13.6.0
[S4]: /assets/docs/Android_vi_VN.md
[S5]: https://shizuku.rikka.app/zh-hans/download/
[S6]: https://github.com/RikkaApps/Shizuku/releases
[S7]: https://www.mi.com/global/support/faq/details/KA-168765/
[S8]: https://www.vivo.com.cn/instructions/index?androidVersion=16.0&funtouchVersion=16.0&modelName=PD2415&modelNameExt=vivo+X200&pageId=270367&scrollTop=
[S9]: https://asia-exstatic-vivofs.vivo.com/PSee2l50xoirPK7y/1727424675246/a2d6a31198407f8dcca15154c49be848.pdf
[S10]: https://kefu.vivo.com.cn/robot/imgmsgData/2616a9cd7cd64a5083a264d16e5767da/index_1.html
[S11]: https://airtest.doc.io.netease.com/IDEdocs/3.2device_connection/3_android_faq/
[S12]: https://support.oppo.com/en/answer/?aid=neu7554
[S13]: https://support.oppo.com/au/answer/?aid=neu9332
[S14]: https://www.realme.com/in/support/kw/doc/2105688
[S15]: https://consumer.huawei.com/cn/support/content/zh-cn15997564/
[S16]: https://github.com/RikkaApps/Shizuku/issues/2149
[S17]: https://github.com/RikkaApps/Shizuku/issues/374
[S18]: https://www.honor.com/cn/support/content/zh-cn15808494/
[S19]: https://club.honor.com/cn/thread-26989559-1-1.html
[S20]: https://consumer.huawei.com/cn/support/content/zh-cn00407281/
[S21]: https://consumer.huawei.com/cn/support/content/zh-cn16125049/
[S22]: https://consumer.huawei.com/cn/support/content/zh-cn16061787/
[S23]: https://iknow.lenovo.com.cn/app/detail/196528
[S24]: https://m.redmagic.com/active/commonproblem.html
[S25]: https://www.samsung.com/uk/support/mobile-devices/how-do-i-turn-on-the-developer-options-menu-on-my-samsung-galaxy-device/
[S26]: https://developer.android.google.cn/studio/debug/dev-options?hl=vi
[S27]: https://github.com/RikkaApps/Shizuku/blob/v13.6.0/manager/src/main/res/values-zh-rCN/strings.xml
[S28]: https://developer.android.google.cn/tools/releases/platform-tools?hl=vi
[S29]: https://github.com/RikkaApps/Shizuku/blob/v13.6.0/manager/src/main/java/moe/shizuku/manager/starter/Starter.kt
[S30]: https://github.com/RikkaApps/Shizuku/blob/v13.5.4/manager/src/main/java/moe/shizuku/manager/starter/Starter.kt
[S31]: https://www.mi.com/global/support/faq/details/KA-507608/
[S32]: https://www.mi.com/global/support/faq/details/KA-538010/
[S33]: https://www.honor.com/cn/support/content/zh-cn00428704/
[S34]: https://www.realme.com/global/support/faq
[S35]: https://www.samsung.com/us/support/answer/ANS10003636/
[S36]: https://developer.android.google.cn/studio/run/oem-usb?hl=vi
[S37]: https://developer.android.google.cn/studio/run/device?hl=vi
[S38]: https://consumer.huawei.com/ca/support/content/en-us15848664/
[S39]: https://github.com/RikkaApps/Shizuku/blob/v13.6.0/manager/src/main/java/moe/shizuku/manager/receiver/BootCompleteReceiver.kt
[S40]: https://www.honor.com/cn/support/content/zh-cn00458250/
[S41]: https://github.com/RikkaApps/Shizuku/blob/v13.6.0/manager/src/main/java/moe/shizuku/manager/home/HomeActivity.kt
[S42]: https://github.com/RikkaApps/Shizuku/blob/v13.6.0/manager/src/main/res/menu/main.xml
[V1]: https://www.bilibili.com/video/BV1MT14zpEv6/?t=208
[V2]: https://www.bilibili.com/video/BV1MT14zpEv6/?t=143
[M1]: https://www.bilibili.com/video/BV1PF4y6KEvs/?t=130
[M2]: https://www.bilibili.com/video/BV1PF4y6KEvs/?t=188
