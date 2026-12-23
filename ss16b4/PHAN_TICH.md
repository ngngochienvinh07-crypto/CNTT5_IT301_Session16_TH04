# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu vào | Kết quả bình thường | Trường hợp bẫy |
|---|---|---|---|
| Xem thứ tự | Danh sách khách đã check-in | Danh sách khách theo thứ tự lên máy bay | Danh sách rỗng thì in Không còn khách chờ; không sửa danh sách gốc |
| Check-in | Mã vé, nhóm, ghế dạng chuỗi | Mã vé chuẩn hóa và thêm khách | Báo lỗi mã sai, mã trùng, nhóm sai, ghế sai hoặc ghế đã có người |
| Mời khách | Số khách dạng chuỗi | Mã khách được mời và xóa khỏi danh sách chờ | Báo lỗi nếu số không hợp lệ, nhỏ hơn 1 hoặc vượt số khách được phép mời |
| Thoát | Lựa chọn menu | In số khách còn chờ và kết thúc | Lựa chọn ngoài 1 đến 4 được báo lỗi và menu tiếp tục |

## 2. Luồng chương trình

Mã giả

Tạo danh sách khách mẫu
Lặp menu cho đến khi chọn thoát
Nếu chọn xem thì tạo bản chép, xếp bản chép rồi in
Nếu chọn check-in thì chuẩn hóa và kiểm tra mã, nhóm, ghế, trùng mã và trùng ghế
Nếu mọi dữ liệu hợp lệ thì thêm khách
Nếu chọn mời thì kiểm tra số lượng, lấy các khách đầu theo thứ tự và xóa khỏi danh sách chờ
Nếu dữ liệu lỗi thì in lỗi và tiếp tục menu

## 3. Khóa so sánh ba tiêu chí

Dùng khóa gồm hạng nhóm, số âm của hàng ghế và chữ ghế. Khóa nhóm tăng dần để Hỗ trợ đặc biệt đứng trước SkyBoss rồi Thường. Số âm của hàng làm hàng lớn hơn đứng trước. Chữ ghế tăng dần để A đứng trước F.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Mã giả

Sao chép danh sách khách
Duyệt từ khách thứ hai đến cuối
Lưu khách hiện tại và khóa của khách
Dịch khách đứng trước sang phải khi khóa của họ lớn hơn khóa hiện tại
Chèn khách hiện tại vào chỗ trống
Trả về bản chép đã xếp

Lưu đồ dạng chữ

Bắt đầu rồi sao chép danh sách
Còn khách chưa xét thì lấy khách hiện tại
So sánh khóa với khách phía trước
Nếu khóa phía trước lớn hơn thì dịch sang phải và so sánh tiếp
Nếu không lớn hơn thì chèn khách hiện tại
Lặp đến hết rồi trả danh sách mới

Chạy tay trên sáu khách mẫu

| Lượt chèn | Khách | So sánh và dịch | Danh sách sau lượt chèn |
|---|---|---|---|
| Bắt đầu | VJ1001 | Chưa có khách trước | VJ1001 |
| 1 | VJ1002 | Dịch VJ1001 | VJ1002, VJ1001 |
| 2 | VJ1003 | Dịch VJ1001; dừng trước VJ1002 | VJ1002, VJ1003, VJ1001 |
| 3 | VJ1004 | Dịch VJ1001, VJ1003, VJ1002 | VJ1004, VJ1002, VJ1003, VJ1001 |
| 4 | VJ1005 | Dịch VJ1001, VJ1003; dừng trước VJ1002 | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001 |
| 5 | VJ1006 | Dịch VJ1001, VJ1003, VJ1005; dừng trước VJ1002 | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |

Tổng số phép so sánh khóa là 13. Kết quả có Hỗ trợ đặc biệt trước, SkyBoss tiếp theo, rồi Thường. Trong nhóm Thường, hàng 31 đứng trước hàng 12 và ghế 31A đứng trước 31F.
