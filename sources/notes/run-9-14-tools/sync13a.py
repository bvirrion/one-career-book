"""After pay edits: pay_table for the given careers (or all of Book 13), number of E cells in the box, glance line. usage: sync14.py <slug...>|all"""
import sys,os,re,csv,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat13 import order,R
sl=order if sys.argv[1]=='all' else sys.argv[1:]
subprocess.run(['python3','tools/pay_table.py',*sl],cwd=R,check=True,stdout=subprocess.DEVNULL)
tot=0
for s in sl:
    n=sum(r['kind']=='E' for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv'))); tot+=n
    f=f'{R}/parts/book13/careers/{s}.tex'; t=open(f).read()
    u,k=re.subn(r'\b\d+(\s+)cells(\s+)marked(\s+)\\textsf\{E\}',lambda m:f'{n}{m[1]}cells{m[2]}marked{m[3]}\\textsf{{E}}',t)
    if k!=1: print('!! E sentence',s,k)
    if u!=t: open(f,'w').write(u)
subprocess.run(['python3','sources/notes/run-9-14-tools/glance13a.py',*sl],cwd=R)
print('E cells in these careers:',tot)
