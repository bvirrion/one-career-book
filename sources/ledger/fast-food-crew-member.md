# Ledger --- fast-food crew member (prefix `crew`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/fast-food-crew-member.tex`. Shared scales: `study-hospitality-pay.md` (`hosp`),
legal minimums: `study-minimum-wage.md` (`minw`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit groups 5246 Food service counter attendants, 9411 Fast food preparers | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| ONET-FF-D | O*NET OnLine, 35-3023.00 Fast Food and Counter Workers, details page (tasks, education, work context, schedules, employment) | https://www.onetonline.org/link/details/35-3023.00 |
| ONET-FF-W | O*NET OnLine, national wages of 35-3023.00, 2025 | https://www.onetonline.org/link/localwages/35-3023.00 |
| UK-NCS-CSA | National Careers Service (UK Department for Education), job profile Counter service assistant (``crew member'') | https://nationalcareers.service.gov.uk/job-profiles/counter-service-assistant |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025 (revised), table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T20 | ONS, Annual Survey of Hours and Earnings 2025 (revised), table 20 (age), via data/derived/uk_ashe2025r_t20.csv | data/derived/PAY_DATA.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INE-EES2022 | INE, Encuesta de Estructura Salarial 2022, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| FR-RNCP-42120 | France Compétences, RNCP42120, CAP Production et service en restauration (rapide, collective, cafétéria) | https://www.francecompetences.fr/recherche/rncp/42120/ |
| FR-ROSTAND-PSR | Lycée professionnel Edmond Rostand (Paris), leaflet CAP Production et service en restaurations by apprenticeship, published by the Mission locale de Paris | https://www.missionlocale.paris/wp-content/uploads/2026/06/CAP-production-service-en-restauration-3-1.pdf |
| NL-NOORDER-BED | Noorderpoort (Groningen), programme sheet Medewerker bediening, BBL, mbo level 2, crebo 27052 | https://noorderpoort.nl/voor-studenten/opleidingen/gastheergastvrouw-bbl?pdf=1 |
| ES-TODOFP-CR | TodoFP (Spanish Ministry of Education and Vocational Training), Título Profesional Básico en Cocina y Restauración | https://www.todofp.es/que-estudiar/familias-profesionales/hosteleria-turismo/cocina-restauracion.html |
| UK-SE-HTM | Skills England, apprenticeship standard ST0233 Hospitality team member (retired) | https://skillsengland.education.gov.uk/apprenticeships/st0233-v1-0 |
| B3-HOSP | shared scales of Book 3, `sources/ledger/study-hospitality-pay.md` (Horeca-cao, Delhi minimum wages, Saudi scale of the wages item) | sources/ledger/study-hospitality-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| crew:all-isco | ISCO-08 unit groups 9411 Fast food preparers and 5246 Food service counter attendants | 9411; 5246 | code | ILO-ISCO | 2026-12-22 |
| crew:all-onet | O*NET-SOC code and title; job zones one to two | 35-3023.00 Fast Food and Counter Workers; 1--2 | code | ONET-FF-D | 2026-12-22 |
| crew:us-tasks | Core tasks by importance: accept payment and make change (85); serve customers (85); take orders and work out bills (84); balance receipts and tills (83); answer customers' comments and complaints (83); restock supplies (79); clean equipment and rooms (79); brew coffee and tea (79); prepare simple foods such as sandwiches, salads and pizza (77); use drink, milkshake and frozen-custard machines (76); wrap items (75); set up and clear dining areas (72) | 72--85 | importance | ONET-FF-D | 2026-12-22 |
| crew:us-edu | Education needed by a new hire: less than high school; high school diploma; some college | 56; 24; 17 | % | ONET-FF-D | 2026-12-22 |
| crew:us-week | Weekly hours: fewer than 40; 40; more than 40 | 63; 20; 17 | % | ONET-FF-D | 2026-12-22 |
| crew:us-sched | Regular, established schedule | 88 | % | ONET-FF-D | 2026-12-22 |
| crew:us-contact | Constant contact with others; teamwork extremely important | 89; 86 | % | ONET-FF-D | 2026-12-22 |
| crew:us-close | Very close to others; at arm's length | 48; 45 | % | ONET-FF-D | 2026-12-22 |
| crew:us-angry | Unpleasant, angry or discourteous people every day | 78 | % | ONET-FF-D | 2026-12-22 |
| crew:us-aggr | Violent or physically aggressive people every day; never | 30; 39 | % | ONET-FF-D | 2026-12-22 |
| crew:us-stand | Standing continually; more than half the time; about half the time | 54; 32; 14 | % | ONET-FF-D | 2026-12-22 |
| crew:us-walk | Walking or running continually; more than half the time | 38; 25 | % | ONET-FF-D | 2026-12-22 |
| crew:us-repet | Repetitive motions continually; about half the time | 64; 21 | % | ONET-FF-D | 2026-12-22 |
| crew:us-burn | Minor burns, cuts, bites or stings every day; never | 29; 28 | % | ONET-FF-D | 2026-12-22 |
| crew:us-press | Time pressure every day; once a week or more; never | 23; 14; 56 | % | ONET-FF-D | 2026-12-22 |
| crew:us-ppe | Protective or safety equipment every day; never | 37; 63 | % | ONET-FF-D | 2026-12-22 |
| crew:us-freedom | A lot of freedom to make decisions; limited freedom | 73; 15 | % | ONET-FF-D | 2026-12-22 |
| crew:us-out | Outdoors in all weather every day; never | 33; 65 | % | ONET-FF-D | 2026-12-22 |
| crew:us-jobs | Employees, 2025 | 3855900 | people | ONET-FF-D | 2026-12-22 |
| crew:us-pay | Annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 22840; 27700; 31200; 36070; 42650 | USD a year | ONET-FF-W | 2026-12-22 |
| crew:us-hourly | Hourly wages 2025, the same percentiles | 10.98; 13.32; 15.00; 17.34; 20.51 | USD an hour | ONET-FF-W | 2026-12-22 |
| crew:us-est | Estimate, United States (hosp:us-years): entry p10 22,840; 2--3 years 22,840 + 0.5056 x 8,360 = 27,070; 5 years 31,200; 10 years 31,200 x 1.0745 = 33,520 | 22840; 27070; 31200; 33520 | USD a year | ONET-FF-W | 2026-12-22 |
| crew:uk-names | Other names: crew member, fast-food service assistant, food and beverage server | text | text | UK-NCS-CSA | 2026-12-22 |
| crew:uk-tasks | Welcome customers and take orders; handle raw and cooked food under hygiene rules; keep eating and serving areas clean; bring food to the table or take-away point; advise on content and menu; use a till and vending machines; handle complaints | text | text | UK-NCS-CSA | 2026-12-22 |
| crew:uk-hours | Hours a week; evenings, weekends, bank holidays, split shifts | 40--42 | hours | UK-NCS-CSA | 2026-12-22 |
| crew:uk-ncs-pay | Pay of a starter; of an experienced assistant | 19000; 23000 | GBP a year | UK-NCS-CSA | 2026-12-22 |
| crew:uk-routes | Routes: college course; Level 2 foundation apprenticeship in catering and hospitality (age 16 to 21, no set qualification); Level 2 Food and Beverage Team Member apprenticeship (some GCSEs); direct application, often from a weekend or temporary job | text | text | UK-NCS-CSA | 2026-12-22 |
| crew:uk-place | At a store or a restaurant; hot and noisy; a uniform | text | text | UK-NCS-CSA | 2026-12-22 |
| crew:uk-moves | With experience, supervisor or manager | text | text | UK-NCS-CSA | 2026-12-22 |
| crew:uk-htm | Hospitality team member standard, retired | text | text | UK-SE-HTM | 2026-12-22 |
| crew:uk-ashe | SOC 9263 Kitchen and catering assistants 2025: jobs, all and full time; full-time median, 25th and 75th percentiles; median of all jobs, part time included | 324; 78; 23000; 18946; 26928; 12000 | thousand; GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| crew:uk-super | SOC 9261 Bar and catering supervisors, full time 2025, median; SOC 1222 Restaurant and catering establishment managers, full time, median | 26104; 31646 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| crew:uk-age | SOC 92 Elementary administration and service occupations, full time 2025, median pay at 22--29; at 30--39 | 26478; 28322 | GBP a year | ONS-ASHE-T20 | 2026-12-22 |
| crew:uk-est | Estimate, United Kingdom: 5 years = the National Living Wage a year (hosp:uk-nlw-year); 10 years = 24,784.50 x 28,322/26,478 = 26,510 | 24784.50; 26510 | GBP a year | ONS-ASHE-T20 | 2026-12-22 |
| crew:nl-cbs | Kitchen helpers, hourly pay 2025: 25th percentile, median, 75th percentile (young workers on youth rates included) | 8.00; 11.50; 16.60 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| crew:nl-est | Estimate, Netherlands (hosp:nl-loon): 2--3 years = indicative step 2 of group III, 2,554.85; 5 and 10 years = end of group III, 2,582.71 | 2554.85; 2582.71 | EUR a month | B3-HOSP | 2026-12-22 |
| crew:fr-insee | Profession 561D, kitchen helpers and multi-skilled restaurant employees, full time all year 2023, band of the median gross pay: ages 19--22; 23--26 and all ages | 22000--23999; 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| crew:es-ees | Subgroup 93, food preparation helpers, 2022, part time included: mean; median | 14323; 15192 | EUR a year | INE-EES2022 | 2026-12-22 |
| crew:fr-cap | CAP Production et service en restauration, level 3; jobs: fast-food employee, collective-catering employee, cafeteria employee | 3 | level | FR-RNCP-42120 | 2026-12-22 |
| crew:fr-rostand | Lycée Edmond Rostand, Paris: the CAP by apprenticeship with the City of Paris; wished entry level from the sixth to the third class, no prerequisite; online pre-registration; on to a one-year complementary certificate or, with a very good record, a two-year bac pro | text | text | FR-ROSTAND-PSR | 2026-12-22 |
| crew:nl-mbo | Medewerker bediening (service employee), mbo level 2, BBL, 2 years: one school day a week, at least 20 hours a week at a recognised training company; from age 16; vmbo diploma, mbo level 1 or the move up to the fourth year of havo | 2; 20; 16 | years; hours; years | NL-NOORDER-BED | 2026-12-22 |
| crew:es-fpb | Título Profesional Básico en Cocina y Restauración: 2,000 hours; ages 15 to 17, three years of lower secondary, proposed by the teaching team; jobs: kitchen assistant, also where the menu is simple and quick, waiter's assistant | 2000; 15--17 | hours; years | ES-TODOFP-CR | 2026-12-22 |
| crew:in-est | Estimate, India (hosp:in-delhi): entry the unskilled minimum 18,456; 2--3 and 5 years the semi-skilled 20,371; 10 years the skilled 22,411 | 18456; 20371; 22411 | INR a month | B3-HOSP | 2026-12-22 |
| crew:id-est | Estimate, Indonesia: 5,729,876 x 2,554.85/2,468.35 = 5,930,000; x 2,582.71/2,468.35 = 6,000,000 (minw:id-ump, hosp:nl-loon) | 5930000; 6000000 | IDR a month | B3-HOSP | 2026-12-22 |
| crew:sa-est | Estimate, Saudi Arabia (hosp:sa-cells): class A steps 1, 4, 6 and 11, no promotion | 3000; 3375; 3625; 4250 | SAR a month | B3-HOSP | 2026-12-22 |
