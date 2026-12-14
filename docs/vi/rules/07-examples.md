# Ví dụ quy tắc đầy đủ

Dưới đây là một ví dụ về một cấu trúc đầy đủ, nhập khẩu JSON mẫu. `example.com` là một tên miền, và một người lựa chọn cũng là một cấu trúc trình bày phải được sửa đổi để lấy nội dung thật từ địa điểm đích.

## Ví dụ tôi: quy tắc tiểu thuyết tối thiểu

```json
{
  "id": "guide-basic-novel",
  "name": "手册示例小说",
  "author": "Ikan",
  "host": "https://www.example.com",
  "contentType": 1,
  "enabled": true,
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword&page=$page",
  "searchNextUrl": "a.next@href",
  "searchList": ".book-list .book-item",
  "searchName": ".title>a@text",
  "searchCover": ".cover@src",
  "searchAuthor": ".author@text",
  "searchDescription": ".description@text",
  "searchResult": ".title>a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/list/$page\n分类::玄幻::/sort/1/$page\n排行::热门::/top/hot/$page",
  "discoverNextUrl": "a.next@href",
  "discoverList": ".book-list .book-item",
  "discoverName": ".title>a@text",
  "discoverCover": ".cover@src",
  "discoverAuthor": ".author@text",
  "discoverDescription": ".description@text",
  "discoverResult": ".title>a@href",
  "enableMultiRoads": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": "#content@text"
}
```

Ghi chú:

- `chapterUrl` để trống, thư mục yêu cầu chi tiết trang có tại `searchResult` / `discoverResult`.
- `contentUrl` để trống, `chapterResult` yêu cầu trực tiếp trong văn bản.
- `searchNextUrl` / `discoverNextUrl`, trang kế tiếp, có liên kết thật sự từ phản ứng hiện tại.

## Ví dụ II: POST + GBK + JavaScript Novel

```json
{
  "id": "guide-gbk-js-novel",
  "name": "手册示例 GBK 小说",
  "host": "https://www.example.com",
  "contentType": "novel",
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "useCryptoJS": true,
  "loadJs": "function cleanTitle(value) { return String(value).replace(/\\s+/g, ' ').trim(); }\nfunction requestSign(value) { return CryptoJS.MD5(value).toString(); }",
  "enableSearch": true,
  "searchUrl": "@js:\n(() => {\n  const ts = String(Date.now());\n  return {\n    url: '/modules/article/search.php',\n    method: 'post',\n    headers: {\n      'Referer': host,\n      'X-Sign': requestSign(keyword + ts)\n    },\n    body: {searchkey: keyword, page: page, ts: ts},\n    requestEncoding: 'gbk',\n    responseEncoding: 'gbk'\n  };\n})()",
  "searchList": ".searchresult>p",
  "searchName": "a@text@js:cleanTitle(result)",
  "searchAuthor": ".author>a@text",
  "searchResult": ">a:nth-child(1)@href",
  "enableDiscover": false,
  "chapterList": "#chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentNextUrl": "@js:\n(() => {\n  const links = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return links ? links[1] : null;\n})()",
  "contentItems": "#content@html"
}
```

Điểm mấu chốt:

- Địa chỉ JS phân biệt `requestEncoding` từ `responseEncoding` cùng một lúc.
- Hạt `loadJs` Chức năng được tiêm khi phiên chạy bắt đầu. JSs có thể gọi trực tiếp.
- `a@text@js:cleanTitle(result)` là một chuỗi JS, quét riêng mỗi tiêu đề.
- Số `result` của `contentNextUrl` là đoạn văn mới nhất năm HTML.

## Ví dụ thứ ba: Truyện tranh chung và tiêu đề ảnh chụp

```json
{
  "id": "guide-basic-manga",
  "name": "手册示例漫画",
  "host": "https://www.example.com",
  "contentType": 0,
  "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1",
  "enableSearch": true,
  "searchUrl": "/search?keyword=$keyword&page=$page",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "searchAuthor": ".author@text",
  "searchResult": "a@href",
  "enableDiscover": true,
  "discoverUrl": "分类::全部::/manga/$page",
  "discoverList": ".manga-card",
  "discoverName": ".name@text",
  "discoverCover": "img@src@js:({url: result, headers: {Referer: host}})",
  "discoverAuthor": ".author@text",
  "discoverResult": "a@href",
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterCover": "img.chapter-cover@src@js:({url: result, headers: {Referer: host}})",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'\n  }\n})"
}
```

`searchCover`, `discoverCover`, `chapterCover` và `contentItems` sử dụng cùng một `{url, headers}` Định dạng: cover chiếm tài nguyên hoạt động đầu tiên; `contentItems` Đầu tiên lấy tất cả `data-src` và sau đó trở lại mỗi URL cho một bức tranh độc lập.

## Thí dụ thứ tư: bản địa AES - CBC Cartoon

```json
{
  "id": "guide-aes-manga",
  "name": "手册示例 AES 漫画",
  "host": "https://www.example.com",
  "contentType": "manga",
  "enableSearch": true,
  "searchUrl": "/search?q=$keyword",
  "searchList": ".manga-card",
  "searchName": ".name@text",
  "searchCover": ".cover@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})",
  "searchResult": "a@href",
  "enableDiscover": false,
  "chapterList": "#detail-list-select>li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-r-src@js:\n({\n  url: result,\n  headers: {\n    'Referer': host,\n    'User-Agent': 'Mozilla/5.0 ...'\n  },\n  transform: {\n    type: 'aes',\n    mode: 'cbc',\n    key: 'my2ecret782ecret',\n    iv: 'my2ecret782ecret',\n    keyEncoding: 'utf8',\n    ivEncoding: 'utf8',\n    padding: 'pkcs7',\n    outputMime: 'image/webp'\n  }\n})"
}
```

Bằng cách này:

- Hãy tự tải ảnh về;
- Trả lời cho việc xử lý nhị phân bắt buộc;
- Ứng dụng thực hiện ban đầu AES - CBC / PKCS7;
- JS không truyền một lượng lớn các văn bản bí mật, `CryptoJS`.
- Cùng một vật thể AES có thể được sử dụng trên trang bìa và trong cơ thể hoạt hình.

## Ví dụ thứ năm: Naming JS byte

```json
{
  "id": "guide-custom-image-manga",
  "name": "手册示例自定义图片处理",
  "host": "https://www.example.com",
  "contentType": 0,
  "loadJs": "function decodeImage(context) {\n  const bytes = new Uint8Array(context.bytes);\n  const key = context.args.xorKey;\n  for (let i = 0; i < bytes.length; i++) {\n    bytes[i] = bytes[i] ^ key;\n  }\n  return {bytes: Array.from(bytes), mimeType: 'image/webp'};\n}",
  "enableSearch": false,
  "enableDiscover": false,
  "chapterList": ".chapter-list li",
  "chapterName": "a@text",
  "chapterResult": "a@href",
  "contentItems": ".content-img@data-src@js:\n({\n  url: result,\n  headers: {Referer: host},\n  transform: {\n    type: 'js',\n    handler: 'decodeImage',\n    args: {xorKey: 23}\n  }\n})"
}
```

Đó là một phép ẩn dụ, quy tắc thực sự nên... `decodeImage` thay thế trang web với sự biến đổi byte thực sự.

Tên JS cover cũng ám chỉ trực tiếp đến cùng một người quản lý, e.g.:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: {Referer: host},
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {xorKey: 23}
  }
})
```

`decodeImage` phải được định nghĩa trong `loadJs` . Khi bộ sưu tập được khôi phục, `loadJs` sẽ được cắt lại, nhưng biến toàn cầu được tạo ra tạm thời trong giai đoạn tìm kiếm sẽ không được khôi phục, vì vậy các tham số cần thiết phải được đặt vào `args`.

## Ví dụ VI: Phát hiện thác nước chảy

Mục lục `discoverUrl`:

```javascript
@js:
({
  url: `${host}/booklist?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "玄幻", "value": "1"},
        {"option": "都市", "value": "2"}
      ]
    },
    {
      "name": "状态",
      "key": "status",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "连载", "value": "1"},
        {"option": "完结", "value": "2"}
      ]
    }
  ]
}
```

Khi được sử dụng trong JSON, dòng ngắt và hai dấu ngoặc kép cần phải được chuyển đổi đúng; phía trên có thể được dán trực tiếp trong trình soạn thảo quy tắc đa dòng ứng dụng.

## Đơn giản hoá để thứ tự viết phức tạp

1. Chỉ cần viết `host + searchUrl + searchList + searchName + searchResult`, xác nhận danh sách đã thành công.
2. Thêm trang bìa, tác giả, trạng thái và hồ sơ.
3. Viết 3 tập `chapterList + chapterName + chapterResult`.
4. Viết `contentItems` để đảm bảo sự thành công của cơ thể một trang.
5. Thêm trang cuối, POST, GBK, JS, WebView hoặc thay đổi hình ảnh.

Điều này làm cho dễ dàng hơn để đánh giá nếu yêu cầu, danh sách hoặc quy tắc trường là một vấn đề lỗi mỗi lần một biến mới được giới thiệu.
