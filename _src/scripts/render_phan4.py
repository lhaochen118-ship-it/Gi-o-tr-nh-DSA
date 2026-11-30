"""Sinh các đoạn HTML cho Phần 4 từ phan4_plan.py (+ phan3_selection.py, dsa_3711_tags.csv).
Ước lượng thời lượng mỗi block và kiểm tra trùng lặp bài trong lịch.
Chạy: python3 -I _src/scripts/render_phan4.py
"""
import csv, collections, html, importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
GEN = os.path.join(ROOT, 'phan4', 'gen')
os.makedirs(GEN, exist_ok=True)
REPO_NB = 'https://github.com/lhaochen118-ship-it/LeetCode/blob/main/'


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


plan = load('phan4_plan'); sel = load('phan3_selection')
R = {int(r['id']): r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'dsa_3711_tags.csv'), encoding='utf-8'))}
NODE_NAME = {n['code']: n['name'] for n in sel.NODES}
NODE_NAME.update({'F1': 'Độ phức tạp', 'T': 'Tổng hợp'})

KIND = {'P': ('P', 'Nguyên mẫu'), 'p': ('P', 'Nguyên mẫu (nút nhẹ)'), 'I': ('I', 'Đồng cấu'), 'i': ('I', 'Đồng cấu (nút nhẹ)'),
        'D': ('D', 'Phân biệt'), 'C': ('C', 'Kết hợp'), 'T': ('T', 'Tổng hợp'), 'R': ('R', 'Giải lại'),
        'X': ('X', 'Bài trộn'), 'M': ('M', 'Mock')}
EST = {'P': {'Easy': 25, 'Medium': 40, 'Hard': 50}, 'p': {'Easy': 15, 'Medium': 25, 'Hard': 35},
       'I': {'Easy': 15, 'Medium': 25, 'Hard': 35}, 'i': {'Easy': 15, 'Medium': 15, 'Hard': 25},
       'D': {'Easy': 15, 'Medium': 25, 'Hard': 35}, 'C': {'Easy': 30, 'Medium': 40, 'Hard': 45},
       'T': {'Easy': 30, 'Medium': 45, 'Hard': 45}, 'R': {'Easy': 8, 'Medium': 12, 'Hard': 20},
       'X': {'Easy': 12, 'Medium': 22, 'Hard': 35}, 'M': {'Easy': 30, 'Medium': 30, 'Hard': 30}}
INT = {'hi': ('CAO', 'hi'), 'md': ('VỪA', 'md'), 'lo': ('NHẸ', 'lo')}


def e(s):
    return html.escape(str(s), quote=False)


def num(x):
    return f'{int(float(x)):,}'.replace(',', '.')


def est(item):
    if isinstance(item[0], str):
        return item[1]
    i, k = item[0], item[1]
    return EST[k][R[i]['difficulty']]


def plink(i):
    r = R[i]
    return f'<a href="{e(r["url"])}">{i} · {e(r["title"])}</a>'


def diff(i):
    d = R[i]['difficulty']
    return f'<span class="dz {d[0]}">{d}</span>'


def nbl(i):
    r = R[i]
    return f' · <a href="{REPO_NB}{e(r["notebook"])}">notebook</a>' if r['has_notebook'] == '1' else ''


def rl(k):
    code = KIND[k][0]
    cls = {'R': 'R', 'X': 'X', 'M': 'Mk'}.get(code, code)
    return f'<span class="rl {cls}">{code}</span>'


# ------------------------------------------------------------------ checks
used = collections.Counter(); problems = []
for d in plan.DAYS:
    for b, items in d['blocks'].items():
        for it in items:
            if not isinstance(it[0], str) and it[1] != 'R':
                used[it[0]] += 1
for i, c in used.items():
    if c > 1:
        problems.append(f'lặp {i} x{c}')
    if R[i]['premium'] == '1':
        problems.append(f'premium {i}')
main_ids = set()
for n in sel.NODES:
    for role in 'PIDC':
        if n.get(role):
            main_ids.add(n[role]['id'])
main_ids |= {x['id'] for x in sel.SYNTH}
opt_ids = {it[0] for d in plan.DAYS for it in d['optional']}
maint_ids = {i for m in plan.MAINTAIN for i in m[3]}
not_sched = sorted(main_ids - set(used) - opt_ids)

# ------------------------------------------------------------------ load table + per-day stats
load_rows = []
day_stats = {}
for d in plan.DAYS:
    row = {}
    cnt = collections.Counter()
    for code, time_, name, cap, inten in plan.BLOCKS:
        items = d['blocks'].get(code, [])
        if code == 'W':
            row[code] = (30, cap)
            continue
        m = sum(est(it) for it in items)
        row[code] = (m, cap)
        for it in items:
            if not isinstance(it[0], str):
                cnt[KIND[it[1]][0]] += 1
    load_rows.append((d['day'], row))
    day_stats[d['day']] = cnt

lt = '<table class="compact"><thead><tr><th>Ngày</th>' + ''.join(
    f'<th class="c">{b[0]}<br><span class="small" style="color:#cfe0f5">{b[3]}′</span></th>' for b in plan.BLOCKS if b[0] != 'W') + \
    '<th class="c">Tổng giờ làm bài</th><th class="c">Mới (P+I)</th><th class="c">D/C/T</th><th class="c">Ôn (R+X)</th></tr></thead><tbody>'
for day, row in load_rows:
    cells = ''
    tot = 0
    for b in plan.BLOCKS:
        if b[0] == 'W':
            continue
        m, cap = row[b[0]]
        tot += m
        warn = ' style="color:#a12a2a;font-weight:700"' if m > cap * 1.1 else ''
        cells += f'<td class="c"{warn}>{m}′</td>'
    c = day_stats[day]
    lt += (f'<tr><td class="c"><b>{day}</b></td>{cells}<td class="c"><b>{tot // 60} giờ {tot % 60:02d}′</b></td>'
           f'<td class="c">{c["P"] + c["I"]}</td><td class="c">{c["D"] + c["C"] + c["T"]}</td><td class="c">{c["R"] + c["X"]}</td></tr>')
lt += '</tbody></table>'
open(os.path.join(GEN, 'load.html'), 'w', encoding='utf-8').write(lt)

# ------------------------------------------------------------------ overview table (4.1)
ov = ('<table class="compact"><thead><tr><th style="width:6%">Ngày</th><th style="width:24%">Chủ đề</th><th style="width:20%">Nút kiến thức</th>'
      '<th style="width:20%">Bài nguyên mẫu (P; ngày 7: T)</th><th>Ý chính trong ngày</th></tr></thead><tbody>')
for d in plan.DAYS:
    ps = [it[0] for b in d['blocks'].values() for it in b if not isinstance(it[0], str) and it[1] in 'Pp']
    if d['day'] == 7:
        ps = [it[0] for b in d['blocks'].values() for it in b if not isinstance(it[0], str) and it[1] == 'T']
    ov += (f'<tr><td class="c"><b>{d["day"]}</b></td><td><b>{e(d["title"])}</b></td><td>{", ".join(d["nodes"])}</td>'
           f'<td>{", ".join(str(x) for x in ps)}</td><td>{e(d["focus"])}</td></tr>')
ov += '</tbody></table>'
open(os.path.join(GEN, 'overview.html'), 'w', encoding='utf-8').write(ov)

# ------------------------------------------------------------------ spaced repetition matrix with ids (4.1)
sr = ('<table class="compact"><thead><tr><th style="width:8%">Ngày</th><th style="width:30%">Giải lại D+1 (11:30)</th>'
      '<th style="width:30%">Ôn D+3 (khởi động sáng)</th><th>Bài trộn đan xen (block 4) và bài ôn khác</th></tr></thead><tbody>')
for d in plan.DAYS:
    rr = ', '.join(f'{it[0]} ({NODE_NAME.get(it[2], it[2])})' for it in d['blocks'].get('R', []) if not isinstance(it[0], str) and it[1] == 'R') or '—'
    d3 = next((w for w in d['warmup'] if 'D+3' in w), '—')
    xx = ', '.join(f'{it[0]} ({it[2]})' for b in d['blocks'].values() for it in b if not isinstance(it[0], str) and it[1] == 'X') or '—'
    sr += f'<tr><td class="c"><b>{d["day"]}</b></td><td>{e(rr)}</td><td>{e(d3)}</td><td>{e(xx)}</td></tr>'
sr += '</tbody></table>'
open(os.path.join(GEN, 'spaced.html'), 'w', encoding='utf-8').write(sr)

# ------------------------------------------------------------------ maintenance (4.1)
mt = ('<table class="compact"><thead><tr><th style="width:11%">Mốc</th><th class="c" style="width:9%">Thời lượng</th>'
      '<th style="width:38%">Nội dung</th><th>Bài gợi ý</th></tr></thead><tbody>')
for when, mins, what, ids in plan.MAINTAIN:
    lst = '<br>'.join(f'{plink(i)} {diff(i)}' for i in ids) or '—'
    mt += f'<tr><td><b>{e(when)}</b></td><td class="c">{mins}′</td><td>{e(what)}</td><td>{lst}</td></tr>'
mt += '</tbody></table>'
open(os.path.join(GEN, 'maintain.html'), 'w', encoding='utf-8').write(mt)

bank = ('<p>' + ', '.join(f'{plink(i)}' for i in not_sched) + '</p>') if not_sched else '<p>—</p>'
open(os.path.join(GEN, 'bank.html'), 'w', encoding='utf-8').write(bank)

# ------------------------------------------------------------------ per-day sections (4.2)
out = ''
for d in plan.DAYS:
    c = day_stats[d['day']]
    out += f'<h2 id="d{d["day"]}" class="newpage">Ngày {d["day"]} · {e(d["title"])}</h2>'
    out += f'<p class="lead">{e(d["focus"])}</p>'
    nodes = ', '.join(f'<b>{n}</b> {e(NODE_NAME.get(n, ""))}' for n in d['nodes'])
    out += (f'<div class="grid2"><div class="card"><h5>Hôm nay học gì</h5><p style="margin:0">{nodes}</p></div>'
            '<div class="card"><h5>Mục tiêu: hết ngày này, bạn cần làm được</h5><ul>' + ''.join(f'<li>{e(g)}</li>' for g in d['goals']) + '</ul></div></div>')
    # old knowledge
    olds = d['warmup'][:]
    rr = [it for it in d['blocks'].get('R', []) if not isinstance(it[0], str) and it[1] == 'R']
    if rr:
        olds.append('Giải lại D+1: ' + ', '.join(f'{it[0]} {R[it[0]]["title"]}' for it in rr))
    xx = [it for b in d['blocks'].values() for it in b if not isinstance(it[0], str) and it[1] == 'X']
    if xx:
        olds.append('Bài trộn đan xen: ' + ', '.join(f'{it[0]} ({it[2]})' for it in xx))
    out += '<h3 id="d%d-1" data-toc="Kiến thức cũ cần ôn">Kiến thức cũ cần ôn</h3><ul>' % d['day'] + ''.join(f'<li>{e(o)}</li>' for o in olds) + '</ul>'
    # timetable
    out += '<h3 id="d%d-2" data-toc="Lịch học và danh sách bài">Lịch học và danh sách bài</h3>' % d['day']
    out += ('<table class="tl compact sched"><thead><tr><th style="width:12%">Giờ</th><th style="width:20%">Block</th>'
            '<th>Bài (theo thứ tự) · vai trò · nút</th><th class="c" style="width:9%">Ước tính</th></tr></thead><tbody>')
    for code, time_, name, cap, inten in plan.BLOCKS:
        if code == 'W':
            body = '<ul class="plain">' + ''.join(f'<li>{e(w)}</li>' for w in d['warmup']) + '</ul>'
            out += (f'<tr><td>{time_}</td><td><span class="int {INT[inten][1]}">{INT[inten][0]}</span> {e(name)}</td><td>{body}</td><td class="c">30′</td></tr>')
            continue
        items = d['blocks'].get(code, [])
        if not items:
            continue
        lis = ''
        tot = 0
        for it in items:
            m = est(it); tot += m
            if isinstance(it[0], str):
                lis += f'<li class="txt">{e(it[0])}{f" <span class=small>({m}′)</span>" if m else ""}</li>'
            else:
                i, k, node = it
                lis += (f'<li>{rl(k)} {plink(i)} {diff(i)} <span class="small">· {KIND[k][1]} · {node}{nbl(i)} · {m}′</span></li>')
        note = f'<div class="small">{e(d["rslot"])}</div>' if code == 'R' and d['rslot'] else ''
        out += (f'<tr><td>{time_}</td><td><span class="int {INT[inten][1]}">{INT[inten][0]}</span> {e(name)}</td>'
                f'<td><ul class="plain">{lis}</ul>{note}</td><td class="c">{tot}′ / {cap}′</td></tr>')
    out += ('<tr><td>20:00–20:40</td><td><span class="int lo">NHẸ</span> Tổng kết và dạy lại</td><td>Viết thẻ dạng bài, soạn thẻ Anki, ghi sổ lỗi và nhật ký ngày. Dạy lại, tức giảng bằng lời của bạn như cho người chưa biết (thường 3–5′ mỗi chủ đề): '
            + '; '.join(e(t) for t in d['teach']) + '</td><td class="c">40′</td></tr>')
    if d['incubate']:
        out += (f'<tr><td>20:40–21:00</td><td><span class="int lo">NHẸ</span> Ủ bài</td><td>Đọc đề nhưng chưa giải: {plink(d["incubate"])} {diff(d["incubate"])}. '
                'Để sáng mai, lúc đầu óc tỉnh táo, bạn mới giải.</td><td class="c">20′</td></tr>')
    out += '</tbody></table>'
    out += '<p class="small">Giờ nghỉ và vận động vẫn theo lịch ngày chuẩn (Tài liệu 1.2, Mục 14): nghỉ 09:20–09:40, ăn trưa và ngủ trưa 12:00–13:30, vận động 15:20–16:00, ăn tối 17:30–19:00, thư giãn 21:00–22:30, ngủ 22:30–06:30.</p>'
    if d['optional']:
        out += ('<h3 id="d%d-3" data-toc="Nếu còn thời gian">Nếu còn thời gian (xếp theo thứ tự ưu tiên)</h3><ul class="plain inline">' % d['day']
                + ''.join(f'<li>{rl(k)} {plink(i)} {diff(i)} <span class="small">· {node}</span></li>' for i, k, node in d['optional']) + '</ul>')
    out += (f'<div class="box dsa"><span class="bt">Tiêu chí tự kiểm tra</span><p>{e(d["check"])} '
            'Cuối ngày, bạn ghi vào nhật ký ngày: tỷ lệ bài giải lại đạt, tỷ lệ nhận diện dạng đúng, số bài phải dùng gợi ý cấp 3 trở lên. '
            'Con số nào dưới ngưỡng thì bạn làm theo quy tắc tự điều chỉnh (Tài liệu 4.1, Mục 6).</p></div>')
open(os.path.join(GEN, 'days.html'), 'w', encoding='utf-8').write(out)

print('problems:', problems or 'none')
print('scheduled problems:', len(used), '| part-3 main not scheduled in-course (→ bank):', not_sched)
for day, row in load_rows:
    print(day, {k: v[0] for k, v in row.items()})
