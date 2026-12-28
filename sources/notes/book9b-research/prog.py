"""prog.py <slug> <pages> [next]: marks a career done in PROGRESS from its ledger and csv."""
import sys,re,csv
R='/home/bvirrion/repositories/one-course/one-career-book/'; s=sys.argv[1]
p=R+'sources/BOOK9B_PROGRESS.md'; t=open(p).read()
m=re.search(r'\| (\d+) \| ([^|]*) \| '+s+r' \| (\w+) \|[^\n]*',t); no,name,P=m.groups()
own=len(re.findall(r'^\| '+P+':',open(f'{R}sources/ledger/{s}.md').read(),re.M))
c={}
for r in csv.reader(open(f'{R}data/pay/{s}.csv')):
    if 'E' in r[5:9]: c[r[0]]=c.get(r[0],0)+1
e=' '.join(f'{k}{v}' for k,v in c.items())+f' ({sum(c.values())})'
t=t.replace(m[0],f'| {no} | {name} | {s} | {P} | done 2026-12-23 | {sys.argv[2]} | {own} | {e} |')
nx=re.search(r'\| '+str(int(no)+1)+r' \| [^|]* \| ([\w-]+) \|',t); nx=nx[1] if nx else 'closing checks'
t=re.sub(r'^\*\*Next:\*\*.*',f'**Next:** career {int(no)+1} ({nx}).',t,flags=re.M); open(p,'w').write(t); print(own,e,'next',nx)
