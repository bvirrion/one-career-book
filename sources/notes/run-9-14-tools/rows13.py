"""School-table rows shared in full (school and selectivity) by pairs of careers of Book 13; -a prints every row by country."""
import re,glob,os,itertools,sys
S={}
for f in sorted(glob.glob('parts/book13/careers/*.tex')):
    t=open(f).read(); i=t.index('& Places and selectivity'); e=t.index('\\bottomrule',i); r={}
    for l in t[i:e].split('\n')[1:]:
        l=re.sub(r'\s*\\\\.*','',l)
        if l.count(' & ')==2: a=l.split(' & '); r[a[0]]=(a[1],a[2])
    S[os.path.basename(f)[:-4]]=r
n=lambda x:re.sub(r'\W+',' ',' '.join(x).lower()).strip()
if '-a' in sys.argv:
    L=[a for a in sys.argv[1:] if a!='-a']
    for c in ['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']:
        print('##',c)
        g={}
        for s in L or S:
            if c in S[s]: g.setdefault(' | '.join(S[s][c]),[]).append(s)
        for k,v in sorted(g.items()): print('  ',k,' <',', '.join(v))
    sys.exit()
out=[]
for a,b in itertools.combinations(S,2):
    q=[c for c in S[a] if c in S[b] and n(S[a][c])==n(S[b][c])]
    if len(q)>4: out.append((len(q),a,b,q))
for o in sorted(out,reverse=True): print(*o)
