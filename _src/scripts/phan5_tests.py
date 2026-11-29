"""Phần 5 – Bộ đề kiểm tra và luyện nhận diện dạng.
Mọi bài đều nằm ngoài 302 bài của Phần 3 và 2 bài mock của Phần 4, không Premium.
TEST: (mã, tên, khi nào, thời lượng, [(id, vị trí, dạng/nút, đáp án ngắn, độ phức tạp)])
SPRINT: (lượt, ngày, phạm vi, [(id, nút, tín hiệu → cách làm)])
"""

TESTS = [
 ('KT1', 'Kiểm tra nhanh cuối ngày 2', 'Ngày 3, thay phần dạy lại buổi tối ngày 2 hoặc khởi động sáng ngày 3 (tùy chọn)', 45, [
   (1248, 'Bài 1', 'A2 / A3', 'Đếm đoạn có đúng k số lẻ: at_most(k) − at_most(k − 1) bằng sliding window, hoặc prefix đếm số lẻ kết hợp hash.', 'O(n)'),
   (1870, 'Bài 2', 'A4b', 'Binary search trên tốc độ trong [1, 10⁷]; thời gian = tổng ceil(dᵢ / s) của các chặng trừ chặng cuối, cộng d_cuối / s. Trả −1 nếu không tốc độ nào kịp.', 'O(n log V)'),
 ]),
 ('KT2', 'Mock giữa khóa · đề dự phòng', 'Ngày 4, 19:00, dùng khi đã từng gặp 1004 hoặc 236', 60, [
   (2958, 'Bài 1', 'A2', 'Cửa sổ co giãn với bảng đếm; co lại khi tần suất của phần tử vừa thêm vượt k.', 'O(n)'),
   (1110, 'Bài 2', 'S3', 'DFS hậu tự; nút bị xóa thì đưa các con còn lại vào danh sách gốc và trả None lên cha.', 'O(n)'),
 ]),
 ('KT3', 'Kiểm tra chuyển giao cuối khóa · đề A', 'Ngày 7, 16:00–17:30', 90, [
   (1254, 'Bài 1 · Medium cốt lõi', 'G1', 'Loang các ô đất nối với biên trước (chúng không “đóng”), rồi đếm số đảo còn lại.', 'O(mn)'),
   (2140, 'Bài 2 · Medium', 'D2', 'DP từ phải sang trái: dp[i] = max(dp[i + 1], points[i] + dp[i + brainpower[i] + 1]).', 'O(n)'),
   (1353, 'Bài 3 · Hard mở đầu', 'A7 + S2 + A6', 'Sắp theo ngày bắt đầu; duyệt từng ngày, đẩy hạn chót các sự kiện đã mở vào min-heap, bỏ các sự kiện hết hạn, tham dự sự kiện có hạn chót sớm nhất.', 'O(n log n)'),
 ]),
 ('KT4', 'Kiểm tra chuyển giao cuối khóa · đề B (dự phòng)', 'Ngày 7 nếu đã gặp đề A, hoặc ngày 8', 90, [
   (1129, 'Bài 1 · Medium', 'G2', 'BFS trên trạng thái (đỉnh, màu cạnh vừa đi); đẩy cả hai màu từ đỉnh 0.', 'O(V + E)'),
   (2466, 'Bài 2 · Medium', 'D2', 'dp[len] = dp[len − zero] + dp[len − one] (mod 10⁹ + 7); cộng dp[low..high].', 'O(high)'),
   (1648, 'Bài 3 · Hard mở đầu', 'A4b + A7', 'Binary search ngưỡng T lớn nhất sao cho tổng max(0, a − T) ≥ orders; bán theo cấp số cộng các bóng trên T, phần còn lại bán giá T.', 'O(n log V)'),
 ]),
 ('KT5', 'Mock sau khóa (ngày 30 hoặc 60)', 'Buổi ôn sau khóa, không ôn trước', 90, [
   (2055, 'Bài 1 · Medium', 'A3 + A4', 'Prefix đếm đĩa; mảng nến gần nhất bên trái/phải (hoặc bisect trên vị trí nến) cho mỗi truy vấn.', 'O(n + q)'),
   (2385, 'Bài 2 · Medium', 'S3 → G2', 'Chuyển cây thành đồ thị vô hướng (thêm cạnh lên cha), BFS từ nút start; đáp án là số tầng.', 'O(n)'),
   (1553, 'Bài 3 · Hard mở đầu', 'D1', 'Memo: f(n) = 1 + min(n % 2 + f(n // 2), n % 3 + f(n // 3)), f(0) = 0, f(1) = 1. Chỉ O(log² n) trạng thái.', 'O(log² n)'),
 ]),
]

SPRINTS = [
 (1, 'Ngày 2 (block 4)', 'Ngày 1–2: hash, two pointers, prefix sum, sliding window, binary search, stack', [
   (1002, 'F3', 'Ký tự chung của mọi chuỗi → giao các bộ đếm 26 ký tự'),
   (1346, 'F3', 'Có tồn tại x và 2x → set, tra 2x và x/2; cẩn thận số 0'),
   (2161, 'A1 / F2', 'Phân hoạch ổn định quanh pivot → ba danh sách hoặc con trỏ ghi'),
   (1524, 'A3', 'Đếm đoạn có tổng lẻ → đếm tiền tố chẵn và lẻ'),
   (1310, 'A3', 'Nhiều truy vấn XOR đoạn → prefix XOR'),
   (2962, 'A2', 'Đếm đoạn có max xuất hiện ≥ k lần → cửa sổ co giãn, mỗi right cộng left'),
   (2779, 'F4 + A2', 'Độ đẹp sau khi ±k → sắp xếp, cửa sổ có max − min ≤ 2k'),
   (2563, 'F4 + A1/A4', 'Đếm cặp có tổng trong [lower, upper] → sắp xếp, đếm(≤ upper) − đếm(≤ lower − 1)'),
   (3453, 'A4b', 'Đường ngang chia đôi diện tích → binary search trên số thực'),
   (1019, 'A5m', 'Nút lớn hơn kế tiếp → monotonic stack (chuyển danh sách thành mảng)'),
   (2104, 'A5m', 'Tổng (max − min) mọi đoạn → đóng góp bằng monotonic stack; n ≤ 1.000 nên O(n²) cũng đạt'),
   (1893, 'A3', 'Mọi số trong [left, right] đều được phủ → mảng hiệu (miền nhỏ thì duyệt trực tiếp cũng được)'),
 ]),
 (2, 'Ngày 3 (block 4)', 'Thêm đệ quy, linked list, cây, BST', [
   (2415, 'S3', 'Đảo giá trị các tầng lẻ → BFS theo tầng (hoặc DFS theo cặp đối xứng)'),
   (1008, 'S4', 'Dựng BST từ preorder → truyền khoảng (low, high), hoặc stack đơn điệu'),
   (1361, 'S3 / G1', 'Kiểm tra cây hợp lệ → bậc vào ≤ 1, đúng một gốc, liên thông'),
   (1376, 'S3', 'Thời gian thông báo toàn công ty → DFS trên cây quản lý, max tổng dọc đường'),
   (1443, 'S3', 'Thời gian nhặt táo → DFS từ dưới lên, cạnh tính 2 lần nếu cây con có táo'),
   (3255, 'A2', 'Sức mạnh của mọi đoạn cỡ k → cửa sổ cố định, đếm độ dài dãy tăng liên tiếp'),
   (1664, 'A3', 'Xóa một phần tử để tổng chẵn = tổng lẻ → prefix theo chẵn lẻ, phía sau đổi vai trò'),
   (1128, 'F3', 'Cặp domino tương đương → khóa chuẩn hóa (min, max), đếm cặp'),
   (2100, 'A3', 'Ngày tốt để cướp → mảng đếm số ngày không tăng bên trái và không giảm bên phải'),
   (1996, 'F4 + A7', 'Nhân vật yếu → sắp tấn công giảm (phòng thủ tăng khi bằng), quét giữ max phòng thủ'),
 ]),
 (3, 'Ngày 4 (khởi động sáng)', 'Thêm backtracking, heap, greedy, khoảng', [
   (1239, 'B1', 'Ghép chuỗi có ký tự khác nhau dài nhất, n ≤ 16 → backtracking trên tập ký tự'),
   (1079, 'B1', 'Số dãy tạo từ các viên gạch → backtracking trên bộ đếm ký tự'),
   (1593, 'B1', 'Tách chuỗi thành nhiều phần khác nhau nhất → backtracking với set đã dùng'),
   (1942, 'S2 + A6', 'Ghế trống nhỏ nhất → sắp sự kiện, heap ghế trống và heap (giờ rời, ghế)'),
   (2593, 'S2 / F4', 'Đánh dấu phần tử nhỏ nhất và hai bên → sắp theo (giá trị, chỉ số) hoặc heap'),
   (1405, 'A7 + S2', 'Chuỗi “hạnh phúc” dài nhất → tham lam lấy ký tự còn nhiều nhất, tránh 3 liên tiếp'),
   (2611, 'A7', 'Chuột và phô mai → sắp theo hiệu phần thưởng, chọn k lớn nhất'),
   (2285, 'A7 + F4', 'Tầm quan trọng của đường → đỉnh bậc cao nhận giá trị lớn'),
   (2182, 'A7 + S2', 'Chuỗi có giới hạn lặp → luôn lấy ký tự lớn nhất, chen ký tự kế tiếp khi chạm giới hạn'),
   (2178, 'A7', 'Tách thành nhiều số chẵn khác nhau nhất → lấy 2, 4, 6, … dồn phần dư vào số cuối'),
 ]),
 (4, 'Ngày 5 (block 4)', 'Thêm quy hoạch động; trộn với các dạng cũ', [
   (2786, 'D2', 'Điểm khi nhảy, phạt khi đổi tính chẵn lẻ → DP hai trạng thái chẵn/lẻ'),
   (1402, 'A7 / D2', 'Sắp món ăn tối đa “độ hài lòng” → sắp xếp, cộng hậu tố khi còn dương (hoặc DP)'),
   (1504, 'D3 / A5m', 'Đếm ma trận con toàn 1 → chiều cao cột liên tiếp, đếm theo hàng'),
   (2998, 'G2 / D1', 'Ít phép nhất để x thành y → BFS trên giá trị (hoặc memo)'),
   (2571, 'F5 / A7', 'Ít phép ±2ⁱ nhất để về 0 → xét bit, nhóm các bit 1 liên tiếp'),
   (3439, 'A2', 'Dời k cuộc họp để có khoảng trống lớn nhất → cửa sổ trên các khoảng trống'),
   (3281, 'A4b + A7', 'Tối đa hóa khoảng cách nhỏ nhất → binary search trên đáp án, kiểm tra tham lam'),
   (2171, 'F4 + A3', 'Bỏ ít đậu nhất để các túi bằng nhau → sắp xếp, tổng − a[i] · (n − i)'),
   (2712, 'A7', 'Đảo tiền tố/hậu tố để mọi ký tự bằng nhau → mỗi chỗ đổi ký tự cộng min(i, n − i)'),
   (3186, 'D2 + F4', 'Phép thuật không dùng giá trị trong ±2 → nén giá trị, DP chọn/không chọn'),
 ]),
 (5, 'Ngày 6 (block 4)', 'Toàn khóa, nhấn mạnh đồ thị', [
   (1905, 'G1', 'Đảo con → DFS đảo ở grid2, kiểm tra mọi ô cũng là đất ở grid1'),
   (1020, 'G1', 'Ô đất không ra được biên → loang từ biên rồi đếm phần còn lại'),
   (1615, 'G1', 'Hạng mạng lớn nhất → bậc hai đỉnh, trừ 1 nếu kề nhau; xét mọi cặp'),
   (2685, 'G1 / S6', 'Thành phần đầy đủ → thành phần k đỉnh có đúng k(k − 1)/2 cạnh'),
   (2492, 'S6 / G1', 'Điểm nhỏ nhất của đường từ 1 đến n → cạnh nhỏ nhất trong thành phần chứa 1'),
   (3613, 'S6 + F4', 'Chi phí thành phần lớn nhất nhỏ nhất → Kruskal dừng khi còn k thành phần (hoặc binary search)'),
   (3112, 'G4', 'Đến nút trước khi biến mất → Dijkstra, bỏ trạng thái quá hạn'),
   (3650, 'G4', 'Có thể đảo cạnh với chi phí gấp đôi → thêm cạnh ngược, Dijkstra'),
   (1519, 'S3', 'Đếm nút cùng nhãn trong cây con → DFS từ dưới lên trả về bộ đếm 26 nhãn'),
   (3015, 'G2', 'Đếm cặp nhà theo khoảng cách → BFS từ mọi đỉnh (n nhỏ)'),
   (2368, 'G1', 'Đỉnh tới được tránh đỉnh cấm → BFS/DFS từ 0'),
   (2588, 'A3 + F3', 'Đoạn “đẹp” (XOR cả đoạn bằng 0) → prefix XOR kết hợp hash đếm'),
 ]),
]
