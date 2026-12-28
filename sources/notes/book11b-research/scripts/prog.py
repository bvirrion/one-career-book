import re,sys,csv,collections
R='/home/bvirrion/repositories/one-course/one-career-book/'
slug,next_=sys.argv[1],sys.argv[2]
pages=sys.argv[3] if len(sys.argv)>3 else '8'
p=R+'sources/BOOK11B_PROGRESS.md'; t=open(p).read()
own=sum(1 for l in open(R+f'sources/ledger/{slug}.md') if re.match(r'\| [a-z]+:',l) and '-est-' not in l)
c=collections.Counter(r['cc'] for r in csv.DictReader(open(R+f'data/pay/{slug}.csv')) if r['kind']=='E')
e=f"{sum(c.values())} ("+', '.join(f'{k} {v}' for k,v in c.items())+')'
t=re.sub(rf'(\| \d+ \| [^|]+ \| {slug} \| [a-z]+ \|)[^\n]*',rf'\1 done, pages looked at | {pages} | {own} | {e} |',t)
t=re.sub(r'\*\*Next:\*\*[^\n]*','**Next:** '+next_,t)
if 'study-11b-pay.md |' not in t:
    n=sum(1 for l in open(R+'sources/ledger/study-11b-pay.md') if l.startswith('| lawbpay:'))
    t=t.replace('| ledger | prefix | status | rows |\n|---|---|---|---|\n',f'| ledger | prefix | status | rows |\n|---|---|---|---|\n| study-11b-pay.md | lawbpay | done | {n} |\n')
for f,q in (('study-11b-pay.md','lawbpay'),('study-11b-schools.md','lawbsch')):
    n=sum(1 for l in open(R+'sources/ledger/'+f) if l.startswith(f'| {q}:')); t=re.sub(rf'\| {f} \| {q} \| done \| \d+ \|',f'| {f} | {q} | done | {n} |',t)
open(p,'w').write(t); print(own,e)
