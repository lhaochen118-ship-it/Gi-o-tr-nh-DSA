"""Sinh các đoạn HTML cho Phần 5 và kiểm tra: bài nằm ngoài Phần 3/4, không Premium, không lặp.
Chạy: python3 -I _src/scripts/render_phan5.py
"""
import csv, collections, html, importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
GEN = os.path.join(ROOT, 'phan5', 'gen'); os.makedirs(GEN, exist_ok=True)
spec = importlib.util.spec_from_file_location('t', os.path.join(HERE, 'phan5_tests.py'))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
R = {int(r['id']): r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'dsa_3711_tags.csv'), encoding='utf-8'))}
used = {int(r['id']) for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'phan3_danh_sach_bai.csv'), encoding='utf-8'))} | {1004, 236}
e = lambda s: html.escape(str(s), quote=False)
def link(i): return f'<a href="{e(R[i]["url"])}">{i} · {e(R[i]["title"])}</a>'
def diff(i): d = R[i]['difficulty']; return f'<span class="dz {d[0]}">{d}</span>'
def rt(i): return f'{int(float(R[i]["rating"])):,}'.replace(',', '.') if R[i]['rating'] else '—'

ids = [p[0] for t in T.TESTS for p in t[4]] + [p[0] for s in T.SPRINTS for p in s[3]]
c = collections.Counter(ids); bad = []
for i in ids:
    if i not in R: bad.append(f'missing {i}'); continue
    if R[i]['premium'] == '1': bad.append(f'premium {i}')
    if i in used: bad.append(f'used in part 3/4: {i}')
bad += [f'dup {i}' for i, n in c.items() if n > 1]

# đề (không đáp án) + đáp án riêng
tests = ''; keys = ''
for code, name, when, mins, items in T.TESTS:
    tests += (f'<div class="pc3 small-card"><h3 class="ph" id="t-{code}" data-toc="{code} · {e(name)}"><span class="code">{code}</span>'
              f'<span class="nm">{e(name)}</span><span class="wt">{mins} phút</span></h3>'
              f'<div class="pre"><b>Khi nào:</b> {e(when)}</div><table class="roles"><tbody>')
    for i, pos, node, ans, cx in items:
        tests += f'<tr><td class="rcol"><b>{e(pos)}</b></td><td>{link(i)}</td><td class="c" style="width:12%">{diff(i)}</td><td class="c" style="width:12%">rating {rt(i)}</td></tr>'
    tests += '</tbody></table></div>'
    keys += f'<h4>{code} · {e(name)}</h4><table class="compact"><thead><tr><th style="width:30%">Bài</th><th style="width:12%">Nút</th><th>Ý chính</th><th style="width:11%">Độ phức tạp</th></tr></thead><tbody>'
    for i, pos, node, ans, cx in items:
        keys += f'<tr><td>{link(i)}</td><td>{e(node)}</td><td>{e(ans)}</td><td>{e(cx)}</td></tr>'
    keys += '</tbody></table>'
open(os.path.join(GEN, 'tests.html'), 'w', encoding='utf-8').write(tests)
open(os.path.join(GEN, 'test_keys.html'), 'w', encoding='utf-8').write(keys)

spr = ''; skeys = ''
for n, when, scope, items in T.SPRINTS:
    spr += (f'<div class="pc3 small-card"><h3 class="ph" id="sp-{n}" data-toc="Lượt {n} · {e(when)}"><span class="code">Lượt {n}</span>'
            f'<span class="nm">{e(when)}</span><span class="wt">{len(items)} đề · {len(items)} phút</span></h3>'
            f'<div class="pre"><b>Phạm vi:</b> {e(scope)}</div><table class="roles"><thead><tr><th style="width:4%">#</th><th style="width:46%">Bài (chỉ đọc đề và ràng buộc)</th>'
            '<th>Dạng đoán được</th><th style="width:22%">Tín hiệu</th><th style="width:12%">Độ phức tạp</th></tr></thead><tbody>')
    for k, (i, node, ans) in enumerate(items, 1):
        spr += f'<tr><td class="c">{k}</td><td>{link(i)} {diff(i)}</td><td></td><td></td><td></td></tr>'
    spr += '</tbody></table></div>'
    skeys += f'<h4>Lượt {n} · {e(when)}</h4><table class="compact"><thead><tr><th style="width:4%">#</th><th style="width:34%">Bài</th><th style="width:11%">Nút</th><th>Tín hiệu → cách làm</th></tr></thead><tbody>'
    for k, (i, node, ans) in enumerate(items, 1):
        skeys += f'<tr><td class="c">{k}</td><td>{link(i)}</td><td>{e(node)}</td><td>{e(ans)}</td></tr>'
    skeys += '</tbody></table>'
open(os.path.join(GEN, 'sprints.html'), 'w', encoding='utf-8').write(spr)
open(os.path.join(GEN, 'sprint_keys.html'), 'w', encoding='utf-8').write(skeys)
print('problems:', bad or 'none', '| tests', sum(len(t[4]) for t in T.TESTS), '| sprint items', sum(len(s[3]) for s in T.SPRINTS))
