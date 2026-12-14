# Bộ chọn và giá trị

Các quy tắc khai thác hỗ trợ CSS, XPath, JSONPathBình thường thôi. JavaScript, mẫu, kết quả hợp nhất và thoát thay thế. `split("||")` mã nguồn JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` có thể bị bỏ qua. Khi các quy tắc không bắt đầu với `//`, `$.` hoặc các tiền tố rõ ràng khác, phương pháp trị liệu mặc định là CSS.

### Chiếm lĩnh cánh đồng

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfix | Kết quả |
| --- | --- |
| `@text` | Văn bản nút, mặc định |
| `@html` | Chuyển đổi nút HTML để có thể đọc văn bản loại bỏ văn lệnh và nhiễu thẻ tinh khiết |
| `@outerHtml` | Gốc HTML |
| `@href`、`@src`、`@data-src` | Thuộc tính tương ứng |
| `@abs:href` | ** cú pháp song song**: độ phân giải hiện tại là `href` thuộc tính, đúng URL được chuẩn hóa bởi tiến trình địa chỉ/ mã nguồn tiếp theo |

### Đọc văn bản trực tiếp

Khi phân biệt đoạn văn của chính nút và văn bản của thế hệ tương lai, sử dụng `@css:` hữu hình:

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` trả lại văn bản trực tiếp của chính các nguyên tố, mà không chứa các văn bản phụ.
- `@textNodes` trả lại các nút văn bản trực tiếp của nguyên tố; kết quả của nhiều yếu tố tương ứng được trộn lẫn theo các quy tắc thông thường của danh sách.

### CSS kết quả truy vấn đặt chiến dịch

Kết quả được đặt ra sau CSS người chọn xong và trước khi độc giả đọc:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Hãy chọn kết quả cho một số riêng lẻ, và số âm được đếm ở cuối.
- `start:end` là một phạm vi hai chiều có thể được thêm vào `step`.
- `!` Excudes xác định chỉ mục hoặc phạm vi.
- `[-1:0]` Yêu cầu lại kết quả.
- Chiến dịch đã được thực hiện cho kết quả truy vấn đầy đủ và do đó không thể được viết là `@css:.group@[1]>a`.

CSS có thể được sử dụng cho những người được chọn tương đối:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Khi các trường được thực hiện tương đương với danh sách hiện tại, sự lựa chọn bắt đầu với `>` có nghĩa là chỉ các tiểu luận trực tiếp của nút hiện tại được khớp, có nghĩa là tương đương với `:scope > ...` trong miền của nút hiện tại:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` yêu cầu bất kỳ con cháu tương lai ở bất kỳ chiều sâu nào trong danh sách `a`.
- `>a@text` Chỉ tìm kiếm các tiểu thuyết trực tiếp của nút `a`  vội vàng
- Từ `>` Ikan có thể mở rộng CSS; giữa những người chọn `>` vẫn bình thường. CSS con trực tiếp.

### Danh sách hiện thời tự nó lấy giá trị

Các cụm từ `searchName`, `discoverName` . `chapterName` được thực hiện tương đương với các nút hiện nay.
Việc ghi phụ thuộc vào việc người chọn danh sách đã chọn yếu tố đích hay chưa.

Khi danh sách được đóng gói bên ngoài, các yếu tố bên trong sẽ được tiếp tục:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

Danh sách nút đã là mục tiêu `<a>`, trực tiếp đọc nút hiện tại:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Tương thích với máy hiện thời `@text`、`@html`、`@outerHtml`、`@href` Chờ dẫn đầu. `@` Nó viết bằng tiếng Anh.
Nhưng luật lệ mới được sử dụng một cách đồng nhất mà không cần một đầu mối. `@` Nó... `text`、`html`、`outerHtml`、`href`。
Đầu mối `@` được dùng chủ yếu cho các hậu tố giá trị trong thiết bị chọn lọc hoàn toàn, ví dụ `a@text`.

### Giả thuyết có cấu trúc

Động cơ quy tắc hỗ trợ giả thuyết cấu trúc phổ biến nhất trong trình duyệt:

- Địa điểm của trẻ em: `:first-child` . `:last-child` . `:only-child` . `:nth-child(...)` . `:nth-last-child(...)`
- Cùng kiểu: `:first-of-type`, `:last-of-type` . `:only-of-type` . `:nth-of-type(...)` . `:nth-last-of-type(...)`
- Đơn giản loại ra: `:not(...)`

`nth-*` hỗ trợ số nguyên, `odd` . `even` và tiêu chuẩn `An+B` công thức:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Vị trí của nguyên tố Node, phá vỡ dòng và văn bản tinh khiết trong HTML sẽ không đưa lên số sê-ri; `*-of-type`
Chỉ đếm giữa cùng một yếu tố nhãn cùng một thời điểm cha mẹ.

Hiện tại trình duyệt CSS4 chưa hoàn tất. `:has(...)` . `:is(...)` . `:where(...)` .
Các yếu tố đạo đức giả như `:hover`, `:active` . `:checked` và `::before` không sẵn sàng cho việc sử dụng trong các nhà hoạch định luật.
Những trường hợp này nên được thay thế bằng một bộ chọn tên và thuộc tính ổn định, sử dụng JavaScript nếu không thể diễn đạt chúng.

### Phiên bản cũ CSS

Lưu vào tập tin nhập khẩu

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

Quy tắc mới là ưu tiên cho người chọn tiêu chuẩn CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` có thể bị bỏ qua, và tự động được nhận diện vào đầu năm `//`.

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

Động cơ hiện tại tạo ra một tập con của XPath yêu cầu để giải quyết quy tắc, mà không phải là một động cơ W3C XPath hoàn toàn. hỗ trợ rõ ràng:

- `/` sub-axis, `//` hậu duệ trục, và `/html/body/...` đường dẫn tuyệt đối;
- `[2]` và đằng sau nhóm `(//div)[2]`;
- Thuộc tính như `[@id="content"]`, `[@data-type="book"]`;
- Thuộc tính bao gồm `contains(@class, "item")`;
- Văn bản chứa `contains(normalize-space(.), "下一章")`;
- `and`, `or` tổ hợp trong thuật ngữ;
- `/text()` nhận văn bản, `/@href` sở hữu các thuộc tính, `/html()` người đổi thành văn bản có thể đọc được, `/only()` sử dụng khả năng tương thích với việc đọc nút bên trong.

Đừng đoán rằng bất kỳ trục XPath, chức năng hoặc phức tạp cũng có thể làm việc. nếu bạn đi trên phạm vi trên, sử dụng CSS hoặc `@js:` thay vào đó, và xác minh nó với một thực sự đáp ứng.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` có thể bị bỏ qua, tiền tố không nhạy cảm.

Lấy lại giá trị cho mỗi đối tượng JSON trong danh sách:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Giá trị thường

** Phiên bản cũ tương thích**: một trận đấu thường xuyên có thể lấy từ văn bản hiện thời bắt đầu với `:` :

```text
:第\d+章
```

Dương tính phức tạp đề nghị thay thế các quy tắc hoặc JSs, mà dễ đọc hơn.

## Kết quả tổng hợp `&&`

`&&` sẽ thực hiện tất cả các chi nhánh và củng cố kết quả:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Có hai loại cấu trúc thẻ khác nhau áp dụng cho cùng một trang. nó không phải là một "giao tiếp" của CSS, mà là sự kết hợp của các kết quả của các quy tắc.

## Trình chọn & màu: `%%`

`%%` sẽ nhận một kết quả theo thứ tự của các chi nhánh cho đến khi tất cả các chi nhánh bị cạn kiệt:

```text
.primary%%.secondary
```

Nếu cả hai đều trả lại `[A1, A2]` và `[B1, B2, B3]` người, kết quả là:
`[A1, B1, A2, B2, B3]`, nó được sử dụng để bảo tồn cú pháp của Legado, không tương đương với `&&`.

## Trở lại `||`

`||` sẽ thực hiện từ trái sang phải và trở lại kết quả không rỗng đầu tiên:

```text
.primary-title@text||h1@text||title@text
```

Không xung đột với JS `||`:

```javascript
@js:result.name || "未知名称"
```

Bộ biên dịch sẽ xác định sự phân cách trong dấu ngoặc kép, dấu ngoặc, đối tượng, chuỗi và các nội bộ đều đặn và sẽ không phân chia mù quáng.

## Xích JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Thứ tự thực hiện:

1. `.bookname>a@href` trả lại danh sách URL đầu tiên.
2. `@js:` lượt xử tử riêng cho URL người trong danh sách.
3. Mỗi JS `result` là chuỗi URL hiện tại.
4. Giá trị trả về của mỗi JS được nhập vào danh sách cuối cùng.

Nếu bạn muốn JS xử lý toàn bộ danh sách cùng một lúc, bắt đầu với `@js:`, hãy gọi các lựa chọn trong JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Bạn cũng có thể tiếp tục cung cấp cho JS giá trị trở lại cho một nhà phân tích tiếp theo.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

Thứ tự thực hiện là: JS thực hiện trước và trả lại chuỗi JSON, sau đó `@json:$..url`
Hãy lấy tất cả địa chỉ ảnh từ giá trị trả về này. JavaScript Lớp trên cùng; được viết bằng dây,
`@json:` bên trong thường xuyên, đối tượng hoặc chức năng sẽ không được sử dụng như một phân cách sân khấu.

## Chuỗi Biểu mẫu `{{...}}`

```text
作者：{{.author@text}}
```

Nhiều giá trị danh sách được nhóm lại theo chỉ mục:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Nếu chiều dài của hai danh sách khác nhau, kết quả là một danh sách ngắn hơn.

## Thay thế `##`

Định dạng:

```text
规则##正则##替换文本##是否只替换第一个
```

Ví dụ:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Không ghi một đoạn thay thế để xoá.
- Đoạn cuối `true` cho thấy sự thay thế của những người đầu tiên; `false` hoặc loại bỏ tất cả những người thay thế.
- Thay thế văn bản để hỗ trợ `$1` và `${1}` nhóm thu thập.
- `##` sẽ được phân tích như một ngữ pháp hàng đầu, và đề nghị thay thế nó với JS tại một thời điểm rất phức tạp.

Khi viết JSON, cắt âm trong quy tắc thường xuyên đi qua JSON chuyển đổi. Ví dụ, lọc
`.txtnav@html` trong `dingdianzww.org`:

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON được giải mã, tích cực thực sự là `dingdianzww\.org` . `@` là sự phân cách quy tắc củaIkan, viết trực tiếp
`@` là đủ; không viết `\@`, mà không phải là cải đạo hợp pháp JSON.

## Khác biệt giữa danh sách và chuỗi

- sân danh sách.
- Giá trị trường phục hồi nhiều chuỗi.
- Khi một cuộc gọi nội bộ yêu cầu một chuỗi đơn, giá trị đa dạng được kết nối trong hai không gian.
- Đừng dựa vào JS để tự động biến đối tượng yếu tố đến JSON. HTML nút vượt qua biên giới JS được thể hiện trong một chuỗi HTML.
