# Phân tích lỗi: số tháng tiết kiệm "Heo đất"

## 1. Chạy tay ví dụ 5 tháng

| Tầng | balance | Gọi tiếp | Giá trị trả về |
|---|---|---|---|
| 1 | 1.000.000 | months_to_goal(1.800.000, 5.000.000, 800.000) + 1 | None (lỗi TypeError ở tầng 1) |
| 2 | 1.800.000 | months_to_goal(2.600.000, 5.000.000, 800.000) + 1 | None |
| 3 | 2.600.000 | months_to_goal(3.400.000, 5.000.000, 800.000) + 1 | None |
| 4 | 3.400.000 | months_to_goal(4.200.000, 5.000.000, 800.000) + 1 | None |
| 5 | 4.200.000 | months_to_goal(5.000.000, 5.000.000, 800.000) + 1 | None |
| 6 | 5.000.000 | (cơ sở balance == goal) | 0 |

Tầng trả về None và lý do; vì sao lỗi là TypeError:
Ở mã gốc, nhánh đệ quy gọi `months_to_goal(balance + monthly, goal, monthly) + 1` nhưng thiếu từ khóa `return`. Tầng 6 trả về `0`, nhưng tầng 5 không `return` nên trả về ngầm định `None`; khi quay lui lên tầng 4 để tính `None + 1`, Python báo `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.

## 2. Điều kiện balance == goal và cơ sở đúng
Với `balance = 0`, `goal = 1.000.000`, `monthly = 300.000`, số dư tăng qua từng tháng là `0 -> 300.000 -> 600.000 -> 900.000 -> 1.200.000`, nhảy qua `1.000.000` nên `balance == goal` không bao giờ đúng và hàm tiếp tục gọi đệ quy cho đến khi gặp `RecursionError`. Tương tự, nếu số dư đã lớn hơn `goal` (ví dụ `6.000.000` so với `5.000.000`), `balance == goal` cũng không khớp.
Cơ sở đúng cần sửa là `if balance >= goal: return 0`.

## 3. Góp 0đ: kiểm tra cần thêm
Khi `monthly <= 0` (như `0` hoặc số âm) mà `balance < goal`, số dư không tiến về `goal` (hoặc đi lùi/giữ nguyên). Cần kiểm tra `if monthly <= 0: return None` ngay đầu hàm (sau điều kiện đã đủ `balance >= goal`) để dừng sớm và trả về `None`.

## 4. Số tầng với mục tiêu 100 triệu; vì sao vẫn RecursionError
Với `balance = 0`, `goal = 100.000.000`, `monthly = 50.000`, cần `2.000` tháng (`2.001` tầng đệ quy từ `0` đến `2.000`). Giới hạn đệ quy mặc định của Python (`sys.getrecursionlimit()`) thường quanh `1.000` khung gọi, nên `2.001` tầng vượt mức cho phép và gây `RecursionError`.

## 5. Cách vòng lặp; so sánh bộ nhớ phụ
Dùng biến `current = balance`, `months = 0` và lặp `while current < goal: current += monthly; months += 1`, sau đó trả về `months`.

| Cách | Bộ nhớ phụ |
|---|---|
| Đệ quy | O(n) |
| Vòng lặp | O(1) |

## 6. Vì sao không dùng sys.setrecursionlimit(100000)
`sys.setrecursionlimit(100000)` chỉ nới giới hạn số khung gọi trên call stack mà không làm giảm bộ nhớ phụ `O(n)` của đệ quy; nếu mục tiêu dài hạn có số tháng rất lớn vẫn có thể tốn nhiều bộ nhớ hoặc làm sập tiến trình ở tầng hệ thống. Dùng vòng lặp cho bộ nhớ phụ `O(1)` và ổn định hơn.
Các bộ dữ liệu thử và kết quả mong đợi:
- Số dư vượt mục tiêu `(6000000, 5000000, 800000)` -> `0`
- Góp vượt ở tháng cuối `(0, 1000000, 300000)` -> `4`
- Góp 0đ `(1000000, 5000000, 0)` -> `None`
- Mục tiêu cần 20.000 tháng `(0, 1000000000, 50000)` -> `20000`