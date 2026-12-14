# JavaScript

JavaScript được dùng để tính toán, địa chỉ động, chữ ký, số nguyên dữ liệu và số tùy chỉnh mà không thể được hiển thị bởi người chọn. Kết thúc di động hiện thời sử dụng tập lệnh quy tắc chạy QuickJS.

## Cơ bản

```javascript
@js:
(() => {
  return result.trim();
})()
```

Mã bước:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

Luật JS có thể được trả lại:

- `string` / `number` / `boolean`
- `null`
- Đối tượng JSON
- Array (giữ các giá trị trên)
- Hãy hứa rằng, trong đó có `async` IIFE

Tên trường địa chỉ `recommendUrl` và `recommendFeed.nextRequest` JS) chỉ chấp nhận URL Chuỗi, đối tượng đã yêu cầu, hoặc `null`Nó được tìm thấy `discoverUrl` Nhật ký JS có thể trả lại chuỗi, danh sách, hoặc yêu cầu đối tượng. `contentItems` ảnh gửi về URL giường vẽ thay thế trên cùng một trang là trong `lines` Một loạt các vật trên cùng một trang và được trình bày đầy đủ.[Bức tranh và các đường vẽ truyện tranh](06-images-and-transforms.md#manga-image-lines). `contentItems` có thể trả lại URL hoặc[Các đối tượng tài nguyên ảnh động và các mảng của chúng](01-fields.md#video-resources)。

## Giữ biến toàn cục

Những biến số sau được cập nhật trước mỗi lần thực hiện:

| Biến | Nghĩa là |
| --- | --- |
| `result` | Đầu vào hiện thời. Quy tắc địa chỉ thường là kết quả ngược; quy tắc chiếm lấy là câu trả lời hiện thời hay giá trị chuỗi hiện thời. |
| `lastResult` | Kết quả của giai đoạn ngược dòng, chẳng hạn, văn bản cơ thể có thể được phân tích để bảo tồn mục nhập của chương. |
| `baseUrl` | Trang hiện tại đầy đủ địa chỉ. |
| `host` | Quy tắc `host` . |
| `page` | Số trang hiện tại, bắt đầu với 1. |
| `pageSize` | Cỡ trang hiện thời trong ngữ cảnh. |
| `cookie` | Quy tắc ngữ cảnh Cookie. |
| `keyword` | Các từ tìm kiếm; giai đoạn không tìm kiếm thường là một chuỗi rỗng. |

Ghi chú:

- JS `keyword` . `page` . `result` .. chứ không phải `$keyword` . `$page` . `$result` .
- Đừng tự che giấu những sự e dè này như một trạng thái toàn cầu vĩnh viễn, và chúng sẽ được cập nhật trước khi thực hiện tiếp theo.
- Kiểu `result` phụ thuộc vào vị trí của cuộc hành hình, có thể là một chuỗi, JSON, dãy hoặc dãy số theo thứ tự. Nếu bạn cần dùng `Array.isArray(result)` hay `typeof result` trước tiên.

## Trói JS và độc lập JS

### Đã xích JS: thực hiện giá trị theo giá trị

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Trước tiên hãy chụp một tấm hình URL, JS thực hiện mỗi URL một lần, mỗi lần `result` là một chuỗi đơn.

### JS độc lập:

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

Tại thời điểm này, JS thực hiện chỉ một lần, `result` là toàn bộ phản hồi của trang hiện tại.

### JS tiếp tục phân tích sau

Phiên bản cũ của các quy tắc cho phép bổ sung JSONPath, CSS hoặc XPath sau JS. phiên bản mới cũng giữ lại này đa giai đoạn thực hiện:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Đây không phải là `@json:` dạng JavaScriptĐộng cơ sẽ bắt đầu với JS phía trước, sau đó là giá trị trả về.
Giai đoạn tiếp theo `result`Vì vậy, JS phải trả lại chuỗi, đối tượng hoặc danh sách mà người kế nhiệm có thể đọc.

## Bộ chọn API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Lùi |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Những APIs đang đi bộ và phải là `await`. Lỗi:

```javascript
const title = css(result, ".title@text").join("");
```

Chính xác:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API cho các giá trị trả về chi tiết [Địa chỉ và yêu cầu](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` được thực hiện một lần trong việc khởi đầu một phiên họp hành pháp, phù hợp với các chức năng công cộng:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Các trường khác được gọi trực tiếp:

```javascript
@js:normalizeTitle(result)
```

Đã đồng ý:

- `loadJs` chỉ định nghĩa các chức năng và hằng số cần thiết và không gửi yêu cầu liên quan đến trang hiện tại ở giai đoạn đầu tiên.
- Các biến số toàn cầu được chia sẻ chỉ có thể nhìn thấy trong cùng luồng quy tắc/sự ám ảnh, và các quy tắc khác nhau không chia sẻ các đối tượng JS toàn cầu.
- Các cuộc tìm kiếm, khám phá và chi tiết công việc mỗi người đều có một phiên làm việc; mục lục công việc và cơ thể của công việc có cùng dòng chảy.
- Phiên chạy này được phát hành sau khi khởi hành khỏi tiến trình tương ứng và không thể được xem là cơ sở dữ liệu thường xuyên.

## CryptoJS

Có hai lựa chọn:

```json
"useCryptoJS": true
```

hoặc sử dụng `CryptoJS` trực tiếp trong các quy tắc.

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Tiêu chuẩn AES - CBC / ECB cho giải mã truyện tranh, không đề nghị truyền một số lượng lớn byte qua cầu ở JS, xin vui lòng sử dụng [Biến hình ảnh gốc AES](06-images-and-transforms.md#aes-images)。

## Bộ xử lý ảnh JS có tên

Đây là một thỏa thuận byte byte đặc biệt thay đổi hình ảnh, không phải một người chọn lọc thông thường JS định nghĩa một chức năng được đặt tên trong `loadJs`:

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

Chỉ có tên hàm số và tham số: `contentItems`

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

Tôi sẽ gặp anh sau khi thỏa thuận xong. [Tên JavaScript chuyển dạng ảnh](06-images-and-transforms.md#named-javascript-image-transforms)。

## Bảo mật và hạn chế tài nguyên

- Giá trị mặc định JS thực hiện khoảng 5 giây làm thêm giờ. Chạy sẽ bị chấm dứt sau thời gian trôi qua và sẽ không tiếp tục chạy trong nền.
- Số lượng bộ nhớ, chồng chất, cầu và những cuộc gọi chưa hoàn tất.
- Không có khả năng đọc hệ thống.
- Nhập khẩu của các mô-đun bên ngoài tương đối, tuyệt đối, `file:`. HTTP / HTTPS và năng động.
- Đừng dựa vào đồng hồ hẹn giờ hoặc thoát khỏi nhiệm vụ hiện thời của lời hứa trong hậu trường.

## Lỗi JS chung

### `ReferenceError: content is not defined`

Biến số chỉ hợp lệ trong các khối nơi chúng được tuyên bố:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

Thường thì:

- Không có `await css(...)`;
- Chức năng gọi không được xác định trong `loadJs`;
- Hãy xem các byte được `httpByte` người trả lại là đối tượng của `{bytes: ...}` người.

### `Unexpected token '<'`

Mã nguồn JS thường không phải là `<`, nhưng câu trả lời HTML được truyền đến `JSON.parse`. Trước hết, hãy kiểm tra xem HTTP có ở trạng thái nào, phản ứng là gì và trang có thẩm quyền/ đăng nhập hay không.
