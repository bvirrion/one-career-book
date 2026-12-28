"""Pay repair of 2026-12-23: replaces country blocks in data/pay/<slug>.csv and writes the estimate rows into the career's ledger.
python3 sources/notes/book9a-research/repair.py"""
import csv,re
PFX={'personal-banker':'persban','loan-officer':'loanoff','mortgage-adviser':'mortadv','credit-analyst':'credana','relationship-manager':'relaman','private-banker':'privban','financial-planner':'finapla','financial-crime-analyst':'finaana','branch-manager':'branman','trade-finance-specialist':'tradspe','anti-money-laundering-analyst':'antiana','central-banker':'centban','investment-banker':'inveban','equity-research-analyst':'equiana','institutional-salesperson':'instsal','trader':'trader'}
P=['0','2-3','5','10']
shared=dict(re.findall(r'^\| (FG-[A-Z0-9-]+) \| (.*? \| \S+) \|$',open('sources/ledger/study-9a-guides.md',encoding='utf8').read(),re.M))
fg={}
for l in open('sources/ledger/study-9a-guides.md',encoding='utf8'):
    m=re.match(r'\| finagui:(\S+) \| .*? \| ([^|]*) \| [^|]* \| (FG-\S+) \|',l)
    if m: fg[m[1]]=(m[2],m[3])
CH={}   # slug -> cc -> (cells, note)
ROW=[]  # slug, id, quantity, value, unit, key
def c(lo,hi=None,kind='G',led='',meth='',per='year',n='',yr=2026): return (lo,hi if hi is not None else lo,per,n,yr,kind,led,meth)
def put(s,cc,note,cells): CH.setdefault(s,{})[cc]=(cells,note)
def frg(s,k,what,extra=''):
    v=fg['fr-'+k][0].split('; ')
    cells=[]
    for x in v:
        x=x.replace('above ','')
        a=x.split('--'); cells.append(c(a[0],a[-1],'G','finagui:fr-'+k))
    openend=' the last value is the lower end of an open band.' if 'above' in fg['fr-'+k][0] else ''
    put(s,'fr',f"{what} in the Paris region, fixed pay by years of experience in a recruiter's guide{';' if openend else '.'}{openend}{extra}",cells)
frg('personal-banker','part','Advisers for private customers')
frg('mortgage-adviser','part','Advisers for private customers of banks')
frg('loan-officer','prof','Advisers for professional customers')
frg('credit-analyst','cred','Credit analysts')
frg('relationship-manager','caff','Business bankers for firms')
frg('private-banker','bp','Private bankers')
frg('financial-planner','cgp','Wealth advisers of bank networks')
frg('financial-crime-analyst','comp','Compliance officers')
frg('branch-manager','agence','Branch managers')
frg('trade-finance-specialist','credoc','Documentary credit officers')
frg('anti-money-laundering-analyst','kyc','KYC and anti-laundering officers')
frg('investment-banker','ma','Mergers and capital markets')
frg('equity-research-analyst','marche','Market analysts')
# Indonesia
for s in ('anti-money-laundering-analyst','financial-crime-analyst'):
    L='finagui:id-comp'
    put(s,'id',"Compliance officers, whose posts include anti-laundering, by years of experience in a payroll firm's guide.",[c(6000000,8500000,'G',L,per='month',n=12),c(11000000,18000000,'G',L,per='month',n=12),c(11000000,18000000,'G',L,per='month',n=12),c(20000000,35000000,'G',L,per='month',n=12)])
def f(x): return ('%.2f'%x).rstrip('0').rstrip('.')
def linear(s,cc,k,lo,hi,note,unit,per,n,frm=''):
    p=PFX[s]; v=lambda y: lo+(hi-lo)*y/10
    m="the lowest pay of the range at entry, the highest after ten years, equal steps between"
    L=f'finagui:{k} {p}:{cc}-gui'
    put(s,cc,note,[c(f(v(0)),None,'E',L,m,per,n),c(f(v(2)),f(v(3)),'E',L,m,per,n),c(f(v(5)),None,'E',L,m,per,n),c(f(v(10)),None,'E',L,m,per,n)])
    ROW.append((s,f'{p}:{cc}-gui',f"Estimate, {'Indonesia' if cc=='id' else 'Portugal'}: range of the guide (finagui:{k}{frm}), {f(lo)} to {f(hi)}: lowest value at entry, highest after ten years, a tenth of the difference added for each year (after 2, 3 and 5 years)",f"{f(v(0))}; {f(v(2))}--{f(v(3))}; {f(v(5))}; {f(v(10))}",unit,fg[k][1]))
I=('IDR a month','month',12)
linear('personal-banker','id','id-pb',7e6,10e6,"Personal bankers of the largest private bank, a payroll firm's survey of bank pay.",*I)
linear('loan-officer','id','id-ro',6e6,9e6,"Relationship officers of a private bank, who bring in and prepare loans, in a payroll firm's survey of bank pay.",*I)
linear('relationship-manager','id','id-rm',9e6,16e6,"Relationship managers of two state banks, a payroll firm's survey of bank pay.",*I)
linear('credit-analyst','id','id-cap',9e6,15e6,"Credit analysts of a private bank, a payroll firm's survey of bank pay.",*I)
linear('branch-manager','id','id-bmp',25e6,45e6,"Branch managers of a private bank, a payroll firm's survey of bank pay.",*I)
E_=('EUR a year','year','')
linear('financial-planner','pt','pt-adv',28000,55000,"Financial advisers in Lisbon, a recruiter's guide without years of experience.",*E_)
linear('financial-crime-analyst','pt','pt-comp',23000,35000,"Compliance officers in Lisbon, a recruiter's guide without years of experience.",*E_)
linear('anti-money-laundering-analyst','pt','pt-comp',23000,35000,"Compliance officers in Lisbon, a recruiter's guide without years of experience.",*E_)
def ladder(s,cc,ks,vals,note,meth,q,unit,per='year',n='',keep=()):
    """vals: list of 4 (lo,hi) or None (keep the old cell)"""
    p=PFX[s]; L=' '.join('finagui:'+k for k in ks)+f' {p}:{cc}-gui'
    put(s,cc,note,[None if v is None else c(v[0],v[1] if len(v)>1 else None,'E',L,meth,per,n) for v in vals])
    ROW.append((s,f'{p}:{cc}-gui',q,'; '.join('--'.join(map(str,v)) for v in vals if v),unit,fg[ks[0]][1]))
ladder('credit-analyst','pt',['pt-cred','pt-scred'],[None,None,(32500,),(47500,)],"Agreement of several banks, specialists of level 8, then the middle of the ranges of credit analysts and senior credit analysts in Lisbon, a recruiter's guide.","the middle of the guide's range, which states no years","Estimate, Portugal: middle of the range of credit analysts (finagui:pt-cred, 25,000 to 40,000) after five years, of senior credit analysts (finagui:pt-scred, 35,000 to 60,000) after ten",'EUR a year')
ladder('relationship-manager','pt',['pt-firms'],[None,None,(35000,),(45000,)],"Agreement of several banks: client manager, level 6, its lowest pay; then managers of business customers in Lisbon, a recruiter's guide.","the lowest value of the guide's range after five years, its middle after ten","Estimate, Portugal: lowest value of the range of managers of business customers (finagui:pt-firms, 35,000 to 55,000) after five years, the middle after ten",'EUR a year')
ladder('private-banker','pt',['pt-pb','pt-spb'],[(30000,),(40000,),(56000,),(70000,)],"Private bankers and senior private bankers in Lisbon, a recruiter's guide without years of experience.","the lowest and the middle value of the private banker, then the middle and the highest of the senior one","Estimate, Portugal: private banker (finagui:pt-pb, 30,000 to 50,000), lowest value at entry and middle after two to three years; senior private banker (finagui:pt-spb, 42,000 to 70,000), middle after five years and highest after ten",'EUR a year')
ladder('branch-manager','pt',['pt-branch'],[None,None,(47500,),(60000,)],"Agreement of several banks: branch manager, level 11, its lowest pay; then branch managers in Lisbon, a recruiter's guide.","the middle and the highest value of the guide's range","Estimate, Portugal: branch manager (finagui:pt-branch, 35,000 to 60,000), middle after five years, highest after ten",'EUR a year')
ladder('investment-banker','pt',['pt-cf','pt-scf','pt-mcf'],[(25000,35000),(35000,50000),(55000,),(90000,)],"Corporate finance in Lisbon, a recruiter's guide by rank: consultant, senior consultant, manager.","the ranks placed at the years; lowest and highest value of the manager after five and ten years","Estimate, Portugal: corporate finance consultant (finagui:pt-cf) at entry, senior consultant (finagui:pt-scf) after two to three years, lowest and highest value of the manager (finagui:pt-mcf) after five and ten",'EUR a year')
ladder('equity-research-analyst','pt',['pt-mia','pt-smia'],[(25000,),(33500,),(55000,),(70000,)],"Market information analysts and senior ones in Lisbon, a recruiter's guide without years of experience.","the lowest and the middle value of the analyst, then the middle and the highest of the senior one","Estimate, Portugal: market information analyst (finagui:pt-mia, 25,000 to 42,000), lowest value at entry and middle after two to three years; senior analyst (finagui:pt-smia, 40,000 to 70,000), middle after five years, highest after ten",'EUR a year')
CAPM="posts beside the job, since the guide does not name it: lowest and middle value of the first, middle and highest of the second"
for s in ('institutional-salesperson','trader'):
    ladder(s,'pt',['pt-dcm','pt-cap'],[(25000,),(33500,),(52500,),(65000,)],"Staff for debt capital markets, then managers for capital markets, in Lisbon, a recruiter's guide.",CAPM,"Estimate, Portugal: debt capital markets (finagui:pt-dcm, 25,000 to 42,000), lowest value at entry and middle after two to three years; manager for capital markets (finagui:pt-cap, 40,000 to 65,000), middle after five years, highest after ten; the guide has no row for the job itself",'EUR a year')
RANK="the ranks of the guide placed at the years"
def esr(s,k,who):
    v=[tuple(x.split('--')) for x in fg['es-'+k][0].split('; ')]
    ladder(s,'es',['es-'+k],v,f"{who}, a recruiter's guide by rank: analyst, associate, vice-president, director.",RANK,f"Estimate, Spain: ranks of the guide (finagui:es-{k}) placed at the years: analyst at entry, associate after two to three, vice-president after five, director after ten",'EUR a year')
esr('investment-banker','man','Mergers and acquisitions in national banks and small firms')
esr('private-banker','pbn','Private bankers of national banks and small firms')
esr('institutional-salesperson','sales','Sales staff of asset managers')
def es2(s,k,ranks,vals,note,who):
    ladder(s,'es',['es-'+k],[None,None]+vals,note,RANK,f"Estimate, Spain: {who} of the guide (finagui:es-{k}) after five and ten years",'EUR a year')
es2('anti-money-laundering-analyst','aml','',[(25000,40000),(45000,60000)],"Agreement of the banks: entry level, then level 11; then analysts and associates for anti-money-laundering, a recruiter's guide.",'analyst and associate')
es2('financial-crime-analyst','comp','',[(25000,40000),(35000,50000)],"Agreement of the banks: entry level, then level 11; then analysts and associates in compliance, a recruiter's guide.",'analyst and associate')
es2('credit-analyst','crisk','',[(30000,45000),(40000,70000)],"Agreement of the banks: entry level, then level 11; then junior and senior staff for credit risk, a recruiter's guide.",'junior and senior staff')
es2('branch-manager','branch','',[(40000,55000),(55000,75000)],"Agreement of the banks: head of a branch, level 6; then junior and senior heads of a branch, a recruiter's guide.",'junior and senior head of a branch')
ladder('relationship-manager','es',['es-firms'],[None,None,None,(35000,50000)],"Agreement of the banks: entry level, level 11, level 8 for specialised commercial managers; then senior managers for firms, a recruiter's guide.","the senior rank of the guide placed after ten years","Estimate, Spain: senior manager for firms of the guide (finagui:es-firms) after ten years",'EUR a year')
ladder('investment-banker','in',['in-mad'],[(2800000,),(4500000,),(6500000,),(9250000,)],"Mergers and acquisitions in Indian banks and firms, a recruiter's guide by rank.","the associate's lowest and highest pay, then the middle of the ranges of vice-president and director","Estimate, India: ranks of the guide (finagui:in-mad): lowest and highest value of the associate at entry and after two to three years, middle of the vice-president (4,500,000 to 8,500,000) after five, middle of the director (8,000,000 to 10,500,000) after ten",'INR a year')
ladder('investment-banker','sa',['sa-iba','sa-ibas','sa-ibvp'],[None,(30000,),(45000,),(75000,)],"Graduate programme of the stock exchange group, then analyst, associate and vice-president in investment banking, a recruiter's guide for its own clients.","the lowest value of the analyst, the middle ones of associate and vice-president","Estimate, Saudi Arabia: guide by rank: lowest value of the analyst (finagui:sa-iba) after two to three years, middle value of the associate (finagui:sa-ibas) after five and of the vice-president (finagui:sa-ibvp) after ten",'SAR a month','month',12)
ladder('institutional-salesperson','sa',['sa-isas','sa-isvp'],[None,(30000,),(40000,),(60000,)],"Graduate programme of the stock exchange group, then associate and vice-president in institutional sales, a recruiter's guide for its own clients.","the lowest and the middle value of the associate, the lowest of the vice-president","Estimate, Saudi Arabia: guide by rank, institutional sales: lowest and middle value of the associate (finagui:sa-isas) after two to three and five years, lowest value of the vice-president (finagui:sa-isvp) after ten",'SAR a month','month',12)
ladder('branch-manager','nl',['nl-branch'],[None,None,None,(78024,120036)],"Agreement of the banks, scale 10, 36 hours a week; then the range of one bank for the director of a local office, 40 hours.","scale 10 assumed for the first years; the range of one bank after ten","Estimate, Netherlands: range of one bank for the director of a local office (finagui:nl-branch), 6,502 to 10,003 a month times 12, after ten years",'EUR a year')
ladder('central-banker','pt',['pt-bdp'],[(1239.61,),(1368.37,),(1667.48,),(1976.71,)],"Scale of the central bank itself, table of 2024, levels 8, 9, 11 and 13.","the levels assumed for a graduate; the scale names no post","Estimate, Portugal: scale of Banco de Portugal (finagui:pt-bdp): level 8 at the start, 9 after two years, 11 after five, 13 after ten",'EUR a month','month',14)
# United Kingdom
MM='finapay:uk-mmrisk'
put('credit-analyst','uk',"Credit analysts in London, a recruiter's guide by years of experience.",[c(45000,75000,'G',MM),c(45000,75000,'G',MM),c(75000,100000,'G',MM),c(100000,140000,'G',MM)])
T='finagui:uk-cib'
put('investment-banker','uk',"Graduate careers service, base pay: typical start, three to five years, and the lowest base pay of senior bankers.",[c(40000,70000,'G',T),c(70000,120000,'G',T),c(70000,120000,'G',T),c(150000,None,'G',T)])
T='finagui:uk-tra trader:uk-gui'
put('trader','uk',"Graduate careers service, traders in London, without bonus: entry, a few years of experience, senior traders.",[c(30000,50000,'G','finagui:uk-tra'),c(60000,120000,'G','finagui:uk-tra'),c(60000,120000,'E',T,"the band for a few years of experience kept"),c(120000,None,'E',T,"the top of the band for a few years taken as the start of the senior band")])
ROW.append(('trader','trader:uk-gui',"Estimate, United Kingdom: band for a few years of experience (finagui:uk-tra) kept after five years; its highest value after ten, below the 250,000 named for senior traders",'60000--120000; 120000','GBP a year','FG-UK-TRA'))
T='finapay:uk-3531 instsal:uk-est'
put('institutional-salesperson','uk',"Brokers, full-time: lowest tenth, lowest quarter, median; no higher point is published.",[c(30729.6,None,'E',T,"points of the distribution stand for years of experience",yr=2025),c(43594,None,'E',T,"points of the distribution stand for years of experience",yr=2025),c(58458.8,None,'O',T,yr=2025),c(82193,None,'E',T,"the median times the step from median to highest quarter among finance and investment analysts",yr=2025)])
T='finagui:uk-ret persban:uk-est'
put('personal-banker','uk',"Graduate careers service for customer-facing bankers at the start and with experience; between them bank and post office clerks, full-time.",[c(25000,28000,'G',T),c(30266.7,None,'O',T,yr=2025),c(32270.1,None,'E',T,"a point of the national distribution placed at this experience",yr=2025),c(28000,40000,'G',T)])
T='finagui:uk-ret finagui:uk-adv finapay:uk-2422 privban:uk-est'
put('private-banker','uk',"Graduate careers service: programmes of large banks at the start, wealth managers (the value they may pass) after ten years; between them finance and investment analysts and advisers, full-time.",[c(34000,42000,'G',T),None,None,c(100000,None,'G',T)])
CH['private-banker']['uk'][0][1]=c(42000,None,'E',T,"the highest starting pay of the graduate programmes")
CH['institutional-salesperson']['uk'][0][3]=c(82192,None,'E','finapay:uk-3531 instsal:uk-est',"the median times the step from median to highest quarter among finance and investment analysts",yr=2025)
for s,k,who in (('trader','struct','Structurers, a post in the same room,'),('institutional-salesperson','rm','Relationship managers of investment banks, the nearest post,')):
    p=PFX[s]; v=[x.replace('above ','').split('--') for x in fg['fr-'+k][0].split('; ')]
    ladder(s,'fr',['fr-'+k],[tuple(x) for x in v],f"{who} in the Paris region, fixed pay by years of experience in a recruiter's guide.","the bands of a nearby post",f"Estimate, France: the guide names no row for the job; bands by years of a nearby post (finagui:fr-{k})",'EUR a year')
ROW.append(('private-banker','privban:uk-gui',"Estimate, United Kingdom: highest starting pay of the graduate programmes in retail banks (finagui:uk-ret, 34,000 to 42,000), kept after two to three years",'42000','GBP a year','FG-UK-RET'))
CH['private-banker']['uk'][0][1]=c(42000,None,'E','finagui:uk-ret privban:uk-gui',"the highest starting pay of the graduate programmes")

SRC={}
def main():
    for s,cs in CH.items():
        path=f'data/pay/{s}.csv'; rows=list(csv.reader(open(path,encoding='utf8'))); head,body=rows[0],rows[1:]
        for cc,(cells,note) in cs.items():
            for pt,cell in zip(P,cells):
                i=next(i for i,r in enumerate(body) if r[0]==cc and r[1]==pt); r=body[i]
                if cell:
                    lo,hi,per,n,yr,kind,led,meth=cell
                    body[i]=[cc,pt,str(lo),str(hi),per,str(n),str(yr),kind,'base',led,'',meth]
                body[i][10]=note if pt=='0' else ''
        with open(path,'w',encoding='utf8',newline='') as h:
            w=csv.writer(h,lineterminator='\n'); w.writerow(head); w.writerows(body)
    for s,i,q,v,u,k in ROW:
        p=f'sources/ledger/{s}.md'; t=open(p,encoding='utf8').read()
        if f'| {k} |' not in t.split('## Rows')[0]:
            title,url=shared[k].rsplit(' | ',1)
            a,b=t.split('## Rows',1); t=a.rstrip()+f'\n| {k} | {title} (shared key) | {url} |\n\n## Rows'+b
        line=f'| {i} | {q} | {v} | {u} | {k} | 2026-12-23 |'
        t=re.sub(r'^\| '+re.escape(i)+r' \|.*\n','',t,flags=re.M).rstrip()+'\n'+line+'\n'
        open(p,'w',encoding='utf8').write(t)
main()
