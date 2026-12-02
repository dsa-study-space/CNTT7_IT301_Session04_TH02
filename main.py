"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)

    value = int(text)
    if not (low <= value <= high):
        raise ValueError(message)

    return value


def input_account_info():
    """Chức năng 1: nhập tiền gửi và lãi suất hợp lệ, trả về (principal, rate_bp) hoặc None nếu lỗi."""
    try:
        principal = parse_money(input("Tiền gửi (đồng): "))
        rate_bp = parse_rate(input("Lãi suất (%/năm): "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return None

    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
    return principal, rate_bp


def handle_balance(principal, rate_bp):
    """Chức năng 2: tính số dư sau n tháng (1-600)."""
    try:
        months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    result = balance_after(principal, rate_bp, months)
    print(f"Sau {months} tháng: {money(result)}")


def handle_target(principal, rate_bp):
    """Chức năng 3: tính số tháng để đạt số tiền mục tiêu."""
    try:
        target = parse_money(input("Số tiền mục tiêu (đồng): "))
        months = months_to_reach(principal, rate_bp, target)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Cần {months} tháng để đạt {money(target)}.")


def handle_yearly_table(principal, rate_bp):
    """Chức năng 4: in bảng số dư cuối mỗi năm (1-50 năm)."""
    try:
        years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    balances = yearly_table(principal, rate_bp, years)
    for year_idx, bal in enumerate(balances, start=1):
        print(f"Năm {year_idx}: {money(bal)}")


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            info = input_account_info()
            if info is not None:
                principal, rate_bp = info
        elif choice in ("2", "3", "4"):
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            elif choice == "2":
                handle_balance(principal, rate_bp)
            elif choice == "3":
                handle_target(principal, rate_bp)
            else:
                handle_yearly_table(principal, rate_bp)
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
