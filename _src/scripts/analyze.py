import csv, collections, statistics as st, json, itertools, sys
R=list(csv.DictReader(open('/home/user/Gi-o-tr-nh-DSA/_src/data/dsa_3711_tags.csv',encoding='utf-8')))
for r in R:
    r['T']=set(t for t in r['tags'].split(';') if t); r['rt']=float(r['rating']) if r['rating'] else None; r['id']=int(r['id'])
DAYS = {
 1: ['Array','String','Hash Table','Math','Matrix','Simulation','Counting','Enumeration','Sorting','Two Pointers','Prefix Sum','Counting Sort','Bucket Sort','Quick Sort','Bubble Sort','Brainteaser','Iterator'],
 2: ['Sliding Window','Stack','Monotonic Stack','Binary Search','Queue','Monotonic Queue','Parentheses'],
 3: ['Linked List','Doubly-Linked List','Recursion','Tree','Binary Tree','Binary Search Tree','Depth-First Search','Breadth-First Search','Memoization','Floyd Cycle Detection'],
 4: ['Backtracking','Heap (Priority Queue)','Greedy','Design','Data Stream','Quickselect','Divide and Conquer','Merge Sort','Heap'],
 5: ['Dynamic Programming','Knapsack','0-1 Knapsack','Unbounded Knapsack','Longest Increasing Subsequence','Longest Common Subsequence','Tree DP'],
 6: ['Graph','Topological Sort','Union Find','Shortest Path','Dijkstra','Directed Acyclic Graph','Bipartite Graph','Minimum Spanning Tree','Kruskal','Prim','Graph Coloring','Bidirectional Search','Trie','Bit Manipulation','Greatest Common Divisor','Euclidean Algorithm','Prime Factorization','Sieve','Sieve of Eratosthenes','Primality Test'],
}
known=set()
cum=[]
def band(r):
    if r['difficulty']!='Hard': return r['difficulty']
    if r['rt'] is None: return 'Hard (không rating)'
    return 'Hard ≤2200' if r['rt']<=2200 else 'Hard >2200'
groups=['Easy','Medium','Hard ≤2200','Hard >2200','Hard (không rating)']
tot={g:sum(1 for r in R if band(r)==g) for g in groups}
print('band sizes',tot)
rows=[]
for d in range(1,7):
    known|=set(DAYS[d])
    row={'day':d}
    for g in groups:
        c=sum(1 for r in R if band(r)==g and r['T'] and r['T']<=known)
        row[g]=round(100*c/tot[g],1)
    allc=sum(1 for r in R if r['T'] and r['T']<=known); row['All']=round(100*allc/len(R),1)
    rows.append(row); print(row)
out_tags=collections.Counter(t for r in R for t in r['T'] if t not in known)
print('top out-of-scope tags', out_tags.most_common(25))
# problems not covered: composition
unc=[r for r in R if not (r['T'] and r['T']<=known)]
print('uncovered', len(unc), collections.Counter(band(r) for r in unc))
# Hard <= 2200 tag share vs Hard > 2200
for g in ['Hard ≤2200','Hard >2200']:
    S=[r for r in R if band(r)==g]
    c=collections.Counter(t for r in S for t in r['T'])
    print(g, len(S), [(t, round(100*n/len(S))) for t,n in c.most_common(18)])
# cooccurrence of technique tags (exclude generic)
GEN={'Array','String','Math','Matrix','Simulation','Counting','Enumeration','Hash Table','Sorting'}
for label,S in [('All',R),('Hard≤2200',[r for r in R if band(r)=='Hard ≤2200']),('Medium',[r for r in R if r['difficulty']=='Medium'])]:
    pc=collections.Counter()
    for r in S:
        ts=sorted(t for t in r['T'] if t not in GEN)
        for a,b in itertools.combinations(ts,2): pc[(a,b)]+=1
    print(label, pc.most_common(20))
# era trend
eras=[(1,1000),(1001,2000),(2001,3000),(3001,5000)]
for t in ['Dynamic Programming','Greedy','Binary Search','Prefix Sum','Sliding Window','Bit Manipulation','Enumeration','Graph','Tree','Segment Tree','Hash Table','Two Pointers','Heap (Priority Queue)','Linked List','Backtracking','Number Theory','Combinatorics']:
    print(t, [round(100*sum(1 for r in R if a<=r['id']<=b and t in r['T'])/max(1,sum(1 for r in R if a<=r['id']<=b)),1) for a,b in eras])
print('era sizes',[sum(1 for r in R if a<=r['id']<=b) for a,b in eras])
# notebooks
print('notebooks by diff', {d:(sum(1 for r in R if r['difficulty']==d and r['has_notebook']=='1'), sum(1 for r in R if r['difficulty']==d)) for d in ['Easy','Medium','Hard']})
print('pandas', [ (r['id'],r['title']) for r in R if 'Pandas' in r['T']][:5])
print('notags examples', [(r['id'],r['title'],r['difficulty']) for r in R if not r['T']][:12])
json.dump(rows, open(sys.argv[1],'w'))
