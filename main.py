"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""
from check_in import (make_passengers, format_passenger, normalize_code, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, BAGGAGE_LIMIT)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng có số thứ tự."""
    for index, passenger in enumerate(passengers, start=1):
        print(f"{index}. {format_passenger(passenger)}")


def view_menu(passengers):
    """Menu phụ xem toàn bộ, k người đầu hoặc k người cuối."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif choice in ("2", "3"):
        count_text = input("Số hành khách: ")
        try:
            count = parse_count(count_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return

        if choice == "2":
            selected = first_k(passengers, count)
        else:
            selected = last_k(passengers, count)
        print_list(selected)
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Nhập thông tin và check-in; lỗi không làm thay đổi danh sách."""
    code_text = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý ký gửi (kg): ")

    try:
        position = check_in(passengers, code_text, name, kg_text)
        code = normalize_code(code_text)
        print(f"Đã check-in {code} ở vị trí {position}/{len(passengers)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(passengers):
    """Menu phụ tìm tuần tự hoặc tìm có dừng sớm."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code_text = input("Mã đặt chỗ: ")

    try:
        code = normalize_code(code_text)
        if choice == "1":
            passenger, comparisons = find_linear(passengers, code)
            method = "Tìm tuần tự"
        else:
            passenger, comparisons = find_early_stop(passengers, code)
            method = "Tìm có dừng sớm"
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if passenger is None:
        print(f"{method}: không có {code} (so sánh {comparisons} mã).")
    else:
        print(f"{method}: {format_passenger(passenger)} (so sánh {comparisons} mã).")


def main():
    """Vòng lặp menu chính; dữ liệu nhập sai không làm chương trình dừng."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(passengers)
        elif choice == "2":
            checkin_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            total_kg, over_limit = baggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {over_limit} hành khách.")
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
