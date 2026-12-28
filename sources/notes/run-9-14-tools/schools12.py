"""Pairs of careers of Book 12 whose route or school tables share many rows. schools12.py [min=5] [route|school]"""
import re,sys,os,itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat12 import order,R
mn=int(sys.argv[1]) if len(sys.argv)>1 else 5; kind=sys.argv[2] if len(sys.argv)>2 else 'school'
def rows(s):
    t=open(f'{R}/parts/book12/careers/{s}.tex').read()
    a=t.index('selective it is, and where to'); b=t.index('\\section{Pay')
    d=t[a:b] if kind=='school' else t[t.index('\\section{Routes in}'):a]
    out={}
    for l in d.split('\n'):
        l0=re.sub(r'\s*% ledger.*','',l)
        m=re.match(r'(\w[\w ]+?) & (.*)\\\\$',l0.strip())
        if m and m[1]!='Country':
            v=m[2] if kind=='route' else m[2]
            out[m[1]]=re.sub(r'\W+',' ',re.sub(r'\\loc|\(\d+\)|, psychology|, bachelor','',v)).strip().lower()
    return out
D={s:rows(s) for s in order}
if __name__=='__main__':
    for a,b in itertools.combinations(order,2):
        c=[k for k in D[a] if D[b].get(k)==D[a][k]]
        if len(c)>=mn: print(len(c),a,'/',b,':',', '.join(c))
