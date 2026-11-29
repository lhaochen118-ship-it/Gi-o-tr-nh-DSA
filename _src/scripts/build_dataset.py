import glob, re, csv, json, os, sys, openpyxl
REPO = '/home/user/lhaochen118-ship-it/leetcode'
DOOCS = sys.argv[1]
OUT = sys.argv[2]

# 1) doocs metadata
meta = {}
for f in glob.glob(os.path.join(DOOCS, 'solution/*/*/README_EN.md')):
    t = open(f, encoding='utf-8').read(4000)
    m = re.match(r'---\n(.*?)\n---', t, re.S)
    if not m: continue
    fm = m.group(1)
    folder = os.path.basename(os.path.dirname(f))
    mid = re.match(r'(\d+)\.', folder)
    if not mid: continue
    pid = int(mid.group(1))
    tags = re.findall(r'^\s+-\s+(.+)$', fm.split('tags:')[1], re.M) if 'tags:' in fm else []
    g = lambda k: (re.search(rf'^{k}:\s*(.+)$', fm, re.M) or [None, None])[1]
    title = re.search(r'#\s*\[\d+\.\s*(.+?)\]\(', t)
    meta[pid] = dict(difficulty_lc=g('difficulty'), rating=g('rating'), source=g('source'),
                     tags=[x.strip() for x in tags], title_doocs=title.group(1) if title else '')

# 1b) premium flag (paid_only) from doocs solution/result.json, if present
premium = {}
urls = {}
rj = os.path.join(DOOCS, 'solution/result.json')
if os.path.exists(rj):
    for q in json.load(open(rj, encoding='utf-8')):
        try:
            premium[int(q['frontend_question_id'])] = bool(q.get('paid_only'))
            urls[int(q['frontend_question_id'])] = q.get('url_en', '')
        except (KeyError, ValueError): pass

# 2) repo list
wb = openpyxl.load_workbook(os.path.join(REPO, 'LeetCode_DSA_Python_3711_Theo_Doi_Tao_Bai_Giang.xlsx'), read_only=True)
ws = wb['Danh muc DSA']
rows = []
for r in ws.iter_rows(min_row=6, values_only=True):
    if r[2] is None: continue
    rows.append(dict(id=int(r[2]), title=r[3], difficulty=r[4], status=r[5], notebook=r[9] or ''))

# 3) notebook topics ("Chủ đề:" line in first cell)
nbtopics = {}
for f in glob.glob(os.path.join(REPO, 'DSA/*/*.ipynb')):
    pid = int(os.path.basename(f)[:4])
    try:
        nb = json.load(open(f, encoding='utf-8'))
        src = ''.join(nb['cells'][0]['source'])
        m = re.search(r'Chủ đề:\**\s*(.+)', src)
        if m: nbtopics[pid] = m.group(1).strip()
    except Exception:
        pass

missing = 0
with open(OUT, 'w', newline='', encoding='utf-8') as fo:
    w = csv.writer(fo)
    w.writerow(['id', 'title', 'difficulty', 'difficulty_lc', 'rating', 'source', 'tags', 'has_notebook', 'notebook', 'notebook_topics', 'premium', 'url'])
    for r in rows:
        m = meta.get(r['id'])
        if not m: missing += 1; m = dict(difficulty_lc='', rating='', source='', tags=[])
        has_nb = os.path.exists(os.path.join(REPO, r['notebook'])) if r['notebook'] else False
        title = m.get('title_doocs') or r['title']
        title = title.replace('🔒', '').strip()
        w.writerow([r['id'], title, r['difficulty'], m['difficulty_lc'] or '', m['rating'] or '', m['source'] or '',
                    ';'.join(m['tags']), int(has_nb), r['notebook'] if has_nb else '', nbtopics.get(r['id'], ''),
                    {True: 1, False: 0}.get(premium.get(r['id']), ''), urls.get(r['id'], '')])
print('rows', len(rows), 'missing meta', missing, 'nb topics', len(nbtopics))
