"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Chuẩn hóa mã và kiểm tra đúng 2 chữ cái theo sau bởi 3 chữ số."""
    code = text.strip().upper()

    # Chỉ chấp nhận mã gồm đúng 2 chữ cái ASCII và 3 chữ số.
    if (len(code) != 5 or not code[:2].isascii() or not code[:2].isalpha()
            or not code[2:].isdigit() or not code[2:].isascii()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; dữ liệu sai báo ValueError."""
    try:
        count = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số hành khách phải là số nguyên dương")

    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")

    return count


def first_k(passengers, k):
    """Trả về tối đa k hành khách đầu mà không làm đổi danh sách gốc."""
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    """Trả về tối đa k hành khách cuối, giữ thứ tự ban đầu."""
    if k <= 0:
        return []
    if k >= len(passengers):
        return passengers[:]
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối và trả về số lần so sánh mã."""
    target = normalize_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target:
            return passenger, comparisons

    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm tuần tự nhưng dừng khi gặp mã lớn hơn mã cần tìm."""
    target = normalize_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target:
            return passenger, comparisons
        if passenger[0] > target:
            return None, comparisons

    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Kiểm tra dữ liệu rồi chèn hành khách vào đúng vị trí tăng dần.

    Trả về vị trí bắt đầu từ 1. Nếu dữ liệu sai, danh sách không thay đổi.
    """
    code = normalize_code(code_text)

    # Kiểm tra mã trùng trước khi thêm dữ liệu vào danh sách.
    for passenger in passengers:
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    try:
        baggage = int(kg_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    if baggage < 0 or baggage > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Tìm vị trí đầu tiên có mã lớn hơn mã mới.
    position = 0
    while position < len(passengers) and passengers[position][0] < code:
        position += 1

    new_passenger = [code, clean_name, baggage]
    passengers.insert(position, new_passenger)

    return position + 1


def baggage_stats(passengers):
    """Tính tổng kg và số người vượt 20 kg bằng bộ nhớ phụ O(1)."""
    total_kg = 0
    over_limit = 0

    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1

    return total_kg, over_limit
