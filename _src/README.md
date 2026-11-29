# Mã nguồn các tài liệu PDF

- `style.css`: stylesheet dùng chung (A4, font Be Vietnam Pro – giấy phép SIL OFL, xem `fonts/be-vietnam-pro/LICENSE-OFL.txt`).
- `build_pdf.js`: dựng HTML thành PDF, mục lục có số trang thật (dựng 2 lượt, đọc outline của lượt 1 bằng `pypdf`).
- `phan1/`: nguồn HTML của Phần 1.

Dựng lại (cần Node + Playwright + Chromium, Python + pypdf):

```bash
node _src/build_pdf.js _src/phan1/1.1_tong_quan_nghien_cuu.html "Phan_1_Co_So_Khoa_Hoc_Hoc_Than_Toc/1.1_Tong_Quan_Nghien_Cuu_Khoa_Hoc_Than_Kinh_Va_Hoc_Than_Toc.pdf" "Tài liệu 1.1 · Khoa học thần kinh & khoa học nhận thức của việc học thần tốc"
```
