# Ledger --- penetration tester (prefix `pentest`), Book 7, written 2026-12-12

Ids of other ledgers (cyber:, mle:, dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the estimates
build on the software developer's pay table (data/pay/software-developer.csv) or on the career's own published points.

## Sources

| key | source | URL |
|---|---|---|
| MP-FR-TECH | Michael Page (PageGroup France), Étude de rémunérations 2026, Technology grids (fixed gross annual salary, Paris region, by years of experience in the post: 0--2, 2--5, 5--10, 10--15 and more), pp.\ 77--78 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Cybersecurity \& Data Protection (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| SA-NEXTWO | Nextwo (tech staffing firm), Tech Talent Salary Benchmarks: Saudi Arabia vs. Jordan vs. Egypt in 2025, 1 July 2025 (monthly compensation, SAR) | https://nextwo.com/blog/tech-talent-salary-benchmarks-saudi-arabia-mena-2025 |
| PROSP-PENTEST | Prospects (Graduate Futures Institute), job profile Penetration tester (May 2026) | https://www.prospects.ac.uk/job-profiles/penetration-tester |
| NCSC-CHECK | National Cyber Security Centre (UK), CHECK penetration testing | https://www.ncsc.gov.uk/information/check-penetration-testing |
| UK-CMA-S1 | Computer Misuse Act 1990, section 1, legislation.gov.uk (version from 7 February 2023) | https://www.legislation.gov.uk/ukpga/1990/18/section/1 |
| MW-UK-NMW | GOV.UK, ``National Minimum Wage and National Living Wage rates'' | https://www.gov.uk/national-minimum-wage-rates |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |
| NCSC-PENTEST | UK National Cyber Security Centre, guidance ``Penetration testing'' | https://www.ncsc.gov.uk/guidance/penetration-testing |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| pentest:fr-g-0 | Pentester, Paris region, fixed gross, 0--2 years (2026) | 45000--50000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:fr-g-2 | Same, 2--5 years | 50000--65000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:fr-g-5 | Same, 5--10 years | 65000--80000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:fr-g-10 | Same, 10--15 years and more: more than 80,000 (open band) | 80000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:es-g-1 | Pentester, Spain, 1--3 years in the post (2026); ethical hacker in the same table 25,000--35,000 | 30000--40000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| pentest:es-g-4 | Same, 4--7 years; ethical hacker 35,000--55,000 | 40000--55000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| pentest:es-g-8 | Same, 8 years and more; ethical hacker 55,000--70,000 | 55000--70000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| pentest:sa-g-5 | Pentester (mid-level, 3--5 years), Saudi Arabia, monthly compensation, 2025 | 25000--38000 | SAR a month | SA-NEXTWO | 2026-12-12 |
| pentest:uk-pay | Penetration testers, UK: starting 24,000--41,000; experienced about 54,000--56,000 on average; senior or team leader about 86,000 on average; freelance 500--1,500 a day | 24000--41000 | GBP a year | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-est-0 | Estimate, United Kingdom, 0 years: starting pay (pentest:uk-pay, 24,000--41,000), the lower end raised to a full-time year at the legal minimum of 2026 (indpay:uk-floor) | 24780--41000 | GBP a year | PROSP-PENTEST; MW-UK-NMW | 2026-12-27 |
| pentest:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: a quarter of the way from the entry range to the experienced average (pentest:uk-pay, 54,000--56,000): 32,085 and 44,750, rounded | 32100--44800 | GBP a year | PROSP-PENTEST | 2026-12-27 |
| pentest:uk-est-5 | Estimate, United Kingdom, 5 years: half of the way: 39,390 and 48,500, rounded | 39400--48500 | GBP a year | PROSP-PENTEST | 2026-12-27 |
| pentest:uk-est-10 | Estimate, United Kingdom, 10 years: the average of experienced testers (pentest:uk-pay), taken as 10 years | 54000--56000 | GBP a year | PROSP-PENTEST | 2026-12-27 |
| pentest:uk-hours | Typical hours 37 to 40 a week; flexible schedules common and work may fall outside 9am to 5pm; part-time, hybrid, short-term and freelance work possible; travel to clients likely, overseas work possible; security clearance checks may be required | 37--40 | hours a week | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-tasks | Duties: plan and carry out remote tests of networks, systems, web and mobile applications; agree test requirements with clients; simulate security breaches; develop testing methods, scripts and tools; find gaps caused by human error such as weak password policies; write reports with findings, risk levels and recommendations; present them to management; train users | 9 | duties listed | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-routes | Degrees: computer science, computing and information systems, computer systems engineering, cyber security, forensic computing, network management; other degrees possible with a strong grounding in computer systems; apprenticeships: Cyber Security Technical Professional (integrated degree, level 6) and the Government Security Cyber Degree Apprenticeship (level 6); first posts in systems administration, IT development or IT support | 6 | apprenticeship level | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-cert | Certifications named: CREST Registered Penetration Tester (CRT), EC-Council Certified Ethical Hacker, OffSec Certified Professional (OSCP); CHECK team member or team leader needs a CREST or Cyber Scheme exam accredited by the NCSC | 3 | certifications named | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-emp | Employers: banks and financial services, cloud services, hospitals and healthcare, local and national government, media tech, retail, utilities and energy, security consultancies, small and medium-sized businesses; in-house at large firms or with consultancies | list | employer types | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-prog | Career path: penetration tester after qualifications and experience; team leader after around 3 to 5 years; specialist practitioner, then project leader or management after a further 2 to 3 years; consultancy or self-employment after further experience | 3--5 | years to team leader | PROSP-PENTEST | 2026-12-12 |
| pentest:uk-check | CHECK: the NCSC scheme under which NCSC-assured companies conduct authorised penetration tests of the systems of central government, public sector bodies and critical national infrastructure | rule | scheme | NCSC-CHECK | 2026-12-12 |
| pentest:uk-cma | Computer Misuse Act 1990, s.\ 1: causing a computer to perform a function with intent to secure access to a program or data, the access being unauthorised and known to be so, is an offence; on indictment (England and Wales) up to two years' imprisonment, a fine, or both | 2 | years' imprisonment, maximum | UK-CMA-S1 | 2026-12-12 |
| pentest:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (pentest:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 3460--4750 | EUR a month | MP-FR-TECH | 2026-12-12 |
| pentest:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (pentest:fr-g-2 mid 57.5 / mle:fr-g-dev mid 53.5 = 1.0748), rounded to three significant figures | 3920--5370 | EUR a month | MP-FR-TECH | 2026-12-12 |
| pentest:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 = 1.0741), rounded to three significant figures | 4890--6660 | EUR a month | MP-FR-TECH | 2026-12-12 |
| pentest:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 6010--6870 | EUR a month | MP-FR-TECH | 2026-12-12 |
| pentest:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (pentest:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 31700--31700 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (pentest:fr-g-2 mid 57.5 / mle:fr-g-dev mid 53.5 = 1.0748), rounded to three significant figures | 33000--33000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 = 1.0741), rounded to three significant figures | 43000--43000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 61000--61000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (pentest:fr-g-2 mid 57.5 / mle:fr-g-dev mid 53.5 = 1.0748), rounded to three significant figures | 537000--1180000 | INR a year | MP-FR-TECH | 2026-12-12 |
| pentest:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 = 1.0741), rounded to three significant figures | 1070000--2150000 | INR a year | MP-FR-TECH | 2026-12-12 |
| pentest:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 2790000--3760000 | INR a year | MP-FR-TECH | 2026-12-12 |
| pentest:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (pentest:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 5160000--8260000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| pentest:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (pentest:fr-g-2 mid 57.5 / mle:fr-g-dev mid 53.5 = 1.0748), rounded to three significant figures | 5370000--8600000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| pentest:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 = 1.0741), rounded to three significant figures | 10700000--19300000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| pentest:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 19300000--37600000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| pentest:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year, kind E) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 81200--102000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| pentest:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of computer occupations, all other (uscomp:oth) | 55940 | USD a year | US-ONET-WAGES | 2026-12-27 |
| pentest:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of computer occupations, all other (uscomp:oth) | 79370 | USD a year | US-ONET-WAGES | 2026-12-27 |
| pentest:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of computer occupations, all other (uscomp:oth) | 116580 | USD a year | US-ONET-WAGES | 2026-12-27 |
| pentest:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of computer occupations, all other (uscomp:oth) | 157500 | USD a year | US-ONET-WAGES | 2026-12-27 |
| pentest:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) $\times$ (pentest:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 3620--5830 | BRL a month | MP-FR-TECH | 2026-12-27 |
| pentest:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) $\times$ (pentest:fr-g-2 mid 57.5 / mle:fr-g-dev mid 53.5 = 1.0748), rounded to three significant figures | 6070--15200 | BRL a month | MP-FR-TECH | 2026-12-27 |
| pentest:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 = 1.0741), rounded to three significant figures | 6070--15200 | BRL a month | MP-FR-TECH | 2026-12-27 |
| pentest:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) $\times$ (pentest:fr-g-5 mid 72.5 / mle:fr-g-dev mid 67.5 [5--10-year ratio, the 10--15+ band being open] = 1.0741), rounded to three significant figures | 15200--20900 | BRL a month | MP-FR-TECH | 2026-12-27 |
| pentest:es-est-0 | Estimate (E): pentest:es-g-1 (30000--40000) $\times$ the step from the lowest quarter to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 79370 = 0.7048), rounded to three significant figures | 21100--28200 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| pentest:sa-est-0 | Estimate (E): pentest:sa-g-5 (25000--38000) $\times$ the step from the median to the lowest tenth of the national wages in the United States (uscomp:oth 55940 / 116580 = 0.4798), rounded to three significant figures | 12000--18200 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| pentest:sa-est-2-3 | Estimate (E): pentest:sa-g-5 (25000--38000) $\times$ the step from the median to the lowest quarter of the national wages in the United States (uscomp:oth 79370 / 116580 = 0.6808), rounded to three significant figures | 17000--25900 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| pentest:sa-est-10 | Estimate (E): pentest:sa-g-5 (25000--38000) $\times$ the step from the median to the highest quarter of the national wages in the United States (uscomp:oth 157500 / 116580 = 1.3510), rounded to three significant figures | 33800--51300 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| pentest:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) $\times$ (pentest:fr-g-0 mid 47.5 / mle:fr-g-dev mid 46 = 1.0326), rounded to three significant figures | 405000--890000 | INR a year | MP-FR-TECH | 2026-12-27 |
| pentest:uk-ncsc | Test basis: transparent or open-box testing, full information about the target is shared with the testers; opaque or closed-box testing, no information is shared with the testers about the internals of the target | 2 | kinds | NCSC-PENTEST | 2026-12-27 |
