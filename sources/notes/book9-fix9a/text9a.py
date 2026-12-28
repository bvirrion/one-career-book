"""Fixer 9A: text edits, exact, once. Prints what no longer matches (already done)."""
import re,sys,importlib.util
sys.argv=['x']
D='2026-12-24'
def P(s): return f'parts/book9/careers/{s}.tex'
def rd(p): return open(p,encoding='utf8').read()
def wr(p,t): open(p,'w',encoding='utf8').write(t)
def para(s,start,new=None):
    p=P(s); L=rd(p).split('\n'); k=[i for i,l in enumerate(L) if l.startswith(start)]
    if len(k)!=1: print('NOT',s,start[:50],len(k)); return
    i=k[0]
    j=i
    while '% ledger:' not in L[j] and L[j+1].strip() and not L[j+1].startswith('\\'): j+=1
    if new is None:
        del L[i:j+1]
        if i<len(L) and not L[i].strip() and not L[i-1].strip(): del L[i]
    else: L[i:j+1]=[new]
    wr(p,'\n'.join(L))
def rep(s,a,b):
    p=P(s); t=rd(p)
    if t.count(a)!=1: print('NOT',s,a[:60],t.count(a)); return
    wr(p,t.replace(a,b))
def addsrc(s,key,title,url):
    p=f'sources/ledger/{s}.md'; t=rd(p)
    if re.search(r'^\| '+re.escape(key)+r' \|',t,re.M): return
    L=t.split('\n'); i=[k for k,l in enumerate(L) if l.startswith('|')]; j=next(k for k in i if L[k].startswith('| id |')); last=max(k for k in i if k<j)
    L.insert(last+1,f'| {key} | {title} | {url} |'); wr(p,'\n'.join(L))
def addrow(s,rid,claim,val,unit,key):
    p=f'sources/ledger/{s}.md'; t=rd(p)
    if f'| {rid} |' in t: return
    wr(p,t.rstrip('\n')+f'\n| {rid} | {claim} | {val} | {unit} | {key} | {D} |\n')

# 1 bank teller
rep('bank-teller','The week is regular for 92\\,\\%, and seven in ten work 40 hours.','Seven in ten work 40 hours a week.')
para('bank-teller','In the other direction, moves out of reception into advice stay few.')
# 3 loan officer
rep('loan-officer',' The ratio of debt to income is calculated in the same way everywhere.','')
para('loan-officer','\\paragraph{Everything included.}',r'\paragraph{Everything included.} State Bank of India puts the whole package of a new officer in Mumbai at about \inr{2197000} a year. The table counts less, the basic pay of \inr{48480} a month and the usual allowances, because most public banks print only the basic pay. % ledger: finaprg:in-sbipo, loanoff:in-whole')
# 4 mortgage adviser
rep('mortgage-adviser','It may ask for up to six months of interest, and it may turn down','It may ask for up to six months of interest but never for more than 3\\,\\% of what is still owed, and it may turn down')
rep('mortgage-adviser','% ledger: mortadv:fr-bdf\n','% ledger: mortadv:fr-bdf, mortadv:fr-ira\n')
addrow('mortgage-adviser','mortadv:fr-ira','France, early repayment of a mortgage loan: the charge may not exceed six months of interest on the sum repaid, nor 3 % of the capital still owed before the repayment','6; 3','months; %','MA-FR-BDF')
rep('mortgage-adviser',' Beginners work under supervision until they are judged competent.','')
rep('mortgage-adviser','Compulsory exam or course in the Netherlands, the UK, Spain, Portugal and, outside banks, the US.}% ledger: finalic:nl-wftm, finalic:uk-mort, finalic:es-lci, finalic:pt-hip, finalic:us-nmls','Exam or course in the Netherlands, the UK, Spain, Portugal and Saudi Arabia, for brokers in France and, outside banks, in the US.}% ledger: finalic:nl-wftm, finalic:uk-mort, finalic:es-lci, finalic:pt-hip, finalic:sa-cape, finalic:fr-iobsp, finalic:us-nmls')
# 5 credit analyst
rep('credit-analyst',' The loss of a major contract, shrinking margins or a large rise in debts are warnings that a loan is getting worse, and such a borrower is watched more often. % ledger: credana:in-post, finacre:eu-early',' A change in one trade can touch many files at once. % ledger: credana:in-post')
rep('credit-analyst',' The post asks for wide experience in credit risk or audit and pays \\eur{5946} to \\eur{7928} a month. % ledger: credana:nl-insp, finanl:asn-cri',' The post asks for wide experience in credit risk or audit. % ledger: credana:nl-insp')
# 6 relationship manager
rep('relationship-manager',' In the US group 38\\,\\% call the work extremely competitive. % ledger: finabr:in-psbj, finaprg:in-sbicaj, relaman:us-work',' % ledger: finabr:in-psbj, finaprg:in-sbicaj')
rep('relationship-manager','\\paragraph{Team.} More than half of the US group set their tasks with a lot of freedom. The files are','\\paragraph{Team.} The files are')
rep('relationship-manager','% ledger: relaman:fr-team, relaman:us-work','% ledger: relaman:fr-team')
rep('relationship-manager','\\paragraph{Conflicts and pressure.} 45\\,\\% of the US group have a conflict each week, and time presses the same share every day. An overdrawn','\\paragraph{Conflicts.} The US figures above are those of all loan officers, as in \\cref{ch:loan-officer}. An overdrawn')
# 7
rep('private-banker','the same work for private customers of every income.','looks after the accounts, savings and loans of ordinary customers.')
# 9
para('financial-crime-analyst','\\paragraph{Desk and hours.}',r'\paragraph{At the desk.} More than half of the US group sit almost all the time, 46\,\% are on the telephone every day and 92\,\% write e-mails every day. The contract at the Dutch bank is for 36 hours. % ledger: finacrim:us-work, finacrim:nl-fraudw')
para('financial-crime-analyst','\\paragraph{Directors.}')
# 10
rep('branch-manager',' The French sheet expected decisions on credit to become more limited in the branches, with more work on compliance and new technology instead. % ledger: branman:fr-now, branman:fr-credit',' % ledger: branman:fr-credit')
rep('branch-manager','Their mean age was 45.8 years, and they had been with their bank for 19 years on average.\n','')
# 11
para('trade-finance-specialist','\\paragraph{Choice of the method.}')
rep('trade-finance-specialist',' The Indian centres count the transactions of each person and measure the time taken. % ledger: tradspe:us-steps, tradspe:us-err, tradspe:in-maker',' % ledger: tradspe:us-steps, tradspe:us-err')
# 13
rep('central-banker','The council of the euro area takes its decision every six weeks','The Governing Council of the European Central Bank takes its decision every six weeks')
rep('central-banker','drafts measures and takes part in the yearly assessment with marks.','and drafts measures.')
rep('central-banker','In the Netherlands a supervisor belongs to one team for one large bank and gives it marks once a year.','In the Netherlands a supervisor belongs to one team for one large bank.')
para('central-banker','\\paragraph{Travel.}')
# 14
para('investment-banker','\\paragraph{Bonus.}',r'\paragraph{Bonus.} In banks of the European Union the bonus of staff who take risks may not be higher than the fixed pay, or twice the fixed pay if the shareholders agree. Independent firms of advisers have no such limit. % ledger: inveban:eu-cap, inveban:fr-rule')
addsrc('investment-banker','IB-EU-CRD','European Union, Directive 2013/36/EU, Article 94(1)(g)','https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32013L0036')
addrow('investment-banker','inveban:eu-cap','European Union, banks, staff whose work affects the risk of the bank: the variable part may not exceed 100 % of the fixed part; states may let the shareholders approve up to 200 %','100; 200','% of fixed pay','IB-EU-CRD')
rep('investment-banker','\\paragraph{Independent advisers.} Independent firms advise on the same transactions as the banks. The European limits on pay do not bind them.','\\paragraph{Independent advisers.} Independent firms advise on the same transactions as the banks, without lending money to the client.')
rep('investment-banker',' In the US 44\\,\\% of sales agents in finance work more than 40 hours in a typical week. % ledger: inveban:fr-tasks, inveban:us-hours',' % ledger: inveban:fr-tasks')
rep('investment-banker','\\paragraph{Hours and pressure.} Of US sales agents in finance 44\\,\\% work more than 40 hours in a typical week. Two in three feel','\\paragraph{Pressure.} Two in three US sales agents in finance feel')
rep('investment-banker',' Of the 4,460 people in this group, 390 were hired in 2025.','')
para('investment-banker','\\paragraph{United States.} Half of the sales agents',r'\paragraph{United States.} The statistics count some investment bankers with the sales agents for securities. Half of that group earn more than \usd{78660}, and the highest tenth more than \usd{212880}, over four times as much as the lowest. % ledger: finamkt:us-sec')
rep('investment-banker','\\paragraph{Netherlands.} Bank staff in scale 10','\\paragraph{Netherlands.} In the agreement of the banks scale 10')
rep('investment-banker','start at about \\eur{47800}','starts at about \\eur{47800}')
# 15
rep('equity-research-analyst',' Visits to the companies are part of the work.','')
rep('equity-research-analyst',' Studies of an industry and visits are planned between these dates. % ledger: equiana:in-serv, equiana:us-tasks',' % ledger: equiana:in-serv')
rep('equity-research-analyst','\\paragraph{United Kingdom.} The careers service gives','\\paragraph{United Kingdom.} The National Careers Service gives')
# 16
rep('institutional-salesperson',' It expected pay in this trade to be reviewed. % ledger: finamkt:fr-op-pay, finamkt:fr-op-cert',' % ledger: finamkt:fr-op-pay')
rep('institutional-salesperson','\\paragraph{The variable part.} Fixed pay is completed by a variable part, which the chart leaves out. No','\\paragraph{The variable part.} Fixed pay is completed by a variable part. No')
rep('institutional-salesperson','and the highest grade has \\eur{52668}. % ledger: stockb:fr-min, stockb:fr-class','and the highest grade has \\eur{52668}. The statistics by age show that half of the managers in this field earn more than \\eur{50000} from age 23 on. % ledger: stockb:fr-min, stockb:fr-class, finapay:fr-376a, instsal:fr-376a')
para('institutional-salesperson','\\paragraph{Hours.}')
para('institutional-salesperson','\\paragraph{9.00.}',r'\paragraph{9.00.} An insurer has money to invest for many years. The salesperson calls, presents three bonds of different terms and explains what the economists of the bank think of each. % ledger: finamkt:fr-op, finamkt:fr-op-work, finamkt:us-sec-work')
# 17
para('trader','\\paragraph{Purposes of the clients.}',r'\paragraph{The clients.} They are large firms, public bodies and institutions. Why they trade is told in \cref{ch:institutional-salesperson}; the trader sees the order and has to carry the risk until it is covered. % ledger: finamkt:fr-op')
para('trader','\\paragraph{France.} The agreement',r'\paragraph{France.} The minimum rates of the agreement and an older handbook of the banks are given in \cref{ch:institutional-salesperson}. In the statistics half of all managers of the financial markets, traders among them, earn more than \eur{50000} from age 23 on. % ledger: finapay:fr-376a, instsal:fr-376a')
rep('trader','another tenth less than \\usd{48040}. % ledger: finamkt:us-sec','another tenth less than \\usd{48040}. One trading firm in New York offered graduates \\usd{80000} to \\usd{100000} of base pay for 2027. % ledger: finamkt:us-sec, trader:us-dva')
rep('trader','receive \\sar{337000} a year on average.','receive \\sar{337000} a year on average, bonus included.')
# 18
# 19
rep('investment-analyst','\\paragraph{India.} The trust of the pension system accepts','\\paragraph{India, the pension trust.} It accepts')
rep('investment-analyst','\\paragraph{India.} A public bank looked for','\\paragraph{India, a public bank.} State Bank of India looked for')
rep('investment-analyst','\\paragraph{United Kingdom.} The careers service gives \\gbp{32000}','\\paragraph{United Kingdom.} Prospects, the careers service for graduates, gives \\gbp{32000}')
# 20
rep('private-equity-associate','works for one buyer in an industry.','prepares purchases for a company or a bank.')
rep('private-equity-associate','\\paragraph{Public investors.} At the British Business Bank staff have 30 days of leave besides public holidays and a pension contribution of up to 15\\,\\%. One team there supports more than a hundred investments in three years.% ledger: finainv:uk-bbc, finainv:uk-bbe','\\paragraph{Many files.} One team of the British Business Bank supports more than a hundred investments in three years.% ledger: finainv:uk-bbe')
# 21
para('venture-capitalist','\\paragraph{Netherlands.} Invest-NL pays',r'\paragraph{Netherlands.} The table uses the range of the public investor Invest-NL, which \cref{ch:private-equity-associate} gives in detail.% ledger: finainv:nl-inl')
para('venture-capitalist','\\paragraph{Several firms at once.}')
rep('venture-capitalist',' Two weeks a year may be worked from elsewhere. The post is for a fixed time.',' The post is for a fixed time.')
para('venture-capitalist','\\paragraph{A share in the profit.}',r'\paragraph{A share in the profit.} The managers of a fund keep a part of the gain when shares are sold. \Cref{ch:private-equity-associate} explains how it is counted.% ledger: finainv:us-fee')
rep('venture-capitalist',' Most of the firms that are chosen fail later, so losses belong to the job.% ledger: finainv:uk-bbf, finainv:uk-vcloss',' A refusal is the usual answer.% ledger: finainv:uk-bbf')
para('venture-capitalist','\\paragraph{France.} The bank group CIC')
# 22
rep('risk-manager','\\gbp{50000} to \\gbp{75000} for experienced managers.% ledger: finagui:uk-rsk, riskman:uk-hours','\\gbp{50000} to \\gbp{75000} for experienced managers. In London a recruiter\'s guide gives risk managers \\gbp{65000} to \\gbp{80000} in the first three years and \\gbp{95000} to \\gbp{140000} after five.% ledger: finagui:uk-rsk, riskman:uk-hours, finapay:uk-mmrisk')
# 23
rep('esg-analyst','wanted at one public pension fund; CFA, FRM or ESG certificate','a CFA, FRM or ESG certificate wanted at one public pension fund')
rep('esg-analyst','above all the regulation on disclosure and the taxonomy.% ledger: finainv:fr-esgq','above all the regulation on disclosure and the taxonomy, a classification of the economic activities that count as sustainable.% ledger: finainv:fr-esgq, esgana:eu-taxo')
addsrc('esg-analyst','ES-EU-TAXO','European Commission, EU taxonomy for sustainable activities','https://finance.ec.europa.eu/sustainable-finance/tools-and-standards/eu-taxonomy-sustainable-activities_en')
addrow('esg-analyst','esgana:eu-taxo','European Union: the taxonomy is a classification system with criteria for the economic activities that are in line with the aims for climate and environment','text','text','ES-EU-TAXO')
rep('esg-analyst','Some of their ratings come from analysts, others only from data and a formula.','Some ratings of the specialised firms come from analysts, others only from data and a formula.')
rep('esg-analyst','Since July 2026 these firms need','Since July 2026 the firms need')
# 24 / 25
para('stockbroker','\\paragraph{Institutions.}',r'\paragraph{Private and institutional clients.} This chapter follows the broker of private clients. The dealer who carries out large orders of funds and insurers does the work of a sales trader (\cref{ch:sales-trader}).% ledger: stockb:uk-pros, stockb:in-dealer')
para('stockbroker','\\paragraph{7.00.}',r'\paragraph{8.00.} Trading in London starts. The stockbroker opens the orders that private clients left in the evening, sees whether each account holds the money or the shares for them and passes them on.% ledger: stockb:uk-hours, stockb:us-onet')
para('stockbroker','\\paragraph{8.00.} In London',r'\paragraph{9.30.} A client calls after a fall in price and wants to sell. The broker gives the latest price, talks through the choices, repeats the order and fills in the ticket.% ledger: stockb:us-onet')
para('stockbroker','\\paragraph{16.30.}',r'\paragraph{16.30.} Trading ends. The broker writes down what was advised to whom, answers the clients who asked about their taxes and prepares the review of a portfolio for the next day.% ledger: stockb:uk-hours, stockb:us-onet, stockb:uk-pros')
rep('stockbroker',', with an incentive on top. A junior officer',', without the incentive that can be added. A junior officer')
para('sales-trader','\\paragraph{France.} The agreement',r'\paragraph{France.} The table uses the managers of the financial markets, a group that includes those who sell on the exchange. The minimum rates of the agreement are given in \cref{ch:institutional-salesperson}.% ledger: finapay:fr-376a, instsal:fr-376a')
# 26
rep('fixed-income-analyst','A company has to pay more interest than its government, and','A company usually has to pay more interest than its government for the same term, and')
rep('fixed-income-analyst','while the holder of a bond never receives more than the agreed sum.','while the borrower of a bond pays no more than was agreed.')
rep('fixed-income-analyst','\\paragraph{First post.} The same fund takes','\\paragraph{First post.} The pension fund of California\'s public employees takes')
rep('fixed-income-analyst','One of them also prefers people','The treasury of New Jersey also prefers people')
rep('fixed-income-analyst','In one public fund a professional','At the Californian fund a professional')
rep('fixed-income-analyst','One American state counts years','The state of New Jersey counts years')
rep('fixed-income-analyst',' The Reserve Bank of India, for example, keeps the register of the government\'s bonds and pays their interest.% ledger: fixeana:us-bond, fixeana:in-auct','% ledger: fixeana:us-bond')
para('fixed-income-analyst','\\paragraph{France.} Market analysts',r'\paragraph{France.} Market analysts in the Paris region have \eur{40000} as low, \eur{67500} as average and \eur{95000} as high fixed pay. The table uses the wider national statistics.% ledger: finafr:mp-marche, finapay:fr-376a')
# 27
rep('mergers-and-acquisitions-analyst','\\paragraph{Associate.} The University Paris Dauphine writes that an analyst in an investment bank can double the first pay after three years. At','\\paragraph{Associate.} At')
rep('mergers-and-acquisitions-analyst','% ledger: mergana:nl-snr, mergana:fr-dau','% ledger: mergana:nl-snr')
# 28
rep('real-estate-investment-analyst','What is left shows how much the building brings in for its price.','What is left, divided by the price, is the yield of the building.')
rep('real-estate-investment-analyst',' The pension fund of California\'s public employees also studies places, building types and tenants for its insurance.% ledger: realana:in-work, realana:us-ins','% ledger: realana:in-work')
rep('real-estate-investment-analyst','In the United States they are called real estate investment trusts, and they own offices','In the United States many of them are real estate investment trusts, which pay out nearly all of their taxable income to the shareholders. They own offices')
addsrc('real-estate-investment-analyst','RE-US-REITT','Investor.gov, Real Estate Investment Trusts, special tax considerations','https://www.investor.gov/introduction-investing/investing-basics/investment-products/real-estate-investment-trusts-reits')
addrow('real-estate-investment-analyst','realana:us-reitt','United States: most real estate investment trusts pay out at least 100 % of their taxable income to their shareholders, who pay the tax on the dividends','100','%','RE-US-REITT')
rep('real-estate-investment-analyst','% ledger: realana:us-reit\n','% ledger: realana:us-reit, realana:us-reitt\n')
rep('real-estate-investment-analyst',' The pension fund of public employees invites the best applicants two to three weeks after the closing date.% ledger: realana:us-stcfa, realana:us-ins','% ledger: realana:us-stcfa')
rep('real-estate-investment-analyst','\\paragraph{India.} The company for public land looked for two people on contracts of three years. It wanted experience with valuation, feasibility reports and at least two advisory projects in five years. Only applicants on the short list were called to the interview.','\\paragraph{India.} The company for public land asks for experience with valuation, feasibility reports and at least two advisory projects in five years.')
rep('real-estate-investment-analyst','Coventry looked for a surveyor with experience of leases, valuations and the leadership of staff for a portfolio of about 300 million pounds. The post was open to members of the surveyors\' institution.','They want members of the surveyors\' institution with experience of leases, valuations and, for the higher posts, the leadership of staff.')
rep('real-estate-investment-analyst',' Dauphine names director of acquisitions as a later post.% ledger: realana:fr-mph, realana:fr-dau','% ledger: realana:fr-mph')
rep('real-estate-investment-analyst',' The University Paris Dauphine describes this as the usual next step.% ledger: realana:fr-mpas, realana:fr-dau','% ledger: realana:fr-mpas')
rep('real-estate-investment-analyst',' Dauphine points to the network of investors that the work brings.','')
rep('real-estate-investment-analyst','finished advisory projects.% ledger: realana:fr-dau, realana:in-req','finished advisory projects.% ledger: realana:in-req')
# 29
rep('credit-rating-analyst','A fixed income analyst works for a buyer of bonds.','A fixed-income analyst (\\cref{ch:fixed-income-analyst}) works for a buyer of bonds.')
rep('credit-rating-analyst','{Fixed income\\\\  analyst}','{Fixed-income\\\\  analyst}')
# 30
rep('investor-relations-manager','Large companies publish their results every quarter.','Many large companies publish their results every quarter.')
rep('investor-relations-manager',' A British financial controller prepares monthly statements, the yearly budget and forecasts, and reports to the finance director. Some people later enter an investment bank.% ledger: inveman:fr-cidjn, finacon:uk-task',' Some people later enter an investment bank.% ledger: inveman:fr-cidjn')
# paychart captions
S='bank-teller personal-banker loan-officer mortgage-adviser credit-analyst relationship-manager private-banker financial-planner financial-crime-analyst branch-manager trade-finance-specialist anti-money-laundering-analyst central-banker investment-banker equity-research-analyst institutional-salesperson trader portfolio-manager investment-analyst private-equity-associate venture-capitalist risk-manager esg-analyst stockbroker sales-trader fixed-income-analyst mergers-and-acquisitions-analyst real-estate-investment-analyst credit-rating-analyst investor-relations-manager'.split()
RT={'France':('a \\loc{licence} in economics and management','3 years','scideg:fr-lic'),'Netherlands':('an \\loc{hbo} or \\loc{wo} bachelor in business','3 to 4 years','scideg:nl-ba'),'Spain':('a \\loc{grado} in business administration','4 years','scideg:es-ba'),'Portugal':('a \\loc{licenciatura} in economics or management','3 to 4 years','dev:pt-lic'),'Brazil':('a \\loc{bacharelado} in administration or economics','4 years','scideg:br-bio'),'Saudi Arabia':('a bachelor\'s degree in business or finance','3 to 4 years','dev:sa-bach'),'United Kingdom':('a bachelor\'s degree in economics or finance','3 years','scideg:uk-york'),'Indonesia':('an \\loc{S1} (bachelor\'s degree) in economics','4 years','dev:id-s1'),'United States':('a bachelor\'s degree in business','4 years','scideg:us-wisc'),'India':('any bachelor\'s degree','3 to 4 years','dev:in-ug')}
def row(t,ctry,new,lid):
    n=re.subn(r'^'+ctry+r' & [^&\n]*& [^&\n]*\\\\% ledger: .*$',lambda m:f'{ctry} & {new} \\\\% ledger: {lid}',t,flags=re.M); assert n[1]==1,(ctry,n[1]); return n[0]
ids=lambda pat:None
SC={ # replacements in the school tables
'bank-teller':{'Spain':('\\loc{Técnico Superior en Administración y Finanzas}, vocational colleges','2,000 hours of training','banktel:es-ts'),'United States':('Training on the job','high school diploma','bls:tellers, banktel:us-edu')},
'credit-analyst':{'United Kingdom':'LSEA'},'relationship-manager':{'United Kingdom':'LSEE'},'private-banker':{'United Kingdom':'LSEA'},
'branch-manager':{'United Kingdom':('Banks, apprenticeships of levels 3 and 6','five \\loc{GCSE}s with English and maths for level 3','branman:uk-route, branman:uk-gcse')},
'anti-money-laundering-analyst':{'United Kingdom':'LSEE'},'equity-research-analyst':{'United Kingdom':'LSEA'},'venture-capitalist':{'United Kingdom':'LSEE'},'esg-analyst':{'United Kingdom':'LSEE'},
'central-banker':{'United Kingdom':'LSEE','United States':'UCLA','Netherlands':'EURE','Indonesia':'UIE'}}
def find(pat):
    for s in S:
        m=re.search(pat,rd(P(s)),re.M)
        if m: return m.group(1),m.group(2),m.group(3)
    raise SystemExit(pat)
G={'LSEA':find(r'^United Kingdom & (London School of Economics, accounting and finance) & (.*?) \\\\% ledger: (.*)$'),'LSEE':find(r'^United Kingdom & (London School of Economics, economics) & (.*?) \\\\% ledger: (.*)$'),'UCLA':find(r'^United States & (University of California, Los Angeles, economics, transfer students) & (.*?) \\\\% ledger: (.*)$'),'EURE':find(r'^Netherlands & (Erasmus University Rotterdam, economics and business economics) & (.*?) \\\\% ledger: (.*)$'),'UIE':find(r'^Indonesia & (Universitas Indonesia, economics) & (45 .*?) \\\\% ledger: (.*)$')}
for s in S:
    p=P(s); t=rd(p)
    t=re.sub(r'(\\paychart\{[^}]*\}\{)(Base|Fixed) pay of',r'\1Pay of',t)
    if s!='bank-teller':
        for c,(d,y,l) in RT.items():
            t=re.sub(r'^'+c+r' & none (named|asked)((?:(?!for example)[^&\n])*) & -- & ([^\n]*?)% ledger: (.*)$',lambda m:f'{c} & none {m[1]}{m[2]}; for example {d} & {y} & {m[3]}% ledger: {m[4]}, {l}' if l not in m[4] else m[0],t,flags=re.M)
    i=t.index('Country & School or examination'); j=t.index('\\end{tabularx}}',i); x=t[i:j]
    for c,v in SC.get(s,{}).items():
        a,b,l=G[v] if isinstance(v,str) else v; x=row(x,c,f'{a} & {b}',l)
    t=t[:i]+x+t[j:]
    note='\\par\\smallskip{\\small Examples of exams, posts and selective courses that can lead to the job. None is required.}'
    if note not in t: t=t[:i]+x+'\\end{tabularx}}\n'+note+t[i+len(x)+len('\\end{tabularx}}'):]
    wr(p,t)
