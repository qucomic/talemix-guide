# Khắc phục sự cố

Chúng ta nên kiểm tra lỗi của quy tắc này ở giai đoạn thực hiện, thay vì lặp đi lặp lại việc chọn lại khi người ta “không muốn nạp đạn ”.

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## 5 xét nghiệm đầu tiên.

1. `host` tinh khiết URL, không phải đường dẫn Markdown.
2. Cuối cùng, yêu cầu địa chỉ sẽ tới trang đã mong đợi và được chuyển tiếp đến đăng nhập, xác thực hoặc 454 trang.
3. `*List` dù có tìm thấy nút hay không.
4. Trong một nút duy nhất, `*Name` và `*Result` không rỗng. Máy sẽ bỏ tên hay mục của máy URL Nó trống rỗng.
5. Có nên so sánh một người bà con URL với trang hiện tại, thay vì một chuỗi đơn giản đánh vần `host`.

## Tìm thấy phân loại mã nguồn JS hoặc `${theme.name}`

Lý do thường là `discoverUrl` không nhập vào JS trước, hoặc các quy tắc không thực sự bắt đầu với `@js:`.

Kiểm tra:

- Cho dù chỉ là một khoảng trống trước `@js:`;
- Cho dù nó được viết sai như `@js` / `@JS ` / đầy đủ hình chữ nhật;
- JS cuối cùng trả lại `频道::分类::URL` chuỗi hoặc danh sách;
- Có xác định `theme` đang được sử dụng sai trong một chuỗi.

Thứ tự phân loại hiện tại là: `@@DiscoverRule:` G tại đầu `@js:` di sản `::`.

## `FormatException: Unexpected character ... (async() => {`

Điều này có nghĩa là JavaScript mã nguồn được gửi tới JSON bộ giải quyết thay vì JS chạy thời gian.

Nguyên nhân chung:

- Fields không hỗ trợ JS nhưng chỉ đơn giản là phát hành mã nguồn JS;
- Nó nên được viết vào năm `@js:` mà không có tiền tố.
- Người gọi lại chuỗi/giải quyết đối tượng mà JS trở lại.

## `Converting object to an encodable object failed: Instance of 'Element'`

Có nghĩa là HTML, `Element` đối tượng được gửi trực tiếp đến biên giới JSON. vượt qua ranh giới JS nên vượt qua chuỗi, dãy hoặc JSON vật thể mà không có Dart/ HTML DOM vật thể.

Dùng ưu tiên:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

hoặc trước khi JS `@text` / `@html` / `@outerHtml` / `@href` biến một nút thành một chuỗi.

## `ReferenceError: 'xxx' is not defined`

Kiểm tra miền JS trước:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Di chuyển khai báo biến bên ngoài `if`. Nếu một hàm không tồn tại, hãy kiểm tra xem `loadJs` được khởi tạo thành công và tên hàm là phù hợp.

## `TypeError: not a function`

Nguyên nhân chung:

- Quên `await css(...)` đi, hãy gọi `.join()` / `.map()`;
- Gọi hàm chưa xác định `loadJs`;
- Xem xét các mảng được trả lại bởi `httpByte` như đối tượng của `{bytes}`;
- `result` của chuỗi JS là một chuỗi đơn, mà chỉ có các chức năng kinh doanh theo hàng loạt được gọi là.

## `SyntaxError: unexpected token '<'`

Thông thường:

```javascript
JSON.parse(result)
```

Tuy nhiên, `result` thực sự là trang không đúng trang/ lẻn vào đầu năm `<!DOCTYPE html>` .. đang kiểm tra yêu cầu URL . HTTP , Cookie, Reverer, người dùng-Agent và `fetchMode` .

## HTTP 404, ở trong địa chỉ. `%40js%3A...`.

Điều này có nghĩa là toàn bộ đoạn `@js:` được dùng như một chuỗi URL và mã hóa URL.

Kiểm tra:

- JS được viết trong trường địa chỉ (v. d.) `contentNextUrl`) thay cho trường thuộc tính thông thường;
- Cho dù nó thực sự bắt đầu với `@js:`;
- Có nên sử dụng phiên bản mã mới đã hỗ trợ địa chỉ JS hay không.

## Danh sách này không khớp, nhưng phiên bản cũ thì có.

Chẳng hạn:

```text
.newbook_list&&.articlegeneral
```

Hỗ trợ hiện tại cho `&&` cộng lại.

1. Kiểm tra xem phản ứng hiện thời có chứa cả hai nút này không.
2. Kiểm tra nếu bạn có một trang môi trường và các quy tắc là một bộ chọn phiên bản di động, hoặc ngược lại.
3. Kiểm tra người dùng, Cookie và URL.
4. Đã kiểm tra riêng lẻ `.newbook_list` và `.articlegeneral`.

## Có danh sách các nút, nhưng trang vẫn không nói nội dung

Danh sách các tác phẩm đòi hỏi `name` và `result` để có hiệu quả cùng một lúc; chương này đòi hỏi `chapterName`, và `chapterResult` hoặc `chapterPayload` ít nhất một giá trị.

Thử & nghiệm đơn:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

Danh sách giống nhau.

## `chapterUrl` không còn chương nào nữa.

`chapterUrl`, nếu bạn rời khỏi một không gian, thường thì bạn sẽ thừa kế chi tiết công việc của mình.

- `searchResult` / `discoverResult` không chỉ đến bảng mục lục trang;
- `chapterList` là cấu trúc trang sai;
- Chương API hoặc URL tại thời điểm đó `chapterUrl` là yêu cầu;
- Trang yêu cầu các phiên bản vẽ hay đăng nhập WebView

## Trang thư mục luôn luôn được tải

Thư mục sẽ tiếp tục miễn là `chapterNextUrl` trả lại cho URL. Nếu một mẫu thuần túy `$page` được sử dụng, máy phục vụ sẽ trả lại một trang trùng cho số siêu lớn, URL đã khác nhau và động cơ không thể được đánh giá là vượt qua URL.

Đề nghị một liên kết thật sự từ trang này sang trang tiếp theo:

```json
"chapterNextUrl": ".next@href"
```

Trang cuối cùng không dừng lại tự nhiên ở `.next` .

## `paginationCycle`

Phương pháp + URL + cơ thể chính xác như trang đã yêu cầu. Kiểm tra xem `$page` có thật sự tham gia vào tính toán của URL / cơ thể, hoặc cho dù các trang chọn sai về các liên kết trang hiện tại.

## Yêu cầu thời hạn, gửi lại trang chi tiết thành công hơn

Thời hạn là một yêu cầu không thành công, không phải lỗi ngữ pháp dựa trên quy tắc. Nhấn vào trên trang và chi tiết phải sử dụng cùng phiên chạy quy tắc và nhà cung cấp nội dung có thể sử dụng lại.

Tác giả của quy tắc vẫn nên xem xét:

- ( b) Nơi này có bị giới hạn về tốc độ hay không;
- Cho dù bộ đếm ngược/Cookie/User-Agent được giữ lại trong yêu cầu qua cpter;
- JS không có chu kỳ chờ đợi hay chu kỳ không giới hạn trong hơn năm giây.

## Name

Trong giai đoạn giải mã câu trả lời, có những sự mâu thuẫn xảy ra trong giai đoạn CSS / XPath.

Thứ tự xử lý:

1. Kiểm tra số HTTP `Content-Type`.
2. Kiểm tra HTML `<meta charset="gbk">` hoặc XML mã hóa.
3. Ghi rõ `responseEncoding: "gbk"` trong yêu cầu xây dựng.
4. Nếu từ tìm kiếm cũng là GBK, viết `requestEncoding: "gbk"`.

Đừng chỉ viết di sản `encoding: "gbk"`, nhưng giả sử rằng câu trả lời phải được giải mã bởi GBK; đó là một bí danh yêu cầu.

## Lỗi tải ảnh

Ba mức độ thanh tra:

1. URL Trích dẫn: `contentItems` Return một cách chính xác URL hoặc `{url,...}`.
2. Yêu cầu hình ảnh: Cần bộ duyệt, người dùng-Agent, Cookie, HTTP hay không.
3. Tiến trình/ Giải mã: có phải byte thường là ảnh thật không; có phải AES phím/ chế độ/ mảng/ miếng đệm là đúng không; tên JS có hợp lệ hay không và MIME.

### `Bad GBK encoding 0x...`

Đây không phải là lỗi ngữ pháp của AES, mà là văn bản bí mật nhập mật vào mã hoá văn bản trước khi giải mã. Sau khi sử dụng cấu trúc `{url, transform}`, bộ giải mã hình ảnh yêu cầu một hồi đáp nhị phân. Xem kiểm tra đầy đủ. [Yêu cầu ảnh và thay đổi](06-images-and-transforms.md)。

### AES không thể được hiển thị sau

- Khóa UTF -8 hay hex/cơ sở64?
- Khóa được giải mã 16/24/32 byte?
- CBC IV là 16 byte?
- Trạm PKCS7 hay không gì hết?
- Phải xoá đoạn bí mật này trước khi định nghĩa, nên đặt tên cho nó là JS.

## WebView Không hỗ trợ POST /body

Đây là sự ràng buộc rõ ràng, không phải vấn đề mạng. `fetchMode: webview` chỉ hỗ trợ GET định vị. Nếu tìm kiếm phải là POST, nó cần:

- Thay thế toàn bộ quy tắc với `fetchMode: http` và đáp ứng trang web thông qua HTTP Cookie/request; hoặc
- Sử dụng nơi GET để tìm kiếm truy cập.

Đừng dùng `@webview:` để cố gắng đổi một địa chỉ, tiền tố không được hỗ trợ.

## Làm thế nào để đánh giá đó là luật hay là một trạm?

- Cùng một điều URL không thể truy cập được dưới người dùng-Agent/Cookie hiện thời: địa chỉ trang web/network/portification trước.
- Yêu cầu thành công và phản ứng là mục tiêu, nhưng `*List` trống rỗng: sự lựa chọn là một câu hỏi.
- `*List` có các nguyên tố, nhưng tất cả các vật dụng đã bị loại bỏ: `*Name` hoặc `*Result`.
- Toàn bộ khu vực của địa chỉ là JS hoặc `%40js`: giai đoạn đánh giá địa chỉ là vấn đề.
- Theo dõi cổ phiếu JS chỉ đến `analyzer.js`: Xem số điện thoại JS, lĩnh vực, hứa hẹn và kiểu trở lại.
- Hình URL có thể truy cập nhưng hình ảnh đã được giải mã thất bại: hãy kiểm tra nếu nó được mã hóa, HTML đáp ứng an toàn dây chuyền hoặc MIME lỗi.
