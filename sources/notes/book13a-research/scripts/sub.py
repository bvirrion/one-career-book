"""sub.py NN < lines 'old => new' : exact single replacements in nNN.txt; empty new deletes"""
import sys
p='n%s.txt'%sys.argv[1]; t=open(p).read()
for l in sys.stdin.read().split('\n'):
    if ' => ' not in l and not l.endswith(' =>'): continue
    a,b=(l.split(' => ')+[''])[:2] if ' => ' in l else (l[:-3],'')
    b=b.replace('@NL@','\n'); n=t.count(a)
    if n!=1: print('NOT ONCE',n,a[:70]); continue
    t=t.replace(a,b)
open(p,'w').write(t)
