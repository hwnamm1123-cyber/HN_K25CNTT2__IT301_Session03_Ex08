# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô voucher (1 toàn bộ, 2 k gần nhất) | - Cách xem: `str` (`"1"` hoặc `"2"`).<br>- `k`: `str` chuyển sang `int > 0`. | - Cách 1: Danh sách đánh số `<stt> <mã> \| <giá trị>k` và dòng `Tổng: <n> voucher, giá trị <tổng>k`.<br>- Cách 2: `<mã> \| <giá trị>k` theo thứ tự mới nhất trước. | - Lô rỗng: `Lô voucher đang trống`<br>- `k` không nguyên dương: `Lỗi: Số voucher phải là số nguyên dương`<br>- Menu phụ sai: `Lựa chọn không hợp lệ` |
| 2. Phát thêm voucher | - Mã voucher: `str` (chuẩn hóa `.strip().upper()`).<br>- Giá trị: `str` thuộc `10, 20, 50, 100` | - `Đã phát <mã> trị giá <giá trị>k. Lô có <n> voucher` | - Mã sai định dạng: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`<br>- Giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` |
| 3. Kiểm tra mã trùng (1 Giải pháp 1, 2 Giải pháp 2) | - Lựa chọn giải pháp: `str` (`"1"` hoặc `"2"`). | - `Mã trùng: <mã1> (<k1> lần), <mã2> (<k2> lần)` theo mã tăng dần. | - Không có mã trùng: `Không có mã trùng`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4. Đo so sánh hai giải pháp | - Không nhập thêm tham số. | - Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 1000, 2000, 4000`. | - Không có bẫy nhập liệu. |
| 5. Thoát & Menu chính | - Lựa chọn menu chính: `str` (`"1"`–`"5"`). | - Chọn `5`: `Đã khóa lô voucher. Tạm biệt!` và kết thúc. | - Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5` |

## 2. Luồng chương trình

1. Khởi tạo lô voucher từ `make_vouchers()` và lặp vô hạn qua `show_menu()`
2. Đọc lựa chọn menu chính (`1`–`5`):
   - `1`: Gọi `view_menu(vouchers)` -> chọn `1` in toàn bộ + tổng; chọn `2` kiểm tra `k` nguyên dương và in `k` mục cuối đảo ngược
   - `2`: Nhập mã và giá trị, gọi `issue(...)` (không dùng `dict`/`set`/`collections`); bắt `ValueError` và in `Lỗi: ...` nếu dữ liệu sai
   - `3`: Gọi `duplicate_menu(vouchers)` -> chọn `1` chạy `find_duplicates_v1`, chọn `2` chạy `find_duplicates_v2`, in kết quả mà không sửa `vouchers`
   - `4`: Gọi `benchmark_menu()` chạy `benchmark((1000, 2000, 4000))` và in bảng thời gian
   - `5`: In `Đã khóa lô voucher. Tạm biệt!` và thoát vòng lặp
   - Khác: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1 (Dò đếm từng mã duy nhất — `O(n^2)`)
- **Ý tưởng:** Lấy danh sách các mã xuất hiện ít nhất một lần (dùng `list` kiểm tra `in`), sắp xếp tăng dần; sau đó với từng mã, duyệt lại toàn bộ `vouchers` để đếm số lần xuất hiện và giữ các mã có số lần `>= 2`
- **Minh họa trên lô mẫu (`7` voucher):** Các mã duy nhất sau khi sắp xếp là `["LZ1X5W6D", "LZ3M9P0B", "LZ7T4R2C", "LZ8K2Q1A"]`. Quét cả 7 phần tử cho từng mã: `LZ3M9P0B` đếm được `2`, `LZ8K2Q1A` đếm được `3`, các mã khác `< 2` -> trả về `[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`
- **Mã giả:**
  ```text
  unique = []
  for v in vouchers:
      if v[0] not in unique: unique.append(v[0])
  sort(unique)
  res = []
  for code in unique:
      cnt = count occurrences of code in vouchers
      if cnt >= 2: res.append((code, cnt))
  return res