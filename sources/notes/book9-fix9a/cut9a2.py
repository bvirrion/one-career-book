"""Fixer 9A: second round, so that no measure box breaks over two pages. Run once."""
import re
C={'trader':['Middle office.@Where it leads'],'risk-manager':['Supervision.@Where it leads'],'loan-officer':['Netherlands.@How selective'],
'credit-analyst':['Indonesia.@How selective'],'financial-crime-analyst':['France.@How selective','United States.@How selective'],
'institutional-salesperson':['Without a degree.@How selective'],'credit-rating-analyst':['India.@How selective'],'investor-relations-manager':['United States.@How selective']}
for s,ps in C.items():
    p=f'parts/book9/careers/{s}.tex'; t=open(p).read()
    for q in ps:
        h,_,sec=q.partition('@'); a=t.index('\\section{'+sec)
        m=re.compile(r'\\paragraph\{'+re.escape(h)+r'\}.*?% ledger:[^\n]*\n\n?',re.S).search(t,a)
        assert m and m[0].count('\\paragraph')==1,(s,q)
        print(s,m[0][:400]); t=t[:m.start()]+t[m.end():]
    open(p,'w').write(t)
def rep(s,a,b):
    p=f'parts/book9/careers/{s}.tex'; t=open(p).read(); print(s,t.count(a)) if t.count(a)!=1 else open(p,'w').write(t.replace(a,b))
rep('credit-rating-analyst',' Experience with written credit proposals was an advantage.','')
rep('risk-manager',' In European banks the risk department can have a veto over loans.% ledger: riskman:fr-cm, finacre:eu-comm','% ledger: riskman:fr-cm')
for s in ('financial-planner','branch-manager','anti-money-laundering-analyst','equity-research-analyst'):
    rep(s,'\\section{Pay by experience}','\\Needspace*{0.36\\textheight}\n\\section{Pay by experience}')
