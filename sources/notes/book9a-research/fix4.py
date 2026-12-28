# Spain: the open guide of LHH (years of experience) replaces the disputed copy of another firm's guide. Run once.
import csv,io,re
K='| FG-ES-LHH | LHH, Guía Salarial 2026, Spain, Banca, pp. 22--23 (multinational firms, base pay, by minimum years of experience) | https://www.lhh.com/es-es/guia-salarial/-/jssmedia/project/lhh/lhhes/pdfs/guia-salarial-2026-lhh.pdf |'
R=[('es-lhw','wealth management: junior adviser with more than 3 years; senior adviser with more than 5; director of private banking with more than 10','35000; 70000; 100000','10; 40; 60'),
('es-lhib','investment banking, private equity and debt funds: analyst with more than 3 years; associate with more than 5; vice-president with more than 8; director with more than 10','40000; 70000; 90000; 150000','15; 30; 50; 70'),
('es-lhrisk','risk, with more than 3 / 5 / 10 years; head of risk with more than 10','40000; 70000; 100000; 150000','15; 25; 30; 40'),
('es-lhcomp','compliance and, with the same values, anti-money-laundering, with more than 3 / 5 / 10 years','35000; 60000; 90000','10; 25; 35'),
('es-lhpriv','manager for private customers in a bank, with more than 3 / 5 / 10 years','35000; 45000; 60000','10; 20; 30'),
('es-lhfirm','manager for business customers in a bank, with more than 3 / 5 / 10 years','40000; 60000; 70000','10; 20; 30'),
('es-lhbr','deputy head of a branch and head of a branch, each with more than 10 years','80000; 90000','40; 40')]
p='sources/ledger/study-9a-guides.md';t=open(p).read()
t=t.replace('| FG-ES-MP |',K+'\n| FG-ES-MP |',1).rstrip('\n')+'\n'
for i,d,v,b in R: t+=f'| finagui:{i} | Spain, a recruiter\'s guide for 2026, multinational firms, {d}: base pay a year; variable part on top in % of base pay {b} | {v} | EUR a year | FG-ES-LHH | 2026-12-23 |\n'
open(p,'w').write(t)
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
NY="the guide starts at three years: its first value stands for two to three, less a fifth for entry"
def y(pt,v,k,led,m='',n=''): return (pt,v,k,led,m,n)
A='agreement'
W={
'credit-analyst':('credana',[('5',70000,'G','finagui:es-lhrisk',''),('10',100000,'G','finagui:es-lhrisk','')],"Agreement of the banks: entry level, then level 11; then risk staff of multinational firms, a recruiter's guide."),
'risk-manager':('riskman',[('5',70000,'G','finagui:es-lhrisk',''),('10',100000,'G','finagui:es-lhrisk','')],"Agreement of the banks: entry level, then level 11; then risk staff of multinational firms, a recruiter's guide."),
'financial-crime-analyst':('finaana',[('5',60000,'G','finagui:es-lhcomp',''),('10',90000,'G','finagui:es-lhcomp','')],"Agreement of the banks: entry level, then level 11; then anti-money-laundering staff of multinational firms, a recruiter's guide."),
'anti-money-laundering-analyst':('antiana',[('5',60000,'G','finagui:es-lhcomp',''),('10',90000,'G','finagui:es-lhcomp','')],"Agreement of the banks: entry level, then level 11; then anti-money-laundering staff of multinational firms, a recruiter's guide."),
'relationship-manager':('relaman',[('10',70000,'G','finagui:es-lhfirm','')],"Agreement of the banks: entry level, level 11, level 8 for specialised commercial managers; then managers for business customers in multinational firms, a recruiter's guide."),
'branch-manager':('branman',[('5',60000,'E','finagui:es-lhfirm','the pay of a manager for business customers with more than five years'),('10',90000,'G','finagui:es-lhbr','')],"Agreement of the banks: head of a branch, level 6; then a recruiter's guide for multinational firms."),
'private-banker':('privban',[('0',28000,'E','finagui:es-lhw',NY),('2-3',35000,'E','finagui:es-lhw',NY),('5',70000,'G','finagui:es-lhw',''),('10',100000,'G','finagui:es-lhw','')],"Wealth management in multinational firms, a recruiter's guide: junior adviser, senior adviser, director of private banking."),
}
ib="Investment banking and private equity in multinational firms, a recruiter's guide: analyst, associate, vice-president."
for s,px in (('investment-banker','inveban'),('private-equity-associate','privass'),('venture-capitalist','ventcap')):
    W[s]=(px,[('0',32000,'E','finagui:es-lhib',NY),('2-3',40000,'E','finagui:es-lhib',NY),('5',70000,'G','finagui:es-lhib',''),('10',90000,'G','finagui:es-lhib','')],ib)
W['institutional-salesperson']=('instsal',[('0',32000,'E','finagui:es-lhib',NY),('2-3',40000,'E','finagui:es-lhib',NY),('5',70000,'E','finagui:es-lhib','associates of investment banks stand for sales staff'),('10',90000,'E','finagui:es-lhib','vice-presidents of investment banks stand for sales staff')],"Investment banking in multinational firms, a recruiter's guide: analyst, associate, vice-president.")
for s,(px,cells,note) in W.items():
    f=f'data/pay/{s}.csv'; rows=list(csv.DictReader(open(f,encoding='utf8'))); est=[]
    for r in rows:
        if r['cc']!='es': continue
        if r['point']=='0': r['note']=note
        for pt,v,k,led,m in cells:
            if r['point']==pt:
                r.update(low=str(v),high=str(v),period='year',per_year='',year='2026',kind=k,ledger=led+(f' {px}:es-lh' if k=='E' else ''),method=m)
                if k=='E': est.append((pt,v))
    b=io.StringIO();w=csv.DictWriter(b,H,lineterminator='\n');w.writeheader();w.writerows(rows);open(f,'w',encoding='utf8').write(b.getvalue())
    p=f'sources/ledger/{s}.md';ls=open(p,encoding='utf8').read().rstrip('\n').split('\n')
    old='privass:es-est ventcap:es-est riskman:es-gui instsal:es-gui privban:es-gui inveban:es-gui branman:es-gui relaman:es-gui antiana:es-gui finaana:es-gui credana:es-gui'.split()
    ls=[l for l in ls if not any(l.startswith(f'| {o} |') for o in old)]
    i=max(n for n,l in enumerate(ls) if re.match(r'\| [A-Z0-9-]+ \| .*https?://',l)); ls.insert(i+1,K.replace(' | https',' (shared key) | https'))
    if est: ls.append(f'| {px}:es-lh | Estimate, Spain, from {cells[0][3]} ('+('the guide starts at more than three years: its first value stands for two to three years, less a fifth for entry; the values for more than five and eight years are those of associates and vice-presidents of investment banks' if s=='institutional-salesperson' else 'manager for business customers with more than five years, for a head of a branch at five years' if s=='branch-manager' else 'the guide starts at more than three years: its first value stands for two to three years, less a fifth for entry')+') | '+'; '.join(str(v) for _,v in est)+' | EUR a year | FG-ES-LHH | 2026-12-23 |')
    if not any('FG-ES-MP' in l and not l.startswith('| FG-') for l in ls): ls=[l for l in ls if not l.startswith('| FG-ES-MP |')]
    open(p,'w',encoding='utf8').write('\n'.join(ls)+'\n')
