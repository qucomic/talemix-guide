# Đề xuất phim ngắn

Lời khuyên chơi ngắn áp dụng cho các quy tắc video di động. Đặt `contentType: "video"` và giữ `enableDiscover: true` (giá trị mặc định). Nếu chỉ có lời khuyên chơi ngắn được cung cấp bởi nguồn, `discoverUrl` có thể bỏ qua và `enableSearch` đóng cửa.

## Mục nhập và phiên dịch

- `recommendUrl` Đây là đề nghị đầu tiên, hỗ trợ bình thường. URL, trang ngắt mẫu, đối tượng yêu cầu và quy tắc địa chỉ `@js:`Đối tượng có thể được chỉ định `method`, `headers` và `body`.
- Chỉ `recommendUrl` tiếp tục sử dụng `discover*` để khai thác các tác phẩm, `discoverNextUrl` để tải các mẻ tiếp theo, và `chapter*`, `content*` để thu thập thư mục và các nguồn chơi. Cổng liệt kê mặc định không được cấu hình `recommendUrl`.
- Đồng thời, `recommendFeed`, trò chơi ngắn khuyên nên dùng bản đồ độc lập.

| `recommendFeed` Fields | Nhiệm vụ |
| --- | --- |
| `list` | Cần phải điền vào danh sách các chiết xuất liên quan đến toàn bộ câu trả lời được đề nghị. |
| `title` | Tên trường giao diện được xác định bởi người chọn. |
| `id` | Giữ ổn định công việc. `url`, 2 thứ đó được cấu hình ít nhất 1. |
| `url` | Những chi tiết về công việc hoặc danh mục API có thể truy cập đầy đủ khi cần thiết để kết hợp với `chapter*`. |
| `poster` | Hãy chọn trang bìa để hỗ trợ địa chỉ, danh sách các địa chỉ hoặc đối tượng tài nguyên ảnh. |
| `media` | Video ngắn hoặc xem thử có thể được bật trực tiếp. Nhiều giá trị là ứng cử viên cho cùng một video [Tài nguyên ảnh động](01-fields.md#video-resources)。 |
| `episodes` | Một danh mục đầy đủ các vở kịch đã được chọn gồm `list` . `title` . `id` . `url` . `media` bản đồ. |
| `mediaRole` | Lớp bên ngoài `media` có thể được đặt thành `full` khi nó đã là một video hoàn chỉnh. Ngay cả khi cung cấp chi tiết địa chỉ và các quy tắc thư mục, thì nguồn tài nguyên bên ngoài được chơi trực tiếp. |
| `nextRequest` | Quy tắc mở rộng tùy chọn để nhận hồi đáp hiện thời và tạo yêu cầu tiếp theo. |

Ba địa chỉ tương ứng với các giai đoạn khác nhau. Công việc `url` có sẵn cho Catatal `chapter*`, một bộ sưu tập duy nhất `url` để phát lại thông tin `content*`, và `media` có sẵn trực tiếp từ người chơi. Địa chỉ tương đối được dựa trên địa chỉ hiện thời đáp ứng yêu cầu tương ứng.

## Một video và con chạy

Dưới đây là quy tắc đầy đủ. Địa chỉ giao diện và bộ chọn cần phải được thay thế bởi nguồn thực tế.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

Chỉ những video ngắn giúp ổn định IDs và có thể bỏ qua `url` . Bạn có thể thêm video đầy đủ vào trang chi tiết. `url` Bản đồ và Set `"mediaRole": "full"`, trang tiếp tục chỉ chơi video đầy đủ.

## Toàn bộ giao diện

`episodes.list` Danh sách các trò chơi được đưa ra so với tác phẩm hiện thời. `episodes` Các cánh đồng được chiết xuất tương đương với một bộ duy nhất. `media` hay `url` mỗi tập được chơi trực tiếp tại `media`Chỉ trong một bộ `url`tầng trên cùng `contentItems` đã cấu hình và cấu hình `contentUrl` cần thiết để chuyển đổi yêu cầu. Đề nghị đặt đơn sắc ổn định `id` sẽ được lập bản đồ để cho phép khôi phục cùng một tập sau khi địa chỉ trò chơi thay đổi.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## Chi tiết về cơ thể trở lại hoặc đặt đầy đủ

Nếu câu trả lời được khuyến khích chỉ chứa ô xem thử hoặc một phần của trò chơi, các mục lục đầy đủ sẽ được thu thập bằng công việc `url` cộng với sự tồn tại `chapter*` Các lĩnh vực. giả định sau đây là chi tiết API trả lại mục nhập hoạt động với `videos`, mỗi điểm chỉ tới một bộ tin nhắn API.

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` Khi bạn để lại khoảng trống để yêu cầu công việc `url`. Thư mục API cần phải được chuyển đổi bằng `chapterUrl`. Khi bạn không có ô xem trước, ứng dụng khách lấy thư mục và chơi tập đầu tiên. Khi bạn cấu hình ô xem thử, thư mục có thể được nạp riêng, ô xem lại và tiến trình được ghi chép riêng. Thư mục chỉ hiển thị « Xem đầy đủ » khi bạn có một mảnh hoạt động, và « Xem đầy đủ » được hiển thị trong hai tập tin hoặc nhiều tập tin khác. Chỉ một nguồn trực tiếp được cung cấp mà không có hai điểm.

<a name="recommendation-pagination"></a>
## Xem xét lại và thẩm tra

- `recommendFeed.nextRequest` Chỉ lần đầu tiên được yêu cầu khi bạn rời không gian. Nó có thể lấy ra toàn bộ địa chỉ tiếp theo và cũng có thể được dùng. `@js:` Đọc câu trả lời hiện thời `result`Danh sách _liên lạc URLor yêu cầu bởi `null`.. cùng một nguồn làm mới lại yêu cầu đầu tiên và cấu hình mở rộng có thể được bao phủ.HTTP Phương pháp và cơ thể của yêu cầu được chỉ định bởi quy tắc đổi mới.
- Khi một mẻ rỗng hoặc toàn bộ hàng được nhân đôi, bạn có thể tiếp tục đi theo con chạy miễn là bạn có yêu cầu mới. Một số tối đa ba hàng sẽ được tải vào một thời điểm và yêu cầu lặp đi lặp lại. Mỗi lần giao diện trả về nội dung ngẫu nhiên, nó cũng cần thiết để phân biệt giữa các yêu cầu, ví dụ, từ con chạy hay trang ngắt các tham số được hỗ trợ bởi giao diện.
- Kiểm tra sự ổn định của ID làm việc, danh sách ghi chép và liên kết trong câu trả lời thật. Kiểm tra các lô trống thứ nhất, lặp lại con trỏ, mảnh đầy đủ của mục nhập và thư mục đang yêu cầu. Xác thực ngoại tuyến chỉ xác thực cấu trúc quy tắc.
