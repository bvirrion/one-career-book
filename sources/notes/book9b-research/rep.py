import sys
p=sys.argv[1]; s=open(p).read()
for b in sys.stdin.read().split('\n@@\n'):
    a,c=b.strip('\n').split(' ==> ')
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,c)
open(p,'w').write(s)
