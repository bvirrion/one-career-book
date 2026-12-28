"""Measure boxes of Book 13 (text only): box13.py first last"""
import re,sys
from mat13 import order,R
a,b=int(sys.argv[1]),int(sys.argv[2])
for n,s in enumerate(order,1):
    if a<=n<=b:
        t=open(f'{R}/parts/book13/careers/{s}.tex').read()
        m=re.search(r'\\begin\{measure\}\n(.*?)\\end\{measure\}',t,re.S)[1]
        print(f'## {n} {s}\n'+re.sub(r'\s*% ledger:.*','',m).replace('\n',' '))
