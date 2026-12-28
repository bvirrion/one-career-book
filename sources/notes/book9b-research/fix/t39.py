from ns import *
s='payroll-administrator'
ns(s,'UK-GOV-DEDUCT','GOV.UK, Make debt deductions from an employee\'s pay','https://www.gov.uk/debt-deductions-from-employee-pay')
ns(s,'UK-GOV-CMS','GOV.UK, Make child maintenance deductions from an employee\'s pay','https://www.gov.uk/child-maintenance-for-employers')
led(s,'payradm:uk-deduct','United Kingdom: an employer must deduct from the wages what a court orders, for unpaid maintenance or a judgment on a debt; amount worked out for each payday and paid to the court until the debt is paid off','rule','text','UK-GOV-DEDUCT')
led(s,'payradm:uk-cms','United Kingdom: the Child Maintenance Service can order an employer to deduct child maintenance from the pay of an employee; a fine of 500 for each missed payment',500,'GBP','UK-GOV-CMS')
S(s,"Some deductions are ordered by others. A court may order that a part of the wage goes to a creditor, which is called a garnishment, or to the support of a child.","Some deductions are ordered by others. In the United Kingdom a court may order an employer to pay part of the wages to a creditor, and a public service may order deductions for the support of a child. American offices call such a deduction a garnishment.")
cite(s,"American offices call such","payradm:uk-deduct","payradm:uk-cms")
S(s,"A court order for child support is entered","An order for child support is entered")
t=open(path(s)).read(); t=t.replace("files the order. % ledger: payradm:us-ham","files the order. % ledger: payradm:uk-cms"); open(path(s),'w').write(t)
row(s,0,'United States',('high school diploma or a bachelor & 0 to 4 years & the employer\'s choice','finonet:payr-edu, scideg:us-wisc'))
row(s,1,'United States',('Training at work & --','finonet:payr-edu'))
s='credit-controller'
row(s,0,'United States',('high school diploma & \\nodata{} & the employer\'s choice','finonet:coll-edu'))
row(s,1,'United States',('Training at work & --','finonet:coll-edu'))
s='bookkeeper'
cutitem(s,'Part-time posts.')
S(s,"Office hours, in some posts part time; longer","Office hours; longer")
