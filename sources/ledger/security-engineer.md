# Ledger --- security engineer (prefix `seceng`), Book 7, written 2026-12-12

Ids of other ledgers (cyber:, pentest:, mle:, dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the
estimates build on the software developer's pay table (data/pay/software-developer.csv) or on the career's own
published points. The Indian cells reuse the cybersecurity analyst's rows cyber:in-g-2/5/10 (the same guide's
cybersecurity engineer row).

## Sources

| key | source | URL |
|---|---|---|
| SAL-SECENG | Salary.com, Information Security Engineer I, United States (``as of December 01, 2026''; average, percentiles, averages by years of experience) | https://www.salary.com/research/salary/listing/information-security-engineer-i-salary |
| MP-FR-TECH | Michael Page (PageGroup France), Étude de rémunérations 2026, Technology grids (fixed gross annual salary, Paris region, by years of experience in the post: 0--2, 2--5, 5--10, 10--15 and more), pp.\ 77--78 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Cybersecurity \& Data Protection (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| SA-NEXTWO | Nextwo (tech staffing firm), Tech Talent Salary Benchmarks: Saudi Arabia vs. Jordan vs. Egypt in 2025, 1 July 2025 (monthly compensation, SAR) | https://nextwo.com/blog/tech-talent-salary-benchmarks-saudi-arabia-mena-2025 |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| SE-ST1021 | Skills England, Occupational standard: Cyber security technologist, option Cyber Security Engineer (level 4, ST1021; updated 28 September 2026) | https://skillsengland.education.gov.uk/occupations/OCC1021C |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| seceng:us-g-0 | Average salary, information security engineers, US, less than 1 year | 78045 | USD a year | SAL-SECENG | 2026-12-12 |
| seceng:us-g-1 | Same, 1--2 years | 91743 | USD a year | SAL-SECENG | 2026-12-12 |
| seceng:us-g-2 | Same, 2--4 years | 119579 | USD a year | SAL-SECENG | 2026-12-12 |
| seceng:us-g-5 | Same, 5--8 years | 139755 | USD a year | SAL-SECENG | 2026-12-12 |
| seceng:us-g-10 | Same, more than 8 years | 161890 | USD a year | SAL-SECENG | 2026-12-12 |
| seceng:fr-g-0 | Ingénieur cybersécurité/GRC, Paris region, fixed gross, 0--2 years (2026) | 45000--50000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:fr-g-2 | Same, 2--5 years | 55000--70000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:fr-g-5 | Same, 5--10 years | 70000--80000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:fr-g-10 | Same, 10--15 years and more: more than 80,000 (open band); security architect in the same grid 70--80 / 80--90 / 90--110 / more than 110 thousand | 80000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:es-g-1 | Security engineer, Spain, 1--3 years in the post (2026); network security engineer 45,000--55,000; DevSecOps 40,000--60,000 | 35000--45000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| seceng:es-g-4 | Same, 4--7 years; network security engineer 55,000--70,000; DevSecOps 60,000--80,000 | 45000--60000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| seceng:es-g-8 | Same, 8 years and more; network security engineer 70,000--85,000; CISO 100,000--150,000 | 60000--70000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| seceng:sa-g-5 | Security engineer (mid-level, 3--5 years), Saudi Arabia, monthly compensation, 2025; senior security architect 40,000--60,000 | 22000--35000 | SAR a month | SA-NEXTWO | 2026-12-12 |
| seceng:uk-g-3 | Cyber Security Engineer, London, permanent, 0--3 years (2026) | 60000--70000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| seceng:uk-g-5 | Same, 3--5 years | 70000--80000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| seceng:uk-g-10 | Same, 5 years and more | 80000--95000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| seceng:uk-st | Cyber security technologist, Cyber Security Engineer option: level 4 apprenticeship standard (ST1021); the most technology-focused of three options; designing, building and testing secure networks or security products and systems; typical titles include cyber security engineer, consultant, architect, analyst, specialist, IT security technician, embedded engineer | 4 | apprenticeship level | SE-ST1021 | 2026-12-12 |
| seceng:uk-st-duties | ST1021 duties (selection): identify vulnerabilities; identify threats to inform risk assessments and security design; research attack techniques and recommend defences; support risk assessments, audits and incident management; develop security designs with justification; configure and deploy computer, network and security technology; write code or scripts; write reports and give presentations; take part in cyber war games; design, build and test networks from a design requirement; develop a security case that complies with laws and regulations; implement security controls | 22 | duties listed | SE-ST1021 | 2026-12-12 |
| seceng:uk-st-know | ST1021 knowledge (17 items) includes network principles, operating systems' security features, attack techniques and human factors, incident response and evidence handling, laws and standards, security architectures, cryptography and key management, risk assessment and audit, programming or scripting | 17 | knowledge items | SE-ST1021 | 2026-12-12 |
| seceng:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 3460--4750 | EUR a month | MP-FR-TECH | 2026-12-12 |
| seceng:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 4260--5840 | EUR a month | MP-FR-TECH | 2026-12-12 |
| seceng:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures | 5060--6890 | EUR a month | MP-FR-TECH | 2026-12-12 |
| seceng:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 6220--7110 | EUR a month | MP-FR-TECH | 2026-12-12 |
| seceng:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 31700--31700 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 35900--35900 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures | 44500--44500 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 63100--63100 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 4540--4540 | BRL a month | MP-FR-TECH | 2026-12-12 |
| seceng:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 8180--8180 | BRL a month | MP-FR-TECH | 2026-12-12 |
| seceng:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures | 10600--10600 | BRL a month | MP-FR-TECH | 2026-12-12 |
| seceng:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 13300--13300 | BRL a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 5160000--8260000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 5840000--9350000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures | 11100000--20000000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 20000000--38900000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year, kind E) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 84000--105000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:es-est-0 | Estimate (E): seceng:es-g-1 (35000--45000 a year) $\times$ US growth of the career (seceng:us-g-0 mid 78045 / seceng:us-g-2 mid 119579 = 0.6527), rounded to three significant figures | 22800--29400 | EUR a year | SAL-SECENG | 2026-12-12 |
| seceng:uk-est-0 | Estimate (E): seceng:uk-g-3 (60000--70000 a year) $\times$ US growth of the career (seceng:us-g-0 mid 78045 / seceng:us-g-2 mid 119579 = 0.6527), rounded to three significant figures | 39200--45700 | GBP a year | SAL-SECENG | 2026-12-12 |
| seceng:in-est-0 | Estimate (E): cyber:in-g-2 (500000--1000000 a year) $\times$ US growth of the career (seceng:us-g-0 mid 78045 / seceng:us-g-2 mid 119579 = 0.6527), rounded to three significant figures | 326000--653000 | INR a year | SAL-SECENG | 2026-12-12 |
| seceng:sa-est-0 | Estimate (E): seceng:sa-g-5 (22000--35000 a month) $\times$ US growth of the career (seceng:us-g-0 mid 78045 / seceng:us-g-5 mid 139755 = 0.5584), rounded to three significant figures | 12300--19500 | SAR a month | SAL-SECENG | 2026-12-12 |
| seceng:sa-est-2-3 | Estimate (E): seceng:sa-g-5 (22000--35000 a month) $\times$ US growth of the career (seceng:us-g-2 mid 119579 / seceng:us-g-5 mid 139755 = 0.8556), rounded to three significant figures | 18800--29900 | SAR a month | SAL-SECENG | 2026-12-12 |
| seceng:sa-est-10 | Estimate (E): seceng:sa-g-5 (22000--35000 a month) $\times$ US growth of the career (seceng:us-g-10 mid 161890 / seceng:us-g-5 mid 139755 = 1.1584), rounded to three significant figures | 25500--40500 | SAR a month | SAL-SECENG | 2026-12-12 |
