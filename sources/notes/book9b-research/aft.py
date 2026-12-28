# aft.py <slug>: reads blocks "start of line ===> new line(s)" on stdin separated by a line "@@", inserts after the line; "s/old ==> new" replaces
import sys
p=f'sources/notes/book9b-research/chap/{sys.argv[1]}.txt'; t=open(p).read()
for b in sys.stdin.read().split('\n@@\n'):
    b=b.strip('\n')
    if ' ===> ' in b:
        a,n=b.split(' ===> ',1); assert t.count('\n'+a)==1,(a,t.count('\n'+a)); i=t.index('\n'+a)+1; j=t.index('\n',i); t=t[:j+1]+n+'\n'+t[j+1:]
    elif ' ==> ' in b:
        a,n=b.split(' ==> ',1); assert t.count(a)>=1,a; t=t.replace(a,n)
    elif b: raise SystemExit('bad block '+b[:60])
open(p,'w').write(t)
