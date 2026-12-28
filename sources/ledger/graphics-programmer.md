# Ledger --- graphics programmer (prefix `gfxprog`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, gamep:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |
| VULKAN | Vulkan, home page and community participation (Khronos Group) | https://www.vulkan.org/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| gfxprog:all-khronos | The Khronos Group, a member organisation, maintains the graphics interface Vulkan | statement | text | VULKAN | 2026-12-27 |
| gfxprog:uk-ashe | UK, ASHE 2025 Table 14, SOC 2020 2134 Programmers and software development professionals, full-time employee jobs: median gross annual pay (p10 32,906, p90 103,508, 342 thousand jobs) | 56770 | GBP a year | ONS-ASHE-T14 | 2026-12-12 |
| gfxprog:uk-ashe-age | UK, ASHE 2025 Table 20, SOC 2020 group 21, full-time median gross annual pay by age: 18-21 24,075, 22-29 38,796, 30-39 52,176, 40-49 57,735; all ages 52,541 (Table 14) | 24075--52176 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| gfxprog:uk-est-ashe | Estimate, UK: the occupation median (gfxprog:uk-ashe) times its group's age-band median over the all-ages median, read linearly between band midpoints (22-29 at age 26, 30-39 at 35) and held at the 22-29 value below 26; the 18-21 band, which counts apprentices, is left out; work as a qualified worker assumed to start at about 22, so 2-3 years 24.5, 5 years 27, 10 years 32: 2-3 years 41,920, 5 years 43,530, 10 years 51,560 | 41920--51560 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| gfxprog:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of software developers (uscomp:sd) | 82460 | USD a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of software developers (uscomp:sd) | 105210 | USD a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of software developers (uscomp:sd) | 135980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of software developers (uscomp:sd) | 171980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:fr-est-0 | Estimate (E): dev:fr-g-0 (35000--45000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 35000--45000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:fr-est-2-3 | Estimate (E): dev:fr-g-2 (45000--55000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 45000--55000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:fr-est-5 | Estimate (E): dev:fr-g-5 (60000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 60000--75000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 75600--94500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3350--4600 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3650--5000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 4550--6200 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5600--6400 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 20000--30000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:es-est-2-3 | Estimate (E): dev:es-g-2 (25000--40000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 25000--40000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:es-est-5 | Estimate (E): dev:es-g-5 (40000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 40000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:es-est-10 | Estimate (E): dev:es-g-10 (60000--70000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 60000--70000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:pt-est-0 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:pt-est-5 | Estimate (E): dev:pt-r-5 (40035) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 40035 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:pt-est-10 | Estimate (E): dev:pt-r-10 (56771) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 56771 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3501--5650 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 14159--19438 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 500000--1100000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 1000000--2000000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 2600000--3500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 10000000--18000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000000--35000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000--28000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| gfxprog:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 392000--862000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| gfxprog:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 22800--35400 | SAR a month | US-ONET-WAGES | 2026-12-27 |
