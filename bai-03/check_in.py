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
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    clean_code = text.strip().upper()
    if len(clean_code) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    prefix = clean_code[:2]
    digits = clean_code[2:]
    if not (prefix.isalpha() and prefix.isascii() and digits.isdigit()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return clean_code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    try:
        value = int(text.strip())
    except ValueError as err:
        raise ValueError("Số hành khách phải là số nguyên dương") from err
    if value <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return value


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    return [p[:] for p in passengers[:k]]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return [p[:] for p in passengers[-k:]]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        current_code = passenger[0]
        if current_code == code:
            return passenger, comparisons
        if current_code > code:
            return None, comparisons
    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    clean_code = normalize_code(code_text)

    # Kiểm tra trùng mã đặt chỗ
    existing, _ = find_early_stop(passengers, clean_code)
    if existing is not None:
        raise ValueError(f"Mã đặt chỗ {clean_code} đã check-in")

    # Kiểm tra họ tên
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    # Kiểm tra số kg hành lý (số nguyên từ 0 đến 40)
    try:
        baggage_kg = int(kg_text.strip())
    except ValueError as err:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg") from err
    if not (0 <= baggage_kg <= 40):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Tìm vị trí chèn giữ thứ tự tăng dần
    insert_index = len(passengers)
    for idx, passenger in enumerate(passengers):
        if passenger[0] > clean_code:
            insert_index = idx
            break

    passengers.insert(insert_index, [clean_code, clean_name, baggage_kg])
    return insert_index + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    overweight_count = 0
    for passenger in passengers:
        weight = passenger[2]
        total_kg += weight
        if weight > BAGGAGE_LIMIT:
            overweight_count += 1
    return total_kg, overweight_count