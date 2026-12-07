# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                                      | Kết quả in ra khi hợp lệ                                                  | Thông báo trong các bẫy                                  |
| ----------- | ------------------------------------------------------------ | ----------------------------------------------------------------------------- | ------------------------------------------------------------ |
| 1           | Đưa vào một list danh sách                             | một bảng danh sách đã được chia theo thành bảng                     | Lựa chọn không hợp lệ báo lỗi vui lòng chọn từ 1-5 |
| 2           | Nhập vào tên ng nhận , mã đơn , quận , tiền thu hộ | Danh sách đã đơn đã được thêm mới và thông báo tổng số đơn | Dữ liệu in đơn sai , bị trùng đơn                    |
| 3           | Nhập vào mã tra cứu đơn                                | Du lieu chi tiet ma cua cua don thue gom ma don , ten nguoi nhan ,            | Mã tra cứu không chuẩn hoặc không có                  |
| 4           | Nhập vào tên quận                                        | Tổng số đơn của quận                                                    | tên quận không đúng thì trả về 0                     |
| Menu        | Các chức năng 1-5                                         | Đi vào từng chức năng để thực hiện                                   | Báo lỗi phải nhập từ 1-5 để chạy                     |

## 2. Luồng chương trình

Luồng chương trình thực hiện như sau : bắt đầu cho người dùng lựa chọn các chức năng , khi lựa chọn xong sẽ đi vào từng chức năng đó , cho người dùng thực hiện nhập , điền dữ liệu đầu vào với các chức năng thêm , tìm kiếm và tính tổng số đơn theo quận, còn với chức năng xem sẽ trả toàn bộ dữ liệu . sau khi kết thúc chương trình , trả về một thông báo kết thúc 

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu | n đơn |
| -------------- | ------------ | ------- |
| Mã ở đầu   | 1            | 1       |
| Mã ở cuối   | 5            | n       |
| Mã không có | 5            | n       |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do                                                                       |
| ----------- | ---------------- | ---------------------------------------------------------------------------- |
| 1           | 0(n)             | Khi hiển thị cần duyệt  toàn bộ mảng                                 |
| 3           | O(n)             | Tra cứu duyệt qua toàn bộ mảng                                          |
| 4           | O(n)             | Mỗi lần kiểm tra cần duyệt toàn bộ mảng từ đầu đến cuối       |
| 2           | 0(n)             | Mỗi lần thêm cần kiểm tra toàn bộ mã đơn xem có trùng hay không |
