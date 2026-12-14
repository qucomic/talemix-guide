# TaleMix

Hãy đọc tiểu thuyết và truyện Manga, xem video, nghe âm thanh, kể chuyện mang những trải nghiệm này lại với nhau trong một ứng dụng với các nguồn thông tin bạn có thể thêm vào các quy tắc.

[Hướng dẫn quy tắc](../vi/rules/README.md) · [Ví dụ](../../rule_example/all.json)

**Ngôn ngữ** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Tải xuống và cài đặt

Hãy chọn một bản phát hành sẵn sàng cho thiết bị của bạn. Hãy nhập một quy tắc, hoặc đăng ký thêm các nguồn nội dung.

- **Android** — Chưa có liên kết tải xuống
- **iOS** — Chưa có liên kết tải xuống

### Thời gian chạy

- An- rô-bốt 7.0 hoặc sau (API 24) Cài đặt a APK bên ngoài cửa hàng có thể cần thiết cấp quyền cài đặt cho ứng dụng mở tập tin.
- iOS 13.0 hoặc sau này là mục tiêu được cấu hình triển khai. Hãy dùng liên kết phân phối được liệt kê để phát hành khi có sẵn.

## Ảnh chụp màn hình

| Trang chủ | Tìm kiếm | Phim ngắn |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Trang chủ"> | <img src="../../screenshots/search.png" width="200" alt="Tìm kiếm"> | <img src="../../screenshots/shorts.png" width="200" alt="Phim ngắn"> |

| Lịch sử | Danh mục | Đọc tiểu thuyết |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Lịch sử"> | <img src="../../screenshots/classify.png" width="200" alt="Danh mục"> | <img src="../../screenshots/read.png" width="200" alt="Đọc tiểu thuyết"> |

| Đọc manga | Phát video | Tệp tải xuống của tôi |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Đọc manga"> | <img src="../../screenshots/play.png" width="200" alt="Phát video"> | <img src="../../screenshots/download.png" width="200" alt="Tệp tải xuống của tôi"> |

## Tính năng dự án

- Đọc tiểu thuyết và truyện Manga, xem băng video và phim ngắn, và nghe nhạc hoặc sách ghi âm.
- Khám phá và tìm kiếm nội dung qua quy tắc. Quy tắc có thể phân tích chi tiết, danh sách chương và nội dung.
- Cấu hình các bộ chọn, yêu cầu, sắp xếp lại, và JavaScript xử lý trong JSON.
- Nhập một tập tin hoặc đăng ký với một bộ sưu tập quy tắc. Các tác giả quy tắc có thể giữ bộ sưu tập một cách độc lập.
- Sử dụng yêu thích, lịch sử, tải về ngoài luồng nơi hỗ trợ và 16 ngôn ngữ giao diện.

## Bắt đầu

Mở tìm kiếm để duyệt tìm kiếm nguồn, hoặc dùng Tìm kiếm để tìm tiêu đề. Thiết lập Mở để thay đổi ngôn ngữ giao diện, hoặc quản lý các quy tắc và đăng ký.

## Xuất bản độc lập cho các tác giả của quy tắc

Các tác giả về quy tắc có thể duy trì nguồn tài nguyên, phân loại, hành vi tìm kiếm, tên, biểu tượng, đăng ký dài hạn và đề cử tùy chọn. URL trực tiếp hoặc như một mã QR. TaleMix Điều hành các quy tắc và cho thấy kết quả.

### Công bố luồng công việc

1. Viết và kiểm tra các quy tắc của ông. công bố JSON của họ đến một địa chỉ có thể đạt tới HTTPS.
2. Để thêm vào một tác giả được thăng chức, hãy đặt `adUrl` thành một đối tượng riêng biệt HTTPS URL được trả lại quảng cáo JSON.
3. Năm TaleMix, đăng ký URL để nhập các luật lệ.
4. Sau khi thay đổi luật lệ, đăng ký lại vào năm TaleMix để lấy cấu hình mới.
5. Duy trì dữ liệu quảng cáo độc lập. Khách hàng nhận thay đổi khi lấy lại dữ liệu quảng cáo.

> Đăng ký và quảng cáo URLs là riêng biệt. sử dụng một JSON điểm cho `adUrl`, hơn là cho chính hình ảnh URL.

### Tác giả các trường quảng cáo

| Tìm kiếm | Mô tả |
| --- | --- |
| `version` | Số nguyên cần thiết, hiện tại `1` . |
| `ads` | Một danh sách rỗng có nghĩa là không có quảng cáo tác giả. |
| `id` | Cần phải nhận dạng vô danh, độc nhất vô nhị trong khả năng phản ứng. |
| `placement` | Yêu cầu sử dụng `category_masonry` . `detail_card` . `reader_chapter_end` . hoặc `video_preroll` . |
| `imageUrl` / `targetUrl` | Quảng cáo hình ảnh dùng HTTPS URLs. |
| `videoUrl` | Cần thiết để tiền quy nạp. Dùng một HTTPS MP4 Liên kết. Độ xoay sẽ được bật trong 15 giây, có thể bỏ qua sau 5 giây, và hết thời gian sau 10 giây nếu phát lại chưa bắt đầu. |
| `posterUrl` | Hình ảnh tuyệt đối HTTPS được hiển thị trong khi tải trước khi quay. |
| `title` | Cần thiết cho chi tiết và quảng cáo cuối chương, tùy chọn cho tiền quay, không sử dụng trong các loại gạch. |
| `description` / `buttonText` | Tin nhắn cho chi tiết và quảng cáo cuối chương. |
| `openMode` | Tùy anh thôi. `in_app` mở ra TaleMixtrong khi `external` Bỏ tay vào hệ thống. Mặc định là `in_app`. |

Tỉ lệ ảnh đã đề nghị là 5:7 cho phân loại và 1:1 cho chi tiết và chương- cuối. Tỷ lệ khác nhau được đóng giữa. Mỗi lần chọn được đọc lên đến năm mục hợp lệ. Trong số này, ad JSON sử dụng thí dụ URLs để chứng minh định dạng.

## Ví dụ

Tải về gói hoặc tập tin JSON cá nhân và nhập nó từ bộ quản lý quy tắc. Những ví dụ này dùng nội dung bản mẫu gốc với kết quả tìm kiếm cố định, để bạn có thể kiểm tra dòng chảy đầy đủ mà không cần tài khoản.

[Cả bốn ví dụ](../../rule_example/all.json) · [Tiểu thuyết](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Âm thanh](../../rule_example/audio.json) · [Tác giả các trường quảng cáo JSON](../../rule_example/rule_ads.json)

Các quy tắc đã bó nhắm vào máy phục vụ chứng minh cục bộ. Khi tổ chức nơi Mạng này, hãy đặt địa chỉ URL chung vào lúc xây dựng để tạo tập tin nhập khẩu chỉ tới các thiết bị cố định người chủ.

## Quá trình phát triển quy tắc

Bắt đầu với hướng dẫn toàn bộ và chỉ mục chương. Thư mục bao gồm các trường, yêu cầu, bộ chọn, JavaScript, tạo lại, tạo ảnh, xác thực, máy sao lưu, và khuyến cáo ngắn. Hãy dùng các mẫu có thể tải về để biết định dạng nhập khẩu.

[Hướng dẫn quy tắc](../vi/rules/README.md)

- [Tham chiếu trường quy tắc](../vi/rules/01-fields.md)
- [Địa chỉ và yêu cầu](../vi/rules/02-address-and-request.md)
- [Bộ chọn và giá trị](../vi/rules/03-selectors-and-values.md)
- [JavaScript](../vi/rules/04-javascript.md)
- [Phân trang và phiên](../vi/rules/05-pagination-and-session.md)
- [Hình ảnh và biến đổi](../vi/rules/06-images-and-transforms.md)
- [Ví dụ quy tắc đầy đủ](../vi/rules/07-examples.md)
- [Khắc phục sự cố](../vi/rules/08-troubleshooting.md)
- [Xác thực quy tắc v1](../vi/rules/09-authentication.md)
- [Máy chủ dự phòng (backupHosts)](../vi/rules/10-backup-hosts.md)
- [Đề xuất phim ngắn](../vi/rules/11-short-drama-recommendations.md)

## Viết những quy tắc với một đặc vụ AI

Một đặc vụ có thể đọc kỹ năng viết của kho lưu trữ để soạn thảo và kiểm tra JSON quy tắc.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Dấu nhắc mẫu

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Chạy thiết bị xác nhận trên một đối tượng quy tắc bình thường JSON, sau đó xác minh kết quả thực tế bên trong TaleMix.

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Lời tuyên bố sử dụng

TaleMix là những quy tắc và thể hiện nội dung lấy từ nguồn của họ, các quy tắc và quảng cáo của các tác giả minh họa định dạng.

## Phản hồi

Khi báo cáo một vấn đề, gồm có phiên bản ứng dụng, nền tảng, mô hình thiết bị và các bước để sao chép nó.

## Về kho này

Kho này chứa TaleMix liên kết phát hành, ảnh chụp màn hình, tài liệu hướng dẫn và ví dụ. Mã ứng dụng được bảo trì riêng.
