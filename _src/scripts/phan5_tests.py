"""Phần 5 – Bộ đề kiểm tra và luyện nhận diện dạng.
Mọi bài đều nằm ngoài 302 bài của Phần 3 và 2 bài mock của Phần 4, không Premium.
TEST: (mã, tên, khi nào, thời lượng, [(id, vị trí, dạng/nút, đáp án ngắn, độ phức tạp)])
SPRINT: (lượt, ngày, phạm vi, [(id, nút, tín hiệu → cách làm)])
"""

TESTS = [
 ('KT1', 'Kiểm tra nhanh cuối ngày 2', 'Tối ngày 2 lúc 20:00 (thay phần tổng kết và dạy lại), hoặc sáng sớm ngày 3 trước buổi khởi động. Không bắt buộc', 45, [
   (1248, 'Bài 1', 'A2 / A3', 'Số đoạn có đúng k số lẻ = at_most(k) − at_most(k − 1), mỗi hàm là một cửa sổ co giãn. Cách khác: prefix đếm số lẻ, kết hợp hash đếm (như 560).', 'O(n)'),
   (1870, 'Bài 2', 'A4b', 'Binary search trên tốc độ s trong [1, 10⁷]: tìm s nhỏ nhất để tổng thời gian ≤ hour. Mỗi chặng trừ chặng cuối tốn ceil(dᵢ / s), chặng cuối tốn d_cuối / s. Nếu cả s = 10⁷ cũng không kịp thì trả −1.', 'O(n log V)'),
 ]),
 ('KT2', 'Mock giữa khóa · đề dự phòng', 'Ngày 4, 19:00. Dùng đề này nếu bạn đã gặp 1004 hoặc 236', 60, [
   (2958, 'Bài 1', 'A2', 'Cửa sổ co giãn kèm bảng đếm. Phần tử vừa thêm mà xuất hiện quá k lần thì co bên trái cho tới khi hết vi phạm, rồi cập nhật độ dài lớn nhất.', 'O(n)'),
   (1110, 'Bài 2', 'S3', 'DFS hậu tự (xử lý hai con trước rồi mới tới nút), kèm set các giá trị cần xóa. Gặp nút bị xóa thì đưa các con khác rỗng vào danh sách gốc và trả None lên cha. Gốc ban đầu, nếu không bị xóa, cũng là gốc của một cây.', 'O(n)'),
 ]),
 ('KT3', 'Kiểm tra chuyển giao cuối khóa · đề A', 'Ngày 7, 16:00–17:30', 90, [
   (1254, 'Bài 1 · Medium cốt lõi', 'G1', 'Loang (DFS/BFS) từ mọi ô đất trên biên để đánh dấu các đảo chạm biên (không khép kín), rồi đếm số đảo còn lại.', 'O(mn)'),
   (2140, 'Bài 2 · Medium', 'D2', 'DP từ phải sang trái: dp[i] = max(dp[i + 1], points[i] + dp[i + brainpower[i] + 1]).', 'O(n)'),
   (1353, 'Bài 3 · Hard mở đầu', 'A7 + S2 + A6', 'Sắp theo ngày bắt đầu, rồi đi qua từng ngày d. Mỗi ngày, đẩy hạn chót của các sự kiện bắt đầu ở d vào min-heap, bỏ các sự kiện đã quá hạn (hạn chót < d), rồi tham dự sự kiện có hạn chót sớm nhất. D là ngày lớn nhất.', 'O(n log n + D)'),
 ]),
 ('KT4', 'Kiểm tra chuyển giao cuối khóa · đề B (dự phòng)', 'Ngày 7 nếu đã gặp đề A, hoặc ngày 8', 90, [
   (1129, 'Bài 1 · Medium', 'G2', 'BFS trên trạng thái (đỉnh, màu cạnh vừa đi), xuất phát cùng lúc từ hai trạng thái (0, đỏ) và (0, xanh). Lần đầu BFS chạm tới đỉnh v cho ra khoảng cách của v.', 'O(V + E)'),
   (2466, 'Bài 2 · Medium', 'D2', 'dp[0] = 1, dp[len] = dp[len − zero] + dp[len − one] (mod 10⁹ + 7); đáp án là tổng dp[low..high].', 'O(high)'),
   (1648, 'Bài 3 · Hard mở đầu', 'A4b + A7', 'Binary search tìm ngưỡng T nhỏ nhất sao cho tổng max(0, a − T) ≤ orders. Bán hết các quả bóng có giá trên T (tiền thu là tổng cấp số cộng từ T + 1 đến a), số đơn còn thiếu bán với giá T; lấy mod 10⁹ + 7.', 'O(n log V)'),
 ]),
 ('KT5', 'Mock sau khóa (ngày 30 hoặc 60)', 'Buổi ôn sau khóa, không ôn trước', 90, [
   (2055, 'Bài 1 · Medium', 'A3 + A4', 'Dùng prefix đếm đĩa. Với mỗi vị trí, tính sẵn cây nến gần nhất bên phải và bên trái (hoặc bisect trên danh sách vị trí nến). Với truy vấn [l, r], lấy nến đầu tiên ≥ l và nến cuối cùng ≤ r; đáp án là hiệu prefix giữa hai nến đó.', 'O(n + q)'),
   (2385, 'Bài 2 · Medium', 'S3 → G2', 'Chuyển cây thành đồ thị vô hướng (thêm cạnh lên cha), BFS từ nút start; đáp án là khoảng cách xa nhất, bằng số tầng BFS trừ 1.', 'O(n)'),
   (1553, 'Bài 3 · Hard mở đầu', 'D1', 'Memo: f(n) = 1 + min(n % 2 + f(n // 2), n % 3 + f(n // 3)), f(0) = 0, f(1) = 1 (ăn từng quả một chỉ để đưa n về bội của 2 hoặc 3). Chỉ có O(log² n) trạng thái, đều có dạng n // (2ᵃ · 3ᵇ).', 'O(log² n)'),
 ]),
]

SPRINTS = [
 (1, 'Ngày 2 (block 4)', 'Ngày 1–2: hash, two pointers, prefix sum, sliding window, binary search, stack', [
   (1002, 'F3', 'Ký tự chung của mọi chuỗi → lấy giao của các bộ đếm 26 ký tự'),
   (1346, 'F3', 'Có tồn tại x và 2x → set, tra 2x và x/2 (khi x chẵn); cẩn thận số 0 (cần hai số 0)'),
   (2161, 'A1 / F2', 'Chia mảng quanh pivot mà giữ nguyên thứ tự → tách ra ba danh sách hoặc dùng con trỏ ghi'),
   (1524, 'A3', 'Đếm đoạn có tổng lẻ → đếm tiền tố chẵn và lẻ'),
   (1310, 'A3', 'Nhiều truy vấn XOR đoạn → prefix XOR'),
   (2962, 'A2', 'Đếm đoạn có max xuất hiện ≥ k lần → cửa sổ co giãn: với mỗi right, co left tới khi max còn < k lần trong cửa sổ, rồi cộng left vào đáp án'),
   (2779, 'A2 + F4', 'Độ đẹp của mảng khi mỗi phần tử được đổi ±k → sắp xếp, tìm cửa sổ dài nhất có max − min ≤ 2k'),
   (2563, 'A1/A4 + F4', 'Đếm cặp có tổng trong [lower, upper] → sắp xếp, đếm(≤ upper) − đếm(≤ lower − 1)'),
   (3453, 'A4b', 'Đường ngang chia đôi diện tích → binary search trên số thực'),
   (1019, 'A5m', 'Nút lớn hơn kế tiếp → monotonic stack (chuyển danh sách thành mảng)'),
   (2104, 'A5m', 'Tổng (max − min) của mọi đoạn → tính đóng góp của từng phần tử bằng monotonic stack; n ≤ 1.000 nên O(n²) cũng đạt'),
   (1893, 'A3', 'Mọi số trong [left, right] đều được phủ → mảng hiệu (miền giá trị nhỏ nên duyệt trực tiếp cũng được)'),
 ]),
 (2, 'Ngày 3 (block 4)', 'Thêm đệ quy, linked list, cây, BST', [
   (2415, 'S3', 'Đảo giá trị các tầng lẻ → BFS theo tầng (hoặc DFS theo cặp đối xứng)'),
   (1008, 'S4', 'Dựng BST từ preorder → truyền khoảng (low, high), hoặc stack đơn điệu'),
   (1361, 'S3 / G1', 'Kiểm tra cây hợp lệ → bậc vào ≤ 1, đúng một gốc, liên thông'),
   (1376, 'S3', 'Thời gian thông báo cho toàn công ty → DFS trên cây quản lý, lấy tổng thời gian lớn nhất trên các đường đi từ gốc'),
   (1443, 'S3', 'Thời gian nhặt táo → DFS từ dưới lên, cạnh tính 2 lần nếu cây con có táo'),
   (3255, 'A2', 'Sức mạnh của mọi đoạn cỡ k → cửa sổ cố định, theo dõi độ dài đoạn liên tiếp tăng đúng 1 đơn vị (a[i] = a[i − 1] + 1)'),
   (1664, 'A3', 'Xóa một phần tử để tổng vị trí chẵn = tổng vị trí lẻ → prefix theo chẵn lẻ; xóa xong thì các phần tử phía sau đổi từ vị trí chẵn sang lẻ và ngược lại'),
   (1128, 'F3', 'Cặp domino tương đương → quy mỗi quân về khóa (min, max), đếm cặp'),
   (2100, 'A3', 'Ngày tốt để cướp → với mỗi ngày, đếm số ngày liền trước không tăng và số ngày liền sau không giảm'),
   (1996, 'A7 + F4', 'Nhân vật yếu → sắp theo tấn công giảm dần (bằng nhau thì phòng thủ tăng dần), quét và giữ max phòng thủ đã gặp'),
 ]),
 (3, 'Ngày 4 (block 4)', 'Thêm backtracking, heap, greedy, khoảng', [
   (1239, 'B1', 'Ghép chuỗi có ký tự khác nhau dài nhất, n ≤ 16 → backtracking trên tập ký tự'),
   (1079, 'B1', 'Số dãy chữ tạo được từ các viên gạch → backtracking trên bộ đếm ký tự'),
   (1593, 'B1', 'Tách chuỗi thành nhiều chuỗi con nhất, các chuỗi con đôi một khác nhau → backtracking với set chuỗi con đã dùng'),
   (1942, 'S2 + A6', 'Ghế trống có số nhỏ nhất → sắp xếp sự kiện, dùng một heap ghế trống và một heap (giờ rời, ghế)'),
   (2593, 'S2 / F4', 'Đánh dấu phần tử nhỏ nhất và hai bên → sắp theo (giá trị, chỉ số) hoặc heap'),
   (1405, 'A7 + S2', 'Chuỗi “hạnh phúc” dài nhất → tham lam lấy ký tự còn nhiều nhất, tránh 3 ký tự giống nhau liên tiếp'),
   (2611, 'A7', 'Chuột và phô mai → sắp theo hiệu reward1 − reward2, giao k miếng có hiệu lớn nhất cho chuột 1'),
   (2285, 'A7 + F4', 'Tầm quan trọng của đường → đếm bậc, đỉnh bậc cao hơn nhận giá trị lớn hơn'),
   (2182, 'A7 + S2', 'Chuỗi có giới hạn lặp → luôn lấy ký tự lớn nhất, chen ký tự kế tiếp khi chạm giới hạn'),
   (2178, 'A7', 'Tách n thành tổng của nhiều số chẵn khác nhau nhất → n lẻ thì trả rỗng; lấy 2, 4, 6, … rồi dồn phần dư vào số cuối'),
 ]),
 (4, 'Ngày 5 (block 4)', 'Thêm quy hoạch động; trộn với các dạng cũ', [
   (2786, 'D2', 'Được điểm khi nhảy, bị trừ điểm khi đổi tính chẵn lẻ → DP hai trạng thái chẵn/lẻ'),
   (1402, 'A7 / D2', 'Xếp món ăn để tổng “độ hài lòng” lớn nhất → sắp xếp, cộng hậu tố khi còn dương (hoặc DP)'),
   (1504, 'D3 / A5m', 'Đếm ma trận con toàn 1 → chiều cao số 1 liên tiếp theo cột, mỗi hàng đếm các ma trận con có đáy ở hàng đó'),
   (2998, 'D1 / G2', 'Ít phép nhất để x thành y → BFS trên giá trị (hoặc memo)'),
   (2571, 'F5 / A7', 'Ít phép ±2ⁱ nhất để về 0 → xét bit, nhóm các bit 1 liên tiếp'),
   (3439, 'A2', 'Dời k cuộc họp để có khoảng trống lớn nhất → cửa sổ trượt gồm k + 1 khoảng trống liên tiếp'),
   (3281, 'A4b + A7', 'Làm khoảng cách nhỏ nhất lớn nhất có thể → binary search trên đáp án, kiểm tra bằng tham lam'),
   (2171, 'F4 + A3', 'Bỏ ít đậu nhất để các túi bằng nhau → sắp xếp, tổng − a[i] · (n − i)'),
   (2712, 'A7', 'Đảo tiền tố/hậu tố để mọi ký tự bằng nhau → mỗi chỗ hai ký tự kề nhau khác nhau cộng min(i, n − i)'),
   (3186, 'D2 + F4', 'Dùng giá trị x thì không dùng được x ± 1, x ± 2 → gom giá trị trùng, sắp xếp, DP chọn/không chọn'),
 ]),
 (5, 'Ngày 6 (block 4)', 'Cả khóa, nặng về đồ thị', [
   (1905, 'G1', 'Đảo con → DFS từng đảo ở grid2, kiểm tra mọi ô của đảo cũng là đất ở grid1'),
   (1992, 'G1', 'Tìm các nhóm đất hình chữ nhật → duyệt lưới, từ góc trên trái của mỗi nhóm mở rộng sang phải và xuống dưới (hoặc DFS/BFS)'),
   (1615, 'G1', 'Hạng mạng lớn nhất → tổng bậc của hai đỉnh, trừ 1 nếu hai đỉnh kề nhau; xét mọi cặp'),
   (2685, 'G1 / S6', 'Thành phần đầy đủ → thành phần có k đỉnh thì phải có đúng k(k − 1)/2 cạnh'),
   (2492, 'S6 / G1', 'Điểm nhỏ nhất của đường từ 1 đến n → cạnh nhỏ nhất trong thành phần chứa 1'),
   (3613, 'S6 + F4', 'Chi phí thành phần lớn nhất nhỏ nhất → Kruskal, dừng khi còn ≤ k thành phần; đáp án là cạnh cuối cùng được nối (hoặc binary search trên đáp án)'),
   (3112, 'G4', 'Đến nút trước khi biến mất → Dijkstra, chỉ nhận khoảng cách mới khi nó < disappear[v]'),
   (3650, 'G4', 'Có thể đảo cạnh với chi phí gấp đôi → thêm cạnh ngược trọng số 2w, Dijkstra'),
   (1519, 'S3', 'Đếm nút cùng nhãn trong cây con → DFS từ dưới lên trả về bộ đếm 26 nhãn'),
   (3015, 'G2', 'Đếm cặp nhà theo khoảng cách → BFS từ mọi đỉnh (n nhỏ)'),
   (2368, 'G1', 'Đỉnh tới được tránh đỉnh cấm → BFS/DFS từ 0, không đi vào đỉnh cấm'),
   (2588, 'A3 + F3', 'Đoạn “đẹp” (XOR cả đoạn bằng 0) → prefix XOR kết hợp hash đếm'),
 ]),
]
