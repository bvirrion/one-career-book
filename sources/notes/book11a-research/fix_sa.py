"""One-off, 2026-12-23: replaces the withdrawn Saudi guide (LAW-SA-MP27) in half 11A by a ratio estimate."""
import re, pathlib
R = pathlib.Path('.')
p = R/'sources/ledger/study-11a-pay.md'; t = p.read_text()
lines = [l for l in t.split('\n') if not l.startswith('| LAW-SA-MP27') and not l.startswith('| lawapay:sa-mp-')]
src = ['| SA-ZENHR | ZenHR, Saudi Arabia Salary Guide 2025 (monthly minimum, median, maximum of the middle level, 3 to 7 years) | https://www.zenhr.com/en/salary-guide-ksa |',
 '| LAW-SA-HRSD | Ministry of Human Resources and Social Development (Saudi Arabia), decisions on Saudi staff in legal and other professions take effect | https://www.hrsd.gov.sa/media-center/news/972498 |',
 '| US-OOH-ACC | US Bureau of Labor Statistics, Occupational Outlook Handbook, accountants and auditors | https://www.bls.gov/ooh/business-and-financial/accountants-and-auditors.htm |']
i = next(k for k, l in enumerate(lines) if l.startswith('| LAW-SA-JUD')); lines[i:i] = src
D = '2026-12-23 |'
rows = [
 '| lawapay:sa-acc | Saudi Arabia, salary guide 2025, accountant, middle level of 3 to 7 years: minimum; median; maximum | 7000; 10000; 16000 | SAR a month | SA-ZENHR | '+D,
 '| lawapay:sa-floor | Saudi Arabia, private firms and law offices with legal consulting posts: lowest pay for holders of a bachelor\'s degree under the decision on Saudi staff in the legal professions | 5500 | SAR a month | LAW-SA-HRSD | '+D,
 '| lawapay:sa-ratio | Computed: national median pay of lawyers divided by that of accountants, 2025: United Kingdom 57,060/50,044; Netherlands 38.2/38.0 (legal professionals); United States 159,670/83,680; mean of the three. Paralegals and like posts by accountants: United Kingdom 34,547/50,044; United States 62,890/83,680; mean | 1.140; 1.005; 1.908; 1.351; 0.690; 0.752; 0.721 | ratio | ONS-ASHE-T14; CBS-86355; LAW-US-LW; US-OOH-ACC | '+D,
 '| lawapay:sa-est-law | Estimate, Saudi Arabia, lawyers at 0, 2--3, 5 and 10 years: pay of accountants (from lawapay:sa-acc: minimum less a tenth; minimum; median; maximum) times the mean ratio 1.351 (from lawapay:sa-ratio), rounded to hundreds | 8500; 9500; 13500; 21600 | SAR a month | SA-ZENHR; ONS-ASHE-T14; CBS-86355; LAW-US-LW; US-OOH-ACC | '+D,
 '| lawapay:sa-est-bus | Estimate, Saudi Arabia, lawyers of companies and business law firms at 0, 2--3, 5 and 10 years: from the figure for lawyers (from lawapay:sa-est-law) up to pay of accountants times the American ratio 1.908 (from lawapay:sa-acc, lawapay:sa-ratio), rounded to hundreds | 8500--12000; 9500--13400; 13500--19100; 21600--30500 | SAR a month | SA-ZENHR; LAW-US-LW; US-OOH-ACC | '+D,
 '| lawapay:sa-est-para | Estimate, Saudi Arabia, paralegals and like posts at 0, 2--3, 5 and 10 years: pay of accountants (as in lawapay:sa-est-law) times the mean ratio 0.721 (from lawapay:sa-ratio), not below the lowest pay of a graduate in a legal post (from lawapay:sa-floor), rounded to hundreds | 5500; 5500; 7200; 11500 | SAR a month | SA-ZENHR; LAW-SA-HRSD; ONS-ASHE-T14; LAW-US-LW; US-OOH-ACC | '+D,
]
i = next(k for k, l in enumerate(lines) if l.startswith('| lawapay:sa-judge')); lines[i:i] = rows
p.write_text('\n'.join(lines))

LAW = [(8500,8500),(9500,9500),(13500,13500),(21600,21600)]
BUS = [(8500,12000),(9500,13400),(13500,19100),(21600,30500)]
PARA = [(5500,5500),(5500,5500),(7200,7200),(11500,11500)]
MID = [(7000,7000),(7500,7500),(10350,10350),(16550,16550)]
N = '"No open pay figure for lawyers was found: the pay of accountants in a guide of 2025, raised by the ratio of the two professions in three other countries."'
NP = '"No open pay figure for this post was found: the pay of accountants in a guide of 2025, lowered by the ratio of the two professions in two other countries."'
ML = ['pay of accountants less a tenth, times the ratio','lowest pay of accountants, times the ratio','median pay of accountants, times the ratio','highest pay of accountants, times the ratio']
def rows_for(cells, led, note, meth):
    return [f'sa,{pt},{a},{b},month,12,2025,E,base,{led},{note if k==0 else ""},"{meth[k]}"' for k,(pt,(a,b)) in enumerate(zip(['0','2-3','5','10'],cells))]
law = lambda: rows_for(LAW,'lawapay:sa-est-law lawapay:sa-acc lawapay:sa-ratio',N,ML)
bus = lambda: rows_for(BUS,'lawapay:sa-est-bus lawapay:sa-acc lawapay:sa-ratio',N,[m.replace('the ratio','the mean and the American ratio') for m in ML])
MP = ['lowest pay of a graduate in a legal post']*2+ML[2:]
para = lambda: rows_for(PARA,'lawapay:sa-est-para lawapay:sa-acc lawapay:sa-ratio lawapay:sa-floor',NP,MP)
mid = lambda: rows_for(MID,'legaexe:sa-est lawapay:sa-est-para lawapay:sa-est-law','"No open pay figure was found; estimates for paralegals and for lawyers from the pay of accountants."',['half way between the estimates for paralegals and for lawyers']*4)
K = {'business-lawyer':bus,'in-house-counsel':bus,'tax-lawyer':bus,'trial-lawyer':law,'criminal-defence-lawyer':law,'family-lawyer':law,'employment-lawyer':law,'insolvency-practitioner':law,'patent-attorney':law,'paralegal':para,'conveyancer':para,'legal-executive':mid}
def repl(L, new):
    k = [i for i,l in enumerate(L) if l.startswith('sa,')]; assert len(k)==4 and k==list(range(k[0],k[0]+4)); L[k[0]:k[0]+4] = new; return L
for s,f in K.items():
    spec = R/f'sources/notes/book11a-research/specs/{s}.txt'
    c = spec if spec.exists() else R/f'data/pay/{s}.csv'
    c.write_text('\n'.join(repl(c.read_text().split('\n'), f())))
    if spec.exists():
        spec.write_text('\n'.join(l for l in spec.read_text().split('\n') if not l.startswith('R sa-est|')))
    else:
        q = R/f'sources/ledger/{s}.md'
        L = [l for l in q.read_text().split('\n') if not l.startswith('| LAW-SA-MP27') and not re.match(r'\| \w+:sa-est \|', l)]
        if s=='legal-executive':
            j = max(i for i,l in enumerate(L) if l.startswith('| legaexe:'))
            L.insert(j+1,'| legaexe:sa-est | Estimate, Saudi Arabia, at 0, 2--3, 5 and 10 years: half way between the estimates for paralegals and for lawyers (from lawapay:sa-est-para, lawapay:sa-est-law) | 7000; 7500; 10350; 16550 | SAR a month | SA-ZENHR; LAW-SA-HRSD | '+D)
        q.write_text('\n'.join(L))
