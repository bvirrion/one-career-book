# Ledger --- Forge worker (prefix `forgew`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of occupation 51-4022 (United States); ASHE for Britain. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`, `cncmac`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS623A | INSEE, PCS 2003, unit 623a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/623a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-4022, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4022.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-US-FWS | Federal wage schedule, Norfolk area, November 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-FO | CIDJ, Opérateur / Opératrice de forge | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-de-forge |
| IN-DGT-FHT | Directorate General of Training, Forger and Heat Treater, Apprenticeship Training Scheme | https://dgt.gov.in/sites/default/files/2024-02/Forger___Heat_Treater.pdf |
| US-OPM-3802 | Office of Personnel Management, job grading standard for Metal Forging, 3802, March 1982 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3802.pdf |
| US-ONET-FO | O*NET OnLine, Forging Machine Setters, Operators, and Tenders 51-4022.00 | https://www.onetonline.org/link/details/51-4022.00 |
| ONET-W-FO | O*NET OnLine, local wages 51-4022, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4022.00 |
| UK-NCS-BS | National Careers Service, job profile Blacksmith | https://nationalcareers.service.gov.uk/job-profiles/blacksmith |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| forgew:fr-pcs | France, INSEE's list of trades for unit 623A (industrial boilermakers and sheet metal workers, forge and forming operators, tracers) names: Forgeron; Matriceur; Pilonnier | 623A | unit | INSEE-PCS623A | 2026-12-23 |
| forgew:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 623A industrial boilermakers and sheet metal workers, forge and forming operators, tracers, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forgew:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (forgew:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forgew:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (forgew:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forgew:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (forgew:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forgew:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (forgew:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forgew:us-oes | United States, wages of forging machine setters, operators and tenders (SOC 51-4022), May 2025: P10 36,800, P25 42,440, median 49,030, P75 60,130, P90 68,720 | 49030 | USD a year | ONET-W | 2026-12-22 |
| forgew:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (forgew:us-oes) | 36800 | USD a year | ONET-W | 2026-12-22 |
| forgew:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (forgew:us-oes) | 42440 | USD a year | ONET-W | 2026-12-22 |
| forgew:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (forgew:us-oes) | 45740 | USD a year | ONET-W | 2026-12-22 |
| forgew:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (forgew:us-oes) | 49030 | USD a year | ONET-W | 2026-12-22 |
| forgew:fr-place | France, national metalworking agreement: a forge worker placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET | 2026-12-22 |
| forgew:nl-place | Netherlands, metal and engineering agreement: a forge worker placed in group D, assumed by this book | D | group | IP-NL-MT | 2026-12-22 |
| forgew:es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET | 2026-12-22 |
| forgew:pt-place | Portugal, metalworking agreement: no post named forge worker; grades 10 at entry, 9 after two years, 8 after five and 7 after ten, those of the foundry worker, are assumed by this book | 10--7 | grades | IP-PT-AIM10 | 2026-12-22 |
| forgew:br-place | Brazil, Nuclep: forming and heat treatment of metal are among the work of categories D to G; category D after two years, F after five, G after ten, by the experience asked | A / D / F / G | categories | IP-BR-NUCP | 2026-12-22 |
| forgew:in-place | India: no forge worker's post with a scale was found; this book uses the artisan scale of BHEL, a public engineering company, assumed | 1 | assumption | IP-IN-BHEL | 2026-12-22 |
| forgew:fr-cidj | France, forge operator: shapes metal parts hot or cold by striking or pressing with a power hammer and a die, one by one or in series; the metal is often heated first but stays solid; the technique is for parts that must be very strong and need little precision, such as bolts and tools | 1 | statement | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-file | France, same sheet: reads the file with the sizes, the kind of steel and the heating temperature, fixes the steps and the tooling; starts from a block, a sheet or a bar | 1 | list | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-office | France, same sheet: with further study works in methods, design or research: chooses the process, directs the design of tools and prototypes, sets times and prices, computer simulation | 1 | list | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-where | France, same sheet: aircraft, car, machine and ship makers, metal producers | 5 | sectors | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-hours | France, same sheet: regular hours, but some production runs in two or three shifts, sometimes at weekends or on call | 1 | statement | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum | 1 | rule | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-study | France, same sheet: CAP Métiers de la fonderie, CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Fonderie; BTS Forge | 3 | levels | FR-CIDJ-FO | 2026-12-22 |
| forgew:fr-cidj-next | France, same sheet: by further training or promotion a qualified worker, then team leader, foreman or workshop head | 3 | steps | FR-CIDJ-FO | 2026-12-22 |
| forgew:in-fht | India, apprenticeship trade Forger and Heat Treater: 6 months of basic training and 18 months in the firm; entry after class 10; 12 months in the firm only for holders of a trade certificate | 24 | months | IN-DGT-FHT | 2026-12-22 |
| forgew:in-stamp | India, same document, drop forger: sets die and punch in the machine, heats the metal red hot, lays it on the die with long tongs, gives the signal for the blow, checks the shape by eye and moves the piece before each strike; puts oil, sawdust or coal dust on the die; may reheat and use several dies for one article | 1 | list | IN-DGT-FHT | 2026-12-22 |
| forgew:in-posts | India, same document, posts of the trade: hammerman or striker, who strikes the hot metal hard or light as directed; stamper or drop forger, who works with dies and a machine; helpers, who move the levers of the power hammer, place the metal on the anvil and carry it off; heat treater | 4 | posts | IN-DGT-FHT | 2026-12-22 |
| forgew:in-heat | India, same document, heat treater: hardens, tempers, anneals; sets temperature and time from charts, loads the furnace, cools the parts in water, oil, brine or air, may test the hardness | 1 | list | IN-DGT-FHT | 2026-12-22 |
| forgew:us-fws | United States, federal standard for metal forging: grade 8 makes simple tools and parts, straight edges and regular curves; grade 10 plans and makes shackles, crankshafts, shafts, up to about 45 kg, within 1/16 inch (1.6 mm); grade 11 large and unusual pieces, such as ship propellers of 1,350 to 29,700 kg | 8--11 | grades | US-OPM-3802 | 2026-12-22 |
| forgew:us-ops | United States, same standard: drawing out, upsetting, bending, twisting, rolling, punching; then annealing, stress relieving, tempering; heats the piece and turns it with tongs on the dies while hammer or press strikes | 1 | list | US-OPM-3802 | 2026-12-22 |
| forgew:us-metals | United States, same standard, grade 10: carbon steels, stainless steel, tool steels, brass, copper, aluminium | 6 | metals | US-OPM-3802 | 2026-12-22 |
| forgew:us-risk | United States, same standard, grade 8: often handles up to 20 kg, at times more; awkward positions for long periods; noise of hammering; heat of furnaces and hot metal, burns, cuts, bruises; dirt, dust, smoke, fumes, gases; floors sometimes uneven and wet; hard hat, gloves, ear plugs, safety shoes, glasses | 20 | kg | US-OPM-3802 | 2026-12-22 |
| forgew:us-tasks | United States, forging machine workers: read orders and drawings for tolerances and steps; set pressure and depth of the ram strokes; start with sample pieces and watch for faults; run presses, hot or cold; trim finished forgings; measure | 1 | list | US-ONET-FO | 2026-12-22 |
| forgew:us-ctx | United States, forging machine workers: standing almost all the time 86; hands in use almost all the time 89; noise every day 75; protective equipment every day 99; time pressure every day 54; more than 40 hours a week 54 | 86 / 89 / 75 / 99 / 54 / 54 | % | US-ONET-FO | 2026-12-22 |
| forgew:us-pace | United States, same group: pace set by the machine extremely important 38, not important at all 33 | 38 / 33 | % | US-ONET-FO | 2026-12-22 |
| forgew:us-oes2 | United States, forging machine setters, operators and tenders, May 2025: P10 36,800; P25 42,440; median 49,030; P75 60,130; P90 68,720 | 49030 | USD a year | ONET-W-FO | 2026-12-22 |
| forgew:uk-bs | United Kingdom, careers service, blacksmith, the craft cousin of the trade: 40 to 48 hours a week, self-employed, managing own hours; pay variable; college course, welder apprenticeship or work as an assistant | 1 | statement | UK-NCS-BS | 2026-12-22 |
| forgew:uk-bs-tasks | United Kingdom, same profile: heats metal in a forge or furnace, shapes it with hammers, punches and anvils, or hydraulic presses, joins by rivets and welds, finishes; the industrial blacksmith may manage a workshop or train as a design engineer; hot, noisy, physically demanding | 1 | list | UK-NCS-BS | 2026-12-22 |
| forgew:uk-bs-next | United Kingdom, same profile: an experienced craft blacksmith makes single pieces for customers, works in metalwork restoration or teaches | 3 | next steps | UK-NCS-BS | 2026-12-22 |
| forgew:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5212 Metal plate workers, smiths, moulders and related occupations, full-time employee jobs, gross annual pay: P30 32,959.1; median 36,685.8; P60 40,024.6 | 36685.8 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forgew:uk-ashe-op | United Kingdom, ASHE 2025 Table 14, SOC 2020 8120 Metal working machine operatives, full-time employee jobs, gross annual pay: P10 24,379.2; P25 27,273.4; median 31,332.3; P75 39,166.6 | 31332.3 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forgew:uk-est-0 | Estimate, United Kingdom, entry: the lowest tenth of metal machine operatives (forgew:uk-ashe-op) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24784.5 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forgew:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of metal machine operatives (forgew:uk-ashe-op) | 27270 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forgew:uk-est-5 | Estimate, United Kingdom, 5 years: the 30th percentile, the lowest published, of plate workers, smiths and moulders (forgew:uk-ashe) | 32960 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forgew:uk-est-10 | Estimate, United Kingdom, 10 years: the median of plate workers, smiths and moulders (forgew:uk-ashe) | 36690 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
