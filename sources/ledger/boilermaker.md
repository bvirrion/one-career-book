# Ledger --- Boilermaker (prefix `boilm`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of
occupation 47-2011 (United States); the British agreement of engineering construction. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`, `metfab`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS623A | INSEE, PCS 2003, unit 623a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/623a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 47-2011, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/47-2011.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| ID-BTM | Governor of the Riau Islands, decree on the Batam minimum wage 2026 (as read for `chipfab`) | sources/ledger/semiconductor-fabrication-technician.md |
| IP-UK-NAECIB | National Agreement for the Engineering Construction Industry 2024--2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-UK-NAECI | NAECI communiqué 02(26), rates of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-CH | CIDJ, Chaudronnier / Chaudronnière | https://www.cidj.com/s-orienter/metiers/chaudronnier-chaudronniere |
| US-OPM-3808 | Office of Personnel Management, job grading standard for Boilermaking, 3808 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3808.pdf |
| US-ONET-BO | O*NET OnLine, Boilermakers 47-2011.00 | https://www.onetonline.org/link/details/47-2011.00 |
| IR-FR-AFPACH | Afpa, Technicien en chaudronnerie, titre professionnel (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| UK-NCS-ECT | National Careers Service, job profile Engineering construction technician | https://nationalcareers.service.gov.uk/job-profiles/engineering-construction-technician |
| UK-HSE-PS | Health and Safety Executive, About pressure systems | https://www.hse.gov.uk/pressure-systems/about.htm |
| UK-SE-0607 | Skills England, ST0607, Metal fabricator, level 3, version 1.3 | https://skillsengland.education.gov.uk/apprenticeships/st0607-v1-3 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| boilm:fr-pcs | France, INSEE's list of trades for unit 623A (industrial boilermakers and sheet metal workers, forge and forming operators, tracers) names: Chaudronnier; Chaudronnier soudeur | 623A | unit | INSEE-PCS623A | 2026-12-23 |
| boilm:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 623A industrial boilermakers and sheet metal workers, forge and forming operators, tracers, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boilm:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (boilm:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boilm:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (boilm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boilm:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (boilm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boilm:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (boilm:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| boilm:us-oes | United States, wages of boilermakers (SOC 47-2011), May 2025: P10 50,490, P25 64,760, median 76,410, P75 95,430, P90 110,370 | 76410 | USD a year | ONET-W | 2026-12-23 |
| boilm:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (boilm:us-oes) | 50490 | USD a year | ONET-W | 2026-12-23 |
| boilm:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (boilm:us-oes) | 64760 | USD a year | ONET-W | 2026-12-23 |
| boilm:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (boilm:us-oes) | 70580 | USD a year | ONET-W | 2026-12-23 |
| boilm:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (boilm:us-oes) | 76410 | USD a year | ONET-W | 2026-12-23 |
| boilm:fr-place | France, national metalworking agreement: a boilermaker placed in classes 3 to 4 at entry, 5 after two years, 6 after five, 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET | 2026-12-22 |
| boilm:nl-place | Netherlands, metal and engineering agreement: a boilermaker placed in group E, with the metal fabricator, assumed by this book | E | group | IP-NL-MT | 2026-12-22 |
| boilm:es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years, groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET | 2026-12-22 |
| boilm:pt-place | Portugal, metalworking agreement: no post named boilermaker; the grades of the maker of metal structures (serralheiro civil) are used: 9 at entry, 8 after two years, 7 from five, assumed by this book | 9--7 | grades | IP-PT-AIM10 | 2026-12-22 |
| boilm:br-place | Brazil, Nuclep: boiler and plate work is done under guidance in category E, under supervision in F, and planned and guided from G and H; the first two years are support work | A--I | categories | IP-BR-NUCP | 2026-12-22 |
| boilm:in-place | India: no boilermaker's post with a scale was found; this book uses the artisan scale of BHEL, a public engineering company, assumed | 1 | assumption | IP-IN-BHEL | 2026-12-22 |
| boilm:fr-afpa-entry | France, Technicien en chaudronnerie at Afpa, entry: the four operations, fractions, proportion, surfaces and volumes, reading and writing; access after information, an application, a test of level and an interview | 1 | rule | IR-FR-AFPACH | 2026-12-22 |
| boilm:fr-afpa-prog | France, same course: 10 weeks on common assemblies, 5 on preparing complex jobs and following each step, 4 in a firm, 9 on complex assemblies | 28 | weeks | IR-FR-AFPACH | 2026-12-22 |
| boilm:uk-weld | United Kingdom, engineering construction agreement of 2026: extra pay an hour for proven welding skills, by category, from nothing in category A to 0.47 in category E | 0.16--0.47 | GBP an hour | IP-UK-NAECI | 2026-12-22 |
| boilm:uk-away | United Kingdom, careers service, engineering construction technician: 40 to 42 hours a week, evenings, weekends, away from home | 1 | statement | UK-NCS-ECT | 2026-12-22 |
| boilm:uk-place | United Kingdom, engineering construction agreement: grade 1 at entry, 3 to 4 after two years, 5 after five, 5 to 6 after ten; the years are assumed by this book | 1--6 | grades | IP-UK-NAECIB | 2026-12-22 |
| boilm:fr-cidj | France, chaudronnier: forms parts of steel, copper, brass and light alloys; studies the drawing, traces it in full size on the sheet, cuts, bends, rolls, presses, heats when needed, adjusts, finishes, joins by welding and riveting | 1 | list | FR-CIDJ-CH | 2026-12-22 |
| boilm:fr-cidj-made | France, same sheet: small work such as household appliances and heating boilers; heavy work such as vessels, heat exchangers, bodies of trains, storage tanks of chemical plants and refineries | 2 | kinds | FR-CIDJ-CH | 2026-12-22 |
| boilm:fr-cidj-skill | France, same sheet: care, physical strength, seeing volumes in space, reading plans, computer control: folding machines, laser welding, cutting | 1 | list | FR-CIDJ-CH | 2026-12-22 |
| boilm:fr-cidj-cond | France, same sheet: workshop or site, alone or in a team, noise, almost always standing; helmet, overalls, goggles; severe safety standards; shifts possible; extra authorisations in some fields such as nuclear welding | 1 | list | FR-CIDJ-CH | 2026-12-22 |
| boilm:fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum for a worker, about 2,000 for a technician | 2000 | EUR a month | FR-CIDJ-CH | 2026-12-22 |
| boilm:fr-cidj-study | France, same sheet: CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Technicien en chaudronnerie industrielle; BTS Conception et réalisation en chaudronnerie industrielle | 3 | levels | FR-CIDJ-CH | 2026-12-22 |
| boilm:us-fws | United States, federal standard for boilermaking, grade 10: builds, repairs and tests boilers, condensers, tanks and other pressure vessels of heavy plate, in power plants and on ships; lays out parts from drawings, bends hot or cold, rolls and flanges, cuts and shapes tubes and fits them steam-tight | 10 | grade | US-OPM-3808 | 2026-12-22 |
| boilm:us-alone | United States, same standard: grade 10 boilermakers work alone or in a team, carry out standard work independently, decide the kind and quantity of materials and the order of the steps; helpers and intermediate jobs are graded lower under a separate standard | 1 | statement | US-OPM-3808 | 2026-12-22 |
| boilm:us-repair | United States, same standard: takes out boiler tubes, splits and examines them and reports; removes and lays insulating brick and firebrick; tests with acid and with water under pressure to find leaks; cleans out scale | 4 | tasks | US-OPM-3808 | 2026-12-22 |
| boilm:us-risk | United States, same standard: often lifts 23 kg, pushes and pulls up to 45 kg; vertical ladders aboard ship with tools in hand; crawls into furnaces and drums through manholes; vibration, noise, fumes, acids, flying particles; poor ventilation; heat; risk of gas explosion when a boiler is lit | 23 / 45 | kg | US-OPM-3808 | 2026-12-22 |
| boilm:us-gear | United States, same standard: safety shoes, hard hats, coveralls, safety glasses, respirators, face shields, heavy gloves, ear plugs | 8 | items | US-OPM-3808 | 2026-12-22 |
| boilm:us-tasks | United States, boilermakers: pressure tests, examination of vessels for leaks and weak spots, layout of plate, tube ends made leakproof, reference points on boiler foundations | 1 | list | US-ONET-BO | 2026-12-22 |
| boilm:us-ctx | United States, boilermakers: more than 40 hours a week 80, 40 hours 20; being exact extremely important 55, very important 43; teamwork extremely important 55; time pressure every week 73, every day 18 | 80 / 55 / 43 / 55 / 73 | % | US-ONET-BO | 2026-12-22 |
| boilm:uk-app | United Kingdom, Metal fabricator apprenticeship, level 3: 42 months; petrochemical plants, oil rigs and ships among the works; no apprenticeship named boilermaker was found | 42 | months | UK-SE-0607 | 2026-12-22 |
| boilm:uk-hse | United Kingdom, pressure systems: injury from the blast of an explosion or of released liquid or gas, from contact with steam; most systems need a written plan of examination by a competent person; those who install, maintain, repair or test need the training for it | 1 | rule | UK-HSE-PS | 2026-12-22 |
