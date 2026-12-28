"""School tables of Book 9: one row a country from a pool of ledger facts, so that near chapters share at most four rows."""
import re,glob,os,json,random,itertools,sys
random.seed(9)
CC=['fr','nl','es','pt','br','in','id','sa','us','uk']
NM=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom');NM['in']='India'
P={}
def a(k,cats,sch,sel,led): P[k]=(set(cats.split()),sch,sel,led)
D='Université Paris Dauphine-PSL'
a('fr1','fin acc ret','Toulouse School of Economics, economics','300 places, 4,491 applicants (2026)','bizbsch:fr-tse')
a('fr2','fin quant','HEC Paris and ESSEC, common competition','415 and 445 places (2026)','bizbsch:fr-hec')
a('fr3','fin acc','EDHEC and emlyon, common competition','490 and 525 places (2026)','bizbsch:fr-hec')
a('fr4','fin acc ret','ESCP and SKEMA, common competition','430 and 565 places (2026)','bizbsch:fr-hec')
a('fr5','fin acc','Lycée Pierre de Fermat, Toulouse, class for business schools','48 places, 1,898 applicants (2026)','bizbsch:fr-ecg-tou')
a('fr6','fin','Lycée Montaigne, Paris, class for business schools','24 places, 3,041 applicants (2026)','bizbsch:fr-ecg-par')
a('fr7','quant',D+', master MASEF','35 places','quant:fr-masef')
a('fr8','quant','ENSAE Paris, by the Mines-Ponts competition','52 entered from the branch MP (2026)','quant:fr-ccmp')
a('fr9','sal','Lycée Lacassagne, Lyon, \\loc{BTS} in sales (NDRC)','35 places, 2,215 applicants (2026)','bizbsch:fr-ndrc-lyon')
a('fr10','sal','Lycée de Villaroy, Guyancourt, \\loc{BTS} in sales (NDRC)','35 places, 1,081 applicants (2026)','bizbsch:fr-ndrc-guy')
a('fr11','sal','Lycée Laure Gatet, Périgueux, \\loc{BTS} in sales (NDRC)','35 places, 461 applicants (2026)','bizbsch:fr-ndrc-per')
a('fr12','sal','\\loc{IUT} de Toulouse, \\loc{BUT} in sales','168 places, 9,231 applicants (2026)','bizbsch:fr-tc-tou')
a('fr13','sal','\\loc{IUT} La Rochelle, \\loc{BUT} in sales','162 places, 4,029 applicants (2026)','bizbsch:fr-tc-lar')
a('fr14','sal','\\loc{IUT} de Vannes, \\loc{BUT} in sales','112 places, 3,850 applicants (2026)','bizbsch:fr-tc-van')
a('nl1','fin acc ret ins','Erasmus University Rotterdam, economics and business economics','700 places (2026)','bizbrt:nl-eur')
a('nl2','fin acc ret ins','Erasmus University Rotterdam, business administration','750 places (2026)','bizbrt:nl-eur')
a('nl3','fin acc ret ins','University of Amsterdam, business administration','500 places, with a selection','bizbrt:nl-uva')
a('nl4','quant fin','Erasmus University Rotterdam, econometrics','8 of 10 in mathematics for a good chance','quant:nl-eur-eor')
a('nl5','voc','Training centres, business administration and control, level 4','73~\\% of students passed','bizart:nl-km-bac')
a('nl6','voc','Training centres, junior account manager, level 4','66~\\% of students passed','bizbrt:nl-km-jam')
a('nl7','voc','Training centres, business services, level 3','71~\\% of students passed','bizart:nl-km-bus3')
a('nl8','ret','Exam \\loc{Wft Basis}','42 questions, 68~\\% of the points to pass','finalic:nl-wftx')
a('nl9','inv','Exam \\loc{Wft Vermogen} (assets)','46 questions, 68~\\% of the points to pass','finalic:nl-wftx')
a('es1','fin quant','Universidad Carlos III, economics','11.508 of 14 (2026)','bizbsch:es-uc3m')
a('es2','fin acc ret','Universidad Carlos III, Getafe, business administration','11.566 of 14 (2026)','bizbsch:es-uc3m')
a('es3','fin acc ret ins','Universidad Carlos III, Colmenarejo, business administration','10.996 of 14 (2026)','bizbsch:es-uc3m')
a('es4','fin acc','Universidad Carlos III, finance and accounting','11.043 of 14 (2025)','finbsch:es-mad')
a('es5','fin acc','Universidad Autónoma de Madrid, economics and finance','10.905 of 14 (2025)','finbsch:es-mad')
a('es6','fin ret ins','Universidad Complutense, finance, banking and insurance','9.420 of 14 (2025)','finbsch:es-mad')
a('es7','acc ret ins','Universidad Complutense, business administration','9.564 of 14 (2025)','finbsch:es-mad')
a('es8','ret acc','Universidad Rey Juan Carlos, Fuenlabrada, accounting and finance','8.300 of 14 (2025)','finbsch:es-mad')
a('es9','quant','Barcelona School of Economics, financial economics','class of 36 (2025)','quant:es-bse')
a('es10','quant','Universidad Complutense, quantitative banking and finance','10 places (2026)','quant:es-mbfc')
a('pt1','fin acc ret ins','Universidade de Lisboa, management','137 places, last mark 168.6 of 200 (2026)','bizbrt:pt-ul-gest')
a('pt2','fin acc ret ins quant','Universidade de Lisboa, economics','132 places, last mark 164.8 of 200 (2026)','bizbrt:pt-ul-econ')
a('pt3','quant fin acc','ISEG, Lisbon, mathematics for economics and management','30 places, 300 candidates (2025)','quant:pt-iseg-maeg')
a('br1','fin','UFSC Florianópolis, economics','267 applicants for 126 places (2026)','finbsch:br-ufsc')
a('br2','acc ret ins','UFSC Florianópolis, administration, morning','223 applicants for 70 places (2026)','finbsch:br-ufsc')
a('br3','acc ret ins','UFSC Florianópolis, administration, evening','193 applicants for 70 places (2026)','finbsch:br-ufsc')
a('br4','acc','UFSC Florianópolis, accounting, evening','139 applicants for 63 places (2026)','finbsch:br-ufsc')
a('br5','acc','UFSC Florianópolis, accounting, morning','91 applicants for 63 places (2026)','finbsch:br-ufsc')
a('br6','fin','UDESC Florianópolis, economics','130 applicants for 20 places (2026)','finbsch:br-udesc')
a('br7','ret acc ins','UDESC Florianópolis, administration, afternoon','218 applicants for 20 places (2026)','finbsch:br-udesc')
a('br8','ret acc ins','UDESC Florianópolis, administration, evening','243 applicants for 20 places (2026)','finbsch:br-udesc')
a('br9','fin quant','Universidade de São Paulo, economics','180 places a year (2027)','lawbsch:br-usp')
a('br10','quant fin','FGV, São Paulo, master in finance and economics','50 places a track (2025)','quant:br-fgv-mpe')
a('br11','quant','FGV, applied mathematics','3.17 candidates a place (2025)','quant:br-emap')
a('in1','fin','Indian Institute of Management Kozhikode','less than 1 in 100 candidates','bizbsch:in-iimk')
a('in2','fin','Indian Institute of Management Ahmedabad','414 students (62nd class)','bizbsch:in-iima')
a('in3','quant','Chennai Mathematical Institute','about 50 bachelor\'s and 70 master\'s students a year','quant:in-cmi')
a('in4','ret','Common selection of the public banks, officers','6,715 posts (2026)','finaprg:in-poposts')
a('in5','ret','State Bank of India, probationary officers','1,500 posts (2026)','finaprg:in-sbipo')
a('in6','fin acc','Chartered accountancy, final examination','3,345 of 23,776 passed (May 2026)','finbsch:in-ca-final')
a('in7','acc','Chartered accountancy, intermediate examination','2,820 of 33,304 passed (May 2026)','finbsch:in-ca-inter')
a('in8','acc','Chartered accountancy, Foundation examination','18,124 of 90,217 passed (May 2026)','finbsch:in-ca-found')
a('id1','fin','Universitas Indonesia, economics','45 of 1,102 in the national test (2026)','bizbsch:id-ui-eko')
a('id2','fin','Universitas Indonesia, economics','58 of 1,868 in its own test (2026)','bizbsch:id-ui-eko')
a('id3','fin ret ins acc','Universitas Indonesia, management','90 of 2,782 in the national test (2026)','bizbsch:id-ui-man')
a('id4','fin ret ins acc','Universitas Indonesia, management','46 of 3,275 in its own test (2026)','bizbsch:id-ui-man')
a('id5','ret ins','Universitas Indonesia, business administration','50 of 1,400 in the national test (2026)','bizbsch:id-ui-nia')
a('id6','ret','Universitas Indonesia, finance and banking (\\loc{D3})','30 of 2,300 in the national test','finbsch:id-ui')
a('id7','quant ins','Universitas Indonesia, actuarial science','25 of 537 in the national test (2025)','quant:id-ui')
a('id8','quant','Universitas Indonesia, mathematics','24 of 416 in the national test (2025)','quant:id-ui')
a('id9','fin acc','Universitas Gadjah Mada, accounting','150 places, three ways in','finbsch:id-ugm')
a('sa1','fin acc ret ins','King Saud University','30~\\% school marks, 70~\\% tests','scideg:sa-ksu')
a('sa2','quant fin','King Fahd University, actuarial and financial mathematics','10~\\% school marks, 90~\\% tests','quant:sa-kfupm')
a('sa3','fin quant','Stock exchange group, programme for graduates','30 places (2025)','finapay:sa-tad')
a('us1','quant fin','Princeton University, master in finance','about 40 students of 1,000 applicants','quant:us-prin')
a('us2','quant','Carnegie Mellon University, computational finance','102 students, 886 applicants (2026)','quant:us-cmu')
a('us3','quant','Baruch College, financial engineering','25 admitted of 561 (2026)','quant:us-baruch')
a('us4','fin acc ret ins','University of California, Los Angeles, economics, transfer students','16~\\% of 1,517 admitted (2025)','lawbsch:us-ucla')
a('us5','fin acc ret ins','University of Illinois, first year','38.1~\\% admitted (2026)','dev:us-sel-uiuc')
a('us6','fin','Carnegie Mellon University, first year','3,859 of 34,867 admitted (2025)','dev:us-sel-cmu')
a('us7','acc','CPA examination, paper on auditing','50.03~\\% passed (2026)','finbsch:us-cpa')
a('us8','acc','CPA examination, paper on financial accounting','43.54~\\% passed (2026)','finbsch:us-cpa')
a('us9','acc','CPA examination, paper on business analysis','43.88~\\% passed (2026)','finbsch:us-cpa')
a('uk1','fin','London School of Economics, economics','217 of 2,885 (2025)','bizbsch:uk-lse')
a('uk2','fin acc','London School of Economics, accounting and finance','156 of 2,849 (2025)','finbsch:uk-lse')
a('uk3','quant','London School of Economics, financial mathematics','24 of 540 applicants (2025)','quant:uk-lse-fm')
a('uk4','quant','Imperial College London, mathematics','14 applications a place (2025)','quant:uk-imp-ug')
a('uk5','quant fin','University of Cambridge, mathematics','8 applications a place (2025)','quant:uk-cam-ug')
a('uk6','acc','Civil Service Fast Stream, finance','38 of 4,023 recommended (2026)','lawbsch:uk-fs')
a('uk7','acc','ACCA, professional examinations','4,690 people finished in June 2026','finbsch:uk-acca')
# half A: kinds of rows, and rows of the career itself
R='ret';F='fin';Q='quant fin'
A9={
'bank-teller':(R,{'uk':('Banks, apprenticeships of levels 2 and 3','five \\loc{GCSE}s at grades 9 to 4 for level 3','banktel:uk-route'),'fr':('Colleges with the \\loc{BTS Banque}','--','banktel:fr-bts'),'nl':('Exam \\loc{Wft Basis}','42 questions, 68~\\% of the points to pass','finalic:nl-wftx'),'in':('Common selection of the public banks, customer service','11,403 posts (2026)','banktel:in-posts'),'id':('Bank Central Asia, one-year programme for tellers','average mark of 70 at school','banktel:id-bca')}),
'personal-banker':('ret sal',{'uk':('Banks, apprenticeships of levels 2 and 3','five \\loc{GCSE}s at grades 9 to 4 for level 3','persban:uk-route, banktel:uk-route'),'id':('Bank Central Asia, one-year programme for advisers','average of 2.75 at university','finaprg:id-ro'),'in':P['in4'][1:]}),
'branch-manager':('ret fin',{}),
'relationship-manager':('ret fin',{'in':('Punjab and Sind Bank, contracts for relationship managers','30 posts (2026)','finabr:in-psb')}),
'loan-officer':('ret fin',{'in':P['in5'][1:],'nl':('Exam \\loc{Wft Consumptief krediet} (consumer credit)','31 questions, 68~\\% of the points to pass','finalic:nl-wftx')}),
'mortgage-adviser':(R,{'uk':('Certificate \\loc{CeMAP}, five units','70~\\% to pass each','finalic:uk-cemap'),'us':('National test for loan originators','75~\\% to pass','finalic:us-nmls'),'nl':('Exam \\loc{Wft Hypothecair krediet} (mortgages)','37 questions, 68~\\% of the points to pass','finalic:nl-wftx'),'in':('LIC Housing Finance, junior assistants','180 posts (2026)','mortadv:in-lic')}),
'credit-analyst':(F,{'in':('State Bank of India, credit analysts','63 posts (2025)','finaprg:in-sbica'),'id':('Bank Central Asia, one-year programme for credit analysts','average of 2.75 at university','finaprg:id-ca')}),
'risk-manager':(Q,{'in':('Indian Overseas Bank, risk officers','6 posts (2026)','finabr:in-iobrisk')}),
'private-banker':('fin',{'in':('State Bank of India, relationship managers for wealth','164 posts (2026)','finaprg:in-wmjob'),'id':('Bank Central Asia, programme for wealth specialists','average of 3.00 at university','finaprg:id-wm')}),
'financial-planner':('ret fin sal',{'nl':P['nl9'][1:],'in':('Exam for investment advisers, level 1','60~\\% to pass','finalic:in-ia')}),
'anti-money-laundering-analyst':('ret fin',{}),
'financial-crime-analyst':('ret fin',{}),
'trade-finance-specialist':('ret fin',{'in':('State Bank of India, trade finance officers','35 posts (2026)','finaprg:in-tfo'),'uk':('Certificate \\loc{CDCS}, two exams','70~\\% to pass each','tradspe:uk-cdcs')}),
'central-banker':(Q,{'es':('Banco de España, inspectors','39 posts (2026)','centban:es-ins'),'fr':('Banque de France, competition for senior executives','at least 20 posts','centban:fr-cd'),'in':('Reserve Bank of India, officers in grade B','60 posts (2026)','finapay:in-rbi'),'uk':('Civil Service Fast Stream, economics','56 of 1,196 recommended (2026)','lawbsch:uk-fs')}),
}
for s in 'trader sales-trader'.split(): A9[s]=(Q,{})
for s in 'stockbroker institutional-salesperson'.split(): A9[s]=('fin quant',{})
A9['stockbroker']=('fin ret',{'in':('Exam NISM Series VIII, equity derivatives','60~\\% to pass','stockb:in-nism')})
A9['investment-banker']=(F,{'us':('Series 79 examination','75 questions, mark of 73 to pass','finamkt:us-s79')})
for s in 'mergers-and-acquisitions-analyst equity-research-analyst private-equity-associate venture-capitalist esg-analyst credit-rating-analyst investor-relations-manager real-estate-investment-analyst'.split(): A9[s]=(F,{})
A9['esg-analyst']=(F,{'in':('State Bank of India, managers for climate risk','2 posts (2026)','esgana:in-sbi')})
A9['credit-rating-analyst']=(F,{'in':('State Bank of India, credit analysts','63 posts (2025)','finaprg:in-sbica')})
for s in 'investment-analyst fixed-income-analyst portfolio-manager'.split(): A9[s]=(Q,{})
A9['investment-analyst']=(Q,{'in':('State Bank of India, investment officers and specialists','13 posts (2026)','finaprg:in-wmis')})
A9['portfolio-manager']=(Q,{'br':('Exams \\loc{CFG} and \\loc{CGA} of the association Anbima','about 70~\\% right answers to pass','finainv:br-cgax')})

B9={}
for s,c in {'fund-administrator':'fin acc','investment-operations-analyst':'fin acc','product-controller':'fin acc','pension-administrator':'acc ret','settlements-analyst':'fin acc','regulatory-reporting-analyst':'acc fin',
'accounts-clerk':'acc voc','bookkeeper':'acc voc','payroll-administrator':'acc voc','credit-controller':'acc voc','accounting-technician':'acc voc','accounts-payable-clerk':'acc voc',
'management-accountant':'acc','chartered-accountant':'acc','external-auditor':'acc','internal-auditor':'acc','it-auditor':'acc','forensic-accountant':'acc','tax-adviser':'acc','financial-analyst':'fin','treasury-analyst':'fin acc','financial-controller':'acc fin',
'chief-financial-officer':'fin acc','corporate-tax-manager':'acc','financial-planning-and-analysis-analyst':'fin acc','cost-accountant':'acc',
'insurance-agent':'ins sal','insurance-broker':'ins','insurance-underwriter':'ins','claims-handler':'ins','loss-adjuster':'ins','property-valuer':'ins','reinsurance-broker':'ins','mortgage-underwriter':'ret','fraud-investigator':'ins ret'}.items(): B9[s]=c
KEEP={'property-valuer':'all','loss-adjuster':'all'}
GEN=r'^(Any |Universit(y|ies)\b(?! Paris| of Portsmouth| of Amsterdam)|Universités?, |Public (univ|poly)|Research univ|Business schools|Regional training|Schools and univ|Degrees in|Posts |Technicians of|Brokers and|Colleges? (and public|with)|State and private|Institutes of|Employers|Training at (work|the fund)|Vocational or|Universities)'
CL=('Common selection of the public banks, customer service','11,403 posts (2026)','banktel:in-posts')
OWN9={('accounts-clerk','in'):CL,('accounts-payable-clerk','in'):CL,('settlements-analyst','in'):P['in4'][1:],('insurance-broker','pt'):0,('insurance-agent','pt'):0,('insurance-broker','id'):0,('insurance-underwriter','es'):0,('claims-handler','es'):0}
ORDER=[]
for g in ['banking','markets-and-investment','operations','accounting-and-audit','insurance-and-valuation']:
    ORDER.append(re.findall(r'careers/([\w-]+)',open(f'parts/book9/groups/{g}.tex').read()))
VOC={'accounts-clerk','bookkeeper','payroll-administrator','credit-controller','accounting-technician','accounts-payable-clerk'}
def table(s):
    t=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read()
    m=re.search(r'\\section\{How selective.*?(?=\\section\{Pay)',t,re.S)
    tb=re.search(r'\\toprule(.*?)\\bottomrule',m[0],re.S)
    if not tb: return t,m,None,None
    rows={}
    for l in tb[1].split('\n'):
        x=re.match(r'(.*?)\\\\\s*(?:%\s*ledger:\s*(.*))?$',l)
        if not x or x[1].count('&')!=2: continue
        c=[y.strip() for y in re.split(r'(?<!\\)&',x[1])]
        k=[q for q in CC if NM[q]==c[0]]
        if k: rows[k[0]]=(c[1],c[2],(x[2] or '').strip())
    return t,m,tb,rows
def dom(s):
    """per country: fixed row or list of pool keys"""
    d={}
    if s in A9:
        cats,own=A9[s];cs=set(cats.split())
        for c in CC: d[c]=own[c] if c in own else [k for k in P if re.match(c+r'\d',k) and P[k][0]&cs]
        return d
    _,_,_,rows=table(s);cs=set(B9[s].split())
    for c in CC:
        sch,sel,led=rows[c]
        if (s,c) in OWN9: d[c]=OWN9[s,c] if isinstance(OWN9[s,c],tuple) else [k for k in P if re.match(c+r'\d',k) and P[k][0]&cs];continue
        if re.search(r'\d',sel) and 'half' not in sel and not sel.startswith('two') : d[c]=(sch,sel,led);continue
        if KEEP.get(s)=='all': d[c]=(sch,sel,led);continue
        cc=cs-({'voc'} if c!='nl' else set())
        if s in VOC and c=='nl': cc={'voc'}
        if re.match(GEN,sch) and not (s in VOC and c in('pt','us','uk')) and sch!='Training at the fund, with tests': d[c]=[k for k in P if re.match(c+r'\d',k) and P[k][0]&cc] or (sch,'--',led)
        else: d[c]=(sch,'--',led)
    return d
def name(x): return re.sub(r'\W+','',(P[x][1] if isinstance(x,str) else x[0]).lower())+'|'
def solve():
    S=[s for g in ORDER for s in g];D={s:dom(s) for s in S};pos={s:(gi,i) for gi,g in enumerate(ORDER) for i,s in enumerate(g)}
    for s in S:
        for c in CC:
            if D[s][c]==[]: print('empty',s,c)
    X={s:{c:(random.choice(D[s][c]) if isinstance(D[s][c],list) else D[s][c]) for c in CC} for s in S}
    K={s:{c:(c,name(X[s][c])) for c in CC} for s in S}
    def pc(a,b):
        n=sum(K[a][c]==K[b][c] for c in CC);same=pos[a][0]==pos[b][0];near=same and abs(pos[a][1]-pos[b][1])<=2
        lim=2 if near else 3
        return (max(0,n-lim)**2)*(5 if near else 2 if same else 1)+ (n**2)*0.05
    def sc(s): return sum(pc(s,o) for o in S if o!=s)
    free=[(s,c) for s in S for c in CC if isinstance(D[s][c],list) and len(D[s][c])>1]
    for it in range(40000):
        s,c=random.choice(free);old=X[s][c];ok=K[s][c];b=sc(s);X[s][c]=random.choice(D[s][c]);K[s][c]=(c,name(X[s][c]))
        if sc(s)>b: X[s][c]=old;K[s][c]=ok
    W=[(sum(K[a][c]==K[b][c] for c in CC),a,b,pos[a][0]==pos[b][0]) for a,b in itertools.combinations(S,2)]
    return X,W
def row(x): return (P[x][1:] if isinstance(x,str) else x)
if __name__=='__main__':
    L=set()
    for f in glob.glob('sources/ledger/*.md'): L|=set(re.findall(r'^\| ([a-z0-9]+:[\w-]+) \|',open(f,encoding='utf8').read(),re.M))
    for k,v in P.items():
        if v[3] not in L: print('!! id',k,v[3])
    for s in A9:
        for c,v in A9[s][1].items():
            if v[2].split(',')[0] not in L: print('!! id',s,c,v[2])
    X,W=solve();print('pairs >4:',sum(w[0]>4 for w in W),'same part:',[w for w in W if w[0]>4 and w[3]][:20]);print('=4',sum(w[0]==4 for w in W))
    json.dump({s:{c:row(X[s][c]) for c in CC} for s in X},open('sources/notes/book9-closing/schools.json','w'),ensure_ascii=False,indent=0)
    for s in X:
        n=sum(row(X[s][c])[1]=='--' for c in CC)
        if n>2: print(s,'dashes',n)

    HEAD='Country & School or examination & Places, applicants or marks \\\\'
    for s in X:
        t,m,tb,rows=table(s);R=[]
        cond=KEEP.get(s)=='all'
        for c in CC:
            sch,sel,led=row(X[s][c]);R.append(f'{NM[c]} & {sch} & {sel} \\\\% ledger: {led}')
        body='\\toprule\n'+(HEAD.replace('Places, applicants or marks','Places, marks or conditions') if cond else HEAD)+'\n\\midrule\n'+'\n'.join(R)+'\n\\bottomrule'
        if tb:
            sec=m[0][:tb.start()]+body+m[0][tb.end():]
        else:
            fig='\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}p{5.6cm}>{\\raggedright\\arraybackslash}X@{}}\n'+body+'\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n\n'
            x=re.search(r'(\\Needspace[^\n]*\n)?\s*$',m[0]);sec=m[0][:x.start()].rstrip()+'\n\n'+fig+(x[1] or '')
        if '--write' in sys.argv: open(f'parts/book9/careers/{s}.tex','w',encoding='utf8').write(t[:m.start()]+sec+t[m.end():])
