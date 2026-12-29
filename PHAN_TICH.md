# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `count_pairs_v1` | List giá, mã giảm giá (int) | Số cặp có tổng bằng mã | List rỗng hoặc không có cặp: trả về 0 |
| `count_pairs_v2` | List giá, mã giảm giá (int) | Số cặp có tổng bằng mã | Không ghép một sản phẩm với chính nó |
| `choose` | Lựa chọn (str) | Hàm đếm tương ứng | Giải pháp phải là 1 hoặc 2 |
| `check_voucher` | Mã giảm giá (str) | Số nguyên từ 1 đến 100000 | Mã giảm giá phải là số nguyên từ 1 đến 100000 |
| `count_many` | Hàm đếm, list giá, chuỗi mã (str) | Danh sách kết quả từng mã | Chưa nhập mã giảm giá nào; Mã thứ k không hợp lệ |

## 2. Luồng chương trình
1. Tạo danh sách giá sản phẩm bằng `make_prices()`.
2. Chọn giải pháp mặc định là giải pháp 2.
3. Hiển thị menu và nhận lựa chọn.
4. Thực hiện chức năng xem giá, chọn giải pháp, đếm mã hoặc đo thời gian.
5. Nếu dữ liệu sai, in thông báo lỗi.
6. Chọn 6 để kết thúc chương trình.


## 3. Hai giải pháp: ý tưởng, hình, mã giả
Giải pháp 1 – Vét cạn
- Dùng hai vòng lặp để xét tất cả cặp vị trí `i < j`.
- Nếu tổng hai giá bằng mã giảm giá thì tăng biến đếm.
- Không ghép một sản phẩm với chính nó.
- Độ phức tạp thời gian: O(n²).

**Mã giả:**
count = 0
for i từ 0 đến n - 1:
    for j từ i + 1 đến n - 1:
        nếu prices[i] + prices[j] == voucher:
            count += 1
trả về count

### Giải pháp 2 – Bảng băm

- Dùng từ điển `seen` lưu số lần xuất hiện của giá đã duyệt.
- Tìm giá còn thiếu bằng `voucher - price`.
- Nếu giá cần tìm có trong từ điển, cộng số lần xuất hiện vào kết quả.
- Cập nhật giá hiện tại vào từ điển sau khi tìm kiếm.
- Độ phức tạp thời gian trung bình: O(n).

**Mã giả:**
seen = {}
count = 0

for price trong prices:
    needed = voucher - price

    nếu needed có trong seen:
        count += seen[needed]

    cập nhật số lần xuất hiện của price trong seen

trả về count

## 4. Chạy tay giải pháp 2 với mã 240

Danh sách giá: `[120, 80, 200, 120, 150, 50, 80, 120, 170, 100]`

| Giá đang xét | Giá cần tìm | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---|---|---:|---:|---|
| 120 | 120 | 0 | 0 | {120: 1} |
| 80 | 160 | 0 | 0 | {120: 1, 80: 1} |
| 200 | 40 | 0 | 0 | {120: 1, 80: 1, 200: 1} |
| 120 | 120 | 1 | 1 | {120: 2, 80: 1, 200: 1} |
| 150 | 90 | 0 | 1 | {120: 2, 80: 1, 200: 1, 150: 1} |
| 50 | 190 | 0 | 1 | {120: 2, 80: 1, 200: 1, 150: 1, 50: 1} |
| 80 | 160 | 0 | 1 | {120: 2, 80: 2, 200: 1, 150: 1, 50: 1} |
| 120 | 120 | 2 | 3 | {120: 3, 80: 2, 200: 1, 150: 1, 50: 1} |
| 170 | 70 | 0 | 3 | {120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1} |
| 100 | 140 | 0 | 3 | {120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1, 100: 1} |

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Phương pháp | Vét cạn | Bảng băm (dict) |
| Số vòng lặp | Hai vòng lặp lồng nhau | Một vòng lặp |
| Độ phức tạp thời gian | O(n²) | O(n) trung bình |
| Bộ nhớ phụ | O(1) | O(n) |
| Hiệu quả khi n lớn | Chậm hơn | Nhanh hơn |

**Số đo thực tế:**
| Số sản phẩm (n) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 500 | 9.28 | 0.09 |
| 1000 | 31.97 | 0.14 |
| 2000 | 128.26 | 0.56 |

**Phiên bản Python, máy đo:** Python 3.14.5, Windows 11.

## 6. Lựa chọn
Chọn **giải pháp 2 – Bảng băm** vì có độ phức tạp thời gian trung bình O(n), chỉ cần duyệt danh sách một lần. Kết quả đo cho thấy giải pháp 2 nhanh hơn đáng kể so với giải pháp 1 khi số lượng sản phẩm tăng.

Mặc dù cần thêm bộ nhớ O(n), giải pháp 2 phù hợp hơn khi xử lý danh sách sản phẩm lớn.