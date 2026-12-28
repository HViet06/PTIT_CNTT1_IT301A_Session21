from bisect import bisect_left

def load_times(kho_a, kho_b):
    ds = kho_a + kho_b
    ds.sort()
    return ds

def count_in_window(ds, start, end):
    if start > end:
        return "Khung giờ không hợp lệ: " + start + " - " + end
    a = bisect_left(ds, start)
    b = bisect_left(ds, end)
    return b - a


kho_a = ["07:05", "07:40", "08:00", "09:15", "10:00"]
kho_b = ["07:30", "08:00", "08:45", "10:00", "11:20"]
ds = load_times(kho_a, kho_b)
print("Giờ tạo đơn:", ds)

cac_khung = [
    ("07:00", "08:00"),
    ("08:00", "10:00"),
    ("10:00", "12:00")
]
tong = 0
for start, end in cac_khung:
    so_don = count_in_window(ds, start, end)
    tong += so_don
    print(start, "-", end, ":", so_don, "đơn")

print("Cộng ba khung:", tong, "/", len(ds))
print(count_in_window(ds, "10:00", "08:00"))
