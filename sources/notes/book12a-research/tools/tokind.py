#!/usr/bin/env python3
"""tokind.py slug prefix "job" cc:points:kind:method ... : change kinds in the CSV, rebuild estimate rows, table, count and ids in the measure box."""
import csv,sys,re,subprocess
s,p,job=sys.argv[1:4]; f=f'data/pay/{s}.csv'
R=list(csv.DictReader(open(f,encoding='utf-8'))); H=list(R[0].keys())
for a in sys.argv[4:]:
    cc,pts,k,m=a.split(':',3)
    for r in R:
        if r['cc']==cc and r['point'] in pts.split(','):
            own=f"{p}:{cc}-est-{r['point']}"; ids=[x for x in r['ledger'].split() if x!=own]
            r['kind']=k; r['method']=m if k=='E' else ''; r['ledger']=' '.join(([own] if k=='E' else [])+ids)
with open(f,'w',encoding='utf-8',newline='') as o:
    w=csv.writer(o,lineterminator='\n'); w.writerow(H); w.writerows([[r[h] for h in H] for r in R])
subprocess.run(['python3',sys.path[0]+'/mkest.py',s,p,job]); subprocess.run(['python3','tools/pay_table.py',s])
t=open(f'parts/book12/careers/{s}.tex',encoding='utf-8').read(); n=sum(r['kind']=='E' for r in R)
i=t.index('\\begin{measure}'); j=t.index('\\end{measure}'); b=t[i:j]
b2,c=re.subn(r'\b\d+(\s+cells\s+\(\\textsf\{E\}\))',lambda m:str(n)+m[1],b)
ids=[]
for r in R:
    for x in r['ledger'].split():
        if x not in ids: ids.append(x)
k=b2.rindex('% ledger: '); old=b2[k+10:].strip().split(', ')
known={x for x in old if '-est-' not in x}; ids+=[x for x in old if '-est-' not in x and x not in ids]
b2=b2[:k]+'% ledger: '+', '.join(ids)+'\n'
open(f'parts/book12/careers/{s}.tex','w',encoding='utf-8').write(t[:i]+b2+t[j:]); print(s,n,'E, count replaced',c)
