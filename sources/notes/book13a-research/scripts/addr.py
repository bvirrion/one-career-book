# addr.py cNN.py : stdin "R id|quantity|value|unit|source" and "S key|title|url"; inserts rows at the head of R_ and sources at the head of S
import sys
f=sys.argv[1]; s=open(f).read(); r='';q=''
for l in sys.stdin.read().splitlines():
    if not l.strip(): continue
    x=[y.strip() for y in l[2:].split('|')]
    if l[0]=='R': assert len(x)==5,l; assert "('%s',"%x[0] not in s,x[0]; r+=repr(tuple(x))+',\n'
    else: assert len(x)==3; q+=repr(x[0])+':'+repr((x[1],x[2]))+',\n'
i=s.index('R_=[')+4; s=s[:i]+'\n'+r+s[i:].lstrip('\n')
if q: i=s.index('S={')+3; s=s[:i]+'\n'+q+s[i:].lstrip('\n')
compile(s,f,'exec'); open(f,'w').write(s); print('rows ok')
