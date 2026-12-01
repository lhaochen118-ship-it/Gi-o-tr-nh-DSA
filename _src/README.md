# Mã nguồn các tài liệu PDF

- `style.css`: stylesheet dùng chung (A4, font Be Vietnam Pro – giấy phép SIL OFL, xem `fonts/be-vietnam-pro/LICENSE-OFL.txt`).
- `build_pdf.js`: dựng HTML thành PDF, mục lục có số trang thật (dựng 2 lượt, đọc outline của lượt 1 bằng `pypdf`).
- `phan1/` … `phan5/`: nguồn HTML của từng phần. Chỉ thị `<!--#include file="charts/x.svg"-->` nhúng biểu đồ SVG khi dựng.
- `phu_luc/`: nguồn HTML của phụ lục (bảng thuật ngữ chung).
- `data/dsa_3711_tags.csv`: 3.711 bài DSA của repository bài tập, ghép với nhãn chủ đề, độ khó hiện tại và rating thi đấu từ doocs/leetcode (snapshot 26/11/2026), kèm thông tin notebook.
- `data/node_stats.json`, `data/coverage_by_day.json`: số liệu theo nút kiến thức và độ bao phủ theo ngày.
- `scripts/`: `build_dataset.py` (ghép dữ liệu; tham số: đường dẫn clone doocs, file CSV ra), `analyze.py`, `nodes.py`, `make_charts.py`, `make_depgraph.py` (tạo các biểu đồ trong `phan2/charts/`).

Dựng lại (cần Node + Playwright + Chromium, Python + pypdf):

```bash
node _src/build_pdf.js _src/phan1/1.1_tong_quan_nghien_cuu.html "Phan_1_Co_So_Khoa_Hoc_Hoc_Than_Toc/1.1_Tong_Quan_Nghien_Cuu_Khoa_Hoc_Than_Kinh_Va_Hoc_Than_Toc.pdf" "Tài liệu 1.1 · Khoa học thần kinh & khoa học nhận thức của việc học thần tốc"
```

Phần 3: dữ liệu chọn bài ở `scripts/phan3_selection.py`; `scripts/check_phan3.py` kiểm tra trùng lặp và bài Premium; `scripts/render_phan3.py` sinh các đoạn HTML trong `phan3/gen/` và file `data/phan3_danh_sach_bai.csv`. Cột `premium` và `url` của bộ dữ liệu lấy từ `solution/result.json` của doocs.

Phần 4: lịch ở `scripts/phan4_plan.py`; `scripts/render_phan4.py` ước tính tải từng block, kiểm tra trùng lặp và sinh `phan4/gen/`.

Phần 5: đề ở `scripts/phan5_tests.py`; `scripts/render_phan5.py` kiểm tra bài nằm ngoài danh sách đã dùng, không Premium, không lặp, rồi sinh `phan5/gen/`.
