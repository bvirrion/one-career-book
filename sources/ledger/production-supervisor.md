# Ledger --- Production supervisor (prefix `prsup`), Book 2, written 2026-12-22

Pay: posts named in agreements where they exist (Dutch plastics, Portuguese chemicals, two Brazilian furniture agreements, the
Spanish chemical agreement's group for people who lead a shift), an Indian public notice, and the national tables. The years are years as a
supervisor. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `plineop` (the medians of supervisors).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-1011, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-1011.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ES-QUIG | XXI Convenio general de la industria química, group definitions (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-PT-QUI | Governo Regional da Madeira, CCT APQuímica 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-SPM | Currency Note Press, Nashik (SPMCIL), detailed advertisement for various posts, April 2026 | https://cnpnashik.spmcil.com/wp-content/uploads/2026/04/Detailed-Advt.-for-Recruitment-of-Various-Posts-CNP.pdf |
| US-ONET-SUP | O*NET OnLine, First-Line Supervisors of Production and Operating Workers 51-1011.00 | https://www.onetonline.org/link/details/51-1011.00 |
| FR-RNCP38786 | France compétences, RNCP38786, CQP Responsable d'équipe | https://www.francecompetences.fr/recherche/rncp/38786 |
| FR-RNCP40398 | France compétences, RNCP40398, CQP Animateur d'équipe autonome de production industrielle | https://www.francecompetences.fr/recherche/rncp/40398 |
| NL-SBB-LTA | SBB, certificate supplement Leidinggevende team/afdeling/project, crebo 25228 | https://s-bb.nl/media/aftn5i04/leidinggevende-team-afdeling-project-25228-1617-nl-apr2016.pdf |
| NL-SBB-TL | SBB, certificate supplement Technisch Leidinggevende | https://s-bb.nl/doc/pdf/1005319/nl-NL |
| ES-RD1687 | Real Decreto 1687/2007, título de Técnico Superior en Programación de la Producción en Fabricación Mecánica | https://www.boe.es/eli/es/rd/2007/12/14/1687 |
| BR-UNESPAR | Universidade Estadual do Paraná, project of the technology degree in production management, Loanda, 2024 | https://prograd.unespar.edu.br/assuntos/graduacao/cursos/apucarana/ppc/ppc-curso-de-tecnologo-em-gestao-da-producao-industrial_loanda.pdf |
| ID-POLBAN | Politeknik Negeri Bandung, profile of the three-year diploma in mechanical engineering | https://www.polban.ac.id/upload/profil/D3_Teknik_Mesin_POLBAN.pdf |
| US-MCHENRY | McHenry County College, Industrial Supervision Certificate | https://www.mchenry.edu/industrialsupervision/ |
| UK-ST0695 | Skills England, ST0695 Process leader, version 1.1 | https://skillsengland.education.gov.uk/apprenticeships/st0695-v1-1 |
| UK-HSE-SUP | HSE, human factors: supervision | https://www.hse.gov.uk/humanfactors/topics/supervision.htm |
| UK-HSE-FAT | HSE, human factors: fatigue | https://www.hse.gov.uk/humanfactors/topics/fatigue.htm |
| IP-NL-KRLI-FNV | FNV, cao Kunststof-, Rubber- en Lijmindustrie 2025--2026 (scales, reference posts, shift allowances; as read for `indpay`) | https://www.fnv.nl/ (see sources/ledger/study-industrial-pay.md) |
| IP-NL-KRLI-CNV | CNV, Cao KRLI definitief (scales raised by 2.5 % from 1 September 2026; as read for `indpay`) | https://www.cnv.nl/ (see sources/ledger/study-industrial-pay.md) |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| prsup:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 484A Agents de maîtrise en fabrication : agroalimentaire, chimie, plasturgie, pharmacie, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; 35-38 40 000 à 49 999 euros; 39-42 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prsup:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (prsup:fr-bts), work taken to start at about 29, the post being reached after about nine years of work, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prsup:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (prsup:fr-bts), work taken to start at about 29, the post being reached after about nine years of work, age group ages 31--34 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prsup:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (prsup:fr-bts), work taken to start at about 29, the post being reached after about nine years of work, age group ages 31--34 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prsup:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (prsup:fr-bts), work taken to start at about 29, the post being reached after about nine years of work, age group ages 39--42 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prsup:us-oes | United States, wages of First-Line Supervisors of Production and Operating Workers (SOC 51-1011), May 2025: P10 47,130, P25 58,630, median 74,450, P75 91,680, P90 108,750 | 74450 | USD a year | ONET-W | 2026-12-22 |
| prsup:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (prsup:us-oes) | 47130 | USD a year | ONET-W | 2026-12-22 |
| prsup:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (prsup:us-oes) | 58630 | USD a year | ONET-W | 2026-12-22 |
| prsup:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (prsup:us-oes) | 66540 | USD a year | ONET-W | 2026-12-22 |
| prsup:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (prsup:us-oes) | 74450 | USD a year | ONET-W | 2026-12-22 |
| prsup:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8160 Production, factory and assembly supervisors, full-time employee jobs (23.0 thousand): gross annual pay, P10 26,204, P25 30,015, median 36,203, P75 46,104 | 36203 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prsup:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (prsup:uk-ashe) | 26200 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prsup:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (prsup:uk-ashe) | 30010 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prsup:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (prsup:uk-ashe) | 33110 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prsup:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (prsup:uk-ashe) | 36200 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prsup:br-est-5 | Estimate, Brazil, 5 years: the entry range (indpay:br-pr-mov, indpay:br-sc-mov) times one grade of 3 % (indpay:br-imb-step): 3,427.60 x 1.03; 3,547.56 x 1.03 | 3530.43--3653.99 | BRL a month | IP-BR-IMB | 2026-12-22 |
| prsup:br-est-10 | Estimate, Brazil, 10 years: the entry range (indpay:br-pr-mov, indpay:br-sc-mov) times two grades of 3 % (indpay:br-imb-step): 3,427.60 x 1.0609; 3,547.56 x 1.0609 | 3636.34--3763.61 | BRL a month | IP-BR-IMB | 2026-12-22 |
| prsup:in-est-2-3 | Estimate, India, 2--3 years: the first step (prsup:in-s1-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 526,939 x 1.03^2.5 | 567350 | INR a year | IP-IN-SPM | 2026-12-22 |
| prsup:in-est-5 | Estimate, India, 5 years: the first step (prsup:in-s1-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 526,939 x 1.03^5 | 610870 | INR a year | IP-IN-SPM | 2026-12-22 |
| prsup:in-est-10 | Estimate, India, 10 years: the first step (prsup:in-s1-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 526,939 x 1.03^10 | 708160 | INR a year | IP-IN-SPM | 2026-12-22 |
| prsup:nl-h | Netherlands, plastics, rubber and glue agreement, September 2026, group H, steps 0 to 8: 3,143.02; 3,203.61; 3,261.07; 3,326.27; 3,385.31; 3,445.07; 3,500.22; 3,563.85; 3,621.31 | 3143.02--3621.31 | EUR a month | IP-NL-KRLI-FNV; IP-NL-KRLI-CNV | 2026-12-27 |
| prsup:nl-i | Netherlands, same agreement: shift leader of a foam works, team leader of film extrusion and head of production in the next group, I | 1 | group | IP-NL-KRLI-FNV | 2026-12-27 |
| prsup:nl-shift | Netherlands, same agreement, shift allowance: two crews 13; three crews 21; four crews 23; five crews 28 | 13--28 | % | IP-NL-KRLI-FNV | 2026-12-27 |
| prsup:nl-lta | Netherlands, mbo level 4 Leidinggevende team/afdeling/project: plans and shares out the work, guides staff, follows progress, keeps records, advises on staff needs, hiring and appraisal; usually a leader who also works at the job | 4 | level | NL-SBB-LTA | 2026-12-22 |
| prsup:nl-tl | Netherlands, mbo level 4 Technisch Leidinggevende: the same direct leadership, plus ordering materials, arranging preventive maintenance and the final check; metal, electrical, wood and furniture work among its fields | 4 | level | NL-SBB-TL | 2026-12-22 |
| prsup:es-g5 | Spain, chemical industry agreement, group 5: coordinates and supervises similar tasks and orders the work of a group; examples: direct command of a group of tradespeople, responsibility for a shift or a production unit; upper-secondary schooling with experience or a higher vocational diploma | 5 | group | IP-ES-QUIG | 2026-12-22 |
| prsup:es-g6 | Spain, same agreement, group 6: supervises varied tasks; orders and supervises production in a small firm; university-level training of the first degree with practice | 6 | group | IP-ES-QUIG | 2026-12-22 |
| prsup:es-free | Spain, same agreement: posts of command or trust, such as those of overseers and foremen, are filled by the firm's free choice; other promotions follow an objective system | 1 | rule | IP-ES-QUIG | 2026-12-22 |
| prsup:es-ts | Spain, Técnico Superior en Programación de la Producción en Fabricación Mecánica: 2,000 hours; jobs listed include person in charge of machine operators in metalworking, of assemblers, of metal-processing plants, and production planner | 2000 | hours | ES-RD1687 | 2026-12-22 |
| prsup:pt-chef | Portugal, chemical industry agreement 2026, larger and smaller firms: head of level I 1,163 and 1,084; level II 1,090 and 1,022; level III 999 and 950 | 950--1163 | EUR a month | IP-PT-QUI | 2026-12-22 |
| prsup:pt-other | Portugal, same agreement: the foreman of the metal and electrical trades stands in group VI, 1,042 and 970; their team leader in group VII, 999 and 950 | 950--1042 | EUR a month | IP-PT-QUI | 2026-12-22 |
| prsup:pt-place | Portugal, same agreement: level III at entry, level II after five years, level I after ten, the years assumed by this book | 3 | levels | IP-PT-QUI | 2026-12-22 |
| prsup:br-unespar | Brazil, Universidade Estadual do Paraná, Loanda: technology degree in production management, 2,400 hours, evening classes, 40 places a year; the graduate plans and supervises production processes and coordinates work teams | 40 | places a year | BR-UNESPAR | 2026-12-22 |
| prsup:in-s1 | India, SPMCIL, April 2026: supervisors of level S-1, scale 27,600 to 95,910 a month; first-class full-time diploma in the engineering branch of the post, degrees also considered; age 18 to 30 | 27600--95910 | INR a month | IP-IN-SPM | 2026-12-22 |
| prsup:in-s1-y | India, derived: SPMCIL supervisor S-1, first step, a year: 27,600 x (1 + 59.1 % industrial dearness allowance (indpay:in-ida)) x 12, other allowances not counted | 526939 | INR a year | IP-IN-SPM | 2026-12-22 |
| prsup:in-test | India, same notice, test for supervisors in mechanical, air-conditioning and electrical work: 150 questions in 120 minutes, 105 on the trade, 25 on arithmetic, 20 on reasoning | 150 | questions | IP-IN-SPM | 2026-12-22 |
| prsup:in-duty | India, same notice, supervisors of the presses: daily planning to reach the production target, supervising the section's work, keeping its accounts in the firm's software, enforcing orders and conduct; day and night shift | 1 | list | IP-IN-SPM | 2026-12-22 |
| prsup:id-polban | Indonesia, Politeknik Negeri Bandung, three-year diploma in mechanical engineering: supervisor in manufacturing and in running and maintaining machines is the first profile named for graduates | 3 | diploma level | ID-POLBAN | 2026-12-22 |
| prsup:fr-resp | France, CQP Responsable d'équipe, level 5: leads operators and technicians day by day; answers for safety, quality, quantity, time and cost; places people by skill; adapts to absence, medical restrictions, stock-outs and breakdowns; evaluates and trains; runs improvement plans | 5 | level | FR-RNCP38786 | 2026-12-22 |
| prsup:fr-resp-in | France, same sheet: entry after a positioning on the skills of the certificate, with a certificate one level lower or after work experience; assessed at work | 1 | rule | FR-RNCP38786 | 2026-12-22 |
| prsup:fr-anim | France, CQP Animateur d'équipe autonome de production industrielle, level 4: orders the work of a sector, assigns people, brings in newcomers, reports problems, links operators and manager; entry with a level-3 certificate or experience | 4 | level | FR-RNCP40398 | 2026-12-22 |
| prsup:us-tasks | United States, supervisors of production: enforce safety rules, keep attendance records, inspect products and equipment, read production schedules, plan shifts and sequences, confer with other supervisors, train, resolve complaints, recommend hirings and promotions | 1 | list | US-ONET-SUP | 2026-12-22 |
| prsup:us-jobs | United States, supervisors of production, employees in 2025; growth to 2035 1 to 2 %, slower than average; openings a year 61,000 | 679900 | jobs | US-ONET-SUP | 2026-12-22 |
| prsup:us-edu | United States, same occupation: respondents who say a new hire needs a high-school diploma 33, some college without a degree 15, less than high school 14 | 33 / 15 / 14 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-week | United States, same occupation: work more than 40 hours a week 83, 40 hours 17 | 83 / 17 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-time | United States, same occupation: under time pressure every day | 69 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-noise | United States, same occupation: disturbing noise every day 72; dangerous equipment every day 59; contaminants every day 55 | 72 / 59 / 55 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-people | United States, same occupation: constant contact with others 90; unpleasant or angry people every day 29, once a week or more 35 | 90 / 29 / 35 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-resp | United States, same occupation: very high responsibility for the safety of others 51, high 41 | 51 / 41 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-stand | United States, same occupation: stand almost all the time 36, more than half the time 34 | 36 / 34 | % | US-ONET-SUP | 2026-12-22 |
| prsup:us-mch | United States, McHenry County College (Illinois), certificate in industrial supervision: 24 credit hours, 4,004 dollars for residents of the district; for a team leader or first-line supervisor | 4004 | USD | US-MCHENRY | 2026-12-22 |
| prsup:uk-pl | United Kingdom, Process leader apprenticeship, level 4: 24 months before the assessment, funding up to 11,000 pounds; directs production, manages budgets and resources, leads large teams, solves quality problems, recruits | 24 | months | UK-ST0695 | 2026-12-22 |
| prsup:uk-hse | Great Britain, regulator on supervision: planning and allocating work, making decisions, watching performance and compliance, leading, involving the workforce; problems come from unclear duties, heavy workload, too few resources, or the removal of supervisors | 1 | list | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-hse-sel | Great Britain, same page: choose people with skill in planning and communication, a thorough understanding of local hazards, and the experience and credibility to gain respect | 3 | criteria | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-hse-emerg | Great Britain, same page: many supervisors have a vital role in an emergency but are often poorly trained for it | 1 | finding | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-hse-team | Great Britain, same page: supervision may be shared by shift managers or by the members of a self-managed team | 1 | finding | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-night | Great Britain, regulator: accidents and injuries are more frequent on night shifts; the day sleep of night workers is often lighter; keeping to the working-time rules alone does not control fatigue | 1 | finding | UK-HSE-FAT | 2026-12-22 |
| prsup:fr-auth | France, CQP Responsable d'équipe: depending on the place of work the team leader may need the specific authorisations of the client's site | 1 | rule | FR-RNCP38786 | 2026-12-22 |
| prsup:fr-meet | France, same sheet: gives the team its figures for safety, quality, cost and time, and leads the team meetings | 1 | task | FR-RNCP38786 | 2026-12-22 |
| prsup:uk-link | Great Britain, regulator: the traditional supervisor is a crucial, final link between planning a job and its execution | 1 | statement | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-hse-own | Great Britain, same page: firms should check that all key supervisory functions are clearly defined and allocated, again before any change of organisation | 1 | advice to firms | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-major | Great Britain, same page: supervision is believed to have contributed to a number of major accidents, Texas City 2005 among them | 1 | finding | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-local | Great Britain, same page: supervisors influence compliance, training, staffing, workload, shift work and fatigue | 1 | finding | UK-HSE-SUP | 2026-12-22 |
| prsup:uk-law | United Kingdom, Process leader apprenticeship: employment law, employee rights and industrial relations are part of the knowledge taught | 1 | rule | UK-ST0695 | 2026-12-22 |
| prsup:uk-broad | United Kingdom, same standard: found in assembly, moulding, metal, chemicals, medicines, textiles, food and drink; the skills are broadly transferable to other manufacturing sectors | 1 | statement | UK-ST0695 | 2026-12-22 |
| prsup:br-entry | Brazil, same degree: entry after upper secondary, by the university's entrance examination or the national system SISU | 1 | rule | BR-UNESPAR | 2026-12-22 |
| prsup:in-syll | India, same notice, syllabus for printing supervisors: production planning and control, manpower handling, shift management, stock control, basic industrial laws and discipline | 1 | list | IP-IN-SPM | 2026-12-22 |
| prsup:pt-mech | Portugal, same agreement: the first-class mechanical fitter stands in group VIII, 955 and 942 | 942--955 | EUR a month | IP-PT-QUI | 2026-12-22 |
