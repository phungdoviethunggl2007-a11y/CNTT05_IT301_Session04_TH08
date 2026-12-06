
"""Nghiệp vụ gợi ý combo trong ngân sách cho quán Cơm Tấm Phúc Lộc Thọ trên GrabFood."""
import timeit

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000],
    ["CT02", "Cơm tấm sườn bì chả", 69000],
    ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000],
    ["CT05", "Chả trứng thêm", 15000],
    ["CT06", "Nước sâm", 18000],
    ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> 99.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Kiểm tra ngân sách."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Giải pháp 1: Liệt kê tất cả tập món bằng đệ quy."""
    def recursive(index, total):
        if index == len(prices):
            if 0 < total <= budget:
                return 1
            return 0
        # Xét trường hợp không chọn món hiện tại
        skip = recursive(index + 1, total)
        # Xét trường hợp chọn món hiện tại
        choose = recursive(index + 1, total + prices[index])
        return skip + choose
    return recursive(0, 0)

def count_combos_v2(prices, budget):
    """Giải pháp 2: Đệ quy quay lui, cắt nhánh khi vượt ngân sách."""
    def recursive(index, total):
        if total > budget:
            return 0
        if index == len(prices):
            return 1 if total > 0 else 0
        # Không chọn món hiện tại
        skip = recursive(index + 1, total)
        # Chọn món hiện tại
        choose = recursive(index + 1, total + prices[index])
        return skip + choose
    return recursive(0, 0)


def best_combo(menu, budget):
    """Tìm combo tốt nhất theo ngân sách và quy tắc ưu tiên."""

    best_items = []
    best_total = 0
    def recursive(index, selected, total):
        nonlocal best_items, best_total

        if total > budget:
            return
        if index == len(menu):
            if total == 0:
                return
            better = (
                total > best_total
                or (
                    total == best_total
                    and len(selected) < len(best_items)
                )
                or (
                    total == best_total
                    and len(selected) == len(best_items)
                    and tuple(selected) < tuple(best_items)
                )
            )
            if better:
                best_total = total
                best_items = selected[:]

            return

        # Không chọn món hiện tại
        recursive(index + 1, selected, total)
        # Chọn món hiện tại
        selected.append(index)
        recursive(index + 1, selected, total + menu[index][2])
        selected.pop()
    recursive(0, [], 0)

    return [menu[i] for i in best_items]


def benchmark(sizes, budget=150000, number=1):
    """Đo thời gian chạy của hai giải pháp bằng timeit."""
    results = []
    for n in sizes:
        prices = make_big_prices(n)
        time_v1 = timeit.timeit(
            lambda: count_combos_v1(prices, budget),
            number=number
        ) * 1000
        time_v2 = timeit.timeit(
            lambda: count_combos_v2(prices, budget),
            number=number
        ) * 1000
        results.append((n, time_v1, time_v2))

    return results
