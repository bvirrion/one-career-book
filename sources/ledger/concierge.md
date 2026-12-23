# Ledger --- concierge (prefix `concg`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/concierge.tex`. Shared rows: `study-hospitality-pay.md` (`hosp`), `hotel-receptionist.md` (`hrec`),
`barista.md` (`barista`, Erechim), `waiter.md`, `study-food-rules.md` (`foodr`), `study-minimum-wage.md` (`minw`), `study-industrial-pay.md`
(`indpay`). Pages read on 2026-12-22. The federation's lists of members were not opened.

## Sources

| key | source | URL |
|---|---|---|
| UICH-JOIN | Union Internationale des Concierges d'Hôtels, Les Clefs d'Or, Become a member (article 4 of the statutes) | https://lesclefsdor.org/become-a-member |
| UICH-PROF | The same, The profession | https://lesclefsdor.org/the-profession |
| UICH-HOME | The same, home page, figures of the federation | https://lesclefsdor.org/ |
| US-LCD-QUAL | Les Clefs d'Or USA, Qualifications | https://www.lcdusa.org/applicants/qualifications/ |
| UK-NCS-PORT | National Careers Service, Hotel porter | https://nationalcareers.service.gov.uk/job-profiles/hotel-porter |
| US-ONET-6012 | O*NET OnLine, 39-6012.00 Concierges | https://www.onetonline.org/link/details/39-6012.00 |
| US-ONET-6012-LW | O*NET OnLine, local wages of 39-6012.00, United States row, 2025 | https://www.onetonline.org/link/localwages/39-6012.00 |
| NL-REF-CON | Referentiefuncties horeca, Conciërge II, with the table of levels | https://www.referentiefunctieshoreca.nl/referentiefuncties/concierge-ii |
| FR-RNCP-38110 | France compétences, RNCP38110, Concierge de grand hôtel international | https://www.francecompetences.fr/recherche/rncp/38110/ |
| PT-BTE6-AHP | Boletim do Trabalho e Emprego n.º 6, 15 February 2026: contrato coletivo AHP and SITESE, hotels, annexes: levels, table and definitions | http://bte.gep.msess.gov.pt/completos/2026/bte6_2026.pdf |
| B3-SHARED | shared scales and method rows named in the text of the row | sources/ledger/study-hospitality-pay.md |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| concg:keys-join | Les Clefs d'Or, minimum criteria: five years at least in a role with guests in a hotel, the last two in a row as concierge; two senior members as sponsors; employed by the hotel at a desk in the lobby, serving all guests; uniform with golden keys on each lapel; may lead pages, door attendants, porters and chauffeurs; reports to the general, hotel, rooms division or front office manager or to the head concierge; each national association may ask more | 5; 2; 2 | years; years; sponsors | UICH-JOIN | 2026-12-22 |
| concg:keys-prof | Les Clefs d'Or, the profession: knows the city, its restaurants, theatres, museums, shops, transport; network of partners (chefs, ticket agents, drivers, florists, guides, other concierges); before, during and after the stay; medical appointments, travel; local customs, health and travel rules; when a request cannot be met an alternative is always proposed; discretion and integrity: a recommendation is given in the guest's interest | text | text | UICH-PROF | 2026-12-22 |
| concg:keys-n | Les Clefs d'Or, members, countries, national associations, as shown in December 2026 | 3555; 80; 43 | concierges; countries; associations | UICH-HOME | 2026-12-22 |
| concg:keys-us | Les Clefs d'Or USA: at least 21 years old; five years in a hotel lobby, three as full-time lobby concierge, the last two continuous; the desk has a sign with the word concierge; about three months to handle an application | 21; 5; 3; 2; 3 | years; months | US-LCD-QUAL | 2026-12-22 |
| concg:us-tasks | United States, tasks by importance: information on shops, meals, night life, leisure (90); reservations and tickets (83); directions (82); flowers (79); sightseeing (77); errands (76); parties and meetings (74); aeroplane, train, car (73); child care (72); unusual requests such as rare objects or a balloon ride (68); guests with special needs, wheelchairs (68); luggage and mail (66); replacing lost objects (60) | 90--60 | importance | US-ONET-6012 | 2026-12-22 |
| concg:us-people | United States: constant contact with others 77, most of the time 18; unpleasant or angry people once a week 27, once a month 45, never every day in the answers shown; conflicts every day 14, weekly 18, monthly 36 | 77; 18; 27; 45; 14; 18; 36 | % | US-ONET-6012 | 2026-12-22 |
| concg:us-work | United States: a week of 40 hours; irregular schedule; regular; a lot of freedom to decide; some; time pressure every day; standing continually; standing less than half of the time; sitting about half of the time | 86; 36; 64; 50; 41; 41; 27; 32; 32 | % | US-ONET-6012 | 2026-12-22 |
| concg:us-edu | United States, education needed by a new hire: high school diploma; some college; post-secondary certificate | 45; 27; 9 | % | US-ONET-6012 | 2026-12-22 |
| concg:us-jobs | United States, concierges, employment 2025; growth 2025--2035 of 3 to 4 % | 50200; 3--4 | jobs; % | US-ONET-6012 | 2026-12-22 |
| concg:us-pay | United States, concierges, annual wages 2025: 10th percentile, 25th, median, 75th, 90th | 31620; 35660; 38950; 47350; 57570 | USD a year | US-ONET-6012-LW | 2026-12-22 |
| concg:us-est | Estimate, United States (hosp:us-years): 31,620; 31,620 + 0.5056 x 7,330 = 35,330; 38,950; 38,950 x 1.0745 = 41,850 | 31620; 35330; 38950; 41850 | USD a year | US-ONET-6012-LW | 2026-12-22 |
| concg:ratio | United States, the median wage of concierges over that of hotel desk clerks (hrec:us-pay): 38,950 / 35,070 = 1.1106; used by this book where only receptionists have a figure | 1.1106 | ratio | US-ONET-6012-LW | 2026-12-22 |
| concg:uk-est | Estimate, United Kingdom: the receptionists' figures of hrec:uk-est times concg:ratio: 26,730 and 28,680 give 29,690 and 31,850 | 29690; 31850 | GBP a year | B3-SHARED | 2026-12-22 |
| concg:sa-est | Estimate, Saudi Arabia: hrec:sa-est times concg:ratio: 4,000, 4,370, 4,930, 5,850 give 4,440, 4,850, 5,480, 6,500 | 4440; 4850; 5480; 6500 | SAR a month | B3-SHARED | 2026-12-22 |
| concg:id-est | Estimate, Indonesia: Bali's minimum for star hotels at entry (hosp:id-bali); then the receptionist's estimate (hrec:id-est) times concg:ratio | 3743500; 3861500; 4237800 | IDR a month | B3-SHARED | 2026-12-22 |
| concg:in-est | Estimate, India: Puducherry's list (hrec:in-pudu) names no concierge; the receptionist's minimum 13,014 times concg:ratio = 14,450, at every point | 14450 | INR a month | B3-SHARED | 2026-12-22 |
| concg:uk-port | United Kingdom, hotel porter: takes luggage to the rooms, arranges taxis, books tickets and makes reservations, runs errands, gives directions; may be the contact as a night concierge; evenings, weekends, bank holidays, split shifts, 37 to 40 hours; 21,000 to 27,000 a year; with experience head porter or concierge; level 2 apprenticeship of about a year | 21000; 27000; 37--40; 2 | GBP a year; hours; level | UK-NCS-PORT | 2026-12-22 |
| concg:nl-job | Netherlands, conciërge II: larger, more luxurious, often international hotel; information and advice on tourism, leisure and food, bookings, tailor-made solutions; sells articles, changes money, closes the till; follows the region and keeps a network; judged on up-to-date information, satisfaction, correct and timely requests, till differences, size of the network | text | text | NL-REF-CON | 2026-12-22 |
| concg:nl-hard | Netherlands, the same: much walking and standing; sometimes draughts and changes of temperature between inside and outside; does not say no or too busy without an explanation | text | text | NL-REF-CON | 2026-12-22 |
| concg:nl-levels | Netherlands: I (group 3) plain information gathered by others, sale of articles, mbo 2; II (group 4) looks up specific information, keeps contacts, mbo 2 to 3, one foreign language; III (group 5) a connoisseur of new places, guides a group of colleagues, mbo 3 | 3; 4; 5 | group | NL-REF-CON | 2026-12-22 |
| concg:nl-place | Netherlands, level II in group IV (hosp:nl-loon) at entry; indicative steps 2 and 5; at 10 years level III, group V: 2,718.95 raised by five steps of 2 % = 3,002, below the end of the group, 3,032.79 | 2468.35; 2562.13; 2718.95; 3002 | EUR a month | B3-SHARED | 2026-12-22 |
| concg:fr-place | France, concierge from IV.1 to V.1, head concierge from V.1 to V.3 (hosp:fr-hcr-hotel); placing by this book: IV.1, IV.2, IV.3, V.1 (hosp:fr-hcr-month); head concierge at most 4,349.90 | 2228.03; 2285.67; 2382.74; 2851.40; 4349.90 | EUR a month | B3-SHARED | 2026-12-22 |
| concg:fr-title | France, registered title Concierge de grand hôtel international, level 6: hotels of four stars and more, France and abroad; a team, a budget, a network of suppliers, luxury guests; entry with a level-5 title and six months of work in hotels or restaurants, or two years of study after the baccalauréat and 6 to 24 months of work with customers; assessment by cases, simulated or real work, oral examination; works in a "loge" in the hall | 6; 4; 5; 2 | level; stars; level; years | FR-RNCP-38110 | 2026-12-22 |
| concg:fr-jobs | France, the same title, jobs: concierge, head concierge, assistant; company concierge; private concierge; receptionist-concierge; butler-concierge; guest relations manager; duty manager; also luxury cruises and private residences | text | text | FR-RNCP-38110 | 2026-12-22 |
| concg:fr-n | France, the same title: holders certified in 2022; of them in work after six months; in the intended job after six months | 26; 96; 92 | people; %; % | FR-RNCP-38110 | 2026-12-22 |
| concg:es-place | Spain, Soria 2026: hotel concierge (conserje) 1,364.86 a month in 14 payments (hosp:es-soria); with seniority (hosp:es-soria-sen) x 1.03 = 1,405.81 at 5 years, x 1.16 = 1,583.24 at 10 | 1364.86; 1405.81; 1583.24 | EUR a month | B3-SHARED | 2026-12-22 |
| concg:pt-job | Portugal, hotel porter 1st grade (porteiro de 1.ª) and head porter: arrivals and departures, keys, luggage and mail, information on the town, requests and messages of guests, the shifts of the desk staff, night rounds and a report to the management | text | text | PT-BTE6-AHP | 2026-12-22 |
| concg:pt-place | Portugal, agreement of the hotel association AHP 2026, group A, a month: porteiro de 2.ª level VII 953; de 1.ª VIII 957; deputy head (subchefe de portaria) XI 1,084; head (chefe de portaria) XII 1,156; placing by this book: 953, 957, 957, then deputy head | 953; 957; 1084; 1156 | EUR a month | PT-BTE6-AHP | 2026-12-22 |
| concg:fr-crm | France, the same title, skills: hands the day's instructions to the team in the hotel's software; organises the stay with the other services; records what each guest prefers in order to foresee requests; answers by e-mail and messages; keeps a cash fund, bills and follows expenses made for guests; negotiates contracts with local suppliers; prepares the budget; handles complaints | text | text | FR-RNCP-38110 | 2026-12-22 |
| concg:nl-trend | Netherlands, conciërge II, competences: looks for information in trade journals and publications, looks for trends by talking with others in the trade, keeps up contacts and uses them to arrange things | text | text | NL-REF-CON | 2026-12-22 |
| concg:fr-audit | France, the same title: masters the quality standards set by the hotel and by specialised audit firms, one of which makes anonymous inspections of hotels | text | text | FR-RNCP-38110 | 2026-12-22 |
