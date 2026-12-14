# Xác thực quy tắc v1

Giao thức này được dùng cho tài khoản nơi Mạng, không phải cho hệ thống tài khoản iKan. Chỉ một phiên chạy hiện thời được lưu cho mỗi quy tắc; mật khẩu được mặc định và chỉ được mã hóa sau khi người dùng đã mở nó theo ý riêng. Chứng nhận mới được viết vào nền tảng lưu trữ bảo mật, quy tắc JSON chỉ lưu phương pháp xác thực.

## Địa điểm soạn thảo

Cả điện thoại di động và kết thúc màn hình nền có thể tự động sửa đổi đối tượng xác thực đầy đủ trong " Sửa đổi các quy tắc đăng nhập ", certifier cấu hình ( JSON); nút trợ giúp để giải thích trường giao thức. `auth` sẽ được tự động mang vào, tiết kiệm với các sửa đổi ' JSON' và để lại trống hoặc điền vào trong `{}` để gỡ bỏ cấu hình. Phi pháp JSON, không được hỗ trợ, không được hỗ trợ phiên bản của giao thức và cấu trúc trên cùng sẽ ngăn cản luật gốc được lưu và bảo tồn.

Ở đây chỉ có phương pháp xác thực được điền, không có mật khẩu hoặc Token thật; bằng chứng thực sự được giữ độc lập qua các quy tắc truy cập.

## Đăng nhập tối thiểu API

Dưới `auth` Đối tượng có thể được đặt vào chuẩn iKan Ví dụ sử dụng ví dụ.com, nơi địa chỉ thực sự cần được cấu hình theo vị trí đích.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Chỉ hỗ trợ hiện thời `1`@ info/ rich `api`、`manual`、`webview`; nhiều điểm truy cập được người dùng chọn.API Không cần thiết để đăng nhập `loginUrl`，`fields` Nó... `name` là tên trường gởi. Yêu cầu đăng nhập hợp nhất trường bảng sau khi tính toán đầu trang hoạt động. JSON Bộ mã; nội dung hiển thị giữ các giá trị gốc và lấp đầy với kiểu mặc định chỉ khi thiếu (một số nơi Mạng kiểm tra hộp ký tự);`encoding: "form"` Thay đổi UTF- 8 Mã đơn vị, giữ trích dẫn,`&`Trung Quốc, vân vân.`request` Dùng đã có URL / Đối tượng của yêu cầu / / `@js:` Trợ giúp cú pháp địa chỉ `loadJs` và CryptoJSĐừng đánh vần chuỗi mật khẩu trong JS.

## Thu nhỏ và thu nhỏ

Mục chiết xuất được hỗ trợ bởi một chứng nhận nhận nhận diện nội bộ, `name` và mặc định cho `required` là `true` . `persist: false` cho thấy rằng nó chỉ được sử dụng cho tiến trình này; mặc định cho việc rút quân thường xuyên là vĩnh viễn và tiền bảo hiểm là ad hoc.

| `source` | Cấu hình | Nguồn |
| --- | --- | --- |
| `body` | `path` | JSON trả lời cho yêu cầu xác thực khách hàng |
| `header` | `key`, tùy chọn `path` | Khách hàng xác thực đầu trả lời, tên là không nhạy cảm trường hợp; `path` parsing đầu JSON |
| `cookie` | `key` | API trả lời cho Set-Cookie, hoặc điều khiển WebView đến các nguồn cookie hiện thời cho phép |
| `localStorage` | `key`, tùy chọn `path` | Đã điều khiển WebView nguồn cho phép hiện tại |
| `sessionStorage` | `key`, tùy chọn `path` | Đã điều khiển WebView nguồn cho phép hiện tại |
| `manual` | `name` cánh đồng phản hồi | Nhập vào giao diện người dùng |

`path` Đường dẫn hỗ trợ (% `data.token` và JSONPath). Giá trị lưu trữ là `$.data.token`. Giá trị lưu trữ là JSON đầu tiên đọc từ chuỗi `key` Một lần nữa. `path` Đọc trường nội bộ. Bạn phải chứng minh rằng bạn trống rỗng và không được phép đăng nhập.

Cấp trên `prepare` là yêu cầu tối đa của năm lần liên tiếp: mỗi yêu cầu chứa `request`, tùy chọn `success` và `extract`. Cookie đã yêu cầu trước đó lưu trữ tại phiên chạy quy tắc tương ứng và giá trị thực tế của CSRF có thể được tiêm vào đầu hoặc cơ thể của yêu cầu tiếp theo bởi `{{csrfToken}}`. Tài liệu tham khảo được thay thế bởi ứng dụng khách ở cuối tập lệnh và không được cung cấp như là một biến số toàn cầu. Yêu cầu xác thực luôn luôn luôn có giới hạn.

`manual` khai báo mục `fields` và `extract`Ví dụ như, một `name: "accessToken"` Hộp nhập kiểu mật khẩu và mục xuất cùng tên.`webview` khai báo mục `url`Mở đích `origins` với mục xuất xuất; người dùng nhấn " Kết thúc đăng nhập" để kích hoạt việc trích xuất.WebView Đọc bên trong nguồn cho phép để ngăn chặn nhảy tới nguồn chưa được công bố. Các quy tắc khác nhau dùng phiên chạy duyệt tạm thời bị cô lập.iOS/macOS Từ riêng hiện tại WebView _Gửi thư cho danh sách HttpOnly; Andrew / Windows hiện thời chỉ đọc trang hiện tại trong Cookie, không thể lấy ra HttpOnlyTrình khách không trở lại kho cookie toàn cục. Trình duyệt bên ngoài của hệ thống và trang mạng phần ba miễn phí.XHR Người dùng có thể truy cập thông điệp văn bản, quét và xác thực của trang web này. API Thử thách đa bước nằm ngoài phạm vi của thời kỳ hiện tại.

## Mật khẩu và mục nhập đăng ký tùy chọn

Cấu hình tùy chọn `registration` trong `auth`, tách khỏi đăng nhập `entries`:

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Nếu cấu hình hợp lệ, trang đăng nhập sẽ hiển thị số "số tài khoản bộ nhớ ”; nó bị ẩn khi chưa được cấu hình. URL Chắc chắn là tuyệt đối. HTTPS địa chỉ bên trong nguồn cho phép; `origins` chứa giao thức, tên miền và cổng một cách chính xác, và không thể được điền vào bất kỳ đường dẫn nào. Cần thiết danh sách các nguồn hữu hình khi cần thiết xác thực mã nguồn chéo. Ứng dụng khách dùng tạm thời độc lập WebView, hạn chế sự định vị trang, cấm đăng nhập và không tiêm các tài liệu đăng nhập đã có; không chặn hoặc trích xuất một trả lời mạng đăng ký, không đọc mật khẩu đăng ký tự động, không tự động xác định thành công, không đăng nhập, không tự động đăng nhập, và người dùng trở lại đăng nhập sau khi hoàn tất. Cấu hình này không bao gồm nguồn đã đăng nhập trong phạm vi phun Token. Khi trang đã đăng nhập không được xác nhận, không tạo liên kết đã đăng nhập.

API Hình thức gốc cung cấp hai công tắc cuối cùng cho ứng dụng khách mà không thêm trường quy tắc: nhớ việc mở tài khoản mặc định và đóng cửa mặc định. Chỉ sau khi đăng nhập thành công thì lưu trường đã chọn; mật khẩu bị ẩn và không được tự động gửi đi lần tới chỉ trước khi đổ. Việc chuyển đổi có thể xóa bỏ trường đã lưu ngay và không lấy các giá trị nhập còn lại. Giá trị trường được dùng riêng lẻ. `login-forms` Bảo mật cất giữ khoảng trống tên người dùng, tách rời mục nhập đăng nhập ra mục nhập và kết nối mục nhập đăng nhập; không xuất khẩu tập tin, tập tin xuất khẩu tập tin, tập tin tập tin hay bản ghi. Thoát khỏi việc đăng nhập và xóa hết các quy tắc làm sạch các mẫu bộ nhớ. Trang Mạng, hướng dẫn cửa Token không hiển thị hai công tắc.

Thỏa thuận mặc định mật khẩu vẫn còn hợp lệ, và ngoại lệ mới duy nhất của người dùng là chủ động mở mật khẩu Nhớ; tập tin trang sẽ thay đổi bằng cách chuyển đổi. Sự trợ giúp của bộ soạn thảo quy tắc xác thực đồng bộ những trường này. Sau khi tải lên mã cập nhật, nhấn lại trang đăng nhập để khởi tạo lại dạng mới.

## Dùng và làm tươi tỉnh các chứng nhận

`inject` Cho mỗi yêu cầu được xác định, `header`, `template`, HTTPS `origins` và tùy chọn `pathPrefix`Giá trị gốc là `{{accessToken}}`, gấu sử dụng `Bearer {{accessToken}}`, cookie có thể dùng `header: "cookie"` và mẫu `sid={{sessionId}}; csrf={{csrfToken}}`. nhiều chứng nhận có thể được kết hợp trong mẫu. Chỉ được gửi trong giao thức đã tuyên bố, tên miền, cổng và phạm vi đường dẫn được cho phép, và CDN là để cấu hình độc lập. Những thay đổi về mã nguồn sẽ bị thiếu và cần thiết nhập lại.

Thứ tự thực hiện là " Tạo ra yêu cầu và ký hiệu động thực tế > > > . khách hàng tiêm chứng cớ để gửi. Cái đầu động từ chối gửi khi cái đầu xác thực là giống như cái đầu xác thực, ngăn chặn sự che đậy yên lặng. nội dung chính quy/tự làm chứng. HTTP không tự động chuyển hướng (bao gồm cả các mã nguồn) khi yêu cầu thực hiện đầu xác thực, các quy tắc nên cung cấp một kết thúc HTTPS địa chỉ; không tự xác nhận nhảy qua mã nguồn gỡ bỏ đầu của yêu cầu gốc. Tìm kiếm, phát hiện, thư mục, văn bản cơ thể và hình ảnh dùng UACP Kênh; đối tượng của hình ảnh sẽ chỉ tuyên bố đầu độc lập mà hình ảnh thực sự cần và sẽ không sao chép API Cho phép.

`check` gồm `request`, `success`; nó chỉ được lưu khi thử ra sau khi lấy chứng nhận. Điều kiện có thể được xác định là HTTP `status` hoặc như một người đáp ứng `path` + `equals` / `nonEmpty`. HTTP không phải 2x luôn luôn thất bại. `expired` sử dụng định dạng trạng thái tương tự và được xem là không hợp lệ chỉ khi nó khớp rõ ràng; không xác định tất cả 403 lỗi hoặc phân loại là không đăng nhập.

Tùy chọn `refresh` Cũng bao gồm `request`、`success`、`extract`. Quy tắc tương tự được chia sẻ với một yêu cầu để có một phản ứng thay đổi và cũ token với các chứng nhận cập nhật. Tự động lặp lại đến tối đa, chỉ một lần GET/HEAD；POST Hiệu ứng phụ của đăng nhập, mua, v.v... không tự động đặt lại. `retryRequest`Nó là một quy tắc địa chỉ yêu cầu tái giá trị;`result` Đó là yêu cầu ban đầu. `{url, method, headers, body}`, thời gian/ địa chỉ/ địa chỉ phải được tạo lại. Người gọi được yêu cầu trở lại khi mục nhập ký lại không được cung cấp. Sự cập nhật không được tạo lại; lỗi mạng không trực tiếp gỡ bỏ tài liệu.

Xác thực truy cập trực tuyến gốc qua CIRL: Người chơi chỉ nhận địa chỉ có khả năng ngẫu nhiên và không nhận được bằng chứng trạm. HEAD và thông tin tình trạng theo luồng; HLS Danh sách chủ, tiểu danh sách, phân số, nguồn tài nguyên và phím URL được viết lại cho tác nhân để giải quyết đường dẫn tương đối với địa chỉ danh sách cuối cùng. Mỗi tài nguyên thực tế và mỗi thao tác lại được hỗ trợ theo một phạm vi nguồn rõ ràng; HTTPS Hạ cấp bị từ chối thông qua các nguồn. URL, tải về các mô tả hoặc chỉ mục bộ nhớ tạm, và đóng tác vụ khi người chơi phá hủy, chuyển đổi nguồn hoặc không khởi tạo lại. Cá nhân hiện thời HLS Danh sách đầu 2 MiB, mỗi phiên chạy phát thanh có tối đa là 1384 tài nguyên; không hỗ trợ giao thức người chơi bổ sung DRM.

Tải về liên lạc thẳng. HLS danh sách/scure/key download và chơi online của các nguồn chung hỗ trợ mã nguồn xác thực. Nguồn tài nguyên luồng chỉ dựa vào một chỗ rõ HTTP,`expired.status` Khởi động để cập nhật và không đọc các mã văn bản nhị phân đánh giá kinh doanh; lỗi cấu hình với điều kiện văn bản không kích hoạt làm tươi tỉnh trong kênh này. Quy tắc tương tự được chia sẻ, GET/HEADlà đồ dùng làm tươi mát và được lặp đi lặp lại cùng một lúc, và Range; POST không tự động tua lại. Dấu hiệu động vẫn còn nằm trong các quy tắc cung cấp logic của yêu cầu mà có thể đòi lại và không thể được đóng dấu lên đầu các phương tiện truyền thông.

`logout` Cấu hình các yêu cầu thoát từ xa. Thoát trước tiên gỡ bỏ chứng nhận cục bộ, tương ứng với cookie và các phiên chạy trang Mạng, hủy đăng nhập/ làm tươi tỉnh, và cố thoát ở đầu từ xa; thất bại gợi ý rằng các phiên chạy từ xa có thể không bị hủy bỏ. Việc xoá bỏ quy tắc cũng làm sạch bằng chứng. Có thể tiếp tục các phiên chạy sau khi khởi chạy lại.

## Các quy tắc cũ và xuất khẩu

Các trường tương thích cũ `cookies` vẫn có thể được nhập vào và sử dụng cho các quy tắc cũ, và được bảo trì bằng các mã cơ sở dữ liệu. Cookie từ mới đăng nhập trang Mạng được lưu trong một phiên chạy bảo mật độc lập và không còn được ghi vào các quy tắc. Dùng một dấu hiệu rút lui có thể nhìn thấy sau khi thoát để ngăn chặn sự mất đi trạng thái cũ của tài khoản gốc. Để tránh bị kích hoạt lại tự động. Các quy tắc người dùng có khả năng xuất khẩu giá trị mặc định của `cookies`, vì vậy tập tin được chia sẻ không thực hiện đăng nhập cũ; bộ mã cơ sở dữ liệu nội bộ giữ các trường cũ giữ nguyên trạng thái yên lặng. Để tránh mất đi tài khoản gốc. Để tránh bị mất đi, mật khẩu Cookie, và mật khẩu là người dùng chọn không còn có luật.

Không ghi lại câu trả lời xác thực gốc, yêu cầu cơ thể, cookie, xác thực hay bằng tay trong bản ghi. Việc xác thực không thể ngụ ý việc sử dụng thông tin đã được điều khiển và không hiển thị văn bản cuối dịch vụ gốc của mật khẩu tiếng vang có thể/Token.

### Công bố việc đăng nhập là cần thiết

`auth.requiredFor` là một chuỗi tùy chọn. Ví dụ, tìm kiếm giới hạn thành:

```json
{"version": 1, "requiredFor": ["search"]}
```

Hỗ trợ `discover` (tiểu hiện) `search` (Tìm kiếm) `detail` (details) `chapter` (Khán đài) `content` ( Văn bản thân) và `all` (tất cả). Có thể kết hợp nhiều thao tác. Việc bỏ qua hay mảng rỗng tiếp tục với hành vi cũ và sẽ không bị chặn lại. Chi tiết hiện thời được nạp qua yêu cầu thư mục, vì vậy yêu cầu thư mục đáp ứng cả chi tiết lẫn yêu cầu chương. `lock` không thêm VIP cho bài thuyết trình.

Cấu hình cùng một lúc `auth.entries` hoặc cũ. `loginUrl` Như là một điểm nhập vào cho đăng nhập. Việc đăng nhập trang Mạng cũ chỉ có thể được tuyên bố `auth.version`_ `requiredFor` và tùy chọn `registration`, cookie tiếp tục được riêng tư bởi ứng dụng khách. Gợi ý ứng dụng khách cập nhật các quy tắc khi yêu cầu đăng nhập còn thiếu truy cập.

Trình khách kiểm tra tài liệu đăng nhập cục bộ trước yêu cầu; « đăng nhập » được hiển thị khi không có chứng minh, và « đăng nhập » được hiển thị khi có sự lỗi rõ ràng. Khi việc đăng nhập thành công, hãy trở lại trang gốc và thử lại lần nữa, và hủy bỏ việc thử lại. Việc tìm kiếm đa nguồn khác chỉ ngụ ý nguồn bị ảnh hưởng, và kết quả khác tiếp tục hiển thị. Chúng sẽ không phải chung 403 hay VIP giả sử việc đăng nhập không hợp lệ; cấu hình `expired` vẫn còn được dùng để nhận diện phiên chạy là không hợp lệ.


### Đăng nhập trang Mạng hợp nhất vào auth

Quy tắc mới không còn cấu hình cấp cao nhất `loginUrl`. Nơi mã xác thực sử dụng toàn bộ phiên chạy cookie:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` và `extract` -- không điền vào cookie thật. HTTPS trang web nhảy có thể được bảo tồn; các nguồn chéo hoặc cấp thấp không được cho phép thực hiện các phiên chạy đăng nhập. Tên thường là Cookie/ localStorage Phương pháp rút tiền vẫn như vậy.

Già `loginUrl` tự động phân loại `auth.entries` ở nhập khẩu, cơ sở dữ liệu đọc và sửa; không rỗng `entries` đã được ưu tiên, di cư không thay đổi cấu hình hoặc vùng lưu trữ Token. Cookie có thể tiếp tục được sử dụng trực tiếp trên việc đăng nhập trang trong kho bảo mật cũ. Các quy tắc sẵn sàng dành cho cookie cũ để truyền bảo mật lưu trữ, và dữ liệu tương thích nội bộ được giữ lại để ngăn việc di chuyển bị mất; ưu tiên thẻ sẽ được đưa ra và không bao giờ được nhập khẩu công cộng. Trang sửa đổi cho thấy chỉ có một chất lượng nhỏ, không có sự đăng nhập độc lập, không có nhiều hơn. URL hoặc hộp bánh quy.


### Mặc định công cộng cho đăng nhập API

`auth.entries[].fields[].defaultValue` là một chuỗi tùy chọn chỉ được dùng cho lần đầu tiên điền các mẫu đăng nhập cho API:

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Những đoạn trên của bảng trong cổng vẫn cần thiết các quy tắc thật sự được cấu hình. Mật khẩu mặc định là thông tin được chia sẻ công khai với các quy tắc và được dùng chỉ với tài khoản chung mà tác giả muốn cung cấp; `secret` chỉ ẩn các hộp nhập và không mã hóa nội dung của các quy tắc. Trình khách hiển thị "một tài khoản chia sẻ bởi nguồn, được sửa đổi bởi chính nó" và người dùng có thể sửa đổi hoặc rỗng nó, và phải nhấn vào đăng nhập tự động. Nó cũng không tự động vào và cũng không gửi giá trị mặc định vào mạng đăng nhập.

Đặt ưu tiên cho hình thức cá nhân hay bộ nhớ đã lưu: mật khẩu được giữ trống chỉ khi nào số tài khoản được lưu, và mật khẩu dùng chung không được trộn lẫn; không nhập lại hay điền vào giá trị mặc định sau khi bộ nhớ đóng. Không thay đổi, trống, hay thay đổi thiết lập bộ nhớ trên trang hiện thời, kích hoạt lại hay thay đổi mật khẩu đã có. Tác giả thêm defaultValue không phải là không hợp lệ hoá hình thức cá nhân đã có hay tài liệu xác thực. Giá trị mặc định chỉ sẵn sàng cho người dùng UI dùng này, và chưa xác thực dịch vụ xác thực chỉ phục vụ đơn được xác nhận bởi người dùng này.
