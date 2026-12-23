# Ledger --- data architect (prefix `darch`), Book 7, written 2026-12-12

Ids of other ledgers (deng:, bidev:, dev:, act:, quant:, fx:, ppp:) are cited directly in the profile; the data
engineer's ledger holds the O*NET and BLS rows of database architects, the US group that counts data architects.

## Sources

| key | source | URL |
|---|---|---|
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, data (bands 1--3, 4--7, 8+ years in the position); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| MP-FR-TECH | Michael Page France, Étude de rémunérations 2026, Technologies grids (fixed gross, Paris region) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| SAL-DARCH | Salary.com, Data Architect, salary listing, United States (``December 01, 2026''; averages by years of experience, related jobs) | https://www.salary.com/research/salary/listing/data-architect-salary |
| IN-MP-2025 | Michael Page India, Salary Guide 2025, Technology, Digital and Analytics (base salary, INR lakh a year) | https://www.michaelpage.co.in/salary-guide |
| ONET-DBARCH | O*NET OnLine, 15-1243.00 Database Architects, summary report (updated 6 October 2026) | https://www.onetonline.org/link/summary/15-1243.00 |
| GDD-DARCH | Government Digital and Data Profession Capability Framework (UK), Data architect role (published 7 January 2020, updated 29 May 2026) | https://understand-digital-data-roles-skills.service.gov.uk/role/data-architect |
| DENG-FR-FT-RANGE | France Travail, Les métiers de l'IA et de la Data en 2026 | https://www.francetravail.fr/actualites/le-dossier/les-metiers-de-demain/les-metiers-de-la-data.html |
| DAMA-CDMP | DAMA International, Certified Data Management Professional (CDMP), exams page | https://cdmp.info/exams/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| darch:es-g-1 | Data architect, Spain, 1--3 years in the position, 2026 (bonus 10 \%) | 55000--70000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:es-g-4 | Same, 4--7 years | 70000--90000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:es-g-8 | Same, 8 years or more | 90000--110000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:es-g-other | Spain, same guide, 1--3 / 4--7 / 8+ years (thousand EUR): cloud architect 55--70 / 70--90 / 90--120; systems architect 45--55 / 55--70 / 70--95; data analyst 30--45 / 45--65 / 65--85 | 45000--120000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:fr-g-0 | Architecte data, Paris region, fixed gross, 0--2 years (2026) | 70000--80000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| darch:fr-g-2 | Same, 2--5 years | 80000--90000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| darch:fr-g-5 | Same, 5--10 years | 90000--120000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| darch:fr-g-10 | Same, 10--15 years and more: over 120,000 (floor only) | 120000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| darch:uk-g-3 | Data Architect, London, permanent, 0--3 years (2026) | 75000--85000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| darch:uk-g-5 | Same, 3--5 years | 85000--100000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| darch:uk-g-10 | Same, 5+ years | 100000--140000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| darch:us-g-0 | Average salary, data architects, US, less than 1 year | 80399 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:us-g-1 | Same, 1--2 years | 109169 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:us-g-2 | Same, 2--4 years | 126346 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:us-g-5 | Same, 5--8 years | 140213 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:us-g-10 | Same, more than 8 years | 161397 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:us-g-all | Average salary, data architects, US, December 2026 (25th--75th percentile 118,382--136,224); related: data architect I 81,146, II 110,183, III 127,519, IV 141,515, V 162,896; data science architect 167,761; data architect consultant 162,900 | 127022 | USD a year | SAL-DARCH | 2026-12-12 |
| darch:in-g-5 | Big data, data engineering and data architecture, India, early-stage start-ups, product, internet and fintech firms, 3--6 years, base (2025) | 3000000--4500000 | INR a year | IN-MP-2025 | 2026-12-12 |
| darch:in-g-10 | Same, 6--10 years (10--15 years 70--90 lakh; 15+ 90--150 lakh) | 4500000--6500000 | INR a year | IN-MP-2025 | 2026-12-12 |
| darch:us-tasks | Database architects, tasks: develop and document database architectures; work with system and software architects and analysts on business requirements; develop architecture strategies at the modelling, design and implementation stages; design databases for scalability, security, performance and reliability; develop data models, metadata tables and views; design data transfer mechanisms, partitions and indexes; integrate products; create and enforce development standards; document schemas in accepted notations | 10 | tasks | ONET-DBARCH | 2026-12-12 |
| darch:uk-gdd | UK government data architect: shapes how the organisation uses data through data design, so that data are managed properly and meet its needs; levels and usual grades: data architect (SEO or G7), senior data architect (G7 or G6), chief data architect (G6); 11 skills, including data governance, data modelling, data standards, metadata management, strategic thinking, turning business problems into data design, communicating between the technical and the non-technical | 3 | levels | GDD-DARCH | 2026-12-12 |
| darch:fr-ft-year | France, data architect: about 5,000 EUR gross a month (deng:fr-ft-range), times 12 months | 60000 | EUR a year | DENG-FR-FT-RANGE | 2026-12-12 |
| darch:all-cdmp | Certified Data Management Professional (DAMA International): every level requires the Data Management Fundamentals exam; Practitioner and Master add two specialist exams; 90 minutes (110 in the version for non-native English speakers); USD 311 an exam | 311 | USD an exam | DAMA-CDMP | 2026-12-12 |
| darch:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 6440--8850 | EUR a month | ES-MP-2026 | 2026-12-12 |
| darch:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 7020--9620 | EUR a month | ES-MP-2026 | 2026-12-12 |
| darch:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (darch:es-g-4 mid 80 / dev:es-g-5 mid 50 (4--7 years) = 1.6000), rounded to three significant figures | 7280--9920 | EUR a month | ES-MP-2026 | 2026-12-12 |
| darch:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (darch:es-g-8 mid 100 / dev:es-g-10 mid 65 (8 years or more) = 1.5385), rounded to three significant figures | 8620--9850 | EUR a month | ES-MP-2026 | 2026-12-12 |
| darch:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 59100--59100 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 59100--59100 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (darch:es-g-4 mid 80 / dev:es-g-5 mid 50 (4--7 years) = 1.6000), rounded to three significant figures | 64100--64100 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (darch:es-g-8 mid 100 / dev:es-g-10 mid 65 (8 years or more) = 1.5385), rounded to three significant figures | 87300--87300 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 8460--8460 | BRL a month | ES-MP-2026 | 2026-12-12 |
| darch:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 13500--13500 | BRL a month | ES-MP-2026 | 2026-12-12 |
| darch:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (darch:es-g-4 mid 80 / dev:es-g-5 mid 50 (4--7 years) = 1.6000), rounded to three significant figures | 15200--15200 | BRL a month | ES-MP-2026 | 2026-12-12 |
| darch:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (darch:es-g-8 mid 100 / dev:es-g-10 mid 65 (8 years or more) = 1.5385), rounded to three significant figures | 18500--18500 | BRL a month | ES-MP-2026 | 2026-12-12 |
| darch:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 9620000--15400000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| darch:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 9620000--15400000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| darch:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (darch:es-g-4 mid 80 / dev:es-g-5 mid 50 (4--7 years) = 1.6000), rounded to three significant figures | 16000000--28800000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| darch:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (darch:es-g-8 mid 100 / dev:es-g-10 mid 65 (8 years or more) = 1.5385), rounded to three significant figures | 27700000--53800000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| darch:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 23100--34600 | SAR a month | ES-MP-2026 | 2026-12-12 |
| darch:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 23100--34600 | SAR a month | ES-MP-2026 | 2026-12-12 |
| darch:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (darch:es-g-4 mid 80 / dev:es-g-5 mid 50 (4--7 years) = 1.6000), rounded to three significant figures | 28800--44800 | SAR a month | ES-MP-2026 | 2026-12-12 |
| darch:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month) $\times$ (darch:es-g-8 mid 100 / dev:es-g-10 mid 65 (8 years or more) = 1.5385), rounded to three significant figures | 36800--57200 | SAR a month | ES-MP-2026 | 2026-12-12 |
| darch:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000 a year) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 38500--57700 | EUR a year | ES-MP-2026 | 2026-12-12 |
| darch:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 731000--1610000 | INR a year | ES-MP-2026 | 2026-12-12 |
| darch:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (darch:es-g-1 mid 62.5 / dev:es-g-2 mid 32.5 (1--3 years in the position) = 1.9231), rounded to three significant figures | 962000--2120000 | INR a year | ES-MP-2026 | 2026-12-12 |
| darch:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (deng:fr-arch mid 105 / act:fr-g-dev mid 67.5 (5--10 years; the guide gives only a floor, over 120,000, after 10) = 1.5556), rounded to three significant figures | 118000--147000 | EUR a year | MP-FR-TECH | 2026-12-12 |
