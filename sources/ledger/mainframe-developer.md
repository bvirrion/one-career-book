# Ledger --- mainframe developer (prefix `mainframe`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| SAL-MF | Salary.com, Mainframe Programmer, salary benchmark, United States (``as of December 01, 2026''; median, percentiles, required experience, and averages by years of experience) | https://www.salary.com/research/salary/benchmark/mainframe-programmer-salary |
| BLS-OOH-PROG | US Bureau of Labor Statistics, Occupational Outlook Handbook, Computer Programmers | https://www.bls.gov/ooh/computer-and-information-technology/computer-programmers.htm |
| GAO-25-107795 | US Government Accountability Office, Information Technology: Agencies Need to Plan for Modernizing Critical Decades-Old Legacy Systems, GAO-25-107795 (published 17 July 2025) | https://www.gao.gov/products/GAO-25-107795 |
| OMP-COBOL | Open Mainframe Project, COBOL Programming Course (repository README) | https://raw.githubusercontent.com/openmainframeproject/cobol-programming-course/master/README.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| mainframe:us-g-0 | Average salary, mainframe programmers, US, less than 1 year (entry level) | 80054 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-g-1 | Same, 1--2 years | 80293 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-g-2 | Same, 2--4 years | 83176 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-g-5 | Same, 5--8 years | 85954 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-g-10 | Same, over 8 years | 86153 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-bm | Median base salary, Mainframe Programmer benchmark job (``typically requires 2--4 years of related experience''), US, December 2026 (25th--75th percentile 74,683--89,328; related title Senior Mainframe Programmer 102,890) | 82680 | USD a year | SAL-MF | 2026-12-12 |
| mainframe:us-prog-pay | Median annual pay, computer programmers, US, May 2025 (lowest 10 % under 57,710; highest 10 % over 160,460) | 100390 | USD a year | BLS-OOH-PROG | 2026-12-12 |
| mainframe:us-prog-jobs | Computer programmers, US: jobs 2025 110,800; projected change 2025--2035 minus 7 % (8,100 fewer jobs); about 4,400 openings a year, all from replacement needs; companies expected to automate repetitive programming tasks | 7 | % decline (2025--2035) | BLS-OOH-PROG | 2026-12-12 |
| mainframe:us-prog-employers | Computer programmers, US, largest employers: computer systems design 24 %; self-employed 15 %; educational services 10 %; publishing, broadcasting and content providers 8 %; state and local government 7 % | 24; 15 | % | BLS-OOH-PROG | 2026-12-12 |
| mainframe:us-prog-route | Computer programmers, US: typically a bachelor's degree in computer science or a related field such as mathematics; most work full time; certification in languages or vendor products optional, required by some companies; offices may be in their homes | 4 | years (bachelor's) | BLS-OOH-PROG | 2026-12-12 |
| mainframe:us-gao | US federal legacy systems most in need of modernization (2025): 11 systems at 10 agencies; 8 use outdated languages (COBOL and assembly language named), with ``a dwindling number of people available with the skills needed to support them''; 4 have unsupported hardware or software; 7 have known cybersecurity vulnerabilities; ages 23 to 60 years | 11; 8; 60 | systems; systems; years (oldest) | GAO-25-107795 | 2026-12-12 |
| mainframe:all-omp | Open Mainframe Project COBOL Programming Course: open training materials and labs for COBOL on z/OS, four books (Getting Started, Learning COBOL, Advanced Topics, Testing), with an interactive lab environment and video versions | 4 | books | OMP-COBOL | 2026-12-12 |
| mainframe:fr-est-0 | Estimate (E): dev:fr-g-0 (35000--45000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 26900--34600 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:fr-est-2-3 | Estimate (E): dev:fr-g-2 (45000--55000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 34600--42300 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:fr-est-5 | Estimate (E): dev:fr-g-5 (60000--75000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 46200--57700 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 58200--72700 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 2580--3540 | EUR a month | SAL-MF | 2026-12-12 |
| mainframe:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 2810--3850 | EUR a month | SAL-MF | 2026-12-12 |
| mainframe:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 3500--4770 | EUR a month | SAL-MF | 2026-12-12 |
| mainframe:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 4310--4920 | EUR a month | SAL-MF | 2026-12-12 |
| mainframe:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 15400--23100 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:es-est-2-3 | Estimate (E): dev:es-g-2 (25000--40000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 19200--30800 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:es-est-5 | Estimate (E): dev:es-g-5 (40000--60000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 30800--46200 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:es-est-10 | Estimate (E): dev:es-g-10 (60000--70000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 46200--53800 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 23600--23600 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 23600--23600 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 30800--30800 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 43700--43700 | EUR a year | SAL-MF | 2026-12-12 |
| mainframe:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 3380--3380 | BRL a month | SAL-MF | 2026-12-12 |
| mainframe:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 5380--5380 | BRL a month | SAL-MF | 2026-12-12 |
| mainframe:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 7310--7310 | BRL a month | SAL-MF | 2026-12-12 |
| mainframe:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 9230--9230 | BRL a month | SAL-MF | 2026-12-12 |
| mainframe:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 292000--643000 | INR a year | SAL-MF | 2026-12-12 |
| mainframe:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 385000--846000 | INR a year | SAL-MF | 2026-12-12 |
| mainframe:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 769000--1540000 | INR a year | SAL-MF | 2026-12-12 |
| mainframe:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 2000000--2690000 | INR a year | SAL-MF | 2026-12-12 |
| mainframe:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 3850000--6150000 | IDR a month | SAL-MF | 2026-12-12 |
| mainframe:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 3850000--6150000 | IDR a month | SAL-MF | 2026-12-12 |
| mainframe:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 7690000--13800000 | IDR a month | SAL-MF | 2026-12-12 |
| mainframe:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 13800000--26900000 | IDR a month | SAL-MF | 2026-12-12 |
| mainframe:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 9230--13800 | SAR a month | SAL-MF | 2026-12-12 |
| mainframe:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 9230--13800 | SAR a month | SAL-MF | 2026-12-12 |
| mainframe:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 13800--21500 | SAR a month | SAL-MF | 2026-12-12 |
| mainframe:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 18400--28600 | SAR a month | SAL-MF | 2026-12-12 |
| mainframe:uk-est-0 | Estimate (E): dev:uk-g-0 (30000--31000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 23100--23800 | GBP a year | SAL-MF | 2026-12-12 |
| mainframe:uk-est-2-3 | Estimate (E): dev:uk-g-3 (45000--80000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 34600--61500 | GBP a year | SAL-MF | 2026-12-12 |
| mainframe:uk-est-5 | Estimate (E): dev:uk-g-5 (80000--100000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 61500--76900 | GBP a year | SAL-MF | 2026-12-12 |
| mainframe:uk-est-10 | Estimate (E): dev:uk-g-10 (95000--140000 a year) $\times$ (mainframe:us-bm mid 82680 / dev:us-g-2 mid 107490 = 0.7692), rounded to three significant figures | 73100--108000 | GBP a year | SAL-MF | 2026-12-12 |
