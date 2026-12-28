# ruling of 2026-12-23 (19:20, 20:00): medians placed at a number of years are E; the gated Saudi guide is withdrawn. Run once.
import csv,re,glob,io
prog=open('sources/BOOK9A_PROGRESS.md').read()
S=[(m[1],m[2]) for m in re.finditer(r'^\| \d+ \| [^|]+ \| ([a-z-]+) \| (\w+) \| done',prog,re.M)]
if 'risk-manager' not in [s for s,_ in S]: S.append(('risk-manager','riskman'))
rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f):
        m=re.match(r'\| ([a-z0-9]+:[\w-]+) \|',l)
        if m: rows[m[1]]=[x.strip() for x in l.strip().strip('|').split(' | ')]
C={'us':('United States','USD a year'),'uk':('United Kingdom','GBP a year'),'br':('Brazil','BRL a month')}
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
def read(s): 
    return list(csv.DictReader(open(f'data/pay/{s}.csv',encoding='utf8')))
def write(s,R):
    b=io.StringIO(); w=csv.DictWriter(b,H,lineterminator='\n'); w.writeheader(); w.writerows(R); open(f'data/pay/{s}.csv','w',encoding='utf8').write(b.getvalue())
def addrow(s,l):
    p=f'sources/ledger/{s}.md'; t=open(p,encoding='utf8').read().rstrip('\n'); open(p,'w',encoding='utf8').write(t+'\n'+l+'\n')
SA={'investment-banker','institutional-salesperson','private-equity-associate','venture-capitalist'}
for s,px in S:
    R=read(s); ch=0
    assert list(R[0].keys())==H,(s,R[0].keys())
    for r in R:
        if r['kind']=='O':
            cc,pt=r['cc'],r['point']; ids=[i for i in r['ledger'].split() if i in rows and not i.endswith('-est')]
            v=r['low']; src=next((i for i in ids if any(v.rstrip('0').rstrip('.') in x.replace(',','') for x in rows[i])),ids[-1])
            key=next((x for x in rows[src][-3:] if re.fullmatch(r'[A-Z0-9]+(-[A-Z0-9]+)+',x)),'?')
            nid=f'{px}:{cc}-med'
            r['kind']='E'; r['method']='the national median stands for this number of years'; r['ledger']+=' '+nid; ch=1
            yrs='five years' if pt=='5' else 'two to three years'
            addrow(s,f'| {nid} | Estimate, {C[cc][0]}: the median of the national figures ({src}), which are not given by years of experience, placed at {yrs} | {v} | {C[cc][1]} | {key} | 2026-12-23 |')
            print(s,cc,pt,v,src,key)
        if s in SA and r['cc']=='sa':
            ch=1; pt=r['point']
            lo,hi={'0':('12350','14000'),'2-3':('20650','21580'),'5':('23440','23440'),'10':('28100','28100')}[pt]
            r.update(low=lo,high=hi,year='2025',ledger='finapay:sa-tad' if pt=='0' else 'finapay:sa-risk')
            if pt=='0':
                r['note']='Graduate programme of the stock exchange group, then the average of the staff who take risks for one bank.'
                if s in('private-equity-associate','venture-capitalist'): r['method']="the pay of the exchange group's graduate programme"
            else: r['method']="the bank's average times the steps of the civil service"
    if ch: write(s,R)
