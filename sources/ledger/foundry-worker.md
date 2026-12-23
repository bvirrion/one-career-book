# Ledger --- Foundry worker (prefix `foundw`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the foundry operator); the foundry convention of the
state of São Paulo; BEML and BHEL; ASHE and the careers service for Britain. Looked for and not found: a current US foundry agreement with hourly rates (three
searches, 2026-12-22: one Canadian agreement of unknown date and job boards only), a federal grading standard for moulders (the address answers 404), a British
foundry agreement (one search: salary sites only), so percentiles are read as years for the US and Britain. BHEL's recruitment site did not answer; a list of
candidates by name for its foundryman posts was not opened. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `forgew`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS626B | INSEE, PCS 2003, unit 626b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/626b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-4071, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4071.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-FD | CIDJ, Opérateur / Opératrice en fonderie | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-en-fonderie |
| ES-BOE-MOL | Real Decreto 387/2011, Técnico en Conformado por Moldeo de Metales y Polímeros | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-6712 |
| BR-ABC-FUN | Sindicato dos Metalúrgicos do ABC, Convenção Coletiva de Trabalho 2024/2025, Fundição | https://metalurgicos.org.br/noticias/convencao-coletiva-de-trabalho-2024-2025-fundicao/ |
| IN-DGT-FM | Directorate General of Training, Foundryman, Craftsmen Training Scheme | https://dgt.gov.in/sites/default/files/Foundryman_CTS2.0_NSQF-3.pdf |
| US-ONET-MC | O*NET OnLine, Foundry Mold and Coremakers 51-4071.00 | https://www.onetonline.org/link/details/51-4071.00 |
| US-ONET-PC | O*NET OnLine, Pourers and Casters, Metal 51-4052.00 | https://www.onetonline.org/link/details/51-4052.00 |
| ONET-W-PC | O*NET OnLine, local wages 51-4052, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4052.00 |
| UK-NCS-FM | National Careers Service, job profile Foundry moulder | https://nationalcareers.service.gov.uk/job-profiles/foundry-moulder |
| UK-SE-0566 | Skills England, Metal casting, foundry and patternmaking technician, ST0566 | https://skillsengland.education.gov.uk/apprenticeships/st0566-v1-3 |
| ID-GEMA | Ministry of Industry, directorate for small and medium industry, magazine Gema Industri Kecil no. 75 | https://ikm.kemenperin.go.id/storage/publication/gm-75.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| foundw:fr-pcs | France, INSEE's list of trades for unit 626B (other skilled operators: metal making, glass, building materials) names: Couleur fondeur; Malaxeur (fonderie) | 626B | unit | INSEE-PCS626B | 2026-12-23 |
| foundw:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 626B other skilled operators: metal making, glass, building materials, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foundw:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (foundw:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foundw:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (foundw:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foundw:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (foundw:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foundw:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (foundw:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| foundw:us-oes | United States, wages of Foundry Mold and Coremakers (SOC 51-4071), May 2025: P10 37,160, P25 41,870, median 48,110, P75 57,350, P90 62,640 | 48110 | USD a year | ONET-W | 2026-12-22 |
| foundw:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (foundw:us-oes) | 37160 | USD a year | ONET-W | 2026-12-22 |
| foundw:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (foundw:us-oes) | 41870 | USD a year | ONET-W | 2026-12-22 |
| foundw:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (foundw:us-oes) | 44990 | USD a year | ONET-W | 2026-12-22 |
| foundw:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (foundw:us-oes) | 48110 | USD a year | ONET-W | 2026-12-22 |
| foundw:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (foundw:id-klaten, foundw:id-klaten) times the seniority factor 1.0315 (indpay:id-sen) | 2619000--2619000 | IDR a month | IP-ID-JT | 2026-12-22 |
| foundw:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (foundw:id-klaten, foundw:id-klaten) times the seniority factor 1.064 (indpay:id-sen) | 2701000--2701000 | IDR a month | IP-ID-JT | 2026-12-22 |
| foundw:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (foundw:id-klaten, foundw:id-klaten) times the seniority factor 1.1677 (indpay:id-sen) | 2964000--2964000 | IDR a month | IP-ID-JT | 2026-12-22 |
| foundw:fr-place | France, national metalworking agreement: a foundry worker placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET | 2026-12-22 |
| foundw:nl-place | Netherlands, metal and engineering agreement: a foundry worker placed in group D, assumed by this book | D | group | IP-NL-MT | 2026-12-22 |
| foundw:es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET | 2026-12-22 |
| foundw:pt-post | Portugal, metalworking agreement: the foundry operator (operador de fundição) makes moulds by hand or machine for casting molten alloys; grades 7 to 10; the years for each grade are assumed by this book | 7--10 | grades | IP-PT-AIM10 | 2026-12-22 |
| foundw:br-sp | Brazil, foundry industry, convention 2024/2025 of the ABC metalworkers' union (state of São Paulo), 1 November 2024 to 31 October 2025, floors from January 2025: 2,100.94 in firms of up to 350 employees, 2,452.12 in larger ones; night work 35 % more | 2100.94--2452.12 | BRL a month | BR-ABC-FUN | 2026-12-22 |
| foundw:br-est-5 | Estimate, Brazil, 5 years: the floors (foundw:br-sp) times one grade of 3 % (indpay:br-imb-step): 2,100.94 x 1.03; 2,452.12 x 1.03 | 2163.97--2525.68 | BRL a month | BR-ABC-FUN | 2026-12-22 |
| foundw:br-est-10 | Estimate, Brazil, 10 years: the floors (foundw:br-sp) times two grades of 3 % (indpay:br-imb-step): x 1.0609 | 2228.89--2601.45 | BRL a month | BR-ABC-FUN | 2026-12-22 |
| foundw:id-klaten | Indonesia, Klaten district (Central Java), minimum wage of 2026, for workers with less than one year of service | 2538691 | IDR a month | IP-ID-JT | 2026-12-22 |
| foundw:id-ceper | Indonesia, Ceper in Klaten: 300 businesses that cast metal, up to 3,000 tonnes a month and 3,200 workers; manhole covers, hydrants, parts for ships, machines, trains, heavy equipment and cars | 300 / 3000 / 3200 | firms / tonnes a month / workers | ID-GEMA | 2026-12-22 |
| foundw:in-place | India: no foundry worker's post was named in the pay pages read; this book uses operators and artisans in two public companies | 1 | assumption | IP-IN-BHEL | 2026-12-22 |
| foundw:fr-cidj | France, foundry operator: makes half-finished pieces such as slabs and ingots or finished cast parts by hot processes; prepares the alloy and the equipment, checks the plant, watches each phase, corrects faults, first maintenance | 1 | statement | FR-CIDJ-FD | 2026-12-22 |
| foundw:fr-cidj-skill | France, same sheet: production-planning software and technical drawings | 2 | skills | FR-CIDJ-FD | 2026-12-22 |
| foundw:fr-cidj-where | France, same sheet: aircraft, space, cars, railways, machines, leisure and sports | 6 | sectors | FR-CIDJ-FD | 2026-12-22 |
| foundw:fr-cidj-cond | France, same sheet: noise, heat of the molten metal, dust; at times work from an isolated cabin | 1 | statement | FR-CIDJ-FD | 2026-12-22 |
| foundw:fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum | 1 | rule | FR-CIDJ-FD | 2026-12-22 |
| foundw:fr-cidj-study | France, same sheet: open with a bac pro Fonderie; then BTS Fonderie; then a licence professionnelle in metallurgy, shaping of materials and welding; may become team leader | 3 | diplomas | FR-CIDJ-FD | 2026-12-22 |
| foundw:es-title | Spain, Técnico en Conformado por Moldeo de Metales y Polímeros, grado medio: metals, plastics and composites | 2000 | hours | ES-BOE-MOL | 2026-12-22 |
| foundw:es-jobs | Spain, same diploma, jobs: furnace operator, gravity casting technician, machine setter for injection and low pressure, casting machine operator, mould and core maker, moulder by hand or machine; also plastics and rubber machine operators | 8 | jobs | ES-BOE-MOL | 2026-12-22 |
| foundw:es-tasks | Spain, same diploma: makes patterns, moulds and cores; casts in closed or open moulds; controls cooling and removal; trims, polishes and machines the castings; learns simulation of the filling | 1 | list | ES-BOE-MOL | 2026-12-22 |
| foundw:in-cts | India, trade Foundryman: one year, 1,200 hours and 150 hours in a firm or on a project; after class 10; from 14 years; 24 trainees in a unit | 1200 / 150 / 24 | hours / hours / trainees | IN-DGT-FM | 2026-12-22 |
| foundw:in-tasks | India, same trade: sieve, mix and test the sand; ram the mould, cut channels and gates; make and set cores for holes and hollows; line furnaces and ladles; melt; pour; knock out, clean (fettle) the casting; find defects | 1 | list | IN-DGT-FM | 2026-12-22 |
| foundw:in-moulds | India, same trade: moulds of green sand, loam, CO2-hardened sand and pits in the floor; dies and centrifugal casting; cast iron, aluminium and other metals | 1 | list | IN-DGT-FM | 2026-12-22 |
| foundw:us-tasks | United States, mould and core makers: sift and pack sand into mould halves by hand or pneumatic rammer; place the pattern, clamp the halves; spray parting agent; set the cores; clean and smooth; move moulds with a crane | 1 | list | US-ONET-MC | 2026-12-22 |
| foundw:us-ctx | United States, mould and core makers: more than 40 hours a week 81; contaminants every day 97; very hot or cold every day 80; noise every day 74; protective equipment every day 100; standing almost all the time 79; small burns or cuts every day 55; time pressure every day 48 | 81 / 97 / 80 / 74 / 100 / 79 / 55 / 48 | % | US-ONET-MC | 2026-12-22 |
| foundw:us-team | United States, same group: exactness very or extremely important 43 + 42; team work extremely or very important 52 + 25 | 85 / 77 | % | US-ONET-MC | 2026-12-22 |
| foundw:us-pour | United States, pourers and casters: pour and regulate the flow from ladles; read gauges and watch the colour of the metal, adjust the furnace; clear metal and slag from nozzles; check that moulds are clean and coated; take samples; load metal and flux | 1 | list | US-ONET-PC | 2026-12-22 |
| foundw:us-pour-team | United States, pourers and casters: put ladles, nozzles and crucibles in place or signal to other workers to do it; mould makers move moulds with cranes or signal to others | 1 | statement | US-ONET-PC | 2026-12-22 |
| foundw:us-pour-gear | United States, pourers and casters: protective equipment every day | 100 | % | US-ONET-PC | 2026-12-22 |
| foundw:us-pour-ctx | United States, pourers and casters: small burns, cuts or stings every day 76; contaminants every day 68 | 76 / 68 | % | US-ONET-PC | 2026-12-22 |
| foundw:us-pour-pay | United States, pourers and casters of metal, May 2025: P10 38,480; P25 45,190; median 51,810; P75 61,700; P90 72,040 | 51810 | USD a year | ONET-W-PC | 2026-12-22 |
| foundw:uk-ncs-pay | United Kingdom, careers service, foundry moulder: 23,000 starter to 30,000 experienced a year; 38 to 40 hours a week, between 8am and 6pm, on shifts | 23000--30000 | GBP a year | UK-NCS-FM | 2026-12-22 |
| foundw:uk-ncs-tasks | United Kingdom, same profile: mix sand and clay, inject resin into sand for shell moulds, wax copies for investment casting, set furnaces, pour, clean castings with shot blasting and power tools, inspect; hot and physically demanding | 1 | list | UK-NCS-FM | 2026-12-22 |
| foundw:uk-ncs-routes | United Kingdom, same profile: college course, apprenticeship, or direct application with experience in engineering, factory production or metal fabrication; level 2 apprenticeship usually with some GCSEs, level 3 with 5 GCSEs at grades 9 to 4 | 5 | GCSEs | UK-NCS-FM | 2026-12-22 |
| foundw:uk-ncs-found | United Kingdom, same profile: foundation apprenticeship: 16 to 21 years, no specific qualifications; college courses in engineering operations give skills for a trainee job in a foundry | 16--21 | years | UK-NCS-FM | 2026-12-22 |
| foundw:uk-ncs-next | United Kingdom, same profile: team leader, supervisor, quality control; with training welding, metal fabrication or industrial design | 1 | list | UK-NCS-FM | 2026-12-22 |
| foundw:uk-app | England, apprenticeship Metal casting, foundry and patternmaking technician, level 3, under revision: 27 months without the assessment | 27 | months | UK-SE-0566 | 2026-12-22 |
| foundw:uk-app-opt | England, same apprenticeship: seven options: pattern and model making, methods development, material and process control, foundry production, furnace and ladle, post casting, inspection and quality | 7 | options | UK-SE-0566 | 2026-12-22 |
| foundw:uk-app-more | England, same apprenticeship: furnace and ladle: melting, control and transport of molten metal, energy efficiency; production: moulding, cores, die casting, investment casting; post casting: removal from the mould, fettling, heat treatment, repair, machining | 3 | options | UK-SE-0566 | 2026-12-22 |
| foundw:uk-app-new | England, same apprenticeship: patterns made with additive manufacturing, simulation software, complex automated equipment to maintain and control | 3 | techniques | UK-SE-0566 | 2026-12-22 |
| foundw:uk-est-0 | Estimate, United Kingdom, entry: the starter figure of the careers service (foundw:uk-ncs-pay) lies below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24784.5 | GBP a year | UK-NCS-FM | 2026-12-22 |
| foundw:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of metal machine operatives (forgew:uk-ashe-op) | 27270 | GBP a year | UK-NCS-FM | 2026-12-22 |
| foundw:uk-est-5 | Estimate, United Kingdom, 5 years: the careers service's figure for an experienced moulder (foundw:uk-ncs-pay) | 30000 | GBP a year | UK-NCS-FM | 2026-12-22 |
| foundw:uk-est-10 | Estimate, United Kingdom, 10 years: from that figure (foundw:uk-ncs-pay) to the median of plate workers, smiths and moulders (forgew:uk-ashe) | 30000--36690 | GBP a year | UK-NCS-FM | 2026-12-22 |
