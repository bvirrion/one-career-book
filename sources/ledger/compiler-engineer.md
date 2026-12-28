# Ledger --- compiler engineer (prefix `compeng`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, embed:, syssw:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| LLVM-REL | LLVM Project documentation, How To Release LLVM To The Public (release schedule) | https://llvm.org/docs/HowToReleaseLLVM.html |
| GCC-DEV | GCC, the GNU Compiler Collection, Development Methodology (stages and release timeline) | https://gcc.gnu.org/develop.html |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| compeng:all-llvm | LLVM: time-based schedule, major releases roughly every 6 months; release branch on the second Tuesday of January (even releases) and July (odd); first candidate 3 days after branching, testing round of 6 weeks; bug-fix releases every two weeks until X.1.5 or X.1.6 | 6 | months between major releases | LLVM-REL | 2026-12-12 |
| compeng:all-gcc | GCC: stage 1 (features) lasts at least four months; stage 3 (bug fixes only) two months; bug-fix releases two and four months after a release; releases 14.1 (May 2024), 15.1 (April 2025), 16.1 (April 2026) | 4; 2 | months (stage 1; stage 3) | GCC-DEV | 2026-12-12 |
| compeng:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of software developers (uscomp:sd) | 82460 | USD a year | US-ONET-WAGES | 2026-12-27 |
| compeng:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of software developers (uscomp:sd) | 105210 | USD a year | US-ONET-WAGES | 2026-12-27 |
| compeng:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of software developers (uscomp:sd) | 135980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| compeng:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of software developers (uscomp:sd) | 171980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| compeng:fr-est-0 | Estimate (E): dev:fr-g-0 (35000--45000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 35000--45000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:fr-est-2-3 | Estimate (E): dev:fr-g-2 (45000--55000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 45000--55000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:fr-est-5 | Estimate (E): dev:fr-g-5 (60000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 60000--75000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 75600--94500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3350--4600 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3650--5000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 4550--6200 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5600--6400 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:pt-est-0 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:pt-est-5 | Estimate (E): dev:pt-r-5 (40035) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 40035 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:pt-est-10 | Estimate (E): dev:pt-r-10 (56771) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 56771 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3501--5650 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| compeng:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| compeng:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| compeng:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 14159--19438 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| compeng:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 500000--1100000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 1000000--2000000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 2600000--3500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 10000000--18000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000000--35000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000--28000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| compeng:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 392000--862000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| compeng:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 22800--35400 | SAR a month | US-ONET-WAGES | 2026-12-27 |
