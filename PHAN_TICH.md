# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp dữ liệu sai |
|---|---|---|---|
| 1. Xem danh sách | Chọn `1` (toàn bộ), `2` (k người đầu) hoặc `3` (k người cuối); với lựa chọn 2/3 nhập thêm k là số nguyên dương | In từng hành khách theo số thứ tự. Xem toàn bộ có thêm `Tổng: <n> hành khách`. Xem đầu/cuối in tối đa k người; nếu k lớn hơn số người thì in tất cả | k là `0`, số âm, số thập phân, chữ hoặc để trống: in `Lỗi: Số hành khách phải là số nguyên dương`. Lựa chọn menu phụ không thuộc 1-3: in `Lựa chọn không hợp lệ.` |
| 2. Check-in | Mã đặt chỗ, họ tên, hành lý ký gửi (kg) | Chuẩn hóa mã thành chữ hoa, kiểm tra dữ liệu, chèn đúng vị trí tăng dần và in `Đã check-in <mã> ở vị trí <i>/<n>.` | Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`; mã trùng: `Lỗi: Mã đặt chỗ <MÃ> đã check-in`; tên trống: `Lỗi: Họ tên không được để trống`; hành lý không phải số nguyên từ 0 đến 40: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Danh sách giữ nguyên khi có lỗi |
| 3. Tra cứu | Chọn `1` tìm tuần tự hoặc `2` tìm có dừng sớm; nhập mã đặt chỗ | In hành khách tìm thấy hoặc `không có <mã>`, kèm số lần so sánh mã | Mã sai định dạng được báo `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. Lựa chọn menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4. Thống kê hành lý | Không cần nhập | In `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số> hành khách.` | Danh sách rỗng cho kết quả 0 kg và 0 hành khách vượt mức |
| Menu chính | Chọn số từ 1 đến 5 | Gọi chức năng tương ứng; chọn 5 in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và kết thúc | Mọi lựa chọn khác, kể cả chữ, số ngoài phạm vi, số thập phân hoặc Enter: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

1. Gọi `make_passengers()` để lấy bản sao danh sách 6 hành khách mẫu đã được sắp tăng dần theo mã.
2. In menu chính và nhận lựa chọn. Nếu lựa chọn không phải 1-5 thì báo lỗi và quay lại menu.
3. Với chức năng xem danh sách, hiện menu phụ. Chọn toàn bộ thì in tất cả và tổng số hành khách; chọn k người đầu/cuối thì kiểm tra k bằng `parse_count()` rồi lấy lát cắt tương ứng. Các thao tác xem không sửa danh sách gốc.
4. Với chức năng check-in, lần lượt chuẩn hóa và kiểm tra mã, kiểm tra mã trùng, họ tên và hành lý. Chỉ sau khi tất cả hợp lệ mới tìm vị trí chèn và thêm hành khách vào danh sách.
5. Với chức năng tra cứu, chuẩn hóa mã rồi chạy một trong hai thuật toán. Cả hai trả về hành khách (hoặc `None`) cùng số lần so sánh mã.
6. Với chức năng thống kê, duyệt danh sách một lần, cộng tổng kg và đếm hành khách có hành lý lớn hơn 20 kg.
7. Lặp lại menu cho đến khi người dùng chọn 5.

Mã giả cho check-in:

```text
Nhận mã, họ tên, số kg
Chuẩn hóa và kiểm tra định dạng mã
Nếu mã đã có: báo lỗi và kết thúc thao tác
Nếu họ tên trống: báo lỗi và kết thúc thao tác
Chuyển số kg thành số nguyên; nếu ngoài 0..40 hoặc không hợp lệ: báo lỗi
Tìm vị trí đầu tiên có mã lớn hơn mã mới
Chèn hành khách tại vị trí đó
In vị trí và tổng số hành khách mới
```

## 3. Số lần so sánh của hai cách tìm

Danh sách mẫu theo thứ tự: `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`.

| Mã cần tìm | Tìm tuần tự | Tìm có dừng sớm |
|---|---:|---:|
| `DN452` | 4 | 4 |
| `CA000` | 6 | 3 |
| `AA000` | 6 | 1 |
| `ZZ999` | 6 | 6 |

- Với `DN452`, cả hai cách đều tìm thấy ở phần tử thứ 4 nên cùng cần 4 lần so sánh.
- Với `CA000`, mã nằm giữa `BK207` và `CK310` nhưng không có trong danh sách. Tìm tuần tự phải xét cả 6 người; tìm có dừng sớm dừng tại `CK310`, cần 3 lần.
- Với `AA000`, ngay mã đầu tiên `AB123` đã lớn hơn mã cần tìm nên có thể dừng sau 1 lần so sánh.
- Với `ZZ999`, mã cần tìm lớn hơn mọi mã trong danh sách nên cả hai cách đều phải xét đủ 6 người.

Tìm có dừng sớm có lợi khi mã không tồn tại và nhỏ hơn một mã đang có trong danh sách; nó dừng ngay khi gặp mã đầu tiên lớn hơn mã cần tìm. Nếu tìm thấy mã ở vị trí i thì cả hai cách đều cần i lần so sánh. Nếu mã lớn hơn tất cả mã trong danh sách thì cả hai đều cần n lần.

Cả tìm tuần tự và tìm có dừng sớm đều có Big-O thời gian xấu nhất là **O(n)**. Tìm tuần tự tốt nhất O(1), xấu nhất O(n). Tìm có dừng sớm tốt nhất O(1), xấu nhất O(n); ưu điểm là có thể dừng sớm ở một số trường hợp không tìm thấy.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

Khi check-in, chương trình cần tìm vị trí chèn bằng cách duyệt từ đầu danh sách. Trường hợp xấu nhất phải so sánh với n mã, tức O(n). Sau đó, thao tác chèn vào list có thể phải dịch chuyển tối đa n phần tử để tạo chỗ trống, cũng tốn O(n). Tổng thời gian check-in trong trường hợp xấu nhất là **O(n) + O(n) = O(n)**. Nếu chèn cuối danh sách thì không phải dịch chuyển phần tử; nếu chèn đầu danh sách thì phải dịch chuyển tối đa n phần tử.

Hàm `baggage_stats()` chỉ giữ hai biến đếm `total_kg` và `over_limit`, rồi cập nhật chúng khi duyệt từng hành khách. Hàm không tạo danh sách mới hay cấu trúc dữ liệu phụ phụ thuộc vào số hành khách, vì vậy thời gian là **O(n)** và bộ nhớ phụ là **O(1)**.

## 5. Big-O thời gian của các chức năng

| Chức năng | Big-O thời gian | Giải thích |
|---|---|---|
| 1. Xem danh sách | O(n) khi xem toàn bộ; O(k) khi xem k người đầu/cuối | In đúng số hành khách được yêu cầu. Nếu k lớn hơn n thì in n người |
| 2. Check-in | O(n) | Tìm mã trùng/vị trí chèn và có thể dịch chuyển tối đa n phần tử khi chèn |
| 3. Tra cứu | O(n) xấu nhất | Mỗi cách tìm có thể phải xét toàn bộ n hành khách; dừng sớm chỉ cải thiện một số trường hợp |
| 4. Thống kê hành lý | O(n) | Duyệt một lần qua danh sách để tính tổng và đếm người vượt mức |
