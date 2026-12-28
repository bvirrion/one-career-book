# Ledger --- sports analyst (prefix `sportan`), Book 7, written 2026-12-12

Ids of other ledgers (danal:, dev:, quant:, fx:, ppp:) are cited directly in the profile; the estimates build on the
data analyst's pay table (data/pay/data-analyst.csv).

## Sources

| key | source | URL |
|---|---|---|
| NCS-SPORTSCI | National Careers Service (England), job profile Sports scientist (alternative titles include sports performance analyst) | https://nationalcareers.service.gov.uk/job-profiles/sports-scientist |
| AIS-PA | Australian Institute of Sport (Australian Sports Commission), Clearinghouse for Sport, Performance analysis (last updated 4 September 2025) | https://www.ausport.gov.au/clearinghouse/evidence/performance-analysis |
| CMET-SPA | Cardiff Metropolitan University, MSc Professional Practice (Sport Performance Analysis), course page, entry 2027 | https://www.cardiffmet.ac.uk/courses/postgraduate/msc-professional-practice-sport-performance-analysis/ |
| ROUEN-EOPS | Université de Rouen Normandie, Master STAPS EOPS, parcours Analyse de Jeu et Big Data, programme sheet (PDF, ``Dernière mise à jour le 17 juillet 2024'') | https://formation.univ-rouen.fr/plugins/odf-web/www/_content/subprogram-subprogram1-master-staps-eops-analyse-de-jeu-et-big-data-fr-fr-2/Master%20STAPS%20EOPS,%20Analyse%20de%20Jeu%20et%20Big%20Data.pdf |
| SU-SPAN | Syracuse University, Sport Analytics B.S., David B. Falk College of Sport, programme page | https://www.syracuse.edu/academics/programs/sport-analytics/ |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| sportan:uk-g-0 | Sports scientist (alternative title sports performance analyst), England, average salary, starter | 25000 | GBP a year | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-g-10 | Same, experienced (the careers service does not give the years; read as 10 years) | 50000 | GBP a year | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-hours | England: 37 to 39 hours a week; evening and weekend work when attending events or appointments | 37--39 | hours a week | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-tasks | England, tasks: analyse training and competition data to find improvements; design plans to develop individual or team performance; take part in research projects; skills: good maths, logical reasoning, computers, communication | list | tasks | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-route | England: a sport and exercise science degree, or a related science degree then a postgraduate sports science qualification; postgraduate study is common; usually 2 to 3 A levels for a degree; no apprenticeship available when the page was checked | rule | education | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-where | England: work on a sports field, at a research facility, a client's business or a fitness centre, sometimes outdoors; employers include universities, large sporting organisations, local authorities, the NHS; self-employment possible | list | text | NCS-SPORTSCI | 2026-12-12 |
| sportan:uk-bases | England: BASES accreditation available (high performance sport among its areas); Chartered Scientist status | rule | text | NCS-SPORTSCI | 2026-12-12 |
| sportan:all-def | Performance analysis: ``an objective way of recording performance so that key elements of that performance can be quantified''; components: tactical and technical evaluation, analysis of movement, statistical compilation; feedback to coaches and athletes; also used to assess competitors | definition | text | AIS-PA | 2026-12-12 |
| sportan:all-tools | Tools: computer software, video technology, wearable sensors and other smart technologies; daily work: collecting and storing data, training coaches and athletes in the tools, being on the ground with athletes, coaches and performance teams | list | text | AIS-PA | 2026-12-12 |
| sportan:all-ispas | International Society of Performance Analysis of Sport (ISPAS): international accreditation for analysts with relevant experience; levels 1 and 2 generic, then an applied and a scientific pathway | rule | text | AIS-PA | 2026-12-12 |
| sportan:au-jobs | Australia: performance analysis posts in the National Institute Network are ``quite small'' in number; professional football clubs (AFL, Super Rugby, A-League, NRL) generally employ at least one performance analyst; AIS standard: a bachelor's in exercise, movement or sports science, data science or analytics, or a related field | statement | text | AIS-PA | 2026-12-12 |
| sportan:uk-cmet | Cardiff Met MSc Professional Practice (Sport Performance Analysis): normally a 2:1 honours degree in a sport or mathematics related subject (or prior study of performance analysis); a work placement arranged or a supported internship; 1--2 years full time, 3--5 part time; placements count towards ISPAS accreditation | 2:1 | entry | CMET-SPA | 2026-12-12 |
| sportan:uk-cmet-emp | Cardiff Met: employers of its performance analysis graduates include national governing bodies, satellite and terrestrial TV companies, football and rugby clubs, the Welsh Institute of Sport and the English Institutes of Sport | list | text | CMET-SPA | 2026-12-12 |
| sportan:fr-rouen | Rouen, Master STAPS EOPS, parcours Analyse de Jeu et Big Data (120 ECTS, two years, opened September 2017): trains game analysts, data analysts (``Data Scientist en sport''), performance analysis consultants and developers; jobs mainly in professional team sports (football, handball, rugby, basketball, volleyball, ice hockey) and some individual sports (tennis, swimming); open to INSA Rouen fifth-year engineering students and science students | 120 | ECTS | ROUEN-EOPS | 2026-12-12 |
| sportan:us-su | Syracuse University, Sport Analytics B.S. (Falk College of Sport): first undergraduate programme of its kind in the US within a sport management programme; mathematics, statistics, research methods, sport economics, databases, R and Python; a two-semester senior thesis; internship requirements; data projects with the university's athletics department | rule | text | SU-SPAN | 2026-12-12 |
| sportan:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of data scientists (uscomp:ds) | 67240 | USD a year | US-ONET-WAGES | 2026-12-27 |
| sportan:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of data scientists (uscomp:ds) | 85660 | USD a year | US-ONET-WAGES | 2026-12-27 |
| sportan:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of data scientists (uscomp:ds) | 120230 | USD a year | US-ONET-WAGES | 2026-12-27 |
| sportan:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of data scientists (uscomp:ds) | 158880 | USD a year | US-ONET-WAGES | 2026-12-27 |
| sportan:uk-est-2-3 | Estimate (E): sportan:uk-g-0 (25000) $\times$ the step from the lowest tenth to the lowest quarter of the national wages in the United States (uscomp:ds 85660 / 67240 = 1.2739), rounded to three significant figures | 31800 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| sportan:uk-est-5 | Estimate (E): sportan:uk-g-0 (25000) $\times$ the step from the lowest tenth to the median of the national wages in the United States (uscomp:ds 120230 / 67240 = 1.7881), rounded to three significant figures | 44700 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| sportan:fr-est-0 | Estimate (E): danal:fr-g-0 (40000--45000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 40000--45000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:fr-est-2-3 | Estimate (E): danal:fr-g-2 (45000--55000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 45000--55000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:fr-est-5 | Estimate (E): danal:fr-g-5 (55000--70000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 55000--70000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:fr-est-10 | Estimate (E): danal:fr-g-10 (70000--80000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 70000--80000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:nl-est-0 | Estimate (E): danal:nl-nbg (3500--4000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3500--4000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:nl-est-2-3 | Estimate (E): danal:nl-nbg (4000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:nl-est-5 | Estimate (E): danal:nl-nbg (4000--5500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4000--5500 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:nl-est-10 | Estimate (E): danal:nl-nbg (5500--6000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5500--6000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:es-est-0 | Estimate (E): danal:es-g-1 (30000--45000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 30000--45000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:es-est-2-3 | Estimate (E): danal:es-g-1 (30000--45000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 30000--45000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:es-est-5 | Estimate (E): danal:es-g-4 (45000--65000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 45000--65000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:es-est-10 | Estimate (E): danal:es-g-8 (65000--85000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 65000--85000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:pt-est-0 | Estimate (E): danal:pt-est-0 (35400) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 35400 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:pt-est-2-3 | Estimate (E): danal:pt-est-2-3 (35400) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 35400 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:pt-est-5 | Estimate (E): danal:pt-est-5 (44000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 44000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:pt-est-10 | Estimate (E): danal:pt-est-10 (65500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 65500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:br-est-0 | Estimate (E): danal:br-est-0 (3000--4000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3000--4000 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| sportan:br-est-2-3 | Estimate (E): danal:br-est-2-3 (4000--6500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4000--6500 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| sportan:br-est-5 | Estimate (E): danal:br-est-5 (4000--6500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4000--6500 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| sportan:br-est-10 | Estimate (E): danal:br-est-10 (6500--8000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 6500--8000 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| sportan:in-est-2-3 | Estimate (E): danal:in-est-2-3 (577000--1270000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 577000--1270000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:in-est-5 | Estimate (E): danal:in-est-5 (1100000--2200000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 1100000--2200000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:in-est-10 | Estimate (E): danal:in-est-10 (3000000--4040000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3000000--4040000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:id-est-0 | Estimate (E): danal:id-est-0 (5770000--9230000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5770000--9230000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:id-est-2-3 | Estimate (E): danal:id-est-2-3 (5770000--9230000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5770000--9230000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:id-est-5 | Estimate (E): danal:id-est-5 (11000000--19800000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 11000000--19800000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:id-est-10 | Estimate (E): danal:id-est-10 (20800000--40400000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 20800000--40400000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:sa-est-0 | Estimate (E): danal:sa-est-0 (13800--20800) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 13800--20800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:sa-est-2-3 | Estimate (E): danal:sa-est-2-3 (13800--20800) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 13800--20800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:sa-est-5 | Estimate (E): danal:sa-est-5 (19800--30800) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 19800--30800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| sportan:in-est-0 | Estimate (E): danal:in-est-0 (452000--995000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 452000--995000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| sportan:sa-est-10 | Estimate (E): danal:sa-est-10 (26300--40800) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 26300--40800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
