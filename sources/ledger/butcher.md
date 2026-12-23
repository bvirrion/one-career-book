# Ledger --- butcher (prefix `butch`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/butcher.tex`. Shared scales: `study-food-shops-pay.md` (`foods`),
`study-hospitality-pay.md` (`hosp`), `study-minimum-wage.md` (`minw`), `study-us-bls.md` (`bls`); a few rows of Book 2's meat
process worker (`meatpw`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit group 7511 Butchers, fishmongers and related food preparers | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| US-ONET-3021 | O*NET OnLine, 51-3021.00 Butchers and Meat Cutters (BLS wages 2025) | https://www.onetonline.org/link/details/51-3021.00 |
| US-ONET-3021-LW | O*NET OnLine, local wages of 51-3021.00, United States row, 2025 | https://www.onetonline.org/link/localwages/51-3021.00 |
| UK-NCS-BUTCH | National Careers Service, job profile Butcher | https://nationalcareers.service.gov.uk/job-profiles/butcher |
| FR-RNCP-37535 | France Compétences, RNCP37535, CAP Boucher | https://www.francecompetences.fr/recherche/rncp/37535/ |
| FR-INRS-BOUCH | INRS, ``Boucherie - Charcuterie. Les risques du métier'' | https://www.inrs.fr/metiers/commerce-service/boucherie-charcuterie/boucherie-charcuterie-risques.html |
| NL-SBB-SLAG | SBB (Dutch vocational qualifications body), certificate supplement Slager-traiteur, level 3 | https://s-bb.nl/doc/pdf/959149/nl-NL |
| ES-INAI0108 | Lanbide (Basque employment service), sheet of the professional certificate INAI0108 Carnicería y elaboración de productos cárnicos (RD 1380/2009) | https://web.lanbide.eus/descargas/egailancas/certificados/ficha/INAI0108_FIR.pdf |
| IN-ICAR-MEAT | Indian Council of Agricultural Research, ``ICAR-NRC on Meat Organized Entrepreneurship Development Program on value addition'' (Hyderabad, 2023) | https://icar.org.in/en/icar-nrc-meat-organized-entrepreneurship-development-program-value-addition |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025 (revised), table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-CBS-86355 | CBS table 86355NED, jobs by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| B3-FOODS | shared scales of Book 3, `study-food-shops-pay.md` and `study-hospitality-pay.md` | sources/ledger/study-food-shops-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| butch:all-isco | ISCO-08 unit group 7511 Butchers, fishmongers and related food preparers; O*NET-SOC 51-3021.00 | 7511; 51-3021.00 | code | ILO-ISCO, US-ONET-3021 | 2026-12-22 |
| butch:us-tasks | Core tasks by importance: prepare and place meat in the display counter (93); wrap, weigh, label and price cuts (90); cut, trim, bone, tie and grind beef, pork, poultry and fish (89); prepare special cuts ordered by customers (88); receive, inspect and store meat on delivery (87); estimate needs and order (82); record quantities and sales (81); supervise other butchers (79); cure, smoke, tenderise and preserve (75); negotiate with supply companies (73); shape, lace and tie roasts with a boning knife, skewer and twine (72) | 72--93 | importance | US-ONET-3021 | 2026-12-22 |
| butch:us-edu | Education needed by a new hire: high school diploma; less; some college | 70; 20; 7 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-stand | Standing continually; never sitting | 86; 70 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-hands | Using the hands to handle objects or tools continually; repetitive motions continually | 93; 51 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-ppe | Protective or safety equipment every day; exposed to hazardous equipment every day | 86; 82 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-cold | Very hot or cold temperatures every day; once a week or more; never | 65; 18; 17 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-press | Time pressure every day; once a week or more; never | 62; 19; 16 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-cut | Minor burns, cuts, bites or stings every day; once a week or more; never | 27; 21; 42 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-error | An error would be extremely serious; serious | 59; 13 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-public | Dealing with customers extremely important; very important; constant contact with others | 67; 22; 63 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-week | Weekly hours: fewer than 40; 40; more than 40; regular schedule | 47; 42; 11; 93 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-freedom | Freedom to make decisions: a lot; some | 39; 19 | % | US-ONET-3021 | 2026-12-22 |
| butch:us-jobs | Employees 2025 | 138400 | people | US-ONET-3021 | 2026-12-22 |
| butch:us-pay | Annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 29460; 35510; 40140; 48050; 58110 | USD a year | US-ONET-3021-LW | 2026-12-22 |
| butch:us-est | Estimate, United States (hosp:us-years): 29,460; 29,460 + 0.5056 x 10,680 = 34,860; 40,140; 40,140 x 1.0745 = 43,130 | 29460; 34860; 40140; 43130 | USD a year | US-ONET-3021-LW | 2026-12-22 |
| butch:uk-ncs | United Kingdom: 37 to 42 hours a week, between 7 am and 6 pm on a rota; starter 23,000, experienced 35,000; prepares and sells meat and poultry, makes sausages, burgers and pies; takes deliveries, cuts, bones, trims, serves and advises, cleans knives and equipment, makes displays, manages cold stores; a store or a factory; cool, physically demanding | 37--42; 23000; 35000 | hours; GBP a year | UK-NCS-BUTCH | 2026-12-22 |
| butch:uk-routes | United Kingdom: college course; Level 2 then Level 3 apprenticeship, each up to 2 years, some GCSEs or five GCSEs at grades 9 to 4; trainee in a shop; some employers want a Level 2 Award in Food Safety, a 1-day course | 2; 5; 1 | years; GCSEs; days | UK-NCS-BUTCH | 2026-12-22 |
| butch:uk-next | United Kingdom, with experience: assistant manager in a butcher's shop, farm shop or supermarket; organic or cured meats; master butcher after further training; catering, meat manufacturing or wholesaling; own business; quality checks in abattoirs with the Food Standards Agency | text | text | UK-NCS-BUTCH | 2026-12-22 |
| butch:uk-ashe | Butchers 2025 (SOC 5431), full time: 10th percentile, 25th, median, 75th; employee jobs, all and full time | 23157; 25991; 28813; 32061; 23; 18 | GBP a year; thousand | ONS-ASHE-T14 | 2026-12-22 |
| butch:uk-est | Estimate, United Kingdom (hosp:uk-trade): 5 years 28,813 x 0.9783 = 28,190; 10 years 28,813 x 1.0393 = 29,950; 2--3 years (24,784.50 + 28,188)/2 = 26,490 | 26490; 28190; 29950 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| butch:fr-cap | France, CAP Boucher, level 3: orders, storage, preparation of the meats, sale preparations, safety and cleaning; works in craft butcher's shops, supermarkets, processing and cutting workshops | 3 | level | FR-RNCP-37535 | 2026-12-22 |
| butch:fr-insee | France, profession 636A, butchers outside industry, full time all year 2023, band of the median gross pay: ages 19--22; 23--26; 27--34; all ages | 20000--21999; 26000--27999; 30000--34999; 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| butch:fr-est | Estimate, France: a start at about 18 with the CAP; 5 years = the band of ages 23--26, its low end raised from 26,000 to the agreement's minimum of a CAP holder in 2026, 2,192 x 12 = 26,304 (foods:fr-butch); 10 years = ages 27--30 (butch:fr-insee) | 26304--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| butch:fr-inrs | France, risks of butchers and charcutiers: back pain, falls, burns, cuts; large pieces of meat to move, cold rooms, wet floors; a knife that is badly kept makes the movements more numerous and harder | text | text | FR-INRS-BOUCH | 2026-12-22 |
| butch:nl-dipl | Netherlands, Slager-traiteur, qualification level 3: works in the craft butcher's shop, the fresh-food department of a supermarket, the poulterer's or a sales van; average length 3 years, depending on earlier schooling; not a regulated profession; leads to Ondernemer vers (level 4) or an industrial firm | 3; 3 | level; years | NL-SBB-SLAG | 2026-12-22 |
| butch:nl-jobs | Netherlands, butchers and bakers, employees 2025, together | 23 | thousand | NL-CBS-86355 | 2026-12-22 |
| butch:es-cert | Spain, professional certificate INAI0108, level 2: hours; hours in a firm; entry with the lower secondary certificate among other ways | 510; 80 | hours | ES-INAI0108 | 2026-12-22 |
| butch:es-est | Estimate, Spain, Cantabria (foods:es-cant): the assistant's grade at entry, the dependiente's from 2 to 3 years on; the agreement fixes no delay | 17365.45 | EUR a year | B3-FOODS | 2026-12-22 |
| butch:pt-sen | Portugal: first butcher with 7 years in the grade at 10 years: 1,090 + 2 x 31.00 (foods:pt-accp, foods:pt-rule) | 1152.00 | EUR a month | B3-FOODS | 2026-12-22 |
| butch:in-nrc | India, National Research Centre on Meat, Hyderabad: training programme for entrepreneurs on meat products and processing, 30 January to 3 February 2023; participants | 5; 10 | days; people | IN-ICAR-MEAT | 2026-12-22 |
| butch:in-est | Estimate, India: Delhi's legal minimums (hosp:in-delhi), semi-skilled at entry, skilled from 2--3 years | 20371; 22411 | INR a month | B3-FOODS | 2026-12-22 |
| butch:id-est | Estimate, Indonesia: 5,729,876 x 1.0990 = 6,300,000 (minw:id-ump; hosp:br-meals: a butcher's floor is the cook's); x 2,652.78/2,521.05 = 6,630,000; x 2,787.81/2,521.05 = 6,960,000; x 2,911.31/2,521.05 = 7,270,000 (foods:nl-schaal) | 6300000; 6630000; 6960000; 7270000 | IDR a month | B3-FOODS | 2026-12-22 |
| butch:sa-est | Estimate, Saudi Arabia: the butcher is not named in the government scale; the cooks' cells are used (hosp:sa-cells, cook:sa-est) | 3560; 4055; 4385; 5510 | SAR a month | B3-FOODS | 2026-12-22 |
| butch:fr-year | Derived, France, butchery minimums a year (foods:fr-butch x 12): II B 24,396; III A 26,304; IV C 29,328; VI A 36,396; VI C 41,028 | 24396--41028 | EUR a year | B3-FOODS | 2026-12-22 |
| butch:nl-year | Derived, Netherlands, first step of scales 6 and 7 a year (foods:nl-uur x 12) | 34442; 35489 | EUR a year | B3-FOODS | 2026-12-22 |
