import re,sys
from itertools import combinations
for f in sys.argv[1:]:
    t=open(f).read()
    paras=[re.sub(r'%.*','',p).strip() for p in re.split(r'\n\s*\n|\n\\item',t)]
    paras=[p for p in paras if len(p.split())>8 and 'tikz' not in p and 'tabular' not in p]
    heads=re.findall(r'\\(?:paragraph|section)\{([^}]*)\}',t)
    d=[h for h in set(heads) if heads.count(h)>1]
    if d: print(f,'dup heads',d)
    ws=[set(re.findall(r'[a-z]{4,}|\d+',p.lower())) for p in paras]
    for i,j in combinations(range(len(paras)),2):
        s=len(ws[i]&ws[j])/max(1,min(len(ws[i]),len(ws[j])))
        if s>0.55: print(f.split('/')[-1],round(s,2),'\n  A',paras[i][:230].replace('\n',' '),'\n  B',paras[j][:230].replace('\n',' '))
