# Ledger --- hotel receptionist (prefix `hrec`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/hotel-receptionist.tex`. Shared rows: `study-hospitality-pay.md` (`hosp`), `bartender.md` (`barten`,
night work), `restaurant-manager.md` (`restm`, BTS and Indian degree), `study-food-rules.md` (`foodr`), `barista.md`, `waiter.md`,
`study-minimum-wage.md` (`minw`), `study-industrial-pay.md` (`indpay`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| UK-NCS-REC | National Careers Service, Receptionist | https://nationalcareers.service.gov.uk/job-profiles/receptionist |
| US-ONET-4081 | O*NET OnLine, 43-4081.00 Hotel, Motel, and Resort Desk Clerks | https://www.onetonline.org/link/details/43-4081.00 |
| US-ONET-4081-LW | O*NET OnLine, local wages of 43-4081.00, United States row, 2025 | https://www.onetonline.org/link/localwages/43-4081.00 |
| NL-REF-FO | Referentiefuncties horeca, Medewerker frontoffice II, with the table of levels I to III | https://www.referentiefunctieshoreca.nl/referentiefuncties/medewerker-frontoffice-ii |
| NL-REF-SF | Referentiefuncties horeca, Supervisor frontoffice II | https://www.referentiefunctieshoreca.nl/referentiefuncties/supervisor-frontoffice-ii |
| FR-RNCP-38870 | France compétences, RNCP38870, titre professionnel Réceptionniste en hôtellerie et hôtellerie de plein air | https://www.francecompetences.fr/recherche/rncp/38870/ |
| FR-RNCP-37889 | France compétences, RNCP37889, BTS Management en hôtellerie-restauration | https://www.francecompetences.fr/recherche/rncp/37889/ |
| ES-RD1376-R | Spain, Real Decreto 1376/2008, annex VI, certificado de profesionalidad HOTA0308 Recepción en alojamientos, BOE of 6 September 2008 | https://www.boe.es/boe/dias/2008/09/06/pdfs/A36301-36505.pdf |
| ES-ALEH6-R | VI Acuerdo Laboral de ámbito Estatal para el sector de Hostelería, BOE 4 September 2026 (BOE-A-2026-18630) | https://www.boe.es/boe/dias/2026/09/04/pdfs/BOE-A-2026-18630.pdf |
| PT-BTE6-RE | Boletim do Trabalho e Emprego n.º 6, 15 February 2026: contrato coletivo AHRESP, hotels, definition and levels of the rececionista | http://bte.gep.msess.gov.pt/completos/2026/bte6_2026.pdf |
| IN-PY-HOTEL24 | Government of Puducherry, notification of 2 September 2024 on minimum wages in hotels and restaurants, gazette of 20 September 2024 | https://styandptg.py.gov.in/2024/SEPTEMBER/EXTRAORDINARYPART-I/125-PART-I%20dated%2020-09-2024.pdf |
| IN-NCHM-DFO | National Council for Hotel Management and Catering Technology, Diploma in Front Office Operation | https://nchm.gov.in/admission/diploma-front-office-operation |
| ONS-ASHE-T14 | Office for National Statistics, Annual Survey of Hours and Earnings 2025 revised, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| B3-SHARED | shared scales and method rows named in the text of the row | sources/ledger/study-hospitality-pay.md |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| hrec:uk-tasks | United Kingdom, receptionists: greet visitors and direct them; answer in person, by phone and online; manage reservations and room bookings; post and deliveries; payments and invoices | text | text | UK-NCS-REC | 2026-12-22 |
| hrec:uk-work | United Kingdom: 37 to 40 hours a week; evenings, weekends and bank holidays, on shifts | 37--40 | hours | UK-NCS-REC | 2026-12-22 |
| hrec:uk-routes | United Kingdom: college course, among them front of house reception; level 2 or 3 apprenticeships of about a year (hospitality accommodation team member; hospitality supervisor); direct application; in a hotel, starting in housekeeping and training on the job; some employers prefer GCSEs and computer skills | 2; 3; 1 | level; level; year | UK-NCS-REC | 2026-12-22 |
| hrec:uk-pay | United Kingdom, careers service: starter; experienced | 21000; 25000 | GBP a year | UK-NCS-REC | 2026-12-22 |
| hrec:uk-skills | United Kingdom, skills: customer service, detail, patience and calm in stressful situations, criticism and pressure, sensitivity and understanding, speaking, computer | text | text | UK-NCS-REC | 2026-12-22 |
| hrec:uk-ashe | United Kingdom, SOC 4216 Receptionists (all sectors) 2025, full-time jobs 81 thousand: median; 75th percentile | 24665; 28680 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| hrec:uk-est | Estimate, United Kingdom: 10 years the 75th percentile of receptionists 28,680 (hrec:uk-ashe); 5 years halfway from the National Living Wage a year (hosp:uk-nlw-year): 26,730 | 26730; 28680 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| hrec:us-tasks | United States, core tasks by importance: reservations (96); greet, register, assign rooms (96); credit and way of payment (91); post charges (89); keys (87); tell housekeeping which rooms are free (87); messages (86); comments and complaints (86); room availability (86); balance accounts and night audit (85); bills and payments (85); review the charges at check-out (85); call housekeeping or maintenance (84); keep the lobby tidy (81) | 96--81 | importance | US-ONET-4081 | 2026-12-22 |
| hrec:us-people | United States: unpleasant or angry people every day, at least once a week, at least once a month; conflict at least once a week, at least once a month | 40; 41; 19; 31; 41 | % | US-ONET-4081 | 2026-12-22 |
| hrec:us-work | United States: week of 40 hours, less; regular schedule; being exact extremely, very important; freedom to decide a lot, some; stands continually or almost; sits continually or almost; never burnt, cut or stung | 79; 21; 97; 63; 37; 40; 60; 26; 16; 97 | % | US-ONET-4081 | 2026-12-22 |
| hrec:us-edu | United States, education needed by a new hire: high school diploma; some college; two-year degree | 75; 11; 6 | % | US-ONET-4081 | 2026-12-22 |
| hrec:us-jobs | United States, employment 2025; projected growth 2025--2035 slower than average | 264600; 1--2 | jobs; % | US-ONET-4081 | 2026-12-22 |
| hrec:us-pay | United States, hotel desk clerks, annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 27120; 29810; 35070; 38100; 45470 | USD a year | US-ONET-4081-LW | 2026-12-22 |
| hrec:us-est | Estimate, United States (hosp:us-years): 27,120; 27,120 + 0.5056 x 7,950 = 31,140; 35,070; 35,070 x 1.0745 = 37,680 | 27120; 31140; 35070; 37680 | USD a year | US-ONET-4081-LW | 2026-12-22 |
| hrec:nl-job | Netherlands, front-office employee II: receives, checks in, informs and checks out guests; telephone; post; reservations of rooms and facilities; bills and till; clerical work | text | text | NL-REF-FO | 2026-12-22 |
| hrec:nl-judge | Netherlands, the same, judged on: guests' satisfaction, right transfers and records, mistakes in letters and invoices, requests carried out in time, till differences | text | text | NL-REF-FO | 2026-12-22 |
| hrec:nl-hard | Netherlands, the same, burdens: standing or sitting, sometimes tied to one place; pressure when guests arrive and leave at once while the telephone rings | text | text | NL-REF-FO | 2026-12-22 |
| hrec:nl-levels | Netherlands: I (group 3) telephone and desk, mbo 2; II (4) check-in, check-out, clerical work, mbo 2 to 3, one foreign language; III (5) sells free rooms within limits of price and discount, tailor-made information, mbo 3, several foreign languages | 3; 4; 5 | group | NL-REF-FO | 2026-12-22 |
| hrec:nl-sup | Netherlands, front-office supervisor II: coordinates a front office of about 10 workers; group 6 (hosp:nl-jobs-hotel); head of front office group 8 | 10; 6; 8 | workers; group | NL-REF-SF | 2026-12-22 |
| hrec:nl-place | Netherlands, receptionist II in group IV (hosp:nl-loon): start, indicative steps 2 and 5, end; level III in group V up to 3,032.79 | 2468.35; 2562.13; 2718.95; 2778.00; 3032.79 | EUR a month | B3-SHARED | 2026-12-22 |
| hrec:fr-tp | France, titre professionnel Réceptionniste en hôtellerie et hôtellerie de plein air, level 4: tourist information and offers, arrival, stay and departure, sale of extra services to raise turnover, control of the accounts; hotels, residences, campsites, holiday villages; many tasks at once; uniform frequent; mostly standing; evenings, nights, weekends, holidays; English at level B2 | B2 | level | FR-RNCP-38870 | 2026-12-22 |
| hrec:fr-jobs | France, the same, jobs: hotel, campsite and holiday-village receptionist, relief receptionist, night receptionist or night audit, first receptionist | text | text | FR-RNCP-38870 | 2026-12-22 |
| hrec:fr-place | France, receptionist from I.3 to IV.2 (hosp:fr-hcr-hotel); placing assumed by this book: II.1, II.3, III.2, III.3 (hosp:fr-hcr-month) | 1908.01; 2036.93; 2094.56; 2165.85 | EUR a month | B3-SHARED | 2026-12-22 |
| hrec:es-cert | Spain, certificate Recepción en alojamientos, level 3: 630 hours: commercial actions and bookings 150, reception 180, both with the same unit UF0042 of 30 hours (communication and service to the guest), counted once; management of the rooms departments 120, English 90, company placement 120; 150 + 150 + 120 + 90 + 120 = 630 (decree read again 2026-12-22); jobs: hotel receptionist, head of reception, hotel concierge | 630; 150; 180; 30; 120; 90; 120 | hours | ES-RD1376-R | 2026-12-22 |
| hrec:es-where | Spain, the same: all kinds of hotels, spas, tourist apartments, campsites, holiday towns, rural tourism, booking centres; also student and old people's residences | text | text | ES-RD1376-R | 2026-12-22 |
| hrec:es-noshow | Spain, the same: the bookings are processed to forecast the occupation, with guests who did not come, changes, cancellations and guarantees; complaints are written down and settled with discretion | text | text | ES-RD1376-R | 2026-12-22 |
| hrec:es-place | Spain, Soria 2026: receptionist 1,364.86 a month in 14 payments (hosp:es-soria); with seniority 1,405.81 at 5 years, 1,583.24 at 10 (hosp:es-soria-sen); head of reception 1,422.04 | 1364.86; 1405.81; 1583.24; 1422.04 | EUR a month | B3-SHARED | 2026-12-22 |
| hrec:pt-job | Portugal, the rececionista: receives guests and stays with them during the visit; knows the events of the hotel and the city; books and plans the use of the rooms; registers guests; posts expenses and settles bills; statistics; at night watches over the safety of the guests; keeps valuables; controls keys; luggage and post; tells the other departments who arrives and leaves | text | text | PT-BTE6-RE | 2026-12-22 |
| hrec:pt-place | Portugal, hotels of group A 2026 (hosp:pt-hotel): trainee II 940; receptionist 2nd III 957; 1st IV 969; principal V 1,044; the points in time are this book's placing; head of reception VIII 1,321 | 940; 957; 969; 1044; 1321 | EUR a month | PT-BTE6-RE | 2026-12-22 |
| hrec:br-place | Brazil, services agreement of the city of Rio de Janeiro, March 2025 (hosp:br-serv): floor of receptionists 1,837.87 a month, no steps | 1837.87 | BRL a month | B3-SHARED | 2026-12-22 |
| hrec:in-pudu | India, Puducherry, minimum wages in hotels and restaurants from September 2024, a month: grade I (receptionist, supervisor, head cook, assistant manager, cashier) 13,014; II (barman, steward, head housekeeper) 12,957; III 12,891; IV (waiter, room server) 12,835; V (room attendant, chamber maid, luggage carrier) 12,787; plus an allowance that follows consumer prices | 13014; 12957; 12891; 12835; 12787 | INR a month | IN-PY-HOTEL24 | 2026-12-22 |
| hrec:in-dip | India, Diploma in Front Office Operation: three semesters, 36 weeks of courses and 24 of industrial training; after class 12 with English | 3; 36; 24; 12 | semesters; weeks; class | IN-NCHM-DFO | 2026-12-22 |
| hrec:id-est | Estimate, Indonesia: Bali's minimum for star hotels (hosp:id-bali, 3,267,693) times the seniority factors (indpay:id-sen) | 3267693; 3370600; 3476800; 3815700 | IDR a month | B3-SHARED | 2026-12-22 |
| hrec:sa-est | Estimate, Saudi Arabia: the pay at which a Saudi counts fully in the quota (minw:sa-nitaqat, 4,000), raised by the steps of class B of the government scale (hosp:sa-cells: 3,890, 4,385, 5,210 over 3,560) | 4000; 4370; 4930; 5850 | SAR a month | B3-SHARED | 2026-12-22 |
| hrec:fr-bts-c | France, BTS Management en hôtellerie-restauration, accommodation option, jobs: assistant housekeeper, floor housekeeper, reception shift leader, assistant head of reception; later head of the welcome, general housekeeper, revenue or yield manager, head of reception, director of accommodation, deputy director, director | text | text | FR-RNCP-37889 | 2026-12-22 |
| hrec:nl-ask | Netherlands: receptionist I asks a colleague or superior for harder questions; II settles all usual questions of the field and consults if needed; III turns to the person in charge only for large financial or quality matters | text | text | NL-REF-FO | 2026-12-22 |
| hrec:uk-where | United Kingdom: receptionists work in offices, hospitals and hotels; courses exist for salon reception, office work and front of house reception; a youth-centre receptionist is the example shown | text | text | UK-NCS-REC | 2026-12-22 |
| hrec:nl-region | Netherlands, front-office employee III: a wide variety of services that needs broad knowledge of the surroundings and their facilities; collects articles from regional publications, draws up lists of events, keeps contacts in the area | text | text | NL-REF-FO | 2026-12-22 |
