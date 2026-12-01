import csv, collections, importlib.util, sys, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('sel', os.path.join(here,'phan3_selection.py')); sel=importlib.util.module_from_spec(spec); spec.loader.exec_module(sel)
R={int(r['id']):r for r in csv.DictReader(open(os.path.join(here,'..','data','dsa_3711_tags.csv'),encoding='utf-8'))}
main=collections.defaultdict(list); prac=collections.defaultdict(list)
for n in sel.NODES:
    for role in 'PIDC':
        x=n.get(role)
        if x: main[x['id']].append(f"{n['code']}:{role}")
    for k in ('cc','bt','nc'):
        for i in n[k]: prac[i].append(f"{n['code']}:{k}")
for x in sel.SYNTH: main[x['id']].append('SYNTH')
bad=False
for i,v in main.items():
    if len(v)>1: print('DUP main',i,v); bad=True
for i,v in prac.items():
    if len(v)>1: print('DUP practice',i,v); bad=True
    if i in main: print('practice also main',i,v,main[i]); bad=True
for i in list(main)+list(prac):
    r=R.get(i)
    if not r: print('MISSING',i); bad=True; continue
    if r['premium']=='1': print('PREMIUM',i,r['title']); bad=True
print('main',len(main),'practice',len(prac),'nodes',len(sel.NODES),'synth',len(sel.SYNTH))
