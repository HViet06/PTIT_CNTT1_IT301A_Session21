# Phân tích lỗi: báo cáo số đơn theo khung giờ

## 1. List gộp của mã hiện tại

Mã cũ sử dụng `kho_a + kho_b`, chỉ nối hai list mà không sắp xếp lại.

List `times` nhận được:

```python
['07:05', '07:40', '08:00', '09:15', '10:00',
 '07:30', '08:00', '08:45', '10:00', '11:20']
```

Cặp phần tử liền kề đầu tiên vi phạm thứ tự tăng dần là:

```python
'10:00' > '07:30'
```

Vì vậy, list kết quả không còn được sắp xếp tăng dần.

## 2. Vị trí chèn trên list chưa xếp

Trên list chưa sắp xếp:

```python
bisect_left(times, "08:00") = 6
```

Trên list đã sắp xếp đúng:

```python
bisect_left(times, "08:00") = 3
```

Giải thích:

- List chưa sắp xếp có vị trí chèn trả về là 6 do thuật toán tìm kiếm nhị phân giả định dữ liệu đã tăng dần.
- Kết quả 6 không phải số đơn trước 08:00 vì list không thỏa mãn điều kiện đầu vào của `bisect`.
- List đã sắp xếp có đúng 3 đơn trước 08:00 nên kết quả là 3.

Do đó, không được sử dụng `bisect` trên list chưa sắp xếp.

## 3. Ngày chỉ có một kho

Khi chỉ có một kho gửi đơn, hàm `load_times` trả về list gồm dữ liệu của kho đó.

Vì đề bài đảm bảo mỗi list đầu vào đã được sắp xếp tăng dần nên thứ tự vẫn đúng.

Lỗi chỉ xuất hiện khi nối hai list đã sắp xếp nhưng không sắp xếp lại toàn bộ kết quả.

## 4. Lỗi đếm trùng ở biên

Sau khi sửa `load_times`, list đã tăng dần:

```python
['07:05', '07:30', '07:40', '08:00', '08:00',
 '08:45', '09:15', '10:00', '10:00', '11:20']
```

Bảng kết quả:

| Giờ | bisect_left | bisect_right |
|---|---:|---:|
| 08:00 | 3 | 5 |
| 10:00 | 7 | 9 |
| 12:00 | 10 | 10 |

Dòng gây ra lỗi đếm trùng trong mã cũ:

```python
return bisect_right(times, end) - bisect_left(times, start)
```

Mã này sử dụng `bisect_right` ở biên kết thúc nên tính cả những đơn có giờ bằng `end`.

Khi các khung liền nhau, đơn đúng tại thời điểm kết thúc bị tính thêm vào khung trước.

## 5. Quy ước [start, end) và hàm bisect

Khung `[start, end)` có nghĩa là:

- Bao gồm đơn có giờ bằng `start`.
- Không bao gồm đơn có giờ bằng `end`.

Vì vậy, cần sử dụng `bisect_left` cho cả hai biên:

```python
bisect_left(times, end) - bisect_left(times, start)
```

Nếu quy ước đổi thành `[start, end]`, cần sử dụng:

```python
bisect_right(times, end) - bisect_left(times, start)
```

## 6. Gộp bằng sorted hay merge

Có hai cách gộp hai list đã được sắp xếp:

**Cách 1: Sử dụng sorted**

```python
return sorted(kho_a + kho_b)
```

- Nối hai list có tổng N phần tử: O(N).
- Sắp xếp lại toàn bộ: O(N log N).
- Tổng độ phức tạp: O(N log N).

**Cách 2: Sử dụng merge**

Dùng thuật toán merge của Merge Sort để lần lượt so sánh phần tử đầu của hai list và đưa phần tử nhỏ hơn vào kết quả.

- Mỗi phần tử được duyệt một lần.
- Độ phức tạp thời gian: O(n + m).
- Độ phức tạp bộ nhớ: O(n + m) nếu tạo list kết quả mới.

Với hai list đã được sắp xếp, merge hiệu quả hơn sorted.

## 7. Độ phức tạp

Hàm `count_in_window` sử dụng hai lần tìm kiếm nhị phân:

```python
bisect_left(times, end) - bisect_left(times, start)
```

Mỗi lần tìm kiếm có độ phức tạp O(log n).

Vì vậy:

- Thời gian: O(log n).
- Bộ nhớ phụ: O(1).

Không cần duyệt từng đơn hàng để đếm.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Khung rỗng `[08:00, 08:00)` với list có 10 đơn | 0 | 0 |
| Khung sai `[10:00, 08:00)` | `Khung giờ không hợp lệ: 10:00 - 08:00` | `Khung giờ không hợp lệ: 10:00 - 08:00` |
| List rỗng, khung `[07:00, 12:00)` | 0 | 0 |
| Hai khung liền nhau `[07:00, 09:00)` và `[09:00, 12:00)` | Tổng bằng 10 | 10 |
| Giờ trùng đúng biên 08:00 và 10:00 | Khung trước không tính giờ kết thúc; khung sau tính giờ bắt đầu | 3, 4, 3 |

### Kết luận

Nguyên nhân lỗi là hàm `load_times` chỉ nối hai list mà không sắp xếp lại, khiến `bisect` hoạt động sai. Ngoài ra, hàm `count_in_window` sử dụng `bisect_right` ở biên kết thúc nên đếm trùng đơn hàng tại thời điểm giao nhau.

Sau khi sửa, dữ liệu được sắp xếp tăng dần và sử dụng `bisect_left` cho cả hai biên, báo cáo đảm bảo không đếm trùng hoặc bỏ sót đơn hàng.