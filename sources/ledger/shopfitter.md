# Ledger --- shopfitter (prefix `shopf`), Book 1, written 2026-12-12

Pages and documents read on 2026-12-12 (WebFetch; PDF documents read as text with pdftotext). Each source cell gives the date shown on the page or document. Rows of other Book 1 ledgers (kbf:, susp:, carp:, elec:, plumb:, ststfi:, stappr:) are cited where they hold the fact.

## Sources

| key | source | URL |
|---|---|---|
| NCS-SHOP | National Careers Service (England), job profile: Shopfitter (no date shown) | https://nationalcareers.service.gov.uk/job-profiles/shopfitter |
| FC-41867 | France compétences, RNCP41867, BAC PRO Technicien menuisier agenceur (level 4; certifier: Ministry of National Education; record published 22-01-2026, courses from 01-09-2026; statistics section empty) | https://www.francecompetences.fr/recherche/rncp/41867/ |
| SBB-25924 | SBB, certificate supplement, Meubelmaker/(scheeps)interieurbouwer, crebo 25924 | https://s-bb.nl/doc/pdf/1451098/nl-NL |
| SBB-25926 | SBB, certificate supplement, Allround meubelmaker/(scheeps)interieurbouwer, crebo 25926 | https://s-bb.nl/doc/pdf/1451101/nl-NL |
| SBB-25928 | SBB, certificate supplement, Ondernemend meubelmaker/(scheeps)interieurbouwer, crebo 25928 | https://s-bb.nl/doc/pdf/1451114/nl-NL |
| ONS-ASHE-T14 | Office for National Statistics, Annual Survey of Hours and Earnings 2025 revised, Table 14 (occupation, SOC 2020), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T20 | Office for National Statistics, ASHE 2025 revised, Table 20 (age group by occupation), via data/derived/uk_ashe2025r_t20.csv | data/derived/PAY_DATA.md |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| BOOK1-CARP | This book, carpenter and joiner chapter: pay file data/pay/carpenter.csv and its ledger sources/ledger/carpenter.md (each cell traced there to its published source) | internal |
| BOOK1-KBF | This book, kitchen and bathroom fitter chapter: ledger sources/ledger/kitchen-and-bathroom-fitter.md (Dutch, Spanish and Portuguese agreements) | internal |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| shopf:uk-ncs-tasks | England, National Careers Service, shopfitter, tasks: cut and mark out wood, metal, glass and plastic in a workshop; measure jobs on site and follow design instructions; estimate materials, labour and timescales; install units, counters, panels and frames with hand and power tools; fit shopfronts and signage; work alongside tilers and electricians; prepare bids and quotes | list | text | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-env | Same: on client sites or in workshops; physically demanding, cramped and dusty, at height, with frequent travel; safety clothing and equipment | rule | text | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-hours | Same: typical hours a week; evenings, weekends and time away from home | 42--50 | hours a week | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-pay | Same: starter / experienced salary (guide figures, not used in the pay table) | 23,000 / 45,000 | GBP a year | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-routes | Same, ways in: college courses (shopfitting bench joinery, construction operations, carpentry and joinery, the T Level in onsite construction); level-2 intermediate apprenticeships of about 2 years (fitted interiors installer, interior systems installer, carpentry and joinery), usually with some GCSEs including English and maths; a start as a shopfitter's labourer; direct application with experience in a trade such as tiling or carpentry and joinery | 2 | years (apprenticeship, about) | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-req | Same: a Shopfitting and Interior Contracting Competency Scheme (SICCS) card may be needed for some jobs; a good level of fitness | rule | text | NCS-SHOP | 2026-12-12 |
| shopf:uk-ncs-prog | Same, progression: chargehand or site foreperson; contract manager or shopfitting designer after further training; own shopfitting business | list | text | NCS-SHOP | 2026-12-12 |
| shopf:fr-bacpro | France: baccalauréat professionnel Technicien menuisier agenceur, level 4, Ministry of National Education; by school course, apprenticeship, continuing training or validation of experience; jobs: journeyman in joinery or fitting-out, skilled joiner or fitter, workshop or site technician; sectors: small and medium firms that make and install building joinery and interior and exterior fittings | 4 | level | FC-41867 | 2026-12-12 |
| shopf:nl-sbb2 | Netherlands, Meubelmaker/(scheeps)interieurbouwer (crebo 25924), MBO level 2: 2 years, 3,200 study hours; entry with the vmbo basisberoepsgerichte leerweg; works in a wood and furniture firm making furniture and interiors, mostly in the workshop and where possible on location in a building or on a ship; assembles and finishes furniture and interior products | 2 | years | SBB-25924 | 2026-12-12 |
| shopf:nl-sbb3 | Netherlands, Allround meubelmaker/(scheeps)interieurbouwer (crebo 25926), MBO level 3: 3 years, 4,800 study hours; entry with the vmbo kader, mixed or theoretical track; adds a core task ``placing furniture and interiors'' on location (survey the site, fix the grounds, place and check); not a regulated profession, the level-3 training regulated under Directive 2005/36/EC; next: the level-4 entrepreneurial furniture maker or interior builder | 3 | years | SBB-25926 | 2026-12-12 |
| shopf:nl-sbb4 | Netherlands, Ondernemend meubelmaker/(scheeps)interieurbouwer (crebo 25928), MBO level 4 | 4 | years | SBB-25928 | 2026-12-12 |
| shopf:uk-soc | UK SOC 2020 code assumed for shopfitters: 5316 Carpenters and joiners (the ONS coding index, a download, was not read; the fitted-interiors occupation is coded 5316, kbf:uk-soc) | 5316 | code | NCS-SHOP | 2026-12-12 |
| shopf:all-ratio | Ratio applied to the carpenter's cells for Brazil and Saudi Arabia: 1, since shopfitters are counted with carpenters and joiners (shopf:uk-soc) and no source gives a separate figure | 1 | ratio | BOOK1-CARP | 2026-12-12 |
| shopf:uk-ashe | UK, ASHE 2025 Table 14, SOC 2020 5316 Carpenters and joiners, full-time employee jobs: median gross annual pay (51.0 thousand jobs) | 34005 | GBP a year | ONS-ASHE-T14 | 2026-12-12 |
| shopf:uk-ashe-age | UK, ASHE 2025 Table 20, SOC 2020 group 53, full-time median gross annual pay by age: 18-21 21,459, 22-29 32,182, 30-39 39,025, 40-49 39,150; all ages 35,837 (Table 14) | 32182--39150 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| shopf:uk-est-ashe | Estimate, UK: the occupation median (shopf:uk-ashe) times its group's age-band median over the all-ages median, read linearly between band midpoints (22-29 at age 26, 30-39 at 35, 40-49 at 44.5) and held at the 22-29 value below 26; the 18-21 band, which counts apprentices, is left out; work as a qualified worker assumed to start at about 22, so entry is age 22, 2-3 years 24.5, 5 years 27, 10 years 32: entry 30,540, 2-3 years 30,540, 5 years 31,260, 10 years 34,870 | 30540--34870 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| shopf:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 632J Monteurs qualifiés en agencement, isolation, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 to 27 999; 23-26 28 000 to 29 999; 27-30 30 000 to 34 999; 31-34 30 000 to 34 999; all ages 30 000 to 34 999 | bands | EUR a year | INSEE-BTS2023 | 2026-12-12 |
| shopf:fr-est-bts | Estimate, France: the median band of the age group each point falls in (shopf:fr-bts), work assumed to start at about 20: entry 19-22, 2-3 years 23-26, 5 years 23-26, 10 years 27-30 (a missing band is replaced by the next older band) | bands | EUR a year | INSEE-BTS2023 | 2026-12-12 |
| shopf:br-est-0 | Estimate, BR, 0 years: the carpenter's cell (elec:br-cct-meio, 1749.0--2422.2 month) times 1.0 (shopf:all-ratio) = 1750--2420, three significant figures | 1750--2420 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:br-est-2-3 | Estimate, BR, 2-3 years: the carpenter's cell (carp:br-est-2-3, 1860--2720 month) times 1.0 (shopf:all-ratio) = 1860--2720, three significant figures | 1860--2720 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:br-est-5 | Estimate, BR, 5 years: the carpenter's cell (carp:br-est-5, 1960--3010 month) times 1.0 (shopf:all-ratio) = 1960--3010, three significant figures | 1960--3010 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:br-est-10 | Estimate, BR, 10 years: the carpenter's cell (carp:br-est-10, 2110--3230 month) times 1.0 (shopf:all-ratio) = 2110--3230, three significant figures | 2110--3230 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:sa-est-0 | Estimate, SA, 0 years: the carpenter's cell (carp:sa-est-0, 1970--2910 month) times 1.0 (shopf:all-ratio) = 1970--2910, three significant figures | 1970--2910 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:sa-est-2-3 | Estimate, SA, 2-3 years: the carpenter's cell (carp:sa-est-2-3, 2050--3130 month) times 1.0 (shopf:all-ratio) = 2050--3130, three significant figures | 2050--3130 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:sa-est-5 | Estimate, SA, 5 years: the carpenter's cell (carp:sa-est-5, 2120--3330 month) times 1.0 (shopf:all-ratio) = 2120--3330, three significant figures | 2120--3330 | local currency a month | BOOK1-CARP | 2026-12-12 |
| shopf:sa-est-10 | Estimate, SA, 10 years: the carpenter's cell (carp:sa-est-10, 2280--3570 month) times 1.0 (shopf:all-ratio) = 2280--3570, three significant figures | 2280--3570 | local currency a month | BOOK1-CARP | 2026-12-12 |
