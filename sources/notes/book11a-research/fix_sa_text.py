import re,pathlib
C=pathlib.Path('parts/book11/careers')
def ed(s,*prs):
    p=C/f'{s}.tex'; t=p.read_text()
    for a,b in prs:
        if t.count(a)!=1: print('!!',s,t.count(a),a[:80]); continue
        t=t.replace(a,b)
    p.write_text(t)
def line(s,start,new):
    p=C/f'{s}.tex'; L=p.read_text().split('\n'); k=[i for i,l in enumerate(L) if l.startswith(start)]
    if len(k)!=1: print('!!',s,start,k); return
    L[k[0]]=new; p.write_text('\n'.join(L))
line('legal-secretary',r'\glance{Pay}',r'\glance{Pay}{At the start from about \usd{4200} a year in Indonesia (estimate) to \usd{46700} in the Netherlands (estimate); ten years on, from \usd{6200} in Brazil to \usd{60500} in the Netherlands.}% ledger: legasec:id-est, legasec:br-est-10, legasec:nl-est-0, legasec:nl-est-10')
ed('legal-secretary',('lawapay:in-kar-steno, lawapay:sa-mp-para','lawapay:in-kar-steno, legasec:sa-est'))
line('paralegal',r'\glance{Pay}',r'\glance{Pay}{At the start from about \usd{4200} a year in Indonesia to \usd{54200} in the Netherlands (estimates); ten years on, from \usd{8300} in India to \usd{69600} in the Netherlands.}% ledger: parale:id-est, parale:nl-est, lawapay:in-moef, scipay:in-l7')
ed('paralegal',('The Saudi guide gives one range, whatever the experience. 25 cells','Saudi Arabia: the pay of accountants, lowered by the ratio of the two professions in two other countries. 29 cells'),('scipay:in-l7, lawapay:id-kk, lawapay:sa-mp-para','scipay:in-l7, lawapay:id-kk, lawapay:sa-est-para, lawapay:sa-ratio'),
 (r'The Saudi one gives \sar{20000} to \sar{30000} a month for a paralegal in a company, with \sar{25000} in the middle.',r'No open Saudi figure was found. Saudi graduates in legal posts of private firms must be paid at least \sar{5500} a month, and the first two cells stand on that floor.'),
 ('lawapay:es-mp-large, lawapay:sa-mp-para','lawapay:es-mp-large, lawapay:sa-floor, lawapay:sa-est-para'))
line('legal-executive',r'\glance{Pay}',r'\glance{Pay}{At the start from about \usd{4200} a year in Indonesia to \usd{58400} in the Netherlands (estimates); ten years on, from \usd{10900} in Indonesia to \usd{80800} in the Netherlands.}% ledger: legaexe:id-est, lawapay:id-kk, legaexe:nl-est')
ed('legal-executive',("Saudi Arabia: a guide's ranges for paralegals and for legal counsel in companies, placed on the years by this book. 24 cells",'Saudi Arabia: half way between the estimates for paralegals and for lawyers. 28 cells'),('lawapay:in-house, lawapay:sa-mp-para, legaexe:nl-est','lawapay:in-house, legaexe:sa-est, legaexe:nl-est'))
line('legal-executive',r'\paragraph{Saudi Arabia.}',r'\paragraph{Saudi Arabia.} No open figure for this post was found. Private firms and law offices must pay graduates in legal posts at least \sar{5500} a month. The cells start above that floor, from the pay of accountants and the ratio between the two professions in other countries. % ledger: lawapay:sa-floor, legaexe:sa-est, lawapay:sa-ratio')
line('conveyancer',r'\glance{Pay}',r'\glance{Pay}{At the start from about \usd{4200} a year in Indonesia to \usd{54200} in the Netherlands (estimates); ten years on, from \usd{8700} in Indonesia to between \usd{59300} and \usd{79000} for managers in the United Kingdom.}% ledger: convey:id-est, convey:nl-est, convey:uk-pay, convey:uk-est')
ed('conveyancer',("The Saudi cells use a guide's range for paralegals, since it has no line for land and title work.","The Saudi cells are the estimate for paralegals, since no figure for land and title work was found."),('lawapay:sa-mp-para, convey:sa-est','lawapay:sa-est-para'))
SA='Saudi Arabia: the pay of accountants, raised by the ratio of lawyers to accountants in three other countries.'
def pay(extra,led='lawapay:sa-est-law'): return r'\paragraph{Saudi Arabia.} No open pay figure for lawyers was found. The cells start from accountants, for whom a guide gives \sar{7000} to \sar{16000} a month after three to seven years. '+extra+' The legal minimum for a graduate in a legal post of a private firm is \\sar{5500}. % ledger: lawapay:sa-acc, '+led+', lawapay:sa-ratio, lawapay:sa-floor'
ed('business-lawyer',('Saudi Arabia: a guide for lawyers in companies; the titles legal counsel and senior counsel are placed on the years by this book.',SA),('11 cells','13 cells'),('lawapay:sa-mp-counsel, lawapay:uk-hs-lon','lawapay:sa-est-bus, lawapay:uk-hs-lon'))
line('business-lawyer',r'\paragraph{Saudi Arabia.}',pay(r'In the United States the middle lawyer earns 1.9 times as much as the middle accountant, in the Netherlands about the same; the upper figures use the American ratio.','lawapay:sa-est-bus'))
ed('trial-lawyer',('Saudi Arabia: a guide for lawyers in companies, the titles legal counsel and senior counsel being placed on the years by this book.',SA),('14 cells','16 cells'),('trialaw:nl-est, trialaw:us-est','trialaw:nl-est, trialaw:us-est, lawapay:sa-est-law'))
line('trial-lawyer',r'\paragraph{Saudi Arabia.}',pay(r'The middle lawyer earns about 1.35 times as much as the middle accountant, on average of three countries.'))
ed('employment-lawyer',('Saudi Arabia: a guide for lawyers in companies, the titles legal counsel and senior counsel being placed on the years by this book.',SA),('11 cells','13 cells'),('lawapay:sa-mp-counsel, empllaw:us-est','lawapay:sa-est-law, empllaw:us-est'))
line('employment-lawyer',r'\paragraph{Saudi Arabia.}',pay(r'Averaged over the United Kingdom, the Netherlands and the United States, lawyers earn 1.35 times as much. No source separates the fields of law.'))
ed('in-house-counsel',('Saudi Arabia: a guide by title.',SA),('18 cells','20 cells'),('lawapay:sa-mp-counsel, incou:br-fun','lawapay:sa-est-bus, incou:br-fun'),
 (r'In Saudi Arabia legal counsel are offered \sar{30000} to \sar{50000} a month, senior counsel up to \sar{70000}.',r'No open figure for Saudi company lawyers was found; the cells are estimates from the pay of accountants, for whom a guide gives \sar{7000} to \sar{16000} a month.'),('lawapay:sa-mp-counsel, lawapay:sa-mp-senior','lawapay:sa-acc, lawapay:sa-est-bus'))
ed('criminal-defence-lawyer',('The cells use a guide for legal staff in Indonesia and one for company lawyers in Saudi Arabia.','The cells use a guide for legal staff in Indonesia. In Saudi Arabia they start from the pay of accountants, raised by the ratio of the two professions in three other countries.'),('crimlaw:sa-est, lawapay:id-kk, lawapay:sa-mp-para','lawapay:id-kk, lawapay:sa-est-law, lawapay:sa-ratio'))
