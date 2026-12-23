# Ledger --- Bicycle mechanic (prefix `bicym`), Book 2, written 2026-12-22

Pay: agreement of the car, motorcycle and bicycle trade, October 2026, which places the bicycle mechanic (France); agreement of the car and two-wheeler trade, which has a job family for bicycles, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); minimum wage and metalworking agreement (Portugal); regional minimum of Paraná (Brazil); legal minimum of the automobile workshops of Puducherry, fitter's helper and assistant fitter (India); minimum wage of a town in Central Java (Indonesia); Saudi class B; 49-3091 (United States); careers service (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `minw`, `gaseng`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634C | INSEE, PCS 2003, unit 634c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3091, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3091.00 |
| VH-FR-RNQ | ANFA, RNQSA, first half of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-FR-SAL | Convention collective nationale des services de l'automobile, avenant no. 113 of 21 October 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| IP-BR-PR2 | Paraná, regional minimum 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| BI-UK-NCS | National Careers Service, Cycle mechanic | https://nationalcareers.service.gov.uk/job-profiles/cycle-mechanic |
| BI-US-ONET | O*NET OnLine, Bicycle Repairers 49-3091.00 | https://www.onetonline.org/link/details/49-3091.00 |
| BI-NL-2 | KiesMBO, Fietstechnicus | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/fietstechnicus |
| BI-NL-3 | KiesMBO, Eerste fietstechnicus | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/eerste-fietstechnicus |
| BI-FR-37007 | France compétences, RNCP37007, Mécanicien cycles | https://www.francecompetences.fr/recherche/rncp/37007/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| bicym:fr-pcs | France, INSEE's list of trades for unit 634C (skilled mechanics who maintain and repair motor vehicles) names: Mécanicien en cycles et motocycles; Mécanicien réparateur de cycles motocycles | 634C | unit | INSEE-PCS634C | 2026-12-23 |
| bicym:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634C skilled mechanics who maintain and repair motor vehicles, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| bicym:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (bicym:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| bicym:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (bicym:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| bicym:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (bicym:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| bicym:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (bicym:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| bicym:us-oes | United States, wages of bicycle repairers (SOC 49-3091), May 2025: P10 31,220, P25 36,360, median 42,780, P75 48,020, P90 55,000 | 42780 | USD a year | ONET-W | 2026-12-22 |
| bicym:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (bicym:us-oes) | 31220 | USD a year | ONET-W | 2026-12-22 |
| bicym:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (bicym:us-oes) | 36360 | USD a year | ONET-W | 2026-12-22 |
| bicym:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (bicym:us-oes) | 39570 | USD a year | ONET-W | 2026-12-22 |
| bicym:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (bicym:us-oes) | 42780 | USD a year | ONET-W | 2026-12-22 |
| bicym:br-est-5 | Estimate, Brazil, 5 years: the regional minimum (indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.03 | 2317.54 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| bicym:br-est-10 | Estimate, Brazil, 10 years: the regional minimum (indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.0609 | 2387.07 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| bicym:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,796 x 1.0609 | 15697 | INR a month | VH-IN-PY | 2026-12-22 |
| bicym:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,796 x 1.2299 | 18198 | INR a month | VH-IN-PY | 2026-12-22 |
| bicym:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-suk, veh:id-suk) times the seniority factor 1.0315 (indpay:id-sen) | 2579000--2579000 | IDR a month | VH-ID-JT | 2026-12-22 |
| bicym:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-suk, veh:id-suk) times the seniority factor 1.064 (indpay:id-sen) | 2660000--2660000 | IDR a month | VH-ID-JT | 2026-12-22 |
| bicym:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-suk, veh:id-suk) times the seniority factor 1.1677 (indpay:id-sen) | 2919000--2919000 | IDR a month | VH-ID-JT | 2026-12-22 |
| bicym:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 30,000 is the figure of the careers service for experienced workers (bicym:uk-hours) | 24780 | GBP a year | BI-UK-NCS | 2026-12-22 |
| bicym:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (30,000 - 24,780), rounded; 30,000 is the figure of the careers service for experienced workers (bicym:uk-hours) | 26080 | GBP a year | BI-UK-NCS | 2026-12-22 |
| bicym:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (30,000 - 24,780), rounded; 30,000 is the figure of the careers service for experienced workers (bicym:uk-hours) | 27390 | GBP a year | BI-UK-NCS | 2026-12-22 |
| bicym:uk-hours | United Kingdom, cycle mechanic: 37 to 44 hours a week, evenings, weekends and holidays on a rota possible; 23,000 for starters, 30,000 for experienced workers | 37--44 | hours a week | BI-UK-NCS | 2026-12-22 |
| bicym:uk-route | United Kingdom, same page: a college course in cycle maintenance; an apprenticeship as bicycle mechanic, level 2, 1 to 2 years, usually with some GCSEs; starting as a shop assistant and becoming a trainee mechanic; qualifications of the trade itself | 1--2 | years | BI-UK-NCS | 2026-12-22 |
| bicym:uk-tasks | United Kingdom, same page: talks with customers to find the problem; estimates the cost; repairs and safety checks; builds new bicycles to the customer's wishes; orders parts and keeps the stock; goes to cycling events to repair | 6 | tasks | BI-UK-NCS | 2026-12-22 |
| bicym:uk-next | United Kingdom, same page: workshop supervisor, head mechanic, training instructor, own repair business, mechanic of the national racing team | 5 | moves | BI-UK-NCS | 2026-12-22 |
| bicym:us-ctx | United States, bicycle repairers: face-to-face talks daily 98 %; telephone daily 92 %; standing almost all the time 78 %; indoors without climate control once a week or more 76 %; a lot of freedom to make decisions 65 % and to set the order of tasks 62 %; constant contact with others 41 %; outdoors daily 26 %; contaminants daily 24 % | 98 / 92 / 78 / 76 / 65 / 62 / 41 / 26 / 24 | % of answers | BI-US-ONET | 2026-12-22 |
| bicym:us-tasks | United States, same group: installs and adjusts gears, brakes, tyres; puts new bicycles together; writes estimates; cleans and greases; orders parts; sells bicycles and accessories; aligns wheels; adjusts the bicycle to its rider; builds wheels with new spokes; tyres without tubes | 10 | tasks | BI-US-ONET | 2026-12-22 |
| bicym:us-emp | United States: 12,200 employees in 2025, a decline expected by 2035; 1,200 openings a year | 12200 / 1200 | employees / openings | BI-US-ONET | 2026-12-22 |
| bicym:nl-2 | Netherlands, bicycle technician, level 2: 1 to 2 years, at school or at work; wheel bearings, lights, drive, brake cables, electric bicycles, new bicycles made ready for the customer; the vmbo diploma of any track; 50 % of students passed in the last school year | 1--2 / 50 | years / % | BI-NL-2 | 2026-12-22 |
| bicym:nl-3 | Netherlands, first bicycle technician, level 3: 2 to 3 years; ordinary, racing and mountain bicycles and e-bikes, with electrical engineering; finding faults, difficult repairs, selling; the vmbo diploma of the middle or upper track, or level 2 | 2--3 | years | BI-NL-3 | 2026-12-22 |
| bicym:nl-film2 | Netherlands, film of an apprentice: mending punctures, tightening and greasing chains, replacing crank axles, brake and gear cables, setting gears, repairing lights; his trainer checks the motor and the software of electric bicycles | 7 | tasks | BI-NL-2 | 2026-12-22 |
| bicym:nl-film3 | Netherlands, film of an apprentice from Italy: he came for the bicycle trade and wants to open an Italian bicycle shop of his own in ten years; his trainer names patience, love of technique, contact with customers and the computer, since electric bicycles are read out with it and the till is automatic; it takes years to master the trade; one can also work as a mobile bicycle mechanic | 6 | statements | BI-NL-3 | 2026-12-22 |
| bicym:fr-cyc | France, certificate Mécanicien cycles, level 3, active to October 2027: routine and periodic maintenance; assembling and setting new and used bicycles; first-level jobs on electric bicycles; workshop documents; advice to customers | 5 | tasks | BI-FR-37007 | 2026-12-22 |
| bicym:fr-shops | France, same sheet: specialised shops sell 21 % of the bicycles but make 58 % of the turnover of the trade, because of the technical ones, electric bicycles above all; 2.789 million bicycles were sold in 2021 | 21 / 58 | % | BI-FR-37007 | 2026-12-22 |
| bicym:fr-auto | France, same sheet: car centres sell electric bicycles as well and are named among the new players of the trade | 1 | statement | BI-FR-37007 | 2026-12-22 |
| bicym:fr-rnq9 | France, list of posts of the trade 2026: technical adviser for bicycles, step 9, with 10 and 11 for added tasks; expert adviser step 12 | 9 | step | VH-FR-RNQ | 2026-12-22 |
| bicym:fr-box | France, same sheet: on delivery the mechanic checks new bicycles for damage from transport, such as knocks on the frame, and for missing parts, and then assembles them | 2 | checks | BI-FR-37007 | 2026-12-22 |
| bicym:fr-grow | France, same sheet: 2.789 million bicycles sold in 2021, 5 % more than in 2019 | 2.789 / 5 | million / % | BI-FR-37007 | 2026-12-22 |
| bicym:us-fit | United States, same group: helps customers choose a bicycle that fits their body size and the use they have in mind | 1 | task | BI-US-ONET | 2026-12-22 |
