# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str` | 0 => 23 | Sai định dạng/ngoài khoảng: `None`; thừa khoảng trắng: vẫn đọc được |
| `count_by_hour(times)` | `list[str]` | (24 ô đếm, số dòng lỗi) | Dòng lỗi: +1 số lỗi; rỗng: (24 số 0, 0) |
| `peak_hour_message(times)` | `list[str]` | Chuỗi thông báo | Hòa: giờ sớm hơn; giờ 1 chữ số: thêm số 0; không có đơn hợp lệ: `Chưa có đơn hàng hợp lệ. Bỏ qua k dòng lỗi.` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Vì sao 24 ô đếm là đủ? => Vì một ngày 24 giờ 24 ô là đủ r, các chi tiết như phút, thứ tự đơn, .. không a/h đến kqua 

Dùng list chạy thử bên khung_gio.py:

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 1 |
| 20 | 3 |
| 21 | 1 |

## 3. Các bước kiểm tra trong parse_hour

Xóa khoảng trắng hai đầu
Kiểm tra độ dài đúng bằng 5
Kiểm tra ký tự ở vị trí 2 là ":"
Kiểm tra bốn ký tự còn lại đều là chữ số từ 0 đến 9
Đổi phần giờ và phần phút sang số bằng `int()`
Kiểm tra giờ không quá 23 và phút không quá 59 Nếu đạt thì trả về giờ.

Bước nào không đạt thì trả về None

## 4. Mã giả của peak_hour_message

HÀM peak_hour_message(times):
    (counts, invalid) = count_by_hour(times)
    peak = 0
    VỚI hour TỪ 1 ĐẾN 23:
        NẾU counts[hour] > counts[peak]:
            peak = hour
    NẾU counts[peak] == 0:
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    hh = peak viết đủ 2 chữ số
    TRẢ VỀ "Giờ cao điểm: {hh}:00 - {hh}:59 ({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."

## 5. Độ phức tạp

n là số dòng, mỗi dòng được coi là có độ dài bị chặn.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp:

- Thời gian: lưu rồi sắp xếp tốn O(n log n); 24 ô đếm chỉ tốn O(n) vì duyệt danh sách một lần
- Bộ nhớ phụ: lưu tất cả các giờ tốn O(n); 24 ô đếm tốn O(1), không tăng theo số đơn

## 6. Thêm khung giờ vắng nhất

Dùng lại counts, thêm một vòng duyệt 24 ô để tìm ô nhỏ nhất trong các ô khác 0:

quiet = KHÔNG CÓ
VỚI hour TỪ 0 ĐẾN 23:
    NẾU counts[hour] > 0:
        NẾU quiet là KHÔNG CÓ HOẶC counts[hour] < counts[quiet]:
            quiet = hour

- Các giờ không có đơn bị bỏ qua
- Nếu ngang nhau, giữ giờ sớm hơn nhờ so sánh <
- Nếu không có đơn hợp lệ, thông báo như bẫy 5
- Độ phức tạp không đổi: thêm tối đa 24 bước và một biến, nên thời gian vẫn O(n), bộ nhớ phụ vẫn O(1)