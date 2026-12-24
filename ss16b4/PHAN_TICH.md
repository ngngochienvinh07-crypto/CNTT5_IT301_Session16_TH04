# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu vào | Kết quả bình thường | Trường hợp bẫy |
|---|---|---|---|
| Xem thứ tự | Danh sách khách đã check-in | Các khách theo thứ tự ưu tiên, hàng ghế, chữ ghế | Rỗng thì in Không còn khách chờ; chỉ xếp bản chép |
| Check-in | Mã vé, nhóm và ghế dạng chuỗi | Thêm khách đã chuẩn hóa, trả mã in hoa | Báo lỗi mã sai hoặc trùng, nhóm sai, ghế sai hoặc đã có người; list không đổi |
| Mời khách | k dạng chuỗi, từ 1 đến số khách đang chờ | Trả mã khách được mời và xóa họ khỏi list | k bằng 0, lớn hơn số khách đang chờ hoặc không phải số nguyên thì báo Số khách phải từ 1 đến n |
| Thoát | Lựa chọn menu dạng chuỗi | In số khách còn chờ rồi kết thúc | Lựa chọn sai thì báo lỗi và tiếp tục menu |

Thông báo check-in bẫy được in đúng như đề. Mã sai báo Mã vé phải có dạng VJ và 4 chữ số. Mã trùng báo Hành khách đã check-in cùng mã. Nhóm sai báo Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường. Ghế sai báo Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F. Ghế trùng báo Ghế cùng mã đã có người.

## 2. Luồng chương trình

Mã giả

Tạo danh sách mẫu
Lặp lại menu
Nếu chọn xem, xếp bản chép và in; nếu rỗng thì báo không còn khách chờ
Nếu chọn check-in, chuẩn hóa rồi kiểm tra mã, nhóm, ghế và trùng lặp
Chỉ thêm khách sau khi mọi kiểm tra đều qua
Nếu chọn mời, đặt n bằng số khách đang chờ
Kiểm tra k là số nguyên và 1 không lớn hơn k không lớn hơn n
Xếp bản chép, lấy k khách đầu, xóa các mã đó khỏi list gốc
Nếu dữ liệu sai thì in lỗi và quay lại menu
Nếu chọn thoát thì kết thúc

## 3. Khóa so sánh ba tiêu chí

Khóa là bộ (hạng nhóm, số âm của hàng ghế, chữ ghế). Hạng nhóm tăng từ Hỗ trợ đặc biệt đến SkyBoss rồi Thường. Hàng ghế dùng số âm để đảo chiều: hàng 31 thành -31, hàng 18 thành -18; -31 nhỏ hơn -18 nên hàng 31 đứng trước hàng 18 khi cùng nhóm. Chữ ghế giữ thứ tự tăng dần, nên A đứng trước F. So sánh tuple từ trái qua phải áp dụng đủ cả ba tiêu chí.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Mã giả

Sao chép từng khách để không sửa list check-in
Với vị trí i từ 1 đến cuối list
Lưu khách hiện tại và khóa của khách
Đặt j bằng i trừ 1
Trong khi j không âm và khóa khách j lớn hơn khóa hiện tại
Dịch khách j sang phải rồi giảm j một đơn vị
Chèn khách hiện tại vào vị trí j cộng 1
Trả về bản chép

Lưu đồ dạng chữ

Bắt đầu rồi sao chép list
Còn vị trí chưa xét thì lấy khách hiện tại và tạo khóa
Còn khách phía trước có khóa lớn hơn thì dịch khách đó sang phải
Hết khách cần dịch thì chèn khách hiện tại
Còn vị trí thì quay lại bước lấy khách
Hết list thì trả bản chép và kết thúc

Chạy tay trên sáu khách mẫu. Số so sánh ở đây tính mỗi lần so hai khóa.

| Lượt | Khách chèn | So sánh và dịch | List sau lượt chèn |
|---|---|---|---|
| Bắt đầu | VJ1001 | Chưa có khách trước | VJ1001 |
| 1 | VJ1002 | So với VJ1001, dịch 1 khách | VJ1002, VJ1001 |
| 2 | VJ1003 | So với VJ1001 rồi VJ1002; dịch VJ1001 | VJ1002, VJ1003, VJ1001 |
| 3 | VJ1004 | So với VJ1001, VJ1003, VJ1002; dịch cả 3 | VJ1004, VJ1002, VJ1003, VJ1001 |
| 4 | VJ1005 | So với VJ1001, VJ1003, VJ1002; dịch VJ1001 và VJ1003 | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001 |
| 5 | VJ1006 | So với VJ1001, VJ1003, VJ1005, VJ1002; dịch 3 khách | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |

Tổng cộng 13 phép so sánh khóa. Kết quả là VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001. List passengers ban đầu giữ nguyên sau thao tác xem.

## 5. Kiểm tra biên

Với sáu khách đang chờ, k bằng 0 báo Số khách phải từ 1 đến 6; k bằng 7 cũng báo từ 1 đến 6. Với hai khách đang chờ, k bằng 3 báo từ 1 đến 2. Khi k bằng đúng số khách đang chờ, tất cả được xóa khỏi list. Lần xem tiếp theo in Không còn khách chờ.
