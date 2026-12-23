# Ledger --- front office manager (prefix `fofm`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/front-office-manager.tex`. Shared rows: `study-hospitality-pay.md` (`hosp`), `hotel-receptionist.md`
(`hrec`), `hotel-manager.md` (`hman`), `restaurant-manager.md` (`restm`), `study-travel-pay.md` (`trav`). The points in time count from the
first post in charge of a reception team (supervisor or deputy head), then as head of front office.

## Sources

| key | source | URL |
|---|---|---|
| NL-REF-HF | Referentiefuncties horeca, Hoofd frontoffice II, with the table of levels I to III | https://www.referentiefunctieshoreca.nl/referentiefuncties/hoofd-frontoffice-ii |
| NL-REF-SF | Referentiefuncties horeca, Supervisor frontoffice II | https://www.referentiefunctieshoreca.nl/referentiefuncties/supervisor-frontoffice-ii |
| PT-BTE6-HR | Boletim do Trabalho e Emprego n.º 6, 15 February 2026: agreements AHP and AHRESP, definitions of the head and deputy head of reception | http://bte.gep.msess.gov.pt/completos/2026/bte6_2026.pdf |
| ID-UPW-RD | Politeknik Pariwisata Makassar, Diploma III in Room Division | https://poltekparmakassar.ac.id/en/diploma-iii-in-room-division-study-programme/ |
| US-ONET-9081 | O*NET OnLine, 11-9081.00 Lodging Managers | https://www.onetonline.org/link/details/11-9081.00 |
| US-ONET-9081-LW | O*NET OnLine, local wages of 11-9081.00, United States row, 2025 | https://www.onetonline.org/link/localwages/11-9081.00 |
| ONS-ASHE-T14 | Office for National Statistics, Annual Survey of Hours and Earnings 2025 revised, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| B3-SHARED | shared scales and method rows named in the text of the row | sources/ledger/study-hospitality-pay.md |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| fofm:nl-job | Netherlands, head of front office II: answers for reservations, service at the desk, keys, night audit round the clock, luggage and the watch over safety; plans and budgets, efficiency and result of the department; on average 25 to 30 workers, many part-time; hires, follows absence and performance | 25--30 | workers | NL-REF-HF | 2026-12-22 |
| fofm:nl-results | Netherlands, the same: a yearly plan explained to the directors, followed and corrected; rosters judged or drawn up; difficult bookings and complaints settled; total cost of the front office; problems that come back found, procedures improved, proposals carried out after approval | text | text | NL-REF-HF | 2026-12-22 |
| fofm:nl-levels | Netherlands: I (group 7) led by a rooms division manager, far fewer workers, shorter opening; II (group 8) superior from another field; III (group 9) a large team, a market position with higher quality demands, individual wishes of guests; upper secondary vocational level and at least one foreign language for I | 7; 8; 9 | group | NL-REF-HF | 2026-12-22 |
| fofm:nl-sup | Netherlands, supervisor front office II: coordinates about 10 workers, day planning and roster, trains new colleagues, second-line complaints, reports problems; pressure at peaks; vocational level 3, basic speech in several foreign languages, wide experience of hospitality; supervisor I: about 5 workers | 10; 5; 3 | workers; workers; level | NL-REF-SF | 2026-12-22 |
| fofm:nl-judge | Netherlands, the supervisor: takes part in hiring and in appraisal interviews; judged on how far guests feel that a complaint is taken seriously and on proposals taken up | text | text | NL-REF-SF | 2026-12-22 |
| fofm:nl-pay | Netherlands (hosp:nl-loon, hosp:nl-jobs-hotel), placing by this book: supervisor, group VI, base 2,645.47 and indicative step 2, 2,752.35; head, group VIII, base 3,176.01 at 5 years and indicative step 5, 3,506.58, at 10; end of group VIII 4,027.96 | 2645.47; 2752.35; 3176.01; 3506.58; 4027.96 | EUR a month | B3-SHARED | 2026-12-22 |
| fofm:nl-growth | Growth of the Dutch row over its entry figure: 2,752.35, 3,176.01 and 3,506.58 over 2,645.47 | 1.0404; 1.2005; 1.3255 | ratio | B3-SHARED | 2026-12-22 |
| fofm:fr-pay | France (hosp:fr-hcr-hotel, hosp:fr-hcr-month), assistant head of reception III.2 to IV.2, head IV.1 to V.1; placing by this book: III.2, III.3, IV.2, V.1 | 2094.56; 2165.85; 2285.67; 2851.40 | EUR a month | B3-SHARED | 2026-12-22 |
| fofm:es-pay | Spain, Soria 2026 (hosp:es-soria, hosp:es-soria-sen): head of reception 1,422.04 in 14 payments; with 3 % from 3 years 1,464.70; with 16 % from 9 years 1,649.57 | 1422.04; 1464.70; 1649.57 | EUR a month | B3-SHARED | 2026-12-22 |
| fofm:pt-job | Portugal, head of reception (AHRESP): supervises, coordinates, directs and, whenever necessary, carries out the services of reception and porter's desk; reports to the direction; may replace the director, the deputy director or the director's assistant; prepares all the information and reports on the reception for the direction; the deputy helps and replaces the head | text | text | PT-BTE6-HR | 2026-12-22 |
| fofm:pt-job2 | Portugal, head of reception (AHP): correspondence, invoicing and the till of receipts; organizes bookings; sets the conditions of the stay; tells the sections who arrives and leaves | text | text | PT-BTE6-HR | 2026-12-22 |
| fofm:pt-pay | Portugal, hotels of group A 2026 (hosp:pt-hotel): deputy head VI 1,084; head VIII 1,321, in 14 payments; group B 1,048 and 1,142; the points in time are this book's placing | 1084; 1321; 1048; 1142 | EUR a month | B3-SHARED | 2026-12-22 |
| fofm:br-pay | Brazil, services agreement of the city of Rio de Janeiro, March 2025 (hosp:br-serv): team leader 2,161.45, supervisor 4,418.12, receptionist 1,837.87 a month; the agreement names no head of reception, the placing is this book's | 2161.45; 4418.12; 1837.87 | BRL a month | B3-SHARED | 2026-12-22 |
| fofm:in-est | Estimate, India: Delhi's legal minimum for clerical and supervisory staff with a degree (hosp:in-delhi, 24,356) times fofm:nl-growth | 24356; 25340; 29240; 32280 | INR a month | B3-SHARED | 2026-12-22 |
| fofm:id-est | Estimate, Indonesia: Bali's minimum for star hotels (hosp:id-bali, 3,267,693) times the Portuguese ratio of deputy head to first receptionist (1,084 / 969 = 1.1187), 3,655,600, then fofm:nl-growth | 3655600; 3803300; 4388500; 4845500 | IDR a month | B3-SHARED | 2026-12-22 |
| fofm:sa-est | Estimate, Saudi Arabia: the pay at which a Saudi counts fully in the quota (minw:sa-nitaqat, 4,000) raised from class B to class C of the government scale (hosp:sa-scale, 4,280 / 3,560), 4,809, then fofm:nl-growth | 4809; 5003; 5773; 6374 | SAR a month | B3-SHARED | 2026-12-22 |
| fofm:us-titles | United States: front office manager, front desk manager, front office director and guest services manager are among the job titles reported for lodging managers | text | text | US-ONET-9081 | 2026-12-22 |
| fofm:us-est | Estimate, United States: lower half of the wages of lodging managers 2025 (hman:us-pay), as one department is a smaller post than a hotel: 10th percentile 40,070; halfway to the 25th 44,800; 25th 49,530; halfway from the 25th to the median 59,390 | 40070; 44800; 49530; 59390 | USD a year | US-ONET-9081-LW | 2026-12-22 |
| fofm:uk-est | Estimate, United Kingdom: lower half of full-time hotel and accommodation managers 2025 (SOC 1221): 20th percentile 27,526; 25th 29,679; 30th 31,001; 40th 31,849 | 27530; 29680; 31000; 31850 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| fofm:id-dip | Indonesia, Diploma III in Room Division, Makassar: 6 semesters, 110 to 120 credits; practice front office, guest rooms, laundry, hotel booking software; budget and cost of the rooms division, staff, room sales, quality, hygiene and safety | 6; 110--120 | semesters; credits | ID-UPW-RD | 2026-12-22 |
| fofm:nl-sellmore | Netherlands, the supervisor's work is judged on hospitable welcome, right information, additional sales, correct handling of the till and satisfied guests | text | text | NL-REF-SF | 2026-12-22 |
| fofm:pt-guest | Portugal, técnico de acolhimento (guest relations, AHRESP): represents the direction to guests, looks after special guests from check-in to check-out, checks that the lobby is clean and tidy, replaces the head of reception | text | text | PT-BTE6-HR | 2026-12-22 |
| fofm:nl-staff | Netherlands, head of front office II: the department has staff in the right number and quality, also for the longer term; their results, development, involvement and motivation are steered | text | text | NL-REF-HF | 2026-12-22 |
