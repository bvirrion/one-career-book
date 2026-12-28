"""Sentences alike across the chapters of a book: python3 dup14.py 14 [min words] [min ratio]"""
import re,glob,os,sys,itertools,collections
from difflib import SequenceMatcher as SM
N=sys.argv[1];mw=int(sys.argv[2]) if len(sys.argv)>2 else 8;r0=float(sys.argv[3]) if len(sys.argv)>3 else .72
S=[]
for f in sorted(glob.glob(f'parts/book{N}/careers/*.tex')):
    s=os.path.basename(f)[:-4]
    for n,l in enumerate(open(f),1):
        l=re.split(r'(?<!\\)%',l)[0].strip()
        if not l or re.match(r'\\(node|draw|begin|end|chapter|label|foreach|par|omimg|input|section|toprule|midrule|paychart|glance)|Country|[A-Z][a-z ]+(States|Kingdom|[a-z]) &',l) or '&' in l: continue
        l=re.sub(r'\\(paragraph|textbf|loc|emph)\{([^}]*)\}',r'\2 ',l);l=re.sub(r'\\item|\\cref\{[^}]*\}|[()]','',l)
        for q in re.split(r'(?<=[.!?])\s+',l):
            w=re.findall(r"[a-z0-9']+",q.lower())
            if len(w)>=mw: S.append((s,n,q,w,set(w)))
out=[]
inv=collections.defaultdict(list)
for i,x in enumerate(S):
    for w in x[4]: inv[w].append(i)
rare={w for w,v in inv.items() if len(v)<250}
for i,x in enumerate(S):
    c=collections.Counter(j for w in x[4]&rare for j in inv[w] if j>i and S[j][0]!=x[0])
    for j,k in c.items():
        y=S[j]
        if len(x[4]&y[4])/max(len(x[4]),len(y[4]))>=r0-.1:
            r=SM(None,x[3],y[3]).ratio()
            if r>=r0: out.append((r,x,y))
print(len(out))
pc=collections.Counter(tuple(sorted((a[0],b[0]))) for _,a,b in out)
print(pc.most_common(40))
for r,a,b in sorted(out,key=lambda z:(z[1][0],z[1][1])): print(f'{r:.2f} {a[0]}:{a[1]} {a[2][:170]}\n     {b[0]}:{b[1]} {b[2][:170]}')
