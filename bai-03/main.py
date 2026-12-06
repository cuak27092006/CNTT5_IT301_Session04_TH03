"""Chương trình CLI kiểm tra và quản lý mã vận đơn J&T Express."""

from __future__ import annotations

from van_don import (
    clean,
    compute_check_digit,
    invalid_codes,
    is_valid_waybill,
    is_valid_waybill_format,
    make_parcels,
    receive,
)


def print_main_menu() -> None:
    """In menu chính của bưu cục."""
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def _clean_batch_recursive(parts: list[str]) -> list[str]:
    """Làm sạch từng mã trong lô bằng đệ quy (không dùng vòng lặp)."""
    if not parts:
        return []
    return [clean(parts[0])] + _clean_batch_recursive(parts[1:])


def handle_check_waybill() -> None:
    """Xử lý chức năng 1 với menu phụ kiểm tra mã hoặc tính chữ số kiểm tra."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        normalized = clean(raw_code)
        if not is_valid_waybill_format(normalized):
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
            return
        if is_valid_waybill(normalized):
            print(f"Mã {normalized} hợp lệ.")
        else:
            print(f"Mã {normalized} sai chữ số kiểm tra.")
        return

    if sub_choice == "2":
        raw_prefix = input("9 chữ số đầu: ")
        cleaned_prefix = clean(raw_prefix)
        check_digit = compute_check_digit(cleaned_prefix)
        if check_digit is None:
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
            return
        print(f"Mã đầy đủ: JT{cleaned_prefix}{check_digit}")
        return

    print("Lựa chọn không hợp lệ.")


def handle_receive_parcel(parcels: list[dict[str, str]]) -> None:
    """Xử lý chức năng 2: Nhận đơn mới."""
    raw_code = input("Mã vận đơn: ")
    recipient = input("Người nhận: ")
    _, message = receive(parcels, raw_code, recipient)
    print(message)


def handle_check_batch() -> None:
    """Xử lý chức năng 3: Kiểm tra lô mã đối tác cách nhau bởi dấu phẩy."""
    raw_batch = input("Danh sách mã: ").strip()
    if not raw_batch:
        print("Hợp lệ 0/0 mã.")
        return

    raw_items = raw_batch.split(",")
    cleaned_items = _clean_batch_recursive(raw_items)
    bad_items = invalid_codes(cleaned_items)
    total_count = len(cleaned_items)
    valid_count = total_count - len(bad_items)

    print(f"Hợp lệ {valid_count}/{total_count} mã.")
    if bad_items:
        print("Mã sai: " + ", ".join(bad_items))


def handle_view_parcels(parcels: list[dict[str, str]]) -> None:
    """Xử lý chức năng 4: Xem danh sách đơn đã nhận."""
    if not parcels:
        print("Chưa có đơn nào được nhận.")
        return
    for idx, parcel in enumerate(parcels, start=1):
        print(f"{idx}. {parcel['code']} - Người nhận: {parcel['recipient']}")


def main() -> None:
    """Chạy vòng lặp chính của J&T Waybill Check CLI."""
    parcels = make_parcels()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_check_waybill()
        elif choice == "2":
            handle_receive_parcel(parcels)
        elif choice == "3":
            handle_check_batch()
        elif choice == "4":
            handle_view_parcels(parcels)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()