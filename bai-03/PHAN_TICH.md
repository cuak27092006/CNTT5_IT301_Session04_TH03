# PHÂN TÍCH BÀI TẬP J&T EXPRESS

## 1. Input/Output

- Chức năng 1: Nhập mã vận đơn, kiểm tra tính hợp lệ hoặc nhập 9 chữ số đầu để tạo mã đầy đủ.
- Chức năng 2: Nhập mã và người nhận, kiểm tra mã đúng, chưa nhận và người nhận không được để trống.
- Chức năng 3: Nhập danh sách mã, kiểm tra và lọc các mã sai.
- Chức năng 4: Hiển thị danh sách đơn đã nhận.
- Chức năng 5: Thoát chương trình.

## 2. Luồng chương trình

Khởi tạo danh sách đơn → Hiển thị menu → Nhập lựa chọn → Thực hiện chức năng → Quay lại menu. Chọn 5 để kết thúc.

## 3. Các hàm đệ quy

**clean():**
- Cơ sở: Chuỗi rỗng trả về chuỗi rỗng.
- Đệ quy: Loại bỏ khoảng trắng, dấu gạch ngang và chuẩn hóa chữ hoa.
- Dừng khi chuỗi đã được xử lý hết.

**luhn_sum():**
- Cơ sở: Chuỗi rỗng trả về 0.
- Đệ quy: Tính giá trị chữ số đầu và cộng với kết quả phần còn lại.
- Dừng khi không còn chữ số.

**invalid_codes():**
- Cơ sở: Danh sách rỗng trả về danh sách rỗng.
- Đệ quy: Kiểm tra mã đầu tiên, nếu sai thì thêm vào kết quả, sau đó kiểm tra phần còn lại.
- Dừng khi danh sách không còn mã.

## 4. Chạy tay luhn_sum("8402193752", False)

| Chữ số | Gấp đôi | Giá trị cộng |
|---|---|---|
| 2 | Không | 2 |
| 5 | Có | 1 |
| 7 | Không | 7 |
| 3 | Có | 6 |
| 9 | Không | 9 |
| 1 | Có | 2 |
| 2 | Không | 2 |
| 0 | Có | 0 |
| 4 | Không | 4 |
| 8 | Có | 7 |

Tổng: 40.

Vì 40 chia hết cho 10 nên mã hợp lệ.

## 5. Độ phức tạp chuỗi

Mỗi lần sử dụng `text[1:]` tạo một chuỗi mới và phải sao chép các ký tự còn lại.

Tổng số ký tự phải sao chép:

(n-1) + (n-2) + ... + 1 = n(n-1)/2.

Vì vậy, độ phức tạp thời gian là O(n²).

## 6. Các trường hợp biên

- Chuỗi rỗng: Trả về chuỗi rỗng.
- Mã có dấu cách, gạch ngang, chữ thường: Chuẩn hóa trước khi kiểm tra.
- Mã thiếu hoặc thừa chữ số: Báo lỗi sai định dạng.
- Mã đúng định dạng nhưng sai số kiểm tra: Báo mã sai chữ số kiểm tra.
- Lô mã rỗng hoặc không có mã sai: Không in dòng mã sai.
- Nhận trùng hoặc thiếu người nhận: Báo lỗi.
- Menu nhập sai: Thông báo không hợp lệ và yêu cầu nhập lại.