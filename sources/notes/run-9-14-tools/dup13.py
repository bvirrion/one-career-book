"""Sentences alike across Book 13 (paragraphs joined first). dup13.py [ratio] [minwords]"""
import re,glob,os,sys,collections
from difflib import SequenceMatcher as SM
r0=float(sys.argv[1]) if len(sys.argv)>1 else .8; mw=int(sys.argv[2]) if len(sys.argv)>2 else 9
S=[]
for f in sorted(glob.glob('parts/book13/careers/*.tex')):
    s=os.path.basename(f)[:-4]; t=open(f).read()
    t=re.sub(r'\\begin\{measure\}.*?\\end\{measure\}','',t,flags=re.S); t=re.sub(r'\\begin\{(omfigure|figure)\}.*?\\end\{\1\}','',t,flags=re.S)
    t=t[:t.index('\\section{Related careers}')]
    t=re.sub(r'(?<!\\)%.*','',t)
    for p in re.split(r'\n\s*\n|\\item|\\glance',t):
        p=re.sub(r'\\(paragraph|textbf|loc|emph)\{([^}]*)\}',r'\2 ',p); p=re.sub(r'\(?\\cref\{[^}]*\}\)?','',p); p=re.sub(r'\s+',' ',p)
        if 'paychart' in p: continue
        for q in re.split(r'(?<=[.!?])\s+',p):
            w=re.findall(r"[a-z0-9']+",q.lower())
            if len(w)>=mw: S.append((s,q,w,set(w)))
inv=collections.defaultdict(list)
for i,x in enumerate(S):
    for w in x[3]: inv[w].append(i)
rare={w for w,v in inv.items() if len(v)<250}; out=[]
for i,x in enumerate(S):
    c=collections.Counter(j for w in x[3]&rare for j in inv[w] if j>i and S[j][0]!=x[0])
    for j,k in c.items():
        y=S[j]
        if len(x[3]&y[3])/max(len(x[3]),len(y[3]))>=r0-.15:
            r=SM(None,x[2],y[2]).ratio()
            if r>=r0: out.append((r,x,y))
# groups
g={}
def fnd(a):
    while g.setdefault(a,a)!=a: a=g[a]
    return a
idx={id(x):i for i,x in enumerate(S)}
for r,a,b in out: g[fnd(idx[id(b)])]=fnd(idx[id(a)])
G=collections.defaultdict(list)
for k in list(g): G[fnd(k)].append(k)
print(len(out),len(G))
for k,v in sorted(G.items(),key=lambda z:-len(z[1])):
    print(f'[{len(v)}]',' / '.join(S[i][0] for i in v)); 
    for i in v[:2]: print('    ',S[i][1][:260])
