"""Các hàm xử lý và kiểm tra mã vận đơn J&T Express."""

from __future__ import annotations

WAYBILL_PREFIX = "JT"
WAYBILL_DIGITS_LEN = 10


def make_parcels() -> list[dict[str, str]]:
    """Tạo dữ liệu mẫu gồm 3 đơn vận chuyển đã nhận."""
    return [
        {"code": "JT8402193752", "recipient": "Nguyễn Minh Anh"},
        {"code": "JT2604559019", "recipient": "Trần Quốc Bảo"},
        {"code": "JT1234567890", "recipient": "Lê Thị Hồng"},
    ]


def clean(text: str) -> str:
    """Làm sạch chuỗi bằng đệ quy (không dùng vòng lặp hoặc replace()): giữ ký tự chữ/số, viết hoa."""
    if not text:
        return ""
    head = text[0]
    normalized_head = head.upper() if head.isalnum() else ""
    return normalized_head + clean(text[1:])


def luhn_sum(digits: str, double_next: bool = False) -> int:
    """Tính tổng Luhn từ phải sang trái bằng đệ quy (không dùng vòng lặp)."""
    if not digits:
        return 0
    last_digit = int(digits[-1])
    if double_next:
        doubled = last_digit * 2
        current_val = doubled - 9 if doubled > 9 else doubled
    else:
        current_val = last_digit
    return current_val + luhn_sum(digits[:-1], not double_next)


def is_valid_waybill_format(code: str) -> bool:
    """Kiểm tra mã chuẩn dạng JT + 10 chữ số."""
    if not code.startswith(WAYBILL_PREFIX):
        return False
    number_part = code[len(WAYBILL_PREFIX) :]
    return len(number_part) == WAYBILL_DIGITS_LEN and number_part.isdigit()


def is_valid_waybill(code: str) -> bool:
    """Kiểm tra mã vận đơn hợp lệ cả về định dạng lẫn chữ số kiểm tra Luhn."""
    if not is_valid_waybill_format(code):
        return False
    number_part = code[len(WAYBILL_PREFIX) :]
    return luhn_sum(number_part, False) % 10 == 0


def compute_check_digit(first_nine_digits: str) -> str | None:
    """Tính chữ số kiểm tra (0-9) cho chuỗi 9 chữ số đầu sao cho tổng Luhn chia hết cho 10."""
    if len(first_nine_digits) != 9 or not first_nine_digits.isdigit():
        return None
    for digit in range(10):
        candidate = f"{first_nine_digits}{digit}"
        if luhn_sum(candidate, False) % 10 == 0:
            return str(digit)
    return None


def invalid_codes(codes: list[str]) -> list[str]:
    """Lọc danh sách mã không hợp lệ bằng đệ quy (không dùng vòng lặp), giữ nguyên thứ tự."""
    if not codes:
        return []
    head = codes[0]
    rest_invalid = invalid_codes(codes[1:])
    if is_valid_waybill(head):
        return rest_invalid
    return [head] + rest_invalid


def receive(parcels: list[dict[str, str]], raw_code: str, recipient: str) -> tuple[bool, str]:
    """Nhận đơn mới vào danh sách parcels.

    Kiểm tra tên người nhận, dạng mã JT + 10 chữ số, chữ số kiểm tra Luhn và trùng mã.
    Trả về (thành_công, thông_báo).
    """
    cleaned_recipient = recipient.strip()
    if not cleaned_recipient:
        return False, "Lỗi: Vui lòng nhập tên người nhận."

    normalized_code = clean(raw_code)
    if not is_valid_waybill_format(normalized_code):
        return False, "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"

    if not is_valid_waybill(normalized_code):
        return False, "Mã vận đơn sai chữ số kiểm tra."

    for parcel in parcels:
        if parcel.get("code") == normalized_code:
            return False, f"Lỗi: Mã {normalized_code} đã được nhận trước đó."

    parcels.append({"code": normalized_code, "recipient": cleaned_recipient})
    return True, f"Đã nhận đơn {normalized_code} cho người nhận {cleaned_recipient}."