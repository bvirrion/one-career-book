from eng import *
import sys
M='13-2011'
G={ # percentiles: name of the group, code, p10,p25,p50,p75
'acc':('accountants and auditors','13-2011.00',56020,67020,83680,109810),
'bro':('brokerage clerks','43-4011.00',50260,58620,65750,79800),
'ana':('financial and investment analysts','13-2051.00',63720,79290,102740,133340),
'ben':('specialists for pay, benefits and job analysis','13-1141.00',49480,60890,78210,100400),
'boo':('bookkeeping, accounting and auditing clerks','43-3031.00',36000,43520,50670,61470),
'pay':('payroll and timekeeping clerks','43-3051.00',39500,47990,58260,69600),
'col':('bill and account collectors','43-3011.00',34400,39010,47030,56740),
'fin':('financial managers','11-3031.00',94310,125490,166570,219980),
'chi':('chief executives, finance chiefs among them','11-1011.00',75700,129540,213990,356200),
'ins':('insurance sales agents, brokers among them','41-3021.00',37330,46870,62280,96950),
'und':('insurance underwriters','13-2053.00',55530,64620,81370,110390),
'cla':('claims adjusters, examiners and investigators','13-1031.00',48850,61160,78000,98030),
'val':('appraisers and assessors of real estate','13-2023.00',40030,50970,67960,92760),
'loa':('loan officers','13-2072.00',39430,52730,76690,104080),
'fra':('financial specialists not listed elsewhere, the group of fraud examiners and investigators','13-2099.00',48460,61290,81100,110410)}
C={'fund-administrator':'acc','investment-operations-analyst':'bro','product-controller':'ana','pension-administrator':'ben','settlements-analyst':'bro','regulatory-reporting-analyst':'acc',
'accounts-clerk':'boo','bookkeeper':'boo','payroll-administrator':'pay','credit-controller':'col','accounting-technician':'boo','management-accountant':'acc','chartered-accountant':'acc','external-auditor':'acc','internal-auditor':'acc',
'it-auditor':'acc','forensic-accountant':'acc','tax-adviser':'acc','financial-analyst':'ana','treasury-analyst':'ana','financial-controller':'fin','chief-financial-officer':'fin','accounts-payable-clerk':'boo','corporate-tax-manager':'fin','cost-accountant':'acc',
'insurance-agent':'ins','insurance-broker':'ins','insurance-underwriter':'und','claims-handler':'cla','loss-adjuster':'cla','property-valuer':'val','reinsurance-broker':'ins','mortgage-underwriter':'loa','fraud-investigator':'fra'}
W={'0':'lowest tenth','2-3':'lowest quarter','5':'median','10':'point where the highest quarter begins'}
def us():
    for s,g in C.items():
        n,code,*v=G[g]; P=pre(s); rid=f'{P}:us-onet'
        led(s,rid,f'United States 2025, {n} (O*NET page {code}), yearly wages: lowest tenth; lowest quarter; median; highest quarter','; '.join(map(str,v)),'USD a year','US-ONET-LW')
        pay(s,'us',{p:(x,x,'E',rid,f'{W[p]} of the national wages, placed on the years by this book') for p,x in zip(W,v)},period='year',per_year='',year='2025',basis='base',src='US-ONET-LW',
            note=f'National wages of {n}; the statistics give shares of the group and no years.')
    n,code,*v=G['ana']; s='financial-planning-and-analysis-analyst'; rid=pre(s)+':us-onet'
    led(s,rid,f'United States 2025, {n} (O*NET page {code}), yearly wages: lowest tenth; lowest quarter; median; highest quarter','; '.join(map(str,v)),'USD a year','US-ONET-LW')
    pay(s,'us',{'0':(v[0],v[0],'E',rid,'lowest tenth of the national wages, placed at the start by this book')},src='US-ONET-LW')
def india():
    K='finmeth:in-clerk-y finmeth:in-clerk finapay:in-csa'; O='finmeth:in-off-y finapay:in-po finins:in-gic'; I='finmeth:in-gic-y finins:in-gic'
    al='with the allowances that a large public bank prints for Mumbai'
    def scale(s,vals,ids,what,src,note):
        pay(s,'in',{p:(a,b,'E',ids,f'{what}, {t}') for p,(a,b),t in zip(W,vals,('at the start','after two and three years','after five years','after ten years'))},period='month',per_year='12',year='2026',src=src,note=note)
    cl=[(46000,46000),(51100,54000),(60300,60300),(78600,78600)]; of=[(80900,80900),(87600,90900),(97600,97600),(116600,116600)]; gi=[(85000,85000),(93300,97500),(105900,105900),(126700,126700)]
    for s in ('accounts-clerk','claims-handler'):
        scale(s,cl,K,'clerks of the public banks '+al,'FP-IN-CSA','Clerks of the public banks, with allowances for a large city, the nearest clerks with a published scale.')
    scale('mortgage-underwriter',of,O,'officers of the public banks, with allowances at the rate of the state reinsurer','IN-GICRE','Officers of the public banks, with allowances estimated from another public scale.')
    for s in ('insurance-underwriter','loss-adjuster','reinsurance-broker'):
        scale(s,gi,I,'officers of the state reinsurer, with the allowances that it prints for the start','IN-GICRE','Officers of the state reinsurer, with allowances.')
    sp='finmeth:in-spec-y finmeth:in-off-y finabr:in-ubscale finapay:in-po finins:in-gic'
    pay('fraud-investigator','in',{'0':(80900,80900,'E',O,'officer of a public bank at the start, with allowances at the rate of the state reinsurer'),
      '2-3':(87600,108200,'E',sp,'officer after two years, then investigator of financial crimes on scale II, with allowances'),
      '5':(143400,143400,'E',sp,'certified fraud examiner on scale III, with allowances'),'10':(165800,165800,'E',sp,'the same scale after five more steps, with allowances')},src='IN-GICRE',note='Officers and investigators of public banks, with allowances estimated from another public scale.')
    pay('property-valuer','in',{'0':(80900,80900,'E',O,'officer of a public bank at the start, with allowances at the rate of the state reinsurer'),
      '2-3':(87600,87600,'E',O,'the same after two steps, with allowances'),'5':(108200,108200,'E',sp,'civil engineer of a public bank on scale II, with allowances'),'10':(143400,143400,'E',sp,'senior civil engineer on scale III, with allowances')},src='IN-GICRE',note='Officers and civil engineers of public banks, with allowances estimated from another public scale.')
    A='finmeth:in-ado-y finmeth:in-ado'
    pay('insurance-agent','in',{'0':(51500,51500,'E',A,'stipend of an apprentice development officer of the public life insurer'),'2-3':(59500,62900,'E',A,'development officer after two and three years, with allowances'),
      '5':(71100,71100,'E',A,'the same after five years'),'10':(91800,91800,'E',A,'the same after ten years')},period='month',per_year='12',year='2023',basis='base',src='IN-LIC-ADO',note='Development officers of the public life insurer, who win and lead its agents: a salaried sales post, notice of 2022-23.')
    CY,OY=552000,970800
    def ramp(s,start,ids0,w0,top,g,wt,note):
        d=top-start
        pay(s,'in',{'0':(start,start,'E',ids0,w0),'2-3':(round(start+d/4,-3),)*2+('E',g+' '+ids0,'a quarter of the way from the start to the ten-year figure'),
          '5':(round(start+d/2,-3),)*2+('E',g+' '+ids0,'half way from the start to the ten-year figure'),'10':(top,top,'E',g,wt)},period='year',per_year='',year='2026',basis='base',src='FP-IN-CSA' if start==CY else 'IN-GICRE',note=note)
    c0='clerk of a public bank at the start, with allowances, twelve months'; o0='officer of a public bank at the start, with allowances, twelve months'
    t='lowest pay of the grade of assistant vice-president, placed at ten years by this book'
    ramp('fund-administrator',CY,K,c0,1800000,'fundadm:in-guide',t,'Clerks of public banks at the start; at ten years the lowest pay of an assistant vice-president in fund administration.')
    ramp('settlements-analyst',CY,K,c0,1800000,'settana:in-guide',t,'Clerks of public banks at the start; at ten years the lowest pay of an assistant vice-president in settlement.')
    ramp('investment-operations-analyst',OY,O,o0,1800000,'inveanal:in-guide',t,'Officers of public banks at the start; at ten years the lowest pay of an assistant vice-president in the middle office.')
    ramp('product-controller',OY,O,o0,1800000,'prodcon:in-guide',t,'Officers of public banks at the start; at ten years the lowest pay of an assistant vice-president in product control.')
    ramp('regulatory-reporting-analyst',OY,O,o0,2000000,'reguana:in-guide',t,'Officers of public banks at the start; at ten years the lowest pay of an assistant vice-president in regulatory reporting.')
    def feet(s,z,a,b,g,first=None,note=''):
        c={'10':(b,b,'E',g,'lowest value of the band for 5 to 10 years of work'),'5':((a+b)//2,)*2+('E',g,'half way between the lowest values of the bands for 3 to 5 and for 5 to 10 years')}
        if first!='keep': c['2-3']=(a,a,'E',g,'lowest value of the band for 3 to 5 years of work')
        if z: c['0']=z
        pay(s,'in',c,period='year',per_year='',src='IN-MP-2025',note=note)
    off=(OY,OY,'E',O,o0); big='Recruiter guide for large firms, of which only the lowest values are taken'
    feet('management-accountant',off,1000000,1500000,'manaacc:in-guide',note=big+'; officers of public banks at the start.')
    feet('internal-auditor',off,1500000,2000000,'inteaud:in-guide',note=big+'; officers of public banks at the start.')
    feet('external-auditor',None,1500000,2000000,'exteaud:in-guide',note=big+'; campus programme of the institute at the start.')
    feet('tax-adviser',None,1200000,2000000,'taxadv:in-guide',note=big+'; campus programme of the institute at the start.')
    feet('financial-analyst',None,2200000,2500000,'finaanal:in-guide',note='Recruiter guide for analysts from the leading business schools, of which only the lowest values are taken; campus programme of the institute of accountants at the start.')
    feet('treasury-analyst',None,1200000,1500000,'treaana:in-guide',note=big+'; campus programme of the institute at the start.')
    pay('chartered-accountant','in',{'5':(1900000,1900000,'E','characc:in-guide','half way from the middle of the band for 3 to 5 years to the lowest value of the next band'),'10':(2200000,2200000,'E','characc:in-guide','lowest value of the band for 5 to 10 years of work')},src='IN-MP-2025',note='Campus programme of the institute at the start, then a recruiter guide for large firms; counted from the admission.')
    pay('it-auditor','in',{'2-3':(1475000,1475000,'E','itaud:in-guide itaud:in-est-0','half way from the middle of the starting pay to the lowest pay of an assistant vice-president'),'5':(2200000,2200000,'E','itaud:in-guide','lowest pay of an assistant vice-president in internal audit'),
      '10':(2700000,2700000,'E','itaud:in-guide','middle of the band of an assistant vice-president')},src='IN-MP-2025',note='Internal audit in banks and their centres, grade of assistant vice-president from five years on.')
    pay('forensic-accountant','in',{'5':(1500000,1500000,'E','foreacc:in-guide','lowest pay of an assistant vice-president in work against financial crime'),'10':(2000000,2000000,'E','foreacc:in-guide','middle of the band of an assistant vice-president')},src='IN-MP-2025',note='No figure for forensic accountants was found; campus programme of the institute, then the grade of assistant vice-president in work against financial crime in banks.')
    for s,g in (('credit-controller','credcon:in-guide'),('accounts-payable-clerk','accocler:in-guide')):
        pay(s,'in',{'0':(CY,CY,'E',K,c0),'2-3':(700000,700000,'E',g,'lowest value of the band for 3 to 5 years of work'),'5':(1200000,1200000,'E',g,'lowest value of the band for 5 to 10 years of work'),
          '10':(1200000,1200000,'E',g,'the same value, since the upper part of the band belongs to team leaders')},src='IN-MP-2025',note='Clerks of public banks at the start, then the lowest values of a recruiter guide for shared service centres; the upper parts belong to team leaders.')
    pay('financial-controller','in',{'0':(4000000,)*2+('E','finacon:in-guide','lowest pay after 10 to 15 years of work'),'2-3':(4000000,)*2+('E','finacon:in-guide','the same band'),'5':(5000000,)*2+('E','finacon:in-guide','lowest pay after more than 15 years of work'),
      '10':(5000000,)*2+('E','finacon:in-guide','the same band')},src='IN-MP-2025',note='Recruiter guide for controllers of large companies, lowest values; its first band starts after ten years of work.')
    pay('corporate-tax-manager','in',{'10':(4000000,7500000,'G','corpman:in-guide','')},src='IN-MP-2025',note='Recruiter guide for direct tax in companies after five and after ten years of work; the band after more than fifteen years, that of heads of tax, is left out.')
    g='chieoff:in-guide'
    pay('chief-financial-officer','in',{'0':(7500000,)*2+('E',g,'lowest pay in the smallest group of companies after 10 to 15 years of work'),'2-3':(7500000,)*2+('E',g,'the same band'),'5':(8500000,)*2+('E',g,'lowest pay in the same group after more than 15 years of work'),'10':(8500000,)*2+('E',g,'the same band')},src='IN-MP-2025',note='Recruiter guide for the smallest group of companies in it, with sales of 2 to 10 billion rupees, lowest values.')
if __name__=='__main__': us(); india()
