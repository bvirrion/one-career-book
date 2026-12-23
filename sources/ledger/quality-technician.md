# Ledger --- Quality technician (prefix `qtech`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the quality technician); Nuclep; HAL operators with an engineering diploma;
the Indonesian civil service with the allowance of the goods quality tester (penguji mutu barang); the national wages of the wide group 19-4099 (United States); ASHE 3115.
Shared rows used: `indpay`, `elec`, `minw`, `scipay` (Indonesian civil-service pay), `qinsp` (careers service page on quality control).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS474C | INSEE, PCS 2003, unit 474c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/474c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 19-4099, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/19-4099.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-HAL | HAL Nashik, operators on tenure basis, December 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| FR-RNCP41810 | France compétences, RNCP41810, CQP Technicien contrôle qualité en production | https://www.francecompetences.fr/recherche/rncp/41810/ |
| FR-RNCP41610 | France compétences, RNCP41610, BUT Qualité, logistique industrielle et organisation: Qualité et management intégré | https://www.francecompetences.fr/recherche/rncp/41610/ |
| PT-MT-TQ | Mentores e Tutores, training plan Técnico/a da Qualidade, level 4, July 2025 | https://www.mentoresetutores.org/wp-content/uploads/2025/07/1.Tecnicoa-da-Qualidade.pdf |
| PT-AIM10-Q | Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| BR-IFRS-Q | Instituto Federal do Rio Grande do Sul, Rolante, course plan Técnico em Qualidade, 2016 | https://ifrs.edu.br/rolante/wp-content/uploads/sites/14/2018/11/2016425143344294ppc_tecnico_em_qualidade.pdf |
| ID-PP103 | Presidential Regulation 103 of 2017, allowance of the goods quality tester, copy of the Ministry of Defence | https://www.kemhan.go.id/itjen/wp-content/uploads/2018/10/ps103-2017.pdf |
| US-OPM-1910 | Office of Personnel Management, position classification standard for Quality Assurance, GS-1910, March 1983 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/1900/gs1910.pdf |
| US-ONET-QA | O*NET OnLine, Quality Control Analysts 19-4099.01 | https://www.onetonline.org/link/details/19-4099.01 |
| UK-SE-0853 | Skills England, ST0853, Quality practitioner, level 4 | https://skillsengland.education.gov.uk/apprenticeships/st0853-v1-0 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| qtech:fr-pcs | France, INSEE's list of trades for unit 474C (technicians for production and quality control in mechanics and metalwork) names: Technicien de contrôle-qualité en mécanique, travail des métaux | 474C | unit | INSEE-PCS474C | 2026-12-23 |
| qtech:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 474C technicians for production and quality control in mechanics and metalwork, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qtech:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (qtech:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qtech:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (qtech:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qtech:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (qtech:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qtech:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (qtech:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qtech:us-oes | United States, wages of the group of other life, physical and social science technicians, quality control analysts among them (SOC 19-4099), May 2025: P10 39,000, P25 48,030, median 62,280, P75 79,780, P90 102,690 | 62280 | USD a year | ONET-W | 2026-12-23 |
| qtech:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (qtech:us-oes) | 39000 | USD a year | ONET-W | 2026-12-23 |
| qtech:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (qtech:us-oes) | 48030 | USD a year | ONET-W | 2026-12-23 |
| qtech:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (qtech:us-oes) | 55160 | USD a year | ONET-W | 2026-12-23 |
| qtech:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (qtech:us-oes) | 62280 | USD a year | ONET-W | 2026-12-23 |
| qtech:in-est-2-3 | Estimate, India, 2--3 years: the first step (qtech:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 508,116 x 1.03^2.5 | 547090 | INR a year | IP-IN-HAL | 2026-12-22 |
| qtech:in-est-5 | Estimate, India, 5 years: the first step (qtech:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 508,116 x 1.03^5 | 589050 | INR a year | IP-IN-HAL | 2026-12-22 |
| qtech:in-est-10 | Estimate, India, 10 years: the first step (qtech:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 508,116 x 1.03^10 | 682870 | INR a year | IP-IN-HAL | 2026-12-22 |
| qtech:fr-place | France, national metalworking agreement: a quality technician placed in class 5 at entry, 6 after two years, 7 after five, 8 to 9 after ten, assumed by this book | 5--9 | classes | IP-FR-MET | 2026-12-22 |
| qtech:nl-place | Netherlands, metal and engineering agreement: a quality technician placed in group F, up to the top step of group G after ten years, assumed by this book | F / G | groups | IP-NL-MT | 2026-12-22 |
| qtech:es-place | Spain, Madrid metal agreement: group 5 at entry, 4 after two years, 4 to 3 after five, 3 after ten, assumed by this book | 5 / 4 / 3 | groups | IP-ES-MET | 2026-12-22 |
| qtech:br-place | Brazil, Nuclep: technical work in quality control and assurance starts in category G, asked with four years of experience; the young technician placed in D, then F, is an assumption of this book; category I after nine years plans the work and guides others | D / F / G / I | categories | IP-BR-NUCP | 2026-12-22 |
| qtech:in-hal-y | India, derived: HAL operator D6, with an engineering diploma, on induction, a year: 23,000 x (1 + 59.1 % industrial dearness allowance (indpay:in-ida) + 25 % allowances (indpay:in-hal)) x 12 | 508116 | INR a year | IP-IN-HAL | 2026-12-22 |
| qtech:fr-job | France, quality control technician in production: sets up and runs the control system of a production of parts; coordinates the checks and keeps time, volume and cost in view; works with everyone in the process | 1 | description | FR-RNCP41810 | 2026-12-22 |
| qtech:fr-tasks | France, same sheet: prepares the control plans, writes procedures and instructions, chooses the instruments, organises the operators' own checks, follows the training of operators, setters and inspectors, documents the calibration chain, records drifts and uncertainties | 7 | skills | FR-RNCP41810 | 2026-12-22 |
| qtech:fr-where | France, same sheet: every sector (cars, aircraft, food, medical, chemistry, services); posts: quality technician, process quality technician, quality and methods technician, internal auditor; no regulation of the work | 1 | list | FR-RNCP41810 | 2026-12-22 |
| qtech:fr-in | France, same sheet: level 5; entry after a test of skills, or with a certificate of the level below, or after experience; assessed at work, by a report before a panel, and by the firm; 4 people certified in 2024 | 5 / 4 | level / people | FR-RNCP41810 | 2026-12-22 |
| qtech:fr-but | France, BUT in quality, industrial logistics and organisation, path quality and integrated management: first posts supplier quality technician, quality inspection technician and metrologist, continuous improvement technician; after 2 or 3 years quality manager, auditor, safety and environment officer | 2--3 | years | FR-RNCP41610 | 2026-12-22 |
| qtech:pt-post | Portugal, metalworking agreement: the quality technician (técnico de qualidade) organises the procedures that guarantee the quality of raw materials, half-finished and finished products, and takes part in improving methods and machines; grades 5 to 6 | 5--6 | grades | PT-AIM10-Q | 2026-12-22 |
| qtech:pt-course | Portugal, adult course Técnico/a da Qualidade, level 4: 1,200 hours of technical training, 1,468 in all; for people aged by law, employed or not, with 12 years of school; metrology and calibration, audits, statistical process control, failure mode and effects analysis, cost of quality, technical drawing, mechanical tests, chemistry; fully funded | 1200 / 1468 | hours | PT-MT-TQ | 2026-12-22 |
| qtech:br-course | Brazil, Federal Institute of Rio Grande do Sul in Rolante, Técnico em Qualidade: 1,000 hours in at least 18 months, in the evening, after upper secondary school; 35 places a year | 1000 / 35 | hours / places | BR-IFRS-Q | 2026-12-22 |
| qtech:br-job | Brazil, same course plan, from the national catalogue: helps to write manuals, procedures and reports, records quality control, carries out internal audits and follows external ones, finds what does not conform, its causes, corrective and preventive action; firms, public bodies, consulting | 1 | description | BR-IFRS-Q | 2026-12-22 |
| qtech:id-pmb | Indonesia, civil servants who test the quality of goods (penguji mutu barang), allowance a month: first level 300,000; skilled 360,000; advanced 540,000; supervising 960,000; expert levels 540,000 to 1,260,000 | 300000--1260000 | IDR a month | ID-PP103 | 2026-12-22 |
| qtech:us-def | United States, federal quality assurance standard: inspection by test or measurement is only one of the techniques; its results show whether the procedures work and where the process is weak; the inspector decides on the product, the quality assurance specialist prevents defects | 1 | rule | US-OPM-1910 | 2026-12-22 |
| qtech:us-tasks | United States, same standard, workshops and shipyards: takes part in plans for quality, finds the features that are critical, provides inspection procedures, audits products and processes, uses sampling, investigates customer complaints, watches the accuracy of test equipment, decides with others what happens to nonconforming material, analyses data for bad trends | 10 | functions | US-OPM-1910 | 2026-12-22 |
| qtech:us-grade | United States, same standard: grade 5 is the typical trainee; the full level starts at grade 9, and reviewers saw it at grade 11 | 5 / 9 / 11 | grades | US-OPM-1910 | 2026-12-22 |
| qtech:us-ctx | United States, quality control analysts: safety equipment every day 92; indoors in climate-controlled rooms every day 77; contaminants every day 64; hazardous conditions every day 59; noise every day 59; time pressure every day 32 | 92 / 77 / 64 / 59 / 59 / 32 | % | US-ONET-QA | 2026-12-22 |
| qtech:us-exact | United States, same group: exactness extremely important 85, very important 15; constant contact with others 61; an error would be extremely serious 42 | 85 / 15 / 61 / 42 | % | US-ONET-QA | 2026-12-22 |
| qtech:us-week | United States, same group: more than 40 hours a week 64, 40 hours 36 | 64 / 36 | % | US-ONET-QA | 2026-12-22 |
| qtech:us-entry | United States, same group: a new hire needs a high-school diploma in 38 % of the answers, a bachelor's degree in 28 %, a certificate in 10 % | 38 / 28 / 10 | % | US-ONET-QA | 2026-12-22 |
| qtech:us-emp | United States, same group: 89,500 employees in 2025, average growth to 2035, 11,200 openings a year | 89500 / 11200 | employees / openings | US-ONET-QA | 2026-12-22 |
| qtech:uk-std | England, Quality practitioner, level 4: four parts, planning, assurance (audits), control (inspections), continuous improvement; works with engineering, purchasing, manufacturing, customers, suppliers and certification bodies; typically 14 months before the final assessment | 4 / 14 | parts / months | UK-SE-0853 | 2026-12-22 |
| qtech:uk-day | England, same standard: a typical day has internal meetings on quality figures and audit findings, audits or inspections, visits, and planning with people from other departments; targets such as right first time | 1 | description | UK-SE-0853 | 2026-12-22 |
| qtech:uk-nc | England, same standard: finds, investigates and contains what does not conform and advises how to stop it coming back; guides others; helps new products by naming their risks | 3 | duties | UK-SE-0853 | 2026-12-22 |
| qtech:uk-titles | England, same standard, job titles: quality officer, quality assurance officer, quality engineer, project quality engineer, supplier quality engineer | 5 | titles | UK-SE-0853 | 2026-12-22 |
| qtech:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3115 Quality assurance technicians, full-time employee jobs, gross annual pay: P10 25,494.1; P25 28,261.6; median 33,974.2; P75 42,383.4; P80 44,415.2 | 33974.2 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qtech:uk-est-0 | Estimate, United Kingdom, entry: the tenth percentile of quality assurance technicians (qtech:uk-ashe) | 25494.1 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qtech:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the same group (qtech:uk-ashe) | 28261.6 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qtech:uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (qtech:uk-ashe) | 33974.2 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qtech:uk-est-10 | Estimate, United Kingdom, 10 years: the third quartile of the same group (qtech:uk-ashe) | 42383.4 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
