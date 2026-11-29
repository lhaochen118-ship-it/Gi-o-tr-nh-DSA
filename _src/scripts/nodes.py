import csv, statistics as st, json, re, sys
R=list(csv.DictReader(open('/home/user/Gi-o-tr-nh-DSA/_src/data/dsa_3711_tags.csv',encoding='utf-8')))
for r in R:
    r['T']=set(t for t in r['tags'].split(';') if t); r['rt']=float(r['rating']) if r['rating'] else None; r['id']=int(r['id'])
def anyof(*ts): return lambda r: bool(r['T'] & set(ts))
def kw(*ws): return lambda r: any(w.lower() in r['title'].lower() for w in ws)
NODES = {
 'F2': anyof('Array','String','Matrix','Simulation'),
 'F3': anyof('Hash Table','Counting'),
 'F4': anyof('Sorting','Counting Sort','Bucket Sort','Radix Sort','Merge Sort','Quick Sort'),
 'F5': anyof('Math','Bit Manipulation','Greatest Common Divisor','Sieve','Sieve of Eratosthenes','Primality Test','Prime Factorization'),
 'F6': anyof('Recursion'),
 'A1': anyof('Two Pointers'),
 'A2': anyof('Sliding Window'),
 'A3': anyof('Prefix Sum'),
 'A4': anyof('Binary Search'),
 'A5': anyof('Stack','Monotonic Stack','Monotonic Queue'),
 'A6': lambda r: kw('interval','meeting room','overlap')(r) or bool(r['T'] & {'Sweep Line','Line Sweep'}),
 'A7': anyof('Greedy'),
 'S1': anyof('Linked List','Doubly-Linked List'),
 'S2': anyof('Heap (Priority Queue)','Heap'),
 'S3': anyof('Tree','Binary Tree'),
 'S4': anyof('Binary Search Tree'),
 'S5': anyof('Trie'),
 'S6': anyof('Union Find'),
 'S7': anyof('Design','Iterator','Data Stream'),
 'B1': anyof('Backtracking'),
 'G1': lambda r: bool(r['T'] & {'Depth-First Search','Breadth-First Search','Graph'}) and not (r['T'] & {'Tree','Binary Tree'}),
 'G3': anyof('Topological Sort'),
 'G4': anyof('Shortest Path','Dijkstra'),
 'G5': anyof('Minimum Spanning Tree','Kruskal','Prim'),
 'D0': anyof('Dynamic Programming'),
 'D1': anyof('Memoization'),
 'D3': lambda r: 'Dynamic Programming' in r['T'] and 'Matrix' in r['T'],
 'D4': lambda r: bool(r['T'] & {'Knapsack','0-1 Knapsack','Unbounded Knapsack'}) or ('Dynamic Programming' in r['T'] and kw('coin','partition equal','target sum','knapsack')(r)),
 'D5': lambda r: 'Dynamic Programming' in r['T'] and 'String' in r['T'],
 'D6': lambda r: 'Longest Increasing Subsequence' in r['T'] or kw('increasing subsequence','russian doll')(r),
 'D7': anyof('Tree DP'),
 'X1': anyof('Segment Tree','Binary Indexed Tree'),
 'X2': anyof('Ordered Set'),
 'X3': anyof('Bitmask'),
 'X4': anyof('Combinatorics','Number Theory',"Fermat's Little Theorem",'Inclusion-Exclusion'),
 'X5': anyof('String Matching','Rolling Hash','Hash Function','KMP','Extended KMP','Suffix Array','Suffix Tree','Manacher','Aho-Corasick'),
 'X6': anyof('Game Theory','Minimax','Zero-Sum Game','Nim Game','Sprague–Grundy','Impartial Game'),
 'X7': anyof('Geometry','Polygon','Convex Hull'),
 'X8': anyof('Network Flow','Strongly Connected Component','Tarjan','Kosaraju','Biconnected Component','Eulerian Circuit','Eulerian Path','Graph Matching','Binary Lifting','Lowest Common Ancestor'),
 'X9': anyof('Interactive','Randomized','Probability and Statistics','Reservoir Sampling','Rejection Sampling'),
}
out={}
for k,f in NODES.items():
    S=[r for r in R if f(r)]
    rts=[r['rt'] for r in S if r['rt']]
    out[k]=dict(n=len(S), E=sum(r['difficulty']=='Easy' for r in S), M=sum(r['difficulty']=='Medium' for r in S), H=sum(r['difficulty']=='Hard' for r in S),
       med=int(st.median(rts)) if rts else None, nrt=len(rts), nb=sum(r['has_notebook']=='1' for r in S),
       pct=round(100*len(S)/len(R),1))
    print(k, out[k])
json.dump(out, open(sys.argv[1],'w'), ensure_ascii=False)
