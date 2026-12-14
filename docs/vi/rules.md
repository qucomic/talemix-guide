# Hướng dẫn quy tắc

[Trang chủ](README.md) · **Ngôn ngữ** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Một quy tắc miêu tả cách TaleMix tìm và đọc nội dung từ một nguồn, hướng dẫn này bao gồm các lĩnh vực chính, thử nghiệm dòng chảy, và các trường hợp thất bại thông thường.

## Nhập và kiểm tra

Thiết lập Mở, rồi Bộ quản lý Quy tắc. Dùng Nhập để chọn tập tin JSON. Bạn cũng có thể dán JSON vào hộp thoại nhập khẩu. Nhập vào gói ví dụ, bật quy tắc bạn muốn, và thử trong Bộ sửa lỗi trước khi sửa đổi nó.

Tập tin JSON có thể chứa một đối tượng quy tắc hoặc một dãy đối tượng quy tắc. Cho mỗi quy tắc một bộ nhận diện độc nhất và một tên có thể đọc được. Kiểm tra tìm kiếm và phát hiện độc lập, rồi kiểm tra chương và nội dung theo thứ tự đó.

## Quy tắc đồng ruộng và nội dung chảy

Dùng bộ nhận diện ổn định, tên hiển thị, địa chỉ Mạng nguồn và nội dung. Cho phép tìm kiếm và phát hiện riêng. Tên trường bên dưới là các phím JSON.

Tìm kiếm và khám phá tạo ra tựa đề và địa chỉ kết quả. Địa chỉ mở trang chi tiết theo mặc định. Các quy tắc chương đó biến trang đó thành liên kết chương. Các quy tắc nội dung biến câu trả lời chương thành văn bản, hình ảnh, hoặc phương tiện truyền thông vui chơi.

Nếu trường yêu cầu chương rỗng, cơ chế có thể sử dụng địa chỉ công việc đã chọn. Nếu trường chứa nội dung trống, cơ chế có thể dùng địa chỉ chương đã chọn. Đối với một mục có khả năng nhập trực tiếp, chế độ trực tiếp có thể bỏ qua danh sách chương.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Địa chỉ và yêu cầu

Một địa chỉ có thể là tuyệt đối hoặc tương đối với nguồn. Giải quyết động cơ tương đối kết quả trong ngữ cảnh của các câu trả lời tạo ra chúng. Xây dựng các câu hỏi với các biến từ khoá và trang. Thêm vào mục nhập phát hiện và xác nhận rằng sự lựa chọn sẽ mở địa chỉ URL mong đợi.

Dùng một đối tượng yêu cầu khi điểm kết thúc cần một phương pháp HTTP, đầu trang hay một cơ thể nằm ngoài một địa chỉ URL đơn giản. Giữ mã hoá yêu cầu và trả lời riêng khi một nguồn cũ đòi hỏi chúng. Hãy kiểm tra lại địa chỉ URL và trạng thái cuối cùng trong việc gỡ lỗi.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Chọn và giá trị

Dùng CSS để khớp danh sách HTML, trích đoạn văn bản hay các thuộc tính. Đồng hồ chọn những người chạy chống lại mỗi nút kết quả, vì vậy một bộ chọn hoạt động chống lại toàn bộ trang có thể không tạo gì bên trong một mục. XPath và JSONPath cũng được hỗ trợ cho kiểu trả lời thích hợp.

Kiểm tra tựa đề đó và kết quả là những người chọn giá trị trả về cùng một mục. Văn bản, liên kết và hình ảnh có những trích dẫn khác nhau. Đối với ứng dụng JSON, kiểm tra cấu trúc thật trước khi ghi đường dẫn.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Xử lý JavaScript

Dùng JavaScript khi yêu cầu hay giá trị chiết xuất cần thiết một sự chuyển đổi mà người chọn không thể diễn tả. Trước tiên, hãy kiểm tra bộ chọn, rồi thêm sự chuyển đổi nhỏ nhất cần thiết. Hãy trả lại giá trị kiểu cần thiết.

Có thể tuyên bố trợ giúp chia sẻ trong tập lệnh phiên chạy. Giữ cách nhập rõ ràng và giữ thẻ ra ngoài các tập lệnh và ví dụ. Một trường biến đổi có thể nhận giá trị chiết xuất hiện thời.

```text
loadJs
.title@text@js:String(result).trim()
```

## Đăng nhập và các phiên chạy

Các trường trang kế nên gửi lại địa chỉ kế tiếp từ câu trả lời hiện thời. Dừng khi địa chỉ trống. Kiểm tra hai trang đầu và trang cuối để lấy kết quả trùng, con trỏ lặp đi lặp lại, hoặc liên kết để trở lại trang đầu.

Giữ các bước phụ thuộc phiên chạy trong cùng một dòng quy tắc. Nếu kết quả chỉ hoạt động sau khi mở lại trình duyệt, hãy kiểm tra xem yêu cầu có cần cùng phiên chạy quy tắc hay không và nguồn có cần ký tên hay không.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novels, Manga, video và âm thanh

Một quy tắc mới có thể đọc được. Một quy tắc manga trả lại địa chỉ Mạng ảnh hoặc đối tượng tài nguyên ảnh. Người đọc giữ thứ tự trở lại theo quy tắc, vì vậy hãy kiểm tra lại thứ tự trang trước khi thêm pagination hay image biến đổi.

Các quy tắc phim ảnh và âm thanh có thể trả lại một địa chỉ Mạng được ưa thích hoặc một đối tượng tài nguyên được hỗ trợ. Một trang Mạng mà nhúng vào một người chơi và một tập tin phương tiện có thể chơi khác nhau. Hãy kiểm tra yêu cầu phương tiện, định dạng và bất cứ tiêu đề nào cần thiết trong người chơi.

Một tài nguyên ảnh có thể xác định một địa chỉ URL và tiêu đề. Thêm một biến đổi ảnh chỉ khi nguồn yêu cầu và ứng dụng khách hỗ trợ việc chuyển đổi. Bắt đầu với một quy tắc ảnh đơn giản, trước khi bật tiến trình xử lý thêm.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Xác thực nơi Mạng

Một quy tắc có thể mô tả phương pháp ký hiệu của trang web. Đối tượng xác thực xác định phương pháp và nơi áp dụng. Người dùng cuối cùng nhập thông qua quy tắc của ứng dụng.

Giữ mật khẩu, cookie phiên chạy và biểu tượng truy cập được chia sẻ JSON. Hãy dùng nguồn gốc HTTPS đầy đủ cho các yêu cầu xác thực, rồi thử ra dòng chữ ký so với một dịch vụ bạn quản lý.

```text
auth.version
auth.entries
auth.inject
```

## Máy sao lưu

Đặt máy sao lưu chỉ khi nó phục vụ cùng một cấu trúc nguồn. Kiểm tra địa chỉ URL, bộ chọn và các đáp ứng phương tiện riêng. Giữ các giới hạn chữ ký ở cuối.

```text
backupHosts
```

## Lời khuyên ngắn gọn

Khuyên dùng quy tắc phim ảnh ngắn. Đặt địa chỉ nhập và bản đồ mục nhập dữ liệu. Một nguồn cấp dữ liệu dành riêng có thể vẽ bản đồ ô xem thử, danh sách tập tin và con trỏ; một quy tắc đơn giản hơn có thể sử dụng lại trường phát hiện khi kết xuất khớp với dữ liệu đó.

```text
recommendUrl
recommendFeed
```

## Name

Bắt đầu với giai đoạn đầu tiên bị lỗi. Hãy kiểm tra yêu cầu URL và trạng thái, rồi kiểm tra xem bộ chọn danh sách, trường mục và bộ chọn nội dung cuối cùng. So sánh mục thành công với mục đã thất bại bằng cách lưu phản hồi mẫu.

Để tìm kết quả trống, hãy kiểm tra xem máy phục vụ có trả về một trang đăng nhập, một trang lỗi hay một định dạng trả lời khác. Một trạng thái HTTP thành công không bảo đảm đáp ứng chứa nội dung.

Khi chia sẻ báo cáo lỗi, bao gồm phiên bản ứng dụng, nội dung, giai đoạn thất bại, và một quy tắc tối thiểu hoặc câu trả lời được sửa đổi. Gỡ bỏ địa chỉ và giấy ủy nhiệm riêng.

## Tải ví dụ quy tắc

Những quy tắc mẫu sử dụng các bộ chọn CND và định dạng HTML đơn giản. Đọc JSON cho mỗi kiểu nội dung, hoặc nhập gói kết hợp.

[Cả bốn ví dụ](../../rule_example/all.json) · [Tiểu thuyết](../../rule_example/novel.json) · [Manga](../../rule_example/manga.json) · [Video](../../rule_example/video.json) · [Âm thanh](../../rule_example/audio.json)

Các quy tắc đã bó nhắm vào máy phục vụ chứng minh cục bộ. Khi tổ chức nơi Mạng này, hãy đặt địa chỉ URL chung vào lúc xây dựng để tạo tập tin nhập khẩu chỉ tới các thiết bị cố định người chủ.
