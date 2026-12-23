# Ledger --- cook (prefix `cook`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/cook.tex`. Shared scales: `study-hospitality-pay.md` (`hosp`); training:
`study-culinary-training.md` (`culi`); legal minimums: `study-minimum-wage.md` (`minw`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit group 5120 Cooks | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| ONET-COOK-D | O*NET OnLine, 35-2014.00 Cooks, Restaurant, details page | https://www.onetonline.org/link/details/35-2014.00 |
| ONET-COOK-W | O*NET OnLine, national wages of 35-2014.00, 2025 | https://www.onetonline.org/link/localwages/35-2014.00 |
| ONET-INST-D | O*NET OnLine, 35-2012.00 Cooks, Institution and Cafeteria, details and wages | https://www.onetonline.org/link/details/35-2012.00 |
| UK-NCS-CHEF | National Careers Service, job profile Chef (``head chef, sous chef, commis chef, cook'') | https://nationalcareers.service.gov.uk/job-profiles/chef |
| NL-HREF-KOK | Register Referentiefuncties Horeca, reference job Kok II | https://www.referentiefunctieshoreca.nl/referentiefuncties/kok-ii |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025 (revised), table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INE-EES2022 | INE, Encuesta de Estructura Salarial 2022, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| B3-HOSP | shared scales of Book 3, `sources/ledger/study-hospitality-pay.md` | sources/ledger/study-hospitality-pay.md |
| ONET-CHEF-D | O*NET OnLine, 35-1011.00 Chefs and Head Cooks, details page | https://www.onetonline.org/link/details/35-1011.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| cook:all-isco | ISCO-08 unit group 5120 Cooks | 5120 | code | ILO-ISCO | 2026-12-22 |
| cook:all-onet | O*NET-SOC code and title; job zones one to two | 35-2014.00 Cooks, Restaurant; 1--2 | code | ONET-COOK-D | 2026-12-22 |
| cook:us-tasks | Core tasks by importance: regulate the temperature of ovens, broilers, grills (94); inspect and clean the work areas (93); portion, arrange and garnish food (92); check freshness and rotate stock (91); season and cook by recipe or judgement (91); supervise kitchen staff (89); bake, roast, broil, steam meats, fish, vegetables (88); weigh and mix ingredients (87); test food by tasting, smelling, piercing (84); help other cooks in rush periods (83); wash, peel and cut vegetables (79); bake breads and pastries (74); carve and trim meats (68) | 68--94 | importance | ONET-COOK-D | 2026-12-22 |
| cook:us-edu | Education needed by a new hire: high school diploma; less than high school; next answer | 47; 34; 12 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-week | Weekly hours: 40; fewer than 40; more than 40 | 47; 38; 15 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-sched | Regular schedule; irregular | 77; 18 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-stand | Standing continually; more than half the time | 81; 14 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-hands | Using the hands continually; repetitive motions continually | 76; 63 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-ppe | Protective or safety equipment every day | 93 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-press | Time pressure every day; once a week or more; never | 30; 19; 36 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-heat | Very hot or cold temperatures every day; never | 33; 29 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-burn | Minor burns, cuts, bites or stings: once a week or more; once a month or more; once a year or more | 15; 21; 16 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-team | Teamwork extremely important; very important | 30; 51 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-freedom | Freedom to make decisions: a lot; some; limited | 37; 18; 33 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-safety | Responsibility for others' health and safety: very high; high | 40; 31 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-jobs | Employees 2025: restaurant cooks; institution and cafeteria cooks | 1417500; 454000 | people | ONET-COOK-D, ONET-INST-D | 2026-12-22 |
| cook:us-pay | Annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 28700; 34010; 37390; 44620; 47900 | USD a year | ONET-COOK-W | 2026-12-22 |
| cook:us-inst | Institution and cafeteria cooks, annual wages 2025, median; 90th percentile | 37450; 49670 | USD a year | ONET-INST-D | 2026-12-22 |
| cook:uk-place | Works in a restaurant, a hospital, a school, a college, on a cruise ship; hot, humid, physically demanding; a uniform | text | text | UK-NCS-CHEF | 2026-12-22 |
| cook:uk-hours | Hours a week; evenings, weekends, bank holidays, shifts | 40--45 | hours | UK-NCS-CHEF | 2026-12-22 |
| cook:uk-ncs-pay | Chef's pay, starter; experienced | 22000; 40000 | GBP a year | UK-NCS-CHEF | 2026-12-22 |
| cook:uk-tasks | Prepare and cook dishes and desserts, control stock, inspect deliveries, keep food safety and hygiene standards | text | text | UK-NCS-CHEF | 2026-12-22 |
| cook:uk-ashe | Full-time median 2025, 25th and 75th percentiles: SOC 5434 Chefs; SOC 5435 Cooks | 30179; 25804; 36702; 24471; 20714; 28016 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cook:uk-jobs | Employee jobs 2025, all and full time: chefs; cooks | 156; 110; 39; 15 | thousand | ONS-ASHE-T14 | 2026-12-22 |
| cook:uk-est | Estimate, United Kingdom (hosp:uk-trade): 5 years 30,179 x 0.9783 = 29,520; 10 years 30,179 x 1.0393 = 31,370; 2--3 years (24,784.50 + 29,520)/2 = 27,150 | 27150; 29520; 31370 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cook:nl-kok | Kok II: works from recipes under a professional lead; prepares and dresses dishes, cleans the kitchen, receives goods, suggests changes; lifting pans, standing and walking, heat, peaks of work, knives, burns, wet floors | text | text | NL-HREF-KOK | 2026-12-22 |
| cook:nl-cbs | Cooks 2025: jobs; hourly pay 25th percentile, median, 75th percentile | 50; 16.40; 19.00; 23.30 | thousand; EUR an hour | NL-CBS-86355 | 2026-12-22 |
| cook:nl-est | Estimate, Netherlands (hosp:nl-loon): group IV step 2, 2,562.13; group IV step 5, 2,718.95; end of group V, 3,032.79 | 2562.13; 2718.95; 3032.79 | EUR a month | B3-HOSP | 2026-12-22 |
| cook:fr-insee | Profession 636D, cooks and commis, full time all year 2023, band of the median gross pay: ages 19--22; 23--26 and older | 26000--27999; 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cook:fr-est | Estimate, France: the cook starts at about 18 with a CAP; 2--3 years = the band of ages 19--22, 5 years = ages 23--26, 10 years = ages 27--30 (cook:fr-insee) | 26000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cook:es-sen | Spain, Soria: 1,298.44 x 1.03 = 1,337.39 at 5 years; x 1.16 = 1,506.19 at 10 years (hosp:es-soria, hosp:es-soria-sen) | 1337.39; 1506.19 | EUR a month | B3-HOSP | 2026-12-22 |
| cook:es-ees | Subgroup 51, restaurant and bar staff, cooks and waiters, 2022, part time included: mean; median | 15762; 16198 | EUR a year | INE-EES2022 | 2026-12-22 |
| cook:id-est | Estimate, Indonesia: 5,729,876 x 1.0990 = 6,300,000; x 2,562.13/2,468.35 = 6,540,000; x 2,718.95/2,468.35 = 6,940,000; x 3,032.79/2,468.35 = 7,740,000 (minw:id-ump, hosp:br-ratio, hosp:nl-loon) | 6300000; 6540000; 6940000; 7740000 | IDR a month | B3-HOSP | 2026-12-22 |
| cook:sa-est | Estimate, Saudi Arabia (hosp:sa-scale): class B step 7 at 6 years 4,550; promoted then to class C at the next step above, step 3 (4,690); four yearly steps later step 7 = 4,280 + 6 x 205 = 5,510 | 5510 | SAR a month | B3-HOSP | 2026-12-22 |
| cook:us-sit | Spend time sitting: never | 82 | % | ONET-COOK-D | 2026-12-22 |
| cook:us-chef | Chefs and head cooks, O*NET 35-1011.00, annual wages 2025, median | 62470 | USD a year | ONET-CHEF-D | 2026-12-22 |
