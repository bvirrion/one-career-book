# Ledger --- Vehicle paint technician (prefix `vpain`), Book 2, written 2026-12-22

Pay: INSEE unit 634A, body repairers, taken for painters (France); agreement of the car and two-wheeler trade, job family of painting, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); road haulage agreement, workshop posts, which name the painter (Portugal); Nuclep, categories with painting (Brazil); legal minimum of the automobile workshops of Puducherry, which name the painter (India); sectoral minimum of Serang (Indonesia); Saudi class B; 51-9124 (United States); ASHE 5233 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9124, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9124.00 |
| VH-UK-ISO | Health and Safety Executive, 2-pack isocyanate paints (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-BAN | Banten, sectoral minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| VP-US-ONET | O*NET OnLine, Coating, Painting, and Spraying Machine Setters, Operators, and Tenders 51-9124.00 | https://www.onetonline.org/link/details/51-9124.00 |
| VP-UK-NCS | National Careers Service, Vehicle body repairer | https://nationalcareers.service.gov.uk/job-profiles/vehicle-body-repairer |
| VP-NL-2 | KiesMBO, Autospuiter | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/autospuiter |
| VP-NL-3 | KiesMBO, Eerste autospuiter | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/eerste-autospuiter |
| VP-IN-DGT | DGT, India, Mechanic Auto Body Painting, curriculum | https://dgt.gov.in/sites/default/files/2025-01/Mech.%20Auto%20Body%20Painting_CTS2.0_NSQF-3.5.pdf |
| VP-ES-CA | BOE, Real Decreto 176/2008, Técnico en Carrocería | https://www.boe.es/eli/es/rd/2008/02/08/176 |
| VP-FR-PEI | France compétences, RNCP37540, CAP Peintre automobile | https://www.francecompetences.fr/recherche/rncp/37540/ |
| UK-SE-0448 | Skills England, apprenticeship standard Vehicle damage paint technician (version for delivery in December 2026) | https://skillsengland.education.gov.uk/apprenticeships/st0448-v1-2 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| vpain:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634A Carrossiers d'automobiles qualifiés, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vpain:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (vpain:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vpain:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (vpain:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vpain:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (vpain:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vpain:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (vpain:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vpain:us-oes | United States, wages of coating, painting and spraying machine workers (SOC 51-9124), May 2025: P10 36,260, P25 40,590, median 48,250, P75 59,680, P90 74,730 | 48250 | USD a year | ONET-W | 2026-12-22 |
| vpain:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (vpain:us-oes) | 36260 | USD a year | ONET-W | 2026-12-22 |
| vpain:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (vpain:us-oes) | 40590 | USD a year | ONET-W | 2026-12-22 |
| vpain:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (vpain:us-oes) | 44420 | USD a year | ONET-W | 2026-12-22 |
| vpain:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (vpain:us-oes) | 48250 | USD a year | ONET-W | 2026-12-22 |
| vpain:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.0609 | 15882 | INR a month | VH-IN-PY | 2026-12-22 |
| vpain:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.2299 | 18412 | INR a month | VH-IN-PY | 2026-12-22 |
| vpain:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-ser, veh:id-ser) times the seniority factor 1.0315 (indpay:id-sen) | 5514000--5514000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vpain:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-ser, veh:id-ser) times the seniority factor 1.064 (indpay:id-sen) | 5688000--5688000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vpain:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-ser, veh:id-ser) times the seniority factor 1.1677 (indpay:id-sen) | 6242000--6242000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vpain:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5233 Vehicle paint technicians, full-time employee jobs: gross annual pay, P25 28,877, median 34,156, P60 37,735; no figure is published below P25 or above P60 | 34156 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| vpain:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 12.71 an hour for 37.5 hours a week (indpay:uk-floor) | 24784.5 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| vpain:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: P25 of the full-time pay (vpain:uk-ashe), rounded | 28880 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| vpain:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from P25 to the median (vpain:uk-ashe), rounded | 31520 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| vpain:uk-est-10 | Estimate, United Kingdom, 10 years: the median (vpain:uk-ashe), rounded | 34160 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| vpain:uk-app | United Kingdom, body repair page: an advanced apprenticeship for paint technicians, next to those for panel and accident repair, usually with 5 GCSEs; a trained sprayer may apply directly; the colour is matched to the old paint; bodyshops work 42 to 44 hours a week, evenings and weekends possible | 3 / 42--44 | apprenticeships / hours a week | VP-UK-NCS | 2026-12-22 |
| vpain:uk-next | United Kingdom, same page: lead technician, supervisor or bodyshop manager, damage assessor, own business, mobile repairs | 5 | moves | VP-UK-NCS | 2026-12-22 |
| vpain:uk-iso2 | United Kingdom, two-pack paints: isocyanates are in some water-based paints, most base coats and almost all lacquers; once a person is affected, even very low exposure can trigger an attack | 1 | warning | VH-UK-ISO | 2026-12-22 |
| vpain:us-ctx | United States, spraying workers, vehicle painters among them: hands in use almost all the time 87 %; noise every day 79 %; contaminants every day 74 %; standing almost all the time 69 %; time pressure every day 68 %; hazardous conditions every day 58 %; special protection such as breathing equipment every day 55 %; very hot or cold every day 48 % | 87 / 79 / 74 / 69 / 68 / 58 / 55 / 48 | % of answers | VP-US-ONET | 2026-12-22 |
| vpain:us-tasks | United States, same group: clean off grease, dirt, rust and old paint; fill small dents and scratches; mix paint to match the original; spray primer and finish; look for blisters and streaks and correct their cause; dry with heat lamps between coats; retouch with a brush; buff and wax; take the spray gun apart and clean it; dispose of dangerous waste | 10 | tasks | VP-US-ONET | 2026-12-22 |
| vpain:us-jobs | United States, same group, which holds painters of vehicles in repair shops: 164,800 employees in 2025; growth of 3 to 4 % by 2035; 15,300 openings a year | 164800 / 3--4 / 15300 | employees / % / openings | VP-US-ONET | 2026-12-22 |
| vpain:nl-2 | Netherlands, car sprayer, level 2: 1 to 2 years, at school or at work; preparing vehicles for a new coat, protecting inside and outside what must not be sprayed, sanding, cleaning, priming, lacquering, finishing; entry with the vmbo diploma of any track; 25 % of students passed in the last school year | 1--2 / 25 | years / % | VP-NL-2 | 2026-12-22 |
| vpain:nl-3 | Netherlands, first car sprayer, level 3: 2 to 3 years; also colour theory, differences in the quality of lacquers, spray and drying booths; level 2 or the vmbo diploma | 2--3 | years | VP-NL-3 | 2026-12-22 |
| vpain:nl-film | Netherlands, film of an apprentice in Houten: in a white suit with a hood and a breathing mask; after the dent is beaten out the place is filled and sanded until nothing can be felt; then the car is masked, freed of grease and sprayed | 4 | steps | VP-NL-2 | 2026-12-22 |
| vpain:in-iti | India, trade Mechanic Auto Body Painting: 1 year (1,200 hours and 150 in a workplace), tenth class, from 14 years, 20 to a class | 1 / 20 | year / trainees | VP-IN-DGT | 2026-12-22 |
| vpain:in-skills | India, same curriculum: spray guns taken apart, cleaned and put together; practice on a paint simulator; one-room and two-room booths; computer colour matching; tinting solid and metallic colours; orange peel, runs and sags corrected; wet sanding between coats; corrosion and protection against it; breathing equipment with an air supply | 9 | skills | VP-IN-DGT | 2026-12-22 |
| vpain:es-jobs | Spain, posts open to holders of the bodywork title: painter of car bodies, heavy vehicles, tractors, machines for farms, mines and building sites, and trains; new effects in finishing paints are expected | 1 | post | VP-ES-CA | 2026-12-22 |
| vpain:fr-place | France, holders of the painter's CAP work at an independent bodyshop, at a dealer or agent of a car maker, or at a garage; after several years they may lead a team or the paint unit; body repair is open to them as a second speciality | 3 | kinds of firm | VP-FR-PEI | 2026-12-22 |
| vpain:uk-std | England, apprenticeship standard Vehicle damage paint technician, level 3: typical duration, without the assessment | 36 | months | UK-SE-0448 | 2026-12-22 |
