"""Closing of Book 9: Related careers get \\cref (own book) or (Book N)."""
import re,glob,os
own={};book={};b=None
norm=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('-',' ')).strip()
for l in open('CAREER_LIST.md',encoding='utf8'):
    m=re.match(r'## Book (\d+):',l)
    if m:b=int(m[1]);continue
    if l.startswith('## '):b=None
    if b and l.startswith('- '):book[norm(re.sub(r'\s*\*\(.*','',l[2:]))]=b
C='parts/book9/careers/'
for f in glob.glob(C+'*.tex'):
    own[norm(re.search(r'\\chapter\{(.*?)\}',open(f).read())[1])]=(os.path.basename(f)[:-4],re.search(r'\\chapter\{(.*?)\}',open(f).read())[1])
REN={'financial adviser':'Financial planner','insurance adviser':'Insurance broker','risk analyst':'Risk manager','market risk analyst':'Risk manager',
 'retail manager':'Store manager','police detective':'Detective','lawyer':'Trial lawyer','debt adviser':'Loan officer'}
TXT={('financial-planner','insurance adviser'):'compares insurance for the risks that a plan has found.',
 ('mortgage-underwriter','debt adviser'):'meets borrowers and lends for other purposes too.',
 ('bank-teller','cashier'):'takes payments in a shop.',('bank-teller','bookkeeper'):'records the payments and receipts of a firm.'}
DROP={('claims-handler','vehicle damage assessor')}
ADD={ # careers of the other half that name the career in question
'mortgage-adviser':[('mortgage-underwriter','decides at the lender on the application that the adviser has filed')],
'loan-officer':[('mortgage-underwriter','decides on applications for home loans only, without meeting the borrower')],
'financial-crime-analyst':[('fraud-investigator','examines false claims and payments, often for an insurer')],
'anti-money-laundering-analyst':[('regulatory-reporting-analyst','prepares the figures that the supervisor asks for'),('fraud-investigator','examines false claims and payments')],
'real-estate-investment-analyst':[('property-valuer','estimates what a building is worth')],
'portfolio-manager':[('fund-administrator','calculates the value of the fund every day')],
'trader':[('product-controller','checks the daily result of the desk')],
'risk-manager':[('regulatory-reporting-analyst','sends the figures on risk to the supervisor'),('internal-auditor','checks whether controls work')],
'investment-analyst':[('financial-analyst','studies the figures of the own company')],
'equity-research-analyst':[('financial-analyst','works on the figures inside a company')],
'credit-analyst':[('credit-controller','follows the unpaid invoices of a firm')],
'stockbroker':[('settlements-analyst','makes sure that each trade is delivered and paid')],
'sales-trader':[('settlements-analyst','makes sure that each trade is delivered and paid')],
'institutional-salesperson':[('reinsurance-broker','places the risks of insurers with reinsurers')],
'financial-planner':[('tax-adviser','advises on returns and tax law'),('insurance-agent','sells the policies of one insurer')],
'personal-banker':[('insurance-agent','sells the policies of an insurer')],
'private-banker':[('tax-adviser','advises on the tax of the same families')],
'investor-relations-manager':[('chief-financial-officer','leads the finance department and presents the results')],
'investment-banker':[('chief-financial-officer','is the usual partner on the side of the company')],
'mergers-and-acquisitions-analyst':[('forensic-accountant','examines accounts for fraud and disputes'),('financial-analyst','studies results inside one company')],
'private-equity-associate':[('financial-controller','answers for the accounts of a company that the fund owns')],
'esg-analyst':[('external-auditor','checks yearly accounts')],
'central-banker':[('regulatory-reporting-analyst','prepares the reports of a bank for its supervisor')],
'trade-finance-specialist':[('treasury-analyst','follows the cash and loans of a company')],
'branch-manager':[],'relationship-manager':[('treasury-analyst','is the usual contact inside the customer firm')],
'bank-teller':[('accounts-clerk','records invoices and payments')],
'fixed-income-analyst':[('treasury-analyst','raises and invests the money of one company')],
'credit-rating-analyst':[('regulatory-reporting-analyst','prepares reports on the risks of a bank')],
}
slugname={v[0]:v[1] for v in own.values()}
for f in sorted(glob.glob(C+'*.tex')):
    s=os.path.basename(f)[:-4];t=open(f,encoding='utf8').read();i=t.rfind(r'\section{Related careers}');h,r=t[:i],t[i:]
    out=[]
    for l in r.split('\n'):
        m=re.match(r'\\item \\textbf\{(.*?)\}(?: \((.*?)\))?: ?(.*)$',l)
        if not m: 
            if l.startswith('\\end{itemize}'):
                for a,x in ADD.get(s,[]):
                    if 'ch:%s}'%a not in '\n'.join(out): out.append(r'\item \textbf{%s} (\cref{ch:%s}): %s.'%(slugname[a],a,x))
            out.append(l);continue
        n,ref,x=m.groups();k=norm(n)
        if (s,k) in DROP: continue
        x=TXT.get((s,k),x)
        if k in REN:n=REN[k];k=norm(n)
        if k in own: ref=r'\cref{ch:%s}'%own[k][0];n=own[k][1]
        elif k in book: ref='Book %d'%book[k]
        else: print('??',s,n)
        out.append(r'\item \textbf{%s} (%s): %s'%(n,ref,x))
    open(f,'w',encoding='utf8').write(h+'\n'.join(out))
