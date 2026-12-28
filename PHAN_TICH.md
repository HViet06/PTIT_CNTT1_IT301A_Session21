# Phân tích và thiết kế: tra cứu hàng loạt mã vận đơn

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_strictly_sorted` | `codes`: list các chuỗi | `True` nếu tăng ngặt | `False` nếu sai thứ tự hoặc trùng; list rỗng và một phần tử trả `True` |
| `find_code` | `codes`: list chuỗi tăng ngặt, `code`: chuỗi | Tuple `(vị trí, số bước)` | `(None, số bước)` nếu không tìm thấy; list rỗng trả `(None, 0)` |
| `lookup_report` | `codes`: list chuỗi, `queries`: list chuỗi | List các dòng báo cáo | List sai thứ tự hoặc trùng trả đúng một dòng thông báo; mã rỗng được bỏ qua |

Hàm `normalize` có sẵn thực hiện loại bỏ khoảng trắng hai đầu và chuyển mã thành chữ hoa.

Ví dụ:

```python
normalize(" gh10021 ") 
# "GH10021"
```

## 2. Giải thuật find_code và lưu đồ

### Các bước thực hiện

- B1: Khởi tạo `left = 0`, `right = len(codes) - 1`, `steps = 0`.
- B2: Kiểm tra điều kiện `left <= right`. Nếu sai, trả về `(None, steps)`.
- B3: Tính vị trí giữa `mid = (left + right) // 2`.
- B4: Tăng biến `steps` lên 1 vì vừa xét `codes[mid]`.
- B5: Nếu `codes[mid] == code`, trả về `(mid, steps)`.
- B6: Nếu `codes[mid] < code`, tìm ở nửa bên phải bằng cách cập nhật `left = mid + 1`.
- B7: Nếu `codes[mid] > code`, tìm ở nửa bên trái bằng cách cập nhật `right = mid - 1`.
- B8: Quay lại B2 cho đến khi tìm thấy hoặc hết phạm vi tìm kiếm.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo left, right, steps]
    B --> C{left <= right?}
    C -- Không --> D[Trả về None, steps]
    C -- Có --> E[Tính mid]
    E --> F[Tăng steps]
    F --> G{codes[mid] == code?}
    G -- Có --> H[Trả về mid, steps]
    G -- Không --> I{codes[mid] < code?}
    I -- Có --> J[left = mid + 1]
    I -- Không --> K[right = mid - 1]
    J --> C
    K --> C
    D --> L([Kết thúc])
    H --> L
```

## 3. Chạy tay tra GH10230

Dữ liệu:

```python
codes = [
    "GH10021", "GH10047", "GH10052", "GH10088",
    "GH10113", "GH10160", "GH10194", "GH10230"
]
```

Tìm mã `GH10230`:

| Bước | left | right | mid | codes[mid] | Kết quả |
|---|---:|---:|---:|---|---|
| 1 | 0 | 7 | 3 | GH10088 | Nhỏ hơn, tìm bên phải |
| 2 | 4 | 7 | 5 | GH10160 | Nhỏ hơn, tìm bên phải |
| 3 | 6 | 7 | 6 | GH10194 | Nhỏ hơn, tìm bên phải |
| 4 | 7 | 7 | 7 | GH10230 | Tìm thấy |

Kết quả:

```python
(7, 4)
```

Mã nằm ở vị trí 7 và cần 4 bước tìm kiếm nhị phân.

## 4. Kiểm tra thứ tự một lần hay từng lượt

Nên kiểm tra thứ tự một lần khi nạp dữ liệu vì tìm kiếm nhị phân chỉ hoạt động chính xác khi list tăng ngặt.

Gọi:
- n: số mã vận đơn.
- q: số lượt tra cứu.

**Cách 1: Kiểm tra một lần khi nạp**

- Kiểm tra thứ tự: O(n).
- Mỗi lượt tìm kiếm: O(log n).
- Tổng: O(n + q log n).

**Cách 2: Kiểm tra thứ tự trong từng lượt**

- Mỗi lượt kiểm tra: O(n).
- Mỗi lượt tìm kiếm: O(log n).
- Tổng: O(q × n + q log n).

Với 100.000 mã và 10.000 lượt tra, cách 1 tiết kiệm rất nhiều thời gian.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Tra `GH10088` trong CODES | Vị trí 3, 1 bước | Đạt |
| Tra ` gh10021 ` trong CODES | Vị trí 0, 3 bước | Đạt |
| List `["GH10047", "GH10021"]` | Thông báo list chưa xếp | Đạt |
| List `["GH10021", "GH10021"]` | Thông báo list chưa xếp | Đạt |
| List rỗng, tra `GH10021` | Không có, 0 bước | Đạt |
| Tra danh sách rỗng | Tổng 0 lượt, 0 bước | Đạt |
| Tra mã lớn nhất `GH10230` | Vị trí 7, 4 bước | Đạt |
| Tra mã nhỏ hơn mọi mã | Không có, 3 bước | Đạt |
| Tra chuỗi chỉ có khoảng trắng | `(trống): bỏ qua` | Đạt |
| 100.000 mã, 10.000 lượt | Hoàn thành dưới 2 giây, tối đa 17 bước/lượt | Đạt |

### Kiểm tra kịch bản chính

Kết quả:

```text
GH10088: vị trí 3, 1 bước
GH10021: vị trí 0, 3 bước
GH10230: vị trí 7, 4 bước
GH10100: không có, 3 bước
(trống): bỏ qua
Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự
```

### Kiểm tra dữ liệu lớn

Thử nghiệm với 100.000 mã và 10.000 lượt tra:

- Thời gian đo trong môi trường Python: khoảng 0,032 giây.
- Số dòng báo cáo: 10.001.
- Số bước nhị phân lớn nhất mỗi lượt: 17.
- Tổng bước nhị phân: 159.565.
- Tổng bước tuần tự giả lập: 637.790.088.

Kết quả đạt yêu cầu về thời gian và số bước.

## 6. Độ phức tạp

Gọi n là số mã và q là số lượt tra.

| Công việc | Độ phức tạp |
|---|---|
| Kiểm tra list tăng ngặt | O(n) |
| Một lần tìm kiếm nhị phân | O(log n) |
| q lượt tìm kiếm | O(q log n) |
| Chuẩn hóa và tạo báo cáo | O(q) |
| Tổng thời gian | O(n + q log n) |
| Bộ nhớ phụ | O(q) |

### So sánh tổng số bước khi n = 100.000, q = 10.000

**Tìm kiếm nhị phân:**

Mỗi lượt tối đa khoảng 17 bước.

```text
10.000 × 17 = 170.000 bước
```

**Tìm kiếm tuần tự:**

Trường hợp xấu nhất mỗi lượt phải xét 100.000 mã.

```text
10.000 × 100.000 = 1.000.000.000 bước
```

Tìm kiếm nhị phân giảm đáng kể số lần so sánh so với tìm kiếm tuần tự.

### Kết luận

Giải pháp sử dụng kiểm tra thứ tự tăng ngặt một lần trước khi tra cứu, sau đó tìm kiếm nhị phân có đếm bước cho từng mã.

Cách làm này phát hiện dữ liệu sai thứ tự hoặc trùng mã, xử lý được mã rỗng và mã không tồn tại, đồng thời đảm bảo hiệu suất khi đối soát hàng nghìn lượt tra cứu.