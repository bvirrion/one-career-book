import sys,re
f=sys.argv[1]; s=open(f).read(); bad=0
for blk in open(sys.argv[2]).read().split('\n====\n'):
    if not blk.strip(): continue
    a,b=blk.split('\n=>\n'); a=a.strip('\n'); b=b.strip('\n')
    if s.count(a)!=1: print('COUNT',s.count(a),a[:80]); bad=1; continue
    s=s.replace(a,b)
open(f,'w').write(s)
