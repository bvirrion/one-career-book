"""led.py ledgerfile : stdin lines 'S | key | source | URL |' (source) or 'R | id | quantity | value | unit | source | accessed |' (row; replaces a row with the same id)"""
import sys,re
f=sys.argv[1]; L=open(f).read().rstrip('\n').split('\n')
rh=next(i for i,l in enumerate(L) if l.startswith('| id |'))
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    k,b=l[0],'| '+l[1:].strip().lstrip('|').strip(); key=b.split('|')[1].strip()
    n=len(b.split('|')); assert n==(5 if k=='S' else 8),(n,b)
    old=[i for i,x in enumerate(L) if x.startswith(f'| {key} |')]
    if old: L[old[0]]=b; print('replaced',key); continue
    if k=='S':
        rh=next(i for i,x in enumerate(L) if x.startswith('| id |')); j=max(i for i in range(rh) if L[i].startswith('|')); L.insert(j+1,b)
    else: L.append(b)
    print('added',key)
open(f,'w').write('\n'.join(L)+'\n')
