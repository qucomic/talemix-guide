# Tham chiếu trường quy tắc

Trang này liệt kê các trường của mô hình `Rule` hiện thời bằng giai đoạn thực hiện. Một chuỗi rỗng thường ngụ ý rằng khả năng không được bật, hoặc giá trị mặc định ngược không được dùng.

## Các trường cơ bản

| Trường | Kiểu | Nhiệm vụ |
| --- | --- | --- |
| `id` | Chuỗi | Cần phải điền vào bộ nhận diện duy nhất. Quy tắc hiện có có có thể bị đè nén bởi cùng một dấu hiệu nhận diện. |
| `name` | Chuỗi | Luật lệ cho thấy tên, phải được lấp đầy. |
| `author` | Chuỗi | Tác giả của luật. |
| `host` | Chuỗi | Địa chỉ gốc trang web cũng là một trong những cơ sở cơ sở cho họ hàng URL.. nên hoàn thành nó bằng `https://...`. |
| `backupHosts` | Cùng một dãy nguồn gương với tối đa 8. Hỗ trợ đồng phát hiện, bộ nhớ tạm, kiểm tra lại thất bại và sửa chữa bằng tay; không tự động chia sẻ chế độ đăng nhập. [Tên miền sao lưu](10-backup-hosts.md)。 |
| `icon` | Chuỗi | Biểu tượng luật URL, có thể là một địa chỉ tương đối. |
| `group` | Chuỗi | Quy tắc nhóm. |
| `contentType` | Int/ line | Kiểu nội dung được hiển thị trên bảng bên dưới. |
| `enabled` | Bool | Mặc định là `true`. |
| `createTime` | Int | Tạo siêu dữ liệu thời gian |
| `modifiedTime` | Int | Sửa đổi siêu dữ liệu thời gian. |
| `sort` | Int | Thứ tự mặc định cho nhập thứ nhất theo ngữ pháp cũ: giá trị lớn hơn, giá trị cao hơn. Thứ tự kế tiếp được điều chỉnh bởi người dùng ở đầu trang quản lý quy tắc hoặc bằng kéo. Nhắc lại việc nhập khẩu và đăng nhập không ghi đè lên thứ tự cục bộ. |
| `viewStyle` | Int | Kiểu dáng hiển thị mặc định cho việc nhập thứ nhất. Sau khi người dùng điều chỉnh ứng dụng, việc nhập thường xuyên và các cập nhật dài hạn không ghi đè lên vùng chọn cục bộ. |
| `postScript` | Chuỗi | Định dạng siêu dữ liệu tương ứng/ thuật toán; hiện thời chưa thực hiện như là bản sao cho tiến trình giải quyết cơ bản. |
| `subscriptionId` | Chuỗi | Giá trị tương quan nội bộ của việc đăng ký mà quy tắc thuộc về. |
| `editProtection` | Đối tượng | Các quy tắc biên soạn bảo vệ thông tin, mà được tạo ra bởi ứng dụng và không được khuyến khích để viết tay. |
| `itemOpenMode` | Chuỗi | `detail` (mặc định) đi vào chi tiết; `directContent` người đọc hoặc người chơi trực tiếp từ tìm kiếm hoặc phát hiện và bỏ qua thư mục. |

### `contentType`

| Số | Chuỗi | Nội dung |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Ảnh vẽ tranh |
| `1` | `novel` / `文字` | Lỗ rốn. |
| `2` | `video` / `视频` | Ảnh động |
| `3` | `audio` / `音频` | Âm thanh |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Nội dung đã trộn |

## Yêu cầu toàn cầu đấu với JavaScript

| Trường | Nhiệm vụ |
| --- | --- |
| `userAgent` | Quy tắc HTTP yêu cầu người dùng-Agent. Bạn có thể điền vào chuỗi chuẩn UA; bạn cũng có thể điền vào chuỗi đối tượng JSON khi bạn tương thích với quy tắc cũ như là đầu đề toàn cầu cho mọi yêu cầu cho quy tắc, được bao phủ bởi cùng tên của đối tượng đã yêu cầu `headers`. |
| `cookies` | Chỉ tương thích với các quy tắc cũ; cookie thật sự lưu trong bộ quản lý đăng nhập ứng dụng khách hàng và các trang sửa trang chuẩn và các quy tắc chia sẻ không còn được dùng. |
| `auth` | Cấu hình xác thực hợp nhất; địa chỉ đăng nhập web được cấu hình tại cổng `webview` tại `entries` . Xem thêm chi tiết. [Cấu hình Xác thực](09-authentication.md)。 |
| `loginUrl` | Trường cũ, chỉ tương thích với nhập; tự động chỉ định `auth.entries` và quy tắc mới không còn được tạo ra. |
| `fetchMode` | `http` hoặc `webview` . `webview` sử dụng một phiên chạy duyệt để có được bản vẽ HTML, vẫn còn xác thực/Cookie. |
| `useCryptoJS` | Vâng, `true` nội dung nạp sẵn CryptoJS. Trường thực hiện phổ biến xuất hiện `CryptoJS` Nó luôn luôn tự động, nhưng các quy tắc mới phụ thuộc vào nó. CryptoJS Nó nên được xác định rõ ràng là `true` 83 |
| `loadJs` | Một JS được thực hiện một lần khi một phiên họp quy tắc bắt đầu để xác định một chức năng công cộng và hằng số. |

`fetchMode: webview` hiện nay chỉ có GET người định vị được hỗ trợ, và POST / PUT người không được hỗ trợ. [WebView mode](02-address-and-request.md#webview-mode)。

## Tìm kiếm

| Trường | Nhiệm vụ |
| --- | --- |
| `enableSearch` | Cho phép tìm kiếm, mặc định `true`. |
| `searchUrl` | Tìm kiếm các quy tắc địa chỉ ở trang đầu tiên, phổ biến `keyword` và `page`. |
| `searchNextUrl` | Tìm kiếm trang kế tiếp. Nó có thể là một bộ chọn liên kết trên trang hoặc một mẫu địa chỉ. |
| `searchList` | Lấy danh sách các nút công việc từ câu trả lời tìm kiếm. |
| `searchName` | Tên công việc, cần thiết. |
| `searchResult` | Địa chỉ trang của tác vụ, cũng có thể là địa chỉ chương hoặc liên kết phương tiện theo chế độ trực tiếp, là cần thiết. |
| `searchTags` | Danh sách thẻ. |
| `searchCover` | Bạn có thể trở lại bình thường URL, `URL + headers` đối tượng gốc AES, hoặc một tài nguyên hình ảnh JS. |
| `searchAuthor` | Tác giả. |
| `searchStatus` | Tình trạng của sự tuần tự/sự kiểm soát vv. |
| `searchChapter` | Tên chương gần đây nhất. |
| `searchDescription` | Giới thiệu. |

## Tìm thấy cánh đồng

Quy tắc lấy giá trị của `discover*` phù hợp với cùng tên `search*` trường.

| Trường | Nhiệm vụ |
| --- | --- |
| `enableDiscover` | Mặc định là `true`. |
| `discoverUrl` | Các quy tắc phân loại và địa chỉ được tìm thấy để hỗ trợ các nhóm chọn di sản `::`, `@js:` 0, `@@DiscoverRule:` và các nhóm chọn lọc `@@DiscoverRule:` + `groups` . |
| `recommendUrl` | Hãy chọn trò chơi ngắn để đề nghị yêu cầu đầu tiên và chấp nhận URL, đối tượng của yêu cầu hoặc ưu tiên JS. được đưa ra cho mục nhập hạng mặc định. |
| `recommendFeed` | Tùy chọn, bạn có thể tự đề nghị độ phân giải, bản đồ hoạt động, xem thử, thiết lập đầy đủ và con chạy. Chỉ các lối vào cấu hình sẽ được dùng cho `discover*`. Xem thêm. [Lời khuyên ngắn gọn thôi.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Tìm trang kế tiếp của trình Chọn liên kết hoặc địa chỉ. |
| `discoverList` | Danh sách các nút làm việc. |
| `discoverName` | Tên công việc, cần thiết. |
| `discoverResult` | Địa chỉ trang của tác vụ, cũng có thể là địa chỉ chương hoặc liên kết phương tiện theo chế độ trực tiếp, là cần thiết. |
| `discoverTags` | Danh sách thẻ. |
| `discoverCover` | Tìm thấy vỏ bọc, sử dụng cùng một giao thức hình ảnh với `searchCover`. |
| `discoverAuthor` | Tác giả. |
| `discoverStatus` | Tình hình thế nào? |
| `discoverChapter` | Tên chương gần đây nhất. |
| `discoverDescription` | Giới thiệu. |

### Định dạng di sản cho `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

Định dạng của hai đoạn `频道::URL` cũng có sẵn, tại thời điểm đó tên lớp được mặc định là "Tất cả". Nhiều dòng bị phá vỡ hoặc tách ra bởi di sản `&&`.

## Trường thư mục

| Trường | Nhiệm vụ |
| --- | --- |
| `enableMultiRoads` | Có nên bật thư mục đa dòng hay không. |
| `chapterUrl` | Địa chỉ của trang thư mục. |
| `chapterNextUrl` | Trang kế tiếp của thư mục chọn hoặc mẫu địa chỉ. |
| `chapterList` | Danh sách các chương. |
| `chapterSourceOrder` | Thứ tự gốc của thư mục nơi Mạng: `asc` (mặc định là cũ để mới) hoặc `desc` (mới sang cũ). Áp dụng để chuyển đổi sang cú pháp đọc đúng khi tải thư mục. |
| `chapterName` | Tên chương, cần thiết. |
| `chapterResult` | Bạn có thể trả lại địa chỉ, ID hoặc cấu trúc chuỗi cho `contentUrl`; ít nhất một với `chapterPayload`. |
| `chapterPayload` | Chương nhúng dữ liệu. Dùng câu trả lời thư mục cho một tình huống mà đã chứa cơ thể, danh sách ảnh hoặc chơi thông tin; và `chapterResult` ít nhất một. |
| `chapterLock` | Chương khóa các chuỗi trạng thái. |
| `chapterRoads` | Danh sách đa nút. |
| `chapterRoadName` | Tên dòng hiện tại. |
| `chapterCover` | Chương bìa. Giao thức hình ảnh tương tự được sử dụng để tìm kiếm/giải mã trang bìa, và để tìm thấy cơ thể truyện tranh. |
| `chapterTime` | Giữ các trường/so sánh; bản đồ thư mục đích hiện thời không tiêu thụ giá trị đó. |

Khi bạn mở nhiều đường, bạn sẽ có mọi đường thẳng đầu tiên với `chapterRoads`, và sau đó bạn thực hiện `chapterRoadName` và các quy tắc chương trong dòng hiện tại.

`chapterSourceOrder` Mô tả thứ tự nguồn của toàn bộ thư mục (kể cả mọi trang).
`@css:...@[-1:0]` thay thế nó: chiến dịch này chỉ đảo ngược các nút nhận được bởi người chọn lựa đầu tiên hiện tại và trong thư mục vượt ngục trở thành "một trang đảo ngược và giữa các trang cùng một thứ tự ".

## Đoạn văn bản dương

| Trường | Nhiệm vụ |
| --- | --- |
| `contentUrl` | Văn bản yêu cầu địa chỉ. Chỉ khi `chapterPayload` không có kết quả hợp lệ; trống được dùng trực tiếp bởi `chapterResult`. Trả lại `null` hoặc `{skip:true}` có thể bỏ qua yêu cầu. |
| `contentNextUrl` | Địa chỉ tiếp theo trong cơ thể là trường hợp cùng một chương được chia thành nhiều trang. |
| `contentItems` | Novel trả lại danh sách văn bản, truyện tranh trả lại hình ảnh bởi trang URL /photo, xem[Bức tranh và các đường vẽ truyện tranh](06-images-and-transforms.md#manga-image-lines).. video trả lại địa chỉ trò chơi, đối tượng tài nguyên video hoặc trang tài nguyên, xem[Nguồn tài nguyên phim ảnh và sự rõ ràng](#video-resources); khán giả[Tài nguyên phát nhạc](#audio-playback)。 |
| `mangaQualityLines` | Các truyện tranh có thể được lập bản đồ. Ưu tiên đầu tiên là sử dụng `smooth` và `clear`, đồng thời trích dẫn các hình ảnh có trật tự `line` ID. |

Đầu vào văn bản được xác định theo thứ tự sau:

1. `chapterPayload` kết quả: Bỏ qua yêu cầu văn bản là `result` của `contentItems`;
2. Nếu không `contentUrl` không rỗng: thực hiện yêu cầu văn bản;
3. Nếu không, `chapterResult`, giữ cho luật lệ cũ phù hợp.

<a name="audio-playback"></a>
## Tài nguyên phát nhạc

Ở mặt di động, bạn có thể chơi bài hát, harcast và sách âm thanh với `contentType: "audio"`. Âm thanh đơn đặt `itemOpenMode: "directContent"`. Khi `contentUrl` và `contentItems` trống rỗng, địa chỉ kết quả hoặc `chapterResult` được sử dụng trực tiếp như địa chỉ truyền thông. Nhiều bộ sử dụng chế độ mặc định `detail` và tạo danh sách với các trường đã có.

`contentItems` trở lại URL chuỗi hay `{url, headers}` đối tượng, ví dụ. `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}`, nếu bạn cần giải mã âm thanh từ một trang hoặc giao diện. Địa chỉ tương đối dựa trên địa chỉ đã yêu cầu để giải mã tài nguyên, và hợp lệ đầu tiên HTTP Địa chỉ trên mỗi tập tin được hiển thị theo mặc định. Khi bạn trả lại nhiều địa chỉ, bạn có thể điền vào `line`, e.g. `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]`kết thúc di động cung cấp một công tắc âm thanh. Đối tượng tài nguyên cũng có thể trở lại `cover` (đã thu hồi URL) và `lyrics` (LRC hoặc văn bản thường. Những thuộc tính này trở lại với tài nguyên âm thanh.

- `line` là tên âm thanh, được điền bởi âm thanh thực sự được trả về từ trang web. video ' `qualityHeight`' được sử dụng cho độ phân giải điểm ảnh và không tham gia vào chọn âm thanh.
- `headers` là người đứng đầu của các phương tiện truyền thông. `cover` có thể được sử dụng để chỉ ra văn bản của lời bài `lyrics`.
- Chơi bộ nhớ tạm và việc tải về bị tắt được quản lý bởi một kết thúc di động, và quy tắc không cần thiết phải công bố trường tương ứng. Kết thúc màn hình hiện thời chỉ cung cấp mẹo nhập âm thanh.

## Các trường bị bỏ

Trong luật cũ `enableUpload`, `searchItems`, `discoverItems` và
`chapterItems` sẽ bị bỏ qua âm thầm khi nhập khẩu, và những chìa khóa này sẽ không được liệt kê khi các quy tắc mới được xuất khẩu.
Xin hãy dùng danh sách các nút mô tả `searchList`, `discoverList` và `chapterList`.

Ví dụ cụ thể:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

Biến cho giai đoạn văn bản được đồng ý: `result` là kết quả của `chapterPayload` . `lastResult` là
`chapterResult`, `baseUrl` là địa chỉ của bảng nội dung đã tăng lên đến chương. `chapterPayload` chỉ cung cấp đầu vào giải mã.
Không có quy tắc `contentItems` nào sẽ được che đậy hoặc viết lại.

Khi `chapterResult` là trống rỗng và `chapterPayload` có một giá trị, áp dụng chuỗi trả tiền tải ổn định như
Tương thích với kết quả của chương, do đó giai đoạn văn bản `lastResult` Bạn cũng có thể đọc chuỗi.
Cung cấp một chỉ số ngắn, ổn định và chỉ `chapterResult` để dễ dàng đọc hồ sơ và chỉ số bộ nhớ tạm.

<a name="video-resources"></a>
### Nguồn tài nguyên phim ảnh và sự rõ ràng

`contentItems` của các quy tắc video (`contentType: 2`♪ Có thể trở về URL, `URL@headers{...}`đối tượng tài nguyên phim ảnh với `url`hoặc dãy của những giá trị này. Địa chỉ tương đối được phân tích bởi cơ chế theo nguồn cơ thể hiện thời. Các quy tắc để trở về chỉ có thể theo sau một địa chỉ.

Khi có nhiều địa chỉ chơi trong cùng một dòng, hãy để `contentItems`. Ví dụ: JavaScript Biểu thức, nguyên tắc JSON vừa `contentItems` Giá trị là một chuỗi.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` là số nguyên dương của mỗi tài nguyên video theo điểm ảnh. Ứng dụng khách hiển thị `720`, `1080` như `720P`, `1080P`. Hãy dùng độ phân giải thực sự được cung cấp bởi trang web.
- Đầu tiên của các mảng là địa chỉ chơi mặc định. Ứng dụng khách cũ đã hỗ trợ tập tin tài nguyên video sẽ đọc trang đầu, theo đó bạn có thể sắp xếp một địa chỉ mặc định tương thích tốt hơn.
- Mỗi địa chỉ đều có một địa chỉ riêng. `headers`、`format`、`variant` hay `transform`Nếu có `variant`Cùng phiên bản truyền thông của cùng một tập hợp nên được ký với một dấu hiệu ổn định URL Dấu này cũng sẽ tiếp tục được dùng khi cập nhật.
- Nhiều dòng có thể được sử dụng để chuyển đổi sang một thư mục đứng-một cuốn sách. độ phân giải khác nhau của cùng một tập được trả lại từ `contentItems`, và các phần, các đường thẳng và các quy tắc có thể theo cấu hình.
- Một địa chỉ của HLS Master có thể được trả lại và có thể đọc nội bộ theo dõi. Nếu nhiều khe có địa chỉ riêng, hãy sử dụng danh sách tài nguyên. Trước tiên, bạn có thể chọn khe cắm địa chỉ, và địa chỉ đã chọn là HLS Master trước khi chọn đường dẫn nội bộ.

### Tài nguyên ảnh chụp

`searchCover` . `discoverCover` . `chapterCover` và truyện tranh `contentItems` có chung định dạng đối tượng cơ bản, tất cả ủng hộ:

- Tướng URL;
- `{url, headers}` Đầu của yêu cầu độc lập;
- `{url, headers, transform: {type: "aes", ...}}` thổ dân AES;
- `{url, headers, transform: {type: "js", handler, args}}` Name JS.

Trường bìa chỉ có tài nguyên hình ảnh hợp lệ đầu tiên trong kết quả quy tắc; truyện tranh `contentItems` bảo tồn tất cả tài nguyên ảnh và chuỗi. Xem định dạng đầy đủ [Yêu cầu chụp ảnh, AES Decrypt và Named JS](06-images-and-transforms.md)。

## Điểm nối tiếp

- `chapterUrl == ""` không phải là lỗi: thư mục mặc định các chi tiết của công việc.
- `contentUrl == ""` không phải là một lỗi: văn bản hoàn toàn thừa kế địa chỉ chương.
- `result` của các quy tắc địa chỉ đề cập đến địa chỉ ngược dòng của quá trình hiện tại; `result` của các quy tắc cất cánh nói về phản ứng hiện tại hoặc giá trị được chọn hiện tại.
