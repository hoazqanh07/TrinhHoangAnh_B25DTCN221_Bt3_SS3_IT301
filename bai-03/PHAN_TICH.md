# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | `chon` (`str`: `"1"`, `"2"`, `"3"`)<br>`k` (`int > 0`, nếu chọn `"2"`, `"3"`) | `1`: in hết + `Tổng: <n> hành khách`<br>`2`: in `k` người đầu (`k > n` in hết)<br>`3`: in `k` người cuối (`k > n` in hết) | `k` sai: `Lỗi: Số hành khách phải là số nguyên dương.` |
| 2 (Check-in) | `ma` (`str`), `ten` (`str`), `kg` (`int`) | Chèn giữ thứ tự tăng dần, in:<br>`Đã check-in <mã> ở vị trí <i>/<n>.` | Mã sai: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.`<br>Trùng: `Lỗi: Mã đặt chỗ <mã> đã check-in.`<br>Tên trống: `Lỗi: Họ tên không được để trống.`<br>Hành lý sai: `Lỗi: Hành lý ký gửi phải là số nguyên từ 0 đến 40.` |
| 3 (2 cách tìm) | `chon` (`str`: `"1"`, `"2"`), `ma` (`str`) | Thấy: `<Cách tìm>: <mã> \| <tên> \| <kg> kg (so sánh <c> mã).`<br>Không thấy: `<Cách tìm>: không có <mã> (so sánh <c> mã).` | Mã sai: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.` |
| 4 (Thống kê) | Không có | Tổng kg hành lý và số khách > `20` kg | Không có |
| Menu chính, menu phụ | Menu chính: `str` (`"1"`..`"5"`)<br>Menu phụ: `str` (`"1"`..`"3"` hoặc `"1"`..`"2"`) | `1`..`4`: chạy chức năng<br>`5`: `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình
1. Gọi `make_passengers()` lấy 6 khách mẫu.
2. Vòng lặp `while True`: in menu chính (`1`–`5`), nhập lựa chọn:
   - `"1"`: In menu phụ (`1`–`3`). Nhập sai báo lỗi. Chọn `"2"` hoặc `"3"` thì nhập thêm `k` (kiểm tra nguyên dương), rồi in lát cắt tương ứng.
   - `"2"`: Nhập mã (chuẩn hóa in hoa, kiểm tra 2 chữ + 3 số, kiểm tra trùng), nhập tên (không rỗng), nhập kg (số nguyên `0..40`). Sai bước nào báo lỗi và quay lại menu luôn; đúng hết thì chèn đúng vị trí tăng dần và in `i/n`.
   - `"3"`: In menu phụ (`1`–`2`). Nhập sai báo lỗi. Nhập mã (kiểm tra định dạng), gọi hàm tìm tương ứng rồi in kết quả kèm số lần so sánh.
   - `"4"`: Duyệt list tính tổng kg và đếm khách > `20` kg rồi in ra.
   - `"5"`: In lời chào và `break` thoát chương trình.
   - Khác: Báo lỗi nhập `1`–`5` rồi lặp lại.
## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| `DN452` | 4 | 4 |
| `CA000` | 6 | 3 |
| `AA000` | 6 | 1 |
| `ZZ999` | 6 | 6 |

Nhận xét và Big-O:
-Dừng sớm lợi hơn khi mã không có trong danh sách và nhỏ hơn mã cuối (`CA000` giảm 3 bước, `AA000` giảm 5 bước).
- Không lợi hơn khi mã có tồn tại (`DN452`) hoặc không có nhưng lớn hơn mọi mã (`ZZ999`).
- Big-O xấu nhất: cả 2 cách đều là `O(n)`.
## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê
Chi phí check-in: `O(n)`. Tốn tối đa `n` bước duyệt tìm chỗ chèn và `n` bước dời các phần tử phía sau sang phải khi `insert` (xấu nhất là chèn vào đầu danh sách).
- Bộ nhớ phụ của thống kê: `O(1)` vì chỉ dùng 2 biến đếm cộng dồn trực tiếp khi duyệt, không tạo thêm `list` nào khác.