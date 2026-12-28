"""Related careers of half 11A: \\cref where the career is in a group file of this half, plain name where not yet written. Idempotent.
Run from the repo root after a career is added to its group file."""
import re
G=['legal-support','lawyers','courts']
have=[];allc=[]
for g in G:
    for l in open('parts/book11/groups/%s.tex'%g):
        m=re.match(r'\\input\{.*/careers/(.*)\}',l)
        if m: have.append(m.group(1))
for l in open('sources/BOOK11A_PROGRESS.md'):
    m=re.match(r'\| \d+ \| [^|]+ \| ([a-z-]+) \|',l)
    if m: allc.append(m.group(1))
for s in have:
    p='parts/book11/careers/%s.tex'%s; t=o=open(p,encoding='utf8').read()
    for x in allc:
        name=x.replace('-',' '); name=name[0].upper()+name[1:]
        name=name.replace('In house','In-house')
        if x in have: t=re.sub(r'(\\item \\textbf\{%s\})(?! \(\\cref):'%re.escape(name),lambda m:m.group(1)+' (\\cref{ch:%s}):'%x,t)
        else: t=t.replace(' (\\cref{ch:%s})'%x,'')
    left=[r for r in re.findall(r'\\cref\{ch:([a-z-]+)',t) if r not in have]
    if t!=o: open(p,'w',encoding='utf8').write(t); print('changed',s)
    if left: print('CHECK',s,left)
