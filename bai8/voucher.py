"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.
Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def _is_valid_code(code):
    """Kiểm tra mã gồm đúng 8 ký tự chữ hoặc số và bắt đầu bằng 'LZ'."""
    return len(code) == 8 and code.startswith("LZ") and code.isalnum()


def _parse_value(value_text):
    """Chuyển chuỗi giá trị sang int hợp lệ thuộc VALUES; lỗi thì raise ValueError."""
    raw = str(value_text).strip()
    if not raw.isdigit():
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    val = int(raw)
    if val not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    return val


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    code = str(code_text).strip().upper()
    if not _is_valid_code(code):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    val = _parse_value(value_text)
    new_voucher = [code, val]
    vouchers.append(new_voucher)
    return new_voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for v in vouchers:
        total += v[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    unique_codes = []
    for v in vouchers:
        code = v[0]
        if code not in unique_codes:
            unique_codes.append(code)
    unique_codes.sort()

    duplicates = []
    for code in unique_codes:
        count = 0
        for v in vouchers:
            if v[0] == code:
                count += 1
        if count >= 2:
            duplicates.append((code, count))
    return duplicates


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    if not vouchers:
        return []

    sorted_codes = sorted(v[0] for v in vouchers)

    duplicates = []
    current_code = sorted_codes[0]
    count = 1

    for code in sorted_codes[1:]:
        if code == current_code:
            count += 1
        else:
            if count >= 2:
                duplicates.append((current_code, count))
            current_code = code
            count = 1

    if count >= 2:
        duplicates.append((current_code, count))

    return duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    runs = number if number > 0 else 1
    for n in sizes:
        big_vouchers = make_big_vouchers(n)
        t1 = timeit.timeit(lambda: find_duplicates_v1(big_vouchers), number=runs)
        t2 = timeit.timeit(lambda: find_duplicates_v2(big_vouchers), number=runs)
        ms1 = (t1 / runs) * 1000
        ms2 = (t2 / runs) * 1000
        results.append((n, ms1, ms2))
    return results