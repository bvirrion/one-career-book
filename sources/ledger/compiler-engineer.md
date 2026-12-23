# Ledger --- compiler engineer (prefix `compeng`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, embed:, syssw:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| SAL-COMP | Salary.com, Compiler Engineer salary in the United States, listing page (``as of December 01, 2026''; national average, percentiles and average by years of experience) | https://www.salary.com/research/salary/listing/compiler-engineer-salary |
| LLVM-REL | LLVM Project documentation, How To Release LLVM To The Public (release schedule) | https://llvm.org/docs/HowToReleaseLLVM.html |
| GCC-DEV | GCC, the GNU Compiler Collection, Development Methodology (stages and release timeline) | https://gcc.gnu.org/develop.html |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| compeng:us-g-0 | Average salary, compiler engineers, US, less than 1 year | 82428 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:us-g-1 | Same, 1--2 years | 108503 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:us-g-2 | Same, 2--4 years | 129904 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:us-g-5 | Same, 5--8 years | 150286 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:us-g-10 | Same, over 8 years | 172780 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:us-g-all | Compiler engineers, US, national average (10th percentile 111,031; middle half 120,418--141,926; 90th percentile 152,121) | 130728 | USD a year | SAL-COMP | 2026-12-12 |
| compeng:all-llvm | LLVM: time-based schedule, major releases roughly every 6 months; release branch on the second Tuesday of January (even releases) and July (odd); first candidate 3 days after branching, testing round of 6 weeks; bug-fix releases every two weeks until X.1.5 or X.1.6 | 6 | months between major releases | LLVM-REL | 2026-12-12 |
| compeng:all-gcc | GCC: stage 1 (features) lasts at least four months; stage 3 (bug fixes only) two months; bug-fix releases two and four months after a release; releases 14.1 (May 2024), 15.1 (April 2025), 16.1 (April 2026) | 4; 2 | months (stage 1; stage 3) | GCC-DEV | 2026-12-12 |
| compeng:fr-est-0 | Estimate (E): dev:fr-g-0 (35000--45000 a year) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 35300--45400 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:fr-est-2-3 | Estimate (E): dev:fr-g-2 (45000--55000 a year) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 54400--66500 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:fr-est-5 | Estimate (E): dev:fr-g-5 (60000--75000 a year) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 70100--87600 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 76300--95400 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 3380--4640 | EUR a month | SAL-COMP | 2026-12-12 |
| compeng:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 4410--6040 | EUR a month | SAL-COMP | 2026-12-12 |
| compeng:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 5310--7240 | EUR a month | SAL-COMP | 2026-12-12 |
| compeng:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 5650--6460 | EUR a month | SAL-COMP | 2026-12-12 |
| compeng:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 31000--31000 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 37100--37100 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 46800--46800 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 57300--57300 | EUR a year | SAL-COMP | 2026-12-12 |
| compeng:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 4440--4440 | BRL a month | SAL-COMP | 2026-12-12 |
| compeng:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 8460--8460 | BRL a month | SAL-COMP | 2026-12-12 |
| compeng:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 11100--11100 | BRL a month | SAL-COMP | 2026-12-12 |
| compeng:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 12100--12100 | BRL a month | SAL-COMP | 2026-12-12 |
| compeng:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 383000--844000 | INR a year | SAL-COMP | 2026-12-12 |
| compeng:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 604000--1330000 | INR a year | SAL-COMP | 2026-12-12 |
| compeng:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 1170000--2340000 | INR a year | SAL-COMP | 2026-12-12 |
| compeng:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 2620000--3530000 | INR a year | SAL-COMP | 2026-12-12 |
| compeng:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 5050000--8070000 | IDR a month | SAL-COMP | 2026-12-12 |
| compeng:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 6040000--9670000 | IDR a month | SAL-COMP | 2026-12-12 |
| compeng:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 11700000--21000000 | IDR a month | SAL-COMP | 2026-12-12 |
| compeng:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 18200000--35300000 | IDR a month | SAL-COMP | 2026-12-12 |
| compeng:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (compeng:us-g-0 mid 82428 / dev:us-g-0 mid 81690 = 1.0090), rounded to three significant figures | 12100--18200 | SAR a month | SAL-COMP | 2026-12-12 |
| compeng:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (compeng:us-g-2 mid 129904 / dev:us-g-2 mid 107490 = 1.2085), rounded to three significant figures | 14500--21800 | SAR a month | SAL-COMP | 2026-12-12 |
| compeng:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (compeng:us-g-5 mid 150286 / dev:us-g-5 mid 128690 = 1.1678), rounded to three significant figures | 21000--32700 | SAR a month | SAL-COMP | 2026-12-12 |
| compeng:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month) $\times$ (compeng:us-g-10 mid 172780 / dev:us-g-10 mid 171160 = 1.0095), rounded to three significant figures | 24100--37600 | SAR a month | SAL-COMP | 2026-12-12 |
