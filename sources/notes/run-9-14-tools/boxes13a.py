"""Boxes of measure, glance pay lines and pay notes of half 13A. boxes13a.py <slug...>|all [csv]"""
import sys,re,csv,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from half13a import *
csvv='csv' in sys.argv; sl=[a for a in sys.argv[1:] if a!='csv']
for s in (A if sl==['all'] else sl):
    t=open(f'{R}/parts/book13/careers/{s}.tex').read()
    b=re.search(r'\\begin\{measure\}\n(.*?)\n\\end\{measure\}',t,re.S)[1]
    print('#####',s); print(re.search(r'^\\glance\{Pay\}\{(.*)',t,re.M)[1]); print("BOX",re.sub(r"% ledger:.*","",b))
    if csvv:
        d={}
        for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')): d.setdefault(r['cc'],[]).append(r)
        for cc,rs in d.items():
            o=[]
            for r in rs:
                k=float(r['per_year'] or 1); a,c=float(r['low'])*k,float(r['high'])*k; f=lambda v:'%.5g'%(v/1000)
                o.append(r['point']+' '+f(a)+('-'+f(c) if a!=c else '')+r['kind']+(' ['+r['method'][:160]+']' if r['method'] else ''))
            print('$',cc,'; '.join(o),'||',' '.join(r['note'] for r in rs if r['note']))
