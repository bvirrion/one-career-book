from ns import *
def mvup(s,n):
    """move the first n country paragraphs of the pay section before the box, and keep the box in one piece"""
    p=path(s); t=open(p,encoding='utf8').read(); a=t.index('\\begin{measure}'); b=t.index('\\end{measure}')
    if 'Needspace' in t[a-60:a] or 'needspace' in t[a-60:a]: print('already',s); return
    c=t.index('\\section',b); body=t[b:c]; P=[m for m in re.finditer(r'\\paragraph\{.*?\n(?=\n)\n',body,re.S)][:n]
    mv=''.join(m[0] for m in P)
    for m in reversed(P): body=body[:m.start()]+body[m.end():]
    t=t[:a]+mv+'\\needspace{15\\baselineskip}\n'+t[a:b]+body+t[c:]; open(p,'w',encoding='utf8').write(t); print(s,[m[0][:28] for m in P])
if __name__=='__main__':
    for s,n in {'fund-administrator':1,'bookkeeper':1,'payroll-administrator':1,'credit-controller':2,'external-auditor':1,'internal-auditor':2,'financial-controller':1,'insurance-broker':1,'claims-handler':1,'property-valuer':2,'reinsurance-broker':1}.items(): mvup(s,n)
    s='settlements-analyst'
    S(s,"Netherlands and Portugal: agreements of the banks, at scales that this book assumed; the Portuguese figures are lowest pay.","Netherlands and Portugal: agreements of the banks, at scales assumed here.")
    s='pension-administrator'
    cutitem(s,'Yearly tasks.'); cutitem(s,'Difficult cases.'); cut(s,'Financial adviser.'); cutitem(s,'Complaints.')
    s='regulatory-reporting-analyst'
    cut(s,'Advice on new products.'); cutitem(s,'New tools.'); cutitem(s,'Changing tables.'); cut(s,'Higher grades in London.'); cutitem(s,'Documentation.')
    s='it-auditor'
    cutitem(s,'Teams.'); cutitem(s,'Work from home.')
    S(s," All of them need the ability to explain technical matters to people without technical training.","")
    S(s,"At UWV a full week has 38 hours.","At UWV a full week has 38 hours, partly at home.")
    s='tax-adviser'
    cutitem(s,'Changing rules.'); cutitem(s,'Travel.'); cutitem(s,'Study at night.')
    S(s,"The work is confidential, since advisers see the income and the estate plans of their clients.","Advisers see the income and the estate plans of their clients.")
    s='forensic-accountant'
    cutitem(s,'Sensitive cases.'); cutitem(s,'Home office.'); cut(s,'Other work against fraud.')
    S(s," The same guide names work with the police and with lawyers, and evidence given in court, among the tasks.","")
    S(s,"Accountants with experience and a network can open their own firm. Courts, insurers and solicitors are typical clients.","Accountants with experience and a network can open their own firm.")
    s='accounts-payable-clerk'
    cut(s,'Buying.'); cutitem(s,'Home.'); cutitem(s,'Contacts.')
    S(s,"Dutch cities offer 28 to 36 hours a week.","Dutch cities offer 28 to 36 hours a week, partly at home.")
    S(s," and a quarter more than \\usd{61470}.","." ,0)
    cut(s,'Manager.')
    s='corporate-tax-manager'
    cut(s,'Advice.'); cut(s,'Finance.'); cutitem(s,'Contacts.'); cutitem(s,'Home.')
    s='mortgage-underwriter'
    cut(s,'Loans to firms.'); cutitem(s,'Decisions.'); cutitem(s,'Few visits.'); cutitem(s,'Alert to fraud.'); cutitem(s,'Pace.')
