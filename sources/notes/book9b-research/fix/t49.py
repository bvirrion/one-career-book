from ns import *
# --- tasks of three more American occupations, in this half's own shared ledger
p=R+'sources/ledger/study-9b-method.md'; t=open(p,encoding='utf8').read()
if 'finmeth:trea-t1' not in t:
    t=t.replace('\n## Rows',"| US-ONET-FA | O*NET OnLine, details report 13-2051.00, Financial and Investment Analysts | https://www.onetonline.org/link/details/13-2051.00 |\n| US-ONET-TC | O*NET OnLine, details report 11-3031.01, Treasurers and Controllers | https://www.onetonline.org/link/details/11-3031.01 |\n| US-ONET-FM | O*NET OnLine, details report 11-3031.00, Financial Managers | https://www.onetonline.org/link/details/11-3031.00 |\n\n## Rows",1).replace('|\n\n| US-ONET-FA','|\n| US-ONET-FA')
    t=t.rstrip('\n')+"""
| finmeth:fana-t1 | United States, financial and investment analysts, tasks among 26: use financial models to assess the effect of transactions; forecast business conditions from financial information; prepare plans of action for investment; analyse companies in financial difficulties and recommend remedies; draw charts; present reports; evaluate needs for capital; purchase investments for companies | list | text | US-ONET-FA | 2026-12-24 |
| finmeth:trea-t1 | United States, treasurers and controllers, tasks 1--13 in order of importance: monitor cash flow and reserves; evaluate needs for funds and the investment of surpluses; keep relations with banks, insurers and external accountants; delegate authority for receipts, payments and custody of funds; authorise payments under the rules; advise management on financial aims; direct planning, budgeting and investment; prepare statements, forecasts and yearly budgets; develop internal controls; make deposits; analyse operations; keep up with policies and accounting standards; assess the staff and recommend promotions and dismissals | list | text | US-ONET-TC | 2026-12-24 |
| finmeth:trea-t2 | United States, treasurers and controllers, further tasks: prepare tax returns or the figures for them; supervise staff for reports, accounts, billing, collection, payroll and budgets; payroll deductions; insurance and benefits of employees; audits of the accounts; advice to other departments; depreciation rates and advice on the purchase, lease or sale of assets; training of staff; reduction of currency risks | list | text | US-ONET-TC | 2026-12-24 |
| finmeth:fmgr-t1 | United States, financial managers, tasks among 17: oversee the flow of cash; direct the staff of branches or departments; recruit; evaluate costs to plan budgets; communicate with shareholders and other investors or raise capital; prepare reports required by law or by the board; evaluate reporting systems and recommend changes; prepare reports on operations and risks | list | text | US-ONET-FM | 2026-12-24 |
"""
    open(p,'w',encoding='utf8').write(t)
s='financial-analyst'
cut(s,'In a port.'); cut(s,'In a city.'); cut(s,'At a water agency.')
para(s,'What a model does.','A model is a spreadsheet in which the assumptions stand apart from the calculation. The analyst changes one assumption, such as a price, and reads the effect on income and cash. American analysts use such models to judge a purchase, a loan or a new market before the managers decide.','finmeth:fana-t1, finaanal:br-task',before='In an airline.')
para(s,'Loans and capital.','Large projects need money from outside. The analyst estimates how much capital is needed and when, and prepares the figures for the lenders. When a customer or a subsidiary is in financial difficulties, the analyst looks for the causes and proposes remedies.','finmeth:fana-t1',before='In a transport company.')
p2=path(s); t=open(p2,encoding='utf8').read(); a=t.index('\\paragraph{9.00.}'); b=t.index('\\section{Routes in}')
t=t[:a]+r"""\paragraph{9.00.} The company thinks about buying electric vans. The financial analyst asks the garage for the prices, the length of use
and the repair costs of the old vans. % ledger: finaanal:br-task

\paragraph{10.30.} The savings on fuel are spread over eight years in a spreadsheet. The analyst works out after how many years the vans
have paid for themselves and what the return is. % ledger: finaanal:br-task, finmeth:fana-t1

\paragraph{12.00.} The bank needs figures for a loan. The analyst puts together the results of three years, the debts and a forecast of
the cash that will be available for repayment. % ledger: finmeth:fana-t1

\paragraph{14.00.} The sales department asks what a price cut of 5~\% would do. The analyst tries three assumptions about the number of
new customers and sends back a small table. % ledger: finmeth:fana-t1, finaanal:acca-day

\paragraph{15.30.} The assumptions behind the vans are changed one by one. The result depends mostly on the price of electricity, and this
is noted in the report. % ledger: finmeth:fana-t1

\paragraph{16.30.} Three charts are prepared for the managers who will decide. The analyst writes the main result above each
of them. % ledger: finaanal:nl-klmtask, finaanal:acca-day

"""+t[b:]; open(p2,'w',encoding='utf8').write(t)
S(s,"Las Vegas asks for one year of experience in finance, and a large port for four years of financial analysis.","No special licence is needed for analysts inside a company.")
S(s,"Most posts are in the Paris region.","")
S(s,"\\item \\textbf{Office and screen.} The water agency describes the post as desk work with visits to other sites for meetings.","")
S(s,"A large American port pays its third grade \\usd{50.27} to \\usd{67.36} an hour.","Younger colleagues are trained and guided as well.")
S(s,"The water agency near Los Angeles offers \\usd{121285} to \\usd{130624}.","")
S(s,"After ten to fifteen years the same guide gives \\inr{5000000} to \\inr{9000000}.","After ten to fifteen years the same guide gives \\inr{5000000} to \\inr{9000000}. No open figure for ordinary analysts in Indian companies was found.")
S(s,"The London School of Economics received 2,849 applications for its course in accounting and finance in 2025. It admitted 156 students, which means about 18 applications for each place.","The London School of Economics receives about 18 applications for each place in accounting and finance.")
S(s,"In the first three quarters of 2026 the CPA paper on financial accounting was passed by 43.54~\\% of the candidates. For business analysis, a paper of their choice, the rate was 43.88~\\%.","The CPA paper on business analysis, which candidates may choose, was passed by 43.88~\\% in the first three quarters of 2026.")
S(s,"The course in finance and accounting at Carlos III in Madrid needed 11.043 of 14 points in 2025. At the Universidad Autónoma the course in economics and finance needed 10.905.","The course in finance and accounting at Carlos III in Madrid needed 11.043 of 14 points in 2025.")
swap(s,['finaanal:us-lb','finaanal:us-lbtask','finaanal:us-lbreq','finaanal:us-lv','finaanal:us-lvtask','finaanal:us-scv'],['finmeth:fana-t1'])
s='treasury-analyst'
S(s,"does this work (\\cref{ch:chartered-accountant}).","does this work (\\cref{ch:financial-controller}).")
S(s,"\\paragraph{Cities.} Public bodies have treasuries as well. The analyst in Oakland compares the bank statements with the books every day and follows the income from property tax. In Mesquite the analyst enters investments, compares bids and makes sure that the city's debts are paid on time.","\\paragraph{Spare cash and reserves.} When money is left for a time, it is invested for a fixed period or used to repay a loan early. The treasury keeps a reserve and checks that rules and contracts are respected. The rules of the company say who may order a payment and who keeps the securities.")
cite(s,"The rules of the company say who may order","finmeth:trea-t1","treaana:fr-cidj")
S(s,"Cities ask for a degree in finance, accounting or economics. Nashville asks for no experience, while Oakland asks for two years and Victorville for three.","The statistics count treasury analysts with financial analysts. A bachelor's degree is the usual entry.")
cite(s,"A bachelor's degree is the usual entry","bls:financial-analysts")
S(s,"The accounting course of Universitas Indonesia had 2,683 applicants for 91 places in the national test, which is 3.39~\\%.","The accounting course of Universitas Indonesia admits about 3~\\% of its applicants in the national test.")
S(s,"Nashville pays \\usd{68930} a year for a first post. Oakland pays \\usd{91731} to \\usd{112630} and Victorville \\usd{114731} to \\usd{139456}. The two Californian cities ask for experience.","No national figure exists for treasury analysts alone. Among financial and investment analysts the lowest tenth earned less than \\usd{63720} in 2025, and half earned more than \\usd{102740}.")
cite(s,"No national figure exists for treasury","treaana:us-onet")
S(s,"The head of treasury of a chemicals group earns \\eur{110000} to \\eur{150000} a year.","")
S(s,"At dsm-firmenich the post includes a worldwide team.","The Dutch group dsm-firmenich offered \\eur{110000} to \\eur{150000} a year for this post, which includes a worldwide team.")
S(s,"Mesquite states 8 to 17.","")
cut(s,'Work for a city.')
swap(s,['treaana:us-oak','treaana:us-mesq','treaana:us-nash','treaana:us-vic'],['finmeth:trea-t1'])
s='financial-controller'
cut(s,'A city.'); cut(s,'A large city.')
para(s,'The department.','The controller assigns the tasks of the accounts staff and assesses their work. In many organisations the teams for payroll, supplier bills, billing and collection belong to the department as well. The controller writes the rules for budgets, credit and payments and advises other departments on them.','finmeth:trea-t1, finmeth:trea-t2',before='The audit.')
S(s,"Coachella asks for a degree and five years of work, three of them as a supervisor. Cape Coral asks for seven years, five of them as a supervisor. The title of certified public accountant is an advantage.","The statistics count controllers with financial managers. A bachelor's degree and about five years of work in accounting, finance or a similar field are the usual conditions.")
cite(s,"A bachelor's degree and about five years of work","bls:financial-managers")
cutitem(s,'Leave.')
S(s,"The controller of Anaheim earns \\usd{141736} to \\usd{212604} a year. Punta Gorda, a much smaller city, pays \\usd{91811} to \\usd{146890}. Half of all financial managers in the country earn more than \\usd{166570}.","Half of all financial managers earned more than \\usd{166570} in 2025, and the lowest tenth less than \\usd{94310}. The group includes heads of finance and managers of bank branches.")
cite(s,"The group includes heads of finance","finacon:us-onet")
S(s,"It was passed by 43.54~\\% in the first three quarters of 2026. The paper on auditing was passed by 50.03~\\%.","It was passed by 43.54~\\% in the first three quarters of 2026.")
S(s,"In 2025 the higher accounting diploma was passed by 2,681 of 7,498 candidates with marks in all papers. In all, 17,281 people had registered for at least one paper of the examination.","For the higher accounting diploma 17,281 people registered for at least one paper in 2025. About a third of those with marks in all papers passed.")
S(s,"In the national test Universitas Indonesia had 2,683 applicants for 91 places in accounting. Its own test had 2,397 for 46 further places. Both tests together filled 137 places.","The two entrance tests of Universitas Indonesia together fill 137 places in accounting a year, and each has more than 2,000 applicants.")
S(s,"In May 2026 both groups of the Final were taken at once by 23,776 candidates, and 14.07\\,\\% of them passed. A practical training of two years also belongs to the title.","A practical training of two years also belongs to the title.")
swap(s,['finacon:us-pg','finacon:us-cc','finacon:us-coa','finacon:us-ana'],['finacon:uk-more'])
s='chief-financial-officer'
S(s,"If the post becomes empty, it must be filled within six months. For listed companies the supervisor of the stock exchanges proposed three months in 2023.","The rule covers listed companies and larger public ones. If the post becomes empty, it must be filled within six months. For listed companies the supervisor of the stock exchanges has shortened this to three months, or six where an authority has to approve the choice.")
led(s,'chieoff:in-law','India, Companies Act 2013, section 203: listed companies and larger public companies must have a full-time company secretary, chief financial officer and chief executive or managing director; an empty post is filled within six months',6,'months','IN-CA203')
ns(s,'IN-LODR26A','India, SEBI listing regulations, regulation 26A, text as in force on 31 August 2026','https://ca2013.com/lodr-regulation-26/')
led(s,'chieoff:in-lodr','India, listed companies: an empty post of chief financial officer is filled within three months at the latest; within six months where the approval of an authority is needed','3; 6','months','IN-LODR26A')
cite(s,"For listed companies the supervisor of the stock exchanges has shortened","chieoff:in-lodr")
cut(s,'A city.'); cut(s,'A county.')
para(s,'Raising money.','A company that grows needs capital from banks, shareholders or the bond market. The CFO decides which of them is asked, explains the results to them and negotiates the conditions. Afterwards lenders and owners receive regular reports.','chieoff:uk-role, chieoff:uk-resp, chieoff:fr-cidj, finmeth:fmgr-t1',before='An industrial company.')
para(s,'In a public body.','Cities, hospitals and universities also have a head of finance. This person plans the budget and explains the figures to elected members or a board. At the Leeds hospitals a finance director for operations reports to the deputy chief finance officer and must have an accountancy title.','chieoff:uk-leeds, finmeth:trea-t1',before='Health care.')
S(s,"\\paragraph{Public bodies.} American cities and counties ask for a degree and six to ten years of experience in public finance. Delray Beach wants five years as finance director or assistant director.","")
cutitem(s,'Residence.')
S(s,"The public utility of Jefferson County pays \\usd{184400} to \\usd{267400}. Half","Half")
S(s,"and half of all financial managers more than \\usd{166570}.","and half of all financial managers more than \\usd{166570}. The table uses the financial managers, since no national figure exists for CFOs alone.")
swap(s,['chieoff:us-jeff','chieoff:us-ws','chieoff:us-del','chieoff:us-des','chieoff:us-spr'],['finmeth:fmgr-t1'])
s='accounts-payable-clerk'
led(s,'accocler:uk-two','United Kingdom, advice of the Home Office: nobody should both approve and pay an invoice; invoices and payments are reconciled regularly; some firms check the account of a new supplier again','rule','text',re.search(r'\| accocler:uk-two \|.*?\| ([A-Z0-9-]+) \| 20',open(lp(s)).read())[1])
S(s,"Nobody should approve an invoice and pay it as well. The Home Office recommends this rule to every business. Some firms also wait 14 or 30 days before they accept the account of a new supplier.","The Home Office recommends that nobody should both approve an invoice and pay it. Some firms check the account of a new supplier again before the first payment. Invoices and payments are compared with each other regularly.")
S(s,"In the United States the clerk prepares yearly forms about the suppliers for the tax office.","")
S(s,"Webb County in Texas asks for a high school diploma and three years in the field, or for a degree. The District of Columbia accepts two years of office work. At the Mexican border the clerk also speaks Spanish with suppliers.","The usual entry is some college courses, and the employer trains the clerk for a few months. In the American survey a high school diploma is the most frequent answer, and few employers ask for a bachelor's degree.")
cite(s,"The usual entry is some college courses","bls:bookkeeping-accounting-and-auditing-clerks","finonet:book-edu")
cut(s,'Portugal.')
para(s,'Portugal.','Specialists in shared service centres earn \\eur{25000} to \\eur{31000} a year in Lisbon. In Porto the range is \\eur{23000} to \\eur{30000}.','accocler:pt-guide',after='India.')
S(s,"Employers choose from the applications, and the first ones can have an advantage.","Employers choose from the applications by experience and by knowledge of the software.")
cut(s,'California.')
S(s,"Rotterdam and Haarlem allow part of the week at home. The Military Department of Louisiana does not.","Rotterdam and Haarlem allow part of the week at home.")
S(s,"Dutch cities offer 28 to 36 hours a week. Haarlem requires its clerk on Fridays.","Dutch cities offer 28 to 36 hours a week.")
S(s,"\\item \\textbf{Rhythm.} St. Lucie County pays its suppliers once a week, closes finished orders every quarter and closes the books at the end of the year.","\\item \\textbf{Rhythm.} Invoices arrive every day, and payments leave on fixed days. Days are longer at the end of the financial year and during audits.")
cite(s,"Days are longer at the end of the financial year","finacc:us-work")
cutitem(s,'Emergencies.')
S(s,"In St. Lucie County this person leads the team, writes the procedures and watches the dates.","The leader of the team also keeps the register of suppliers in order.")
S(s,"The District of Columbia pays \\usd{51458} to \\usd{72721} a year for the supplier accounts of its police. In Webb County the pay is \\usd{19.16} to \\usd{20.14} an hour.","The national figures cover all bookkeeping, accounting and auditing clerks. Half of them earned more than \\usd{50670} in 2025, and a quarter more than \\usd{61470}.")
cite(s,"The national figures cover all bookkeeping","accocler:us-onet")
S(s,"A clerk in a public bank starts at \\inr{24050} a month.","A clerk with a degree in a public bank starts at about \\inr{46000} a month in Mumbai, allowances included.")
cite(s,"A clerk with a degree in a public bank","finmeth:in-clerk")
swap(s,['accocler:us-stl','accocler:us-dc','accocler:us-webb','accocler:us-webby','accocler:us-sun','accocler:us-la'],['accocler:uk-roles'])
s='corporate-tax-manager'
ns(s,'EU-MIN15','European Commission, minimum corporate taxation','https://taxation-customs.ec.europa.eu/taxation/business-taxation/minimum-corporate-taxation_en')
led(s,'corpman:eu-min15','European Union: minimum rate of 15 % for groups with yearly sales above 750 million euros and a parent or subsidiary in a member state; the difference is charged as a top-up tax; follows an international agreement','15; 750','%; million EUR','EU-MIN15')
S(s,"Groups with sales of more than 750 million euros must pay at least 15~\\% on their profits in each country. If a country taxes less, the difference is collected elsewhere. The tax department has to calculate the rate for every country.","An international agreement sets a minimum tax of 15~\\% on the profits of large groups in each country. It applies where a state has put it into law, among others in the European Union and the United Kingdom. There it covers groups with sales above 750 million euros. If a country taxes less, the difference is charged as a top-up tax, so the rate is calculated for every country.")
cite(s,"There it covers groups with sales","corpman:eu-min15")
S(s,"In London a manager earns \\gbp{60000} to \\gbp{90000} inside a company and a head of tax \\gbp{120000} to \\gbp{200000}. Between the two stands the senior manager with \\gbp{85000} to \\gbp{130000}.","In London a manager earns \\gbp{60000} to \\gbp{90000} inside a company. A senior manager receives \\gbp{85000} to \\gbp{130000}.")
S(s,"The head of tax in Maastricht receives \\eur{110000} to \\eur{150000} a year.","")
S(s,"London guides show pay of up to \\gbp{200000}.","In London the pay is \\gbp{120000} to \\gbp{200000}, and a Dutch group offered \\eur{110000} to \\eur{150000} for the post in Maastricht.")
cite(s,"for the post in Maastricht","corpman:nl-dsm")
S(s,"DocuSign offers \\usd{131900} to \\usd{254350} a year and shares. The amount depends on the place where the manager lives.","The national figures cover all financial managers. The software company DocuSign offers \\usd{131900} to \\usd{254350} a year and shares to a manager with at least twelve years in company tax.")
S(s,"The compulsory CPA paper on tax and business law was passed by 66.32~\\% of the candidates in the first three quarters of 2026.","The compulsory CPA paper on tax and business law has the highest pass rate of the three core papers, 66.32~\\% in the first three quarters of 2026.")
S(s,"The accounting diploma DCG comes before the higher diploma. In 2026 more than 25,000 people registered for at least one paper, and 4,239 took the diploma.","The accounting diploma DCG comes before the higher diploma. In 2026 it was taken by 4,239 people.")
S(s,"The course in finance and accounting required 11.043 of 14 points in 2025. The course","The course",0)
