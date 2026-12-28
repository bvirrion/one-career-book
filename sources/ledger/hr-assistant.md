# Ledger: HR assistant (Book 10, half A)

Shared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.

## Sources

| key | source | URL |
|---|---|---|
| BR-EMP-AURH | Empregos.com.br, Salários, Auxiliar de Recursos Humanos (August 2026) | https://www.empregos.com.br/salario/auxiliar-de-recursos-humanos |
| US-ONET-4161 | O*NET OnLine, 43-4161.00 Human Resources Assistants, Except Payroll and Timekeeping (updated 2026) | https://www.onetonline.org/link/details/43-4161.00 |
| UK-SOC2020 | Office for National Statistics, SOC 2020 volume 1, unit group 4136 | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups/soc2020volume1structureanddescriptionofunitgroups20260827.pdf |
| TODOFP-AF | TodoFP, Ministerio de Educación, Técnico Superior en Administración y Finanzas | https://www.todofp.es/que-estudiar/familias-profesionales/administracion-gestion/administracion-finanzas.html |
| UK-NCS-HRO | National Careers Service (England), Human resources officer | https://nationalcareers.service.gov.uk/job-profiles/human-resources-officer |
| RNCP-41366 | France compétences, RNCP41366, Titre professionnel Assistant ressources humaines | https://www.francecompetences.fr/recherche/rncp/41366/ |
| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| hrass:us-tasks | United States, tasks: personnel files, absences and end of contract; explains rules and benefits; orientation of new employees; gives information only to authorised persons and bodies, such as credit bureaus; reports; applications, references, first interviews; tells applicants of acceptance or refusal; job notices; badges and identity cards | text | text | US-ONET-4161 | 2026-12-23 |
| hrass:us-titles | United States, titles: HR administrative assistant, HR assistant, HR associate, personnel clerk | text | text | US-ONET-4161 | 2026-12-23 |
| hrass:us-mail | United States: e-mail every day; telephone every day; face to face every day | 100; 93; 73 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-exact | United States: exactness extremely important; very important | 76; 19 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-week | United States: a week of more than 40 hours; 40 hours | 50; 47 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-time | United States: time pressure every day; every week | 52; 30 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-conf | United States: conflicts every day; every week; angry people every week | 38; 30; 41 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-same | United States: repeating the same tasks extremely important; very important | 60; 28 | % of workers | US-ONET-4161 | 2026-12-23 |
| hrass:us-edu | United States, education asked of a new hire: bachelor's; two-year degree; high school diploma | 34; 27; 21 | % of answers | US-ONET-4161 | 2026-12-23 |
| hrass:us-n | United States, jobs in 2025: HR assistants | 96500 | jobs | US-ONET-4161 | 2026-12-23 |
| hrass:fr-est | France: legal minimum at entry (minw:fr-smic), then qualified employees of personnel and legal services (bizapay:fr-543e), ages 23--26, 27--30, 31--34; the band at 19--22 lies under the legal minimum and is not used | 22768.20; 30000--34999 | EUR a year | B10-SHARED | 2026-12-23 |
| hrass:es-est | Spain, Madrid agreement: level 8 (bizapay:es-ofi8), level 6 after three years (bizapay:es-ofi6), plus 4 % after four and 8 % after eight years (bizapay:es-ofi-up): 17,697.40 x 1.04; x 1.08 | 17201.10; 17697.40; 18405.30; 19113.19 | EUR a year | B10-SHARED | 2026-12-23 |
| hrass:pt-est | Portugal, técnico administrativo, level 6 (bizapay:pt-l6), 1,065, plus one supplement of 28.80 at five years and three at ten (bizapay:pt-sen) | 1065; 1065; 1093.80; 1151.40 | EUR a month | B10-SHARED | 2026-12-23 |
| hrass:id-est | Estimate, Indonesia: HR assistant 3 to 7 million (bizapay:id-kk-hra) and HR staff with under a year 4.5 to 6 (bizapay:id-kk-hrd), raised to the minimum wage of Jakarta (minw:id-ump); from five years HR staff with two to four years, 7 to 10 | 5729876--6000000; 5729876--7000000; 7000000--10000000 | IDR a month | B10-SHARED | 2026-12-23 |
| hrass:sa-est | Estimate, Saudi Arabia: grade 5 of the general civil-service scale, one step a year (scipay:sa-g5, 5,240 and 265 a year), then the least pay and the median of an HR specialist with three to seven years (bizapay:sa-zen-hrs) | 5240; 5905; 7000; 7000--10000 | SAR a month | B10-SHARED | 2026-12-23 |
| hrass:uk-less | Derived, United Kingdom 2025: median of HR officers 35,254.50 (bizapay:uk-3571) over that of HR administrative staff 26,874.00 (bizapay:uk-4136) = 1.31 | 1.31 | ratio | B10-SHARED | 2026-12-23 |
| hrass:uk-soc | United Kingdom, SOC 4136: job advertisements, application forms, interviews and papers for the panel, training courses and placements, HR records; no formal academic entry requirement, some employers ask for a degree; certificates of the professional institute; titles HR administrator, personnel clerk, training administrator, course administrator | text | text | UK-SOC2020 | 2026-12-23 |
| hrass:uk-home | England, human resources officer: works in an office, from home or remotely; keeps confidential employee records | text | text | UK-NCS-HRO | 2026-12-23 |
| hrass:uk-skills | England, human resources officer, skills: administration, detail, written communication, sensitivity and understanding, employment law, working with others | text | text | UK-NCS-HRO | 2026-12-23 |
| hrass:uk-next | England, human resources officer, next steps: HR manager through part-time training or an apprenticeship; specialist in policy, training or dispute mediation; own consultancy for recruitment and advice; from a smaller organisation to a larger public, private or voluntary one | text | text | UK-NCS-HRO | 2026-12-23 |
| hrass:fr-half | France, titre professionnel Assistant ressources humaines: two blocks of skills, operations of human resource management and contribution to its development | 2 | blocks | RNCP-41366 | 2026-12-23 |
| hrass:es-af-hr | Spain, Técnico Superior en Administración y Finanzas: subjects among others human resource management; human resources and corporate social responsibility; accounts and tax; professional English; HR administrator among the jobs | text | text | TODOFP-AF | 2026-12-23 |
| hrass:uk-est | Estimate, United Kingdom: pay of human resources administrators by share of workers (bizapay:uk-4136), placed by bizapay:place; the legal minimum of April 2026 (hosp:uk-nlw-year) where it is higher | 24784.5; 24869.5; 26874; 31856.7 | GBP a year | B10-SHARED | 2026-12-24 |
| hrass:br-emp | Brazil, job board's pay guide, auxiliar de recursos humanos, pay a month: junior, 0--2 years; pleno, 2--5; senior, 5 years or more; median of all | 1518--1771; 1771--2848; 2848--3719; 2211 | BRL a month | BR-EMP-AURH | 2026-12-24 |
