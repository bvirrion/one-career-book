# Ledger --- IT business analyst (prefix `itba`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, act:, erp:, stcomp:, stitdip:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| MP-FR-TECH | Michael Page France, Étude de rémunérations 2026, Technologies grids (fixed gross, Paris region, bands 0--2, 2--5, 5--10, 10--15+ years) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| PT-LJ-2025 | Landing.Jobs, Tech Talent Trends Report 2025 -- Portugal, 7th edition (survey; gross annual salaries, full-time employees) | https://campaign.landing.jobs/hubfs/Tech%20Talent%20Trends%20Report%202025.pdf?hsLang=en |
| NCS-BA | National Careers Service (England), Business analyst job profile | https://nationalcareers.service.gov.uk/job-profiles/business-analyst |
| SE-ST0117 | Skills England, IS business analyst apprenticeship standard ST0117 (version 1.0, updated 30 December 2022) | https://skillsengland.education.gov.uk/apprenticeships/st0117-v1-0 |
| MIAGE | Réseau MIAGE (French universities' network of MIAGE degrees), home page | https://www.miage.fr/ |
| MW-UK-NMW | GOV.UK, ``National Minimum Wage and National Living Wage rates'' | https://www.gov.uk/national-minimum-wage-rates |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| itba:fr-g-0 | Business analyst, Paris region, fixed gross, 0--2 years (2026) | 40000--45000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:fr-g-2 | Same, 2--5 years | 45000--50000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:fr-g-5 | Same, 5--10 years (10--15+ years: over 65,000) | 50000--65000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:fr-g-next | Paris region, fixed gross, 2026, 0--2 / 2--5 / 5--10 / 10--15+ years (thousand EUR): product owner 40--45 / 45--55 / 55--70 / 70--90; chef de projet applicatif 45--50 / 50--65 / 60--75 / 75--90; PMO 45--55 / 55--65 / 65--80 / over 80; architecte d'entreprise 75--85 / 85--95 / 95--110 / over 110 | 40000--110000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:es-g-1 | Business analyst, Spain, 1--3 years, 2026 (bonus 10--15 \%) | 30000--45000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| itba:es-g-4 | Same, 4--7 years | 45000--55000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| itba:es-g-8 | Same, 8 years or more | 55000--75000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| itba:es-g-next | Spain, 2026, 1--3 / 4--7 / 8+ years (thousand EUR): product owner 30--45 / 45--65 / 65--75; product manager 40--55 / 55--75 / 75--90; project manager 40--55 / 55--70 / 70--80 | 30000--90000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| itba:pt-r-next | Portugal, gross annual salary, full-time employees, 2025, under 3 / 3--6 / over 6 years: product owner or product manager 28,333 / 43,750 / 61,667; project manager 26,339 / 30,000 / 49,698 (self-reported survey) | 26339--61667 | EUR a year | PT-LJ-2025 | 2026-12-12 |
| itba:uk-ncs | UK (England), business analyst: starter salary 23,000; experienced 55,000; 37 to 39 hours a week, evenings occasionally; office or a client's business | 23000 | GBP a year | NCS-BA | 2026-12-12 |
| itba:uk-est-0 | Estimate, United Kingdom 0 years: starting pay of the careers service (itba:uk-ncs, 23,000) raised where it lies below a full-time year at the legal minimum of 2026 (indpay:uk-floor, 24,780) | 24780 | GBP a year | NCS-BA; MW-UK-NMW | 2026-12-27 |
| itba:uk-ncs-exp | Same: experienced salary | 55000 | GBP a year | NCS-BA | 2026-12-12 |
| itba:uk-ncs-tasks | Same, tasks: learn what the business needs from managers; document what the business does and how; analyse and suggest changes; explain effects, costs, benefits and risks; organise testing and quality checks; support staff through the change | 6 | tasks | NCS-BA | 2026-12-12 |
| itba:uk-ncs-route | Same, routes: any degree teaching analytical skills, preferred business information systems, business management, computing, computer science (usually 2--3 A levels); business analyst level 4 higher apprenticeship; project manager level 6 degree apprenticeship; direct entry with several years in project management, consulting or IT; professional body BCS, The Chartered Institute for IT | 3 | routes | NCS-BA | 2026-12-12 |
| itba:uk-ncs-prog | Same, progression: business project manager, consultant, other industries, own company, freelance work | 5 | moves named | NCS-BA | 2026-12-12 |
| itba:uk-st0117 | England, IS business analyst apprenticeship (ST0117), level 4: typical duration 18 months, excluding the assessment; maximum funding 18,000 GBP; entry set by employers (typically A levels or a level 3 apprenticeship); job titles IT business analyst, business systems analyst, requirements analyst, business process analyst; v1.0 retired, v1.2 approved, a revised version from 13 April 2027 | 18; 18000 | months; GBP | SE-ST0117 | 2026-12-12 |
| itba:uk-st0117-occ | Same, occupation: advisory role that challenges how organisations deliver information-systems change: investigates business problems before projects start, models business processes, documents requirements, recommends solutions, supports acceptance testing | 5 | duties | SE-ST0117 | 2026-12-12 |
| itba:fr-miage | France, MIAGE: degrees (licence, bac+3, and master, bac+5) in digital sciences and management, in a network of 21 universities; jobs named include business analyst, project manager, consultant, data analyst, developer | 21 | universities | MIAGE | 2026-12-12 |
| itba:uk-ashe | UK, ASHE 2025 Table 14, SOC 2020 2133 IT business analysts, architects and systems designers, full-time employee jobs: median gross annual pay (p10 35,537, 161 thousand jobs) | 60380 | GBP a year | ONS-ASHE-T14 | 2026-12-12 |
| itba:uk-ashe-age | UK, ASHE 2025 Table 20, SOC 2020 group 21, full-time median gross annual pay by age: 18-21 24,075, 22-29 38,796, 30-39 52,176, 40-49 57,735; all ages 52,541 (Table 14) | 24075--52176 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| itba:uk-est-ashe | Estimate, UK: the occupation median (itba:uk-ashe) times its group's age-band median over the all-ages median, read linearly between band midpoints (22-29 at age 26, 30-39 at 35) and held at the 22-29 value below 26; the 18-21 band, which counts apprentices, is left out; work as a qualified worker assumed to start at about 22, so entry is age 22, 2-3 years 24.5, 5 years 27, 10 years 32: entry 44,580, 2-3 years 44,580, 5 years 46,290, 10 years 54,840 | 44580--54840 | GBP a year | ONS-ASHE-T20 | 2026-12-12 |
| itba:nl-cbs | Netherlands, CBS 86355, BRC 0813 Systeemanalisten en ICT-adviseur..., 2025: gross hourly pay P25 30.4, median 39.4, P75 48.2 (special payments such as the 8 % holiday allowance excluded); 155 thousand employees | 39.4 | EUR an hour | CBS-86355 | 2026-12-12 |
| itba:nl-est-cbs | Estimate, Netherlands, 10 years: the occupation's 2025 median hourly pay over all ages (itba:nl-cbs) standing for 10 years, times 2,080 hours (40 a week); the holiday allowance is not added | 39.4 | EUR an hour | CBS-86355 | 2026-12-12 |
| itba:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 3100--4250 | EUR a month | MP-FR-TECH | 2026-12-12 |
| itba:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (itba:fr-g-2 mid 47.5 / act:fr-g-dev mid 53.5 = 0.8879), rounded to three significant figures | 3240--4440 | EUR a month | MP-FR-TECH | 2026-12-12 |
| itba:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures | 3880--5280 | EUR a month | MP-FR-TECH | 2026-12-12 |
| itba:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 64400--80500 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 28400--28400 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:pt-est-2-3 | Estimate (E): itba:pt-est-0 taken as under 3 years, because the developer figure behind it is one for all the first three years | 28400--28400 | EUR a year | MP-FR-TECH | 2026-12-27 |
| itba:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures | 34100--34100 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 48400--48400 | EUR a year | MP-FR-TECH | 2026-12-12 |
| itba:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (itba:fr-g-2 mid 47.5 / act:fr-g-dev mid 53.5 = 0.8879), rounded to three significant figures | 444000--977000 | INR a year | MP-FR-TECH | 2026-12-12 |
| itba:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures | 852000--1700000 | INR a year | MP-FR-TECH | 2026-12-12 |
| itba:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 2210000--2980000 | INR a year | MP-FR-TECH | 2026-12-12 |
| itba:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 4620000--7390000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| itba:id-est-2-3 | Estimate (E): itba:id-est-0 taken as under 3 years, because the developer figure behind it is one for all the first three years | 4620000--7390000 | IDR a month | MP-FR-TECH | 2026-12-27 |
| itba:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures | 8520000--15300000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| itba:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 15300000--29800000 | IDR a month | MP-FR-TECH | 2026-12-12 |
| itba:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 11100--16600 | SAR a month | MP-FR-TECH | 2026-12-12 |
| itba:sa-est-2-3 | Estimate (E): itba:sa-est-0 taken as under 3 years, because the developer figure behind it is one for all the first three years | 11100--16600 | SAR a month | MP-FR-TECH | 2026-12-27 |
| itba:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures | 15300--23900 | SAR a month | MP-FR-TECH | 2026-12-12 |
| itba:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000 a year) $\times$ (itba:es-g-1 mid 37.5 / dev:es-g-2 mid 32.5 = 1.1538), rounded to three significant figures | 23100--34600 | EUR a year | ES-MP-2026 | 2026-12-12 |
| itba:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of computer systems analysts (uscomp:csa) | 67340 | USD a year | US-ONET-WAGES | 2026-12-27 |
| itba:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of computer systems analysts (uscomp:csa) | 82860 | USD a year | US-ONET-WAGES | 2026-12-27 |
| itba:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of computer systems analysts (uscomp:csa) | 105850 | USD a year | US-ONET-WAGES | 2026-12-27 |
| itba:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of computer systems analysts (uscomp:csa) | 134110 | USD a year | US-ONET-WAGES | 2026-12-27 |
| itba:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 3230--5220 | BRL a month | MP-FR-TECH | 2026-12-27 |
| itba:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) $\times$ (itba:fr-g-2 mid 47.5 / act:fr-g-dev mid 53.5 = 0.8879), rounded to three significant figures | 5020--12600 | BRL a month | MP-FR-TECH | 2026-12-27 |
| itba:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519), rounded to three significant figures; under the 2--3-year figure, which is printed for both points (itba:br-est-2-3) | 5020--12600 | BRL a month | MP-FR-TECH | 2026-12-27 |
| itba:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 12100--16600 | BRL a month | MP-FR-TECH | 2026-12-27 |
| itba:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) $\times$ (itba:fr-g-0 mid 42.5 / act:fr-g-dev mid 46 = 0.9239), rounded to three significant figures | 362000--796000 | INR a year | MP-FR-TECH | 2026-12-27 |
| itba:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) $\times$ (itba:fr-g-5 mid 57.5 / act:fr-g-dev mid 67.5 = 0.8519; the 5--10 years band, as the guide gives only a floor after 10 years), rounded to three significant figures | 19400--30200 | SAR a month | MP-FR-TECH | 2026-12-27 |
