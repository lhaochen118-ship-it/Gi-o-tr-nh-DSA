"""Sinh các đoạn HTML (bảng, thẻ bài, thống kê) cho Phần 3 từ phan3_selection.py
và _src/data/dsa_3711_tags.csv; xuất thêm danh sách bài dạng CSV.

Chạy: python3 -I _src/scripts/render_phan3.py
"""
import csv, collections, html, importlib.util, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
GEN = os.path.join(ROOT, 'phan3', 'gen')
os.makedirs(GEN, exist_ok=True)
REPO_NB = 'https://github.com/lhaochen118-ship-it/LeetCode/blob/main/'

spec = importlib.util.spec_from_file_location('sel', os.path.join(HERE, 'phan3_selection.py'))
sel = importlib.util.module_from_spec(spec); spec.loader.exec_module(sel)
R = {int(r['id']): r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'dsa_3711_tags.csv'), encoding='utf-8'))}

ROLE = {
    'P': ('P', 'Nguyên mẫu', 'Học kiến thức mới'),
    'I': ('I', 'Đồng cấu', 'Củng cố'),
    'D': ('D', 'Phân biệt / biến thể', 'Mở rộng cách dùng'),
    'C': ('C', 'Kết hợp', 'Nâng cao: kết hợp nhiều kỹ thuật'),
    'T': ('T', 'Tổng hợp', 'Tổng hợp cuối khóa (ngày 7)'),
}
PRAC = {'cc': 'Củng cố', 'bt': 'Biến thể', 'nc': 'Nâng cao'}
WEIGHT = {'đầy đủ': 'Nút đầy đủ', 'nhẹ': 'Nút nhẹ', 'mở rộng': 'Nút mở rộng'}
DIFF_VI = {'Easy': 'Easy', 'Medium': 'Medium', 'Hard': 'Hard'}


def e(s):
    return html.escape(str(s), quote=False)


def num(x):
    return f'{int(x):,}'.replace(',', '.')


def prob(i):
    r = R[i]
    return dict(id=i, title=r['title'], diff=r['difficulty'], rating=r['rating'], url=r['url'],
                nb=r['notebook'] if r['has_notebook'] == '1' else '', tags=r['tags'], premium=r['premium'])


def link(p, short=False):
    t = p['title'] if not short else (p['title'][:46] + ('…' if len(p['title']) > 46 else ''))
    return f'<a href="{e(p["url"])}">{p["id"]} · {e(t)}</a>'


def diff(p):
    return f'<span class="dz {p["diff"][0]}">{p["diff"]}</span>'


def rating(p):
    return num(p['rating']) if p['rating'] else '—'


def nb(p):
    return f'<a href="{REPO_NB}{e(p["nb"])}">có</a>' if p['nb'] else '—'


# ------------------------------------------------------------------ gather
rows = []  # main list rows
for n in sel.NODES:
    for role in 'PIDC':
        x = n.get(role)
        if not x:
            continue
        p = prob(x['id'])
        rows.append(dict(day=n['day'], node=n['code'], node_name=n['name'], weight=n['weight'], role=role,
                         why=x.get('why', ''), form=x.get('form', ''), key=x.get('key', ''), **p))
for x in sel.SYNTH:
    p = prob(x['id'])
    rows.append(dict(day=7, node='T', node_name='Tổng hợp', weight='', role='T', why=x['why'], form=x['combo'],
                     key=x['nodes'], **p))
prac_rows = []
for n in sel.NODES:
    for k in ('cc', 'bt', 'nc'):
        for i in n[k]:
            p = prob(i)
            prac_rows.append(dict(day=n['day'], node=n['code'], node_name=n['name'], kind=k, **p))

# ------------------------------------------------------------------ CSV export
with open(os.path.join(ROOT, 'data', 'phan3_danh_sach_bai.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['ngay', 'nut', 'ten_nut', 'loai', 'vai_tro', 'id', 'ten_bai', 'do_kho', 'rating', 'notebook', 'url', 'ghi_chu'])
    for r in rows:
        w.writerow([r['day'], r['node'], r['node_name'], 'trong_diem', ROLE[r['role']][1], r['id'], r['title'], r['diff'],
                    r['rating'], r['nb'], r['url'], (r['form'] + ' — ' if r['form'] else '') + r['why'].replace('<i>', '').replace('</i>', '')])
    for r in prac_rows:
        w.writerow([r['day'], r['node'], r['node_name'], 'luyen_them', PRAC[r['kind']], r['id'], r['title'], r['diff'],
                    r['rating'], r['nb'], r['url'], ''])

# ------------------------------------------------------------------ stats
def pct(a, b):
    return f'{100 * a / b:.0f}%' if b else '—'


by_role = collections.defaultdict(list)
for r in rows:
    by_role[r['role']].append(r)
stats = '<table class="compact"><thead><tr><th>Vai trò</th><th class="c">Số bài</th><th class="c">Easy</th><th class="c">Medium</th><th class="c">Hard</th><th class="c">Có rating</th><th class="c">Rating trung vị</th><th class="c">Có notebook</th><th class="c">ID trung vị</th></tr></thead><tbody>'
tot = dict(n=0, E=0, M=0, H=0, rt=[], nb=0, ids=[])
for k in 'PIDCT':
    L = by_role[k]
    E = sum(r['diff'] == 'Easy' for r in L); M = sum(r['diff'] == 'Medium' for r in L); H = sum(r['diff'] == 'Hard' for r in L)
    rts = [float(r['rating']) for r in L if r['rating']]
    nbc = sum(1 for r in L if r['nb'])
    ids = [r['id'] for r in L]
    tot['n'] += len(L); tot['E'] += E; tot['M'] += M; tot['H'] += H; tot['rt'] += rts; tot['nb'] += nbc; tot['ids'] += ids
    stats += (f'<tr><td><b>{ROLE[k][0]}</b> · {ROLE[k][1]}</td><td class="c">{len(L)}</td><td class="c">{E}</td><td class="c">{M}</td>'
              f'<td class="c">{H}</td><td class="c">{len(rts)}</td><td class="c">{num(st.median(rts)) if rts else "—"}</td>'
              f'<td class="c">{nbc} ({pct(nbc, len(L))})</td><td class="c">{num(st.median(ids))}</td></tr>')
stats += (f'<tr><td><b>Tổng bài trọng điểm</b></td><td class="c"><b>{tot["n"]}</b></td><td class="c">{tot["E"]}</td><td class="c">{tot["M"]}</td>'
          f'<td class="c">{tot["H"]}</td><td class="c">{len(tot["rt"])}</td><td class="c">{num(st.median(tot["rt"]))}</td>'
          f'<td class="c">{tot["nb"]} ({pct(tot["nb"], tot["n"])})</td><td class="c">{num(st.median(tot["ids"]))}</td></tr>')
pE = sum(r['diff'] == 'Easy' for r in prac_rows); pM = sum(r['diff'] == 'Medium' for r in prac_rows); pH = sum(r['diff'] == 'Hard' for r in prac_rows)
prt = [float(r['rating']) for r in prac_rows if r['rating']]
pnb = sum(1 for r in prac_rows if r['nb'])
stats += (f'<tr><td>Bài luyện thêm (củng cố, biến thể, nâng cao)</td><td class="c">{len(prac_rows)}</td><td class="c">{pE}</td><td class="c">{pM}</td>'
          f'<td class="c">{pH}</td><td class="c">{len(prt)}</td><td class="c">{num(st.median(prt)) if prt else "—"}</td>'
          f'<td class="c">{pnb} ({pct(pnb, len(prac_rows))})</td><td class="c">—</td></tr>')
stats += '</tbody></table>'
open(os.path.join(GEN, 'stats.html'), 'w', encoding='utf-8').write(stats)

# tags covered
tags_main = collections.Counter(t for r in rows for t in r['tags'].split(';') if t)
all_tags = collections.Counter(t for r in R.values() for t in r['tags'].split(';') if t)
top30 = [t for t, _ in all_tags.most_common(30)]
cov = sum(1 for t in top30 if tags_main[t] > 0)
missing = [t for t in top30 if tags_main[t] == 0]
rating_bands = collections.Counter()
for r in rows:
    if r['rating']:
        v = float(r['rating'])
        rating_bands['<1400' if v < 1400 else '1400-1900' if v < 1900 else '1900-2200' if v <= 2200 else '>2200'] += 1
summary = dict(main=tot['n'], prac=len(prac_rows), nodes=len(sel.NODES), synth=len(sel.SYNTH),
               P=len(by_role['P']), I=len(by_role['I']), D=len(by_role['D']), C=len(by_role['C']), T=len(by_role['T']),
               E=tot['E'], M=tot['M'], H=tot['H'], nb=tot['nb'], nbpct=pct(tot['nb'], tot['n']),
               rated=len(tot['rt']), med=num(st.median(tot['rt'])), top30cov=cov, top30missing=missing,
               bands=dict(rating_bands), premium=sum(1 for r in rows + prac_rows if r['premium'] == '1'),
               uniq=len({r['id'] for r in rows} | {r['id'] for r in prac_rows}))
open(os.path.join(GEN, 'summary.txt'), 'w', encoding='utf-8').write(repr(summary))

# ------------------------------------------------------------------ master table (3.1)
DAYS = {1: 'Ngày 1 · Nền tảng, two pointers, prefix sum', 2: 'Ngày 2 · Sliding window, binary search, stack',
        3: 'Ngày 3 · Đệ quy, linked list, cây, BST, memoization', 4: 'Ngày 4 · Backtracking, heap, greedy, khoảng, thiết kế',
        5: 'Ngày 5 · Quy hoạch động', 6: 'Ngày 6 · Đồ thị, union-find, Dijkstra, trie', 7: 'Ngày 7 · Tổng hợp'}
m = ''
for d in range(1, 8):
    L = [r for r in rows if r['day'] == d]
    if not L:
        continue
    m += f'<h3 id="d{d}">{DAYS[d]}</h3>'
    m += ('<table class="compact dense mt"><thead><tr><th style="width:7%">Nút</th><th style="width:5%">Vai trò</th>'
          '<th style="width:29%">Bài</th><th style="width:8%">Độ khó</th><th class="c" style="width:7%">Rating</th>'
          '<th class="c" style="width:7%">Notebook</th><th>Dạng bài / ý chính</th></tr></thead><tbody>')
    last = None
    for r in L:
        nodecell = f'<b>{r["node"]}</b>' if r['node'] != last else ''
        last = r['node']
        form = r['form'] if r['role'] in 'PT' else r['why'].split('. ')[0]
        form = form.replace('<i>', '').replace('</i>', '')
        if len(form) > 120:
            form = form[:118].rsplit(' ', 1)[0] + '…'
        cls = ' class="prow"' if r['role'] == 'P' else ''
        m += (f'<tr{cls}><td>{nodecell}</td><td class="c"><span class="rl {r["role"]}">{r["role"]}</span></td><td>{link(r)}</td>'
              f'<td>{diff(r)}</td><td class="c">{rating(r)}</td><td class="c">{nb(r)}</td><td>{e(form)}</td></tr>')
    m += '</tbody></table>'
open(os.path.join(GEN, 'master.html'), 'w', encoding='utf-8').write(m)

# node index table (3.1)
ix = ('<table class="compact"><thead><tr><th>Ngày</th><th>Mã</th><th>Nút kiến thức</th><th>Loại nút</th><th>Tiên quyết</th>'
      '<th class="c">P</th><th class="c">I</th><th class="c">D</th><th class="c">C</th><th class="c">Luyện thêm</th></tr></thead><tbody>')
for n in sel.NODES:
    cnt = sum(len(n[k]) for k in ('cc', 'bt', 'nc'))
    cell = lambda role: str(n[role]['id']) if n.get(role) else '—'
    ix += (f'<tr><td class="c">{n["day"]}</td><td><b>{n["code"]}</b></td><td>{e(n["name"])}</td><td>{WEIGHT[n["weight"]]}</td>'
           f'<td>{e(n["prereq"])}</td><td class="c">{cell("P")}</td><td class="c">{cell("I")}</td><td class="c">{cell("D")}</td>'
           f'<td class="c">{cell("C")}</td><td class="c">{cnt}</td></tr>')
ix += '</tbody></table>'
open(os.path.join(GEN, 'node_index.html'), 'w', encoding='utf-8').write(ix)

# per-day counts
pd_ = ('<table class="compact"><thead><tr><th>Ngày</th><th class="c">Số nút</th><th class="c">P</th><th class="c">I</th><th class="c">D</th>'
       '<th class="c">C</th><th class="c">T</th><th class="c">Tầng A (P+I)</th><th class="c">Tổng trọng điểm</th><th class="c">Luyện thêm</th></tr></thead><tbody>')
for d in range(1, 8):
    L = [r for r in rows if r['day'] == d]
    c = collections.Counter(r['role'] for r in L)
    nn = len([n for n in sel.NODES if n['day'] == d])
    pr = sum(1 for r in prac_rows if r['day'] == d)
    pd_ += (f'<tr><td class="c"><b>{d}</b></td><td class="c">{nn or "—"}</td><td class="c">{c["P"]}</td><td class="c">{c["I"]}</td>'
            f'<td class="c">{c["D"]}</td><td class="c">{c["C"]}</td><td class="c">{c["T"]}</td><td class="c">{c["P"] + c["I"]}</td>'
            f'<td class="c"><b>{len(L)}</b></td><td class="c">{pr}</td></tr>')
pd_ += '</tbody></table>'
open(os.path.join(GEN, 'per_day.html'), 'w', encoding='utf-8').write(pd_)

# synth table
sy = ('<table class="compact"><thead><tr><th style="width:34%">Bài</th><th style="width:9%">Độ khó</th><th class="c">Rating</th>'
      '<th style="width:24%">Tổ hợp kỹ thuật</th><th>Nút liên quan</th></tr></thead><tbody>')
for x in sel.SYNTH:
    p = prob(x['id'])
    sy += (f'<tr><td>{link(p)}</td><td>{diff(p)}</td><td class="c">{rating(p)}</td><td>{e(x["combo"])}</td><td>{e(x["nodes"])}</td></tr>')
sy += '</tbody></table>'
open(os.path.join(GEN, 'synth.html'), 'w', encoding='utf-8').write(sy)

# ------------------------------------------------------------------ node cards (3.2)
cards = ''
for d in range(1, 7):
    NL = [n for n in sel.NODES if n['day'] == d]
    cards += f'<h2 id="n{d}" class="newpage">{DAYS[d]}</h2>'
    for n in NL:
        P = prob(n['P']['id'])
        cards += (f'<div class="pc3"><h3 class="ph" id="c-{n["code"]}" data-toc="{n["code"]} · {e(n["name"])}">'
                  f'<span class="code">{n["code"]}</span><span class="nm">{e(n["name"])}</span>'
                  f'<span class="wt">{WEIGHT[n["weight"]]}</span></h3>')
        cards += f'<div class="pre"><b>Kiến thức tiên quyết:</b> {e(n["prereq"])}</div>'
        cards += ('<div class="pmain"><div class="ptitle"><span class="rl P">P</span> '
                  f'{link(P)} <span class="meta3">{diff(P)} · rating {rating(P)} · notebook {nb(P)}</span></div>'
                  '<div class="nb">'
                  f'<div>Dạng bài và kiến thức</div><div>{n["P"]["form"]}</div>'
                  f'<div>Lý do chọn</div><div>{n["P"]["why"]}</div>'
                  f'<div>Ý then chốt</div><div>{n["P"]["key"]}</div>'
                  f'<div>Vai trò</div><div>{ROLE["P"][2]}</div>'
                  '</div></div>')
        sub = [(role, n[role]) for role in 'IDC' if n.get(role)]
        if sub:
            cards += '<table class="roles"><tbody>'
            for role, x in sub:
                p = prob(x['id'])
                cards += (f'<tr><td class="rcol"><span class="rl {role}">{role}</span> {ROLE[role][1]}<br><span class="small">{ROLE[role][2]}</span></td>'
                          f'<td class="pcol">{link(p)}<br><span class="meta3">{diff(p)} · rating {rating(p)} · notebook {nb(p)}</span></td>'
                          f'<td>{x["why"]}</td></tr>')
            cards += '</tbody></table>'
        if any(n[k] for k in ('cc', 'bt', 'nc')):
            cards += '<div class="prac3">'
            for k in ('cc', 'bt', 'nc'):
                items = ''.join(f'<li>{link(prob(i), True)} {diff(prob(i))}</li>' for i in n[k]) or '<li class="small">—</li>'
                cards += f'<div><h5>{PRAC[k]}</h5><ul>{items}</ul></div>'
            cards += '</div>'
        cards += '</div>'
open(os.path.join(GEN, 'cards.html'), 'w', encoding='utf-8').write(cards)

syc = ''
for x in sel.SYNTH:
    p = prob(x['id'])
    syc += (f'<div class="pc3 small-card"><div class="ptitle"><span class="rl T">T</span> {link(p)} '
            f'<span class="meta3">{diff(p)} · rating {rating(p)} · notebook {nb(p)}</span></div>'
            f'<div class="nb"><div>Tổ hợp</div><div>{e(x["combo"])} <span class="small">(nút {e(x["nodes"])})</span></div>'
            f'<div>Ý chính</div><div>{e(x["why"])}</div></div></div>')
open(os.path.join(GEN, 'synth_cards.html'), 'w', encoding='utf-8').write(syc)
print(summary)
