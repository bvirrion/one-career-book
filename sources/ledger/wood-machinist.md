# Ledger --- Wood machinist (prefix `woodmac`), Book 2, written 2026-12-22

Pay: agreements in four countries, a public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-7042, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-7042.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-NL-IBM | Interior-fitting and furniture agreement 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-RIOJA | La Rioja wood industries agreement 2024--2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-CCT37 | Construction agreement, BTE 37/2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-CHAP | Chapecó pay notice, January 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-WM | O*NET OnLine, Woodworking Machine Setters, Operators, and Tenders, Except Sawing 51-7042.00 | https://www.onetonline.org/link/details/51-7042.00 |
| UK-NCS-WM | National Careers Service, job profile Wood machinist | https://nationalcareers.service.gov.uk/job-profiles/wood-machinist |
| UK-ST0531 | Skills England, apprenticeship standard ST0531 Wood product manufacturing operative | https://skillsengland.education.gov.uk/apprenticeships/st0531-v1-0 |
| UK-HSE-L114 | Health and Safety Executive, Safe use of woodworking machinery, Approved Code of Practice L114 | https://books.hse.gov.uk/gempdf/L114.pdf |
| UK-HSE-WF | Health and Safety Executive, Woodworking: frequently asked questions | https://www.hse.gov.uk/woodworking/faqs.htm |
| UK-HSE-WS | Health and Safety Executive, Woodworking: sawmilling | https://www.hse.gov.uk/woodworking/sawmills.htm |
| UK-HSE-WN | Health and Safety Executive, Woodworking: noise | https://www.hse.gov.uk/woodworking/noise.htm |
| UK-HSE-WD | Health and Safety Executive, Woodworking: wood dust | https://www.hse.gov.uk/woodworking/wooddust.htm |
| FR-RNCP37304 | France compétences, RNCP37304, CAP Conducteur-opérateur de scierie | https://www.francecompetences.fr/recherche/rncp/37304/ |
| FR-RNCP37308 | France compétences, RNCP37308, bac pro Technicien de fabrication bois et matériaux associés | https://www.francecompetences.fr/recherche/rncp/37308/ |
| FR-MFB-CS | Métiers Forêt Bois, CAP Conducteur-opérateur de scierie | https://www.metiers-foret-bois.org/diplomes/cap-conducteur-operateur-de-scierie |
| FR-MFB-TF | Métiers Forêt Bois, bac pro Technicien de fabrication bois et matériaux associés | https://www.metiers-foret-bois.org/diplomes/bac-pro-technicien-de-fabrication-bois-et-materiaux-associes |
| FR-CIDJ-PS | CIDJ, Conducteur de portique de scierie | https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-portique-de-scierie |
| FR-AGRESTE | Agreste, Récolte de bois et production de sciages en 2023 (Chiffres et données, January 2025), table of firms by region | https://agreste.agriculture.gouv.fr/agreste-web/download/publication/publie/Chd2501/cd2025-1_BoisSciages2023.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| woodmac:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 627D Ouvriers qualifiés de scierie, de la menuiserie industrielle et de l'ameublement, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| woodmac:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (woodmac:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| woodmac:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (woodmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| woodmac:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (woodmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| woodmac:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (woodmac:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| woodmac:us-oes | United States, wages of Woodworking Machine Setters, Operators, and Tenders, Except Sawing (SOC 51-7042), May 2025: P10 32,110, P25 37,100, median 43,380, P75 48,720, P90 56,830 | 43380 | USD a year | ONET-W | 2026-12-22 |
| woodmac:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (woodmac:us-oes) | 32110 | USD a year | ONET-W | 2026-12-22 |
| woodmac:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (woodmac:us-oes) | 37100 | USD a year | ONET-W | 2026-12-22 |
| woodmac:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (woodmac:us-oes) | 40240 | USD a year | ONET-W | 2026-12-22 |
| woodmac:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (woodmac:us-oes) | 43380 | USD a year | ONET-W | 2026-12-22 |
| woodmac:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8131 Paper and wood machine operatives, full-time employee jobs (11.0 thousand): gross annual pay, P20 24,291, P25 25,593, median 29,951, P75 34,826 | 29951 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| woodmac:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (woodmac:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| woodmac:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (woodmac:uk-ashe) | 25590 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| woodmac:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (woodmac:uk-ashe) | 27770 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| woodmac:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (woodmac:uk-ashe) | 29950 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| woodmac:br-est-5 | Estimate, Brazil, 5 years: the floor of a sawyer or machine operator (indpay:br-sc-mad) times one grade of 3 % (indpay:br-imb-step): 2,640.80 x 1.03 | 2720.02 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| woodmac:br-est-10 | Estimate, Brazil, 10 years: the floor of a sawyer or machine operator (indpay:br-sc-mad) times two grades of 3 % (indpay:br-imb-step): 2,640.80 x 1.0609 | 2801.62 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| woodmac:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.0315 (indpay:id-sen) | 2843000--3818000 | IDR a month | IP-ID-JT | 2026-12-22 |
| woodmac:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.064 (indpay:id-sen) | 2933000--3939000 | IDR a month | IP-ID-JT | 2026-12-22 |
| woodmac:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.1677 (indpay:id-sen) | 3219000--4322000 | IDR a month | IP-ID-JT | 2026-12-22 |
| woodmac:nl-place | Netherlands, wood machine operator: group C (operator A) at entry and after two to three years, D (operator B) at five, E (wood machinist) at ten, the years assumed by this book | 3 | groups | IP-NL-IBM | 2026-12-22 |
| woodmac:es-place | Spain, La Rioja: machine helper at entry, planer hand or second-class sawyer after two to three years, up to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-RIOJA | 2026-12-22 |
| woodmac:pt-place | Portugal, wood machine posts: pre-craftsman or second class at entry, second to first class after two to three years, first class or wood machinist at five, first-class wood machinist at ten, the years assumed by this book | 4 | classes | IP-PT-CCT37 | 2026-12-22 |
| woodmac:us-tasks | United States, woodworking machine operators: set up, program and run drill presses, lathes, shapers, routers, sanders and planers; make trial cuts; watch and correct the machine; examine the stock for flaws; fit and adjust blades, cutterheads, boring bits and sanding belts; check the finished parts with hands, rules and gauges | 6 | tasks | US-ONET-WM | 2026-12-22 |
| woodmac:us-jobs | United States, woodworking machine operators except sawing, employees in 2025; openings a year on average 5,300; the number of jobs is projected to fall until 2035 | 60900 | jobs | US-ONET-WM | 2026-12-22 |
| woodmac:us-dust | United States, woodworking machine operators exposed to contaminants every day | 99 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-noise | United States, woodworking machine operators exposed to disturbing noise every day | 87 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-hazard | United States, woodworking machine operators exposed to hazardous equipment every day | 86 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-stand | United States, woodworking machine operators who stand almost all the time | 88 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-repeat | United States, woodworking machine operators who make the same movements almost all the time | 67 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-hot | United States, woodworking machine operators whose hall is not climate-controlled, every day | 92 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-week | United States, woodworking machine operators whose usual week is 40 hours 58, more than 40 hours 37 | 58 / 37 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-press | United States, woodworking machine operators under time pressure every day | 49 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-entry | United States, woodworking machine operators: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-WM | 2026-12-22 |
| woodmac:uk-tasks | United Kingdom, wood machinist: follows technical drawings, works out amount and type of timber, measures and marks out, cuts and shapes with saws, planes and routers, runs CNC equipment, checks quality; workshop or sawmill, dusty, physical and noisy | 6 | tasks | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-ncs | United Kingdom, wood machinist, starter to experienced pay | 23000--31000 | GBP a year | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-hours | United Kingdom, wood machinist, typical week; evenings, weekends or shifts possible | 40--43 | hours a week | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-app | United Kingdom, level 2 apprenticeships, among them wood machinist and wood product manufacturing operative, around 2 years; some GCSEs usually asked | 2 | years | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-assist | United Kingdom, a person can start as labourer in construction or assistant in a wood products or furniture firm, then specialise in machining after on-the-job training | 1 | rule | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-next | United Kingdom, wood machinist: with experience workshop supervisor or manager; furniture making, shopfitting, kitchen and bathroom installation | 5 | posts | UK-NCS-WM | 2026-12-22 |
| woodmac:uk-prod | England, wood product manufacturing: roof components, windows, doors, staircases and other timber products in large, repetitive series; job titles machinist, CNC operative, finishing operative, assembler | 4 | titles | UK-ST0531 | 2026-12-22 |
| woodmac:uk-app-emp | England, employers that wrote the standard, among others: Arbor Forest Products, Barnsdale Windows, Cotswold Manufacturing, Neville Joinery, Patchett Joinery, Stairways | 6 | employers | UK-ST0531 | 2026-12-22 |
| woodmac:uk-acc | United Kingdom, woodworking has one of the highest accident rates in manufacturing; contact with moving machine parts keeps the major injury rate above the average of manufacturing; working against the grain can cause kickback of the piece | 1 | rule | UK-HSE-L114 | 2026-12-22 |
| woodmac:uk-cut | United Kingdom, of 125 accidents investigated on machines that shape wood on several sides, access to the running cutters was necessary in only 17; most could have been prevented if the cutters had stopped first | 17 of 125 | accidents | UK-HSE-WF | 2026-12-22 |
| woodmac:uk-saw | United Kingdom, sawmilling: major injury rate more than two and a half times that of general manufacturing | 2.5 | times | UK-HSE-WS | 2026-12-22 |
| woodmac:uk-db | United Kingdom, noise of woodworking machines: vertical spindle moulder about 100 decibels, thicknesser 104, multi-cutter moulder 105; controls are required from 85 | 100--105 | dB | UK-HSE-WN | 2026-12-22 |
| woodmac:uk-lev | United Kingdom, dust extraction at woodworking machines is required, with an examination at least every 14 months; hardwood dust can cause cancer of the nose | 14 | months | UK-HSE-WD | 2026-12-22 |
| woodmac:uk-young | United Kingdom, high-risk woodworking machines are not for people under 18 without the necessary competence and maturity, training included; work for training is allowed under proper supervision | 18 | years | UK-HSE-L114 | 2026-12-22 |
| woodmac:uk-comp | United Kingdom, employers have to satisfy themselves that trained workers can demonstrate competence in the work expected of them; training is given for the class and type of machine | 1 | rule | UK-HSE-L114 | 2026-12-22 |
| woodmac:uk-dutymore | England, wood product manufacturing operative: finds defects of materials and machines before and during the run, sands and positions parts, joins them with fixings and adhesives, applies stains, sealers and paints, fits hardware and glass, corrects faults, packs and stores | 7 | duties | UK-ST0531 | 2026-12-22 |
| woodmac:uk-know | England, wood product manufacturing operative: knows kinds of wood and boards such as MDF and plywood, sanding grits and their order, adhesives, CNC programs and their tools, start-up and shut-down of machines, reuse and recycling of waste | 6 | subjects | UK-ST0531 | 2026-12-22 |
| woodmac:uk-mach18 | United Kingdom, high-risk woodworking machines: every hand-fed machine, and however they are fed saws with a circular blade or band, planers used for surfacing and vertical spindle moulders | 4 | kinds of machine | UK-HSE-L114 | 2026-12-22 |
| woodmac:us-team | United States, woodworking machine operators for whom work in a team is extremely important | 46 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-temp | United States, woodworking machine operators exposed to very hot or cold temperatures every day 25, at least once a week 33 | 25 / 33 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-bend | United States, woodworking machine operators who bend or twist the body almost all the time | 47 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-auto | United States, woodworking machine operators whose job is slightly automated 48, not at all 24 | 48 / 24 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-exact | United States, woodworking machine operators for whom exactness is extremely important | 55 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-sched | United States, woodworking machine operators with a regular schedule | 91 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-ppe | United States, woodworking machine operators who wear ordinary protective equipment every day | 79 | % | US-ONET-WM | 2026-12-22 |
| woodmac:us-resp | United States, woodworking machine operators with very high responsibility for the safety of other workers | 37 | % | US-ONET-WM | 2026-12-22 |
| woodmac:fr-job | France, CAP conducteur-opérateur de scierie: chooses the logs by the order, marks the cuts so as to get the most out of the log, removes foreign bodies, cross-cuts and debarks; mounts and sets the saws, saws within the time given; dries, treats, sorts and stacks; resharpens tools, first-level maintenance | 8 | activities | FR-RNCP37304 | 2026-12-22 |
| woodmac:fr-cabin | France, crane operator of a sawmill: unloads the logs, stores them by species, diameter and length, feeds the machines by the day's instructions, alone in the cabin; exposed to dust; has to hold the CACES for overhead and gantry cranes; a beginner has the minimum wage (minw:fr-smic); next post head of the log yard | 1 | description | FR-CIDJ-PS | 2026-12-22 |
| woodmac:fr-mills | France, 2023: firms with a sawmill, 298 of them in Auvergne-Rhône-Alpes, 197 in Nouvelle-Aquitaine, 173 in Grand Est, 160 in Bourgogne-Franche-Comté | 1162 | firms | FR-AGRESTE | 2026-12-22 |
| woodmac:fr-cap | France, CAP conducteur-opérateur de scierie, after lower secondary; five schools in the whole country; next step the bac pro technicien de scierie | 2 | years | FR-MFB-CS | 2026-12-22 |
| woodmac:fr-bac | France, bac pro technicien de fabrication bois et matériaux associés: 3 years after lower secondary, 2 after a CAP of the same field; 44 schools in the whole country, 38 of them full-time, 21 with apprentices | 2--3 | years | FR-MFB-TF | 2026-12-22 |
| woodmac:fr-next | France, same bac pro: workshop technician for small and medium series; follows and checks the production, may take responsibility in a team; one job named is sawmill manager | 1 | description | FR-RNCP37308 | 2026-12-22 |
