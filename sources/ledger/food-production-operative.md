# Ledger --- Food production operative (prefix `foodop`), Book 2, written 2026-12-22

Pay: indicative cells in France, the later points of Brazil, India, Indonesia, the US and the UK.
Shared rows used: `indpay`, `indrt`, `minw`, `stappr`, `elec`, `plineop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-3092, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-3092.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| US-OOH-FOOD | US Bureau of Labor Statistics, Occupational Outlook Handbook, Food Processing Equipment Workers | https://www.bls.gov/ooh/production/food-and-tobacco-processing-workers.htm |
| US-ONET-FB | O*NET OnLine, Food Batchmakers 51-3092.00, tasks and work context | https://www.onetonline.org/link/details/51-3092.00 |
| US-CFR117 | eCFR, 21 CFR 117.4, qualifications of individuals who manufacture, process, pack or hold food | https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-117/subpart-A/section-117.4 |
| UK-NCS-FF | National Careers Service, job profile Food factory worker | https://nationalcareers.service.gov.uk/job-profiles/food-factory-worker |
| UK-ST0199 | Skills England, apprenticeship standard ST0199 Food and drink process operator, version 1.2 | https://skillsengland.education.gov.uk/apprenticeships/st0199-v1-2 |
| EU-852-8 | Regulation (EC) 852/2004 on the hygiene of foodstuffs, annex II, chapter VIII | https://www.legislation.gov.uk/eur/2004/852/annex/II/chapter/VIII |
| EU-852-12 | Regulation (EC) 852/2004 on the hygiene of foodstuffs, annex II, chapter XII | https://www.legislation.gov.uk/eur/2004/852/annex/II/chapter/XII |
| NL-FNV-ZOET | FNV, cao Zoetwarenindustrie, 1 October 2026 to 1 October 2027 | https://www.fnv.nl/getmedia/9ecf1202-4057-4d27-a229-58b30c11cd7c/1565-zoetwarenindustrie-cao-01-10-2024-tm-30-09-2026-v06052025.pdf?ext=.pdf |
| ES-BOE-LAC | BOE-A-2026-8859, industrias lácteas y sus derivados, provisional pay tables 2026 | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-8859 |
| IP-PT-LAT | Portugal, dairy agreement 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| SA-MOMAH | Ministry of Municipalities and Housing, Issuance of Health Certificate | https://momah.gov.sa/en/node/7069 |
| IN-FICSI | Food Industry Capacity and Skill Initiative, list of qualifications with practical guides | https://www.ficsi.in/practical-guides |
| FR-AGRO | Agrorientation, CAP agricole Opérateur en industries agroalimentaires | https://www.agrorientation.com/trouver-ma-formation/trouver-une-formation/cap-agricole-operateur-en-industries-agroalimentaires |
| FR-RNCP38876 | France compétences, RNCP38876, CAP agricole Opérateur en industries agroalimentaires | https://www.francecompetences.fr/recherche/rncp/38876/ |
| FR-RNCP37699 | France compétences, RNCP37699, bac pro Production en industries pharmaceutiques, alimentaires et cosmétiques | https://www.francecompetences.fr/recherche/rncp/37699/ |
| FR-YVETOT | Campus d'Yvetot, bac pro PIPAC | https://campus-yvetot.fr/formation-diplomante/bac-professionnel-production-en-industries-pharmaceutiques-alimentaires-et-cosmetiques-pipac-lycee/ |
| FR-HAVEL | Lycée Václav Havel (Bègles), bac pro PIPAC | http://www.lyceevaclavhavel.fr/nos-formations/bac-professionnel-bio-industries-de-transformation-bit |
| FR-CIDJ-OF | CIDJ, Opérateur de fabrication agroalimentaire | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-de-fabrication-agroalimentaire |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| foodop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 674C Autres ouvriers de production non qualifiés : industrie agroalimentaire, full-time jobs held all year, median band of gross annual pay by age: 19-22 24 000 à 25 999 euros; 23-26 26 000 à 27 999 euros; 27-30 28 000 à 29 999 euros; 31-34 28 000 à 29 999 euros; all ages 28 000 à 29 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foodop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (foodop:fr-bts), work taken to start at about 20, age group ages 19--22 | 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foodop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (foodop:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foodop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (foodop:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foodop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (foodop:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foodop:us-oes | United States, wages of Food Batchmakers (SOC 51-3092), May 2025: P10 31,990, P25 36,350, median 42,290, P75 49,670, P90 58,940 | 42290 | USD a year | ONET-W | 2026-12-22 |
| foodop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (foodop:us-oes) | 31990 | USD a year | ONET-W | 2026-12-22 |
| foodop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (foodop:us-oes) | 36350 | USD a year | ONET-W | 2026-12-22 |
| foodop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (foodop:us-oes) | 39320 | USD a year | ONET-W | 2026-12-22 |
| foodop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (foodop:us-oes) | 42290 | USD a year | ONET-W | 2026-12-22 |
| foodop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8111 Food, drink and tobacco process operatives, full-time employee jobs (123.0 thousand): gross annual pay, P10 21,536, P25 24,491, median 28,442, P75 33,919 | 28442 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| foodop:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (foodop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| foodop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (foodop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| foodop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (foodop:uk-ashe) | 26470 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| foodop:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (foodop:uk-ashe) | 28440 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| foodop:br-est-5 | Estimate, Brazil, 5 years: the entry range (minw:br-sm, indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step): 1,621.00 x 1.03; 2,250.04 x 1.03 | 1669.63--2317.54 | BRL a month | IP-BR-IMB | 2026-12-22 |
| foodop:br-est-10 | Estimate, Brazil, 10 years: the entry range (minw:br-sm, indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step): 1,621.00 x 1.0609; 2,250.04 x 1.0609 | 1719.72--2387.07 | BRL a month | IP-BR-IMB | 2026-12-22 |
| foodop:uk-tasks | United Kingdom, food factory worker: move raw materials from storage; start-up checks; control machines that process food; add ingredients to blenders and mixers; monitor temperature gauges; quality checks; report faults to line supervisors; clean machines for the next run | 8 | tasks | UK-NCS-FF | 2026-12-22 |
| foodop:uk-pay | United Kingdom, food factory worker, average pay shown: starter 21,000, experienced 28,000; 40 to 44 hours a week, evenings, weekends and bank holidays, on shifts | 21000--28000 | GBP a year | UK-NCS-FF | 2026-12-22 |
| foodop:uk-entry | United Kingdom, food factory worker: apprenticeship (some GCSEs, usually with English and maths) or direct application; experience on a production line helps; hot, noisy or cool workplace, protective clothing | 1 rule | rule | UK-NCS-FF | 2026-12-22 |
| foodop:uk-prog | United Kingdom, food factory worker: with experience, shift supervisor or quality control; certificate in food team leading | 1 rule | rule | UK-NCS-FF | 2026-12-22 |
| foodop:uk-st | England, food and drink process operator apprenticeship ST0199, level 2: typical duration, with at least 326 hours of training | 12 | months | UK-ST0199 | 2026-12-22 |
| foodop:uk-st-do | England, food and drink process operator: ten duties, among them processing, support of start-up and changeovers, quality, output against targets, handover, briefings, improvement, hygiene, stock, audits; written standard procedures; direct supervision; shifts | 10 | duties | UK-ST0199 | 2026-12-22 |
| foodop:uk-st-prod | England, food and drink process operator, products named: biscuits, cakes, confectionery, fresh fruit, ready meals, sandwiches, salads, soft drinks, wraps | 9 | products | UK-ST0199 | 2026-12-22 |
| foodop:uk-st-emp | England, employers that wrote the food and drink process operator standard, among them Bakkavor, Coca Cola, Ferrero, KP Snacks, Mars Wrigley, Morrisons, Moy Park, Müller, Nestlé | 9 | firms named | UK-ST0199 | 2026-12-22 |
| foodop:eu-hyg | European Union, food hygiene regulation 852/2004: everyone in a food-handling area keeps a high degree of personal cleanliness and wears clean, suitable, where necessary protective clothing; nobody with an illness that food can transmit, infected wounds or diarrhoea may handle food | 1 rule | rule | EU-852-8 | 2026-12-22 |
| foodop:eu-train | European Union, same regulation: food handlers are supervised and instructed or trained in food hygiene, in keeping with their work; those who run the hazard-analysis procedure are trained in it | 1 rule | rule | EU-852-12 | 2026-12-22 |
| foodop:us-train | United States: people who make, process, pack or hold food must be qualified for their duties and trained in the principles of food hygiene and food safety, with employee health and personal hygiene | 1 rule | rule | US-CFR117 | 2026-12-22 |
| foodop:sa-cert | Saudi Arabia: health certificate for workers of food and public-health establishments: application on the Balady platform, check of the profession, medical examination, health education course in the cities that offer it, fee; about ten days | 10 | days | SA-MOMAH | 2026-12-22 |
| foodop:us-ooh | United States, food processing equipment workers, jobs in 2025: 297,000, of which food manufacturing 78 %, retail 6 %, employment services 4 % | 297000 | jobs | US-OOH-FOOD | 2026-12-22 |
| foodop:us-ooh-train | United States: some posts ask for no diploma, others for a high-school diploma; a few weeks to a few months of training on the job | weeks--months | training | US-OOH-FOOD | 2026-12-22 |
| foodop:us-ooh-env | United States: heat near cooking equipment, cold when handling refrigerated or frozen goods, loud machines, standing for most of the shift, boxes of up to 50 pounds; early mornings, evenings and nights; some posts seasonal; operators of roasting, baking and cooking machines have some of the highest rates of injury and illness of all occupations | 50 | pounds | US-OOH-FOOD | 2026-12-22 |
| foodop:us-ooh-pay | United States, median pay May 2025: all food processing equipment workers 41,230; roasting, baking and drying operators 44,810; batchmakers 42,290; cooking machine operators 41,590; others 39,680; through employment services 35,710 | 35710--44810 | USD a year | US-OOH-FOOD | 2026-12-22 |
| foodop:us-ooh-look | United States, food processing equipment workers, projected change in jobs 2025--2035 (all occupations 3); 36,600 openings a year; demand for prepared food adds jobs, automatic weighing and mixing removes some | 5 | % | US-OOH-FOOD | 2026-12-22 |
| foodop:us-tasks | United States, food batchmakers: record batch data (ingredients, temperature, test results, cycle time); clean and sterilise vats; set up and run machines that cook, mix and blend; weigh and measure; follow recipes for flavour, texture and colour | 6 | tasks | US-ONET-FB | 2026-12-22 |
| foodop:us-pace | United States, food batchmakers for whom keeping pace with the equipment is extremely important 57, very important 30 | 57 / 30 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-press | United States, food batchmakers under time pressure every day | 67 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-ppe | United States, food batchmakers who wear common protective equipment every day | 87 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-noise | United States, food batchmakers exposed to distracting or uncomfortable noise every day | 64 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-temp | United States, food batchmakers exposed to very hot or cold temperatures every day 24, never 40 | 24 / 40 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-rep | United States, food batchmakers making repetitive motions almost all the time 35, more than half the time 28 | 35 / 28 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-auto | United States, food batchmakers whose job is moderately automated 40, slightly automated 26 | 40 / 26 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-safe | United States, food batchmakers with very high responsibility for the health and safety of others | 56 | % | US-ONET-FB | 2026-12-22 |
| foodop:us-week | United States, food batchmakers who work 40 hours a week 47, more than 40 hours 39 | 47 / 39 | % | US-ONET-FB | 2026-12-22 |
| foodop:nl-zoet | Netherlands, confectionery agreement, group 4 (production worker B), pay per period of four weeks from 1 October 2026: starter step 2,413; steps 0 to 6: 2,595; 2,802; 2,853; 2,898; 2,946; 2,998; 3,040 | 2413--3040 | EUR a four-week period | NL-FNV-ZOET | 2026-12-22 |
| foodop:nl-zoet-g | Netherlands, same agreement, other groups: group 2 (packer A) 2,345 to 2,864; group 6 (operator production B) 2,505 to 3,382 | 2345--3382 | EUR a four-week period | NL-FNV-ZOET | 2026-12-22 |
| foodop:nl-week | Netherlands, same agreement: full-time week, on average | 36 | hours a week | NL-FNV-ZOET | 2026-12-22 |
| foodop:nl-shift | Netherlands, same agreement, worked example of the annex: two shifts, 06.00 to 14.30 and 14.30 to 23.00, five days a week, add to the scale pay | 12.25 | % | NL-FNV-ZOET | 2026-12-22 |
| foodop:nl-place | Netherlands: the food operative placed in group 4 of the confectionery agreement (its reference post production worker B) from entry to ten years, assumed by this book | 4 | group | NL-FNV-ZOET | 2026-12-22 |
| foodop:es-lac | Spain, dairy industries, provisional yearly pay 2026: operator 19,542.25; specialist 20,015.45; Sunday or holiday worked 80 a full day | 19542.25--20015.45 | EUR a year | ES-BOE-LAC | 2026-12-22 |
| foodop:es-place | Spain, dairy agreement: operator until five years, specialist after, assumed by this book | 2 | steps | ES-BOE-LAC | 2026-12-22 |
| foodop:es-ees | Spain, 2022, workers of the food, drink and tobacco industries (CNO-11 subgroup 77), gross annual pay: P10 14,000, P25 16,670, median 20,603, P75 26,518, P90 33,283 | 20603 | EUR a year | ES-EES-OCC | 2026-12-22 |
| foodop:pt-place | Portugal, dairy agreement: production operator until five years, specialised production operator after, assumed by this book | 2 | steps | IP-PT-LAT | 2026-12-22 |
| foodop:in-ficsi | India, qualifications of the food-industry skill council, national level 3: Fruit Pulp Processing Technician 330 hours, Packing Machine Worker (Food Processing) 270 hours | 270--330 | hours | IN-FICSI | 2026-12-22 |
| foodop:fr-capa | France, CAP agricole Opérateur en industries agroalimentaires, option machines or option food processing; two years at the school of Précieux, by apprenticeship or continuing training | 2 | years | FR-AGRO | 2026-12-22 |
| foodop:fr-capa-do | France, same diploma: reads the production plan and the recipes; starts, sets, feeds and maintains machines; takes samples for the laboratory; records the lots made; takes machines apart, cleans and disinfects them; sorts waste; passes instructions to the next crew | 7 | activities | FR-RNCP38876 | 2026-12-22 |
| foodop:fr-pipac | France, bac pro Production en industries pharmaceutiques, alimentaires et cosmétiques: a highly qualified production operator who may become line operator, or work in the quality laboratory; biology, fermentation, microbiological safety; shift work and unusual hours are possible | 1 | description | FR-RNCP37699 | 2026-12-22 |
| foodop:fr-nap | France, same diploma, Campus d'Yvetot: 3 years after lower secondary; pass rate in 2024 90 %; 6 weeks in firms in the first year, then twice 8; leads to work or to a BTS | 3 | years | FR-YVETOT | 2026-12-22 |
| foodop:fr-chat | France, same diploma, lycée Václav Havel: 3 years, time in firms | 22 | weeks | FR-HAVEL | 2026-12-22 |
| foodop:fr-cidj | France, food production operator: weighs and checks raw materials, tests and samples, checks finished products; most often in shifts of two or three crews (2x8, 3x8), with peaks of activity; open with a CAP, a higher level leads faster to team leader | 1 | description | FR-CIDJ-OF | 2026-12-22 |
