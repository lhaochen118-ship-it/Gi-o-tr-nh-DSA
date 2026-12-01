import csv, collections, statistics as st, json, itertools, math, sys, os
OUT = sys.argv[1]
R=list(csv.DictReader(open('/home/user/Gi-o-tr-nh-DSA/_src/data/dsa_3711_tags.csv',encoding='utf-8')))
for r in R:
    r['T']=set(t for t in r['tags'].split(';') if t); r['rt']=float(r['rating']) if r['rating'] else None; r['id']=int(r['id'])
N=len(R)
INK='#191919'; INK2='#666666'; GRID='#e7e7e7'; AXIS='#c2c2c2'
RAMP={'250':'#84b9f3','300':'#6aabf1','400':'#338ced','450':'#257de0','500':'#2370cd','550':'#1b64be','600':'#1757ac','650':'#0f4a96','700':'#0e3d7e','100':'#cce3fd','150':'#b6d5f8','200':'#9dc8f7','350':'#519ced'}
CAT=['#257de0','#f47230','#00b894']
DIFF_COL={'Easy':RAMP['250'],'Medium':RAMP['450'],'Hard':RAMP['650']}
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def svg(w,h,body,label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{esc(label)}" style="font-family:inherit">{body}</svg>'
def text(x,y,s,size=10,fill=INK2,anchor='start',weight=400,extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(s)}</text>'
def rbar(x,y,w,h,fill,r=2,round_right=True):
    # bar with rounded data-end on the right
    if w<=0: return ''
    r=min(r,w/2,h/2)
    if not round_right: return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"/>'
    return (f'<path d="M{x:.1f},{y:.1f} H{x+w-r:.1f} Q{x+w:.1f},{y:.1f} {x+w:.1f},{y+r:.1f} V{y+h-r:.1f} '
            f'Q{x+w:.1f},{y+h:.1f} {x+w-r:.1f},{y+h:.1f} H{x:.1f} Z" fill="{fill}"/>')
def legend(items,x,y):
    out=''; cx=x
    for lab,col in items:
        out+=f'<rect x="{cx}" y="{y-8}" width="10" height="10" rx="2" fill="{col}"/>'+text(cx+14,y,lab,10,INK2)
        cx+=14+len(lab)*5.6+18
    return out

# ---------- C1: top tags stacked by difficulty ----------
C=collections.Counter(t for r in R for t in r['T'])
top=[t for t,_ in C.most_common(25)]
W=680; rowh=17; top_pad=34; left=150; right=78
H=top_pad+rowh*len(top)+28
maxv=max(C[t] for t in top); sc=(W-left-right)/maxv
b=legend([('Easy',DIFF_COL['Easy']),('Medium',DIFF_COL['Medium']),('Hard',DIFF_COL['Hard'])],left,14)
for gx in range(0,maxv+1,500):
    X=left+gx*sc
    b+=f'<line x1="{X:.1f}" y1="{top_pad-6}" x2="{X:.1f}" y2="{H-24}" stroke="{GRID}" stroke-width="1"/>'+text(X,H-10,f'{gx:,}'.replace(',','.'),9,INK2,'middle')
for i,t in enumerate(top):
    y=top_pad+i*rowh
    b+=text(left-8,y+11,t,9.5,INK,'end')
    x=left
    segs=[(d,sum(1 for r in R if t in r['T'] and r['difficulty']==d)) for d in ['Easy','Medium','Hard']]
    for j,(d,v) in enumerate(segs):
        w=v*sc
        last = j==2
        b+=rbar(x,y+2,max(w-(0 if last else 2),0),rowh-5,DIFF_COL[d],2,last)
        x+=w
    b+=text(x+5,y+11.5,f"{C[t]} · {100*C[t]/N:.0f}%",9,INK2)
b+=f'<line x1="{left}" y1="{top_pad-6}" x2="{left}" y2="{H-24}" stroke="{AXIS}"/>'
open(os.path.join(OUT,'c1_top_tags.svg'),'w').write(svg(W,H,b,'25 nhãn chủ đề phổ biến nhất, chia theo độ khó'))

# ---------- C2: rating distribution by difficulty ----------
W=680; H=170; left=70; right=20; x0,x1=1000,3200
sx=lambda v: left+(v-x0)/(x1-x0)*(W-left-right)
b=''
# bands
bands=[(1000,1400,'Nền tảng','#f4f8fd'),(1400,1900,'Medium cốt lõi','#e8f1fc'),(1900,2200,'Hard mở đầu','#d6e7fb'),(2200,3200,'Ngoài phạm vi 7 ngày','#f3f3f3')]
for a,c,lab,col in bands:
    b+=f'<rect x="{sx(a):.1f}" y="18" width="{sx(c)-sx(a):.1f}" height="{H-48}" fill="{col}"/>'+text((sx(a)+sx(c))/2,13,lab,9,INK2,'middle',600)
for v in range(1000,3201,200):
    b+=f'<line x1="{sx(v):.1f}" y1="{H-30}" x2="{sx(v):.1f}" y2="{H-26}" stroke="{AXIS}"/>'+text(sx(v),H-15,str(v),9,INK2,'middle')
b+=f'<line x1="{left}" y1="{H-30}" x2="{W-right}" y2="{H-30}" stroke="{AXIS}"/>'
for i,d in enumerate(['Easy','Medium','Hard']):
    xs=sorted(r['rt'] for r in R if r['rt'] and r['difficulty']==d)
    q=lambda p: xs[int(p*(len(xs)-1))]
    y=36+i*30
    b+=text(left-8,y+4,f'{d}',10,INK,'end',600)
    b+=f'<line x1="{sx(q(.1)):.1f}" y1="{y}" x2="{sx(q(.9)):.1f}" y2="{y}" stroke="{DIFF_COL[d]}" stroke-width="2"/>'
    b+=f'<rect x="{sx(q(.25)):.1f}" y="{y-6}" width="{sx(q(.75))-sx(q(.25)):.1f}" height="12" rx="3" fill="{DIFF_COL[d]}"/>'
    b+=f'<line x1="{sx(q(.5)):.1f}" y1="{y-8}" x2="{sx(q(.5)):.1f}" y2="{y+8}" stroke="{INK}" stroke-width="2"/>'
    b+=text(sx(q(.9))+6,y+4,f'trung vị {int(q(.5))} · n={len(xs)}',9,INK2)
b+=text(left,H-2,'Thanh mảnh: bách phân vị 10–90 · khối đậm: 25–75 · vạch đen: trung vị. Thang điểm: rating thi đấu (Elo, zerotrac).',8.5,INK2)
open(os.path.join(OUT,'c2_rating.svg'),'w').write(svg(W,H,b,'Phân bố rating theo độ khó'))

# ---------- C3: scatter frequency vs median rating ----------
CORE=['Array','String','Hash Table','Math','Dynamic Programming','Sorting','Greedy','Binary Search','Depth-First Search','Matrix','Prefix Sum','Tree','Two Pointers','Breadth-First Search','Heap (Priority Queue)','Simulation','Counting','Graph','Stack','Binary Tree','Sliding Window','Enumeration','Design','Backtracking','Union Find','Linked List','Monotonic Stack','Binary Search Tree','Topological Sort','Shortest Path','Recursion','Memoization']
EXT=['Bit Manipulation','Trie','Monotonic Queue','Number Theory','Divide and Conquer','Queue']
OUTT=['Segment Tree','Binary Indexed Tree','Ordered Set','Bitmask','Combinatorics','String Matching','Rolling Hash','Game Theory','Geometry','Hash Function']
SHORT={'Dynamic Programming':'DP','Depth-First Search':'DFS','Breadth-First Search':'BFS','Heap (Priority Queue)':'Heap','Binary Indexed Tree':'BIT','Binary Search Tree':'BST','Monotonic Stack':'Mono Stack','Monotonic Queue':'Mono Queue','Divide and Conquer':'Chia để trị','Topological Sort':'Topo Sort'}
W=680; H=470; left=52; right=16; top=16; bottom=62
lx0,lx1=math.log10(0.55),math.log10(75)
y0,y1=1300,2450
sx=lambda p: left+(math.log10(p)-lx0)/(lx1-lx0)*(W-left-right)
sy=lambda v: top+(y1-v)/(y1-y0)*(H-top-bottom)
b=''
for v in range(1300,2401,100):
    b+=f'<line x1="{left}" y1="{sy(v):.1f}" x2="{W-right}" y2="{sy(v):.1f}" stroke="{GRID}"/>'+(text(left-6,sy(v)+3,str(v),9,INK2,'end') if v%200==0 else '')
for p in [1,2,5,10,20,50]:
    b+=f'<line x1="{sx(p):.1f}" y1="{top}" x2="{sx(p):.1f}" y2="{H-bottom}" stroke="{GRID}"/>'+text(sx(p),H-bottom+14,f'{p}%',9,INK2,'middle')
b+=f'<line x1="{left}" y1="{H-bottom}" x2="{W-right}" y2="{H-bottom}" stroke="{AXIS}"/>'
b+=text((W+left)/2,H-bottom+28,'Tỷ lệ số bài mang nhãn (thang log) · trục dọc: rating trung vị của các bài thi đấu mang nhãn',9,INK2,'middle')
b+=f'<line x1="{left}" y1="{sy(2200):.1f}" x2="{W-right}" y2="{sy(2200):.1f}" stroke="{INK2}" stroke-dasharray="4 3"/>'+text(W-right-4,sy(2200)-4,'ngưỡng 2200',8.5,INK2,'end')
pts=[]
for grp,col,tags in [('core',CAT[0],CORE),('ext',CAT[1],EXT),('out',CAT[2],OUTT)]:
    for t in tags:
        rts=[r['rt'] for r in R if t in r['T'] and r['rt']]
        if not rts: continue
        pts.append((t,100*C[t]/N,st.median(rts),col))
placed=[]
def overlap(bx):
    tot=0
    for q in placed:
        ox=min(bx[2],q[2])-max(bx[0],q[0]); oy=min(bx[3],q[3])-max(bx[1],q[1])
        if ox>0 and oy>0: tot+=ox*oy
    return tot
for t,p,m,col in pts:
    X,Y=sx(p),sy(m); placed.append((X-5,Y-5,X+5,Y+5))
marks=''; labs=''
cands=[(7,3,'start'),(-7,3,'end'),(0,-8,'middle'),(0,14,'middle'),(7,-6,'start'),(-7,-6,'end'),(7,12,'start'),(-7,12,'end'),(14,3,'start'),(-14,3,'end'),(0,-18,'middle'),(0,24,'middle')]
for t,p,m,col in sorted(pts,key=lambda z:-z[1]):
    X,Y=sx(p),sy(m)
    marks+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4.5" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    lab=SHORT.get(t,t); w=len(lab)*4.9+2
    best=None
    for dx,dy,anc in cands:
        if anc=='start': bx=(X+dx,Y+dy-8,X+dx+w,Y+dy+2)
        elif anc=='end': bx=(X+dx-w,Y+dy-8,X+dx,Y+dy+2)
        else: bx=(X-w/2,Y+dy-8,X+w/2,Y+dy+2)
        if bx[0]<left+2 or bx[2]>W-right or bx[1]<top or bx[3]>H-bottom: continue
        o=overlap(bx)
        if best is None or o<best[0]: best=(o,dx,dy,anc,bx)
        if o==0: break
    o,dx,dy,anc,bx=best
    placed.append(bx)
    labs+=text(X+dx,Y+dy,lab,8.5,INK,anc)
b+=marks+labs
b+=legend([('Cốt lõi (trong lộ trình)',CAT[0]),('Mở rộng (nếu còn thời gian)',CAT[1]),('Ngoài phạm vi 7 ngày',CAT[2])],left+40,H-6)
open(os.path.join(OUT,'c3_priority_map.svg'),'w').write(svg(W,H,b,'Bản đồ ưu tiên: tần suất và độ khó trung vị của từng nhãn'))

# ---------- C4: coverage curve ----------
cov=json.load(open(sys.argv[2]))
series=[('Easy',RAMP['300']),('Medium',RAMP['450']),('Hard ≤2200',RAMP['600']),('Hard >2200',RAMP['700'])]
W=680; H=260; left=46; right=110; top=18; bottom=36
sx=lambda d: left+d/6*(W-left-right)
sy=lambda v: top+(100-v)/100*(H-top-bottom)
b=''
for v in range(0,101,20):
    b+=f'<line x1="{left}" y1="{sy(v):.1f}" x2="{W-right}" y2="{sy(v):.1f}" stroke="{GRID}"/>'+text(left-6,sy(v)+3,f'{v}%',9,INK2,'end')
for d in range(0,7):
    b+=text(sx(d),H-bottom+14,'Bắt đầu' if d==0 else f'Ngày {d}',9,INK2,'middle')
b+=f'<line x1="{left}" y1="{H-bottom}" x2="{W-right}" y2="{H-bottom}" stroke="{AXIS}"/>'
dash={'Hard >2200':'5 3'}
endy=[]
for name,col in series:
    pts=[(0,0)]+[(row['day'],row[name]) for row in cov]
    d='M'+' L'.join(f'{sx(a):.1f},{sy(v):.1f}' for a,v in pts)
    b+=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2" {"stroke-dasharray=%s" % chr(34)+dash[name]+chr(34) if name in dash else ""}/>'
    for a,v in pts[1:]:
        b+=f'<circle cx="{sx(a):.1f}" cy="{sy(v):.1f}" r="4" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    endy.append([sy(pts[-1][1]),name,pts[-1][1]])
endy.sort()
for i in range(1,len(endy)):
    if endy[i][0]-endy[i-1][0]<12: endy[i][0]=endy[i-1][0]+12
for y,name,v in endy:
    b+=text(sx(6)+10,y+3,f'{name}: {v:.0f}%',9.5,INK,'start',600 if name.startswith('Hard') else 400)
open(os.path.join(OUT,'c4_coverage.svg'),'w').write(svg(W,H,b,'Độ bao phủ khái niệm của repository theo ngày học'))

# ---------- C5: co-occurrence heatmap ----------
TECH=['Dynamic Programming','Greedy','Binary Search','Prefix Sum','Two Pointers','Sliding Window','Heap (Priority Queue)','Stack','Depth-First Search','Breadth-First Search','Graph','Union Find','Tree','Backtracking','Bit Manipulation','Sorting']
SH={'Dynamic Programming':'DP','Greedy':'Greedy','Binary Search':'Binary Search','Prefix Sum':'Prefix Sum','Two Pointers':'Two Pointers','Sliding Window':'Sliding Window','Heap (Priority Queue)':'Heap','Stack':'Stack','Depth-First Search':'DFS','Breadth-First Search':'BFS','Graph':'Graph','Union Find':'Union Find','Tree':'Tree','Backtracking':'Backtracking','Bit Manipulation':'Bit','Sorting':'Sorting'}
M={(a,b):sum(1 for r in R if a in r['T'] and b in r['T']) for a in TECH for b in TECH}
n=len(TECH); cell=26; left=96; top=86
W=left+n*cell+10; H=top+n*cell+30
offmax=max(M[(a,b)] for a in TECH for b in TECH if a!=b)
steps=['100','150','200','250','300','350','400','450','500','550','600','650','700']
b=''
for j,t in enumerate(TECH):
    x=left+j*cell+cell/2
    b+=f'<text x="{x:.1f}" y="{top-6}" font-size="9" fill="{INK}" transform="rotate(-50 {x:.1f} {top-6})">{esc(SH[t])}</text>'
for i,a in enumerate(TECH):
    y=top+i*cell
    b+=text(left-6,y+cell/2+3,SH[a],9,INK,'end')
    for j,c in enumerate(TECH):
        x=left+j*cell
        v=M[(a,c)]
        if i==j:
            b+=f'<rect x="{x+1}" y="{y+1}" width="{cell-2}" height="{cell-2}" rx="3" fill="#ffffff" stroke="{AXIS}"/>'+text(x+cell/2,y+cell/2+3,str(v),7.5,INK2,'middle')
            continue
        k=min(len(steps)-1,int((v/offmax)**0.6*(len(steps)-1)))
        col=RAMP[steps[k]]
        b+=f'<rect x="{x+1}" y="{y+1}" width="{cell-2}" height="{cell-2}" rx="3" fill="{col}"/>'
        b+=text(x+cell/2,y+cell/2+3,str(v),7.5,'#ffffff' if k>=6 else INK,'middle')
b+=text(left,H-8,'Mỗi ô: số bài mang đồng thời hai nhãn. Đường chéo: tổng số bài của nhãn.',8.5,INK2)
open(os.path.join(OUT,'c5_cooccurrence.svg'),'w').write(svg(W,H,b,'Ma trận đồng xuất hiện giữa các kỹ thuật'))
print('ok')
