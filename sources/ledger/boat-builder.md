# Ledger --- Boat builder (prefix `boat`), Book 2, written 2026-12-22

Pay: the yacht-building agreement of the Netherlands, Murcia (shipwrights named), one Portuguese company agreement, posts of an Indian public shipyard, a public scale in Saudi Arabia, a sector minimum in Indonesia; estimates elsewhere.
Shared rows used: `indpay`, `indrt`, `elec`, `minw`. Not found: 2026 pay floors of the Brazilian shipbuilding conventions; ASHE percentiles of SOC 5235 (only the median is published).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-2051, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2051.00 |
| IP-ES-MUR | Murcia carpentry, cabinetmaking and upholstery agreement 2026--2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-CHAP | Chapecó pay notice, January 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-HISWA | HISWA agreement, pay tables from 1 January and 1 October 2026 | https://cnvstorageprd.blob.core.windows.net/media/documents/Salaristabellen_HISWA_cao_per_1_januari_2026_en_1_oktober_2026.pdf |
| NL-HISWA-S | Staatscourant 2025, 16760, HISWA agreement declared binding | https://zoek.officielebekendmakingen.nl/stcrt-2025-16760.pdf |
| NL-SBB-AMT | SBB, certificate supplement Allround medewerker maritieme techniek, crebo 25597 | https://s-bb.nl/media/o5ephgda/allround-medewerker-maritieme-techniek-25597-1920-nl.pdf |
| PT-REBO | Boletim do Trabalho e Emprego 21/2026, company agreement REBONAVE | https://sitemaq.pt/wp-content/uploads/2026/06/AE-Rebonave-BTE-no-21-de-8-06-26.pdf |
| IN-CSL-P | Cochin Shipyard, permanent workmen, notice of 5 January 2026 | https://cochinshipyard.in/uploads/career/211515b1fb9e908352a409d729bf4f19.pdf |
| IN-CSL-C | Cochin Shipyard, contract workmen, notice of 20 January 2026 | https://cochinshipyard.in/uploads/career/3f42ff72495098e71dc62d9c0fb409a4.pdf |
| ES-RD90 | Real Decreto 90/2018, Técnico en Mantenimiento de Estructuras de Madera y Mobiliario de Embarcaciones de Recreo | https://www.boe.es/boe/dias/2018/03/03/pdfs/BOE-A-2018-2998.pdf |
| ES-RD91 | Real Decreto 91/2018, Técnico en Mantenimiento de Embarcaciones de Recreo | https://boe.es/boe/dias/2018/03/03/pdfs/BOE-A-2018-2999.pdf |
| BR-FIC | Guia Pronatec de Cursos FIC, 3rd edition (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| UK-NCS-BB | National Careers Service, job profile Boat builder | https://nationalcareers.service.gov.uk/job-profiles/boat-builder |
| UK-ST0059 | Skills England, apprenticeship standard ST0059 Boatbuilder | https://skillsengland.education.gov.uk/apprenticeships/st0059-v1-3 |
| UK-HSE-PP14 | Health and Safety Executive, Styrene control in fibre-reinforced plastics contact moulding, PPIS14 | https://www.hse.gov.uk/PUBNS/ppis14.pdf |
| US-ONET-FL | O*NET OnLine, Fiberglass Laminators and Fabricators 51-2051.00 | https://www.onetonline.org/link/details/51-2051.00 |
| FR-CIDJ-CM | CIDJ, Charpentier de marine (31 May 2026) | https://www.cidj.com/s-orienter/metiers/charpentier-charpentiere-de-marine |
| FR-ISF-CM | Institut pour les Savoir-Faire Français, job sheet Charpentier de marine | https://www.institut-savoirfaire.fr/les-metiers-dart/architecture-et-patrimoine-bati/charpentier-de-marine |
| FR-ISF-CMF | Institut pour les Savoir-Faire Français, training directory, charpentier de marine | https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=charpentier%20de%20marine&training_type=initial |
| FR-RNCP38409 | France compétences, RNCP38409, CAP Charpentier de marine | https://www.francecompetences.fr/recherche/rncp/38409/ |
| FR-RNCP38410 | France compétences, RNCP38410, BP Charpentier de marine | https://www.francecompetences.fr/recherche/rncp/38410/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| boat:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 632C Charpentiers en bois qualifiés, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boat:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (boat:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boat:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (boat:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boat:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (boat:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boat:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (boat:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boat:us-oes | United States, wages of Fiberglass Laminators and Fabricators (SOC 51-2051), May 2025: P10 36,910, P25 39,430, median 46,880, P75 54,490, P90 63,760 | 46880 | USD a year | ONET-W | 2026-12-22 |
| boat:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (boat:us-oes) | 36910 | USD a year | ONET-W | 2026-12-22 |
| boat:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (boat:us-oes) | 39430 | USD a year | ONET-W | 2026-12-22 |
| boat:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (boat:us-oes) | 43160 | USD a year | ONET-W | 2026-12-22 |
| boat:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (boat:us-oes) | 46880 | USD a year | ONET-W | 2026-12-22 |
| boat:br-est-0 | Estimate, Brazil, 0 years: no floor of a shipwright was found for 2026; the floor of a furniture fitter in the Chapecó region (indpay:br-sc-mov, indpay:br-imb-step) is used in its place | 2562.45 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| boat:br-est-2-3 | Estimate, Brazil, 2--3 years: no floor of a shipwright was found for 2026; the floor of a cabinetmaker or painter in the Chapecó region (indpay:br-sc-mov, indpay:br-imb-step) is used in its place | 2640.80 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| boat:br-est-5 | Estimate, Brazil, 5 years: no floor of a shipwright was found for 2026; the cabinetmaker's floor and one grade of 3% in the Chapecó region (indpay:br-sc-mov, indpay:br-imb-step) is used in its place | 2720.02 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| boat:br-est-10 | Estimate, Brazil, 10 years: no floor of a shipwright was found for 2026; the cabinetmaker's floor and two grades of 3% in the Chapecó region (indpay:br-sc-mov, indpay:br-imb-step) is used in its place | 2801.62 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| boat:in-est-10 | Estimate, India, 10 years: the total of grade W6 (boat:in-csl-perm) with basic pay, dearness and housing allowance (38,655) raised by 3 % a year for five years (indpay:in-bhel), plus the fixed 3,140 | 47950 | INR a month | IN-CSL-P | 2026-12-22 |
| boat:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (boat:id-tegal, boat:id-tegal) times the seniority factor 1.0315 (indpay:id-sen) | 2575000--2575000 | IDR a month | IP-ID-JT | 2026-12-22 |
| boat:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (boat:id-tegal, boat:id-tegal) times the seniority factor 1.064 (indpay:id-sen) | 2656000--2656000 | IDR a month | IP-ID-JT | 2026-12-22 |
| boat:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (boat:id-tegal, boat:id-tegal) times the seniority factor 1.1677 (indpay:id-sen) | 2915000--2915000 | IDR a month | IP-ID-JT | 2026-12-22 |
| boat:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum for a full-time year (indpay:uk-floor, boat:uk-ashe) | 24780 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| boat:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: a third of the way from the legal minimum to the median (indpay:uk-floor, boat:uk-ashe) | 27820 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| boat:uk-est-5 | Estimate, United Kingdom, 5 years: two thirds of the way from the legal minimum to the median (indpay:uk-floor, boat:uk-ashe) | 30860 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| boat:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the occupation (indpay:uk-floor, boat:uk-ashe) | 33900 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| boat:nl-hiswa | Netherlands, wooden and plastic yacht building, pay for 38 hours a week from 1 January 2026, first and last amount: group 4 2,422.25 and 3,081.82; group 5 2,516.35 and 3,263.11; group 6 2,658.82 and 3,444.39; from 1 October group 5 2,554.10 and 3,312.06 | 2422.25--3444.39 | EUR a month | NL-HISWA | 2026-12-22 |
| boat:nl-place | Netherlands: group 4 is the worker with a level 2 diploma who works under guidance, group 5 the all-round worker with level 3 who works alone, group 6 level 4; this book places entry and two to three years in 4, five years in 5, ten in 6 | 3 | groups | NL-HISWA-S | 2026-12-22 |
| boat:nl-groups | Netherlands: group 4 is told the order and the method of the work; group 5 may change the order, chooses tools and materials, finds faults and guides a colleague of a lower level | 2 | groups | NL-HISWA-S | 2026-12-22 |
| boat:nl-raise | Netherlands: the pay tables have a first and a last amount for each group and no steps between; the raise follows the yearly appraisal | 1 | rule | NL-HISWA-S | 2026-12-22 |
| boat:nl-scope | Netherlands, the agreement covers building, fitting out, rigging, equipping and making ready to sail in wooden and plastic yacht building, and the services around water recreation | 1 | scope | NL-HISWA-S | 2026-12-22 |
| boat:nl-amt | Netherlands, allround medewerker maritieme techniek, mbo level 3: builds, services and repairs vessels, guides less experienced workers; average length; entry with a vmbo diploma of the kader, mixed or theoretical path | 3 | years | NL-SBB-AMT | 2026-12-22 |
| boat:nl-bbl | Netherlands: on the working path (bbl) four days a week in a training firm and one at school; on the school path (bol) 20 to 60 % of the time is practice | 4 / 1 | days a week | NL-SBB-AMT | 2026-12-22 |
| boat:nl-free | Netherlands, allround medewerker maritieme techniek: not a regulated profession; next step the level 4 course engineer maritieme techniek, or level 3 in ship interiors or mechatronics | 1 | rule | NL-SBB-AMT | 2026-12-22 |
| boat:es-place | Spain, Murcia: helper at entry, helper to second class after two to three years, second to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-MUR | 2026-12-22 |
| boat:es-title | Spain, middle-grade title in maintenance of wooden structures and furniture of pleasure craft: 2,000 hours; posts: carpenter fitting or repairing furniture on board, and shipwright (carpintero de ribera) for structures, hulls and decks | 2000 | hours | ES-RD90 | 2026-12-22 |
| boat:es-duties | Spain, same title: finds damage in structure, hull, deck and interior, asks the customer, plans the repair, rebuilds hulls and decks, fits furniture, prepares surfaces and paints, looks after the machines | 7 | duties | ES-RD90 | 2026-12-22 |
| boat:es-wood | Spain, royal decree of 2018: new materials leave the wooden boat a marginal thing, but shipwrights' work is gaining importance in the upkeep and building of traditional boats; decks and interiors still use wood | 1 | statement | ES-RD90 | 2026-12-22 |
| boat:es-refit | Spain, royal decree of 2018: refit, the alteration or adaptation of all kinds of sport boats, is gaining great importance; firms tend to specialise, while small ones look after the whole boat | 1 | statement | ES-RD91 | 2026-12-22 |
| boat:pt-rebo | Portugal, tug company REBONAVE, basic pay from 1 January 2026: shipwright (carpinteiro naval) step 3 920.00, step 2 930.00, step 1 1,037.45; foreman, steps 3 to 1, 1,037.45 to 1,220.52 | 920.00--1220.52 | EUR a month | PT-REBO | 2026-12-22 |
| boat:pt-place | Portugal: step 3 at entry, 3 to 2 after two to three years, 2 to 1 at five, 1 at ten, the years assumed by this book | 3 | steps | PT-REBO | 2026-12-22 |
| boat:br-fic-naval | Brazil, short course Carpinteiro Naval: makes and repairs wooden structures of boats, transfers the measures of the design to the wood, laminates and shapes, fits floors, stems and doors; primary school completed | 200 | hours | BR-FIC | 2026-12-22 |
| boat:br-fic-lam | Brazil, short course for laminators and painters of fibreglass boats; part of lower secondary school | 160 | hours | BR-FIC | 2026-12-22 |
| boat:in-csl-con | India, Cochin Shipyard, contract workmen, January 2026: Shipwright Wood, 4 posts, ITI trade certificate and three years of experience, 23,300 a month and up to 5,830 for extra hours | 23300 | INR a month | IN-CSL-C | 2026-12-22 |
| boat:in-csl-perm | India, Cochin Shipyard, permanent workmen, January 2026: Shipwright Wood, 4 posts, grade W6 (22,500--73,750); basic pay 22,500, dearness allowance 11,655, housing 4,500, other 3,140, in all 41,795; class 10, ITI and national apprenticeship certificate as shipwright (carpenter), five years as a carpenter in a shipyard or other firm | 41795 | INR a month | IN-CSL-P | 2026-12-22 |
| boat:in-csl-sel | India, Cochin Shipyard, permanent workmen: online test of 30 marks in 35 minutes, 20 of them on the trade, then a practical test of 70; half of the marks in each to pass, less for reserved posts; up to six candidates called for a post | 30 / 70 | marks | IN-CSL-P | 2026-12-22 |
| boat:in-csl-prac | India, Cochin Shipyard, contract workmen: chosen by a practical test of 100 marks, 50 to pass, less for reserved posts | 100 | marks | IN-CSL-C | 2026-12-22 |
| boat:id-tegal | Indonesia, Central Java, sector minimum wage 2026 for repair of ships and boats, regency of Tegal | 2495993 | IDR a month | IP-ID-JT | 2026-12-22 |
| boat:uk-tasks | United Kingdom, boat builder: plans the work from the design, makes decks and hulls from fibreglass and laminates, makes and fits wooden furniture, joins sections by welding or resin, services engines, renews electrics and plumbing, installs navigation equipment, varnishes and paints, checks safety and quality | 9 | tasks | UK-NCS-BB | 2026-12-22 |
| boat:uk-ncs | United Kingdom, boat builder, starter to experienced pay | 24000--42000 | GBP a year | UK-NCS-BB | 2026-12-22 |
| boat:uk-hours | United Kingdom, boat builder, typical week; evenings, weekends or bank holidays as customers demand | 40--47 | hours a week | UK-NCS-BB | 2026-12-22 |
| boat:uk-app | United Kingdom, level 3 Boatbuilder apprenticeship, 3 to 4 years; usually 5 GCSEs at grades 9 to 4 with English and mathematics | 3--4 | years | UK-NCS-BB | 2026-12-22 |
| boat:uk-direct | United Kingdom, direct application with experience in joinery, electrics, engineering, welding or plumbing; private courses from a few days to several months | 5 | trades | UK-NCS-BB | 2026-12-22 |
| boat:uk-coast | United Kingdom, boat builders have to be willing to move: yards and training providers are on the coast | 1 | rule | UK-NCS-BB | 2026-12-22 |
| boat:uk-env | United Kingdom, boat builder: workshop, marina or shipyard; physically demanding, at height, outdoors in all weathers; protective clothing | 3 | places | UK-NCS-BB | 2026-12-22 |
| boat:uk-next | United Kingdom, boat builder: with experience marine technician or engineer; boat design, surveying, yard management, sales and support | 5 | posts | UK-NCS-BB | 2026-12-22 |
| boat:uk-app-emp | England, employers that wrote the Boatbuilder standard, among others: Berthon, Oyster Yachts, Pendennis, Princess Yachts, Royal National Lifeboat Institution, Sunseeker | 6 | employers | UK-ST0059 | 2026-12-22 |
| boat:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5235 Boat and ship builders and repairers, full-time employee jobs: median gross annual pay; no percentile is published | 33897 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| boat:uk-styrene | United Kingdom, styrene from the resin irritates nose, throat and lungs, and can cause headache, drowsiness and lack of concentration; workplace limit 100 parts per million over eight hours, 250 over 15 minutes | 100 / 250 | ppm | UK-HSE-PP14 | 2026-12-22 |
| boat:uk-pocket | United Kingdom, styrene can gather in pockets inside deep moulds; the level there has to be measured if the workers have no breathing equipment fed with air | 1 | rule | UK-HSE-PP14 | 2026-12-22 |
| boat:us-tasks | United States, fibreglass laminators: clean, check and wax the mould, choose the cut mats and cloth, mix catalyst into resin, wet the cloth and press it into the mould, roll out air bubbles, spray chopped fibre, bond wooden strips to decks and cabins of boats, trim, check for bubbles by eye and by tapping, repair | 10 | tasks | US-ONET-FL | 2026-12-22 |
| boat:us-jobs | United States, fibreglass laminators in all industries, employees in 2025; growth to 2035 5 to 6 %; openings a year on average 1,700 | 16300 | jobs | US-ONET-FL | 2026-12-22 |
| boat:us-entry | United States, fibreglass laminators: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-FL | 2026-12-22 |
| boat:us-gear | United States, fibreglass laminators who wear breathing protection or other special equipment every day | 88 | % | US-ONET-FL | 2026-12-22 |
| boat:us-dust | United States, fibreglass laminators exposed to contaminants every day | 76 | % | US-ONET-FL | 2026-12-22 |
| boat:us-noise | United States, fibreglass laminators exposed to disturbing noise every day | 83 | % | US-ONET-FL | 2026-12-22 |
| boat:us-stand | United States, fibreglass laminators who stand almost all the time | 97 | % | US-ONET-FL | 2026-12-22 |
| boat:us-bend | United States, fibreglass laminators who bend or twist almost all the time | 53 | % | US-ONET-FL | 2026-12-22 |
| boat:us-press | United States, fibreglass laminators under time pressure every day | 74 | % | US-ONET-FL | 2026-12-22 |
| boat:us-week | United States, fibreglass laminators whose usual week is more than 40 hours | 34 | % | US-ONET-FL | 2026-12-22 |
| boat:us-team | United States, fibreglass laminators for whom work in a team is extremely important | 55 | % | US-ONET-FL | 2026-12-22 |
| boat:us-auto | United States, fibreglass laminators whose job is not automated at all 48, slightly 31 | 48 / 31 | % | US-ONET-FL | 2026-12-22 |
| boat:us-hot | United States, fibreglass laminators whose hall is not climate-controlled, every day | 58 | % | US-ONET-FL | 2026-12-22 |
| boat:fr-job | France, shipwright: mostly the upkeep and restoration of boats, some new ones; studies the naval architect's plans, draws the boat at full size (épure), chooses moulded wood, plywood or solid wood, builds the skeleton, lays the planks, caulks, fits partitions, ladders and furniture | 1 | description | FR-CIDJ-CM | 2026-12-22 |
| boat:fr-yard | France, traditional yards generally have no more than about ten people; the shipwright mostly works in a team, and takes trainees and apprentices | 10 | people | FR-ISF-CM | 2026-12-22 |
| boat:fr-place | France, shipwright: mostly an employee of a boat builder or a maintenance yard; mostly in the workshop, at times outdoors on the quay; physical work in narrow spaces; hiring is rather rare, as composites replace wood | 1 | description | FR-CIDJ-CM | 2026-12-22 |
| boat:fr-bp | France, BP charpentier de marine, by apprenticeship; its holder traces, makes prototypes, runs a site and leads a team | 2 | years | FR-ISF-CM; FR-RNCP38410 | 2026-12-22 |
| boat:fr-cap | France, CAP charpentier de marine, length; CAP and BP are obtained after a first diploma in wood (carpenter, joiner, cabinetmaker) | 2 | years | FR-ISF-CM | 2026-12-22 |
| boat:fr-learn | France, CAP charpentier de marine: tracing at full size, templates, machining, laying glass cloth and resin as reinforcement, fitting, screwing, riveting and gluing, planing and sanding the hull, caulking, repair; works under a more qualified person | 8 | skills | FR-RNCP38409 | 2026-12-22 |
| boat:fr-lyc | France, schools listed for the CAP charpentier de marine: lycée Edmond Doucet (Équeurdreville-Hainneville), lycée de la mer (Gujan-Mestras), lycée Poinso-Chapuis (Marseille), and one in Quimper | 4 | schools | FR-ISF-CMF | 2026-12-22 |
| boat:fr-trad | France: no more than about fifteen yards build or repair wooden boats, out of more than 90,000 jobs in shipbuilding and repair; repair now exceeds building; when European rules limited fishing boats in the 1990s, the yards turned to pleasure craft and traditional boats | 15 | yards | FR-ISF-CM | 2026-12-22 |
| boat:fr-next | France, shipwright: may become team leader or set up a business | 2 | paths | FR-CIDJ-CM | 2026-12-22 |
