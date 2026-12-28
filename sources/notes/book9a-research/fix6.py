"""Stint 3: enable.green out of venture-capitalist, esg-analyst and the shared ledger; magnet.me out of esg-analyst."""
import re
def rd(p): return open(p,encoding='utf8').read()
def wr(p,t): open(p,'w',encoding='utf8').write(t)
# --- venture capitalist
p='parts/book9/careers/venture-capitalist.tex'; L=rd(p).split('\n')
def sub(start,new):
    k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(start,len(k)); L[k[0]]=new
sub(r'\glance{The job}',r'\glance{The job}{Buys shares in young firms for a fund and helps the founders to make them grow.}% ledger: ventcap:us-sdc, ventcap:nl-fun, finainv:nl-inlj')
sub(r'\glance{Route in}',r'\glance{Route in}{A degree in finance, economics or a technical subject, then work in a fund, a technical firm or consulting.}% ledger: finainv:nl-rom, finainv:nl-inl, finainv:uk-bbf')
sub(r'\glance{Licence}',r'\glance{Licence}{None named in the job texts; managers of such funds need a certificate in Brazil.}% ledger: finainv:nl-inl, ventcap:us-wmuq, finainv:br-cga')
sub(r'\glance{Status}',r'\glance{Status}{Employee of a fund manager or of a public investor.}% ledger: ventcap:us-sdc, finainv:uk-bbe')
sub('A venture capitalist invests',r'A venture capitalist invests the money of a fund in young firms with new products. In return the fund receives shares, which it sells years later if the firm succeeds.% ledger: ventcap:us-sdc, finainv:uk-vcexit')
sub(r'\item \textbf{Search:}',r'\item \textbf{Search:} young firms and their founders.% ledger: ventcap:us-sdc, ventcap:nl-fun')
sub(r'\item \textbf{Judge:}',r'\item \textbf{Judge:} team, market, product and accounts.% ledger: ventcap:us-sdc, ventcap:us-wmu')
sub(r'\item \textbf{Support:}',r'\item \textbf{Support:} strategy, contacts and the next stage.% ledger: ventcap:nl-fun')
sub(r'\item \textbf{Report:}',r'\item \textbf{Report:} value and progress of each firm.% ledger: ventcap:nl-fun, finainv:uk-bbe')
sub(r'\paragraph{Finding firms.}',r"\paragraph{Finding firms.} A fund from Toronto wants its associate in California to spend the time among founders, engineers and other investors and to bring back promising firms. Start-up events and conferences are part of this. Public funds also judge complete proposals and pitch meetings in a fixed procedure.% ledger: ventcap:us-sdc, finainv:uk-bbf")
sub(r'\paragraph{Judging a firm.}',r"\paragraph{Judging a firm.} The investor studies the founders and their team, the size of the market and the competitors. At an American university fund the assessment joins scientific, technical, clinical and financial questions. In fields such as photonics or biotechnology experts are asked for their opinion.% ledger: ventcap:us-sdc, ventcap:us-wmu, finainv:nl-inlj")
sub(r'\paragraph{The committee.}',r"\paragraph{The committee.} The investor writes a proposal, and the investment committee of the fund decides. A regional investor in the Netherlands makes the investment manager responsible for guiding the committee to a well-founded decision. At a public British bank the same procedure applies to proposals from funds.% ledger: ventcap:nl-fun, finainv:uk-bbf")
sub(r'\paragraph{After the investment.}',r"\paragraph{After the investment.} The investor follows the results, advises the firm on strategy and governance and connects it with people who can help it to reach the next stage. The value of each holding is worked out again and again. At the British Business Bank a report follows every quarter.% ledger: ventcap:nl-fun, finainv:uk-bbe, finainv:uk-bbv")
sub(r'\paragraph{Morning.}',r'\paragraph{Morning.} The venture capitalist reads proposals from founders and news from the chosen field of technology. Two firms are invited for a first talk, the others receive an answer.% ledger: ventcap:us-sdc, finainv:uk-bbf')
sub(r'\paragraph{Late morning.}',r'\paragraph{Late morning.} Three founders present their firm on a screen. The investor asks about customers, competitors, the technology and the size of the market.% ledger: ventcap:us-sdc, finainv:uk-bbf')
sub(r'\paragraph{Early afternoon.}',r'\paragraph{Early afternoon.} A meeting with a firm in the portfolio follows. Sales are behind the plan, and the investor and the managers discuss how the strategy should change.% ledger: ventcap:nl-fun, finainv:fr-inv')
sub(r'\paragraph{Late afternoon.}',r'\paragraph{Late afternoon.} The proposal for an investment is written for the committee. It names the value of the firm, the conditions of the contract and the main risks.% ledger: ventcap:nl-fun, finainv:uk-bbe')
sub(r'\paragraph{Evening.}',r'\paragraph{Evening.} Young firms present themselves to investors at an event. The venture capitalist talks with founders and with colleagues from other funds, who may invest in the same firm.% ledger: ventcap:us-sdc, ventcap:us-wmu')
sub('Funds are small, and there is no',r'The job texts name no single training for the post. They ask for a degree in finance or in a technical subject and for some years in a fund, a technical field, banking or consulting.% ledger: finainv:nl-rom, finainv:nl-inl, finainv:uk-bbf, ventcap:us-wmuq')
for i,l in enumerate(L):
    if l.startswith(r'\end{tikzpicture}% ledger: finainv:eg-vcreq, finainv:eg-ia'): L[i]=r'\end{tikzpicture}% ledger: finainv:nl-rom, finainv:nl-inl, finainv:uk-bbf, ventcap:nl-funlev'
    if l.startswith(r'\end{tikzpicture}% ledger: finainv:eg-vcup'): L[i]=r'\end{tikzpicture}% ledger: ventcap:nl-funlev, finainv:uk-bbf, finainv:uk-bbe'
    if 'Business,\\\\  economics,\\\\  engineering' in l: L[i]=l.replace('Business,\\\\  economics,\\\\  engineering','Finance,\\\\  economics,\\\\  technology')
    if '{Founder of\\\\  a firm}' in l: L[i]=l.replace('Founder of\\\\  a firm','Investment\\\\  banker')
    if '{Finance director\\\\  of a start-up}' in l: L[i]=l.replace('Finance director\\\\  of a start-up','Investor at\\\\  a public bank')
    if '{Partner}' in l and 'node' in l: L[i]=l.replace('Partner','Head of\\\\  a portfolio')
    if 'Investment\\\\  manager\\\\  or principal' in l: L[i]=l.replace('Investment\\\\  manager\\\\  or principal','Investment\\\\  manager')
sub(r'\par\smallskip{\small Five years',r'\par\smallskip{\small A Dutch regional investor names six to eight years of experience before a manager handles single investments alone.}')
sub('United States & bachelor',r"United States & bachelor's degree in a related field at a university fund & 4 & experience in life sciences, technology firms or early investments \\% ledger: ventcap:us-wmuq")
sub('United Kingdom & bachelor',r"United Kingdom & none named by the public bank & -- & experience in funds, banking, consulting or corporate finance \\% ledger: finainv:uk-bbf")
sub(r'\paragraph{As an analyst.}',r"\paragraph{As an analyst.} The lowest of three ranks at a Dutch regional investor analyses, prepares and supports. It asks for two to six years of work after a university degree, or four to eight after a more practical one. Associates of a fund in California study markets and write summaries for the investment team.% ledger: ventcap:nl-funlev, ventcap:us-sdc")
sub(r'\paragraph{From a start-up.}',r"\paragraph{From a laboratory or a young firm.} Western Michigan University accepts work in life sciences, in technology start-ups or in early investments for its venture specialist. The person must be able to read scientific papers, question experts and explain the result briefly.% ledger: ventcap:us-wmuq")
sub(r'\paragraph{Experience over school.}',r"\paragraph{United States.} The associate that a fund from Toronto looks for in California needs contacts more than a named diploma. The advertisement lists relations with founders and investors, studies of markets and competitors and clear written recommendations.% ledger: ventcap:us-sdc")
i=[k for k,l in enumerate(L) if l.startswith('Fixed pay of')][0]
L[i]=r"Fixed pay of \textbf{employees}, full-time, without bonus and without a share in the profit of the fund. Few funds publish what they pay, so most points are estimates. The point for the Netherlands is an advertisement of the public investor Invest-NL, the first British one a post for impact investments at the London School of Economics. India at entry is a public pension trust. Later British values come from a careers service's ranges for investment analysts, and the American ones from the official distribution for all financial and investment analysts. France starts with analysts who judge young firms for crowd investors and ends with the lowest value for investment directors of funds. Saudi Arabia uses the average pay of the staff who take risks for one bank, Spain a guide for investment banking and private equity by years of experience, Portugal one for investment managers, Brazil new contracts of managers of funds, Indonesia two advertisements. Figures marked \textsf{E} are estimates."
L[i+1]='% ledger: ventcap:uk-lse, finainv:uk-pay, finamkt:us-fin, ventcap:fr-crowd, finafr:mp-dirinv, finainv:nl-inl, finainv:in-aif, ventcap:fr-est, ventcap:uk-est, ventcap:nl-est, finagui:es-lhib, ventcap:es-lh, ventcap:pt-est, ventcap:br-est, ventcap:in-est, ventcap:id-est, finapay:sa-risk, ventcap:us-est'
sub(r'\paragraph{United Kingdom.} The recruiter',r"\paragraph{United Kingdom.} The London School of Economics offered \gbp{36513} to \gbp{41565} in 2025 for an associate who chooses and supports social ventures, with a rise to \gbp{44468}. Experienced investment analysts, whose employers include private equity funds, have \gbp{65000} to \gbp{100000}.% ledger: ventcap:uk-lse, finainv:uk-pay, finainv:uk-emp")
sub(r'\paragraph{United States.} Analysts have',r"\paragraph{United States.} The official statistics do not separate venture capital. Half of all financial and investment analysts earn more than \usd{102740} a year, a quarter more than \usd{133340} and a tenth more than \usd{180860}.% ledger: finamkt:us-fin")
sub(r'\paragraph{Continental Europe.}',r"\paragraph{France.} A recruiter's page for the Paris region gives analysts who judge projects for crowd investors \eur{40000} as low, \eur{64000} as average and \eur{85000} as high fixed pay. An investment director of a fund has \eur{100000} to \eur{180000}.% ledger: ventcap:fr-crowd, finafr:mp-dirinv")
sub(r'\item \textbf{Place.}',r'\item \textbf{Place.} An office, with visits to firms and events.% ledger: ventcap:us-wmu, ventcap:us-sdc')
sub(r'\paragraph{Yes and no.}',r"\paragraph{Yes and no.} The British Business Bank filters the requests it receives by early calls and pitch meetings, and its investors draft the answers. Most of the firms that are chosen fail later, so losses belong to the job.% ledger: finainv:uk-bbf, finainv:uk-vcloss")
sub(r'\paragraph{Events.}',r"\paragraph{Events.} Contacts with founders, universities and other investors are part of the work. The American university names evenings, irregular hours and deadlines among the conditions. At SIDBI the analyst also plans investors' days, seminars and similar events.% ledger: ventcap:us-wmu, ventcap:us-wmuq, finainv:in-sid")
sub('The ranks in a fund are few.',r'With experience the investments become larger and riskier. Those who rise manage single deals alone, then a whole portfolio, and help to raise money for the next fund.% ledger: ventcap:nl-funlev')
sub(r'\paragraph{From analyst to manager.}',r"\paragraph{From analyst to manager.} The second rank at the Dutch regional investor handles complex deals alone and negotiates with the firm and its other owners. It asks for six to eight years of experience and stands one pay scale above the first.% ledger: ventcap:nl-funlev")
sub(r'\paragraph{Partner.}',r"\paragraph{Head of a portfolio.} The third rank answers for the investments in a whole industry, may lead a team and takes part in raising money for the fund. Eight to ten years of experience are named. Public banks look closely at the results of earlier funds before they put money into a new one.% ledger: ventcap:nl-funlev, finainv:uk-bbf, finainv:br-bnv")
sub(r'\paragraph{To a young firm.}',r"\paragraph{To larger deals.} The French bank group CIC invests in established companies as well and asks its investors for corporate finance. The same skills serve there: finding firms, checking them, negotiating and sitting with their governing bodies until the sale.% ledger: finainv:fr-inv, finainv:fr-invq")
t='\n'.join(L); assert not [l for l in L if 'finainv:eg-' in l and not l.startswith(r'\glance{Pay}')]
wr(p,t)
p='sources/ledger/venture-capitalist.md'; t=rd(p)
t=re.sub(r'^\| FI-EG-.*\n','',t,flags=re.M)
new_s='''| VC-NL-FUN | Invest-NL-type regional investor, job profile Investmentmanager (levels A, B, C), 25 November 2020, annex to a tender on TenderNed (publication 223465) | https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/223465/documenten/6482185/content |
| VC-US-SDC | Sixty Degree Capital, advertisement Venture Associate, Silicon Valley, September 2026, on the careers site of Harvard University | https://careerservices.fas.harvard.edu/jobs/sixty-degree-capital-venture-associate-silicon-valley/ |
| VC-US-WMU | Western Michigan University, Human Resources, job description Venture Specialist (011126) | https://wmich.edu/hr/employees/staff/jobdescriptions/011126 |
| VC-UK-LSE | London School of Economics, vacancy 100x Impact Investment Associate, September 2025 | https://jobs.lse.ac.uk/Vacancies/W/2704/0/456556/15539/100x-impact-investment-associate |
| VC-FR-CRO | Michael Page, Grilles de salaires 2027, banque: analyst for crowd investments (analyste crowdfunding) (Paris region) | https://www.michaelpage.fr/grilles-de-salaires/banque/jobs-%C3%A0-impact-positif-banque-finance-analyste-crowdfunding |
'''.replace('Invest-NL-type regional investor','Regional investor in the Netherlands')
t=t.replace('\n\n## Rows','\n'+new_s.rstrip('\n')+'\n\n## Rows',1)
t=re.sub(r'^\| ventcap:(fr|uk|us)-est .*\n','',t,flags=re.M)
rows='''| ventcap:nl-fun | Netherlands, investment manager at a regional investor: finds deals in the own field and network; first analysis of sector, business, organisation and finances; checks or has them made; writes the proposal and guides the decision of the committee; negotiates the contract; works out the value and reports; follows the results, steers strategy, plans and governance; makes contacts that help the firm to reach the next stage; carries out the sale | text | text | VC-NL-FUN | 2026-12-23 |
| ventcap:nl-funlev | The same, three levels, one pay scale apart (11, 12, 13): A analyses, prepares and supports, university degree with 2 to 6 years of work or higher professional degree with 4 to 8; B handles specific, complex investments alone and negotiates, 6 to 8 years; C runs a portfolio of a whole industry, may lead a team, helps to raise money for the fund, 8 to 10 years | 2--6; 4--8; 6--8; 8--10 | years | VC-NL-FUN | 2026-12-23 |
| ventcap:us-sdc | United States, a venture capital firm from Toronto, venture associate in Silicon Valley, 2026: relations with founders, investors and technology leaders; start-up events and conferences; finds opportunities at an early stage; market research, competitors, market size, assessment of founders and teams; support for the checks; clear written summaries and recommendations; follows developments in artificial intelligence, cybersecurity, defence, space and health technology; base pay, bonus and long-term incentive, no amount | text | text | VC-US-SDC | 2026-12-23 |
| ventcap:us-wmu | United States, Western Michigan University, venture specialist: search for deals, checks, analyses and investment memoranda that join scientific, technical, clinical and financial assessment; recommendations; presentations and events; work with early funds, private investors and venture capital groups | text | text | VC-US-WMU | 2026-12-23 |
| ventcap:us-wmuq | The same, requirements: bachelor's degree in a related field; experience in life sciences or health start-ups, or in physical sciences, technology start-ups or early-stage investments; experience with venture capital; able to search and analyse scientific papers, consult experts and explain briefly; irregular shifts and extended hours, evenings included; deadlines | text | text | VC-US-WMU | 2026-12-23 |
| ventcap:uk-lse | United Kingdom, London School of Economics, impact investment associate for social ventures (search, selection, checks, funding, reports), 2025: 36,513 to 41,565 a year with London allowance, may rise to 44,468 | 36513--41565; 44468 | GBP a year | VC-UK-LSE | 2026-12-23 |
| ventcap:fr-crowd | France, Paris region, a recruiter's guide for 2027, analyst for crowd investments: fixed gross pay a year without bonus, low / average / high | 40000; 64000; 85000 | EUR a year | VC-FR-CRO | 2026-12-23 |
| ventcap:fr-est | Estimate, France: low value of ventcap:fr-crowd at entry, half-way to its average after two to three years (40,000 + 64,000) / 2, its average at five, low value of investment directors of funds (finafr:mp-dirinv) at ten | 40000; 52000; 64000; 100000 | EUR a year | VC-FR-CRO | 2026-12-23 |
| ventcap:uk-est | Estimate, United Kingdom: highest value of ventcap:uk-lse after two to three years; lowest and highest value of experienced investment analysts (finainv:uk-pay) at five and ten | 44468; 65000; 100000 | GBP a year | VC-UK-LSE | 2026-12-23 |
| ventcap:us-est | Estimate, United States, from finamkt:us-fin: lowest quarter at entry, median after two to three years, highest quarter at five, highest tenth at ten | 79290; 102740; 133340; 180860 | USD a year | FM-US-ONW | 2026-12-23 |
'''
t=t.rstrip('\n')+'\n'+rows
if 'FM-US-ONW |' not in t.split('## Rows')[0]:
    m=re.search(r'^\| FM-US-ONW \|.*$',rd('sources/ledger/study-9a-markets.md'),re.M)[0]; t=t.replace('\n\n## Rows','\n'+m+'\n\n## Rows',1)
wr(p,t)
p='data/pay/venture-capitalist.csv'; C=[l for l in rd(p).split('\n') if l and l.split(',')[0] not in('fr','us','uk')]
fr=['fr,0,40000,40000,year,,2027,E,base,ventcap:fr-crowd ventcap:fr-est,"Analysts who judge young firms for crowd investors, then investment directors of funds, Paris region, a recruiter\'s page.",the low value of the analysts',
'fr,2-3,52000,52000,year,,2027,E,base,ventcap:fr-crowd ventcap:fr-est,,half-way from the low to the average value',
'fr,5,64000,64000,year,,2027,E,base,ventcap:fr-crowd ventcap:fr-est,,the average value of the analysts',
'fr,10,100000,100000,year,,2027,E,base,finafr:mp-dirinv ventcap:fr-est,,the low value of investment directors']
us=['us,0,79290,79290,year,,2025,E,base,finamkt:us-fin ventcap:us-est,"National figures for all financial and investment analysts: lowest quarter, median, highest quarter, highest tenth.",points of the distribution stand for years of experience',
'us,2-3,102740,102740,year,,2025,E,base,finamkt:us-fin ventcap:us-est,,points of the distribution stand for years of experience',
'us,5,133340,133340,year,,2025,E,base,finamkt:us-fin ventcap:us-est,,points of the distribution stand for years of experience',
'us,10,180860,180860,year,,2025,E,base,finamkt:us-fin ventcap:us-est,,points of the distribution stand for years of experience']
uk=['uk,0,36513,41565,year,,2025,S,base,ventcap:uk-lse,"A university\'s post for impact investments, then experienced investment analysts in the ranges of a careers service.",',
'uk,2-3,44468,44468,year,,2025,E,base,ventcap:uk-lse ventcap:uk-est,,the highest value that the post can reach',
'uk,5,65000,65000,year,,2026,E,base,finainv:uk-pay ventcap:uk-est,,the lowest value of experienced analysts',
'uk,10,100000,100000,year,,2026,E,base,finainv:uk-pay ventcap:uk-est,,the highest value of experienced analysts']
wr(p,'\n'.join(C[:1]+fr+C[1:]+us+uk)+'\n')
# --- ESG analyst
p='parts/book9/careers/esg-analyst.tex'; L=rd(p).split('\n')
sub(r'\paragraph{Learning at work.}',r"\paragraph{Learning at work.} The pension fund of the English West Midlands offers eight weeks of introduction and pays for courses and professional exams. BNG Bank takes juniors with a bachelor's or master's degree and no experience into a department of six people.% ledger: esgana:uk-wm, esgana:nl-bng")
sub(r'\paragraph{United Kingdom.} The pension fund',r"\paragraph{United Kingdom.} The pension fund of the West Midlands offered \gbp{35235} to \gbp{39513} in 2024. For financial risk analysts a careers service gives \gbp{35000} to \gbp{50000} in the first five years and \gbp{55000} to \gbp{90000} with seven to ten years.% ledger: esgana:uk-wm, finagui:uk-fra")
sub(r'\paragraph{Head of the subject.}',r"\paragraph{Head of the subject.} The French association of fund companies names the head of ESG as a next post. At ASN Bank the experienced specialist advises the senior managers and answers the questions of the supervisors. In the Paris region an ESG director in private equity has \eur{70000} to \eur{160000}.% ledger: finainv:fr-esgup, esgana:nl-asn, finafr:mp-esgpe")
i=[k for k,l in enumerate(L) if l.startswith('Fixed pay of')][0]
L[i]=L[i].replace("For the United States this book places the lowest value of a recruiter's guide at entry and three grades of one public pension fund at the later years. The British values join one pension fund with the same recruiter's guide.","For the United States this book places four grades of one public pension fund at the four points. The British values join one pension fund with a careers service's ranges for financial risk analysts."); assert 'four grades' in L[i]
wr(p,'\n'.join(L))
p='sources/ledger/esg-analyst.md'; t=rd(p)
t=re.sub(r'^\| (FI-EG-|ES-NL-RIS|esgana:nl-risk).*\n','',t,flags=re.M)
t=re.sub(r'^\| esgana:us-est .*$',lambda m:"| esgana:us-est | Estimate, United States, one public pension fund: twelve times the lowest monthly pay of the officer I (4,365, finainv:us-io1), the officer II (7,760), the officer III (10,370) and the associate manager (10,937.50) at entry, after two to three, five and ten years | 52380; 93120; 124440; 131250 | USD a year | ES-US-CA | 2026-12-23 |",t,flags=re.M)
t=re.sub(r'^\| esgana:uk-est .*$',lambda m:"| esgana:uk-est | Estimate, United Kingdom: lowest and highest value of one pension fund (esgana:uk-wm) at entry and after two to three years; from finagui:uk-fra the highest value of risk analysts with up to five years, the middle of the range with seven to ten years (55,000 + 90,000) / 2 | 35235; 39513; 50000; 72500 | GBP a year | ES-UK-WM | 2026-12-23 |",t,flags=re.M)
wr(p,t)
p='data/pay/esg-analyst.csv'; t=rd(p)
t=re.sub(r'^us,0,.*$',lambda m:'us,0,52380,52380,year,,2026,E,base,finainv:us-io1 esgana:us-est,"The lowest values of four grades of one public pension fund.",the lowest value of the first officer grade',t,flags=re.M)
t=re.sub(r'^uk,0,.*$',lambda m:'uk,0,35235,35235,year,,2024,E,base,esgana:uk-wm esgana:uk-est,"One pension fund, then financial risk analysts in the ranges of a careers service.",the lowest value of the pension fund',t,flags=re.M)
t=re.sub(r'^uk,2-3,.*$',lambda m:'uk,2-3,39513,39513,year,,2024,E,base,esgana:uk-wm esgana:uk-est,,the highest value of the pension fund',t,flags=re.M)
t=re.sub(r'^uk,5,.*$',lambda m:'uk,5,50000,50000,year,,2026,E,base,finagui:uk-fra esgana:uk-est,,the highest value of risk analysts with up to five years',t,flags=re.M)
t=re.sub(r'^uk,10,.*$',lambda m:'uk,10,72500,72500,year,,2026,E,base,finagui:uk-fra esgana:uk-est,,the middle of the range of senior risk analysts',t,flags=re.M)
wr(p,t)
# --- shared ledger
p='sources/ledger/study-9a-invest.md'; t=rd(p); t=re.sub(r'^\| (FI-EG-|finainv:eg-).*\n','',t,flags=re.M); wr(p,t)
