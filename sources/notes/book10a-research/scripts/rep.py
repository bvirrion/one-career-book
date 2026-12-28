import sys
p=f'/tmp/claude-1000/s/970553487341/scratchpad/book10a/src/{sys.argv[1]}.txt'; s=open(p).read()
for l in sys.stdin.read().split('\n'):
    if ' ==> ' not in l: continue
    a,b=l.split(' ==> ',1); a=a.replace('<NL>','\n'); b=b.replace('<NL>','\n')
    if a not in s: print('MISSING',a[:70]); continue
    if s.count(a)>1: print('MULTI',s.count(a),a[:70])
    s=s.replace(a,b)
open(p,'w').write(s)
