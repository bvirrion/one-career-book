# usage: rep.py file <<< "old => new" lines
import sys
f=sys.argv[1]; t=open(f).read(); n=0
for l in sys.stdin.read().split('\n'):
    if ' => ' not in l: continue
    a,b=l.split(' => ',1)
    if t.count(a)!=1: print('!!',t.count(a),a[:70]); continue
    t=t.replace(a,b.replace('\\n','\n')); n+=1
open(f,'w').write(t); print(n,'done')
