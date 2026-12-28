# Ledger --- biostatistician (prefix `biostat`), Book 7, written 2026-12-12

Ids of other ledgers (stat:, math:, dev:, quant:, fx:, ppp:) are cited directly in the profile; the estimates build
on the statistician's pay table (data/pay/statistician.csv) or on the career's own published point.

## Sources

| key | source | URL |
|---|---|---|
| ONET-BIOSTAT | O*NET OnLine (US Department of Labor), Summary Report for 15-2041.01 Biostatisticians (wages and employment 2025 of the group Statisticians; projections 2025--2035) | https://www.onetonline.org/link/summary/15-2041.01 |
| MP-FR-LS | Michael Page (PageGroup France), Étude de rémunérations 2026, Life Sciences grids, Recherche et développement clinique (fixed gross annual salary, by years of experience in the post: 0--2, 2--5, 5--10, 10--15 and more), p.\ 60 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| EMA-ICH-E9 | European Medicines Agency, ICH E9 Statistical principles for clinical trials, CPMP/ICH/363/96 (Step 5; legal effective date 1 September 1998), PDF; addendum E9 (R1) on estimands, effective 30 July 2020 | https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf |
| UPS-MSRB | Université Paris-Saclay, M2 Méthodologie et statistiques en recherche biomédicale (master in public health), admission 2026 | https://www.universite-paris-saclay.fr/formation/master/sante-publique/m2-methodologie-et-statistiques-en-recherche-biomedicale |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| biostat:us-desc | Biostatisticians: develop and apply biostatistical theory and methods to the study of life sciences | statement | description | ONET-BIOSTAT | 2026-12-12 |
| biostat:us-tasks | Tasks: draw conclusions or make predictions from data summaries or analyses; analyse clinical or survey data with methods such as longitudinal analysis and logistic regression; write analysis plans for research protocols or reports; calculate sample sizes for clinical studies; keep up with methods; design studies with physicians and life scientists; prepare tables and graphs of clinical data; write program code in statistical software; give biostatistical consultation; review clinical research protocols and recommend analyses | list | tasks | ONET-BIOSTAT | 2026-12-12 |
| biostat:us-edu | Education of new hires: master's degree required 58 %; doctoral degree 29 %; bachelor's degree 13 %; Job Zone Five (extensive preparation) | 58; 29; 13 | % of respondents | ONET-BIOSTAT | 2026-12-12 |
| biostat:us-week | Work context: duration of the typical work week, 67 % of respondents ``40 hours'' | 67 | % of respondents | ONET-BIOSTAT | 2026-12-12 |
| biostat:us-time | Work context: time pressure, 50 % ``once a week or more but not every day'' | 50 | % of respondents | ONET-BIOSTAT | 2026-12-12 |
| biostat:us-proj | Statisticians (the group of biostatisticians): projected growth 2025--2035 much faster than average (7 % or higher); 1,900 projected openings | 1900 | openings | ONET-BIOSTAT | 2026-12-12 |
| biostat:fr-g-0 | Responsable biométrie (head of the biometrics function: biostatistics and clinical data), clinical research and development, fixed gross, 0--2 years (2026) | 45000--50000 | EUR a year | MP-FR-LS | 2026-12-12 |
| biostat:fr-g-2 | Same, 2--5 years | 50000--60000 | EUR a year | MP-FR-LS | 2026-12-12 |
| biostat:fr-g-5 | Same, 5--10 years | 60000--75000 | EUR a year | MP-FR-LS | 2026-12-12 |
| biostat:fr-g-10 | Same, 10--15 years and more | 75000--90000 | EUR a year | MP-FR-LS | 2026-12-12 |
| biostat:fr-g-ctx | Same grid, neighbouring rows, 0--2 / 10--15+ years: clinical study project manager 45--50 / 70--80; clinical research associate (ARC) 40--45 / 65--70 | 45000--50000; 70000--80000 | EUR a year | MP-FR-LS | 2026-12-12 |
| biostat:all-ich | ICH E9 (in force in the EU since 1 September 1998) assumes that the responsibility for all statistical work in clinical trials lies with an appropriately qualified and experienced statistician, as in ICH E6; the trial statistician, with other trial professionals, ensures that statistical principles are applied; the E9 (R1) addendum on estimands took effect on 30 July 2020 | 1998; 2020 | years | EMA-ICH-E9 | 2026-12-12 |
| biostat:fr-msrb | M2 Méthodologie et statistiques en recherche biomédicale, Université Paris-Saclay (Le Kremlin-Bicêtre): 252 places; applications 1 May--30 September 2026 after an M1 in public health methods or equivalent; sectors named: pharmaceutical industry, statistical service firms, polling institutes, biotechnology, regulatory authorities, Inserm, universities, hospital clinical research units, health agencies | 252 | places | UPS-MSRB | 2026-12-12 |
| biostat:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of statisticians (uscomp:stat) | 64000 | USD a year | US-ONET-WAGES | 2026-12-27 |
| biostat:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of statisticians (uscomp:stat) | 82220 | USD a year | US-ONET-WAGES | 2026-12-27 |
| biostat:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of statisticians (uscomp:stat) | 105650 | USD a year | US-ONET-WAGES | 2026-12-27 |
| biostat:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of statisticians (uscomp:stat) | 141490 | USD a year | US-ONET-WAGES | 2026-12-27 |
| biostat:nl-est-0 | Estimate (E): stat:nl-rijk (4132.76) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 4132.76 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:nl-est-2-3 | Estimate (E): stat:nl-rijk (4636.63--4818.39) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 4636.63--4818.39 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:nl-est-5 | Estimate (E): stat:nl-rijk (5171.91) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 5171.91 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:nl-est-10 | Estimate (E): stat:nl-rijk (6275.94) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 6275.94 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:es-est-0 | Estimate (E): stat:es-cuerpo (43821.1) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 43821.1 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| biostat:es-est-2-3 | Estimate (E): stat:es-cuerpo (44527.7) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 44527.7 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| biostat:es-est-5 | Estimate (E): stat:es-cuerpo (44527.7) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 44527.7 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| biostat:es-est-10 | Estimate (E): stat:es-cuerpo (45940.9) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 45940.9 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| biostat:pt-est-0 | Estimate (E): stat:pt-ine (1657.04) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 1657.04 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:pt-est-2-3 | Estimate (E): stat:pt-ine (1657.04--1867.57) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 1657.04--1867.57 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:pt-est-5 | Estimate (E): stat:pt-ine (1867.57) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 1867.57 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:pt-est-10 | Estimate (E): stat:pt-ine (1867.57--2082.84) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 1867.57--2082.84 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:br-est-0 | Estimate (E): stat:br-ibge (9919.94) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 9919.94 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| biostat:br-est-2-3 | Estimate (E): stat:br-ibge (10665.1--10835) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 10665.1--10835 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| biostat:br-est-5 | Estimate (E): stat:br-ibge (11361) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 11361 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| biostat:br-est-10 | Estimate (E): stat:br-ibge (13305.8) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 13305.8 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| biostat:in-est-0 | Estimate (E): stat:in-iss (56100--78450) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 56100--78450 | INR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:in-est-2-3 | Estimate (E): stat:in-iss (59500--90600) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 59500--90600 | INR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:in-est-5 | Estimate (E): stat:in-iss (69700--98700) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 69700--98700 | INR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:in-est-10 | Estimate (E): stat:in-iss (83600--118950) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 83600--118950 | INR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:id-est-0 | Estimate (E): stat:id-pns (3325700) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 3325700 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:id-est-2-3 | Estimate (E): stat:id-pns (3413500) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 3413500 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:id-est-5 | Estimate (E): stat:id-pns (3504000--3629300) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 3504000--3629300 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:id-est-10 | Estimate (E): stat:id-pns (3930500--4493900) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 3930500--4493900 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:uk-est-0 | Estimate (E): stat:uk-pay (28000--35000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 28000--35000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| biostat:uk-est-2-3 | Estimate (E): stat:uk-pay (35000--50000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 35000--50000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| biostat:uk-est-5 | Estimate (E): stat:uk-pay (35000--50000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 35000--50000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| biostat:uk-est-10 | Estimate (E): stat:uk-pay (50000--65000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 50000--65000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| biostat:sa-est-0 | Estimate (E): stat:sa-est-0 (9320--14000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 9320--14000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:sa-est-2-3 | Estimate (E): stat:sa-est-2-3 (9320--14000) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 9320--14000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:sa-est-5 | Estimate (E): stat:sa-est-5 (14000--21800) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 14000--21800 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| biostat:sa-est-10 | Estimate (E): stat:sa-est-10 (17700--27500) taken unchanged, as the United States counts both in one occupation (uscomp:stat) | 17700--27500 | SAR a month | US-ONET-WAGES | 2026-12-27 |
