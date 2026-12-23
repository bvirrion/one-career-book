# Ledger --- Refuse collector (prefix `refus`), Book 2, written 2026-12-22

Pay: city of Paris, first pay of its street and refuse workers, then INSEE unit 644A (France); municipal agreement, scale 5 (Netherlands); cleaning and refuse agreement of Majadahonda, 2026 (Spain); public service scale for operational assistants (Portugal); cleaning agreement of Teresina, 2026, with the 40 per cent for unhealthy work (Brazil); legal minimum for cleaning, central sphere (India); minimum wage of the city of Surakarta (Indonesia); Saudi class A; 53-7081 (United States), with the scale of the city of New York as an example; ASHE 9225 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS684B | INSEE, PCS 2003, unit 684b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/684b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-7081, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-7081.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| VH-ID-JT | Governor of Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| RC-FR-PAR | City of Paris, La Ville de Paris recrute des éboueurs | https://www.paris.fr/pages/la-ville-de-paris-recrute-des-eboueurs-7819 |
| RC-FR-AVIS | City of Paris, recruitment notice for refuse and street workers, 2026 | https://cdn.paris.fr/paris/2026/04/21/avis-de-recrutement-d-eboueur-2026-XH76.pdf |
| RC-NL-STL | STL (sector institute), reference functions of drivers, refuse collection | https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf |
| RC-NL-GEO | FNV and employers, Cao Grondstoffen, Energie en Omgeving, Services, 1 April 2024 to 31 March 2026 | https://fnv.nl/getmedia/266a05ae-691f-4566-ad3b-7145f2af6e58/1771-grondstoffen-energie-en-omgeving-geo-services-cao-01-04-2024-tm-31-03-2026-v22072024.pdf?ext=.pdf |
| RC-ES-MAJ | Boletín Oficial de la Comunidad de Madrid, 10 January 2026, agreement for street cleaning and refuse collection in Majadahonda | https://bocm.es/boletin/CM_Orden_BOCM/2026/01/10/BOCM-20260110-1.PDF |
| RC-BR-TER | Collective agreement for public cleaning in Teresina, 2026 | https://irp.cdn-website.com/f9ca31d9/files/uploaded/CCT+LIMPEZA+PUBLICA+CAPITAL+2026+REGISTRADA.pdf |
| RC-UK-HSE | Health and Safety Executive, Transport in the waste industry | https://www.hse.gov.uk/waste/transport.htm |
| RC-UK-STAT | Health and Safety Executive, Waste statistics in Great Britain, 2026 | https://www.hse.gov.uk/statistics/assets/docs/waste-recycling.pdf |
| RC-US-NYC | New York City Department of Sanitation, salary and benefits | https://www.nyc.gov/site/dsny/careers/sanitation-workers/salary-benefits.page |
| RC-US-NYCH | New York City Department of Sanitation, hiring process | https://www.nyc.gov/site/dsny/careers/sanitation-workers/hiring-process.page |
| RC-US-ONET | O*NET OnLine, Refuse and Recyclable Material Collectors 53-7081.00 | https://www.onetonline.org/link/details/53-7081.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| refus:fr-pcs | France, INSEE's list of trades for unit 684B (unskilled workers of sanitation and waste treatment) names: Eboueur; Ripeur; Agent de collectivité ramassage des ordures | 684B | unit | INSEE-PCS684B | 2026-12-23 |
| refus:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 684B unskilled workers of sanitation and waste treatment, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 28 000 à 29 999 euros; all ages 28 000 à 29 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (refus:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (refus:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (refus:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (refus:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:us-oes | United States, wages of refuse and recyclable material collectors (SOC 53-7081), May 2025: P10 33,590, P25 39,080, median 49,690, P75 62,020, P90 75,900 | 49690 | USD a year | ONET-W | 2026-12-22 |
| refus:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (refus:us-oes) | 33590 | USD a year | ONET-W | 2026-12-22 |
| refus:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (refus:us-oes) | 39080 | USD a year | ONET-W | 2026-12-22 |
| refus:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (refus:us-oes) | 44380 | USD a year | ONET-W | 2026-12-22 |
| refus:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (refus:us-oes) | 49690 | USD a year | ONET-W | 2026-12-22 |
| refus:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 9225 refuse and salvage occupations, full-time employee jobs (20.0 thousand): gross annual pay, P10 23,822, P25 25,818, median 27,858, P75 31,249 | 27858 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refus:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (refus:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refus:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (refus:uk-ashe) | 25820 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refus:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (refus:uk-ashe) | 26840 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refus:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (refus:uk-ashe) | 27860 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refus:in-est-5 | Estimate, India, 5 years: the legal minimum of sweeping and cleaning in area A (minw:in-clean), 840 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 21,840 x 1.0609 | 23170 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| refus:in-est-10 | Estimate, India, 10 years: the legal minimum of sweeping and cleaning in area A (minw:in-clean), 840 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 21,840 x 1.2299 | 26861 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| refus:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-sol, veh:id-sol) times the seniority factor 1.0315 (indpay:id-sen) | 2651000--2651000 | IDR a month | VH-ID-JT | 2026-12-22 |
| refus:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-sol, veh:id-sol) times the seniority factor 1.064 (indpay:id-sen) | 2734000--2734000 | IDR a month | VH-ID-JT | 2026-12-22 |
| refus:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-sol, veh:id-sol) times the seniority factor 1.1677 (indpay:id-sen) | 3001000--3001000 | IDR a month | VH-ID-JT | 2026-12-22 |
| refus:fr-paris | France, city of Paris, refuse and street workers: about 2,032 a month gross at the start with allowances; rotating and unusual hours; 27 days of leave and 14 to 18.5 days in lieu of longer weeks | 2032 / 27 / 14--18.5 | EUR a month / days / days | RC-FR-PAR | 2026-12-22 |
| refus:fr-bts-drive | France, INSEE Base Tous salariés 2023, PCS-ESE 644A drivers of refuse lorries, full-time jobs held all year, median band of gross annual pay, all ages | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refus:fr-work | France, city of Paris: collects refuse and bulky objects, sweeps and washes pavements, clears markets; in autumn dead leaves, in winter snow and ice; outdoors, in a team | 6 | tasks | RC-FR-AVIS | 2026-12-22 |
| refus:fr-140 | France, city of Paris: workers belong to one of 140 local workshops | 140 | workshops | RC-FR-AVIS | 2026-12-22 |
| refus:fr-exam | France, city of Paris: no diploma asked; written test of one hour with short questions and a route to find on a map; interview; practical tests of 10 to 20 minutes, against the clock, with carrying, loading and rolling a container; citizens of the European Union | 1 / 10--20 | hour / minutes | RC-FR-AVIS | 2026-12-22 |
| refus:nl-loader | Netherlands, reference function, loader for household refuse: collects bags, wheeled bins and bulky items, works the lift and the press, sweeps up what falls; signals to the driver by buzzer or hand; walks a clever line so that the lorry hardly stops; scale C | 5 | tasks | RC-NL-STL | 2026-12-22 |
| refus:nl-heavy | Netherlands, same function: two or three bags in one grip, many times a day; bulky items of up to about 35 kg; bins over kerbs and past parked cars; on and off the step at the back all day; about 40,000 km a year | 35 / 40000 | kg / km a year | RC-NL-STL | 2026-12-22 |
| refus:nl-risk | Netherlands, same function: crosses the street again and again; broken glass and knives in bags; exhaust, dust, smell and dirt; all weathers, in rain clothes | 4 | burdens | RC-NL-STL | 2026-12-22 |
| refus:nl-drive | Netherlands, reference functions: drivers of household refuse lorries scale C, drivers who also load scale D, drivers who collect and sort small hazardous waste scale E | 3 | scales | RC-NL-STL | 2026-12-22 |
| refus:es-maj | Spain, Majadahonda, table of 2026, a year: refuse worker by day 24,088.92, by night 25,652.15; driver 26,576.94; street cleaner 23,504.16 | 23504.16--26576.94 | EUR a year | RC-ES-MAJ | 2026-12-22 |
| refus:es-ant | Spain, same agreement: seniority of 5 % of base pay (930.28 a month) after every two years, three times, then 7 % every five years; derived with 12 payments: 46.51 x 12 = 558 a year for each step: 24,647; 25,205; 25,763 | 5 / 7 | % | RC-ES-MAJ | 2026-12-22 |
| refus:es-res | Spain, same agreement: a reserve of workers stands in for loaders and drivers; the reserve for drivers is filled in the order of an examination | 2 | reserves | RC-ES-MAJ | 2026-12-22 |
| refus:nl-firm | Netherlands, reference function, loader for business refuse: about 100 wheeled containers of up to 1,100 litres a day, some 500 fixed addresses a week such as restaurants, holiday parks, hospitals and offices; looks for chemicals and asbestos in the containers; helps the driver to reverse; hearing protection; scale B | 100 / 1100 / 500 | containers a day / litres / addresses a week | RC-NL-STL | 2026-12-22 |
| refus:nl-haz | Netherlands, reference function, driver for small hazardous waste: collects from firms, laboratories and dentists; checks packing, takes samples, weighs, labels and sorts; may refuse a load; keeps exact papers; needs the rules for dangerous goods | 4 | tonnes of load | RC-NL-STL | 2026-12-22 |
| refus:nl-geo | Netherlands, agreement for waste firms (GEO Services), table of April 2025: loaders in scale B, 2,768 to 2,943 a month; drivers who also load in scale D, 2,768 to 3,303 | 2768--3303 | EUR a month | RC-NL-GEO | 2026-12-22 |
| refus:nl-press | Netherlands, same loader function: watches that nobody of the team and no bystander gets under the lorry; a signal button at the back on both sides; usually one more loader in the team | 2 | buttons | RC-NL-STL | 2026-12-22 |
| refus:fr-up | France, city of Paris: the workers can rise in the hierarchy or change place and stay within the capital | 2 | moves | RC-FR-AVIS | 2026-12-22 |
| refus:es-35 | Spain, same agreement: 35 hours a week, 7 a day, with 10 minutes to wash at the end | 35 / 10 | hours / minutes | RC-ES-MAJ | 2026-12-22 |
| refus:br-ter | Brazil, Teresina, public cleaning, 2026: refuse collector 1,658.76 a month and 40 % for unhealthy work; driver 2,374.26 and 40 %; 44 hours a week; three collectors with every lorry for household refuse | 1658.76 / 40 / 3 | BRL a month / % / collectors | RC-BR-TER | 2026-12-22 |
| refus:br-terv | Brazil, derived: 1,658.76 x 1.40 = 2,322.26 | 2322.26 | BRL a month | RC-BR-TER | 2026-12-22 |
| refus:uk-people | United Kingdom, safety authority: every year people on foot are run over by refuse lorries or similar vehicles, often with fatal results; narrow streets, schools and stations need planning in advance | 1 | risk | RC-UK-HSE | 2026-12-22 |
| refus:uk-route | United Kingdom, same page: check each route, avoid the hours when schools begin and end, collect one side of the street at a time, reverse as little as possible, use mirrors, cameras and alarms, trained helpers for reversing | 6 | measures | RC-UK-HSE | 2026-12-22 |
| refus:uk-stat | United Kingdom, waste sector: 6 workers killed at work in the year to March 2026 (provisional), 5 a year on average; about 4,000 injured a year and 5,000 made ill by work | 6 / 5 / 4000 / 5000 | people | RC-UK-STAT | 2026-12-22 |
| refus:uk-ill | United Kingdom, waste sector: about 4.2 % of the workers had an illness caused by work | 4.2 | % of workers | RC-UK-STAT | 2026-12-22 |
| refus:us-nycx | United States, city of New York: extra pay for certain posts, and overtime, on top of the basic yearly pay | 2 | extras | RC-US-NYC | 2026-12-22 |
| refus:us-nyc | United States, city of New York, sanitation workers: first pay 47,752 a year; 95,316 after five and a half years; more for certain posts and for overtime | 47752 / 95316 | USD a year | RC-US-NYC | 2026-12-22 |
| refus:us-nych | United States, city of New York: written examination, place on a list, physical test, medical test, lorry licence of class A or B with the endorsement for tanks and air brakes; candidates are called in the order of the list when the department may hire | 6 | steps | RC-US-NYCH | 2026-12-22 |
| refus:us-tasks | United States, collectors: inspect the lorry, follow set routes, work the hoist and the press, dump at the disposal site, report faults, clean the lorry; tag containers to tell customers what is wrong; special rounds for food scraps, oil and electronics | 8 | tasks | RC-US-ONET | 2026-12-22 |
| refus:us-ctx | United States, collectors: protective equipment daily 99 %; outdoors in all weather daily 95 %; in a closed vehicle daily 90 %; more than 40 hours a week 64 %; same movements almost all the time 57 %; dangerous equipment daily 57 %; very hot or cold daily 56 %; time pressure daily 50 % | 99 / 95 / 90 / 64 / 57 / 57 / 56 / 50 | % of answers | RC-US-ONET | 2026-12-22 |
| refus:us-emp | United States, employed refuse and recyclable material collectors in 2025 | 156400 | employees | RC-US-ONET | 2026-12-22 |
| refus:us-med | United States, wages of refuse collectors, May 2025: lowest tenth 33,590, median 49,690, highest tenth 75,900 | 33590 / 49690 / 75900 | USD a year | RC-US-ONET | 2026-12-22 |
