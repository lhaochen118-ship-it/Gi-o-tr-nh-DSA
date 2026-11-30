# Giáo trình DSA – Lộ trình học cấp tốc 7 ngày dựa trên khoa học thần kinh

Nguồn bài tập: [lhaochen118-ship-it/LeetCode](https://github.com/lhaochen118-ship-it/LeetCode) (~3.700 bài).

## Bản trọn bộ
`Giao_Trinh_DSA_7_Ngay_Tron_Bo.pdf`: gộp 10 tài liệu và phụ lục thuật ngữ (219 trang), có trang bìa, mục lục chung theo số trang của file trọn bộ và bookmark Phần → Tài liệu → Mục. Dựng lại bằng `python3 -I _src/scripts/merge_all.py`.

## Cấu trúc

| Phần | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | `Phan_1_Co_So_Khoa_Hoc_Hoc_Than_Toc/` | Cơ sở khoa học và phương pháp học thần tốc | ✅ |
| 2 | `Phan_2_Ban_Do_Kien_Thuc_DSA/` | Bản đồ kiến thức DSA | ✅ |
| 3 | `Phan_3_Danh_Sach_Bai_Trong_Diem/` | Danh sách bài trọng điểm | ✅ |
| 4 | `Phan_4_Lo_Trinh_Chi_Tiet_7_Ngay/` | Lộ trình chi tiết 7 ngày | ✅ |
| 5 | `Phan_5_Chien_Luoc_On_Tap_Va_Kiem_Tra/` | Chiến lược ôn tập và kiểm tra | ✅ |
| PL | `Phu_Luc_Bang_Thuat_Ngu/` | Bảng thuật ngữ chung | ✅ |

### Phần 1 – Cơ sở khoa học
- `1.1_Tong_Quan_Nghien_Cuu_Khoa_Hoc_Than_Kinh_Va_Hoc_Than_Toc.pdf`: tổng quan nghiên cứu (cơ chế thần kinh, 17 phương pháp có bằng chứng, yếu tố sinh lý, AI và học tập, các mô hình học cấp tốc, bảng đánh giá, 13 nguyên lý thiết kế, khoảng 130 tài liệu tham khảo).
- `1.2_He_Thong_Phuong_Phap_Ung_Dung_Cho_Lo_Trinh_DSA_7_Ngay.pdf`: hệ thống ứng dụng cho DSA (mô hình 4 trụ cột, nguyên tắc chọn bài, vòng lặp 7 bước, giao thức UMPIRE+, thang gợi ý, lịch ôn giãn cách, đan xen, biểu mẫu, lịch ngày chuẩn, khung 7 ngày, chỉ số đo tiến bộ).

### Phần 2 – Bản đồ kiến thức DSA
- `2.1_Phan_Tich_Dinh_Luong_Repository_3711_Bai_LeetCode.pdf`: phân tích dữ liệu 3.711 bài (nhãn chủ đề, rating thi đấu, kỹ thuật đi cùng nhau, xu hướng, độ bao phủ theo ngày, quyết định phạm vi).
- `2.2_Ban_Do_Kien_Thuc_DSA_He_Thong_Hoa_Va_Phu_Thuoc.pdf`: 35 nút kiến thức trong 5 tầng, sơ đồ phụ thuộc, 8 họ tư duy, bảng tín hiệu nhận diện, phần ngoài phạm vi, thứ tự học đã hiệu chỉnh (quy hoạch động ngày 5, đồ thị ngày 6).

### Phần 3 – Danh sách bài trọng điểm
- `3.1_Phuong_Phap_Chon_Bai_Va_Danh_Muc_Tong_Hop.pdf`: quy trình và tiêu chí chọn bài, ba tầng ưu tiên, danh sách 140 bài trọng điểm theo ngày, 14 bài tổng hợp, thống kê, bài thay thế cho bài Premium.
- `3.2_Ho_So_Chi_Tiet_Bai_Trong_Diem_Theo_Nut.pdf`: 36 thẻ nút (bài nguyên mẫu với dạng bài, lý do chọn, ý then chốt, tiên quyết, vai trò; bài đồng cấu, phân biệt, kết hợp; 162 bài luyện thêm chia củng cố, biến thể, nâng cao).
- Bảng tính: `_src/data/phan3_danh_sach_bai.csv` (302 bài).

### Phần 4 – Lộ trình chi tiết 7 ngày
- `4.1_Tong_Quan_Lo_Trinh_Khung_Thoi_Gian_Va_On_Tap.pdf`: bản đồ 7 ngày, khung một ngày, tải từng block, lịch ôn giãn cách với bài cụ thể, mốc kiểm tra, quy tắc tự điều chỉnh, ôn sau khóa, phiên bản 14 ngày, chuẩn bị trước ngày 1.
- `4.2_Lich_Chi_Tiet_Tung_Ngay.pdf`: từng ngày gồm kiến thức, mục tiêu đầu ra, kiến thức cũ cần ôn, lịch từng block với 102 bài, phần tùy chọn, dạy lại, ủ bài, tự kiểm tra.

### Phần 5 – Chiến lược ôn tập và kiểm tra
- `5.1_He_Thong_On_Tap_Va_Kiem_Tra.pdf`: năm chiều năng lực, sáu loại kiểm tra, thang đánh giá 10 điểm và ngưỡng theo mốc, 33 câu hỏi “nếu… thì…” có đáp án, kiểm tra 21 template, đo nhận diện và tự đánh giá, chẩn đoán và khắc phục, ghi nhớ dài hạn, thứ tự mở rộng sau khóa.
- `5.2_Bo_De_Kiem_Tra_Va_Luyen_Nhan_Dien.pdf`: 5 đề kiểm tra (13 bài) và 5 lượt nhận diện dạng (54 đề), toàn bộ là bài chưa gặp trong lộ trình; phiếu tự chấm; đáp án.

### Phụ lục – Bảng thuật ngữ chung
- `PL_Bang_Thuat_Ngu_Chung.pdf`: quy ước dùng tên tiếng Anh và tiếng Việt; 141 thuật ngữ trong 8 nhóm (khoa học học tập, khái niệm chung, cấu trúc dữ liệu, kỹ thuật trên dãy, tìm kiếm và đồ thị, quy hoạch động, LeetCode và phỏng vấn, thuật ngữ riêng của lộ trình), mỗi thuật ngữ có tên Anh, tên Việt, giải nghĩa và mục cần xem.

## Mã nguồn tài liệu
PDF được dựng từ HTML trong `_src/` bằng Chromium (Playwright). Xem `_src/README.md`.
