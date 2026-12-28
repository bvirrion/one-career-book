"""Hours of the working day in one form ("8.30."), chapters of half A. Done once."""
import re
T='''anti-money-laundering-analyst 9.00 9.30 11.30 12.30 13.00 16.00
bank-teller 8.30 9.00 12.00 14.00 17.00
branch-manager 8.00 9.30 12.00 14.00 17.00
central-banker 9.00 11.00 13.30 16.00 -
credit-analyst 8.30 10.30 13.00 15.00 16.30
credit-rating-analyst 9.00 11.00 14.00 16.00 17.30
equity-research-analyst 7.30 9.00 13.30 16.00 -
esg-analyst 9.00 11.00 13.30 15.30 17.00
financial-crime-analyst 8.00 8.30 12.30 16.30
financial-planner 9.00 10.30 13.30 16.00 18.30
fixed-income-analyst 8.30 10.30 12.00 14.00 16.30
institutional-salesperson 7.30 9.00 12.00 14.30 17.30
investment-analyst 8.00 9.30 12.00 14.00 17.00
investment-banker 9.00 11.00 14.00 16.30 20.00
investor-relations-manager 9.00 11.00 14.00 16.00 17.30
loan-officer 8.30 9.30 12.00 14.00 17.00
mergers-and-acquisitions-analyst 9.00 11.00 13.30 16.00 19.30
mortgage-adviser 9.30 11.00 13.30 16.00 19.00
personal-banker 9.00 10.00 12.00 14.00 16.30
portfolio-manager 8.00 9.30 12.00 14.30 17.30
private-banker 8.30 10.30 13.30 15.30 18.30
private-equity-associate 9.00 11.00 13.30 16.00 18.30
real-estate-investment-analyst 9.00 11.00 14.00 15.30 17.00
relationship-manager 8.30 10.30 13.30 15.30 17.00
risk-manager 8.30 11.00 13.30 15.30 17.00
sales-trader 7.00 8.00 12.00 14.00 16.30
stockbroker 7.00 8.00 11.00 14.00 16.30
trade-finance-specialist 8.30 10.30 13.30 16.00
trader 7.30 9.00 11.00 14.00 17.30
venture-capitalist 9.00 11.00 13.30 16.00 18.30'''
for l in T.split('\n'):
    s,*h=l.split();p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read()
    a=t.index('\\section{A working day}');b=t.index('\\section{Routes',a);d=t[a:b]
    ps=re.findall(r'\\paragraph\{[^}]*\}',d)
    if len(ps)!=len(h): print('!!',s,len(ps),len(h));continue
    it=iter(h)
    def r(m):
        x=next(it);return m[0] if x=='-' else '\\paragraph{%s.}'%x
    d=re.sub(r'\\paragraph\{[^}]*\}',r,d);open(p,'w',encoding='utf8').write(t[:a]+d+t[b:])
