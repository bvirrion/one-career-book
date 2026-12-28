"""Adds missing source rows to the ledgers of half 13A: copied from the ledger that owns the first input id of the row."""
import sys,re,glob
sys.path.insert(0,'sources/notes/run-9-14-tools')
from half13a import A,R
src={}; own={}
for f in sorted(glob.glob(f'{R}/sources/ledger/*.md')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\|\s*([\w-]+)\s*\|([^|]*)\|\s*(http\S+)\s*\|',l)
        if m: src.setdefault(m[1],{})[f]=l.rstrip('\n')
        m=re.match(r'\|\s*([\w-]+:[\w.-]+)\s*\|',l)
        if m: own.setdefault(m[1],f)
for s in A:
    f=f'{R}/sources/ledger/{s}.md'; t=open(f,encoding='utf8').read().split('\n')
    have={m[1] for l in t if (m:=re.match(r'\|\s*([\w-]+)\s*\|[^|]*\|\s*http',l))}; add=[]
    for l in t:
        m=re.match(r'\|\s*([\w-]+:[\w.-]+)\s*\|',l)
        if not m: continue
        k=[x.strip() for x in l.strip().strip('|').split('|')][-2]
        if k in have or not re.match(r'^[A-Z][\w-]+$',k): continue
        o=[own[i] for i in re.findall(r'[\w-]+:[\w.-]+\w',l) if i in own and own[i]!=f]; c=src.get(k,{})
        r=next((c[x] for x in o if x in c),None) or next(iter(c.values()),None)
        if not r: print('??',s,m[1],k); continue
        have.add(k); add.append(r); 
        if len({x.split('|')[3].strip() for x in c.values()})>1 and not any(x in c for x in o): print('ambiguous',s,k)
    if add:
        i=t.index('## Rows'); j=max(k for k in range(i) if t[k].startswith('| ')); t[j+1:j+1]=add; open(f,'w',encoding='utf8').write('\n'.join(t)); print(s,len(add))
