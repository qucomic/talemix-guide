# Hình ảnh và biến đổi

`discoverCover`, `searchCover` 0, `chapterCover` và truyện tranh `contentItems` sử dụng cùng một tập hợp các giao thức ảnh chụp. Họ có thể trở lại với các hình ảnh bình thường URL hoặc để cấu trúc tài nguyên hình. Các tài nguyên có cấu trúc sẽ được hiển thị riêng biệt bởi "địa chỉ ảnh", "Người đứng đầu của hình ảnh" và "Ates sau khi tải về".

## Số trường và kết quả được áp dụng

| Trường | Sử dụng kết quả |
| --- | --- |
| `discoverCover` | Tài nguyên ảnh hữu hiệu đầu tiên để phát hiện một công việc tại thời điểm này |
| `searchCover` | Tài nguyên ảnh chụp hợp lệ đầu tiên của việc tìm kiếm các công việc hiện thời |
| `chapterCover` | Tài nguyên hình ảnh hợp lệ đầu tiên cho chương hiện thời |
| Truyện tranh `contentItems` | Tất cả các tài nguyên ảnh, trở lại theo thứ tự theo quy định |

Tất cả bốn lĩnh vực hỗ trợ năm hình thức sau:

1. Chuỗi URL thường;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Quy tắc xích (v. d., `img@src@js:...`) sẽ được thực hiện riêng lẻ cho mỗi kết quả được chọn. JavaScript ♪ Vì vậy, một trong số họ `result` Nó là độc nhất. URL.

## bìa trái/ phải

Thêm sự hỗ trợ của khách hàng sẽ cho phép một trở lại với `discoverCover`, `searchCover` . `chapterCover`
`{"compose": [左图, 右图]}` vật thể. mỗi vật thể nhận được URL
Bao gồm độc lập `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null`họ hàng. URL Chia ra
Phân tích với địa chỉ trả lời hiện thời. Bảng thông thường vẫn dùng ngữ nghĩa gốc của giá trị, và danh sách các truyện tranh không thay đổi.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

Tổng hợp địa phương của khách là trong suốt PNG, với trái sang phải bằng và bằng hiển thị trong không gian đầy đủ. Trung tâm khi tải một bên thất bại
Hiển thị một cái khác, cả hai đều thất bại với biểu đồ cắn gốc. Bộ sưu tập và lịch sử lưu mô tả tài nguyên đầy đủ của cả hai.
Ảnh được dùng riêng cho bộ nhớ tạm đã có; tiến trình tải về hỗ trợ nắp ngoại tuyến được lưu để tổng hợp PNG. Các giao thức cần bao gồm
Một trình khách mới được bao gồm nhóm không hỗ trợ bởi phiên bản cũ.

## Tiến trình

1. Các trường hình vẽ lấy hình từ nút làm việc hiện tại, các nút chương hoặc văn bản trả lời URL.
2. Canh lề trang đáp ứng URL tương ứng với trường hiện tại.
3. Áp dụng `headers` để tải các byte gốc bằng một đối tượng hình ảnh.
4. Việc tải về được xử lý rõ ràng bởi **binary** và không mã hóa cho UTF -8/ GBK văn bản.
5. Lực lượng `transform`: Không được điều trị, căn cứ bản bản địa64, thổ dân AES hoặc đặt tên là JS.
6. Giải mã và hiển thị người quản lý byte như một bức ảnh.

Thứ tự này quan trọng. Hệ thống byte mã hóa là nhị phân ngẫu nhiên. Nếu bạn giải mã GBK hoặc UTF-8 trước AES, sẽ có `Bad GBK encoding 0x...` hoặc dữ liệu bị hư hại.

## Bộ nhớ tạm kết quả tiến trình

Phản ứng gốc cần được tải về và xử lý kiểu Base64, AES hoặc được đặt tên là JS được thực hiện khi một hình ảnh với `transform` được hiển thị lần đầu tiên. Mẫu cuối cùng của một ảnh thành công đi vào bộ nhớ tạm dùng chung và bộ nhớ tạm dùng chung, để các trang tìm kiếm, trang tìm kiếm chi tiết, trang bìa và sách đọc truyện tranh có thể được dùng lại, mà không cần tải lại mã như kết quả của việc chuyển đổi trang.

Phím nhớ tạm chứa mã nhận diện, quy tắc thay đổi thời gian, `loadJs` nội dung, và tài nguyên ảnh chụp đầy đủ ( URL, đầu trang, biến đổi và arg). Thay đổi thành quy tắc hay tiến trình sẽ tự động dùng các phím bộ nhớ tạm mới. Kết quả của việc xử lý bị lỗi sẽ không được lưu lại cùng lúc, và cách nhắp vào các tài nguyên thử lại sẽ được sửa đổi. Bộ nhớ tạm kiểu « Hình vuông sạch sẽ » và "Cches" sẽ xoá bộ nhớ tạm cuối cùng.

## Chuẩn

```json
"contentItems": ".content-img@src"
```

CSS Kết quả cuối cùng của `contentItems` là một danh sách hình ảnh khi bạn trả lại hơn `src`.

Vỏ bọc cũng giống như vậy:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Đầu đề yêu cầu độc lập ảnh chụp

** Đề nghị: đối tượng cấu trúc**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

Xích JS riêng ra hành quyết `src`, vào lúc đó `result` là URL người.

Định dạng đối tượng:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Phiên bản cũ tương thích: `@headers` chuỗi hậu tố**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

Quy tắc mới không đề nghị thống nhất chuỗi một lần nữa, vì đối tượng dễ dàng hơn để xác nhận và mở rộng.

Đối tượng tương tự có thể được dùng trực tiếp trên trang bìa. Ví dụ, việc tìm kiếm trang bìa đòi hỏi một bộ duyệt độc lập:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Giải mã cơ sở bản 64 của bản địa (nên dùng)

Nếu người trả lời đã trở lại từ địa chỉ ảnh chụp không phải là ảnh nhị phân nhưng không phải
`data:image/...;base64,` Đầu đề cơ bản64, sử dụng gốc `base64`
Nó giải mã trực tiếp ở cấp Dart, không bắt đầu QJS và không đưa toàn bộ hình ảnh qua cầu JS:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

Văn bản của bức tranh hoạt hình cũng được viết theo cách tương tự:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` sẽ bỏ qua các ký tự trống trong đoạn trả lời và chấp nhận toàn bộ dữ liệu cơ sở 64
URL . `outputMime` có thể bị bỏ qua, tại thời điểm đó ứng dụng sẽ đặt ưu tiên cho MIME của dữ liệu URL, sau đó theo sau là một định dạng nhận dạng ảnh đã giải mã byte.

Đừng viết `decodeBase64Image` tên cho tài nguyên này một lần nữa. Tên JS thích hợp cho một thuật toán byte riêng, mà chỉ đơn giản là giải mã cơ bản64 với nó sẽ tạo ra các chi phí tuần hoàn và bộ nhớ rõ ràng.

<a name="aes-images"></a>
## Nguyên gốc AES Decrypt (giao thức)

Tiêu chuẩn AES - CBC / ECB không yêu cầu CryptoJS và `httpByte` .

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### Số tham số AES

| Tham số | Cho phép các giá trị | Chú giải |
| --- | --- | --- |
| `type` | `aes` | sẽ điền vào |
| `mode` | `cbc` / `ecb` | Mặc định `cbc` |
| `key` | Chuỗi | Để được lấp đầy, giải mã phải là 16, 24 hoặc 32 byte |
| `iv` | Chuỗi | CBC phải được điền và giải mã thành 16 byte; ECB có thể bị bỏ qua |
| `keyEncoding` | `utf8` / `hex` / `base64` | Mặc định `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Mặc định Theo `keyEncoding` |
| `padding` | `pkcs7` / `none` | Mặc định `pkcs7` |
| `outputMime` | Chuỗi MIME | Đề nghị viết rõ ràng `image/webp`, `image/jpeg` hay `image/png` |

Ghi chú:

- Chiều dài văn bản phải là một đa dạng của AES khối kích thước (16 byte).
- `pkcs7` chứng nhận và xoá bỏ sự kết thúc của việc thả; các lỗi giữ/v thường được hiển thị khi việc thả xác không hợp lệ hoặc không được phân loại và không phải là một hình ảnh.
- Đừng xoay chuỗi bí mật trước, và đừng để JS trả lời đoạn văn.

### Toàn bộ danh sách hình ảnh thế hệ JS

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Tên JavaScript chuyển dạng ảnh

Chỉ khi người bản xứ AES không thể sử dụng để diễn đạt các thuật toán trang web như byte, phiên bản lát, XOR hay nhiều giai đoạn.

### Định nghĩa một chức năng tên trong `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### Hàm tham chiếu từ trường 2.

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` phải là một hợp lệ JavaScript Bộ nhận diện và chức năng cần tìm trên `globalThis`Không thể ghi lại toàn bộ mã nguồn JS `handler`.

Cùng một đối tượng `transform` có thể được trả lại bởi `discoverCover`, `searchCover` hoặc `chapterCover`, mà không cần một cú pháp khác.

### Số tham số `context`

| Trường | Nội dung |
| --- | --- |
| `context.url` | Hình hiện tại là URL |
| `context.bytes` | Áp dụng byte gốc đã tải về |
| `context.response.status` | Mã Trạng thái HTTP |
| `context.response.url` | Đáp ứng cuối cùng URL |
| `context.response.headers` | Đối tượng đầu thư trả lời |
| `context.response.mimeType` | Đáp ứng MIME, có lẽ `null` hoặc không chính xác |
| `context.args` | JSON cuộc tranh luận năm `transform.args` |

Hàm trả về:

- `Array<number>`, mỗi số phải là 0.255;
- `Uint8Array`；
- Data URL, e.g. `data:image/webp;base64,...`;
- `{bytes, mimeType}` hoặc `{data, mimeType}`.

** Đề nghị trở lại `{bytes: Array.from(bytes), mimeType: "image/webp"}` .**

Bộ xử lý ảnh tên không cần gọi `httpByte`. Mạng yêu cầu, yêu cầu đầu trang, chuyển đổi nhị phân, không thể thử lại và bộ nhớ tạm được xử lý bởi ứng dụng.

### Phiên chạy và hợp đồng tính bền

- `handler` phải được xác định theo điều luật `loadJs`, không chỉ trong một cuộc tìm kiếm hoặc khám phá tạm thời JS.
- Cấu hình động lực cần thiết để xử lý phải được viết vào `transform.args`, thay vì phụ thuộc vào các biến toàn cầu được viết tạm thời ở giai đoạn tìm kiếm và khám phá.
- Tên JS dùng phiên chạy riêng, không lặp lại việc phát hiện, tìm kiếm, chi tiết hoặc giải quyết văn bản; công cụ chuyển đổi trang không cho phép một phiên chạy hình ảnh hoạt động trước đó.
- Bộ sưu tập đã hoàn tất URL, người đứng đầu và biến đổi; bộ sưu tập cũ chỉ có thể đọc được khi URL.
- Xây dựng lại phiên chạy để đảm bảo rằng chỉ có người quản lý `loadJs` và `transform.args` bền vững hiện có, và tình trạng tạm thời toàn cầu của quá trình trước đây không được đảm bảo.

## Lỗi ô chữ

### Chính tả chuỗi "Second JS" trong `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

nên đọc `{url, transform}` vật thể.

### Giá trị trở về trong hiểu sai `httpByte`

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Điều này có nghĩa là mã hóa nhị phân đã được giải mã sai như là văn bản. `transform` Đáp ứng nhị phân là bắt buộc, vậy xin hãy xác nhận:

- `contentType` là `0` / `manga`;
- `contentItems` thực sự trả lại `{url, transform}` thay vì kết quả của chuỗi của đối tượng;
- Áp dụng lại hoặc được khởi chạy lại, dùng mã mới chứa yêu cầu nhị phân.

## Gỡ lỗi thứ tự khuyến cáo cho AES

1. Lưu một tập tin bí mật gốc được phục hồi bởi máy phục vụ trước.
2. Giải mã với cùng một phím/v/mode/ping trong công cụ màn hình nền để xác nhận rằng nó có thể hợp lệ hoá PNG / JPEG / WebP.
3. `utf8`, `hex` hoặc `base64` theo biểu thức chính xác.
4. Kiểm tra xem yêu cầu ảnh có cần bộ đếm ngược/ Người dùng-Agent/Cookie không.
5. Cuối cùng kiểm tra `outputMime`. MIME lỗi không thường thay đổi byte giải mã, nhưng ảnh hưởng đến giải mã và bộ nhớ tạm.

<a name="manga-image-lines"></a>
## Bức tranh và các đường vẽ truyện tranh

Mỗi truyện tranh `contentItems` vẫn tương ứng với một trang.
`line` và cung cấp các dòng khác trong `lines` . Không có hình ảnh mặc định tuyên bố `line` được dùng
`default`. Bức ảnh bình thường URL và các vật thể tài nguyên duy nhất tiếp tục có giá trị.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

Các tài nguyên sao lưu được phân tích riêng cho URL. Mặc định `headers` hoặc `transform` sẽ theo cấu hình tương ứng của bản đồ mặc định.
`"headers": {}` xin hãy dọn sạch đầu óc của yêu cầu kế tiếp, `"transform": null` làm sạch hình ảnh của di sản.
Cùng một trang sử dụng một dòng ID. mặt di động cung cấp "nhiều hơn" ở góc trên bên phải của trang đọc.

Nếu đường thẳng tương ứng với các bức vẽ khác nhau, bạn có thể cấu hình `mangaQualityLines` ở đầu các quy tắc:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

Bảng điều khiển sử dụng giá trị `line` của tài nguyên, theo thứ tự ưu tiên mỗi trang yêu cầu. Tài nguyên cho khe đã chọn còn thiếu hay
Khi tất cả thất bại, trang trở lại ảnh mặc định. Chỉ cần cấu hình `lines` để cung cấp gương cho cùng một hình ảnh.
Tải xuống ngoại tuyến dùng tài nguyên mặc định cho mỗi trang.
