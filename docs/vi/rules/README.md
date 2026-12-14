# Sổ tay quy tắc

[Trang chủ](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

Quy tắc là một đối tượng JSON. nó không lưu nội dung, nhưng thay vào đó lưu phương pháp lấy nội dung: địa chỉ, chế độ yêu cầu, danh sách nút, chọn trường, phá vỡ trang JavaScript.

## Bốn giai đoạn từ trang này sang nội dung

| Pha | Địa chỉ | Danh sách trường | Kết xuất khoá |
| --- | --- | --- | --- |
| Tìm kiếm | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Tìm thấy | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Lời khuyên ngắn gọn. | `recommendUrl` | `recommendFeed.list` hoặc `discoverList` | Sản xuất, kịch tính và các nguồn phân phối |
| Nội dung | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Văn bản | `contentUrl` | Không có trường danh sách riêng | `contentItems` |

Kết quả của giai đoạn trước sẽ đầu vào giai đoạn sau:

- Tìm kiếm/dicovery `*Result` thường là các chi tiết của công việc là địa chỉ. `itemOpenMode: "directContent"`, hoặc một địa chỉ trực tiếp hoặc liên kết truyền thông.
- Giai đoạn thư mục có thể được dùng cho địa chỉ này trong `chapterUrl`; để trống `chapterUrl` yêu cầu trực tiếp.
- `chapterResult` là kết quả của một chương được phân tích bởi mỗi nút và có thể là một địa chỉ, ID hoặc một chuỗi có cấu trúc để sử dụng bởi `contentUrl`.
- `chapterPayload` Dữ liệu gốc đã trả lời thư mục có thể chiết xuất từ nút hiện thời.
- Nếu `chapterPayload` hợp lệ, TaleMix bỏ qua yêu cầu nội dung và phân tích bằng `contentItems`. Nếu không, ứng dụng gửi yêu cầu đến `contentUrl`, hoặc dùng trực tiếp `chapterResult` khi trường đó trống.

## Biểu thức quy tắc ba dạng

### 1. Nguyên tắc địa chỉ

trả lại URL, hoặc bỏ qua hoặc bỏ qua yêu cầu bằng những từ `searchUrl`, `chapterUrl`, `contentUrl`.

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Để biết thêm chi tiết. [Name](02-address-and-request.md)。

### Name

Trở lại các yếu tố hoặc danh sách JSON nodes trong danh sách các trường như `searchList` . `discoverList` . `chapterList` .

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Những quy tắc lấy giá trị

Các văn bản, thuộc tính, HTML . URL .. danh sách hoặc cấu trúc đối tượng trong các từ `searchName` .. `chapterResult` . `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

Để biết thêm chi tiết. [Chọn & giá trị](03-selectors-and-values.md)。

## Người Chọn lựa là tương đối với người thực hiện nó.

- `searchList` / `discoverList` / `chapterList` đã đáp ứng việc thực thi nói chung.
- `searchName`, `searchAuthor` 0, `searchResult`, v.v..., đang thực hiện `searchList` nguyên tố.
- `discover*` trường đã bị xử tử so với yếu tố `discoverList` hiện nay.
- `chapterName` . `chapterResult` . `chapterPayload` . `chapterLock` . trái với cuộc hành hình các nguyên tố `chapterList` hiện nay; `chapterResult` và `chapterPayload` .
- `contentItems` trả lời cho việc thực hiện liên quan đến văn bản; ở đó có `chapterPayload`, trong mối quan hệ với kết quả.
- Hãy chọn giá trị của `@js:` trong chuỗi lựa chọn phía sau của người chọn sẽ được thực hiện riêng lẻ cho mỗi giá trị được trả lại ở giai đoạn trước.

## Học lộ trình

- Chỉ cần bắt đầu viết các quy tắc:[Từ điển Tìm kiếm](01-fields.md) → [Chọn](03-selectors-and-values.md) → [Gương mẫu đầy đủ](07-examples.md)。
- Bài hát, harcast, hoặc sách ghi âm:[Tài nguyên phát nhạc](01-fields.md#audio-playback)。
- Video ngắn, xem thử hoặc chơi đầy đủ:[Lời khuyên ngắn gọn thôi.](11-short-drama-recommendations.md)。
- POST, thủ trưởng hoặc GBK yêu cầu:[Địa chỉ và yêu cầu](02-address-and-request.md)。
- Tính toán, giải mã hoặc API lắp ráp được yêu cầu:[Nguyên tắc JavaScript](04-javascript.md)。
- Đoạn tìm kiếm/ hộp thoại / thân có trang sau:[Phiên chạy ngắt trang](05-pagination-and-session.md)。
- Hình ảnh hài cần phải được tham chiếu hoặc AES giải mã:[Hình ảnh và biến hình](06-images-and-transforms.md)。
- Có nhiều giường vẽ hoặc những bức vẽ khác nhau trên cùng một trang giấy:[Bức tranh và các đường vẽ truyện tranh](06-images-and-transforms.md#manga-image-lines)。
- Danh sách _liên lạc[Lỗi thường xuyên và tìm kiếm](08-troubleshooting.md)。

## Khuyên bảo và hòa hợp

Tài liệu này dùng hai nhãn:

- ** Đề nghị**: tính rõ ràng của động cơ quy tắc đánh máy hiện thời, e.g., đối tượng cấu trúc, đối tượng có cấu trúc.
- ** Phiên bản cũ tương thích **: Chữ được giữ lại cho việc nhập khẩu của quy tắc cũ ESO/Ikan, ví dụ. `@headers{...}` hậu phương ảnh, `searchKey`, `searchPage`.. Quy tắc mới có thể được dùng, nhưng không nên tiếp tục mở rộng các giao thức dây này.


## Yêu cầu nhập và truy cập

Nguồn để đăng nhập: Đọc [Cấu hình xác thực điều chỉnh](09-authentication.md)Nguyên tắc mới sử dụng `auth`; trang web xác thực có thể sử dụng `webview` + `cookieMode: "all"` để tuyên bố các thao tác nào yêu cầu đăng nhập bởi `requiredFor`. Bằng chứng thực tế là để giữ cho nó độc lập về phía khách hàng, chương `chapterLock` duy trì cú pháp gốc.


Xem cấu hình miền sao lưu [backupHosts: đồng bộ hoá và hạn chế xác thực](10-backup-hosts.md)。
