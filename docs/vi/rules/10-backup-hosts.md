# Máy chủ dự phòng (backupHosts)

Sử dụng chỉ một hình ảnh gương của cùng một trang web tương ứng với cú pháp của con đường, ID công việc, ID chương và giao diện. Một trang web riêng biệt với cùng một mẫu nhưng dữ liệu khác nhau nên vẫn sử dụng các quy tắc khác nhau.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

Có thể bỏ qua `backupHosts`, lên đến 8. Điền đầy đủ vào một tên miền hoàn toàn HTTP (S), xóa bỏ đường dẫn, tham số, clip, mã tài khoản; các tên miền lặp lại sẽ được cân và gỡ bỏ. HTTPS Nhà ga chính không cho phép tên miền sao lưu HTTP. Trang sửa đổi có thể được điền vào một tên miền cho mỗi dòng và một nhóm được xuất khẩu.

## AutoSelection

- Khi yêu cầu bên trong trạm khởi động lần đầu tiên, nhà ga chính và tên miền sao lưu được phát hiện bằng ánh sáng, phát hiện không được hỗ trợ của GET. Hãy dùng đoạn đáp ứng chỉ, không cần gửi đi tìm kiếm, đăng nhập hay các hình thức kinh doanh khác, mà không cần lưu phát hiện cookie. Người đầu tiên trả lời thông thường được chọn, và trạng thái sai, xác định trang không hợp lệ không phải là một phản ứng bình thường.
- Quy tắc này cũng yêu cầu chia sẻ một địa chỉ. Phiên chạy hiện thời sử dụng bộ nhớ tạm 10 phút và tiếp tục yêu cầu một phần mở rộng; nó không được lặp lại cho mỗi hình cho đến khi nó là không dùng trong một thời gian dài, nếu bộ nhớ tạm không thành công, hoặc nếu nó được thử lại trên tự khởi động riêng của nó. Hãy chọn lại sau khi bật lại ứng dụng và đặt tự đặt lại bộ nhớ tạm.
- Chỉ có sự cố kết nối/thời gian/thời gian, TLS và 408, 502, 503, 504 có thể kích hoạt lại cuộc bầu cử và kiểm tra lại cho cơ thể chưa được kiểm tra GET / HEAD. 401, 403, 429, đăng nhập/valdation, và độ phân giải của những cái trống sẽ không gây ra một cuộc kiểm tra lại.
- Public JSON / Forken POST Một câu hỏi cũng có thể được gửi một lần cho miền đã chọn, nhưng nó sẽ không tự động được xem là kết quả của thất bại. Nó chứa số tài khoản, mật khẩu, cụm từ Token, một yêu cầu không phải cha hoặc một hiệu ứng phụ khác. Địa chỉ gốc được giữ lại theo mặc định và được ủy quyền rõ ràng trên nguồn; nó được cố định bằng tay và không cắt bỏ giới hạn xác thực. `auth` Địa chỉ của tuyên bố đã được xác định.
- Trang đầu tiên của việc phát hiện không phải là một sự hợp lệ hoá của trang kinh doanh: nếu trang đầu bị lỗi (v. d. truy cập cần thiết đăng nhập hay mật mã xác thực), địa chỉ gốc được giữ lại để thử yêu cầu kinh doanh; người dùng cũng có thể tự sửa đổi tên miền đã biết. Việc phát hiện chỉ đo lường phản ứng hiện thời và không bảo đảm tỷ lệ truy cập tiếp theo hoặc độ nhất quán nội dung.

## Địa chỉ và chứng nhận

Chỉ có nguồn trong danh sách trạm chính/ trở lại được yêu cầu được viết lại, với đường dẫn, mã, các tham số và clip được giữ lại; liên kết tương đối tiếp tục được phân tích từ số baseUrl hiện thời và lớp chuyển tiếp được gỡ bỏ sang nguồn đã chọn. Thứ ba, CDN, ngoài ra API không viết lại. Trong địa chỉ và nguồn tài nguyên hiện thời vẫn còn lại; ba bên trực tiếp truy cập trong tài nguyên gốc trang URL không mở rộng danh sách này.

Việc chuyển đổi trước khi xác thực được tiêm. Cookie, Autoration, Host và bộ đầu tự động đã tuyên bố không được chuyển tiếp từ nguồn gốc; bộ đầu trang xác thực được đánh giá lại theo mục tiêu chính xác `auth.inject.origins` và pathPrefix; và cookie được giữ theo mỗi nguồn riêng. Tên miền đã tuyên bố không tự động nhập vào phạm vị tin xác thực. Nơi mà một tham số đăng nhập hay nhạy nhạy cảm ở nơi, các lựa chọn tự động khác và giữ lại nguồn gốc nhạy; yêu cầu mặc định là giữ lại địa chỉ gốc. Một hướng dẫn khác có thể không được ủy nhiệm vào vị chính, hoặc kiểm tra lại cấu hình thiết lập tự động. Có thể không cần thiết người dùng tự động, nhưng có thể không thể phụ thuộc vào tên người dùng cố định và không thể xác định được. Nếu người dùng không thể xác nhận tên gốc đã cố định, thì không thể phụ thuộc vào tên gốc và không thể xác định được.

## Chọn thủ công

Trong mục “Các trình đơn cấu hình thêm nữa được quản lý bởi các quy tắc, các quy tắc với tên miền sao lưu sẽ xuất hiện như là“ dây chọn lọc. Hỗ trợ tự động, trạm chính cố định hoặc tên miền cố định sẵn sẽ hiển thị dòng và địa chỉ hiện thời, và có thể được kiểm tra lại theo chế độ tự động. Cố định và sau đó không nhảy tự động. Các quy tắc bảo vệ tiếp tục ẩn tên miền và hiển thị chỉ số dòng cố định: 1 (các trạm cố định), dòng 2 ...

Thiết lập thủ công được lưu bởi các quy tắc và cấu hình miền bậc hai, và quy tắc JSON không được ghi lại. Không theo sự lựa chọn cố định cũ khi tên miền chính được thay đổi.

## Chính sách mặc định cho các quy tắc xác thực

`auth` (bao gồm việc tương thích việc đăng nhập cũ URLCác quy tắc được cấu hình để sử dụng trạm chính theo mặc định, mà không cần phát hiện hay tự động chuyển đổi dòng lùi. Người dùng vẫn có thể đặt dòng bằng tay trong "dòng chọn"; chứng nhận xác thực phải đáp ứng được nguồn gốc của mục tiêu. pathPrefix giới hạn, và Cookie sẽ không sao chép trên phạm vi miền. Quy tắc thô không cấu hình cho phép tự động lựa chọn.

Cấu hình chỉ khi người dùng xác nhận hệ thống xác thực dùng chung gương `auth.allowHostSwitch: true`Và... `auth.inject[].origins` hay WebView Lối vào đăng nhập. `origins` Rõ ràng nó cho phép các nguồn khác. 2 không cần thiết.`allowHostSwitch` là một giá trị lạ, mặc định, không mở rộng sự tin tưởng của orgins; yêu cầu xác thực tự động vẫn còn chờ pathPrefix Giới hạn. Thay đổi bộ nhớ tạm dòng cũ và sự lựa chọn thủ công để thất bại và khởi động lại chính sách mặc định. Yêu cầu đăng nhập gốc vẫn còn sử dụng địa chỉ đăng nhập có cấu hình rõ ràng của Mồm.
