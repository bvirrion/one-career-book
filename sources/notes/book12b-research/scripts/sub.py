import sys
# sub.py slug  : stdin blocks "old\n=>\nnew\n---"
p=f'/tmp/claude-1000/s/970553487341/scratchpad/book12b/work/{sys.argv[1]}.txt'
t=open(p).read()
for b in sys.stdin.read().split('\n---\n'):
    if '=>' not in b: continue
    a,_,n=(b+'\n').partition('\n=>\n'); a=a.strip('\n'); n=n.strip('\n')
    if t.count(a)!=1: print('MISS',t.count(a),a[:80]); continue
    t=t.replace(a,n)
open(p,'w').write(t)
