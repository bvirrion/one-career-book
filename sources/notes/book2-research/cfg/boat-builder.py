import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="boat-builder"; prefix="boat"; title="Boat builder"
intro="""Pay: the yacht-building agreement of the Netherlands, Murcia (shipwrights named), one Portuguese company agreement, posts of an Indian public shipyard, a public scale in Saudi Arabia, a sector minimum in Indonesia; estimates elsewhere.
Shared rows used: `indpay`, `indrt`, `elec`, `minw`. Not found: 2026 pay floors of the Brazilian shipbuilding conventions; ASHE percentiles of SOC 5235 (only the median is published)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("632C","Charpentiers en bois qualifiés")
_n="boat:nl-hiswa boat:nl-place"
nl=[(2422.25,2422.25,"month",12,2026,"A",_n,"Yacht-building agreement, January 2026: groups 4, 5 and 6, wood, polyester or steel; a yearly appraisal decides the raise, so the first and last amounts are shown; the years are assumed; 8\\,\\% holiday allowance on top.","group 4, first amount"),
(2422.25,3081.82,"month",12,2026,"A",_n,"","group 4"),(2516.35,3263.11,"month",12,2026,"A",_n,"","group 5"),(2658.82,3444.39,"month",12,2026,"A",_n,"","group 6")]
es=es_wood("mur",(("VI","VI"),("VI","V"),("V","IV"),("IV","IV")),"boat:es-place","Agreement of the carpentry and furniture trades of Murcia, 2026, which names shipwrights' work: helper, second-class, then first-class craftsman, the years assumed; attendance bonus on top.")
_p="boat:pt-rebo boat:pt-place elec:pt-14"
pt=[(920,920,"month",14,2026,"A",_p,"Company agreement of a tug operator, January 2026, shipwright, steps 3 to 1; one employer only, the years are assumed; 14 payments.","step 3"),(920,930,"month",14,2026,"A",_p,"","steps 3 and 2"),(930,1037.45,"month",14,2026,"A",_p,"","steps 2 and 1"),(1037.45,1037.45,"month",14,2026,"A",_p,"","step 1")]
br=[]
for p,v,t in (("0",2562.45,"the floor of a furniture fitter"),("2-3",2640.80,"the floor of a cabinetmaker or painter"),("5",2720.02,"the cabinetmaker's floor and one grade of 3\\,\\%"),("10",2801.62,"the cabinetmaker's floor and two grades of 3\\,\\%")):
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: no floor of a shipwright was found for 2026; {t.replace(chr(92)+',','').replace(chr(92)+'%','%')} in the Chapecó region (indpay:br-sc-mov, indpay:br-imb-step) is used in its place | {v:.2f} | BRL a month | IP-BR-CHAP")
    br.append((v,v,"month",13,2026,"E",f"boat:br-est-{p} indpay:br-sc-mov indpay:br-imb-step elec:br-13","Pay floors of furniture craftsmen in Santa Catarina, January 2026, in place of the shipyard floors, which were not found; 13 payments." if p=="0" else "",t))
globals()["in"]=[(196700,196700,"year","",2024,"E","indpay:in-est-0 indpay:in-asi","The mean factory wage at entry; then the shipwright posts of a public shipyard on the coast of Kerala, 2026: a contract post asking for three years of experience, a permanent one asking for five.","the survey mean less 3\\,\\% a year of service"),
(23300,23300,"month",12,2026,"S","boat:in-csl-con","","contract shipwright, overtime apart"),(41795,41795,"month",12,2026,"S","boat:in-csl-perm","","permanent shipwright, grade W6, total at the start"),(47950,47950,"month",12,2026,"E","boat:in-est-10 boat:in-csl-perm indpay:in-bhel","","the pay at five years with basic pay raised by 3\\,\\% a year")]
R.append("in-est-10 | Estimate, India, 10 years: the total of grade W6 (boat:in-csl-perm) with basic pay, dearness and housing allowance (38,655) raised by 3 % a year for five years (indpay:in-bhel), plus the fixed 3,140 | 47950 | INR a month | IN-CSL-P")
id=id_sector("boat",R,2495993,2495993,"boat:id-tegal","boat:id-tegal","The 2026 legal minimum of ship and boat repair in Tegal regency, Central Java.")
sa=sa_w("b","craftsmen")
us=("51-2051","Fiberglass Laminators and Fabricators",36910,39430,46880,54490,63760)
uk=[]
for p,v,t in (("0",24780,"the legal minimum for a full-time year"),("2-3",27820,"a third of the way from the legal minimum to the median"),("5",30860,"two thirds of the way from the legal minimum to the median"),("10",33900,"the median of the occupation")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: {t} (indpay:uk-floor, boat:uk-ashe) | {v} | GBP a year | UK-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"boat:uk-est-{p} boat:uk-ashe indpay:uk-floor","The survey of 2025 prints only the median of boat builders; the steps below it are this book's." if p=="0" else "",t))
S=SS("IP-ES-MUR","IP-BR-CHAP","IP-ID-JT","IP-IN-ASI","UK-ASHE-T14")+[
("NL-HISWA","HISWA agreement, pay tables from 1 January and 1 October 2026","https://cnvstorageprd.blob.core.windows.net/media/documents/Salaristabellen_HISWA_cao_per_1_januari_2026_en_1_oktober_2026.pdf"),
("NL-HISWA-S","Staatscourant 2025, 16760, HISWA agreement declared binding","https://zoek.officielebekendmakingen.nl/stcrt-2025-16760.pdf"),
("NL-SBB-AMT","SBB, certificate supplement Allround medewerker maritieme techniek, crebo 25597","https://s-bb.nl/media/o5ephgda/allround-medewerker-maritieme-techniek-25597-1920-nl.pdf"),
("PT-REBO","Boletim do Trabalho e Emprego 21/2026, company agreement REBONAVE","https://sitemaq.pt/wp-content/uploads/2026/06/AE-Rebonave-BTE-no-21-de-8-06-26.pdf"),
("IN-CSL-P","Cochin Shipyard, permanent workmen, notice of 5 January 2026","https://cochinshipyard.in/uploads/career/211515b1fb9e908352a409d729bf4f19.pdf"),
("IN-CSL-C","Cochin Shipyard, contract workmen, notice of 20 January 2026","https://cochinshipyard.in/uploads/career/3f42ff72495098e71dc62d9c0fb409a4.pdf"),
("ES-RD90","Real Decreto 90/2018, Técnico en Mantenimiento de Estructuras de Madera y Mobiliario de Embarcaciones de Recreo","https://www.boe.es/boe/dias/2018/03/03/pdfs/BOE-A-2018-2998.pdf"),
("ES-RD91","Real Decreto 91/2018, Técnico en Mantenimiento de Embarcaciones de Recreo","https://boe.es/boe/dias/2018/03/03/pdfs/BOE-A-2018-2999.pdf"),
("BR-FIC","Guia Pronatec de Cursos FIC, 3rd edition (as read for `indrt`)","sources/ledger/study-industrial-routes.md"),
("UK-NCS-BB","National Careers Service, job profile Boat builder","https://nationalcareers.service.gov.uk/job-profiles/boat-builder"),
("UK-ST0059","Skills England, apprenticeship standard ST0059 Boatbuilder","https://skillsengland.education.gov.uk/apprenticeships/st0059-v1-3"),
("UK-HSE-PP14","Health and Safety Executive, Styrene control in fibre-reinforced plastics contact moulding, PPIS14","https://www.hse.gov.uk/PUBNS/ppis14.pdf"),
("US-ONET-FL","O*NET OnLine, Fiberglass Laminators and Fabricators 51-2051.00","https://www.onetonline.org/link/details/51-2051.00"),
]
R+=[
"nl-hiswa | Netherlands, wooden and plastic yacht building, pay for 38 hours a week from 1 January 2026, first and last amount: group 4 2,422.25 and 3,081.82; group 5 2,516.35 and 3,263.11; group 6 2,658.82 and 3,444.39; from 1 October group 5 2,554.10 and 3,312.06 | 2422.25--3444.39 | EUR a month | NL-HISWA",
"nl-place | Netherlands: group 4 is the worker with a level 2 diploma who works under guidance, group 5 the all-round worker with level 3 who works alone, group 6 level 4; this book places entry and two to three years in 4, five years in 5, ten in 6 | 3 | groups | NL-HISWA-S",
"nl-groups | Netherlands: group 4 is told the order and the method of the work; group 5 may change the order, chooses tools and materials, finds faults and guides a colleague of a lower level | 2 | groups | NL-HISWA-S",
"nl-raise | Netherlands: the pay tables have a first and a last amount for each group and no steps between; the raise follows the yearly appraisal | 1 | rule | NL-HISWA-S",
"nl-scope | Netherlands, the agreement covers building, fitting out, rigging, equipping and making ready to sail in wooden and plastic yacht building, and the services around water recreation | 1 | scope | NL-HISWA-S",
"nl-amt | Netherlands, allround medewerker maritieme techniek, mbo level 3: builds, services and repairs vessels, guides less experienced workers; average length; entry with a vmbo diploma of the kader, mixed or theoretical path | 3 | years | NL-SBB-AMT",
"nl-bbl | Netherlands: on the working path (bbl) four days a week in a training firm and one at school; on the school path (bol) 20 to 60 % of the time is practice | 4 / 1 | days a week | NL-SBB-AMT",
"nl-free | Netherlands, allround medewerker maritieme techniek: not a regulated profession; next step the level 4 course engineer maritieme techniek, or level 3 in ship interiors or mechatronics | 1 | rule | NL-SBB-AMT",
"es-place | Spain, Murcia: helper at entry, helper to second class after two to three years, second to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-MUR",
"es-title | Spain, middle-grade title in maintenance of wooden structures and furniture of pleasure craft: 2,000 hours; posts: carpenter fitting or repairing furniture on board, and shipwright (carpintero de ribera) for structures, hulls and decks | 2000 | hours | ES-RD90",
"es-duties | Spain, same title: finds damage in structure, hull, deck and interior, asks the customer, plans the repair, rebuilds hulls and decks, fits furniture, prepares surfaces and paints, looks after the machines | 7 | duties | ES-RD90",
"es-wood | Spain, royal decree of 2018: new materials leave the wooden boat a marginal thing, but shipwrights' work is gaining importance in the upkeep and building of traditional boats; decks and interiors still use wood | 1 | statement | ES-RD90",
"es-refit | Spain, royal decree of 2018: refit, the alteration or adaptation of all kinds of sport boats, is gaining great importance; firms tend to specialise, while small ones look after the whole boat | 1 | statement | ES-RD91",
"pt-rebo | Portugal, tug company REBONAVE, basic pay from 1 January 2026: shipwright (carpinteiro naval) step 3 920.00, step 2 930.00, step 1 1,037.45; foreman, steps 3 to 1, 1,037.45 to 1,220.52 | 920.00--1220.52 | EUR a month | PT-REBO",
"pt-place | Portugal: step 3 at entry, 3 to 2 after two to three years, 2 to 1 at five, 1 at ten, the years assumed by this book | 3 | steps | PT-REBO",
"br-fic-naval | Brazil, short course Carpinteiro Naval: makes and repairs wooden structures of boats, transfers the measures of the design to the wood, laminates and shapes, fits floors, stems and doors; primary school completed | 200 | hours | BR-FIC",
"br-fic-lam | Brazil, short course for laminators and painters of fibreglass boats; part of lower secondary school | 160 | hours | BR-FIC",
"in-csl-con | India, Cochin Shipyard, contract workmen, January 2026: Shipwright Wood, 4 posts, ITI trade certificate and three years of experience, 23,300 a month and up to 5,830 for extra hours | 23300 | INR a month | IN-CSL-C",
"in-csl-perm | India, Cochin Shipyard, permanent workmen, January 2026: Shipwright Wood, 4 posts, grade W6 (22,500--73,750); basic pay 22,500, dearness allowance 11,655, housing 4,500, other 3,140, in all 41,795; class 10, ITI and national apprenticeship certificate as shipwright (carpenter), five years as a carpenter in a shipyard or other firm | 41795 | INR a month | IN-CSL-P",
"in-csl-sel | India, Cochin Shipyard, permanent workmen: online test of 30 marks in 35 minutes, 20 of them on the trade, then a practical test of 70; half of the marks in each to pass, less for reserved posts; up to six candidates called for a post | 30 / 70 | marks | IN-CSL-P",
"in-csl-prac | India, Cochin Shipyard, contract workmen: chosen by a practical test of 100 marks, 50 to pass, less for reserved posts | 100 | marks | IN-CSL-C",
"id-tegal | Indonesia, Central Java, sector minimum wage 2026 for repair of ships and boats, regency of Tegal | 2495993 | IDR a month | IP-ID-JT",
"uk-tasks | United Kingdom, boat builder: plans the work from the design, makes decks and hulls from fibreglass and laminates, makes and fits wooden furniture, joins sections by welding or resin, services engines, renews electrics and plumbing, installs navigation equipment, varnishes and paints, checks safety and quality | 9 | tasks | UK-NCS-BB",
"uk-ncs | United Kingdom, boat builder, starter to experienced pay | 24000--42000 | GBP a year | UK-NCS-BB",
"uk-hours | United Kingdom, boat builder, typical week; evenings, weekends or bank holidays as customers demand | 40--47 | hours a week | UK-NCS-BB",
"uk-app | United Kingdom, level 3 Boatbuilder apprenticeship, 3 to 4 years; usually 5 GCSEs at grades 9 to 4 with English and mathematics | 3--4 | years | UK-NCS-BB",
"uk-direct | United Kingdom, direct application with experience in joinery, electrics, engineering, welding or plumbing; private courses from a few days to several months | 5 | trades | UK-NCS-BB",
"uk-coast | United Kingdom, boat builders have to be willing to move: yards and training providers are on the coast | 1 | rule | UK-NCS-BB",
"uk-env | United Kingdom, boat builder: workshop, marina or shipyard; physically demanding, at height, outdoors in all weathers; protective clothing | 3 | places | UK-NCS-BB",
"uk-next | United Kingdom, boat builder: with experience marine technician or engineer; boat design, surveying, yard management, sales and support | 5 | posts | UK-NCS-BB",
"uk-app-emp | England, employers that wrote the Boatbuilder standard, among others: Berthon, Oyster Yachts, Pendennis, Princess Yachts, Royal National Lifeboat Institution, Sunseeker | 6 | employers | UK-ST0059",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5235 Boat and ship builders and repairers, full-time employee jobs: median gross annual pay; no percentile is published | 33897 | GBP a year | UK-ASHE-T14",
"uk-styrene | United Kingdom, styrene from the resin irritates nose, throat and lungs, and can cause headache, drowsiness and lack of concentration; workplace limit 100 parts per million over eight hours, 250 over 15 minutes | 100 / 250 | ppm | UK-HSE-PP14",
"uk-pocket | United Kingdom, styrene can gather in pockets inside deep moulds; the level there has to be measured if the workers have no breathing equipment fed with air | 1 | rule | UK-HSE-PP14",
"us-tasks | United States, fibreglass laminators: clean, check and wax the mould, choose the cut mats and cloth, mix catalyst into resin, wet the cloth and press it into the mould, roll out air bubbles, spray chopped fibre, bond wooden strips to decks and cabins of boats, trim, check for bubbles by eye and by tapping, repair | 10 | tasks | US-ONET-FL",
"us-jobs | United States, fibreglass laminators in all industries, employees in 2025; growth to 2035 5 to 6 %; openings a year on average 1,700 | 16300 | jobs | US-ONET-FL",
"us-entry | United States, fibreglass laminators: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-FL",
"us-gear | United States, fibreglass laminators who wear breathing protection or other special equipment every day | 88 | % | US-ONET-FL",
"us-dust | United States, fibreglass laminators exposed to contaminants every day | 76 | % | US-ONET-FL",
"us-noise | United States, fibreglass laminators exposed to disturbing noise every day | 83 | % | US-ONET-FL",
"us-stand | United States, fibreglass laminators who stand almost all the time | 97 | % | US-ONET-FL",
"us-bend | United States, fibreglass laminators who bend or twist almost all the time | 53 | % | US-ONET-FL",
"us-press | United States, fibreglass laminators under time pressure every day | 74 | % | US-ONET-FL",
"us-week | United States, fibreglass laminators whose usual week is more than 40 hours | 34 | % | US-ONET-FL",
"us-team | United States, fibreglass laminators for whom work in a team is extremely important | 55 | % | US-ONET-FL",
"us-auto | United States, fibreglass laminators whose job is not automated at all 48, slightly 31 | 48 / 31 | % | US-ONET-FL",
"us-hot | United States, fibreglass laminators whose hall is not climate-controlled, every day | 58 | % | US-ONET-FL",
]
S+=[
('FR-CIDJ-CM', 'CIDJ, Charpentier de marine (31 May 2026)', 'https://www.cidj.com/s-orienter/metiers/charpentier-charpentiere-de-marine'),
('FR-ISF-CM', 'Institut pour les Savoir-Faire Français, job sheet Charpentier de marine', 'https://www.institut-savoirfaire.fr/les-metiers-dart/architecture-et-patrimoine-bati/charpentier-de-marine'),
('FR-ISF-CMF', 'Institut pour les Savoir-Faire Français, training directory, charpentier de marine', 'https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=charpentier%20de%20marine&training_type=initial'),
('FR-RNCP38409', 'France compétences, RNCP38409, CAP Charpentier de marine', 'https://www.francecompetences.fr/recherche/rncp/38409/'),
('FR-RNCP38410', 'France compétences, RNCP38410, BP Charpentier de marine', 'https://www.francecompetences.fr/recherche/rncp/38410/'),
]
R+=[
"fr-job | France, shipwright: mostly the upkeep and restoration of boats, some new ones; studies the naval architect's plans, draws the boat at full size (épure), chooses moulded wood, plywood or solid wood, builds the skeleton, lays the planks, caulks, fits partitions, ladders and furniture | 1 | description | FR-CIDJ-CM",
'fr-yard | France, traditional yards generally have no more than about ten people; the shipwright mostly works in a team, and takes trainees and apprentices | 10 | people | FR-ISF-CM',
'fr-place | France, shipwright: mostly an employee of a boat builder or a maintenance yard; mostly in the workshop, at times outdoors on the quay; physical work in narrow spaces; hiring is rather rare, as composites replace wood | 1 | description | FR-CIDJ-CM',
'fr-bp | France, BP charpentier de marine, by apprenticeship; its holder traces, makes prototypes, runs a site and leads a team | 2 | years | FR-ISF-CM; FR-RNCP38410',
'fr-cap | France, CAP charpentier de marine, length; CAP and BP are obtained after a first diploma in wood (carpenter, joiner, cabinetmaker) | 2 | years | FR-ISF-CM',
'fr-learn | France, CAP charpentier de marine: tracing at full size, templates, machining, laying glass cloth and resin as reinforcement, fitting, screwing, riveting and gluing, planing and sanding the hull, caulking, repair; works under a more qualified person | 8 | skills | FR-RNCP38409',
'fr-lyc | France, schools listed for the CAP charpentier de marine: lycée Edmond Doucet (Équeurdreville-Hainneville), lycée de la mer (Gujan-Mestras), lycée Poinso-Chapuis (Marseille), and one in Quimper | 4 | schools | FR-ISF-CMF',
'fr-trad | France: no more than about fifteen yards build or repair wooden boats, out of more than 90,000 jobs in shipbuilding and repair; repair now exceeds building; when European rules limited fishing boats in the 1990s, the yards turned to pleasure craft and traditional boats | 15 | yards | FR-ISF-CM',
'fr-next | France, shipwright: may become team leader or set up a business | 2 | paths | FR-CIDJ-CM',
]
