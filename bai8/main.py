"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")

def _format_duplicates(dups):
    """Định dạng danh sách (mã, số lần) thành chuỗi hiển thị."""
    if not dups:
        return "Không có mã trùng."
    parts = [f"{code} ({count} lần)" for code, count in dups]
    return "Mã trùng: " + ", ".join(parts)

def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for idx, v in enumerate(vouchers, start=1):
            print(f"{idx}. {v[0]} | {v[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        k_text = input("Số voucher: ").strip()
        if not k_text.isdigit() or int(k_text) <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương.")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        k = int(k_text)
        recent = vouchers[-k:][::-1]
        for v in recent:
            print(f"{v[0]} | {v[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")

def _add_menu(vouchers):
    """Chức năng 2: nhập mã và giá trị, in kết quả hoặc thông báo lỗi."""
    code_text = input("Mã voucher: ")
    value_text = input("Giá trị (nghìn đồng): ")
    try:
        v = issue(vouchers, code_text, value_text)
        print(f"Đã phát {v[0]} trị giá {v[1]}k. Lô có {len(vouchers)} voucher.")
    except ValueError as err:
        print(f"Lỗi: {err}")

def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()

    if choice == "1":
        print(_format_duplicates(find_duplicates_v1(vouchers)))
    elif choice == "2":
        print(_format_duplicates(find_duplicates_v2(vouchers)))
    else:
        print("Lựa chọn không hợp lệ.")

def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark(SIZES, number=1)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    prev_ms1 = None
    prev_ms2 = None
    for n, ms1, ms2 in rows:
        s1 = f"{ms1:.1f}" if prev_ms1 is None or prev_ms1 <= 0 else f"{ms1:.1f} (x{ms1 / prev_ms1:.1f})"
        s2 = f"{ms2:.1f}" if prev_ms2 is None or prev_ms2 <= 0 else f"{ms2:.1f} (x{ms2 / prev_ms2:.1f})"
        print(f"{n} | {s1} | {s2}")
        prev_ms1 = ms1
        prev_ms2 = ms2

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            _add_menu(vouchers)
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()