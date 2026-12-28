# Ledger --- pay of building trades in Portugal and India (prefix `buildpay`), written 2026-12-27

Shared rows of Book 1. They replace the figures of a self-report site whose robots.txt closes it to Claude (wageindicator.org).
The years at which a grade is reached are this book's assumption, except where a row says so.

## Sources

| key | source | URL |
|---|---|---|
| BP-PT-CCT37 | Boletim do Trabalho e Emprego 37/2026 (8 October 2026), collective agreement of construction, public works and services (AICCOPN, SETACCOP and others), minimum pay from 31 July 2026 | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte37_2026.pdf |
| BP-IN-MW | India, central minimum wages for construction from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| BP-IN-7CPC | India, 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| buildpay:pt-trade | Portugal, construction agreement, minimum monthly pay from 31 July 2026, trades of the building site and of metal (bricklayer, carpenter, painter, plasterer, tiler, scaffolder, steel fixer, plumber, welder, refrigeration fitter): group XI 940 (improver, or third class in the metal trades); X 949 (second class); IX 983 (first class); VIII 1,008 (principal craftsman, team leader) | 940--1008 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:pt-cool | Portugal, same agreement: refrigeration and air-conditioning technician, group VI | 1039 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:pt-plant | Portugal, same agreement: operator of industrial machines, level I 949, level II 983, level III 1,008 | 949--1008 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:pt-draw | Portugal, same agreement: draughtsperson I 1,039, II 1,056; design draughtsperson I 1,298, II 1,405 | 1039--1405 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:pt-surv | Portugal, same agreement: topographer, and measurer and estimator, grade I 1,288, grade II 1,298; topographer grade III, technical agent of architecture and engineering grade III 1,405 | 1288--1405 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:pt-site | Portugal, same agreement: works technician grade I 1,056, grade II 1,288, grade III and general foreman 1,298; technician grade II 1,405 | 1056--1405 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| buildpay:in-trade | India, derived: central minimum wage for construction (minw:in-constr) a day x 26 days, smaller towns (area C) to large cities (area A), rounded to 10: unskilled 14,690--21,840; semi-skilled 17,190--24,260; skilled 20,640--26,620; highly skilled 24,260--28,890 | 14690--28890 | INR a month | BP-IN-MW | 2026-12-27 |
| buildpay:in-draw | India, derived: pay level 4 of central government, steps at 0, 2 and 3, 5 and 10 years (indpay:in-l4) x (1 + 63 % dearness allowance, indpay:in-da): 41,570; 44,170--45,480; 48,250; 55,910 | 41570--55910 | INR a month | BP-IN-7CPC | 2026-12-27 |
