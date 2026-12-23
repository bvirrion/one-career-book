# Ledger --- chef (prefix `chef`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/chef.tex`: the head of a professional kitchen. Shared scales:
`study-hospitality-pay.md` (`hosp`); training: `study-culinary-training.md` (`culi`); UK chefs' statistics: `cook.md`.
Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit group 3434 Chefs | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| ONET-CHEF-D | O*NET OnLine, 35-1011.00 Chefs and Head Cooks, details page | https://www.onetonline.org/link/details/35-1011.00 |
| ONET-CHEF-W | O*NET OnLine, national wages of 35-1011.00, 2025 | https://www.onetonline.org/link/localwages/35-1011.00 |
| NL-HREF-CHEF | Register Referentiefuncties Horeca, reference job Chefkok II | https://www.referentiefunctieshoreca.nl/referentiefuncties/chefkok-ii |
| NL-HREF-SOUS | Register Referentiefuncties Horeca, reference job Sous-chefkok II | https://www.referentiefunctieshoreca.nl/referentiefuncties/sous-chefkok-ii |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025 (revised), table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| B3-HOSP | shared scales of Book 3, `sources/ledger/study-hospitality-pay.md` | sources/ledger/study-hospitality-pay.md |
| NY-GOTIT-HC | New York State Department of Civil Service, GOT-IT, title page Head Cook, grade 15 | https://careermobilityoffice.cs.ny.gov/cmo/gotit/titleinfo.cfm?jobcode=3102600 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| chef:all-isco | ISCO-08 unit group 3434 Chefs | 3434 | code | ILO-ISCO | 2026-12-22 |
| chef:all-onet | O*NET-SOC code and title; job zone three | 35-1011.00 Chefs and Head Cooks; 3 | code | ONET-CHEF-D | 2026-12-22 |
| chef:us-tasks | Core tasks by importance: monitor sanitation (97); instruct cooks (89); supervise and coordinate (88); order food and supplies (86); inspect supplies, equipment, work areas (83); check quantity and quality of received products (83); check the quality of raw and cooked food (82); estimate amounts and costs (82); planning, budgeting, purchasing (76); price menu items from food, labour and overhead costs (75); presentation (71); cook regularly or for special guests (71); production schedules and staffing (71) | 71--97 | importance | ONET-CHEF-D | 2026-12-22 |
| chef:us-edu | Education needed by a new hire: associate's or other two-year degree; post-secondary certificate | 54; 17 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-week | Weekly hours: more than 40; 40 | 79; 21 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-sched | Irregular schedule; regular | 42; 54 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-press | Time pressure every day | 88 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-stand | Standing continually; more than half the time | 67; 29 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-burn | Minor burns, cuts, bites or stings every day | 75 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-heat | Very hot or cold temperatures every day | 57 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-people | Unpleasant, angry or discourteous people every day; once a week or more | 29; 42 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-conflict | Conflict situations every day; once a week or more | 17; 42 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-comp | Level of competition: extremely; highly competitive | 25; 42 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-freedom | Freedom to make decisions: some; limited | 67; 21 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-team | Teamwork extremely important; very important | 50; 46 | % | ONET-CHEF-D | 2026-12-22 |
| chef:us-jobs | Employees 2025 | 220300 | people | ONET-CHEF-D | 2026-12-22 |
| chef:us-pay | Annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 37900; 48440; 62470; 78750; 98560 | USD a year | ONET-CHEF-W | 2026-12-22 |
| chef:nl-job | Chefkok II: end responsibility for the dishes; line manager of a kitchen crew of 5 to 15 (part-time included); sets recipes and menus from craft, market and margins; rosters, planned quantities, complaints, spot checks of outgoing plates, purchasing, equipment and maintenance; results measured in quality, cost of goods, gross margin, waste, staff costs, service times, HACCP | 5--15 | people | NL-HREF-CHEF | 2026-12-22 |
| chef:nl-load | Chefkok II, conditions: walking and standing, often in one place; radiant heat; peaks of work; injury from knives, machines, hot parts and wet floors | text | text | NL-HREF-CHEF | 2026-12-22 |
| chef:nl-sous | Sous-chefkok II: leads the station, and the whole kitchen when the head chef is away; trains new staff and trainees; advises on the menu; orders for the station | text | text | NL-HREF-SOUS | 2026-12-22 |
| chef:nl-est | Estimate, Netherlands (hosp:nl-loon), group VIII: step 2 = 3,176.01 x 1.02^2 = 3,304.33; step 5 3,506.58; step 10 3,871.55 | 3304.33; 3506.58; 3871.55 | EUR a month | B3-HOSP | 2026-12-22 |
| chef:fr-insee | Profession 488A, supervisors in restaurants, kitchen and production, full time all year 2023, band of the median gross pay: ages 23--26; 27--38; all ages; 47--62 | 28000--29999; 30000--34999; 30000--34999; 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chef:fr-est | Estimate, France: a first head chef's post at about 25; 2--3 years = band of ages 27--30; 5 years = 31--34; 10 years = 35--38 (chef:fr-insee) | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chef:es-sen | Spain, Soria: 1,422.04 x 1.03 = 1,464.70 at 5 years; x 1.16 = 1,649.57 at 10 years (hosp:es-soria, hosp:es-soria-sen) | 1464.70; 1649.57 | EUR a month | B3-HOSP | 2026-12-22 |
| chef:id-est | Estimate, Indonesia: 5,729,876 x 2,565.42/1,730.75 = 8,490,000; x 3,304.33/3,176.01 = 8,840,000; x 3,506.58/3,176.01 = 9,380,000; x 3,871.55/3,176.01 = 10,350,000 (minw:id-ump, hosp:br-serv, hosp:nl-loon) | 8490000; 8840000; 9380000; 10350000 | IDR a month | B3-HOSP | 2026-12-22 |
| chef:uk-est | Estimate, United Kingdom: entry = full-time median of all chefs 30,179 (cook:uk-ashe); 5 years = 75th percentile 36,702; 2--3 years = halfway, 33,440; 10 years = the experienced pay of the careers service, 40,000 (cook:uk-ncs-pay) | 30180; 33440; 36700; 40000 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chef:us-ny | New York State, head cook: supervises the kitchen staff of a smaller kitchen and dining room or of several small ones, sets the shifts, orders food, inspects; five years of large-scale cooking, two of them supervising; about 165 posts | 5; 2; 165 | years; years; posts | NY-GOTIT-HC | 2026-12-22 |
