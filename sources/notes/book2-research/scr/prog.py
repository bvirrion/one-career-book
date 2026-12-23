import re,sys,csv,collections
R='/home/bvirrion/repositories/one-course/one-career-book/'
p=R+'sources/BOOK2_PROGRESS.md'; s=open(p).read()
slug,pre,pages=sys.argv[1:4]
rows=sum(1 for l in open(R+f'sources/ledger/{slug}.md') if l.startswith(f'| {pre}:'))
c=collections.Counter(r['cc'] for r in csv.DictReader(open(R+f'data/pay/{slug}.csv')) if r['kind']=='E')
e=' '.join(f'{k} {v}' for k,v in c.items())
s=re.sub(r'(\| \d+ \| [^|]* \| '+re.escape(slug)+r' \|).*',lambda m:m.group(1)+f' `{pre}` | written 2026-12-22, pages looked at | {pages} | {rows} | {e} ({sum(c.values())}) |',s)
for q,f in (('indpay','study-industrial-pay'),('indrt','study-industrial-routes')):
    n=sum(1 for l in open(R+f'sources/ledger/{f}.md') if l.startswith(f'| {q}:'))
    s=re.sub(r'(`'+q+r'` \| written 2026-12-22 \|) \d+',rf'\1 {n}',s)
if len(sys.argv)>4: s=re.sub(r'\*\*Next:\*\*.*',f'**Next:** {sys.argv[4]}',s)
open(p,'w').write(s)
