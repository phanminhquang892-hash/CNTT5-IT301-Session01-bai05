# Phân tích báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | buyers, min_orders | Kết quả đúng | Mã AI | Đúng / Sai | Hai hàm sau sửa |
|---|---|---|---|---|---|
| 1 | [KH01], 1 | [KH01] | [] | Sai | [KH01] |
| 2 | ["kh01 ", KH01], 1 | [KH01] | [] | Sai | [KH01] |
| 3 | [KH09, KH09, KH02, KH02], 1 | [KH02, KH09] | [KH09, KH02] | Sai | [KH02, KH09] |
| 4 | [], 2 | [] | [] | Đúng | [] |
| 5 | [KH01, KH02], 2 | [] | [] | Đúng | [] |
| 6 | [KH01, KH01, KH01], 2 | [KH01] | [KH01] | Đúng | [KH01] |

## 2. Các lỗi

| Lỗi | Bộ thử | Dòng gây lỗi | Nguyên nhân |
|---|---|---|---|
| Sai ngưỡng | 1 | count(b) > min_orders | Thiếu dấu bằng |
| Sai mã | 2 | count(b) | Chưa chuẩn hóa mã |
| Sai thứ tự | 3 | return result | Chưa sắp xếp |

### Chạy tay lỗi 1

| Mã | Số đơn | Kết quả |
|---|---|---|
| KH01 | 1 | 1 > 1 sai, bỏ qua |

### Chạy tay lỗi 2

| Mã | Số đơn theo mã gốc | Kết quả |
|---|---|---|
| kh01 có dấu cách cuối | 1 | Bỏ qua |
| KH01 | 1 | Bỏ qua |

Hai mã cùng một khách nhưng bị đếm riêng, kể cả khi sửa dấu >= thì vẫn chưa chuẩn hóa kết quả

### Chạy tay lỗi 3

| Lượt | Mã | result |
|---|---|---|
| 1 | KH09 | [KH09] |
| 2 | KH09 | [KH09] |
| 3 | KH02 | [KH09, KH02] |
| 4 | KH02 | [KH09, KH02] |

## 3. Độ phức tạp mã AI

- count chạy n lần, mỗi lần xét n phần tử, tổng n²
- Với n khách khác nhau và ngưỡng từ 1 trở lên, in result không chạy vì điều kiện > sai
- Thời gian O(n²), bộ nhớ phụ O(1) nếu không tính list kết quả, list kết quả có thể chiếm O(n)
- Đo 50000 đơn của 25000 khách, ngưỡng 2: mã AI mất 29,255 giây

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần | Quyết định | Lý do |
|---|---|---|
| for b in buyers | Giữ | Duyệt từng mã |
| count(b) > min_orders | Sửa | Dùng >= và chuẩn hóa mã trước |
| b not in result và append | Giữ | Không thêm trùng |
| return result | Sửa | Sắp xếp tăng dần |
| O(n), bộ nhớ O(1) | Loại bỏ | count phải duyệt lại danh sách |

## 5. Giải pháp thứ hai

Chuẩn hóa và sắp xếp mã để các mã giống nhau nằm cạnh nhau, sau đó đếm từng nhóm

Mã giả

```
Chuẩn hóa và sắp xếp danh sách
Duyệt từng nhóm mã giống nhau
Nếu số đơn đủ ngưỡng thì thêm mã vào kết quả
Trả về kết quả
```

| Tiêu chí | Hàm đã sửa | Hàm nhanh |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Đo 50000 đơn | Chưa đo xong trong giới hạn chạy | Xem kết quả đo bên dưới |
| Dễ đọc | Dễ | Dễ |
| 100 đơn / 50000 đơn | Hợp với 100 đơn | Hợp với cả hai |

Chọn hàm nhanh cho báo cáo quý vì không phải đếm lại toàn bộ danh sách nhiều lần

Hàm nhanh mất 0.023 giây trên Python 3.13.5, Linux x86_64
