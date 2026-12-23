# Ledger --- Recycling plant operative (prefix `recyc`), Book 2, written 2026-12-22

Pay: INSEE unit 684B (France); agreement for waste firms, scale B, table of 2025 (Netherlands); national agreement for recovery and recycling, 2026 (Spain); company agreement of the waste service of Madeira (Portugal); cleaning agreement of Teresina, 2026, general services at the landfill with 40 per cent for unhealthy work (Brazil); legal minimum for cleaning in small towns, central sphere (India); sector minimum of the district of Tangerang, which names recovery of materials (Indonesia); Saudi class A; BLS 53-7062 (United States); National Careers Service with the legal minimum (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-7062, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-7062.00 |
| RT-ID-BAN | Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| RY-UK-NCS | National Careers Service, Recycling operative | https://nationalcareers.service.gov.uk/job-profiles/recycling-operative |
| RY-FR-CQP | Réseau des Carif-Oref, CQP opérateur de tri manuel des industries du recyclage | https://www.intercariforef.org/formations/certification-113596.html |
| RY-NL-GEO | FNV and employers, Cao Grondstoffen, Energie en Omgeving, Services, 1 April 2024 to 31 March 2026 | https://fnv.nl/getmedia/266a05ae-691f-4566-ad3b-7145f2af6e58/1771-grondstoffen-energie-en-omgeving-geo-services-cao-01-04-2024-tm-31-03-2026-v22072024.pdf?ext=.pdf |
| RY-ES-BOE | Boletín Oficial del Estado, 21 November 2025, national agreement for the recovery and recycling of waste and secondary raw materials | https://boe.es/boe/dias/2025/11/21/pdfs/BOE-A-2025-23593.pdf |
| RY-PT-ARM | Jornal Oficial da Região Autónoma da Madeira, 3 August 2026, company agreement of ARM | https://joram.madeira.gov.pt/joram/3serie/Ano%20de%202026/IIISerie-015-2026-08-03.pdf |
| RY-BR-TER | Collective agreement for public cleaning in Teresina, 2026 | https://irp.cdn-website.com/f9ca31d9/files/uploaded/CCT+LIMPEZA+PUBLICA+CAPITAL+2026+REGISTRADA.pdf |
| RY-UK-HSE | Health and Safety Executive, Transport in the waste industry | https://www.hse.gov.uk/waste/transport.htm |
| RY-US-ONET | O*NET OnLine, Recycling and Reclamation Workers 53-7062.04 | https://www.onetonline.org/link/details/53-7062.04 |
| UK-SE-0507 | Skills England, apprenticeship standard Metal recycling general operative (version for delivery in December 2026) | https://skillsengland.education.gov.uk/apprenticeships/st0507-v1-1 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| recyc:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 684B unskilled workers of waste treatment, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 28 000 à 29 999 euros; all ages 28 000 à 29 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| recyc:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (recyc:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| recyc:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (recyc:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| recyc:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (recyc:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| recyc:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (recyc:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| recyc:us-oes | United States, wages of hand labourers and material movers (SOC 53-7062), May 2025: P10 31,270, P25 36,090, median 40,240, P75 46,920, P90 55,140 | 40240 | USD a year | ONET-W | 2026-12-22 |
| recyc:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (recyc:us-oes) | 31270 | USD a year | ONET-W | 2026-12-22 |
| recyc:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (recyc:us-oes) | 36090 | USD a year | ONET-W | 2026-12-22 |
| recyc:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (recyc:us-oes) | 38160 | USD a year | ONET-W | 2026-12-22 |
| recyc:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (recyc:us-oes) | 40240 | USD a year | ONET-W | 2026-12-22 |
| recyc:in-est-5 | Estimate, India, 5 years: the legal minimum of sweeping and cleaning in area C (minw:in-clean), 565 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,690 x 1.0609 | 15585 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| recyc:in-est-10 | Estimate, India, 10 years: the legal minimum of sweeping and cleaning in area C (minw:in-clean), 565 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,690 x 1.2299 | 18067 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| recyc:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.0315 (indpay:id-sen) | 5418000--5418000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| recyc:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.064 (indpay:id-sen) | 5589000--5589000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| recyc:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.1677 (indpay:id-sen) | 6134000--6134000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| recyc:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 30,000 is the figure of the careers service for experienced workers (recyc:uk-ncs) | 24780 | GBP a year | RY-UK-NCS | 2026-12-22 |
| recyc:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (30,000 - 24,780), rounded; 30,000 is the figure of the careers service for experienced workers (recyc:uk-ncs) | 26080 | GBP a year | RY-UK-NCS | 2026-12-22 |
| recyc:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (30,000 - 24,780), rounded; 30,000 is the figure of the careers service for experienced workers (recyc:uk-ncs) | 27390 | GBP a year | RY-UK-NCS | 2026-12-22 |
| recyc:uk-ncs | United Kingdom, recycling operative: 40 to 45 hours a week, on shifts; 23,000 for starters, 30,000 for experienced workers | 40--45 / 23000 / 30000 | hours a week / GBP a year | RY-UK-NCS | 2026-12-22 |
| recyc:uk-tasks | United Kingdom, same page: loads and unloads collection vehicles; weighs and records waste and scrap; picks materials off a moving conveyor; removes what cannot be recycled or can burn; shreds scrap with hydraulic cutters; grades metal by hand or machine; stacks bales with a forklift or crane; reports illegal or hazardous waste | 8 | tasks | RY-UK-NCS | 2026-12-22 |
| recyc:uk-kinds | United Kingdom, same page: plastics, glass and paper, scrapped vehicles, household appliances, electrical and electronic waste; pollutants are disposed of safely | 5 | materials | RY-UK-NCS | 2026-12-22 |
| recyc:uk-app | United Kingdom, same page: metal recycling general operative, level 2 apprenticeship, usually with some GCSEs; or a direct application without particular qualifications; forklift, telehandler or lorry licence an advantage | 2 | level | RY-UK-NCS | 2026-12-22 |
| recyc:uk-env | United Kingdom, same page: partly outdoors, dirty and physically demanding; protective clothing may be needed | 3 | conditions | RY-UK-NCS | 2026-12-22 |
| recyc:uk-next | United Kingdom, same page: supervisor or manager of a site; weighbridge operator; lorry or forklift driver; health and safety | 5 | moves | RY-UK-NCS | 2026-12-22 |
| recyc:fr-cqp | France, certificate of the recycling industry for manual sorting, level 3: receives and checks what arrives; prepares it; sorts by positive sorting (takes out what will be recycled) or negative sorting (takes out what cannot be); dismantles; packs; clears simple faults and warns of others; cleans the post | 3 | level | RY-FR-CQP | 2026-12-22 |
| recyc:fr-info | France, same certificate: tells suppliers what they need to know about their load, moves it to the right area, checks the quality of the sorted material before it goes on | 3 | tasks | RY-FR-CQP | 2026-12-22 |
| recyc:nl-geo | Netherlands, agreement for waste firms, Services, table of April 2025: sorting worker in scale B, steps 2 to 5: 2,768; 2,791; 2,897; 2,943 | 2768--2943 | EUR a month | RY-NL-GEO | 2026-12-22 |
| recyc:nl-fun | Netherlands, same agreement, scales: sorting workers B; workers at a recycling yard for residents, weighbridge workers and skilled operators D, up to 3,303; machinists and depot keepers E, up to 3,580 | 3303 / 3580 | EUR a month | RY-NL-GEO | 2026-12-22 |
| recyc:nl-list | Netherlands, same agreement: sorting workers stand in the same scale as loaders of refuse lorries; residents' yard and weighbridge in the same scale as drivers who load | 2 | scales | RY-NL-GEO | 2026-12-22 |
| recyc:nl-week | Netherlands, same agreement: full time is 40 hours a week on average over the year, as a rule on at most five days | 40 | hours a week | RY-NL-GEO | 2026-12-22 |
| recyc:es-boe | Spain, recovery and recycling, table of 2026, a year: labourer 17,196.08; skilled worker of the yard 17,317.82; forklift driver, mechanic, torch cutter 18,585.34; machine operator 18,641.29; foreperson 20,883.64 | 17196.08--20883.64 | EUR a year | RY-ES-BOE | 2026-12-22 |
| recyc:es-ant | Spain, same agreement: 5 % of base pay after five years, 10 % after ten, up to 25 % after twenty-five; derived for the skilled worker, base 1,030.82, 15 payments: + 773.12 = 18,090.94; + 1,546.23 = 18,864.05 | 5 / 10 / 25 | % | RY-ES-BOE | 2026-12-22 |
| recyc:es-press | Spain, same agreement, operator of a paper press: clears jams in shredder and press, puts in new rolls of wire, cleans the press, watches the oil, mends small faults | 6 | tasks | RY-ES-BOE | 2026-12-22 |
| recyc:es-crane | Spain, same agreement: machine operators run shears, shredders, presses and loading cranes with a grab or a magnet; torch cutters cut metal structures into pieces | 2 | posts | RY-ES-BOE | 2026-12-22 |
| recyc:es-hrs | Spain, same agreement: 1,776 hours a year; a monthly hygiene allowance of 15 % of base pay | 1776 / 15 | hours a year / % | RY-ES-BOE | 2026-12-22 |
| recyc:pt-arm | Portugal, Madeira, public company for water and waste, scale of 2026: levels 1 to 4: 984.90; 1,014.90; 1,044.90; 1,074.90 a month; operational assistants begin at the foot of the scale | 984.90--1074.90 | EUR a month | RY-PT-ARM | 2026-12-22 |
| recyc:pt-sub | Portugal, same agreement: an allowance for heavy and unhealthy work of 4.09 for each day of sorting waste, 6.81 for treating hospital waste | 4.09 / 6.81 | EUR a day | RY-PT-ARM | 2026-12-22 |
| recyc:br-ter | Brazil, Teresina, public cleaning, 2026: general services with removal of waste at lagoons, galleries and the landfill 1,626.12 a month and 40 % for unhealthy work; 44 hours a week | 1626.12 / 40 / 44 | BRL a month / % / hours | RY-BR-TER | 2026-12-22 |
| recyc:br-terv | Brazil, derived: 1,626.12 x 1.40 = 2,276.57 | 2276.57 | BRL a month | RY-BR-TER | 2026-12-22 |
| recyc:uk-totting | United Kingdom, safety authority: picking by hand from a heap while a shovel or grab turns it over is a high-risk activity; several pickers have been killed by machines because people and vehicles were not kept apart | 1 | risk | RY-UK-HSE | 2026-12-22 |
| recyc:uk-zone | United Kingdom, same page: sort before the heap where possible, keep others out, give pickers a protected place to withdraw to before the shovel comes, high-visibility clothing at all times, clear signals with the driver | 5 | measures | RY-UK-HSE | 2026-12-22 |
| recyc:uk-veh | United Kingdom, same page: sites use lorries of all sizes, forklifts, excavators, front loading shovels and mobile cranes | 5 | machines | RY-UK-HSE | 2026-12-22 |
| recyc:us-tasks | United States, recycling workers: sort metals, glass, wood, paper and plastics; separate copper, brass and aluminium; dismantle appliances and draw the refrigerant out of them; press bales; keep logs; sweep the yard; oil and repair small things on the equipment | 7 | tasks | RY-US-ONET | 2026-12-22 |
| recyc:us-kit | United States, same page: cleans, inspects, oils and repairs star gears, finger sorters, destoners, belts and grinders; runs fibre sorters and grinders that sort, crush or grind; loads bales for shipping to smelters and other works | 5 | machines | RY-US-ONET | 2026-12-22 |
| recyc:us-log | United States, same page: keeps logs of recycled materials and of waste chemicals taken out of products | 2 | logs | RY-US-ONET | 2026-12-22 |
| recyc:es-extra | Spain, same agreement: three extra payments a year, in March, July and December; an allowance for each child up to 16; a transport allowance for each day worked | 3 / 16 | payments / years of age | RY-ES-BOE | 2026-12-22 |
| recyc:es-help | Spain, same agreement: a labourer does work that asks only for physical effort and attention; a skilled worker is over eighteen, runs machines of the trade and answers directly for the work | 18 | years of age | RY-ES-BOE | 2026-12-22 |
| recyc:uk-skill | United Kingdom, same page: teamwork, attention to detail, control of equipment, knowledge of recycling and of public safety, observing and recording, basic tasks on a hand-held device | 6 | skills | RY-UK-NCS | 2026-12-22 |
| recyc:us-build | United States, same page: rubble has its own sorting, with concrete, plasterboard, plastics and wood in separate containers | 4 | materials | RY-US-ONET | 2026-12-22 |
| recyc:us-ctx | United States, recycling workers: protective equipment daily 93 %; contaminants daily 78 %; outdoors in all weather daily 70 %; more than 40 hours a week 69 %; loud noise daily 61 %; on their feet almost all the time 59 %; same movements almost all the time 51 % | 93 / 78 / 70 / 69 / 61 / 59 / 51 | % of answers | RY-US-ONET | 2026-12-22 |
| recyc:uk-std | England, apprenticeship standard Metal recycling general operative, level 2: typical duration, without the assessment | 12 | months | UK-SE-0507 | 2026-12-22 |
