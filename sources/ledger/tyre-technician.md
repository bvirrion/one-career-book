# Ledger --- Tyre technician (prefix `tyret`), Book 2, written 2026-12-22

Pay: agreement of the car trade, October 2026, which places the tyre operator (France); agreement of the tyre and wheel trade, July 2026, with the job handbook that places the tyre fitter (Netherlands); vehicle workshops of Navarra, 2025 (Spain); fuel and tyre-service agreement of Madeira, 2026, which names the tyre fitter (Portugal); town notice in Goiás (Brazil); legal minimum of the automobile workshops of Puducherry, which name the tyreman (India); sectoral minimum of Tangerang for the tyre industry (Indonesia); Saudi class B; 49-3093 (United States); legal minimum and ASHE 8145 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS682A | INSEE, PCS 2003, unit 682a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/682a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3093, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3093.00 |
| VH-FR-SAL | Convention collective nationale des services de l'automobile, avenant no. 113 of 21 October 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-UK-WHL | Health and Safety Executive, Multipiece vehicle wheel with pneumatic tyres (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-UK-TYR | Health and Safety Executive, Tyre removal, replacement and inflation (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-BAN | Banten, sectoral minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| TY-NL-CAO | FNV, agreement of the tyre and wheel trade (Banden- en wielenbranche), 1 June 2025 to 31 March 2027, version of 10 March 2026 | https://www.fnv.nl/getmedia/77844e03-453a-4e41-a2a3-f2f6883e0555/921-banden-en-wielenbranche-cao-01-06-2025-tm-31-03-2027-v10032026.pdf?ext=.pdf |
| TY-PT-MAD | Madeira, agreement of fuel stations, tyre-service stations, car parks and washing, 2026 | https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/CCT_COMBUST%C3%8DVEIS_2026.pdf |
| TY-FR-42847 | France compétences, RNCP42847, Opérateur spécialiste maintenance pneumatiques VI | https://www.francecompetences.fr/recherche/rncp/42847/ |
| TY-FR-ANFA | ANFA, RNQSA, sheet A.6.3, Opérateur spécialiste service rapide | https://www.anfa-auto.fr/sites/default/files/fiches/rnqsa/2025-07/A-6-3-Operateur-specialiste-service-rapide.pdf |
| TY-BR-FIC | Ministry of Education, Brazil, Guia Pronatec de Cursos FIC, 3rd edition | https://portal2015.iff.edu.br/reitoria/arquivo/arquivos-2016/guia-pronatec-de-cursos-fic-3a-edicao-portaria-mec-899-2013.pdf |
| TY-UK-NCS | National Careers Service, Motor vehicle fitter (fast fit technician) | https://nationalcareers.service.gov.uk/job-profiles/motor-vehicle-fitter |
| TY-US-ONET | O*NET OnLine, Tire Repairers and Changers 49-3093.00 | https://www.onetonline.org/link/details/49-3093.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| tyret:fr-pcs | France, INSEE's list of trades for unit 682A (unskilled metalworkers, locksmiths and repairers in mechanics) names: Mécanicien (transport routier, réparation automobile), unskilled; tyre fitters are not named apart | 682A | unit | INSEE-PCS682A | 2026-12-23 |
| tyret:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 682A unskilled metalworkers, locksmiths and repairers in mechanics, full-time jobs held all year, median band of gross annual pay by age: 19-22 20 000 à 21 999 euros; 23-26 26 000 à 27 999 euros; 27-30 26 000 à 27 999 euros; 31-34 26 000 à 27 999 euros; all ages 16 000 à 17 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tyret:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (tyret:fr-bts), work taken to start at about 20, age group ages 19--22; its lower end is raised to the legal minimum of 2026 | 22768--22768 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tyret:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (tyret:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tyret:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (tyret:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tyret:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (tyret:fr-bts), work taken to start at about 20, age group ages 27--30 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tyret:us-oes | United States, wages of tire repairers and changers (SOC 49-3093), May 2025: P10 30,010, P25 34,690, median 37,710, P75 45,300, P90 50,230 | 37710 | USD a year | ONET-W | 2026-12-22 |
| tyret:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (tyret:us-oes) | 30010 | USD a year | ONET-W | 2026-12-22 |
| tyret:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (tyret:us-oes) | 34690 | USD a year | ONET-W | 2026-12-22 |
| tyret:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (tyret:us-oes) | 36200 | USD a year | ONET-W | 2026-12-22 |
| tyret:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (tyret:us-oes) | 37710 | USD a year | ONET-W | 2026-12-22 |
| tyret:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 3,200 x 1.03 | 3296.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| tyret:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 3,200 x 1.0609 | 3394.88 | BRL a month | VH-BR-SMA | 2026-12-22 |
| tyret:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,701 x 1.0609 | 15596 | INR a month | VH-IN-PY | 2026-12-22 |
| tyret:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,701 x 1.2299 | 18081 | INR a month | VH-IN-PY | 2026-12-22 |
| tyret:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-tyre, veh:id-tyre) times the seniority factor 1.0315 (indpay:id-sen) | 5653000--5653000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| tyret:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-tyre, veh:id-tyre) times the seniority factor 1.064 (indpay:id-sen) | 5831000--5831000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| tyret:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-tyre, veh:id-tyre) times the seniority factor 1.1677 (indpay:id-sen) | 6399000--6399000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| tyret:nl-tab | Netherlands, tyre and wheel trade, monthly pay from July 2026, 38 hours a week: group A 2,502.40 at the start; B 2,636.36 after 2 years, 2,681.86 after 3; C 2,609.66 at the start, 2,823.76 after 5 years, 2,953.03 at the last step; D 2,686.55 at the start, 3,154.51 at the last step | 2502.40--3154.51 | EUR a month | TY-NL-CAO | 2026-12-22 |
| tyret:nl-hol | Netherlands, same agreement: holiday pay of 8 % of the wages paid | 8 | % | TY-NL-CAO | 2026-12-22 |
| tyret:nl-grp | Netherlands, same agreement, job handbook: assistant wheel technician group A; basic technician for car tyres B; all-round technician C; specialist, and tyre fitter for heavy vehicles, D | A--D | groups | TY-NL-CAO | 2026-12-22 |
| tyret:nl-load | Netherlands, same handbook: tyre fitters for cars handle some 5 to 15 kg up to about 60 times a day in the seasonal peaks; those for heavy vehicles 5 to 60 kg about 20 times a day, also outdoors | 5--60 | kg | TY-NL-CAO | 2026-12-22 |
| tyret:nl-tasks | Netherlands, same handbook: balancing, cleaning hubs and rims, wheel alignment, repairs, final check with a test drive if needed, sensors for tyre pressure replaced and programmed, steering sensors reset; noting the state of the vehicle and advising the customer | 7 | tasks | TY-NL-CAO | 2026-12-22 |
| tyret:nl-adv | Netherlands, same handbook, basic technician: carries out repairs on tyres and, as an expert, looks further than the question of the customer | 1 | rule | TY-NL-CAO | 2026-12-22 |
| tyret:nl-heavy | Netherlands, same handbook, fitter for heavy vehicles: work in the shop and at the customer's site, breakdown service as well; loads the mobile unit, makes the place safe, checks as many of the vehicles present as possible; advises on regrooving by distance driven and wear | 5 | tasks | TY-NL-CAO | 2026-12-22 |
| tyret:pt-mad | Portugal, Madeira, pay from January 2026, a month: foreman 1,037.00; specialised tyre fitter 1,027.00; tyre fitter 990.00; apprentice 980.00 | 980--1037 | EUR a month | TY-PT-MAD | 2026-12-22 |
| tyret:nl-top | Netherlands, group D less group B at the last step, a month: 3,154.51 less 2,814.46 | 340.05 | EUR a month | TY-NL-CAO | 2026-12-22 |
| tyret:pt-app | Portugal, Madeira, same agreement: apprentice up to two years, apprentice with more than two years, tyre fitter, specialised tyre fitter | 2 | years | TY-PT-MAD | 2026-12-22 |
| tyret:br-tyre | Brazil, federal guide of short courses, tyre repairer, aligner and balancer: 160 hours, primary education completed; mounting and removing, alignment, regrooving, cold and hot repairs, inner tubes, balancing, help to vehicles on the road | 160 | hours | TY-BR-FIC | 2026-12-22 |
| tyret:br-req | Brazil, São Miguel do Araguaia, notice of 2026: the tyre repairer needs a qualification course for the trade | 1 | rule | VH-BR-SMA | 2026-12-22 |
| tyret:fr-vi | France, certificate for tyres of lorries, farm and building machines: mounting, balancing, regrooving, rotating; pressure; wheel geometry; connected tyres; sorting of used tyres; breakdown jobs done alone; reports on the state of a fleet's tyres; a level 3 vehicle certificate is advised before it; tyres of lorries are left to specialists because of their technical demands | 9 | tasks | TY-FR-42847 | 2026-12-22 |
| tyret:fr-sr | France, car trade, fast-service operator: routine maintenance, fitting accessories, finding wear, receiving customers, quotations and selling further products; step 6 of the trade's ladder, 7 and 8 with added tasks | 6--8 | steps | TY-FR-ANFA | 2026-12-22 |
| tyret:uk-hours | United Kingdom, fast fit technician: 42 to 44 hours a week, evenings, weekends and holidays on shifts possible; 21,000 for starters, 30,000 for experienced workers | 42--44 | hours a week | TY-UK-NCS | 2026-12-22 |
| tyret:uk-route | United Kingdom, same page: a college course, for instance in tyre fitting; an apprenticeship as autocare technician, level 2, up to 3 years, usually with some GCSEs; or a direct application with experience in motor mechanics | 3 | years | TY-UK-NCS | 2026-12-22 |
| tyret:uk-tasks | United Kingdom, same page: checks batteries, lights, exhausts, tyres, brakes and suspension; replaces faulty parts and windscreens; advises customers | 6 | parts | TY-UK-NCS | 2026-12-22 |
| tyret:uk-next | United Kingdom, same page: workshop supervisor or service centre manager; breakdown and recovery, parts sales, general mechanics, training | 6 | moves | TY-UK-NCS | 2026-12-22 |
| tyret:uk-hse | United Kingdom, tyre work: nearly half of the reported accidents come from lifting, a quarter from tools such as tyre levers; accidents with compressed air are the ones that maim and kill; above 15 psi a restraint is used for lorry, bus and light commercial tyres | 15 | psi | VH-UK-TYR | 2026-12-22 |
| tyret:uk-split | United Kingdom, wheels made of several parts: most explosions happen while the tyre is filled again; the tyre is emptied before the wheel comes off; the rim is examined for cracks, rust and bends, and a wheel with a dangerous fault is not repaired on the spot but taken out of use | 4 | rules | VH-UK-WHL | 2026-12-22 |
| tyret:uk-big | United Kingdom, same page: the largest tyres of farms and quarries may not fit into any cage; a safe method has to be worked out for them | 1 | warning | VH-UK-TYR | 2026-12-22 |
| tyret:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8145 Tyre, exhaust and windscreen fitters, full-time employee jobs (13.0 thousand): gross annual pay, P10 23,016, P25 26,879, median 30,500, P75 37,246 | 30500 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| tyret:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 12.71 an hour for 37.5 hours a week (indpay:uk-floor) | 24784.5 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| tyret:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: P25 of the full-time pay (tyret:uk-ashe), rounded | 26880 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| tyret:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from P25 to the median (tyret:uk-ashe), rounded | 28690 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| tyret:uk-est-10 | Estimate, United Kingdom, 10 years: the median (tyret:uk-ashe) | 30500 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| tyret:us-ctx | United States, tyre repairers: indoors without climate control daily 95 %; protective equipment daily 94 %; hands busy almost all the time 76 %; outdoors in all weathers daily 65 %; contaminants daily 61 %; cuts and burns daily 60 %; noise daily 56 %; cramped or awkward positions daily 56 %; standing almost all the time 53 %; very hot or cold daily 49 %; more than 40 hours a week 44 % | 95 / 94 / 76 / 65 / 61 / 60 / 56 / 56 / 53 / 49 / 44 | % of answers | TY-US-ONET | 2026-12-22 |
| tyret:us-tasks | United States, same group: raise the vehicle, unbolt the wheel, separate tyre and rim, look for the hole, in a water bath if needed, patch or plug it, replace the valve, put the tyre back, balance the wheel with weights, remount it, change the places of the tyres; drive a service truck to sites and emergency calls | 11 | tasks | TY-US-ONET | 2026-12-22 |
| tyret:us-emp | United States: 112,200 employees in 2025, expected to grow by 3 to 4 % by 2035; 12,900 openings a year | 112200 / 3--4 / 12900 | employees / % / openings | TY-US-ONET | 2026-12-22 |
