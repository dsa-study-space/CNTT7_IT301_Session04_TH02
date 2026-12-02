# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (`str`, số nguyên `1.000.000..10.000.000.000`) và lãi suất (`str`, `0..20` %/năm, tối đa 2 chữ số thập phân) | `Đã lưu: gửi <tiền>đ, lãi <lãi>%/năm.` | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; Lãi sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| 2. Số dư sau n tháng | Số tháng (`str`, số nguyên `1..600`) | `Sau <n> tháng: <tiền>đ` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Số tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3. Số tháng để đạt mục tiêu | Số tiền mục tiêu (`str`, số nguyên `1.000.000..10.000.000.000`) | `Cần <k> tháng để đạt <tiền>đ.` (mục tiêu `<=` tiền gửi trả `0` tháng) | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; Lãi 1 tháng `== 0`: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; Cần hơn 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| 4. Bảng số dư cuối mỗi năm | Số năm (`str`, số nguyên `1..50`) | Từng dòng `Năm <i>: <tiền>đ` với `i` từ `1` đến `years` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| 5. Thoát | Lựa chọn `"5"` (`str`) | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | — |
| Nhập menu sai | Chuỗi khác `"1".."5"` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu chính |

## 2. Luồng chương trình

1. Khởi tạo `principal = None`, `rate_bp = None`.
2. Lặp vô hạn:
   - Gọi `show_menu()` để in menu 5 chức năng.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `input_account_info()`, đọc và kiểm tra tiền gửi (`parse_money`) và lãi suất (`parse_rate`); nếu hợp lệ thì cập nhật `principal`, `rate_bp` và in xác nhận, nếu `ValueError` thì in `Lỗi: ...` (giữ nguyên thông tin cũ nếu có).
   - Nếu `choice` thuộc `{"2", "3", "4"}`:
     - Kiểm tra nếu `principal is None or rate_bp is None` thì in `Chưa nhập tiền gửi và lãi suất (chức năng 1).` và quay lại menu.
     - Ngược lại gọi hàm xử lý tương ứng (`handle_balance`, `handle_target`, `handle_yearly_table`); mọi `ValueError` từ nhập liệu hoặc nghiệp vụ đều được bắt và in dưới dạng `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và `break` để kết thúc.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months <= 0`: trả về `principal` | `monthly_interest = principal * rate_bp // 120000`, gọi `balance_after(principal + monthly_interest, rate_bp, months - 1)` | Tham số `months` giảm đi `1` sau mỗi lần gọi nên chắc chắn giảm về `0` |
| `months_to_reach(principal, rate_bp, target, months=0)` | 1) `principal >= target`: trả về `months`; 2) `months >= MAX_MONTHS` (`600`): báo `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`; 3) `monthly_interest <= 0`: báo `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")` | `months_to_reach(principal + monthly_interest, rate_bp, target, months + 1)` | Nếu lãi `<= 0` (kể cả lãi suất `0%` hay số dư quá nhỏ khiến `principal * rate_bp // 120000 == 0`), hàm dừng ngay lập tức không gọi đệ quy. Nếu lãi `> 0`, `months` tăng `1` mỗi bước và bị chặn trên bởi `MAX_MONTHS = 600` |
| `yearly_table(principal, rate_bp, years)` | `years <= 0`: trả về `[]` | Tính số dư cuối năm hiện tại `year_end_balance = balance_after(principal, rate_bp, 12)`, trả về `[year_end_balance] + yearly_table(year_end_balance, rate_bp, years - 1)` | Tham số `years` giảm đi `1` sau mỗi bước nên chắc chắn về `0` |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- Hàm `months_to_reach` bắt đầu từ `months = 0` và dừng muộn nhất khi `months == 600` (kiểm tra `months >= MAX_MONTHS` trước khi gọi tiếp cho tháng `601`). Do đó, hàm cần tối đa **601 tầng gọi** trên call stack (ứng với `months = 0, 1, ..., 600`).
- Giới hạn đệ quy mặc định của Python (`sys.getrecursionlimit()`) là **1000** khung ngăn xếp. Vì 601 nhỏ hơn rất nhiều so với ngưỡng 1000 (và vẫn chừa khoảng trống an toàn cho các khung gọi của `main` hay trình kiểm thử), việc giới hạn ở 600 tháng giúp ngăn chặn hoàn toàn tình trạng tràn ngăn xếp (`RecursionError`), đồng thời tránh việc tính toán kéo dài vô ích với những mục tiêu không thực tế (hơn 50 năm).
