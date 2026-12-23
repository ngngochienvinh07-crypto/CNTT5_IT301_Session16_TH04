# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự | Danh sách hành khách | Danh sách theo thứ tự lên máy bay | Không có |
| Check-in | Mã vé, nhóm và ghế dạng chuỗi | Mã vé đã chuẩn hóa | Báo lỗi dữ liệu hoặc trùng vé và ghế |
| Mời lên máy bay | Số khách dạng chuỗi | Mã các khách được mời | Số khách phải từ 1 đến 4 |

## 2. Luồng chương trình

Tạo danh sách mẫu rồi lặp menu. Mỗi lựa chọn gọi chức năng tương ứng và in kết quả hoặc lỗi.

## 3. Khóa so sánh ba tiêu chí

Ưu tiên nhóm trước, hàng ghế giảm dần sau đó chữ ghế tăng dần.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Duyệt từ hành khách thứ hai. Chèn mỗi hành khách vào đúng vị trí trong phần đã xếp. Thứ tự nhóm là hỗ trợ đặc biệt, SkyBoss rồi thường. Trong cùng nhóm hàng ghế lớn hơn lên trước.
