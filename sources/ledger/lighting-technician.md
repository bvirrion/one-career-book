# Ledger --- lighting technicians (prefix `lightec`), Book 13, no. 14 of half B, written 2026-12-23

Pay counts from the first paid post in the job. Shared rows: study-13b-pay.md (`artbpay`), study-13b-schools.md (`artbsch`), study-sciences-pay.md (`scipay`), study-science-degrees.md (`scideg`), study-us-bls-9-14.md (`bls`), study-hospitality-pay.md (`hosp`).
Codes (not printed): O*NET-SOC 27-4015.00; ISCO-08 3521; ROME L1504; CBO 3721-10; PCS 637C, 465B.

## Sources

| key | source | URL |
|---|---|---|
| UK-PROSP-LIG | Prospects, job profile, lighting technician, broadcasting/film/video | https://www.prospects.ac.uk/job-profiles/lighting-technician-broadcasting-film-video |
| UK-NCS-LIG | National Careers Service, lighting technician | https://nationalcareers.service.gov.uk/job-profiles/lighting-technician |
| UK-NT-L4 | National Theatre, London, vacancy, lighting technician grade 4, June 2026 | https://jobs.nationaltheatre.org.uk/job/lighting-technician-grade-4-5887131 |
| UK-NT-L5 | National Theatre, London, vacancy, lighting technician grade 5, February 2025 | https://jobs.nationaltheatre.org.uk/job/lighting-technician-g5 |
| US-ONET-LIG | O*NET OnLine, details report, lighting technicians 27-4015.00 | https://www.onetonline.org/link/details/27-4015.00 |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| B13B-SHARED | rows of other ledgers named in the quantity column | sources/ledger/study-13b-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| lightec:uk-tasks | United Kingdom, tasks: assembling, setting up and rigging the lights; safety tests; scaffolding and cranes; placing the light and running the cables; checking the focus at rehearsals; programming and operating the console; changes between two shots; finding faults; taking everything down again | list | text | UK-PROSP-LIG | 2026-12-23 |
| lightec:uk-senior | United Kingdom, same page, in senior posts: looking at locations; meetings before the shoot; turning the wishes of the director of photography into light; budget, crew and hire of equipment; training the others | list | text | UK-PROSP-LIG | 2026-12-23 |
| lightec:uk-boss | United Kingdom, same page: on film sets instructions come from the gaffer, the head electrician, and from the best boy, the gaffer's assistant | rule | text | UK-PROSP-LIG | 2026-12-23 |
| lightec:uk-pay | United Kingdom, same page: from about 16,000 for trainees to 40,000 for experienced technicians; union day rates: television drama 324.70 to 368.11, big films 416.55, commercials 443; mostly freelance | 16000; 40000; 324.70-368.11; 416.55; 443 | GBP a year; GBP a day | UK-PROSP-LIG | 2026-12-23 |
| lightec:uk-hours | United Kingdom, same page: a standard day of 10 hours and one for lunch, beginning between 7 and 10; long and irregular in film, television and at concerts; hot studios, open air, heights; hard hat and safety boots; long periods away, sometimes months abroad | 10; 7-10 | hours a day; o'clock | UK-PROSP-LIG | 2026-12-23 |
| lightec:uk-route | United Kingdom, same page: no degree needed; lighting courses at drama schools; or a level 3 qualification as an electrician; or an apprenticeship as production technician; some come from theatre electrics, camera or hire firms; experience beforehand essential; a driving licence often required | rule | text | UK-PROSP-LIG | 2026-12-23 |
| lightec:ncs-tasks | United Kingdom, careers service: following the plans of the lighting designer; risk assessments; cues from the stage manager in the theatre and from the floor manager in television; manual and computer-controlled systems | list | text | UK-NCS-LIG | 2026-12-23 |
| lightec:ncs-hours | United Kingdom, same page: 42 to 44 hours a week, evenings, weekends, holidays, away from home; salary given only as variable: a weekly rate on tour, a yearly salary at a venue | 42-44 | hours a week | UK-NCS-LIG | 2026-12-23 |
| lightec:ncs-route | United Kingdom, same page: university, college, apprenticeships at levels 3 and 5, training schemes of the broadcasters, volunteering with hire firms, venues, amateur theatre; or qualify as an electrician first | list | text | UK-NCS-LIG | 2026-12-23 |
| lightec:ncs-leads | United Kingdom, same page: larger set-ups, lighting design, electrical safety and testing, pyrotechnics, rigging | list | text | UK-NCS-LIG | 2026-12-23 |
| lightec:nt-4 | United Kingdom, National Theatre 2026: lighting technician grade 4, permanent, 49,784.23 a year: rigging, focusing, consoles, follow-spots; certificates for rigging and work at height, knowledge of electricity, or the willingness to get them | 49784.23 | GBP a year | UK-NT-L4 | 2026-12-23 |
| lightec:nt-5 | United Kingdom, National Theatre 2025: lighting technician grade 5, a contract of 22 months for learning, three stages, 34,310.64 a year; at the end ready for a post of grade 4 | 34310.64; 22 | GBP a year; months | UK-NT-L5 | 2026-12-23 |
| lightec:us-def | United States: lighting technicians set up, maintain and take down lights, consoles and the electrical and rigging equipment that goes with them, for photography, film, television and live shows | definition | text | US-ONET-LIG | 2026-12-23 |
| lightec:fr-bts | France, INSEE 2023, workers of the shows (637C: electricians, stagehands and others), median band of gross yearly pay by age: 23 to 26 years 28,000--29,999; 27 to 34 years 30,000--34,999; technical assistants (465B), 39 to 42 years 35,000--39,999 | 28000-39999 | EUR a year | INSEE-BTS2023 | 2026-12-23 |
| lightec:br-est | Estimate, Brazil, from artbpay:br-cg-light (lighting technicians, wages at hiring): lowest tenth 1,811; lowest quarter 2,825; median 3,784; highest quarter 4,946 | 1811; 2825; 3784; 4946 | BRL a month | B13B-SHARED | 2026-12-23 |
| lightec:in-est | Estimate, India: no pay of lighting technicians found: assistants of public television booked by the assignment 24,500 and 35,000 a month (artbpay:in-dd-calc); 5 years shooting coordinator of the film school in Pune 61,240 (artbpay:in-ftii-rec); 10 years technical coordinator of the National School of Drama 75,000 (artbpay:in-nsd-brm) | 24500; 35000; 61240; 75000 | INR a month | B13B-SHARED | 2026-12-23 |
| lightec:us-est | Estimate, United States (artbpay:us-lw-light): entry the 10th percentile 42310; 2--3 years the 25th 52770; 5 years the median 68060; 10 years the 75th 95640 | 42310; 52770; 68060; 95640 | USD a year | B13B-SHARED | 2026-12-23 |
| lightec:id-est-0 | Estimate, Indonesia, 0 years: pay guide of graphic designers, first band raised to the minimum of Jakarta, times 1.081, the American ratio of the two occupations (68060 / 62960) (artapay:id-kk-gd minw:id-ump artapay:us-lw-graph artbpay:us-lw-light) | 6190000; 6490000 | IDR a month | B13B-SHARED | 2026-12-23 |
| lightec:id-est-2-3 | Estimate, Indonesia, 2--3 years: pay guide of graphic designers, first band raised to the minimum of Jakarta, times 1.081, the American ratio of the two occupations (68060 / 62960) (artapay:id-kk-gd minw:id-ump artapay:us-lw-graph artbpay:us-lw-light) | 6490000; 9190000 | IDR a month | B13B-SHARED | 2026-12-23 |
| lightec:id-est-5 | Estimate, Indonesia, 5 years: pay guide of graphic designers, first band raised to the minimum of Jakarta, times 1.081, the American ratio of the two occupations (68060 / 62960) (artapay:id-kk-gd minw:id-ump artapay:us-lw-graph artbpay:us-lw-light) | 8650000; 10810000 | IDR a month | B13B-SHARED | 2026-12-23 |
| lightec:id-est-10 | Estimate, Indonesia, 10 years: pay guide of graphic designers, first band raised to the minimum of Jakarta, times 1.081, the American ratio of the two occupations (68060 / 62960) (artapay:id-kk-gd minw:id-ump artapay:us-lw-graph artbpay:us-lw-light) | 10810000 | IDR a month | B13B-SHARED | 2026-12-23 |
| lightec:sa-est-0 | Estimate, Saudi Arabia 0 years: no published pay found; general civil-service scale, grade 4, step 1 (scipay:sa-g4), assumed for a public theatre or broadcaster | 4530 | SAR a month | B13B-SHARED | 2026-12-23 |
| lightec:sa-est-2-3 | Estimate, Saudi Arabia 2-3 years: no published pay found; general civil-service scale, grade 4, step 3 and 4 (scipay:sa-g4), assumed for a public theatre or broadcaster | 4990-5220 | SAR a month | B13B-SHARED | 2026-12-23 |
| lightec:sa-est-5 | Estimate, Saudi Arabia 5 years: no published pay found; general civil-service scale, grade 4, step 6 (scipay:sa-g4), assumed for a public theatre or broadcaster | 5680 | SAR a month | B13B-SHARED | 2026-12-23 |
| lightec:sa-est-10 | Estimate, Saudi Arabia 10 years: no published pay found; general civil-service scale, grade 4, step 11 (scipay:sa-g4), assumed for a public theatre or broadcaster | 6830 | SAR a month | B13B-SHARED | 2026-12-23 |
