# apply replacements: python3 pp.py cNN.py <<'pairs'  a ===> b per line
import sys
p=sys.argv[1]; t=open(p).read()
for l in sys.stdin.read().split('\n@@\n'):
    if not l.strip(): continue
    a,b=l.split(' ===> '); a=a.strip('\n'); b=b.strip('\n')
    if t.count(a)<1: print('NOT FOUND',a[:80]); continue
    t=t.replace(a,b)
open(p,'w').write(t)
