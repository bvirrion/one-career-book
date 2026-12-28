import sys
# usage: sub.py file  < pairs separated by lines '=>' and '---'
p=sys.argv[1]; t=open(p).read()
for blk in sys.stdin.read().split('\n---\n'):
    if not blk.strip(): continue
    a,b=blk.split('\n=>\n'); a=a.strip('\n'); b=b.strip('\n')
    n=t.count(a)
    if n!=1: print('COUNT',n,a[:80]); continue
    t=t.replace(a,b)
open(p,'w').write(t)
