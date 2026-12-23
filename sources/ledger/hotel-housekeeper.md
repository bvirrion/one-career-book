# Ledger --- hotel housekeeper (prefix `hskp`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/hotel-housekeeper.tex`. Shared rows: `study-hospitality-pay.md` (`hosp`), `hotel-receptionist.md`
(`hrec`, Puducherry, BTS), `barista.md` (`barista`, Erechim and the Saudi estimate), `waiter.md`, `study-food-rules.md` (`foodr`),
`study-minimum-wage.md` (`minw`), `study-industrial-pay.md` (`indpay`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| UK-NCS-HSK | National Careers Service, Housekeeper (hotel) | https://nationalcareers.service.gov.uk/job-profiles/housekeeper |
| US-ONET-2012 | O*NET OnLine, 37-2012.00 Maids and Housekeeping Cleaners | https://www.onetonline.org/link/details/37-2012.00 |
| US-ONET-2012-LW | O*NET OnLine, local wages of 37-2012.00, United States row, 2025 | https://www.onetonline.org/link/localwages/37-2012.00 |
| US-ONET-1011-LW | O*NET OnLine, local wages of 37-1011.00 First-Line Supervisors of Housekeeping and Janitorial Workers, United States row, 2025 | https://www.onetonline.org/link/localwages/37-1011.00 |
| US-CA-3345 | California Code of Regulations, Title 8, section 3345, Hotel Housekeeping Musculoskeletal Injury Prevention | https://www.dir.ca.gov/title8/3345.html |
| NL-REF-HH | Referentiefuncties horeca, Medewerker huishouding II, with the table of levels | https://www.referentiefunctieshoreca.nl/referentiefuncties/medewerker-huishouding-ii |
| NL-REF-CH | Referentiefuncties horeca, Chef huishouding II, with the table of levels | https://www.referentiefunctieshoreca.nl/referentiefuncties/chef-huishouding-ii |
| FR-RNCP-36445 | France compétences, RNCP36445, Gouvernant d'hôtel | https://www.francecompetences.fr/recherche/rncp/36445/ |
| ES-RD1376-P | Spain, Real Decreto 1376/2008, annex III, certificado de profesionalidad HOTA0108 Operaciones básicas de pisos en alojamientos, BOE of 6 September 2008 | https://www.boe.es/boe/dias/2008/09/06/pdfs/A36301-36505.pdf |
| PT-BTE6-HK | Boletim do Trabalho e Emprego n.º 6, 15 February 2026: contrato coletivo AHRESP, hotels, definitions of the assistente de andares and governanta, levels | http://bte.gep.msess.gov.pt/completos/2026/bte6_2026.pdf |
| IN-NCHM-DHK | National Council for Hotel Management and Catering Technology, Diploma in Housekeeping Operation | https://nchm.gov.in/admission/diploma-housekeeping-operation |
| ONS-ASHE-T14 | Office for National Statistics, Annual Survey of Hours and Earnings 2025 revised, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| B3-SHARED | shared scales and method rows named in the text of the row | sources/ledger/study-hospitality-pay.md |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| hskp:uk-tasks | United Kingdom: cleans rooms, makes beds, replaces linen and towels; restocks food, drink and bathroom supplies; takes laundry away; deals with requests or passes them on; cleans corridors and shared areas; reports damage; as a supervisor: rotas, daily duties, inspection of rooms, recruiting and training, work with other departments | text | text | UK-NCS-HSK | 2026-12-22 |
| hskp:uk-work | United Kingdom: 37 to 40 hours a week, days, nights, weekends, on shifts; hotel, holiday accommodation, cruise ship; may be physically demanding | 37--40 | hours | UK-NCS-HSK | 2026-12-22 |
| hskp:uk-pay | United Kingdom, careers service: starter; experienced | 21000; 28000 | GBP a year | UK-NCS-HSK | 2026-12-22 |
| hskp:uk-routes | United Kingdom: direct application with experience in hospitality or customer service, employers look for hard-working, honest, punctual people; starting as cleaner, porter or kitchen staff; level 2 accommodation team member, level 3 supervisor, level 4 manager apprenticeships; college courses | 2; 3; 4 | level | UK-NCS-HSK | 2026-12-22 |
| hskp:uk-dev | United Kingdom, progression: head housekeeper, accommodation services manager; front of house, staff training, events and operations | text | text | UK-NCS-HSK | 2026-12-22 |
| hskp:uk-ashe | United Kingdom, SOC 6231 Housekeepers and related occupations 2025: jobs, all and full time; full time median, 75th percentile; SOC 6240 cleaning and housekeeping managers and supervisors, full time, median | 42; 13; 25189; 28285; 28765 | thousand; GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| hskp:uk-est | Estimate, United Kingdom: 5 years the full-time median 25,190; 10 years the 75th percentile 28,290 (hskp:uk-ashe) | 25190; 28290 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| hskp:us-tasks | United States, tasks by importance: keep carts and stores stocked and tidy (86); carry linen and supplies (85); clean rooms, halls, lifts, stairs (84); disinfect (82); empty bins (80); floors (80); report damage, theft and found articles (80); replace glasses, linen, bathroom items (79); vacuum carpets and furniture (77); windows and walls (76); dust and polish (75); move furniture, turn mattresses (71) | 86--71 | importance | US-ONET-2012 | 2026-12-22 |
| hskp:us-body | United States: continually or almost: standing 84, repetitive motions 82, walking or running 72, bending or twisting 70; never sitting 72 | 84; 82; 72; 70; 72 | % | US-ONET-2012 | 2026-12-22 |
| hskp:us-risk | United States: exposed to contaminants every day 57; to disease or infection every day 38; hazardous conditions every day 29, never 70; protective equipment every day 70; minor cuts, burns or stings never 75 | 57; 38; 29; 70; 75 | % | US-ONET-2012 | 2026-12-22 |
| hskp:us-work | United States: week of 40 hours, more, less; regular schedule; time pressure every day; no freedom to decide, limited, some, a lot; works with others but not closely | 73; 13; 14; 86; 53; 24; 22; 19; 29; 39 | % | US-ONET-2012 | 2026-12-22 |
| hskp:us-edu | United States, education needed by a new hire: less than a high school diploma; high school diploma; post-secondary certificate | 45; 36; 7 | % | US-ONET-2012 | 2026-12-22 |
| hskp:us-jobs | United States, maids and housekeeping cleaners in hotels, homes and other houses, employment 2025 | 1332100 | jobs | US-ONET-2012 | 2026-12-22 |
| hskp:us-pay | United States, the same, annual wages 2025: 10th percentile, median, 90th; supervisors of housekeeping and janitorial workers, median | 27640; 35510; 48570; 49100 | USD a year | US-ONET-2012-LW, US-ONET-1011-LW | 2026-12-22 |
| hskp:us-est | Estimate, United States (hosp:us-years): 27,640; 27,640 + 0.5056 x 7,870 = 31,620; 35,510; 35,510 x 1.0745 = 38,160 | 27640; 31620; 35510; 38160 | USD a year | US-ONET-2012-LW | 2026-12-22 |
| hskp:us-ca | United States, California: hotels have a written programme against muscle and joint injuries of housekeepers; each workplace is evaluated within three months of opening and at least once a year, with the housekeepers taking part; risks named: slips, trips, falls; awkward postures; reaching above the shoulder; lifting; bending, twisting, kneeling, squatting; pushing and pulling; training in a language they understand | 3; 1 | months; a year | US-CA-3345 | 2026-12-22 |
| hskp:nl-job | Netherlands, medewerker huishouding II: makes rooms ready: beds, vacuuming, bathroom, toilet; replaces supplies; removes waste; small attentions on request; checks the equipment, reports faults, does simple repairs; cleans shared rooms; helps to furnish rooms | text | text | NL-REF-HH | 2026-12-22 |
| hskp:nl-judge | Netherlands, the same, judged on: the checklist, the tidiness of the room, the number of rooms an hour, faults reported in time, flaws and complaints of guests | text | text | NL-REF-HH | 2026-12-22 |
| hskp:nl-hard | Netherlands, the same, burdens: effort in cleaning, in lifting full laundry bags, furniture and boxes for the minibars; walking, standing, forced postures; unpleasant work in the toilets; risk of injury from chemical cleaning products | text | text | NL-REF-HH | 2026-12-22 |
| hskp:nl-levels | Netherlands: level I (group 2) standard rooms, fixed plan, always checked, speed; level II (group 3) luxury hotels, many types of rooms, sets the order of the work, checked by sampling, quality as well as speed; mbo 1 to 2, mbo 2 | 2; 3 | group | NL-REF-HH | 2026-12-22 |
| hskp:nl-chef | Netherlands, chef huishouding: I (group 4) works along, up to 5 workers; II (group 5) leads 5 to 10: rota, stock, training, complaints, choice of new staff; mbo 3 | 4; 5; 5--10 | group; workers | NL-REF-CH | 2026-12-22 |
| hskp:nl-place | Netherlands, level II in group III (hosp:nl-loon): start, indicative step 2, end, reached before 5 years; head of housekeeping in group V up to 3,032.79 | 2468.35; 2554.85; 2582.71; 3032.79 | EUR a month | B3-SHARED | 2026-12-22 |
| hskp:fr-place | France, room attendant from I.1 to III.3, assistant housekeeper from III.2, housekeeper IV.1 to V.1 (hosp:fr-hcr-hotel); placing assumed by this book: the legal minimum for level I (minw:fr-smic), then II.1, II.2, II.3 (hosp:fr-hcr-month) | 1897.35; 1908.01; 1941.38; 2036.93 | EUR a month | B3-SHARED | 2026-12-22 |
| hskp:fr-gouv | France, registered title of hotel housekeeper (gouvernant d'hôtel): care of a suite, control of the work of the floors and of subcontractors, leading and training the team, budget, needs of guests during the stay; luxury hotels, cruises, private yachts, private employers | text | text | FR-RNCP-36445 | 2026-12-22 |
| hskp:es-cert | Spain, certificate Operaciones básicas de pisos en alojamientos, level 1: 380 hours: rooms and shared areas 120, washing of linen 90, ironing and mending 90, company placement 80; job: room attendant (camarera de pisos), room valet; also residences and health centres | 380; 120; 90; 90; 80 | hours | ES-RD1376-P | 2026-12-22 |
| hskp:es-how | Spain, the same: the trolley is loaded by the order of the tasks; the state of the room is checked before cleaning; the room is stripped and aired; what a guest left behind is handed in; the rules of the house on strangers in the rooms are kept; used linen is counted and noted | text | text | ES-RD1376-P | 2026-12-22 |
| hskp:es-place | Spain, Soria 2026: room attendant 1,298.44 a month in 14 payments (hosp:es-soria); with seniority 1,337.39 at 5 years, 1,506.19 at 10 (hosp:es-soria-sen) | 1298.44; 1337.39; 1506.19 | EUR a month | B3-SHARED | 2026-12-22 |
| hskp:pt-job | Portugal, assistente de andares: cleans, arranges and decorates the rooms; checks the electric devices, telephone, television and bathroom; laundry; keeps what guests forgot; may serve breakfast; the governanta watches the presentation and the work of the team, the linen and the materials, the complaints, and writes a daily report | text | text | PT-BTE6-HK | 2026-12-22 |
| hskp:pt-place | Portugal, hotels of group A 2026 (hosp:pt-hotel): assistente de andares III 957, principal IV 969, governanta V 1,044, governante geral VI 1,084; placing at 10 years by this book | 957; 969; 1044; 1084 | EUR a month | PT-BTE6-HK | 2026-12-22 |
| hskp:in-place | India, Puducherry (hrec:in-pudu): room attendant and chamber maid grade V 12,787 a month; head housekeeper grade II 12,957 | 12787; 12957 | INR a month | B3-SHARED | 2026-12-22 |
| hskp:in-dip | India, Diploma in Housekeeping Operation: three semesters, 36 weeks of courses, 24 of industrial training; after class 12 with English | 3; 36; 24 | semesters; weeks | IN-NCHM-DHK | 2026-12-22 |
| hskp:es-where | Spain, the same certificate: hotels, spas, tourist apartments, holiday towns, rural tourism; also health centres, student residences and residences for older people | text | text | ES-RD1376-P | 2026-12-22 |
| hskp:es-end | Spain, the same: at the end of the shift the storeroom of the floor (office) is kept in order, stocks and losses are noted, and it is checked that faults have been repaired | text | text | ES-RD1376-P | 2026-12-22 |
| hskp:nl-chef2 | Netherlands, chef huishouding: I a working level of mbo 2 to 3 and some years of work in housekeeping; II mbo 3 and experience in leading a group | 2--3; 3 | level | NL-REF-CH | 2026-12-22 |
| hskp:pt-app | Portugal, hotels: apprentice room attendant at level I, 923 a month in group A (hosp:pt-hotel); the assistente de andares is at level III | 923 | EUR a month | PT-BTE6-HK | 2026-12-22 |
| hskp:pt-extra | Portugal, assistente de andares: during short absences of the linen keeper may iron, fold and wash guests' clothes if trained for it; may help with breakfast in houses without a restaurant or coffee-shop service | text | text | PT-BTE6-HK | 2026-12-22 |
| hskp:uk-skills | United Kingdom, skills: customer service, attention to detail, flexibility, initiative, persistence and determination, speaking, administration, leading staff, computer | text | text | UK-NCS-HSK | 2026-12-22 |
