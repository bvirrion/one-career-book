import re
def ed(p,subs):
    t=open(p).read()
    for a,b in subs:
        n=t.count(a); assert n>=1,(p,n,a[:60]); t=t.replace(a,b)
    open(p,'w').write(t)
def dele(p,pat):
    L=open(p).read().split('\n'); K=[l for l in L if not re.search(pat,l)]; print(p,len(L)-len(K),'deleted'); open(p,'w').write('\n'.join(K))
T='parts/book14/careers/%s.tex'
ES=', fligdis:in-est-0, scipay:in-l6, fligdis:in-est-2-3, fligdis:in-est-5, fligdis:in-est-10'
t=open(T%'flight-dispatcher').read()
t=t.replace(ES,', fligdis:in-igrua')
t=t.replace('28 cells','24 cells')
t=t.replace('The other lines use a neighbouring group:','The Indian line is one post at a state flying school. The other lines use a neighbouring group:')
t=t.replace('No published pay was found in India, Indonesia, Saudi Arabia and the United Kingdom.','No published pay was found in Indonesia, Saudi Arabia and the United Kingdom.')
t=t.replace('% ledger: fligdis:in-est-0, fligdis:id-est-0, fligdis:sa-est-0, fligdis:uk-est-0','% ledger: fligdis:id-est-0, fligdis:sa-est-0, fligdis:uk-est-0')
t=t.replace('\\paragraph{Weakest lines.}','''\\paragraph{India.} The state flying school at Amethi offered a dispatch officer \\inr{42100} a month in 2026, allowances included. The contract runs for 11 months and can be extended. The post asked for a commercial pilot licence and experience in the flight operations of a flying school. % ledger: fligdis:in-igrua, fligdis:in-igrua-req

\\paragraph{Weakest lines.}''')
t=t.replace('India & flight dispatcher & none found on a readable page & none found on a readable page \\\\% ledger: fligdis:in-est-0','India & flight dispatcher & none found & pilot licence and experience at one flying school \\\\% ledger: fligdis:in-igrua-req')
t=t.replace('India & airlines & no figure found \\\\% ledger: fligdis:in-est-0','India & airlines and flying schools & one post at the state school in 2026 \\\\% ledger: fligdis:in-igrua')
open(T%'flight-dispatcher','w').write(t)
dele('sources/ledger/flight-dispatcher.md',r'^\| fligdis:in-est-')
p='sources/ledger/flight-dispatcher.md'; t=open(p).read()
i=t.index('| US-ONET-435032 |'); t=t[:i]+'| IN-IGRUA-23 | Indira Gandhi Rashtriya Uran Akademi, advertisement IGRUA/ADVT/23/2026, dispatch officer, July 2026 | https://igrua.gov.in/sites/default/files/Dispatcher.pdf |\n'+t[i:]
i=t.index('| fligdis:fr-est-0 |'); t=t[:i]+'''| fligdis:in-igrua | India, state flying school IGRUA, dispatch officer, 1 post, contract of 11 months that can be extended: 40,000 a month, plus transport allowance 1,800 and aviation allowance 300 | 40000; 1800; 300; 42100 | INR a month | IN-IGRUA-23 | 2026-12-23 |
| fligdis:in-igrua-req | India, IGRUA, dispatch officer: commercial pilot licence (need not be current), experience in flight operations of a flying training organisation, at most 35 years old | 35 | years | IN-IGRUA-23 | 2026-12-23 |
'''+t[i:]
open(p,'w').write(t)
p='data/pay/flight-dispatcher.csv'; L=open(p).read().split('\n')
o=[]
for l in L:
    if l.startswith('in,'):
        pt=l.split(',')[1]; o.append(f'in,{pt},42100,42100,month,12,2026,S,total,fligdis:in-igrua,'+('"One state flying school, contract of 11 months, one rate without steps, allowances included."' if pt=='0' else '')+',')
    else:o.append(l)
open(p,'w').write('\n'.join(o))
# airport firefighter
UE=', airpfir:uk-est-0, airpfir:uk-ashe, airpfir:uk-est-2-3, airpfir:uk-est-5, airpfir:uk-est-10'
ed(T%'airport-firefighter',[(UE,', airpfir:uk-shet'),('27 cells','23 cells'),
('Spain, India and one American airport publish pay for this post, and France an advertisement for the start.','Spain, India and one airport each in the United States and the United Kingdom publish pay for this post, and France an advertisement for the start.'),
(' In the United Kingdom airport crews are counted with all other firefighters.',''),
('none found & vacancies closed when read \\\\% ledger: airpfir:uk-ashe','none found & at one airport, home within 30 minutes of it \\\\% ledger: airpfir:uk-shet-task'),
('\\paragraph{United Kingdom.} The median pay','\\paragraph{United Kingdom.} The council of Shetland offered \\gbp{37257} to \\gbp{37659} a year at its airport in Tingwall in June 2026. The figure includes an allowance for distant islands and overtime, for 42.5 hours a week. The crew also fuels aircraft. For comparison, the median pay'),
('% ledger: airpfir:uk-ashe\n\n\\','% ledger: airpfir:uk-shet, airpfir:uk-shet-task, airpfir:uk-ashe\n\n\\'),
])
dele('sources/ledger/airport-firefighter.md',r'^\| airpfir:uk-est-')
p='sources/ledger/airport-firefighter.md'; t=open(p).read()
i=t.index('| UK-ASHE-T14 |'); t=t[:i]+'| UK-SHET-AFO | Shetland Islands Council, vacancy SIC08805, aerodrome fire officer, Tingwall Airport, June 2026 (myjobscotland) | https://myjobscotland.gov.uk/councils/shetland-islands-council/jobs/aerodrome-fire-officer-477014 |\n'+t[i:]
i=t.index('| airpfir:es-rope |'); t=t[:i]+'''| airpfir:uk-shet | United Kingdom, Tingwall Airport, Shetland, June 2026: 37,257.22 to 37,658.61 a year, distant islands allowance of 2,997 and contracted overtime included, 42.5 hours a week (37 + 5.5) | 37257.22; 37658.61; 2997; 42.5 | GBP a year; hours | UK-SHET-AFO | 2026-12-23 |
| airpfir:uk-shet-task | United Kingdom, Tingwall Airport: fire cover, care of rescue and firefighting equipment, fuelling of aircraft, watch over third parties on the airfield; home within 30 minutes of the airport | 30 | minutes | UK-SHET-AFO | 2026-12-23 |
'''+t[i:]; open(p,'w').write(t)
p='data/pay/airport-firefighter.csv'; L=open(p).read().split('\n'); o=[]
V={'0':'37257.22,37257.22','2-3':'37257.22,37658.61','5':'37658.61,37658.61','10':'37658.61,37658.61'}
for l in L:
    if l.startswith('uk,'):
        pt=l.split(',')[1]; o.append(f'uk,{pt},{V[pt]},year,,2026,S,total,airpfir:uk-shet,'+('"One airport in Shetland, 42.5 hours a week, island allowance and overtime included."' if pt=='0' else '')+',')
    else:o.append(l)
open(p,'w').write('\n'.join(o))
ed(T%'civil-protection-officer',[('the vacancies found have been withdrawn','none found'),('its site is closed to automated reading','none found')])
ed(T%'coastguard',[("service's site did not answer",'none found')])
ed(T%'sea-rescue-crew-member',[(', along 14 steps from deckhand of a lifeboat to captain of a rescue ship',''),(' In France this covers more than half of the operations at sea ordered by the centre.','')])
for s in ('coastguard','mountain-rescuer'):
    ed(T%s,[('\\section{Pay by experience}','\\needspace{16\\baselineskip}\n\\section{Pay by experience}')])
ed(T%'cabin-crew',[('\\textbf{Airport ground agent}:','\\textbf{Airport ground agent} (\\cref{ch:airport-ground-agent}):'),('\\textbf{Flight dispatcher}:','\\textbf{Flight dispatcher} (\\cref{ch:flight-dispatcher}):')])
ed(T%'airport-ground-agent',[('\\textbf{Flight dispatcher}:','\\textbf{Flight dispatcher} (\\cref{ch:flight-dispatcher}):')])
