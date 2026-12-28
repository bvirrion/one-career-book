# Ledger --- building surveyor (prefix `bsurv`), Book 1, written 2026-12-11

Pages and documents read on 2026-12-11 (WebFetch; PDF documents read as text with pdftotext). Each source cell gives the date shown on the page or document.

## Sources

| key | source | URL |
|---|---|---|
| BLS-OOH-INSP | US Bureau of Labor Statistics, Occupational Outlook Handbook, Construction and Building Inspectors (pay May 2025, jobs 2025; ``Last Modified Date: October 29, 2026'') | https://www.bls.gov/ooh/construction-and-extraction/construction-and-building-inspectors.htm |
| ONET-INSP | O*NET OnLine, 47-4011.00 Construction and Building Inspectors, summary report | https://www.onetonline.org/link/summary/47-4011.00 |
| SE-ST0332 | Skills England, apprenticeship standard ST0332 Surveying technician, level 3, and its building surveying option (OCC0332A) | https://skillsengland.education.gov.uk/apprenticeship-standards/st0332-v1-0 |
| SE-ST0652 | Skills England, apprenticeship standard ST0652 Building control surveyor (integrated degree), level 6 | https://skillsengland.education.gov.uk/apprenticeship-standards/st0652-v1-0 |
| HO-ASO | UK Home Office, Immigration Rules, Appendix Skilled Occupations, Table 1a, going rates based on median ASHE pay for 37.5 hours a week (additional codes, for applicants granted before 22 July 2025) | https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-skilled-occupations |
| CAO-BI | Cao Bouw & Infra 2025--2027, consolidated text of 17 November 2026 (final), FNV; appendix 1, function lists | https://www.fnv.nl/getmedia/0477f2bb-04f6-4a98-b3cb-6e5f85d736fe/488-bouw-en-infra-cao-01-01-2025-tm-31-03-2027-v18112026.pdf |
| BLS-CFOI24 | US Bureau of Labor Statistics, Census of Fatal Occupational Injuries, chart: rate and number of fatal work injuries in selected occupations, 2024 | https://www.bls.gov/charts/census-of-fatal-occupational-injuries/rate-and-number-of-fatal-work-injuries-in-selected-occupations.htm |
| BLS-OOH-CMGR | US Bureau of Labor Statistics, Occupational Outlook Handbook, Construction Managers (pay May 2025, jobs 2025) | https://www.bls.gov/ooh/management/construction-managers.htm |
| FFB-ATMP24 | Fédération Française du Bâtiment, Sinistralité AT/MP 2024 dans le BTP (19 January 2026; Assurance Maladie figures for 2024) | https://www.ffbatiment.fr/actualites-batiment/actualite-ba/sinistralite-at-mp-2024-btp-baisse-at-risques-majeurs-persistants |
| GOVUK-RBI | GOV.UK, Building Safety Regulator, guidance: Register as a building inspector | https://www.gov.uk/guidance/register-as-a-building-inspector |
| HSE-CON26 | Health and Safety Executive, Construction statistics in Great Britain, 2026 (data up to March 2026, published 19 November 2026) | https://www.hse.gov.uk/statistics/assets/docs/construction.pdf |
| MITES-EAT25 | Ministerio de Trabajo y Economía Social, Estadística de accidentes de trabajo, avance enero--diciembre 2025, resumen | https://www.mites.gob.es/estadisticas/eat/eat25_12/ATR_12_2025_Resumen.pdf |
| NCS-BCO | National Careers Service (England), job profile: Building control officer | https://nationalcareers.service.gov.uk/job-profiles/building-control-officer |
| NCS-BSURV | National Careers Service (England), job profile: Building surveyor | https://nationalcareers.service.gov.uk/job-profiles/building-surveyor |
| ONET-INSP-D | O*NET OnLine, 47-4011.00 Construction and Building Inspectors, details report (work context) | https://www.onetonline.org/link/details/47-4011.00 |
| SA-LABOR | Ministry of Human Resources and Social Development, Labor Law (Royal Decree M/51 of 23/8/1426H), English translation | https://www.hrsd.gov.sa/sites/default/files/2017-05/LABOR%20LAW.pdf |
| BP-PT-CCT37 | Portugal, construction agreement, BTE 37/2026 (as read for `buildpay`) | sources/ledger/study-building-pay.md |
| SSC-JE25 | India, junior engineers of central government bodies (as read for `cinsp`) | sources/ledger/construction-inspector.md |
| EP-ID-PU33 | Indonesia, Ministry of Public Works, decree 33/KPTS/M/2025 (as read for `engpay`) | sources/ledger/study-engineer-pay.md |
| BR-EMPREGOS | Empregos.com.br (as read for `brpay`) | sources/ledger/study-brazil-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| bsurv:us-onet | O*NET 47-4011: inspect structures to determine their soundness and their compliance with building codes, specifications and regulations; inspections may be general or limited to areas such as electrical or plumbing work | definition | text | ONET-INSP | 2026-12-11 |
| bsurv:us-onet-tasks | O*NET tasks: approve plans that meet requirements; review plans and site layouts for legal and safety compliance; issue permits for construction, relocation, demolition and occupancy; inspect buildings and their systems during and after construction; monitor the installation of plumbing, wiring and equipment; inspect sites for safety and code compliance | tasks | text | ONET-INSP | 2026-12-11 |
| bsurv:us-onet-out | O*NET work context: outdoors, exposed to weather, share answering ``Every day'' | 64 | % of respondents | ONET-INSP | 2026-12-11 |
| bsurv:us-onet-40h | O*NET work context: duration of typical work week, share answering ``40 hours'' | 64 | % of respondents | ONET-INSP | 2026-12-11 |
| bsurv:us-onet-edu | O*NET education of new hires: high school diploma 36 %, post-secondary certificate 36 %, bachelor's degree 16 % | 36 / 36 / 16 | % of respondents | ONET-INSP | 2026-12-11 |
| bsurv:us-pay-p50 | US construction and building inspectors, May 2025: median annual wage | 74690 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-pay-p10 | Same: 10th percentile | 47140 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-pay-p90 | Same: 90th percentile | 114200 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-jobs | US construction and building inspectors: jobs in 2025 | 153900 | jobs | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-emp | US inspectors: local government 36 %, engineering services 19 %, construction 9 % | 36 / 19 / 9 | % | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-env | US: most work full time in regular business hours, some longer during heavy construction; self-employed home inspectors often evenings and weekends; a driver's licence to reach sites; some climb ladders or crawl in tight spaces | rule | text | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-train | US: at least a high school diploma, some employers prefer a bachelor's degree in engineering or architecture; usually work experience in a construction trade (many were carpenters, electricians or plumbers); most states and localities require a licence or certification; learned on the job | rule | text | BLS-OOH-INSP | 2026-12-11 |
| bsurv:uk-tech | England: apprenticeship standard ST0332 Surveying technician, level 3, typically two years (24 months); the building surveying option collects and measures survey data, diagnoses the causes of building defects and failures, and supports procurement and tendering | 24 | months | SE-ST0332 | 2026-12-11 |
| bsurv:uk-bcs | England: apprenticeship standard ST0652 Building control surveyor (integrated degree), level 6, typical duration, ending with a BSc (Hons) in building control | 48 | months | SE-ST0652 | 2026-12-11 |
| bsurv:uk-going | UK, SOC 3114 building and civil engineering technicians: going rate for a skilled-worker visa (Table 1a, the floor of GBP 33,400; for applicants granted before 22 July 2025) | 33400 | GBP a year (37.5 h) | HO-ASO | 2026-12-11 |
| bsurv:nl-est | Estimate, Netherlands: no agreement for building inspectors was read; the staff salary minimums of the construction agreement at levels 4 and 5 (21.70--24.97 an hour in 2026) and its rises after 2, 4 and 6 years are taken, times 2,080 hours | 21.70--28.97 | EUR an hour | CAO-BI | 2026-12-11 |
| bsurv:us-est-0 | Estimate, United States entry: bsurv:us-pay-p10 = 47,140 | 47,140 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-est-2-3 | Estimate, United States 2--3 years: 47,140 + 0.5056 x (74,690 -- 47,140) = 61,069, rounded | 61,100 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-est-5 | Estimate, United States 5 years: bsurv:us-pay-p50 = 74,690 | 74,690 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:us-est-10 | Estimate, United States 10 years: 74,690 x 1.0745 (ststfi:nl-r) = 80,254, rounded | 80,300 | USD a year | BLS-OOH-INSP | 2026-12-11 |
| bsurv:sa-est-0 | Estimate, Saudi Arabia entry: sa-expat-wage x (us-est-0, a year)/us-allocc-mean = 3933 x 47,140/69770; 3933 x 47,140/69770, rounded | 2,660 | SAR a month | BLS-OOH-INSP | 2026-12-11 |
| bsurv:sa-est-2-3 | Estimate, Saudi Arabia 2--3 years: sa-expat-wage x (us-est-2-3, a year)/us-allocc-mean = 3933 x 61,100/69770; 3933 x 61,100/69770, rounded | 3,440 | SAR a month | BLS-OOH-INSP | 2026-12-11 |
| bsurv:sa-est-5 | Estimate, Saudi Arabia 5 years: sa-expat-wage x (us-est-5, a year)/us-allocc-mean = 3933 x 74,690/69770; 3933 x 74,690/69770, rounded | 4,210 | SAR a month | BLS-OOH-INSP | 2026-12-11 |
| bsurv:sa-est-10 | Estimate, Saudi Arabia 10 years: sa-expat-wage x (us-est-10, a year)/us-allocc-mean = 3933 x 80,300/69770; 3933 x 80,300/69770, rounded | 4,530 | SAR a month | BLS-OOH-INSP | 2026-12-11 |
| bsurv:uk-ashe | UK, ASHE 2025 Table 14, SOC 2020 3114 Building and civil engineering technicians, full-time employee jobs: median gross annual pay (9 thousand jobs) | 37234 | GBP a year | ONS-ASHE-T14 | 2026-12-11 |
| bsurv:uk-ashe-age | UK, ASHE 2025 Table 20, SOC 2020 group 31, full-time median gross annual pay by age: 18-21 25,430, 22-29 30,945, 30-39 36,508, 40-49 40,754; all ages 35,948 (Table 14) | 25430--36508 | GBP a year | ONS-ASHE-T20 | 2026-12-11 |
| bsurv:uk-est-ashe | Estimate, UK: the occupation median (bsurv:uk-ashe) times its group's age-band median over the all-ages median, read linearly between band midpoints (22-29 at age 26, 30-39 at 35) and held at the 22-29 value below 26; the 18-21 band, which counts apprentices, is left out; work as a qualified worker assumed to start at about 22, so entry is age 22, 2-3 years 24.5, 5 years 27, 10 years 32: entry 32,050, 2-3 years 32,050, 5 years 32,690, 10 years 35,890 | 32050--35890 | GBP a year | ONS-ASHE-T20 | 2026-12-11 |
| bsurv:es-ees | Spain, INE wage structure survey 2022, CNO-11 subgroup 31 Técnicos de las ciencias y de las ingenierías: median gross annual pay (mean 34,779, P10 17,345, P90 56,501) | 30907 | EUR a year | INE-EES-OCC | 2026-12-11 |
| bsurv:es-ees-age | Spain, INE wage structure survey 2022, major group 3 Técnicos; profesionales de apoyo, mean gross annual pay by age: under 25 15,917, 25-34 25,303, 35-44 31,786, all ages 31,900 | 15917--31786 | EUR a year | INE-EES-AGE | 2026-12-11 |
| bsurv:es-est-ees | Estimate, Spain: the subgroup median (bsurv:es-ees) times the major group's age-band mean over its all-ages mean, read linearly between band midpoints (under 25 at age 22, 25-34 at 30, 35-44 at 40); work assumed to start at about 20, so entry is age 20, 2-3 years 22.5, 5 years 25, 10 years 30: entry 15,420, 2-3 years 15,990, 5 years 18,830, 10 years 24,520 | 15420--24520 | EUR a year | INE-EES-AGE | 2026-12-11 |
| bsurv:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 472C Métreurs et techniciens divers du bâtiment et des travaux publics, full-time jobs held all year, median band of gross annual pay by age: 19-22 26,000 to 27,999; 23-26 30,000 to 34,999; 27-30 35,000 to 39,999; 31-34 35,000 to 39,999; all ages 35,000 to 39,999 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-11 |
| bsurv:fr-est-bts | Estimate, France: the median band of the age group each point falls in (bsurv:fr-bts), work assumed to start at about 20: entry ages 19-22, 2-3 and 5 years ages 23-26, 10 years ages 27-30 | bands | EUR a year | INSEE-BTS2023 | 2026-12-11 |
| bsurv:nl-cbs | Netherlands, CBS 86355, BRC 0721 Technici bouwkunde en natuur, 2025: gross hourly pay P25 23.7, median 29.7, P75 36.5 (special payments such as the 8 % holiday allowance excluded); 119 thousand employees | 29.7 | EUR an hour | CBS-86355 | 2026-12-11 |
| bsurv:nl-est-cbs | Estimate, Netherlands, 10 years: the occupation's 2025 median hourly pay over all ages (bsurv:nl-cbs) standing for 10 years, times 2,080 hours (40 a week); the holiday allowance is not added | 29.7 | EUR an hour | CBS-86355 | 2026-12-11 |
| bsurv:sa-hours | Saudi Labor Law art. 98: actual work at most 8 hours a day or 48 a week; in Ramadan, for Muslims, at most 6 hours a day or 36 a week | 8 / 48; 6 / 36 | hours a day / a week | SA-LABOR | 2026-12-11 |
| bsurv:uk-con-fatal | Great Britain, construction: fatal injuries to workers in 2025/26 (provisional); annual average 2021/22--2025/26: 37 | 25 | deaths | HSE-CON26 | 2026-12-11 |
| bsurv:uk-con-rate | Great Britain, construction: fatal injury rate (about 4.6 times the all-industry rate) | 1.78 | per 100,000 workers | HSE-CON26 | 2026-12-11 |
| bsurv:uk-con-falls | Great Britain, construction: share of worker deaths in 2021/22--2025/26 caused by falls from a height | 52 | % | HSE-CON26 | 2026-12-11 |
| bsurv:es-con-rate | Spain, construction, 2025 (provisional): accidents with sick leave during working hours per 100,000 workers (all sectors 2,547.5) | 5510.4 | per 100,000 workers | MITES-EAT25 | 2026-12-11 |
| bsurv:es-con-fatal | Spain, construction, 2025 (provisional): fatal accidents during working hours per 100,000 workers (all sectors 2.81); 164 deaths | 11.32 | per 100,000 workers | MITES-EAT25 | 2026-12-11 |
| bsurv:fr-btp-if | France, building and public works (BTP), 2024: work accidents with sick leave per 1,000 employees (72,633 accidents, 1.9 million employees) | 38.1 | per 1,000 employees | FFB-ATMP24 | 2026-12-11 |
| bsurv:fr-btp-deaths | France, BTP, 2024: deaths from work accidents (69 from sudden illness at work, 22 from falls from height, 13 on the road) | 146 | deaths | FFB-ATMP24 | 2026-12-11 |
| bsurv:next-uk-2455 | UK, ASHE 2025, SOC 2455 construction project managers and related professionals, full-time jobs: median gross annual pay | 48255 | GBP a year | ONS-ASHE-T14 | 2026-12-11 |
| bsurv:next-uk-2455-usd | next-uk-2455 / fx:uk-2025 | 63537 | USD a year | ONS-ASHE-T14 | 2026-12-11 |
| bsurv:next-us-cm | US construction managers, May 2025: median annual wage (38 % self-employed; typically a bachelor's degree) | 114990 | USD a year | BLS-OOH-CMGR | 2026-12-11 |
| bsurv:us-onet-car | O*NET work context, construction and building inspectors: in an enclosed vehicle, share answering ``Every day'' | 80 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-high | O*NET work context: exposed to high places, share answering ``Once a month or more but not every week'' | 60 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-climb | O*NET work context: climbing ladders, scaffolds or poles, share answering ``Less than half the time'' | 80 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-press | O*NET work context: time pressure, share answering ``Every day'' | 52 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-f2f | O*NET work context: face-to-face discussions, share answering ``Every day'' | 75 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-phone | O*NET work context: telephone conversations, share answering ``Every day'' | 92 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-mail | O*NET work context: e-mail, share answering ``Every day'' | 96 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-free | O*NET work context: freedom to make decisions, share answering ``A lot of freedom'' | 68 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-sched | O*NET work context: work schedules, share answering ``Regular (established routine, set schedule)'' | 65 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-angry | O*NET work context: dealing with unpleasant, angry or discourteous people, share answering ``Once a week or more but not every day'' | 52 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-conflict | O*NET work context: conflict situations, share answering ``Once a week or more but not every day'' | 44 | % of respondents | ONET-INSP-D | 2026-12-11 |
| bsurv:us-onet-zone | O*NET job zone three (medium preparation) | 3 | zone | ONET-INSP-D | 2026-12-11 |
| bsurv:uk-ncs-pay | England, National Careers Service, building control officer: typical salary, starter / experienced (guide figure) | 26000 / 65000 | GBP a year | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-hours | England, National Careers Service, building control officer: 38 to 40 hours a week; on call on a rota | 38--40 | hours a week | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-env | England: office or construction site; outdoors in all weathers and at height; safety clothing | rule | text | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-uni | England: HND, foundation degree or degree in building studies, civil or structural engineering, building control or building surveying; 5 GCSEs at grades 9 to 4 including English, maths and science, then 1 or 2 A levels (foundation degree, HND) or 2 to 3 (degree) | 2--3 | A levels | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-college | England: college courses in construction and the built environment, building control surveying, or the T Level in Design, Surveying and Planning for Construction (4 or 5 GCSEs at grades 9 to 4), for trainee assistant posts | 4--5 | GCSEs | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-app | England: Building Control Surveyor, level 6 degree apprenticeship, about 4 years; 4 or 5 GCSEs at grades 9 to 4 and A levels | 4 | years | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-bodies | England: professional bodies RICS, CIOB and CABE; some employers ask for membership | rule | text | NCS-BCO | 2026-12-11 |
| bsurv:uk-ncs-prog | England, National Careers Service, building control officer: senior officer leading a team; fire risk, sustainability or construction design; town planning; self-employed consultant | rule | text | NCS-BCO | 2026-12-11 |
| bsurv:uk-rbi | England and Wales: anyone who assesses plans, inspects work or advises building control bodies must be registered as a building inspector with the Building Safety Regulator; a BSR-authorised competence assessment is required except for class 1 (trainee); registration lasts 4 years (from 6 April 2024 for those registered before) | 4 | years | GOVUK-RBI | 2026-12-11 |
| bsurv:uk-rbi-fee | Registration fee as a building inspector / annual maintenance fee | 336 / 216 | GBP | GOVUK-RBI | 2026-12-11 |
| bsurv:uk-bs-pay | England, National Careers Service, building surveyor: typical salary, starter / experienced (guide figure) | 28000 / 65000 | GBP a year | NCS-BSURV | 2026-12-11 |
| bsurv:uk-bs-hours | England, National Careers Service, building surveyor: 37 to 40 hours a week, between 8 a.m. and 6 p.m., some nights away | 37--40 | hours a week | NCS-BSURV | 2026-12-11 |
| bsurv:uk-bs-route | England: a RICS-approved degree (2 to 3 A levels) or a postgraduate conversion course; Chartered Surveyor degree apprenticeship (level 6) or Surveying Technician apprenticeship (level 3, 5 GCSEs) then further training; chartered status through the RICS Assessment of Professional Competence | rule | text | NCS-BSURV | 2026-12-11 |
| bsurv:uk-bs-prog | England, National Careers Service, building surveyor: project or senior management, partnership in private practice, self-employed consultant, building control | rule | text | NCS-BSURV | 2026-12-11 |
| bsurv:pt-est-0 | Estimate, Portugal 0 years: minimum pay of the construction agreement at the grade assumed for these years (buildpay:pt-surv) | 1,288 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| bsurv:pt-est-2-3 | Estimate, Portugal 2--3 years: minimum pay of the construction agreement at the grade assumed for these years (buildpay:pt-surv) | 1,288 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| bsurv:pt-est-5 | Estimate, Portugal 5 years: minimum pay of the construction agreement at the grade assumed for these years (buildpay:pt-surv) | 1,298 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| bsurv:pt-est-10 | Estimate, Portugal 10 years: minimum pay of the construction agreement at the grade assumed for these years (buildpay:pt-surv) | 1,405 | EUR a month | BP-PT-CCT37 | 2026-12-27 |
| bsurv:in-est-0 | Estimate, India 0 years: junior engineer (civil) of central government, first step and yearly rises, with dearness allowance (cinsp:in-je) | 55,932 | INR a month | SSC-JE25 | 2026-12-27 |
| bsurv:in-est-2-3 | Estimate, India 2--3 years: junior engineer (civil) of central government, first step and yearly rises, with dearness allowance (cinsp:in-je) | 59,408--61,146 | INR a month | SSC-JE25 | 2026-12-27 |
| bsurv:in-est-5 | Estimate, India 5 years: junior engineer (civil) of central government, first step and yearly rises, with dearness allowance (cinsp:in-je) | 64,938 | INR a month | SSC-JE25 | 2026-12-27 |
| bsurv:in-est-10 | Estimate, India 10 years: junior engineer (civil) of central government, first step and yearly rises, with dearness allowance (cinsp:in-je) | 75,208 | INR a month | SSC-JE25 | 2026-12-27 |
| bsurv:id-est-0 | Estimate, Indonesia 0 years: least basic wage of a permanent construction expert in Jakarta by years of experience (engpay:id) | 6,540,000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| bsurv:id-est-2-3 | Estimate, Indonesia 2--3 years: least basic wage of a permanent construction expert in Jakarta by years of experience (engpay:id) | 7,080,000--7,620,000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| bsurv:id-est-5 | Estimate, Indonesia 5 years: least basic wage of a permanent construction expert in Jakarta by years of experience (engpay:id) | 8,700,000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| bsurv:id-est-10 | Estimate, Indonesia 10 years: least basic wage of a permanent construction expert in Jakarta by years of experience (engpay:id) | 11,430,000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| bsurv:br-est-0 | Brazil, 0 years: junior level of the occupation técnico em edificações on the job board (brpay:tecnico-em-edificacoes) | 2,045--2,712 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| bsurv:br-est-2-3 | Brazil, 2--3 years: pleno level of the occupation técnico em edificações on the job board (brpay:tecnico-em-edificacoes) | 2,712--5,756 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| bsurv:br-est-5 | Brazil, 5 years: pleno level of the occupation técnico em edificações on the job board (brpay:tecnico-em-edificacoes) | 2,712--5,756 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| bsurv:br-est-10 | Brazil, 10 years: senior level of the occupation técnico em edificações on the job board (brpay:tecnico-em-edificacoes) | 5,756--8,717 | BRL a month | BR-EMPREGOS | 2026-12-27 |
