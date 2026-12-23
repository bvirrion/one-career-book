# Ledger --- Cabinetmaker and furniture maker (prefix `cabin`), Book 2, written 2026-12-22

Pay: agreements in four countries, public scales in India and Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-7011, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-7011.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-NL-IBM | Interior-fitting and furniture agreement 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MUR | Murcia carpentry, cabinetmaking and upholstery agreement 2026--2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-CCT37 | Construction agreement, BTE 37/2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-SIMOV | Paraná furniture convention 2026/2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-PIB-DA | Dearness allowance from July 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-VITM | VITM advertisement 10-2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-CA | O*NET OnLine, Cabinetmakers and Bench Carpenters 51-7011.00 | https://www.onetonline.org/link/details/51-7011.00 |
| UK-ST0639 | Skills England, apprenticeship standard ST0639 Bespoke furniture maker | https://skillsengland.education.gov.uk/apprenticeships/st0639-v1-1 |
| UK-NCS-FM | National Careers Service, job profile Furniture maker | https://nationalcareers.service.gov.uk/job-profiles/furniture-maker |
| UK-HSE-WD | Health and Safety Executive, Woodworking: wood dust | https://www.hse.gov.uk/woodworking/wooddust.htm |
| UK-HSE-WN | Health and Safety Executive, Woodworking: noise | https://www.hse.gov.uk/woodworking/noise.htm |
| FR-BOULLE | Lycée des métiers de l'ameublement (École Boulle), CAP ébénisterie en 2 ans, March 2026 | https://ecole-boulle.org/site/assets/files/1097/cap_2_ans_ebeniste_formation_2026.pdf |
| FR-ISF | Institut pour les savoir-faire français, job sheet Ébéniste | https://www.institut-savoirfaire.fr/les-metiers-dart/ameublement-et-decoration/ebeniste |
| FR-CIDJ-EB | CIDJ, Ébéniste (21 December 2024) | https://www.cidj.com/s-orienter/metiers/ebeniste |
| FR-ISF-CE | Institut pour les Savoir-Faire Français, training directory, CAP Ébéniste | https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=CAP%20%C3%A9b%C3%A9niste&training_type=initial |
| FR-RNCP37538 | France compétences, RNCP37538, CAP Ébéniste | https://www.francecompetences.fr/recherche/rncp/37538/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| cabin:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 627D Ouvriers qualifiés de scierie, de la menuiserie industrielle et de l'ameublement, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cabin:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (cabin:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cabin:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (cabin:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cabin:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (cabin:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cabin:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (cabin:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cabin:us-oes | United States, wages of Cabinetmakers and Bench Carpenters (SOC 51-7011), May 2025: P10 35,650, P25 38,830, median 46,680, P75 55,760, P90 63,720 | 46680 | USD a year | ONET-W | 2026-12-22 |
| cabin:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (cabin:us-oes) | 35650 | USD a year | ONET-W | 2026-12-22 |
| cabin:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (cabin:us-oes) | 38830 | USD a year | ONET-W | 2026-12-22 |
| cabin:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (cabin:us-oes) | 42760 | USD a year | ONET-W | 2026-12-22 |
| cabin:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (cabin:us-oes) | 46680 | USD a year | ONET-W | 2026-12-22 |
| cabin:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5442 Furniture makers and other craft woodworkers, full-time employee jobs (8.0 thousand): gross annual pay, P20 25,244, P25 26,390, median 33,070 | 33070 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cabin:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (cabin:uk-ashe) | 25240 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cabin:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (cabin:uk-ashe) | 26390 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cabin:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (cabin:uk-ashe) | 29730 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cabin:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (cabin:uk-ashe) | 33070 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cabin:br-est-5 | Estimate, Brazil, 5 years: the floor of a level II professional (indpay:br-pr-mov) times one grade of 3 % (indpay:br-imb-step): 2,974.40 x 1.03 | 3063.63 | BRL a month | IP-BR-SIMOV | 2026-12-22 |
| cabin:br-est-10 | Estimate, Brazil, 10 years: the floor of a level II professional (indpay:br-pr-mov) times two grades of 3 % (indpay:br-imb-step): 2,974.40 x 1.0609 | 3155.54 | BRL a month | IP-BR-SIMOV | 2026-12-22 |
| cabin:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.0315 (indpay:id-sen) | 2843000--2843000 | IDR a month | IP-ID-JT | 2026-12-22 |
| cabin:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.064 (indpay:id-sen) | 2933000--2933000 | IDR a month | IP-ID-JT | 2026-12-22 |
| cabin:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.1677 (indpay:id-sen) | 3219000--3219000 | IDR a month | IP-ID-JT | 2026-12-22 |
| cabin:nl-place | Netherlands, furniture maker: group B at entry, C after two to three years, D at five, E (working foreman) at ten, the years assumed by this book | 4 | groups | IP-NL-IBM | 2026-12-22 |
| cabin:es-place | Spain, Murcia: helper at entry, second-class craftsman after two to three years, first class from five, the years assumed by this book | 3 | classes | IP-ES-MUR | 2026-12-22 |
| cabin:pt-place | Portugal, cabinetmaker: pre-craftsman or second class at entry, second to first class after two to three years, first class from five, up to the pay of a carver at ten, the years assumed by this book | 3 | classes | IP-PT-CCT37 | 2026-12-22 |
| cabin:us-tasks | United States, cabinetmakers: measure and mark parts from drawings; cut timber, shape and trim joints with planes, chisels and files; set up and run saws, jointers, mortisers, tenoners, moulders or shapers; match materials for colour, grain and texture; sand and scrape surfaces and joints; check sizes and fit | 6 | tasks | US-ONET-CA | 2026-12-22 |
| cabin:us-jobs | United States, cabinetmakers and bench carpenters, employees in 2025; openings a year on average 6,900; the number of jobs is projected to fall until 2035 | 81800 | jobs | US-ONET-CA | 2026-12-22 |
| cabin:us-stand | United States, cabinetmakers who stand almost all the time | 99 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-hands | United States, cabinetmakers who use their hands almost all the time | 95 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-exact | United States, cabinetmakers for whom exactness is extremely important | 54 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-ppe | United States, cabinetmakers who wear ordinary protective equipment every day | 65 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-cuts | United States, cabinetmakers exposed to minor cuts, burns or stings every day | 40 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-week | United States, cabinetmakers whose usual week is more than 40 hours | 27 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-auto | United States, cabinetmakers whose job is not automated at all 68, moderately automated 30 | 68 / 30 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-entry | United States, cabinetmakers: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-CA | 2026-12-22 |
| cabin:uk-job | England, bespoke furniture maker: makes and assembles single pieces to a customer's wishes, tables, chairs, cabinets, office furniture, kitchens, bedrooms, in wood, metal, glass, plastics and fabric; reads and challenges designs; machines and hand tools; prototypes, jigs and templates; design meetings on feasibility and cost; alone or in small teams, small craft workshops or larger factories; mentors apprentices | 1 | description | UK-ST0639 | 2026-12-22 |
| cabin:uk-duties | England, bespoke furniture maker: works out a schedule, makes components, sets up machines, assembles, checks quality, finishes | 6 | duties | UK-ST0639 | 2026-12-22 |
| cabin:uk-app | England, bespoke furniture maker apprenticeship, level 3, duration | 24 | months | UK-ST0639 | 2026-12-22 |
| cabin:uk-app-emp | England, employers that wrote the standard, among others: Senator, Simpsons of Greenfield Mill, Mascari, Harrison Spinks, Hypnos, Burbidge, DFS, Mills and Scott | 8 | employers | UK-ST0639 | 2026-12-22 |
| cabin:uk-app-ent | United Kingdom, advanced (level 3) apprenticeship: usually five GCSEs at grades 9 to 4 or equivalent, English and maths included; level 2 apprenticeships ask for some GCSEs | 5 | GCSEs | UK-NCS-FM | 2026-12-22 |
| cabin:uk-ncs | United Kingdom, furniture maker, starter to experienced pay | 23000--32000 | GBP a year | UK-NCS-FM | 2026-12-22 |
| cabin:uk-hours | United Kingdom, furniture maker, typical week; evenings, weekends or shifts possible | 40--44 | hours a week | UK-NCS-FM | 2026-12-22 |
| cabin:uk-next | United Kingdom, furniture maker: with experience workshop supervisor or quality control manager; with training furniture or interior design, restoration of antiques; in larger firms estimating, buying, marketing, training; own business in bespoke pieces | 7 | posts | UK-NCS-FM | 2026-12-22 |
| cabin:uk-dust | United Kingdom, wood dust: carpenters and joiners are four times more likely to get asthma than other workers; hardwood dust can cause cancer, of the nose in particular; exposure limits over eight hours 3 mg/m3 for hardwood, 5 for softwood; extraction at the machines is required | 4 | times | UK-HSE-WD | 2026-12-22 |
| cabin:uk-noise | United Kingdom, most woodworking shops are likely to exceed the upper action value of 85 decibels | 85 | dB | UK-HSE-WN | 2026-12-22 |
| cabin:fr-boulle | France, École Boulle site, CAP ébénisterie: some 30 hours a week, 12 weeks in firms over two years; places through Affelnet for pupils of the academies of Paris, Créteil and Versailles only; a favourable motivation interview after a short trial placement gives an advantage | 12 | weeks | FR-BOULLE | 2026-12-22 |
| cabin:fr-firms | France, furniture making, 2021: firms, of which 96 % with fewer than 10 employees; 40,127 employees | 12449 | firms | FR-ISF | 2026-12-22 |
| cabin:fr-shift | France, the cabinetmaker now makes more fitted pieces than whole rooms of furniture | 1 | rule | FR-ISF | 2026-12-22 |
| cabin:uk-jigs | England, bespoke furniture maker: makes jigs and templates, writes cutting lists, knows boards such as plywood, MDF and melamine-faced chipboard, veneers and laminates | 4 | skills | UK-ST0639 | 2026-12-22 |
| cabin:uk-finish | England, bespoke furniture maker: applies stains, lacquers, paints, waxes and oils by hand and with the spray gun, and corrects runs, blisters and scratches | 2 | skills | UK-ST0639 | 2026-12-22 |
| cabin:uk-challenge | England, bespoke furniture maker: questions a design, for instance whether it can be made or uses the wrong kind of wood, and offers solutions; coaches apprentices | 2 | duties | UK-ST0639 | 2026-12-22 |
| cabin:uk-test | England, bespoke furniture maker: attaches brackets, hinges, runners and handles, then tests the piece, for example opens and closes the drawers | 1 | task | UK-ST0639 | 2026-12-22 |
| cabin:us-cost | United States, cabinetmakers: talk projects over with customers, estimate amounts, kinds and costs of materials, use drawing programs and program computer-controlled machines | 4 | tasks | US-ONET-CA | 2026-12-22 |
| cabin:us-bend | United States, cabinetmakers who bend or twist the body almost all the time | 32 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-kneel | United States, cabinetmakers who kneel, crouch or stoop less than half the time | 62 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-press | United States, cabinetmakers under time pressure every day 16, at least once a week but not every day 44 | 16 / 44 | % | US-ONET-CA | 2026-12-22 |
| cabin:us-sched | United States, cabinetmakers with a regular schedule | 96 | % | US-ONET-CA | 2026-12-22 |
| cabin:fr-job | France, ébéniste: defines the model with the customer, chooses the wood, draws the plan, cuts, makes the joints, veneers, fits the metal parts; mostly in the workshop; knows the history of furniture; copies or restores old pieces; interior fittings, also in boats and aircraft | 1 | description | FR-CIDJ-EB | 2026-12-22 |
| cabin:fr-cond | France, ébéniste: mostly standing, in noise and dust | 3 | demands | FR-CIDJ-EB | 2026-12-22 |
| cabin:fr-own | France, ébéniste: self-employed craftsman or employee, mostly of small craft firms; after some years workshop head or own business; a beginner has the minimum wage | 1 | rule | FR-CIDJ-EB | 2026-12-22 |
| cabin:fr-cap | France, CAP ébéniste 2 years; then BMA ébéniste 2 years, or the craft diplomas BTM and BTMS | 2 | years | FR-ISF | 2026-12-22 |
| cabin:fr-cap-do | France, CAP ébéniste: works under a head of firm or workshop; makes simple pieces, draws plans, prepares the finish, protects and packs, helps with the installation; after some months in the firm works more on their own; jobs ébéniste, wood carver | 5 | activities | FR-RNCP37538 | 2026-12-22 |
| cabin:fr-clients | France, ébéniste: customers are mostly private people; single pieces or small series; wood, but also Corian, textile, metal and glass; restoration is a speciality; fitting-out is a growing market | 1 | rule | FR-ISF | 2026-12-22 |
| cabin:fr-lyc | France, schools listed for the CAP ébéniste, among others: lycée Napoléon (L'Aigle), lycée du Pays d'Aunis (Surgères), lycée Boutet de Monvel (Lunéville), La Bonne Graine (Paris) | 4 | schools | FR-ISF-CE | 2026-12-22 |
