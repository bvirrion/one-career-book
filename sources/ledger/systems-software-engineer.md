# Ledger --- systems software engineer (prefix `syssw`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, embed:, devops:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| SAL-SYSSW | Salary.com, Systems Software Developer salary in the United States (``as of December 01, 2026''; average by years of experience) | https://www.salary.com/research/salary/position/systems-software-developer-salary |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| KERNEL-PROC | The Linux kernel documentation, A guide to the Kernel Development Process, 2. How the development process works (docs.kernel.org) | https://docs.kernel.org/process/2.Process.html |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| syssw:us-g-0 | Average salary, systems software developers, US, less than 1 year | 71766 | USD a year | SAL-SYSSW | 2026-12-12 |
| syssw:us-g-1 | Same, 1--2 years | 100317 | USD a year | SAL-SYSSW | 2026-12-12 |
| syssw:us-g-2 | Same, 2--4 years | 115605 | USD a year | SAL-SYSSW | 2026-12-12 |
| syssw:us-g-5 | Same, 5--8 years | 136160 | USD a year | SAL-SYSSW | 2026-12-12 |
| syssw:us-g-10 | Same, over 8 years; all levels 99,531 | 147871 | USD a year | SAL-SYSSW | 2026-12-12 |
| syssw:uk-g-3 | C++ Developer, London, permanent, 0--3 years (2026) | 45000--80000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| syssw:uk-g-5 | C++ Developer, London, permanent, 3--5 years (2026) | 80000--100000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| syssw:uk-g-10 | C++ Developer, London, permanent, 5+ years (2026) | 95000--140000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| syssw:kernel-release | Linux kernel: a major release every two or three months; merge window of about two weeks; a typical release about 13,000 changesets; some 2,000 developers involved over one year; companies often look to hire well-known developers | 13000; 2000 | changesets; developers | KERNEL-PROC | 2026-12-12 |
| syssw:fr-est-0 | Estimate (E): dev:fr-g-0 (35000--45000 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 35500--45700 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:fr-est-2-3 | Estimate (E): dev:fr-g-2 (45000--55000 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 45700--55800 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:fr-est-5 | Estimate (E): dev:fr-g-5 (60000--75000 a year) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 58800--73500 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 78500--98100 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 3400--4670 | EUR a month | ES-MP-2026 | 2026-12-12 |
| syssw:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 3710--5080 | EUR a month | ES-MP-2026 | 2026-12-12 |
| syssw:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 4460--6080 | EUR a month | ES-MP-2026 | 2026-12-12 |
| syssw:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 5820--6650 | EUR a month | ES-MP-2026 | 2026-12-12 |
| syssw:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 31200--31200 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 31200--31200 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 39200--39200 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 59000--59000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| syssw:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 4470--4470 | BRL a month | ES-MP-2026 | 2026-12-12 |
| syssw:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 7110--7110 | BRL a month | ES-MP-2026 | 2026-12-12 |
| syssw:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 9310--9310 | BRL a month | ES-MP-2026 | 2026-12-12 |
| syssw:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 12500--12500 | BRL a month | ES-MP-2026 | 2026-12-12 |
| syssw:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 386000--849000 | INR a year | ES-MP-2026 | 2026-12-12 |
| syssw:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 508000--1120000 | INR a year | ES-MP-2026 | 2026-12-12 |
| syssw:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 980000--1960000 | INR a year | ES-MP-2026 | 2026-12-12 |
| syssw:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 2700000--3630000 | INR a year | ES-MP-2026 | 2026-12-12 |
| syssw:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 12200--18300 | SAR a month | ES-MP-2026 | 2026-12-12 |
| syssw:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (embed:es-g-1 mid 33 / dev:es-g-2 mid 32.5 = 1.0154), rounded to three significant figures | 12200--18300 | SAR a month | ES-MP-2026 | 2026-12-12 |
| syssw:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (embed:es-g-4 mid 49 / dev:es-g-5 mid 50 = 0.9800), rounded to three significant figures | 17600--27400 | SAR a month | ES-MP-2026 | 2026-12-12 |
| syssw:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month) $\times$ (embed:es-g-8 mid 67.5 / dev:es-g-10 mid 65 = 1.0385), rounded to three significant figures | 24800--38600 | SAR a month | ES-MP-2026 | 2026-12-12 |
