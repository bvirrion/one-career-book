"""Fixer 9A, 2026-12-24: pay by family, country by country. Run from the repo root: python3 sources/notes/book9-fix9a/pay9a.py
Idempotent: replaces the rows of the countries named here and adds missing ledger rows and sources."""
import csv,re,sys
D='2026-12-24'
FIELDS='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
PTS=['0','2-3','5','10']
def pfx(s): return re.search(r'prefix `([a-z0-9]+)`',open(f'sources/ledger/{s}.md').read()).group(1)
def addrow(s,rid,claim,val,unit,key):
    addsrc(s,key,'','see')
    p=f'sources/ledger/{s}.md'; t=open(p,encoding='utf8').read()
    line=f'| {rid} | {claim} | {val} | {unit} | {key} | {D} |'
    if re.search(r'^\| '+re.escape(rid)+r' \|.*$',t,re.M): t=re.sub(r'^\| '+re.escape(rid)+r' \|.*$',lambda m:line,t,flags=re.M)
    else: t=t.rstrip('\n')+'\n'+line+'\n'
    open(p,'w',encoding='utf8').write(t)
def addsrc(s,key,title,url):
    if not url.startswith(('http','data/')):
        import glob
        for q in sorted(glob.glob('sources/ledger/*.md')):
            m=re.search(r'^\| '+re.escape(key)+r' \| (.*?) \| ((?:http|data/)\S*) \|',open(q,encoding='utf8').read(),re.M)
            if m: title,url=m.group(1).replace(' (shared key)','')+' (shared key)',m.group(2); break
        else: raise SystemExit('no source '+key)
    p=f'sources/ledger/{s}.md'; t=open(p,encoding='utf8').read()
    if re.search(r'^\| '+re.escape(key)+r' \|',t,re.M): return
    L=t.split('\n'); i=[k for k,l in enumerate(L) if l.startswith('|')]
    j=next(k for k in i if L[k].startswith('| id |')); last=max(k for k in i if k<j)
    L.insert(last+1,f'| {key} | {title} | {url} |'); open(p,'w',encoding='utf8').write('\n'.join(L))
def f(x):
    return x if isinstance(x,str) else (f'{x:.2f}'.rstrip('0').rstrip('.') if isinstance(x,float) else str(x))
def put(s,cc,cells,note=None):
    """cells: 4 tuples (low,high,period,per_year,year,kind,basis,ledger,method)"""
    p=f'data/pay/{s}.csv'; R=list(csv.DictReader(open(p,encoding='utf8'))); idx=[i for i,r in enumerate(R) if r['cc']==cc]
    old=next((R[i]['note'] for i in idx if R[i]['note']),'')
    new=[dict(zip(FIELDS,[cc,pt]+[f(x) for x in c[:8]]+['',c[8]])) for pt,c in zip(PTS,cells)]
    new[0]['note']=old if note is None else note
    R[idx[0]:idx[-1]+1]=new
    with open(p,'w',encoding='utf8',newline='') as h:
        w=csv.DictWriter(h,FIELDS,lineterminator='\n'); w.writeheader(); w.writerows(R)
def rows(s,cc): return [r for r in csv.DictReader(open(f'data/pay/{s}.csv',encoding='utf8')) if r['cc']==cc]
def tup(r,**k):
    q=dict(r); q.update({a:f(b) for a,b in k.items()}); return (q['low'],q['high'],q['period'],q['per_year'],q['year'],q['kind'],q['basis'],q['ledger'],q['method'])

# ---------- shared rows
addsrc('loan-officer','LO-BLS-Q','U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics, frequently asked questions (what counts as wages)','https://www.bls.gov/oes/oes_ques.htm')
addrow('loan-officer','loanoff:us-method','United States, wage survey of the Bureau of Labor Statistics: straight-time gross pay; counts base rates, commissions, production bonuses, incentive pay, tips, cost-of-living allowances; leaves out year-end and other non-production bonuses, overtime pay, profit sharing, stock bonuses','text','text','LO-BLS-Q')
addsrc('loan-officer','LO-ONS-G','Office for National Statistics, Guide to interpreting Annual Survey of Hours and Earnings (ASHE) estimates','https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/methodologies/guidetointerpretingannualsurveyofhoursandearningsasheestimates')
addrow('loan-officer','loanoff:uk-method','United Kingdom, Annual Survey of Hours and Earnings: gross pay before tax without payments in kind; the parts of pay are basic pay, overtime, incentive pay (profit sharing, bonus, piecework, commission), shift premiums and other pay','text','text','LO-ONS-G')
addsrc('bank-teller','BT-FR-BTS','INSEE, Note méthodologique, Base Tous salariés 2025','https://www.insee.fr/fr/metadonnees/source/fichier/Note_methodologique_BTS_2025.pdf')
addrow('bank-teller','banktel:fr-method','France, Base Tous salariés: gross pay is all sums received by the employee before social contributions, profit sharing included','text','text','BT-FR-BTS')
addsrc('credit-analyst','CA-ES-MET','INE, Encuesta Cuatrienal de Estructura Salarial 2022, methodology','https://ine.es/metodologia/t22/meto_ees22.pdf')
addrow('credit-analyst','credana:es-method','Spain, survey of the structure of earnings: yearly gross earnings contain all payments of the year in money and in kind before tax, those that are not paid every month included','text','text','CA-ES-MET')
addsrc('bank-teller','BT-IN-SBIJA','State Bank of India, Junior Associates 2024 (Ladakh), detailed advertisement, 7 December 2024, points 6 and 7','https://sbi.co.in/documents/77530/0/07122024-JA+2024-Ladakh-Detailed+Advt.pdf/29ec9d4e-606b-59f9-b36d-56f32853005b')
addrow('bank-teller','banktel:in-tot','India, State Bank of India, clerks (junior associates): scale 24,050 to 64,480 a month, basic pay at the start 26,730 (two increments for graduates); about 46,000 a month in all with dearness and other allowances; so the whole pay is 1.72 times the basic pay (46,000 / 26,730)','26730; 46000; 1.72','INR a month; ratio','BT-IN-SBIJA')
addsrc('institutional-salesperson','IS-FR-376A','INSEE, PCS 2003, profession 376a, Cadres des marchés financiers','https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/376a')
addrow('institutional-salesperson','instsal:fr-376a','France, INSEE group 376a, managers of the financial markets: names among others the trader, the seller on the exchange (sales), the stockbroker (salaried), the financial analyst, the portfolio manager and the risk manager of a bank','text','text','IS-FR-376A')

FM='FM-US-ONW'
def onw(s): addsrc(s,FM,'O*NET OnLine, national wages by occupation, 2025 data (shared key)','https://www.onetonline.org/link/localwages/13-2051.00')
US={'13-2072':('loan officers',(39430,52730,76690,104080)),'13-2041':('credit analysts',(56250,65210,83510,122460)),'13-2052':('personal financial advisers',(50190,72440,105070,176790)),
'13-2099':('financial specialists outside the other groups, fraud examiners among them',(48460,61290,81100,110410)),'13-1041':('compliance officers',(48220,61280,80730,109010)),'11-3031':('financial managers of all industries, branch and portfolio managers among them',(94310,125490,166570,219980)),
'13-2051':('financial and investment analysts',(63720,79290,102740,133340)),'13-2054':('financial risk specialists',(64820,83980,117330,158250)),'41-3031':('sales agents for securities, commodities and financial services, traders and brokers among them',(48040,56540,78660,129950)),
'43-3071':('tellers',(34360,37040,43030,46580)),'43-4141':('new accounts clerks',(38180,43920,47670,55100)),'11-2032':('public relations managers',(82410,106580,146910,204520))}
USG={'bank-teller':'43-3071','personal-banker':'43-4141','loan-officer':'13-2072','mortgage-adviser':'13-2072','relationship-manager':'13-2072','credit-analyst':'13-2041','credit-rating-analyst':'13-2041','private-banker':'13-2052','financial-planner':'13-2052',
'financial-crime-analyst':'13-2099','trade-finance-specialist':'13-2099','branch-manager':'11-3031','portfolio-manager':'11-3031','anti-money-laundering-analyst':'13-1041','risk-manager':'13-2054','investor-relations-manager':'11-2032',
**{s:'13-2051' for s in 'investment-banker equity-research-analyst investment-analyst private-equity-associate venture-capitalist esg-analyst fixed-income-analyst mergers-and-acquisitions-analyst real-estate-investment-analyst'.split()},
**{s:'41-3031' for s in 'institutional-salesperson trader stockbroker sales-trader'.split()}}
for s,o in USG.items():
    n,v=US[o]; k=pfx(s); onw(s); rid=f'{k}:us-pct'
    addrow(s,rid,f'Estimate, United States: national wages of May 2025, {n} (page of occupation {o}.00): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten; the statistics give no years of experience, this book places them (sources/notes/book9-us-placing.md)','; '.join(map(str,v)),'USD a year',FM)
    put(s,'us',[(x,x,'year','',2025,'E','base',rid,'national percentile placed on the years by this book') for x in v],f'National wages of {n}: lowest tenth, lowest quarter, median, highest quarter.')

UKG={'2422':('finance and investment analysts and advisers','finapay:uk-2422',(28198.1,36888.9,50578.1,71112.2)),'3531':('brokers','finapay:uk-3531',(30729.6,43594.0,58458.8,82192))}
for s,o in {'credit-analyst':'2422','credit-rating-analyst':'2422','investment-analyst':'2422','fixed-income-analyst':'2422','stockbroker':'3531','sales-trader':'3531'}.items():
    n,i,v=UKG[o]; k=pfx(s); addsrc(s,'ONS-ASHE-T14','ONS, Annual Survey of Hours and Earnings 2025, Table 14 (approved data, study-uk-ashe) (shared key)','https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14')
    addrow(s,f'{k}:uk-pct',f'Estimate, United Kingdom: {n} (SOC {o}), full-time, 2025 ({i}): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten'+(' (instsal:uk-est)' if o=='3531' else ''),'; '.join(map(f,v)),'GBP a year','ONS-ASHE-T14')
    put(s,'uk',[(x,x,'year','',2025,'E','total',f'{i} {k}:uk-pct','national percentile placed on the years by this book') for x in v],f'National pay of {n}, full-time: lowest tenth, lowest quarter, median, highest quarter.')

ES=(20180.7,27624.21,40187.32,55152.3)
for s in 'credit-analyst financial-crime-analyst anti-money-laundering-analyst central-banker equity-research-analyst investment-analyst trader risk-manager esg-analyst fixed-income-analyst real-estate-investment-analyst credit-rating-analyst investor-relations-manager'.split():
    k=pfx(s); addsrc(s,'FM-ES-INE','INE, Encuesta de Estructura Salarial 2022, by occupation (shared key)','data/derived/PAY_DATA.md')
    addrow(s,f'{k}:es-pct','Estimate, Spain: specialists in administration, finance and marketing (finamkt:es-26), 2022, all hours: lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten','; '.join(map(f,ES)),'EUR a year','FM-ES-INE')
    put(s,'es',[(x,x,'year','',2022,'E','total',f'finamkt:es-26 {k}:es-pct','national percentile placed on the years by this book') for x in ES],'National pay of specialists in administration, finance and marketing, 2022, all hours: lowest tenth, lowest quarter, median, highest quarter.')

# ---------- India: whole pay of the public banks
W=1.72
def whole(s,basic,extra,claim):
    k=pfx(s); addsrc(s,'BT-IN-SBIJA','State Bank of India, Junior Associates 2024 (Ladakh), detailed advertisement, 7 December 2024 (shared key)','https://sbi.co.in/documents/77530/0/07122024-JA+2024-Ladakh-Detailed+Advt.pdf/29ec9d4e-606b-59f9-b36d-56f32853005b')
    v=[tuple(int(round(x*W,-1)) for x in b) for b in basic]
    addrow(s,f'{k}:in-whole',f'Estimate, India: {claim}: basic pay times 1.72, the whole pay over the basic pay that State Bank of India states for new clerks (banktel:in-tot)','; '.join(f'{a}--{b}' if a!=b else f'{a}' for a,b in v),'INR a month','BT-IN-SBIJA')
    put(s,'in',[(a,b,'month',12,2026,'E','base',f'{extra} banktel:in-tot {k}:in-whole','basic pay of the public scale times 1.72 for the allowances, the ratio that State Bank of India states for its clerks') for a,b in v])
one=lambda *a:[x if isinstance(x,tuple) else (x,x) for x in a]
PO=one(48480,(52480,54480),58480,69840); CA=one(48480,(52480,54480),85920,99320)
whole('loan-officer',PO,'finapay:in-po','officer scale of the public banks, one step a year (48,480; 52,480 to 54,480; 58,480; 69,840)')
whole('anti-money-laundering-analyst',PO,'finapay:in-po antiana:in-est','officer scale of the public banks, one step a year (48,480; 52,480 to 54,480; 58,480; 69,840)')
whole('trader',one(48480,(52480,54480),67160,85920),'finapay:in-po finaprg:in-sbi trader:in-est','officer of a public bank in scale I, II after five and III after ten years (trader:in-est)')
for s in ('credit-analyst','risk-manager','esg-analyst','credit-rating-analyst'):
    whole(s,CA,'finapay:in-po finaprg:in-sbi credana:in-calc','officer of the public banks, then the grade of the specialists, scale III (credana:in-calc: 48,480; 52,480 to 54,480; 85,920; 99,320)')
whole('relationship-manager',one(48480,(52480,54480),58480,(85920,91280)),'finapay:in-po finabr:in-iobcr finaprg:in-sbi','officer scale of the public banks (48,480; 52,480 to 54,480; 58,480), then scale III (85,920 to 91,280)')
whole('financial-crime-analyst',one(48480,(52480,64820),85920,99320),'finapay:in-po finabr:in-ubfraud finabr:in-ubana finabr:in-ubscale','the scales that public banks print for such posts (48,480; 52,480 to 64,820; 85,920; 99,320)')
whole('branch-manager',one(64820,(69840,72520),77880,91280),'finaprg:in-sbi branman:in-est','scale II of the public banks, one step a year (branman:in-est)')
whole('trade-finance-specialist',one(48480,(52480,64820),69840,83240),'finaprg:in-tfo finaprg:in-sbi tradspe:in-est','the scales of the trade finance officers (48,480; 52,480 to 64,820; 69,840; 83,240)')
addrow('bank-teller','banktel:in-whole','Estimate, India: the clerks\' scale (finapay:in-csa) from 26,730 at the start, one step a year: 29,720 and 31,370 after two and three years, 35,020 after five, 43,360 after ten, each times 1.72 (banktel:in-tot)','46000; 51120--53960; 60230; 74580','INR a month','BT-IN-SBIJA')
M='basic pay of the public scale times 1.72 for the allowances, the ratio that State Bank of India states for its clerks'
put('bank-teller','in',[(46000,46000,'month',12,2024,'S','base','banktel:in-tot','')]+[(a,b,'month',12,2026,'E','base','finapay:in-csa banktel:in-tot banktel:in-whole',M) for a,b in ((51120,53960),(60230,60230),(74580,74580))],'Clerks of the public banks, pay with allowances: State Bank of India at the start, then the common scale.')
addrow('central-banker','centban:in-whole','Estimate, India, Reserve Bank, grade B: basic pay after two, three, five and nine years (centban:in-scale) times 1.975, the whole pay over the basic pay at the start (154,936 / 78,450), without housing','170940--178940; 194930; 226930','INR a month','FP-IN-RBI')
put('central-banker','in',[(154936,154936,'month',12,2026,'S','base','finapay:in-rbi','')]+[(a,b,'month',12,2026,'E','base','finapay:in-rbi centban:in-scale centban:in-whole','basic pay of the scale times 1.975 for the allowances, the ratio that the bank states for the start') for a,b in ((170940,178940),(194930,194930),(226930,226930))],'Reserve Bank, grade B: whole pay with allowances and without housing at the start, then along the yearly rises.')
# India: customer posts for the wealthy and for institutions
for s,five,ten,txt in (('private-banker',1612976,2840000,'junior managers of the largest private bank after five years, the point midway between junior and middle managers, rounded, after ten'),('institutional-salesperson',1612976,2840000,'junior managers of the largest private bank after five years, the point midway between junior and middle managers, rounded, after ten'),('financial-planner',None,1612976,'after ten years the junior managers of the largest private bank')):
    k=pfx(s); addsrc(s,'BT-IN-SBIJA','State Bank of India, Junior Associates 2024 (Ladakh), detailed advertisement, 7 December 2024 (shared key)','https://sbi.co.in/documents/77530/0/07122024-JA+2024-Ladakh-Detailed+Advt.pdf/29ec9d4e-606b-59f9-b36d-56f32853005b')
    f5=five or 1207030
    addrow(s,f'{k}:in-est-b',f'Estimate, India: officer scale of the public banks (finapay:in-po) times 1.72 for the allowances (banktel:in-tot) at the start and after two to three years{"" if five else ", and after five"}; {txt} (medians of finaprg:in-hdfc: junior 1,582,952 and 1,643,000, mean 1,612,976; middle 4,023,640 and 4,119,134)',f'1000630; 1083190--1124470; {f5 if five else 1207030}; {ten}','INR a year','BT-IN-SBIJA')
    fx=lambda x: x
    mm='pay of an officer of the public banks with allowances'; hm='median pay of managers at the largest private bank, assumed for this post'
    put(s,'in',[(1000630,1000630,'year','',2026,'E','base',f'finapay:in-po banktel:in-tot {k}:in-est-b',mm),(1083190,1124470,'year','',2026,'E','base',f'finapay:in-po banktel:in-tot {k}:in-est-b',mm),(fx(f5),fx(f5),'year','',2026,'E','base',f'finaprg:in-hdfc {k}:in-est-b' if five else f'finapay:in-po banktel:in-tot {k}:in-est-b',hm if five else mm),(fx(ten),fx(ten),'year','',2026,'E','base',f'finaprg:in-hdfc {k}:in-est-b',hm)],'Officer scale of the public banks with allowances, then the median pay of managers at the largest private bank.')
# India: analysts
for s in ('equity-research-analyst','investment-analyst','fixed-income-analyst','investor-relations-manager','portfolio-manager'):
    k=pfx(s); own=s in ('investment-analyst','fixed-income-analyst'); ten=3000000 if s=='portfolio-manager' else 2550000
    addsrc(s,'FI-IN-NPS4','NPS Trust','see study-9a-invest')
    addrow(s,f'{k}:in-est-b','Estimate, India: analysts of the pension trust, 100,000 a month and 150,000 with at least three years (finainv:in-ana); after five years its consultant for alternative funds, 175,000 a month (finainv:in-aif); after ten '+('the highest fixed pay of an investment specialist with six years at a public bank (finaprg:in-wmpay)' if ten==3000000 else 'the point midway between that and the highest fixed pay of an investment specialist with six years at a public bank (3,000,000, finaprg:in-wmpay)'),f'1200000; 1800000; 2100000; {ten}','INR a year','FI-IN-NPS4')
    m='pay of analysts at the public pension trust'+('' if own else ', assumed for this post')
    K='S' if own else 'E'
    put(s,'in',[(100000,100000,'month',12,2026,K,'base','finainv:in-ana'+('' if own else f' {k}:in-est-b'),'' if own else m),(150000,150000,'month',12,2026,K,'base','finainv:in-ana'+('' if own else f' {k}:in-est-b'),'' if own else m),(175000,175000,'month',12,2026,'E','base',f'finainv:in-aif {k}:in-est-b','pay of a consultant for funds at the same trust'),(ten,ten,'year','',2026,'E','base',f'finaprg:in-wmpay {k}:in-est-b','from the highest fixed pay of an investment specialist at a public bank')],'Analysts on contract at the public pension trust; at ten years an investment specialist of a public bank.')
for s in ('investment-banker','mergers-and-acquisitions-analyst'):
    k=pfx(s); addsrc(s,'FI-IN-NPS4','NPS Trust','see study-9a-invest')
    addrow(s,f'{k}:in-est-b','Estimate, India: analysts of the pension trust at the start and after two to three years (finainv:in-ana); then the medians of the largest private bank (finaprg:in-hdfc): midway between junior and middle managers after five years, middle managers after ten','1200000; 1800000; 2840000; 4023640--4119134','INR a year','FI-IN-NPS4')
    put(s,'in',[(100000,100000,'month',12,2026,'E','base',f'finainv:in-ana {k}:in-est-b','pay of investment analysts at the public pension trust'),(150000,150000,'month',12,2026,'E','base',f'finainv:in-ana {k}:in-est-b','pay of investment analysts at the public pension trust'),(2840000,2840000,'year','',2026,'E','base',f'finaprg:in-hdfc {k}:in-est-b','between the medians of junior and middle managers at the largest private bank'),(4023640,4119134,'year','',2026,'E','base',f'finaprg:in-hdfc {k}:in-est-b','median pay of middle managers at the largest private bank')],'Investment analysts of a public trust, then managers of the largest private bank; no open figure for this work alone.')

# ---------- Indonesia
def idr(s,vals,led,method,note):
    put(s,'id',[(a,b,'month',12,2026,'E','base',led,method) for a,b in vals],note)
RO=one(6000000,(6600000,6900000),7500000,9000000);PB=one(7000000,(7600000,7900000),8500000,10000000);RM=one(9000000,(10400000,11100000),12500000,16000000);CP=one(9000000,(10200000,10800000),12000000,15000000);CR=one(10000000,12000000,14000000,18000000)
idr('mortgage-adviser',RO,'finagui:id-ro loanoff:id-gui','range that a survey gives for relationship officers at a private bank','Relationship officers at a private bank, a survey of bank pay, range without years.')
idr('financial-planner',PB,'finagui:id-pb persban:id-gui','range that a survey gives for personal bankers','Personal bankers at the largest private bank, a survey of bank pay, range without years.')
idr('private-banker',RM,'finagui:id-rm relaman:id-gui','range that a survey gives for relationship managers at two state banks','Relationship managers at two state banks, a survey of bank pay, range without years.')
idr('institutional-salesperson',RM,'finagui:id-rm relaman:id-gui','range that a survey gives for relationship managers at two state banks','Relationship managers at two state banks, a survey of bank pay, range without years.')
idr('trade-finance-specialist',CP,'finagui:id-cap credana:id-gui','range that a survey gives for credit analysts at a private bank','Credit analysts at a private bank, a survey of bank pay, range without years.')
idr('central-banker',CR,'finagui:id-ca riskman:id-est','range that a survey gives for credit and risk analysts at a state bank','Credit and risk analysts at a state bank, a survey of bank pay; nothing from the central bank was found.')
R27=rows('mergers-and-acquisitions-analyst','id'); put('investment-banker','id',[tup(r) for r in R27],R27[0]['note'])
R19=rows('investment-analyst','id'); put('equity-research-analyst','id',[tup(r) for r in R19],R19[0]['note'])
r=rows('portfolio-manager','id'); put('portfolio-manager','id',[tup(R19[0])]+[tup(x) for x in r[1:]])
r=rows('fixed-income-analyst','id'); put('fixed-income-analyst','id',[tup(R19[0]),tup(R19[1])]+[tup(x) for x in r[2:]])
KI=one(8000000,(8000000,10000000),9360000,10710000)
for s in ('stockbroker','trader','sales-trader'):
    addsrc(s,'SB-ID-KISI','Korea Investment and Sekuritas Indonesia, senior associate, settlement (shared key)','see stockbroker') if s!='stockbroker' else None
    idr(s,KI,'stockb:id-kisi stockb:id-est','one post at a brokerage firm for people with one to three years, its lowest pay at the start, then the growth of graduates\' pay','One post at a brokerage firm in Jakarta, then the growth of graduates\' pay.')

# ---------- France
# open bands of the Paris guide: the existing cells stay (user's decision on the guides), the boxes explain them
FRI=(50000,50000,58200,71500)
for s in ('institutional-salesperson','trader','stockbroker','sales-trader','fixed-income-analyst','mergers-and-acquisitions-analyst'):
    k=pfx(s); addsrc(s,'INSEE-BTS2023','INSEE, Base Tous salariés 2023 (approved data, shared key)','https://www.insee.fr/fr/statistiques/8730395')
    addrow(s,f'{k}:fr-376est','Estimate, France: managers of the financial markets (finapay:fr-376a; the group names this work, instsal:fr-376a): the median is 50,000 or more in every age band from 23 on, an open band; its foot stands at the start and after two to three years, then it rises like the minimum pay of the agreement (stockb:fr-min: III.B over III.A 42,900 / 36,852 = 1.164; III.C over III.A 52,668 / 36,852 = 1.429)','50000; 50000; 58200; 71500','EUR a year','INSEE-BTS2023')
    put(s,'fr',[(x,x,'year','',2023,'E','total',f'finapay:fr-376a instsal:fr-376a stockb:fr-min {k}:fr-376est','foot of the open band of the national statistics, raised by the steps of the agreement') for x in FRI],'Managers of the financial markets in the national statistics by age, an open band of 50,000 or more; the true median is higher.')

# ---------- Spain, Portugal, Netherlands, Brazil, UK, single careers
k='relaman'; addrow('relationship-manager','relaman:es-est-b','Estimate, Spain, after ten years: level 7 of the agreement of the banks (finapay:es-lev), assumed','33487.09--35872.27','EUR a year','FP-ES-TAB')
addsrc('relationship-manager','FP-ES-TAB','Tables of the agreement of the banks, 2026 (shared key)','see study-9a-bank-pay')
r=rows('relationship-manager','es'); put('relationship-manager','es',[tup(x) for x in r[:3]]+[('33487.09','35872.27','year','',2026,'E','base','finapay:es-lev relaman:es-est-b','level 7 of the agreement assumed')])
def pt(s,v,ids,txt):
    k=pfx(s); addsrc(s,'FG-PT-AD','Adecco, Guia Salarial 2026, Portugal, pp. 7--8, Banking and Financial Services (shared key)','https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf')
    addrow(s,f'{k}:pt-est-b','Estimate, Portugal, Lisbon, a recruiter\'s guide without years: '+txt,'; '.join(map(str,v)),'EUR a year','FG-PT-AD')
    put(s,'pt',[(x,x,'year','',2026,'E','base',f'{ids} {k}:pt-est-b','ranges of a guide without years, placed on the years') for x in v],'Ranges of a recruiter\'s guide for Lisbon, without years of experience.')
c='lowest value of the credit analyst, a quarter of the way up its range after two to three years, the middle after five; after ten the middle of the senior credit analyst'
pt('credit-analyst',(25000,28750,32500,47500),'finagui:pt-cred finagui:pt-scred',c); pt('credit-rating-analyst',(25000,28750,32500,47500),'finagui:pt-cred finagui:pt-scred',c)
pt('risk-manager',(24000,30500,40000,60000),'finagui:pt-riska finagui:pt-risk','lowest value and lower quarter of the risk analyst; lowest value and middle of the risk manager')
pt('esg-analyst',(24000,30500,37000,50000),'finagui:pt-riska','lowest value, lower quarter, middle and highest value of the risk analyst')
pt('stockbroker',(28000,34750,41500,55000),'finagui:pt-adv','lowest value, lower quarter, middle and highest value of the financial adviser')
pt('sales-trader',(25000,29250,33500,42000),'finagui:pt-dcm','lowest value, lower quarter, middle and highest value of debt capital markets')
pt('fixed-income-analyst',(25000,33500,42000,55000),'finagui:pt-mia finagui:pt-smia','lowest value, middle and highest value of the market information analyst; middle of the senior one')
for s in ('investment-banker','mergers-and-acquisitions-analyst'):
    k=pfx(s); addrow(s,f'{k}:pt-est-b','Estimate, Portugal, corporate finance in Lisbon, a guide by rank without years: consultant at the start (finagui:pt-cf), senior consultant after two to three years (finagui:pt-scf), lowest value and middle of the manager after five and ten (finagui:pt-mcf)','25000--35000; 35000--50000; 55000; 72500','EUR a year','FG-PT-AD')
    put(s,'pt',[(a,b,'year','',2026,'E','base',f'{i} {k}:pt-est-b','ranks of the guide placed on the years by this book') for a,b,i in ((25000,35000,'finagui:pt-cf'),(35000,50000,'finagui:pt-scf'),(55000,55000,'finagui:pt-mcf'),(72500,72500,'finagui:pt-mcf'))],'Corporate finance in Lisbon, a recruiter\'s guide by rank: consultant, senior consultant, manager.')
s='mergers-and-acquisitions-analyst'
for cc in ('nl','br'):
    q=rows(s,cc); put('investment-banker',cc,[tup(x) for x in q],q[0]['note'])
s='relationship-manager'; addrow(s,'relaman:nl-est-b','Estimate, Netherlands, from finanl:hb-zak (4,247.29 to 7,407.30 a month for 40 hours, some years of experience asked): its lowest value after five years, its middle after ten, times 12','50967.48; 69927.60','EUR a year','FN-HB-ZAK')
r=rows(s,'nl'); put(s,'nl',[tup(x) for x in r[:2]]+[(x,x,'year','',2026,'E','base','finanl:hb-zak relaman:nl-est-b','lowest value and middle of the range of one bank') for x in (50967.48,'69927.60')])
s='private-banker'; addsrc(s,'FN-HB-VERM','Handelsbanken, Relatiemanager Vermogen, Amsterdam (shared key)','see study-9a-dutch-vacancies'); addrow(s,'privban:nl-est-b','Estimate, Netherlands: lowest value of a relationship manager for wealth at one bank after five years (finanl:hb-verm, 4,353.47 a month times 12), lowest value of a senior private banker at another after ten (finanl:rabo-pb, 5,994 times 12)','52241.64; 71928','EUR a year','FN-HB-VERM')
r=rows(s,'nl'); put(s,'nl',[tup(x) for x in r[:2]]+[(52241.64,52241.64,'year','',2026,'E','base','finanl:hb-verm privban:nl-est-b','lowest pay of the posts of two banks'),(71928,71928,'year','',2026,'E','base','finanl:rabo-pb privban:nl-est-b','lowest pay of the posts of two banks')])
s='central-banker'; addrow(s,'centban:nl-est-b','Estimate, Netherlands, after ten years: upper half of the range of the supervisor (finanl:dnb-sup, 5,000 to 8,300)','6650--8300','EUR a month','FN-DNB-SUP')
r=rows(s,'nl'); put(s,'nl',[tup(x) for x in r[:3]]+[(6650,8300,'month',12,2026,'E','base','finanl:dnb-sup centban:nl-est-b','upper half of the range of the post')])
s='investor-relations-manager'; addsrc(s,'CX-NL-BNG','','see'); addrow(s,'inveman:nl-est-b','Estimate, Netherlands, at the start: lowest pay that one bank prints for its analysts (credanal:nl-bng)','3432','EUR a month','CX-NL-BNG')
r=rows(s,'nl'); put(s,'nl',[tup(r[0],high=3432,ledger='credanal:nl-bng inveman:nl-est-b',method='lowest pay of a junior analyst at a bank for public bodies')]+[tup(x) for x in r[1:]])
s='real-estate-investment-analyst'; addrow(s,'realana:nl-est-b','Estimate, Netherlands, after five years: the middle between the investment scale after two to three years (4,670) and the highest pay of the bank\'s post for five to ten years (6,926, realana:nl-rab)','5798','EUR a month','RE-NL-RAB')
r=rows(s,'nl'); put(s,'nl',[tup(x) for x in r[:2]]+[(5798,5798,'month',12,2026,'E','base','realana:nl-rab realana:nl-est-b','midway between the point before and the highest pay of a post for five to ten years'),tup(r[3])])
s='risk-manager'; addrow(s,'riskman:br-est-b','Estimate, Brazil, after ten years: the highest quarter of new contracts of risk analysts (finabr:riscos) begins','8000','BRL a month','BR-RISCOS')
r=rows(s,'br'); put(s,'br',[tup(x) for x in r[:3]]+[(8000,8000,'month',13,2026,'E','base','finabr:riscos riskman:br-est-b','the highest quarter of new contracts of risk analysts begins')])
s='risk-manager'; addsrc(s,'FG-UK-RSK','Prospects, job profile risk manager (shared key)','see study-9a-guides'); addrow(s,'riskman:uk-est-b','Estimate, United Kingdom, national ranges of a graduate careers service without years (finagui:uk-rsk): risk analysts at the start, risk managers after two to three years, experienced managers after five, senior managers after ten','28000--33000; 35000--45000; 50000--75000; 75000--100000','GBP a year','FG-UK-RSK')
put(s,'uk',[(a,b,'year','',2026,'G' if i==0 else 'E','base','finagui:uk-rsk'+('' if i==0 else ' riskman:uk-est-b'),'' if i==0 else 'ranks of the careers service placed on the years') for i,(a,b) in enumerate(((28000,33000),(35000,45000),(50000,75000),(75000,100000)))],'Graduate careers service, national ranges by rank: risk analyst, manager, experienced manager, senior manager.')
for s in ('investment-banker','mergers-and-acquisitions-analyst'):
    k=pfx(s); addrow(s,f'{k}:uk-est-b','Estimate, United Kingdom, from finagui:uk-cib: the starting band kept until the third year is complete; after ten years the highest base pay named for three to five years, because the next value, 150,000 or more, is that of senior bankers and directors','40000--70000; 120000','GBP a year','FG-UK-CIB')
    put(s,'uk',[(40000,70000,'year','',2026,'G','base','finagui:uk-cib',''),(40000,70000,'year','',2026,'E','base',f'finagui:uk-cib {k}:uk-est-b','the starting band kept'),(70000,120000,'year','',2026,'G','base','finagui:uk-cib',''),(120000,120000,'year','',2026,'E','base',f'finagui:uk-cib {k}:uk-est-b','top of the band for three to five years')],'Graduate careers service, base pay: typical start, then three to five years.')
s='private-equity-associate'; addrow(s,'privass:uk-est-b','Estimate, United Kingdom, after ten years: the highest base pay named for bankers with three to five years (finagui:uk-cib)','120000','GBP a year','FG-UK-CIB')
r=rows(s,'uk'); put(s,'uk',[tup(x) for x in r[:3]]+[(120000,120000,'year','',2026,'E','base','finagui:uk-cib privass:uk-est-b','top of the band of investment bankers')])
s='private-banker'; r=rows(s,'uk'); addrow(s,'privban:uk-est-b','Estimate, United Kingdom, after ten years: pay of senior financial advisers in a graduate careers service (finagui:uk-adv)','55000--100000','GBP a year','FG-UK-ADV'); addsrc(s,'FG-UK-ADV','Prospects, job profile financial adviser (shared key)','see study-9a-guides')
put(s,'uk',[tup(x) for x in r[:3]]+[(55000,100000,'year','',2026,'E','base','finagui:uk-adv privban:uk-est-b','range of senior financial advisers')])
s='real-estate-investment-analyst'; addrow(s,'realana:uk-est-b','Estimate, United Kingdom, after ten years: the highest pay named for analysts with experience (finagui:uk-inv); the open value above it, more than 110,000, is for the senior level','100000','GBP a year','FG-UK-INV')
r=rows(s,'uk'); put(s,'uk',[tup(r[0],low=28000)]+[tup(x) for x in r[1:3]]+[(100000,100000,'year','',2026,'E','base','finagui:uk-inv realana:uk-est-b','top of the band for analysts with experience')])
s='investor-relations-manager'; addrow(s,'inveman:uk-est-b','Estimate, United Kingdom, London, after ten years: managers with three to five years in the post (finapay:uk-mmbank)','90000--120000','GBP a year','FP-UK-MMB')
r=rows(s,'uk'); put(s,'uk',[tup(r[0]),tup(r[1]),(65000,90000,'year','',2026,'G','base','finapay:uk-mmbank',''),(90000,120000,'year','',2026,'E','base','finapay:uk-mmbank inveman:uk-est-b','pay of a manager with three to five years in the post')],'Investor relations in London, a recruiter\'s guide: officers with 0--3 and more than 5 years, then managers.')
# ---------- Saudi Arabia: customer posts on the row of customer staff, not on that of control staff
import statistics,glob as _g
s='relationship-manager'; put(s,'sa',[tup(r) for r in rows('loan-officer','sa')],rows('loan-officer','sa')[0]['note'])
def ppp(s): return {(r['cc'],r['point']):float(r['ppp']) for r in csv.DictReader(open(f'figdata/out/{s}_ppp.csv')) if r['ppp']}
B=ppp('personal-banker'); base=dict(zip(PTS,((5867,5867),(6457,6752),(7342,7342),(8817,8817))))
for s in ('private-banker','branch-manager'):
    P=ppp(s); q={x:round(statistics.median(P[c,x]/B[c,x] for c in 'fr nl es pt br in id us uk'.split()),2) for x in PTS}
    v=[tuple(int(round(a*q[x],-1)) for a in base[x]) for x in PTS]; k=pfx(s)
    addrow(s,f'{k}:sa-est-b',f'Estimate, Saudi Arabia: the row of customer staff of one bank (finapay:sa-grad, personal banker) times the median, over the other nine countries of this book, of the pay of this job over that of a personal banker at the same point (compared at purchasing power): '+'; '.join(f'{q[x]:.2f}' for x in PTS),'; '.join(f'{a}--{b}' if a!=b else str(a) for a,b in v),'SAR a month','FP-SA-RAJ')
    put(s,'sa',[(a,b,'month',12,2025,'E','total',f'finapay:sa-grad {k}:sa-est-b','pay of customer staff at one bank times the usual distance between the two jobs in the other nine countries') for a,b in v],'Customer staff of one bank, raised by the usual distance between this job and a personal banker in the other nine countries.')
# ---------- basis: which sources contain bonus
import glob
for s in USG.keys()|{'central-banker'}:
    p=f'data/pay/{s}.csv'; R=list(csv.DictReader(open(p,encoding='utf8')))
    for r in R:
        L=r['ledger']
        if r['cc']=='sa' and re.search(r'sa-(ctrl|risk|grad)|sa-raj|banktel:sa-est',L) and 'sa-tad' not in L: r['basis']='total'
        if r['cc']=='sa' and 'sa-tad finapay:sa-ctrl' in L:
            r['ledger']='finapay:sa-tad' if r['point']=='0' else 'finapay:sa-ctrl'; r['basis']='base' if r['point']=='0' else 'total'
        if r['cc']=='uk' and r['kind']=='E' and re.search(r'finapay:uk-(2422|3531|3534)|branman:uk-ashe|banktel:uk-ashe|persban:uk-est|uk-1131',L): r['basis']='total'
        if r['cc']=='es' and 'finamkt:es-26' in L: r['basis']='total'
        if r['cc']=='fr' and r['kind']=='O': r['basis']='total'
    with open(p,'w',encoding='utf8',newline='') as h:
        w=csv.DictWriter(h,FIELDS,lineterminator='\n'); w.writeheader(); w.writerows(R)
