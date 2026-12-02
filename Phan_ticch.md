## 1. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem bảng | Cách xem | Bảng theo thứ tự gốc hoặc xếp hạng |
| 2. Cập nhật | Mã nhân viên, doanh số hoặc mã cần xóa | Thông báo cập nhật hoặc xóa thành công |
| 3. Cao nhất, thấp nhất | Không có | Nhân viên cao nhất và thấp nhất |
| 4. Thống kê | Loại thống kê, ngưỡng KPI | Số người đạt KPI hoặc doanh số trung bình |
| 5. Thoát | Không có | Thông báo kết thúc |

## 2. Xử lý dữ liệu sai

- Mã nhân viên được chuyển thành chữ in hoa và bỏ khoảng trắng hai đầu.
- Nếu không tìm thấy mã thì thông báo không có nhân viên.
- Doanh số đơn mới phải là số nguyên dương.
- Ngưỡng KPI phải là số nguyên dương.
- Nếu nhập sai menu phụ thì thông báo `Lựa chọn không hợp lệ.`
- Nếu nhập sai menu chính thì yêu cầu nhập lại.
- Nếu bảng rỗng, chức năng 1, 3, 4 đều thông báo `Chưa có nhân viên nào.`
- Khi dữ liệu sai, bảng doanh số không bị thay đổi.

## 3. Xếp hạng doanh số

Có hai cách sắp xếp:

- `sort()`: Sắp xếp trực tiếp danh sách ban đầu, làm thay đổi thứ tự bảng.
- `sorted()`: Tạo danh sách mới đã sắp xếp, không làm thay đổi bảng ban đầu.

Em chọn `sorted()` vì thứ tự bảng gốc cần được giữ nguyên để phục vụ chấm công. Hàm này cũng giữ thứ tự ban đầu khi doanh số bằng nhau.

Xếp hạng có độ phức tạp thời gian O(n log n) và cần thêm O(n) bộ nhớ để tạo danh sách mới.

## 4. Tìm nhân viên cao nhất và thấp nhất

Em sử dụng một vòng lặp để tìm đồng thời hai người.

Các bước:
1. Nếu bảng rỗng thì trả về None, None.
2. Lấy nhân viên đầu tiên làm người cao nhất và thấp nhất.
3. Duyệt các nhân viên còn lại.
4. Nếu doanh số lớn hơn người cao nhất thì cập nhật.
5. Nếu doanh số nhỏ hơn người thấp nhất thì cập nhật.
6. Trả về hai nhân viên.

Khi doanh số bằng nhau, chương trình giữ người đứng trước vì chỉ cập nhật khi doanh số lớn hơn hoặc nhỏ hơn.

- Thời gian: O(n), vì chỉ duyệt danh sách một lần.
- Bộ nhớ phụ: O(1), vì chỉ dùng một số biến để lưu kết quả.

Nếu sắp xếp toàn bộ danh sách rồi lấy người đầu và cuối thì thời gian là O(n log n), tốn thêm bộ nhớ và không cần thiết.

## 5. Thống kê

- Đếm KPI: Duyệt từng nhân viên, nếu doanh số lớn hơn hoặc bằng ngưỡng thì tăng biến đếm.
- Trung bình: Tính tổng doanh số rồi chia cho số nhân viên.
- Nếu bảng rỗng thì không tính trung bình để tránh chia cho 0.

Cả hai chức năng đều có độ phức tạp O(n).

## 6. Độ phức tạp Big-O

Gọi n là số nhân viên trong bảng.

| Chức năng | Big-O | Giải thích |
|---|---|---|
| Xem bảng gốc | O(n) | Duyệt để in nhân viên |
| Xếp hạng | O(n log n) | Sắp xếp doanh số |
| Tìm nhân viên | O(n) | Duyệt tìm mã |
| Cộng doanh số | O(n) | Tìm nhân viên trước khi cập nhật |
| Xóa nhân viên | O(n) | Tìm và xóa nhân viên |
| Cao nhất, thấp nhất | O(n) | Chỉ duyệt một lần |
| Đếm KPI | O(n) | Kiểm tra từng nhân viên |
| Tính trung bình | O(n) | Tính tổng doanh số |

## 7. Luồng chương trình

1. Tạo bảng doanh số mẫu.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng.
4. Kiểm tra lựa chọn và dữ liệu nhập vào.
5. Thực hiện chức năng tương ứng.
6. Nếu có lỗi thì in thông báo và giữ nguyên dữ liệu.
7. Quay lại menu chính nếu chưa thoát.
8. Chọn 5 để kết thúc chương trình.