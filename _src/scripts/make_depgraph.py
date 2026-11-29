import sys, os
OUT=sys.argv[1]
INK='#191919'; INK2='#666666'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
W=680
# id: (row, x, w, title, sub, kind)
rows_y={0:6,1:66,2:150,3:236,4:322,5:408,6:492}
H_BOX=44
B={}
def add(i,row,x,w,title,sub,kind='core'): B[i]=dict(row=row,x=x,w=w,t=title,s=sub,k=kind)
add('F1',0,170,340,'Độ phức tạp & ước lượng từ ràng buộc','Big-O · n → độ phức tạp mục tiêu','base')
xs=[8,144,280,400,540]; ws=[128,128,112,132,132]
for (i,t,s),x,w in zip([('F2','Mảng · Chuỗi · Ma trận','duyệt, chỉ số, in-place'),('F3','Hash map/set · Đếm','tra cứu O(1), tần suất'),('F4','Sắp xếp','khóa tùy biến, tiền xử lý'),('F5','Toán & bit cơ bản','modulo, GCD, XOR, mask'),('F6','Đệ quy','base case, call stack')],xs,ws):
    add(i,1,x,w,t,s,'base')
w6=104; g=8
for k,(i,t,s) in enumerate([('A1','Two Pointers','→ Sliding Window'),('A3','Prefix Sum','+ hash map, hiệu mảng'),('A4','Binary Search','chỉ số → miền đáp án'),('A5','Stack','→ Monotonic stack'),('S1','Linked List','dummy, nhanh–chậm'),('S3','Cây nhị phân','DFS/BFS trên cây')]):
    add(i,2,8+k*(w6+g),w6,t,s)
w5=124
for k,(i,t,s,kd) in enumerate([('A7','Greedy & Intervals','sắp xếp + chọn cục bộ','core'),('S2','Heap · Top-K','k-way merge, hai heap','core'),('S4','BST · Trie','thứ tự in-order · tiền tố','core'),('B1','Backtracking','liệt kê, cắt nhánh','core'),('D1','Memoization','đệ quy + nhớ kết quả','core')]):
    add(i,3,8+k*(w5+g),w5,t,s,kd)
add('G1',4,8,170,'Đồ thị & lưới','DFS/BFS, liên thông, BFS ngắn nhất')
add('S6',4,186,96,'Union-Find','gộp nhóm động')
add('DP',4,290,250,'Quy hoạch động','1D → lưới → knapsack → chuỗi → LIS')
add('S7',4,548,124,'Thiết kế CTDL','LRU Cache, Min Stack')
add('G4',5,8,100,'Topo Sort','phụ thuộc, DAG')
add('G5',5,116,100,'Dijkstra','trọng số không âm')
add('G6',5,224,100,'MST (mở rộng)','Kruskal + DSU','base')
add('HX',6,120,440,'HARD MỞ ĐẦU · kết hợp 2–3 kỹ thuật','rating khoảng 1900–2200','hard')
E=[('F1','F2'),('F1','F3'),('F1','F4'),('F1','F5'),('F1','F6'),
   ('F2','A1'),('F2','A3'),('F2','A4'),('F2','A5'),('F2','S1'),('F3','A3'),('F3','A1'),('F4','A1'),('F4','A4'),('F6','S3'),
   ('F4','A7'),('S3','S2'),('S3','S4'),('A4','S4'),('F6','B1'),('F6','D1'),('B1','D1'),
   ('S3','G1'),('S3','S6'),('S2','G5'),('G1','G4'),('G1','G5'),('S6','G6'),('D1','DP'),('S1','S7'),('S2','S7')]
FILL={'base':('#f4f6fa','#9aa3b2'),'core':('#e6f0fc','#257de0'),'hard':('#12305a','#12305a')}
out=[]
defs='<defs><marker id="ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" fill="#8a93a3"/></marker></defs>'
def box_bottom(i): b=B[i]; return (b['x']+b['w']/2, rows_y[b['row']]+H_BOX)
def box_top(i): b=B[i]; return (b['x']+b['w']/2, rows_y[b['row']])
edges=''
for a,c in E:
    if B[a]['row']==B[c]['row']:
        ba,bc=B[a],B[c]; y=rows_y[ba['row']]+H_BOX/2
        x1=ba['x']+ba['w']; x2=bc['x']
        edges+=f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2-1:.1f}" y2="{y:.1f}" stroke="#8a93a3" stroke-width="1.2" marker-end="url(#ah)"/>'
        continue
    (x1,y1),(x2,y2)=box_bottom(a),box_top(c)
    my=(y1+y2)/2
    edges+=f'<path d="M{x1:.1f},{y1:.1f} C{x1:.1f},{my:.1f} {x2:.1f},{my:.1f} {x2:.1f},{y2-1:.1f}" fill="none" stroke="#8a93a3" stroke-width="1.1" marker-end="url(#ah)"/>'
for i in ['G4','G5','G6','DP','S7']:
    (x1,y1)=box_bottom(i); (x2,y2)=box_top('HX')
    x2=min(max(x1,B['HX']['x']+20),B['HX']['x']+B['HX']['w']-20)
    my=(y1+y2)/2
    edges+=f'<path d="M{x1:.1f},{y1:.1f} C{x1:.1f},{my:.1f} {x2:.1f},{my:.1f} {x2:.1f},{y2-1:.1f}" fill="none" stroke="#c2c7d0" stroke-width="1" stroke-dasharray="3 3" marker-end="url(#ah)"/>'
boxes=''
for i,b in B.items():
    y=rows_y[b['row']]; f,s=FILL[b['k']]
    tc='#ffffff' if b['k']=='hard' else '#12305a'; sc='#cfe0f5' if b['k']=='hard' else INK2
    boxes+=f'<rect x="{b["x"]}" y="{y}" width="{b["w"]}" height="{H_BOX}" rx="6" fill="{f}" stroke="{s}" stroke-width="1.2"/>'
    boxes+=f'<text x="{b["x"]+b["w"]/2:.1f}" y="{y+18}" font-size="9.6" font-weight="700" fill="{tc}" text-anchor="middle">{esc(b["t"])}</text>'
    boxes+=f'<text x="{b["x"]+b["w"]/2:.1f}" y="{y+32}" font-size="8" fill="{sc}" text-anchor="middle">{esc(b["s"])}</text>'
labels=''
for row,lab in [(1,'Tầng 0 · Nền tảng'),(2,'Tầng 1–2 · Kỹ thuật trên dãy & CTDL cơ bản'),(3,'Tầng 2–3 · Chọn lựa, cấu trúc cây, tìm kiếm'),(4,'Tầng 3–4 · Đồ thị & quy hoạch động')]:
    labels+=f'<text x="672" y="{rows_y[row]-6}" font-size="8" fill="{INK2}" text-anchor="end" font-style="italic">{esc(lab)}</text>'
H=rows_y[6]+H_BOX+6
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Sơ đồ phụ thuộc giữa các họ kiến thức DSA" style="font-family:inherit">{defs}{edges}{boxes}</svg>'
open(os.path.join(OUT,'c6_dependency.svg'),'w').write(svg)
print('ok',H)
