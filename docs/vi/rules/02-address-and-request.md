# Địa chỉ và yêu cầu

Các quy tắc địa chỉ được sử dụng trong `searchUrl`, `searchNextUrl`, `recommendUrl`, `discoverNextUrl`, `chapterUrl`, `contentUrl` Nhiệm vụ của nó không chỉ là quay trở lại URLnhưng cũng để mô tả phương pháp, đầu não, cơ thể và mã lệnh.

## Các mẫu chuẩn URL

Địa chỉ đơn giản nhất là một chuỗi:

```text
/search?q=$keyword&page=$page
```

Biến mẫu đã hỗ trợ:

| Khuyên | Tương thích | Nghĩa là |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Các từ tìm kiếm |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Số trang hiện tại, bắt đầu với 1 |
| `$pageSize` | `${pageSize}` | Văn cảnh kích cỡ trang, dòng luật hiện tại thường là 20 |
| `$result` | `${result}` | Kết quả xuôi dòng, e.g., chi tiết hoặc địa chỉ chương |
| `$lastResult` | `${lastResult}` | Name |
| `$host` | `${host}`、`{{host}}` | Quy tắc `host` |
| `$baseUrl` | `${baseUrl}` | Địa chỉ trang hiện tại |

Mẫu chỉ được thay thế một lần. Nếu `keyword` là một chuỗi `$page`, nó sẽ không được thay thế như một biến số số trang.

### Tương đối URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` phân tích tên miền hiện tại.
- `../page/2.html` được phân tích tương đương với thư mục trang hiện tại.
- `//cdn...` là địa chỉ tương đối của giao thức, và các nguồn tài nguyên ảnh sẽ được thống nhất theo HTTPS; địa chỉ trang cho thấy một văn bản đầy đủ của `https://`.

## Đã cấu trúc đối tượng đã yêu cầu

** Đã yêu cầu ** nên quay trở lại đối tượng khi POST', tiêu đề hay mật mã được yêu cầu:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Thuộc tính | Kiểu | Chú giải |
| --- | --- | --- |
| `url` | Chuỗi | Nó sẽ được lấp đầy, có thể là URL. |
| `method` | Chuỗi | Mặc định `GET`, mà được chuyển sang chữ hoa. |
| `headers` | Đối tượng | Giá trị phím sẽ được chuyển đổi thành chuỗi, và tên đầu trang sẽ được xử lý theo chữ hoa/ thường. |
| `body` | Mùa xuân/Object/ List/ JSON | Các chuỗi được gửi bằng văn bản, các giá trị khác được sử dụng như JSON bảo tồn dữ liệu. |
| `requestEncoding` | Chuỗi | URL Yêu cầu mã hóa, hỗ trợ UTFAnd ... GBK Series. |
| `encoding` | Chuỗi | ** Phiên bản cũ tương thích **: `requestEncoding` bí danh, không có nghĩa là giải mã đáp. |
| `responseEncoding` | Chuỗi | Câu trả lời bắt buộc phải giải mã văn bản, ví dụ `gbk`. |
| `skip` | Bool | `true` cho thấy yêu cầu hiện tại đã được bỏ qua đáng kể. |

JavaScript chuỗi URL hoặc đối tượng không còn được thay thế bằng `$page` / `${keyword}` mẫu. Chuỗi mẫu nên được dùng trực tiếp trong JS để tính toán:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Đối tượng đã yêu cầu tĩnh JSON

Không cần JavaScript hoặc viết một chuỗi JSON trong địa chỉ trường:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

Chuỗi trong Static JSON sẽ được trả lại cho việc thay thế mẫu di sản hành pháp; JS trả lại vật thể.

## Bỏ qua yêu cầu

Những giá trị sau tạo ra một yêu cầu nhảy:

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Quy tắc rỗng `""` không có nghĩa chính xác như trả lại `null`: một trường trống thường có nghĩa là một địa chỉ mặc định bằng cách sử dụng tiến trình này; một quy tắc hữu hình `null` có nghĩa là một yêu cầu không được gửi.

## GBK yêu cầu và đáp ứng

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` cho tham số Trung Quốc URL và yêu cầu mã hóa.
- Thi thể dưới GBK sẽ được `application/x-www-form-urlencoded; charset=gbk` .
- `responseEncoding: "gbk"` dùng để phản ứng lại việc giải mã. Ứng dụng không được điền vào sẽ tham chiếu HTTP Bộ ký tự, HTML / XML khai báo ký tự, UTF - 8 hiệu lực, lần thử cuối. GBK.
- ** Phiên bản cũ `encoding: "gbk"` chỉ bản đồ mã yêu cầu**. Nếu câu trả lời cũng phải là GBK, viết `responseEncoding` rõ ràng.

<a name="webview-mode"></a>
## WebView mode

Cấp trên:

```json
"fetchMode": "webview"
```

Chế độ này dùng một phiên chạy trình duyệt thị giác để tải trang và trở lại các phiên bản HTMLThat của những gì tôi cần. JavaScript vẽ, đăng nhập Cookie hoặc Site kiểm tra trang GET.

Đóng dấu:

- Chỉ có GET người được hỗ trợ.
- Không thể kết nối tới %s: %s
- Không lén trở lại HTTP khi WebView không thể biểu diễn POST bởi vì nó sẽ mất đi phiên chạy duyệt có hiệu lực.
- Không viết `@webview:`. Trình đánh giá địa chỉ hiện tại rõ ràng bác bỏ các tiền tố của `@webview:`, `@web:` . `@http:` và `@hetu:` .

## Phiên chạy cookie & đăng nhập

- HTTP trả lời `Set-Cookie` sẽ tham gia phiên họp luật.
- Cookie được tách ra bởi luật lệ, tên miền, đường dẫn và an toàn và không gửi tên miền không liên quan.
- WebView phiên chạy giữ trạng thái cookie trình duyệt và trạng thái xác thực.
- Tổ chức `http.*` ở JS cũng thông qua cùng cấp độ yêu cầu được kiểm soát và không phải là một mạng lưới bị động hoạt động độc lập.

<a name="javascript-requests"></a>
## Yêu cầu JS Central

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` trả lại đoạn trả lời.
- `http.request(options)` trả lại `{status, url, headers, body, bytes}`.
- `httpByte(url, headers)` chuỗi trả về. Nguyên tắc chuẩn không dùng nó để xử lý ảnh. Giải mã ảnh nên dùng [Biến hình ảnh cấu trúc](06-images-and-transforms.md)。

## Lỗi chung

- `url` Unquot: `var url = https://...` không hợp pháp và nên viết `var url = "https://..."`.
- Hãy thiết lập liên kết Markdown a URL: `[https://a.com](https://a.com)` không hợp lệ `host`; chỉ `https://a.com` phải được giữ lại.
- Trong JS `$keyword`: JS biến `keyword`, `$keyword` chỉ là một mẫu địa chỉ bình thường.
- Mã địa chỉ. `@js:` Nguồn URL: Điều này thường cho thấy rằng trường này không nhập vào tiến trình đánh giá địa chỉ hoặc người chọn trang được viết sai đến trường địa chỉ.
