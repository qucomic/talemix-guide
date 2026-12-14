# Phân trang và phiên

Các quy tắc có bốn trang khác nhau: một đoạn tìm kiếm, một bản phát hiện, một bảng mục lục và một đoạn ngắt trang cho phần chính của cùng chương. Chúng không chính xác cùng một kiểu kết nhập, kích hoạt và dừng điều kiện.

## Tìm kiếm trang

### Chế độ I: `searchUrl` Lấy `$page` của riêng bạn

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Nếu `searchUrl` chứa `$page` hoặc `searchPage`, động cơ sẽ đánh giá `searchUrl` khi người dùng yêu cầu trang kế tiếp.

### Chế độ 2: Lấy trang kế từ câu trả lời hiện thời

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Đáp ứng trang hiện tại khi nó trông giống như CSS / XPath / JSONPath Điều luật JS. Liên kết là `baseUrl` như trang tìm kiếm hiện thời:

```html
<a class="next" href="page-2.html">下一页</a>
```

Trang hiện tại là `https://example.com/search/index.html` và trang kế tiếp là `https://example.com/search/page-2.html`.

Nếu bộ Chọn trả lại nhiều giá trị, động cơ sẽ chỉ sử dụng giá trị không rỗng thứ nhất URL. Trình Chọn nên gõ chính xác trang kế tiếp và không nhấn liên kết như trang trước cùng một lúc.

Trang `@js:` của `searchNextUrl`, thuộc về luật khai thác trang kế tiếp, trang URL và không thể trả lại đối tượng đã yêu cầu.

### Chế độ ba: `searchNextUrl` là mẫu

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Nếu không giống người chọn, hãy làm theo mẫu địa chỉ.

## Phát hiện trang ngắt

Ngắt trang được tìm thấy giống như trang tìm kiếm:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` trống rỗng và hiện nay loại URL Ham `$page` / `searchPage` / `{{page}}`, đánh giá lại sự phân loại nơi trang URL  vội vàng
- `discoverNextUrl` được chiết xuất từ phản ứng hiện tại được tìm thấy khi lựa chọn.
- Yêu cầu trang đầu tiên có cấu trúc có thể là POST, và trang kế tiếp vẫn có thể được chuyển sang GET với liên kết từ trang đó.
- Chuỗi `@js:` của `discoverNextUrl` nên trả lại dây URL và không trả lại vật thể đã yêu cầu.

## Tìm thấy `@js:` lớp

`discoverUrl` Khi bắt đầu với `@js:`Trước tiên, bạn sẽ thực hiện JS, sau đó chuyển đổi giá trị trở lại thành một danh sách phân loại, và sau đó giải quyết nó bằng lgacy `::`:

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Cho phép trở lại:

- Một chuỗi đơn;
- (a) Một danh sách gồm các chuỗi/ phụ tùng;
- (a) Vật thể được cấu trúc của yêu cầu (giá trị yêu cầu sẽ được lưu dạng);
- `null` cho thấy không có phân loại.

Hành động cũ sai là để chia mã nguồn cho `::` trước khi thực hiện JS. Các classifier hiện nay kiểm tra `@@DiscoverRule:`, sau đó bắt đầu với `@js:`, và cuối cùng rời khỏi chuỗi di sản.

## Ấn bản mới đã tìm thấy thác nước, `@@DiscoverRule:` .

Tạo địa chỉ tổ hợp với bộ lọc đa dòng:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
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
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

Có thể dùng biểu thức địa chỉ thác nước:

- `host`: Tên miền quy định;
- `rules`: `{name,key,option,value}` hiện đang được chọn cho mỗi dòng;
- `values.筛选键`: Nhấn `key` để đọc giá trị được chọn hiện tại của dòng, ví dụ
  `values.area`、`values.year`；
- `params`: liệt kê các tham số như `key=value`.

Bạn cũng có thể trả lại một chuỗi URL hoặc một người với yêu cầu của `url` / `headers` . Cấu hình thác nước JSON là `rules` , cũng tương thích với bí danh `list` .

Biểu thức hiện thời có thể sử dụng trực tiếp một số trang hoạt động. Ứng dụng sẽ giữ biểu thức ngắt trang khi thực sự gửi yêu cầu
Dựa trên trang hiện tại, trang GET URL và POST có thể tự động lật ngược:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

Có hỗ trợ việc phá vỡ trang sau:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Các thuật toán giới hạn cũng hỗ trợ số nguyên, dấu ngoặc và `+ - * / %` và không áp dụng JavaScript tùy ý.

Ví dụ, giao diện POST JSON bắt đầu từ 0 và sử dụng bù đắp:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` khi bỏ trống, ứng dụng hiện thời sẽ được sử dụng miễn là yêu cầu kết hợp chứa một trang ngắt biểu thức
Nhóm và lọc nhóm tạo một yêu cầu đầy đủ cho trang kế tiếp. Nếu nơi Mạng trả lại liên kết kế tiếp bằng cách đáp ứng, hoặc trang tiếp theo
Thuật toán không thể được mô tả trong biểu thức số trang và sau đó được điền vào `discoverNextUrl`; chúng vẫn còn ưu tiên cao hơn khi chúng không rỗng.

### Bộ lọc nhóm

Khi các kênh cấp độ một, như phim ảnh, chương trình truyền hình, hoạt hình, v.v..., cần được chiếu độc lập, chúng sẽ ở tầng trên cùng.
Trong `rules` có `groups`. Mỗi nhóm con có `rules`:

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

Ngoài `host`, `rules` . `params` :

- `group.id`: ổn định mức độ hiện tại kênh I;
- `group.name`: trình độ hiện tại tôi kênh hiển thị tên;
- `group.path`: Đường eo biển trong ví dụ;
- `group.自定义字段`: Chuỗi hoặc các trường số trong các cụm vật thể khác ngoài `rules` / `list`.

Khi nơi Mạng sử dụng tham số vị trí cố định thay cho tham số truy vấn, giá trị đã chọn có thể được chọn bởi `values.筛选键`
Danh sách _liên lạc

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Áp dụng để hiển thị kênh một trong hàng đầu, chỉ dòng lọc của kênh hiện thời, và giữ mỗi kênh riêng lẻ
Kênh cuối cùng được chọn. tổ hợp gốc của `rules` ở cấp độ cao tiếp tục tương thích.

## Trò chơi ngắn khuyên nên đổi mới.

Chỉ `recommendUrl` được cấu hình để tiếp tục với `discoverNextUrl`, mà có thể sử dụng mẫu nhập khi nó trống. Khi cấu hình `recommendFeed`, yêu cầu tiếp theo được tạo ra bởi một yêu cầu độc lập `nextRequest` và chỉ yêu cầu đầu tiên được thực hiện khi nó trống. [Trò chơi ngắn khuyên nên đổi mới.](11-short-drama-recommendations.md#recommendation-pagination)。

## Ngắt chương

```json
"chapterNextUrl": ".right>a@href"
```

Tiến trình nạp thư mục:

1. Trang 1.
2. Phân tích và thêm vào chương hiện tại ngay lập tức.
3. Thông báo UI về danh sách các trang đã nạp và các phần hiện thời.
4. Dùng `chapterNextUrl` để tìm trang kế tiếp từ trang hiện tại.
5. Miễn là trang kế tiếp không rỗng và không được thăm viếng, thì nó sẽ tiếp tục.

** Danh sách các chương không có giới hạn cố định là 20 trang**. Nó ngăn chu kỳ này bằng cách đến thăm bộ sưu tập URL và rất nặng đến chương URL .

Nếu mỗi trang của trang web và giữa các trang trở lại bởi "Chương cuối cùng trước khi ", thiết lập:

```json
"chapterSourceOrder": "desc"
```

Ứng dụng sẽ giữ thứ tự gốc trong việc tải và chuyển toàn bộ thư mục sang thứ tự đọc chuẩn mới sau khi tải.
`@css:...@[-1:0]` reerts chỉ có một lựa chọn trong một trang và không thể hiện một thay đổi hoàn toàn các trang của thư mục.

`chapterNextUrl` cũng có thể là một mẫu địa chỉ:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Nhưng nếu trang web trả lại bản sao của bất kỳ số trang đến một khác nhau URL ở trang cuối cùng, nguyên mẫu `$page` không tự động biết khi nào nó kết thúc. ưu tiên được đưa ra cho thực " Trang tiếp theo ". "

Khi `chapterNextUrl` là CSS, XPath, JSONPath hay `@js:`, nó phản hồi lại bảng nội dung hiện thời; liên kết tương đối được phân tích với địa chỉ trang thư mục hiện tại tại tại `baseUrl`Chỉ có điều không phải là rỗng đầu tiên URL được dùng khi trả lại nhiều giá trị.

## Một phần của văn bản

Địa chỉ Website cho “các trang web được chia thành 1_ 2.html, 1_ 3.html:

Trang thông thường cho phép bạn đọc trực tiếp trang kế tiếp từ CSS:

```json
"contentNextUrl": "a.next@href"
```

JavaScript cần được đánh giá theo cấu trúc liên kết hoặc trang:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS, XPath, JSONPath và `@js:` tất cả đều đáp ứng các ngắt văn bản hiện thời. Liên kết tương đối được giải mã bằng địa chỉ ngắt trang hiện thời `baseUrl`; nếu bạn trả lại nhiều giá trị, giá trị không rỗng đầu tiên URL Đây là JS. `result` là HTML, `baseUrl` là việc phá vỡ trang hiện tại và `page` là số trang cần yêu cầu.

Điều kiện bảo vệ hiện thời:

- `contentNextUrl` điểm dừng khi trở về `null` / chuỗi rỗng;
- Trang URL dừng lại cùng lúc với trang URL hiện tại;
- Trang `contentItems` mới dừng lại khi nó trống;
- ** Mức tối đa 20 trang hiện thời đọc ở phần chính của cùng chương.** Đây là giới hạn bảo vệ tối đa cho phần chính của chương, chứ không phải giới hạn trang cho thư mục chương.

## Ngắt quãng trang

Tìm kiếm và tìm kiếm lưu trữ dòng lưu trữ các chữ ký đã yêu cầu, bao gồm phương pháp, URL Nếu trang tiếp theo đưa ra yêu cầu giống hệt, `paginationCycle` sẽ được báo cáo thay vì một thử lại vô hạn.

Trang thư mục sẽ dừng chu kỳ truy cập URL. Việc ngắt trang phải thực sự tạo địa chỉ trang kế tiếp.

## `result` và `lastResult`

Nguyên tắc hiểu biết:

- ** Quy tắc trang trí**: `result` thường là kết quả của một giai đoạn URL.
- ** Quy tắc phân tích**: `result` là giá trị đơn của phản ứng hiện tại, nút hiện tại hoặc đầu chuỗi.
- `lastResult` -- quá trình đảo ngược dòng để các quy tắc hiện tại thậm chí nếu `result` thay đổi nó thành HTML / Subnade, địa chỉ ngược dòng vẫn còn sẵn sàng.

Ví dụ, các trang chương có thể chứa cả nội dung đọc ngay lập tức và tiếp theo của liên kết, và `contentItems` có thể chọn `result` hiện tại hoặc `lastResult` từ trang.

## Phạm vi phiên chạy JS

- `loadJs` được thực hiện một lần tại phiên đầu tiên.
- Trước khi thực hiện mỗi quy tắc, biến toàn cầu sẽ được cập nhật.
- Một thư mục công việc có thể được tải lên và cơ thể có thể được tải để chia sẻ các phiên làm việc hữu hình, do đó, các biến số toàn cầu do JS thiết lập có thể được sử dụng bởi JS sau đó.
- Các quy tắc và quá trình đồng thời không chia sẻ các đối tượng toàn cầu.
- Phiên chạy sẽ bị hủy bỏ khi bạn rời khỏi tiến trình tương ứng. Đừng lưu thông tin đăng nhập thường xuyên với biến JS toàn cục. Phiên chạy đăng nhập nên được quản lý bởi Cookie.
