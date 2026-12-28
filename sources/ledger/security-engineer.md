# Ledger --- security engineer (prefix `seceng`), Book 7, written 2026-12-12

Ids of other ledgers (cyber:, pentest:, mle:, dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the
estimates build on the software developer's pay table (data/pay/software-developer.csv) or on the career's own
published points. The Indian cells reuse the cybersecurity analyst's rows cyber:in-g-2/5/10 (the same guide's
cybersecurity engineer row).

## Sources

| key | source | URL |
|---|---|---|
| MP-FR-TECH | Michael Page (PageGroup France), Étude de rémunérations 2026, Technology grids (fixed gross annual salary, Paris region, by years of experience in the post: 0--2, 2--5, 5--10, 10--15 and more), pp.\ 77--78 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Cybersecurity \& Data Protection (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| SA-NEXTWO | Nextwo (tech staffing firm), Tech Talent Salary Benchmarks: Saudi Arabia vs. Jordan vs. Egypt in 2025, 1 July 2025 (monthly compensation, SAR) | https://nextwo.com/blog/tech-talent-salary-benchmarks-saudi-arabia-mena-2025 |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| SE-ST1021 | Skills England, Occupational standard: Cyber security technologist, option Cyber Security Engineer (level 4, ST1021; updated 28 September 2026) | https://skillsengland.education.gov.uk/occupations/OCC1021C |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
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
| seceng:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 5160000--8260000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 5840000--9350000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures | 11100000--20000000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 20000000--38900000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| seceng:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year, kind E) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 84000--105000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| seceng:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of computer occupations, all other (uscomp:oth) | 55940 | USD a year | US-ONET-WAGES | 2026-12-27 |
| seceng:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of computer occupations, all other (uscomp:oth) | 79370 | USD a year | US-ONET-WAGES | 2026-12-27 |
| seceng:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of computer occupations, all other (uscomp:oth) | 116580 | USD a year | US-ONET-WAGES | 2026-12-27 |
| seceng:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of computer occupations, all other (uscomp:oth) | 157500 | USD a year | US-ONET-WAGES | 2026-12-27 |
| seceng:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) $\times$ (seceng:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 3620--5830 | BRL a month | MP-FR-TECH | 2026-12-27 |
| seceng:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) $\times$ (seceng:fr-g-2 mid 62.5 / mle:fr-g-dev mid 53.5 = 1.1682), rounded to three significant figures | 6600--16500 | BRL a month | MP-FR-TECH | 2026-12-27 |
| seceng:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 = 1.1111), rounded to three significant figures; under the 2--3-year figure, which is printed for both points (seceng:br-est-2-3) | 6600--16500 | BRL a month | MP-FR-TECH | 2026-12-27 |
| seceng:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) $\times$ (seceng:fr-g-5 mid 75 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.1111), rounded to three significant figures | 15700--21600 | BRL a month | MP-FR-TECH | 2026-12-27 |
| seceng:es-est-0 | Estimate (E): seceng:es-g-1 (35000--45000) $\times$ the step from the lowest quarter to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 79370 = 0.7048), rounded to three significant figures | 24700--31700 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| seceng:uk-est-0 | Estimate (E): seceng:uk-g-3 (60000--70000) $\times$ the step from the lowest quarter to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 79370 = 0.7048), rounded to three significant figures | 42300--49300 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| seceng:in-est-0 | Estimate (E): cyber:in-g-2 (500000--1000000) $\times$ the step from the lowest quarter to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 79370 = 0.7048), rounded to three significant figures | 352000--705000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| seceng:sa-est-0 | Estimate (E): seceng:sa-g-5 (22000--35000) $\times$ the step from the median to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 116580 = 0.4798), rounded to three significant figures | 10600--16800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| seceng:sa-est-2-3 | Estimate (E): seceng:sa-g-5 (22000--35000) $\times$ the step from the median to the lowest quarter of the national wages in the United States (uscomp:oth 79370 / 116580 = 0.6808), rounded to three significant figures | 15000--23800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| seceng:sa-est-10 | Estimate (E): seceng:sa-g-5 (22000--35000) $\times$ the step from the median to the highest quarter of the national wages in the United States (uscomp:oth 157500 / 116580 = 1.3510), rounded to three significant figures | 29700--47300 | SAR a month | US-ONET-WAGES | 2026-12-27 |
