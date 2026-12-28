# hosts.py : every source URL behind the ids cited by the 42 careers of half 13A (own and shared ledgers), one per line
import re,glob
R='/home/bvirrion/repositories/one-course/one-career-book/'
slugs=re.findall(r'^\| \d+ \| [^|]+ \| ([a-z0-9-]+) \|',open(R+'sources/BOOK13A_PROGRESS.md').read(),re.M)
assert len(slugs)==42,len(slugs)
src={};row={}
for g in glob.glob(R+'sources/ledger/*.md')+[R+'sources/data_ledger.md']:
    for l in open(g):
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]
        if len(c)==3 and c[2].startswith('http'): src.setdefault((g,c[0]),c[2]); src.setdefault(c[0],c[2])
        elif len(c)>=5 and re.match(r'^[a-z0-9]+:[\w-]+$',c[0]): row[c[0]]=(g,c[4])
use={}
for s in slugs:
    for f in ('parts/book13/careers/%s.tex','data/pay/%s.csv','parts/book13/people/%s.tex','sources/ledger/%s.md'):
        try: t=open(R+f%s).read()
        except OSError: continue
        for i in re.findall(r'\b[a-z0-9]+:[A-Za-z0-9][\w-]*',t):
            if i in row: use.setdefault(i,set()).add(s)
out={}
for i,ss in use.items():
    g,k=row[i]; u=src.get((g,k)) or src.get(k)
    if u: out.setdefault(u,(set(),set())); out[u][0].add(i); out[u][1].update(ss)
import sys
for g in glob.glob(R+'sources/ledger/*.md'):
    n=g.split('/')[-1][:-3]
    if n in slugs or n.startswith('study-13a'):
        for l in open(g):
            c=[x.strip() for x in l.strip().strip('|').split(' | ')]
            if len(c)==3 and c[2].startswith('http'): out.setdefault(c[2],(set(),{n}))
for u in sorted(out): print(u,'\t',' '.join(sorted(out[u][0])[:6]),'\t',' '.join(sorted(out[u][1])[:6]))
