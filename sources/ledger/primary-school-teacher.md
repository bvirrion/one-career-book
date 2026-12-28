# Ledger --- primary school teacher (prefix `primtea`), Book 12 half A no. 3, written 2026-12-23

Shared rows: `study-12a-teachpay.md` (`humapay`), `study-12a-teachsel.md` (`humasel`), `teacher.md` (`teach`), `study-sciences-pay.md` (`scipay`), `agricultural-adviser.md` (`agadv`), `study-us-bls-9-14.md` (`bls`).

## Sources

| key | source | URL |
|---|---|---|
| PT-NCS | National Careers Service, ``Primary school teacher'' | https://nationalcareers.service.gov.uk/job-profiles/primary-school-teacher |
| PT-ONET | O*NET OnLine, 25-2021.00 Elementary school teachers, except special education | https://www.onetonline.org/link/details/25-2021.00 |
| PT-EUNL | Eurydice, Netherlands, Initial education for teachers working in early childhood and school education | https://eurydice.eacea.ec.europa.eu/eurypedia/netherlands/initial-education-teachers-working-early-childhood-and-school-education |
| PT-EUPT | Eurydice, Portugal, Initial education for teachers working in early childhood and school education | https://eurydice.eacea.ec.europa.eu/eurypedia/portugal/initial-education-teachers-working-early-childhood-and-school-education |
| BLS-KINDERGARTEN-AND-ELEMENTARY-SCHOOL-TEACHERS | U.S. Bureau of Labor Statistics, Occupational Outlook Handbook, ``kindergarten and elementary school teachers'' (pay May 2025, jobs 2025) | https://www.bls.gov/ooh/education-training-and-library/kindergarten-and-elementary-school-teachers.htm |
| BR-MEC-PISO | Ministério da Educação (Brazil), national floor for teachers 2026, 30 January 2026 | https://www.gov.br/mec/pt-br/assuntos/noticias/2026/janeiro/piso-nacional-do-magisterio-e-fixado-em-r-5-1-mil |
| ID-INFRA-PPPK | Ministry for infrastructure coordination, Indonesia, legal documentation: Presidential Regulation 11/2024 on the pay of contract staff of the state | https://jdih.kemenkoinfra.go.id/en/perpres-112024-perubahan-gaji-dan-tunjangan-pegawai-pemerintah-dengan-perjanjian-kerja |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, fichier détail postes (1/12 sample): weighted median band of gross annual pay of full-time jobs held all year, by PCS-ESE 4-position profession and 4-year age band, computed by `tools/derive_pay_data.py`; same approval, `data/derived/fr_insee_bts2023.csv`; Etalab Open Licence 2.0, source INSEE | https://www.insee.fr/fr/statistiques/8730395 |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONW-25-2021 | O*NET OnLine, national wages of 25-2021.00, Bureau of Labor Statistics 2025 | https://www.onetonline.org/link/localwages/25-2021.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| primtea:uk-tasks | England: responsible for the educational, social and emotional development of children from 3 to 11; prepare material, set up the classroom, displays; plan and teach lessons and small groups; mark work, talk to parents; manage teaching assistants; follow safeguarding procedures, work with education psychologists and social workers; organise trips, clubs and sports events; meetings and training outside usual hours; physically and emotionally demanding | 3; 11 | years | PT-NCS | 2026-12-23 |
| primtea:uk-pay | United Kingdom, careers service: 34,000 at the start, 53,000 with experience; 37 to 45 hours a week in term time, sometimes evenings | 34000; 53000; 37; 45 | GBP a year; hours | PT-NCS | 2026-12-23 |
| primtea:uk-route | England: bachelor's degree with qualified teacher status, or a degree and a postgraduate course; undergraduate teacher apprenticeship up to 4 years, postgraduate apprenticeship around 9 months; a start as teaching assistant is possible; school examinations at grade 4 or better in English, mathematics and science | 4; 9; 4 | years; months; grade | PT-NCS | 2026-12-23 |
| primtea:uk-next | England, next steps: special needs teacher, pastoral care, lead practitioner, curriculum leader, deputy head, head, private tuition, international school abroad | text | text | PT-NCS | 2026-12-23 |
| primtea:us-tasks | United States, tasks: instruct individually and in groups; rules and order; guide pupils with learning or adjustment problems; adapt methods; prepare material and classrooms; read aloud; observe and evaluate performance, behaviour, social development and health; confer with parents, teachers, counsellors, administrators; clear objectives; remedial programmes; computers and other equipment | text | text | PT-ONET | 2026-12-23 |
| primtea:us-ctx | United States, workers asked: 97 % more than 40 hours a week; 85 % speak in public every day; 54 % stand continually or almost; 54 % distracting noise every day; 46 % conflict every day; 42 % unpleasant people every day; 64 % time pressure at least weekly (21 and 43); 43 % some freedom to decide; 53 % very high responsibility for the health and safety of others | 97; 85; 54; 46; 42; 64; 43; 53 | % | PT-ONET | 2026-12-23 |
| primtea:nl-all | Netherlands: primary teachers are qualified for all subjects and for special education, not for physical education; a quarter of the course is teaching practice; no limit set by the government on the number of places; course at a university of applied sciences, entry with havo, vwo or mbo level 4 | 25 | % | PT-EUNL | 2026-12-23 |
| primtea:pt-route | Portugal: first degree in basic education, 180 ECTS, then a master's for the first cycle, 90 ECTS, or with the pre-school years or the second cycle, 120 ECTS | 180; 90; 120 | ECTS | PT-EUPT | 2026-12-23 |
| primtea:fr-insee | France, INSEE 2023, primary-school teachers (PCS 421B), median band of gross annual pay by age: 23 to 34 30,000 to 34,999; 35 to 46 35,000 to 39,999; 47 and over 40,000 to 49,999 | 30000; 34999; 35000; 39999; 40000; 49999 | EUR a year | INSEE-BTS2023 | 2026-12-23 |
| primtea:uk-check | England: enhanced background checks are required | text | text | PT-NCS | 2026-12-23 |

<!-- estimates -->

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| primtea:br-est-2-3 | Estimate, Brazil, primary-school teacher, 2--3 years: no step yet (humasel:br-piso, humapay:br-nit-step) | 5130.63 | BRL a month | BR-MEC-PISO | 2026-12-23 |
| primtea:br-est-5 | Estimate, Brazil, primary-school teacher, 5 years: floor plus one step of a tenth (humasel:br-piso, humapay:br-nit-step) | 5643.69 | BRL a month | BR-MEC-PISO | 2026-12-23 |
| primtea:br-est-10 | Estimate, Brazil, primary-school teacher, 10 years: floor plus two steps of a tenth (humasel:br-piso, humapay:br-nit-step) | 6208.06 | BRL a month | BR-MEC-PISO | 2026-12-23 |
| primtea:us-nat | United States, national wages of elementary school teachers 2025: lowest tenth 47,960; lowest quarter 57,710; median 63,970; highest quarter from 81,450 | 47960; 57710; 63970; 81450 | USD a year | ONW-25-2021 | 2026-12-24 |
| primtea:us-est-0 | Estimate, United States, primary school teacher, 0 years: national percentile placed on the years by this book: lowest tenth (primtea:us-nat) | 47960 | USD a year | ONW-25-2021 | 2026-12-24 |
| primtea:us-est-2-3 | Estimate, United States, primary school teacher, 2--3 years: national percentile placed on the years by this book: lowest quarter (primtea:us-nat) | 57710 | USD a year | ONW-25-2021 | 2026-12-24 |
| primtea:us-est-5 | Estimate, United States, primary school teacher, 5 years: national percentile placed on the years by this book: median (primtea:us-nat) | 63970 | USD a year | ONW-25-2021 | 2026-12-24 |
| primtea:us-est-10 | Estimate, United States, primary school teacher, 10 years: national percentile placed on the years by this book: start of the highest quarter (primtea:us-nat) | 81450 | USD a year | ONW-25-2021 | 2026-12-24 |

<!-- /estimates -->
