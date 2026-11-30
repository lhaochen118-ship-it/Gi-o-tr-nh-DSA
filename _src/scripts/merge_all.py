"""Gộp 10 PDF thành một file trọn bộ có trang bìa, mục lục chung và bookmark nhiều cấp.

Chạy từ gốc repo:  python3 -I _src/scripts/merge_all.py
Cần: node + Playwright (để dựng trang bìa/mục lục qua _src/build_pdf.js), pypdf.
"""
import glob, html, os, subprocess, tempfile
from pypdf import PdfReader, PdfWriter

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'Giao_Trinh_DSA_7_Ngay_Tron_Bo.pdf')
def doc_label(f):
    code = os.path.basename(f).split('_')[0]
    return 'Phụ lục' if code == 'PL' else f'Tài liệu {code}'


PARTS = [
    ('Phan_1_Co_So_Khoa_Hoc_Hoc_Than_Toc', 'Phần 1 · Cơ sở khoa học của việc học thần tốc'),
    ('Phan_2_Ban_Do_Kien_Thuc_DSA', 'Phần 2 · Bản đồ kiến thức DSA'),
    ('Phan_3_Danh_Sach_Bai_Trong_Diem', 'Phần 3 · Danh sách bài trọng điểm'),
    ('Phan_4_Lo_Trinh_Chi_Tiet_7_Ngay', 'Phần 4 · Lộ trình chi tiết 7 ngày'),
    ('Phan_5_Chien_Luoc_On_Tap_Va_Kiem_Tra', 'Phần 5 · Chiến lược ôn tập và kiểm tra'),
    ('Phu_Luc_Bang_Thuat_Ngu', 'Phụ lục'),
]
e = lambda s: html.escape(s, quote=False)


def outline_items(reader, items=None, level=0):
    """Trả về [(level, title, page_index)] theo thứ tự, phẳng hóa cây outline."""
    items = reader.outline if items is None else items
    out = []
    for it in items:
        if isinstance(it, list):
            out += outline_items(reader, it, level + 1)
        else:
            try:
                out.append((level, it.title, reader.get_destination_page_number(it)))
            except Exception:
                pass
    return out


docs = []  # (part_title, doc_title, path, reader, outline)
for folder, ptitle in PARTS:
    for f in sorted(glob.glob(os.path.join(ROOT, folder, '*.pdf'))):
        r = PdfReader(f)
        title = (r.metadata.title if r.metadata and r.metadata.title else os.path.basename(f))
        ol = [x for x in outline_items(r) if x[1].strip() not in ('Mục lục',) and x[2] > 0]  # bỏ tiêu đề bìa
        base = min((x[0] for x in ol), default=0)
        ol = [(lvl - base, t, pg) for lvl, t, pg in ol]
        docs.append((ptitle, title, f, r, ol))


def front_html(offsets):
    """Trang bìa + mục lục chung. offsets[i] = trang (1-based) bắt đầu của tài liệu i trong file gộp."""
    rows = ''
    last_part = None
    for i, (ptitle, title, f, r, ol) in enumerate(docs):
        if ptitle != last_part:
            rows += f'<li class="l2 part"><span class="t">{e(ptitle)}</span></li>'
            last_part = ptitle
        start = offsets[i] if offsets else 0
        code = doc_label(f)
        rows += (f'<li class="l2"><span class="t">{e(code)} · {e(title)}</span><span class="dots"></span>'
                 f'<span class="pg">{start}</span></li>')
        # mục cấp 1 (h2) của tài liệu, bỏ trang bìa và mục lục
        for lvl, t, p in ol:
            if lvl == 0:
                rows += (f'<li class="l3"><span class="t">{e(t)}</span><span class="dots"></span>'
                         f'<span class="pg">{(start + p) if offsets else 0}</span></li>')
    total = sum(len(d[3].pages) for d in docs)
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Giáo trình DSA cấp tốc 7 ngày – Trọn bộ</title>
<link rel="stylesheet" href="style.css">
<style>.toc li.part {{ margin-top: 10pt; color: var(--accent); font-size: 10.6pt; }} .toc li.l3 {{ font-size: 8.6pt; }}</style></head><body>
<section class="cover">
  <div class="top">
    <div class="series">Lộ trình DSA cấp tốc 7 ngày · Trọn bộ 5 phần, 10 tài liệu và phụ lục</div>
    <h1>Giáo trình DSA cấp tốc 7 ngày dựa trên khoa học thần kinh</h1>
    <div class="subtitle">Từ cơ sở khoa học của việc học, bản đồ kiến thức rút ra từ 3.711 bài LeetCode, danh sách bài trọng điểm, lịch học chi tiết từng ngày, đến hệ thống ôn tập và kiểm tra.</div>
  </div>
  <div class="boxes">
    <div class="box"><h4>Năm phần</h4><ul>
      <li>Phần 1: cơ sở khoa học và hệ thống phương pháp</li>
      <li>Phần 2: phân tích dữ liệu và bản đồ kiến thức</li>
      <li>Phần 3: 140 bài trọng điểm và 162 bài luyện thêm</li>
      <li>Phần 4: lộ trình 7 ngày, lịch từng block</li>
      <li>Phần 5: kiểm tra, đáp án, ôn tập dài hạn</li>
      <li>Phụ lục: bảng thuật ngữ Anh – Việt</li></ul></div>
    <div class="box"><h4>Cách đọc file trọn bộ</h4>
      <p style="margin:0">Mỗi tài liệu giữ nguyên trang bìa, mục lục và số trang riêng ở chân trang. Mục lục chung ở trang sau ghi <b>số trang trong file trọn bộ</b> ({total} trang tài liệu, chưa kể phần đầu). Dùng bookmark của trình đọc PDF để nhảy nhanh tới từng phần, tài liệu và mục.</p></div>
  </div>
  <div class="foot">Biên soạn: Claude (Anthropic) theo yêu cầu của người học · Nguồn bài tập: repository lhaochen118-ship-it/LeetCode · Mã nguồn và dữ liệu: thư mục <code>_src/</code> của repository giáo trình.</div>
</section>
<section class="toc" style="page-break-after:auto"><h2>Mục lục chung</h2><ol>{rows}</ol></section>
</body></html>'''


def render_front(offsets, tmpdir):
    src = os.path.join(ROOT, '_src', '.front_tmp.html')
    open(src, 'w', encoding='utf-8').write(front_html(offsets))
    pdf = os.path.join(tmpdir, 'front.pdf')
    env = dict(os.environ, TMPDIR=tmpdir)
    subprocess.run(['node', os.path.join(ROOT, '_src', 'build_pdf.js'), src, pdf, 'Giáo trình DSA cấp tốc 7 ngày · Trọn bộ'],
                   check=True, env=env, stdout=subprocess.DEVNULL)
    os.remove(src)
    return pdf


with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as tmp:
    # lượt 1: biết số trang phần đầu; lượt 2: điền số trang thật
    nfront = len(PdfReader(render_front(None, tmp)).pages)
    for _ in range(3):
        offsets, cur = [], nfront + 1
        for d in docs:
            offsets.append(cur); cur += len(d[3].pages)
        front = render_front(offsets, tmp)
        n2 = len(PdfReader(front).pages)
        if n2 == nfront:
            break
        nfront = n2

    w = PdfWriter()
    for p in PdfReader(front).pages:
        w.add_page(p)
    w.add_outline_item('Bìa và mục lục chung', 0)
    page_base = nfront
    part_nodes = {}
    for i, (ptitle, title, f, r, ol) in enumerate(docs):
        for p in r.pages:
            w.add_page(p)
        if ptitle not in part_nodes:
            part_nodes[ptitle] = w.add_outline_item(ptitle, page_base)
        code = doc_label(f)
        dnode = w.add_outline_item(f'{code} · {title}', page_base, parent=part_nodes[ptitle])
        stack = {-1: dnode}
        for lvl, t, p in ol:
            parent = stack.get(lvl - 1, dnode)
            stack[lvl] = w.add_outline_item(t, page_base + p, parent=parent)
            for k in [k for k in stack if k > lvl]:
                del stack[k]
        page_base += len(r.pages)
    w.add_metadata({'/Title': 'Giáo trình DSA cấp tốc 7 ngày dựa trên khoa học thần kinh – Trọn bộ', '/Author': 'Claude (Anthropic)'})
    w.page_mode = '/UseOutlines'
    with open(OUT, 'wb') as fo:
        w.write(fo)
print('wrote', OUT, 'pages', page_base, 'front', nfront)
