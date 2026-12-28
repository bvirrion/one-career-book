"""swap.py <slug> <newprose>: replace whole '# Section' blocks of w/<slug>.txt with those in the new file; '@' tables of a section are kept
when the new section contains a line '@@keep' (all @flow/@routes/@schools/@map/@people blocks of the old section are put there in order, or
'@@routes' etc. for a single one)."""
import sys,re
b='/tmp/claude-1000/s/970553487341/scratchpad/book11b/w/'
s=open(b+sys.argv[1]+'.txt').read(); n=open(b+sys.argv[2]).read()
def split(t):
    p=re.split(r'(?m)^(?=# )',t); return p[0],[(x.split('\n',1)[0],x.split('\n',1)[1]) for x in p[1:]]
h,so=split(s); hn,sn=split(n); old=dict(so)
def blk(t,k):
    m=re.search(r'(?ms)^@'+k+r'\b.*?(?=\n\n|\Z)',t); assert m,(k); return m[0]
new={}
for k,t in sn:
    t=re.sub(r'(?m)^@@(\w+)$',lambda m:blk(old[k],m[1]),t); new[k]=t
for l in hn.strip().split('\n'):
    if l.startswith('!'):
        key=l.split(' ')[0]; h=re.sub(r'(?m)^'+re.escape(key)+r' .*$',lambda m:l,h)
out=h+''.join(k+'\n'+(new.get(k,t)).strip('\n')+'\n\n' for k,t in so)
open(b+sys.argv[1]+'.txt','w').write(out.rstrip('\n')+'\n')
