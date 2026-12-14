### Thời gian chạy

- An- rô-bốt 7.0 hoặc sau (API 24) Cài đặt a APK bên ngoài cửa hàng có thể cần thiết cấp quyền cài đặt cho ứng dụng mở tập tin.
- iOS 13.0 hoặc sau này là mục tiêu được cấu hình triển khai. Hãy dùng liên kết phân phối được liệt kê để phát hành khi có sẵn.

## Tính năng dự án

- Đọc tiểu thuyết và truyện Manga, xem băng video và phim ngắn, và nghe nhạc hoặc sách ghi âm.
- Khám phá và tìm kiếm nội dung qua quy tắc. Quy tắc có thể phân tích chi tiết, danh sách chương và nội dung.
- Cấu hình các bộ chọn, yêu cầu, sắp xếp lại, và JavaScript xử lý trong JSON.
- Nhập một tập tin hoặc đăng ký với một bộ sưu tập quy tắc. Các tác giả quy tắc có thể giữ bộ sưu tập một cách độc lập.
- Sử dụng yêu thích, lịch sử, tải về ngoài luồng nơi hỗ trợ và 16 ngôn ngữ giao diện.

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

## Quá trình phát triển quy tắc

Bắt đầu với hướng dẫn toàn bộ và chỉ mục chương. Thư mục bao gồm các trường, yêu cầu, bộ chọn, JavaScript, tạo lại, tạo ảnh, xác thực, máy sao lưu, và khuyến cáo ngắn. Hãy dùng các mẫu có thể tải về để biết định dạng nhập khẩu.

## Viết những quy tắc với một đặc vụ AI

Một đặc vụ có thể đọc kỹ năng viết của kho lưu trữ để soạn thảo và kiểm tra JSON quy tắc.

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
