"""show13a.py <slug> [regex]: pay section after the chart plus school table and the lines that match regex, with ids shortened off, wrapped lines joined."""
import sys,re
from half13a import R
s=sys.argv[1]; rx=sys.argv[2] if len(sys.argv)>2 else None
t=open(f'{R}/parts/book13/careers/{s}.tex',encoding='utf8').read()
t=re.sub(r'\s*% ledger:.*','',t); L=[]
for l in t.split('\n'):
    if L and L[-1] and l and not l.startswith('\\') and not l.startswith(' ') and ' & ' not in l and not L[-1].startswith(('\\glance','\\section','\\begin','\\end','\\chapter')) and '\\\\' not in L[-1]: L[-1]+=' '+l
    else: L.append(l)
on=False; print('=====',s)
for l in L:
    if l.startswith('\\paychart'): on=True
    if l.startswith('\\section') and on and 'Pay' not in l: on=False
    if on and l.strip() and not l.startswith('\\paychart') and 'kilo' not in l: print(l)
    elif rx and re.search(rx,l) and not l.startswith('Pay before'): print('  @',l)
