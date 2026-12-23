# Ledger --- Paper mill operator (prefix `papop`), Book 2, written 2026-12-22

Pay: INSEE unit 626C (France), company agreement of the paper mill Schut (Netherlands), state agreement of pulp, paper and board 2026 (Spain), company agreement of The Navigator Company of November 2026 (Portugal), floor of the paper makers of Santa Catarina (Brazil), SPMCIL scale W-1, the company of the Security Paper Mill (India), sectoral minimum of Siak, Riau (Indonesia), Saudi class B, wage percentiles of 51-9196 (United States), ASHE 8131 (United Kingdom). Shared rows used: `indpay`, `indrt`, `elec`, `cheop`, `foodop`, `ltec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9196, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9196.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-IN-SPM | SPMCIL, notice of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IR-BR-FIC | Brazilian federal guide of short courses (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| PM-NL-SCHUT | FNV, Papierfabriek Schut, cao 1 July 2025 to 30 June 2027 | https://www.fnv.nl/getmedia/508b2e92-a700-4ef0-b767-e10831f35a57/782-papierfabriek-schut-cao-01-07-2025-tm-30-06-2027-v15062026.pdf?ext=.pdf |
| PM-ES-TAB | BOE-A-2026-5848, tablas salariales 2026, Convenio colectivo estatal del sector de pastas, papel y cartón | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5848 |
| PM-ES-CAO | BOE-A-2023-21041, Convenio colectivo estatal del sector de pastas, papel y cartón 2023--2025 | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2023-21041 |
| PM-PT-NVG | BTE 42/2026, Acordo de empresa, The Navigator Company and Fiequimetal | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte42_2026.pdf |
| PM-BR-FET | FETIESC, agreement of the paper workers of Santa Catarina, 11 December 2025 | https://fetiesc.org.br/2025/12/papeleiros-fecham-acordo-em-segunda-rodada-de-negociacao-coletiva-na-fetiesc/ |
| PM-IN-SPM21 | Security Paper Mill, notice no. 53 of February 2021 | https://www.spmcil.com/UploadDocument/SPM%20FINAL%20ADVERTISEMENT%20FOR%20WEBSITE.599e7fb8-a8a0-4a73-9984-aa9fed259a6b.pdf |
| PM-IN-SPM23 | Security Paper Mill, notice of September 2023 | https://spmnarmadapuram.spmcil.com/wp-content/uploads/2023/09/SPM-FINAL-ADVERTISEMENT-2023-24-1.pdf |
| PM-ID-SIAK | InfoPublik (government information portal), district of Siak, minimum wages 2026, January 2026 | https://infopublik.id/kategori/nusantara/954796/pemkab-siak-segera-terbitkan-se-pelaksanaan-umk-dan-umsk-2026 |
| PM-ID-27 | InfoPublik (government information portal), Riau minimum wages 2027 | https://infopublik.id/kategori/nusantara/998640/umk-riau-2027-resmi-ditetapkan-cek-gaji-minimum-di-12-kabupaten-dan-kota |
| PM-FR-CIDJ | CIDJ, Conducteur / Conductrice de machine à papier | https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-machine-a-papier |
| PM-UK-ST0296 | Skills England, apprenticeship standard ST0296 Papermaker (version 1.1, retired) | https://skillsengland.education.gov.uk/apprenticeships/st0296-v1-1 |
| PM-US-ONET | O*NET OnLine, Paper Goods Machine Setters, Operators, and Tenders 51-9196.00 | https://www.onetonline.org/link/details/51-9196.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| papop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 626C Opérateurs et ouvriers qualifiés des industries lourdes du bois et de la fabrication du papier-carton, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| papop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (papop:fr-bts), work taken to start at about 20, age group ages 23--26; no band is published for the younger | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| papop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (papop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| papop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (papop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| papop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (papop:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| papop:us-oes | United States, wages of paper goods machine operators (SOC 51-9196), May 2025: P10 37,300, P25 44,920, median 50,270, P75 60,180, P90 70,320 | 50270 | USD a year | ONET-W | 2026-12-22 |
| papop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (papop:us-oes) | 37300 | USD a year | ONET-W | 2026-12-22 |
| papop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (papop:us-oes) | 44920 | USD a year | ONET-W | 2026-12-22 |
| papop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (papop:us-oes) | 47600 | USD a year | ONET-W | 2026-12-22 |
| papop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (papop:us-oes) | 50270 | USD a year | ONET-W | 2026-12-22 |
| papop:br-est-2-3 | Estimate, Brazil, 2--3 years: the floor (papop:br-floor) times one grade of 3 % (indpay:br-imb-step): 2,031.00 x 1.03 | 2091.93 | BRL a month | PM-BR-FET | 2026-12-22 |
| papop:br-est-5 | Estimate, Brazil, 5 years: the floor (papop:br-floor) times two grades of 3 % (indpay:br-imb-step): 2,031.00 x 1.0609 | 2154.69 | BRL a month | PM-BR-FET | 2026-12-22 |
| papop:br-est-10 | Estimate, Brazil, 10 years: the floor (papop:br-floor) times three grades of 3 % (indpay:br-imb-step): 2,031.00 x 1.0927 | 2219.27 | BRL a month | PM-BR-FET | 2026-12-22 |
| papop:in-entry | Derived, India, junior technician, 0 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 | 358500 | INR a year | IP-IN-SPM | 2026-12-22 |
| papop:in-est-2-3 | Estimate, India, junior technician, 2--3 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^2.5 (indpay:in-bhel) | 386000 | INR a year | IP-IN-SPM | 2026-12-22 |
| papop:in-est-5 | Estimate, India, junior technician, 5 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^5 (indpay:in-bhel) | 415700 | INR a year | IP-IN-SPM | 2026-12-22 |
| papop:in-est-10 | Estimate, India, junior technician, 10 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^10 (indpay:in-bhel) | 481900 | INR a year | IP-IN-SPM | 2026-12-22 |
| papop:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (papop:id-siak, papop:id-siak) times the seniority factor 1.0315 (indpay:id-sen) | 4150000--4150000 | IDR a month | PM-ID-SIAK | 2026-12-22 |
| papop:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (papop:id-siak, papop:id-siak) times the seniority factor 1.064 (indpay:id-sen) | 4280000--4280000 | IDR a month | PM-ID-SIAK | 2026-12-22 |
| papop:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (papop:id-siak, papop:id-siak) times the seniority factor 1.1677 (indpay:id-sen) | 4698000--4698000 | IDR a month | PM-ID-SIAK | 2026-12-22 |
| papop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8131 Paper and wood machine operatives, full-time employee jobs (11.0 thousand): gross annual pay, P20 24,291, P25 25,593, P40 28,427, median 29,951, P60 32,120, P75 34,826 | 29951 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| papop:uk-est-0 | Estimate, United Kingdom, 0 years: the 25th percentile of paper and wood machine operatives (papop:uk-ashe), set higher than for the wood machinist because paper machines run in shifts (papop:fr-shift), which are paid extra | 25593 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| papop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 40th percentile of paper and wood machine operatives (papop:uk-ashe), set higher than for the wood machinist because paper machines run in shifts (papop:fr-shift), which are paid extra | 28427 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| papop:uk-est-5 | Estimate, United Kingdom, 5 years: the 60th percentile of paper and wood machine operatives (papop:uk-ashe), set higher than for the wood machinist because paper machines run in shifts (papop:fr-shift), which are paid extra | 32120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| papop:uk-est-10 | Estimate, United Kingdom, 10 years: the 75th percentile of paper and wood machine operatives (papop:uk-ashe), set higher than for the wood machinist because paper machines run in shifts (papop:fr-shift), which are paid extra | 34826 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| papop:fr-job | France, paper machine operator: runs the making of pulp, paper and board; prepares the machine, then steers the process from control desks; writes the production reports and the requests for repair; checks, maintenance and cleaning are part of the work | 6 | duties | PM-FR-CIDJ | 2026-12-22 |
| papop:fr-size | France, same page: some machines are 150 metres long and run faster than 120 km an hour | 150 / 120 | m / km an hour | PM-FR-CIDJ | 2026-12-22 |
| papop:fr-kinds | France, same page: pulp operator (cooking, cleaning, washing, removing ink, bleaching, pressing); operator of the dry part (drying and winding); winder operator (reels of several tonnes, cut to order); corrugator operator (corrugated board) | 4 | posts | PM-FR-CIDJ | 2026-12-22 |
| papop:fr-shift | France, same page: work in crews of three or five shifts on machines that run without a stop | 3--5 | shifts | PM-FR-CIDJ | 2026-12-22 |
| papop:fr-route | France, same page: CAP for operators of production plants; vocational baccalaureate line pilot, or processes of chemistry, water, paper and board; BTS process control; industry certificate for paper machine operators | 5 | courses | PM-FR-CIDJ | 2026-12-22 |
| papop:fr-next | France, same page: later production manager or technical coordinator, or a change to maintenance or methods | 4 | posts | PM-FR-CIDJ | 2026-12-22 |
| papop:nl-tab | Netherlands, Papierfabriek Schut, monthly pay from July 2026: group D 0 years 2,733; group E 1 and 2 years 2,925 and 2,986; group F 5 years 3,346; group G 10 years 3,901 | 2733--3901 | EUR a month | PM-NL-SCHUT | 2026-12-22 |
| papop:nl-place | Netherlands, same agreement: groups are given by points, posts are not listed; the groups D to G for the years are assumed by this book | D--G | groups | PM-NL-SCHUT | 2026-12-22 |
| papop:nl-start | Netherlands, same agreement: people without the experience for the post are paid on a starting scale for at most 3 years; then one step a year up to the top of the scale | 3 | years | PM-NL-SCHUT | 2026-12-22 |
| papop:nl-extra | Netherlands, same agreement: two shifts 12 %, three shifts 18 %, three shifts with Saturday 20 % on top; holiday pay 8.33 % and year-end pay 8.33 % | 12 / 18 / 20 | % | PM-NL-SCHUT | 2026-12-22 |
| papop:es-tab | Spain, pulp, paper and board 2026, gross yearly pay of manual groups: D 21,105.83; G 21,623.96; H 22,134.06; K 22,977.64 | 21105.83--22977.64 | EUR a year | PM-ES-TAB | 2026-12-22 |
| papop:es-posts | Spain, same agreement, posts on machine I (paper machines wider than 2.5 m and faster than 100 m a minute): third assistant in group D, second in G, first in H, machine operator in K | 4 | posts | PM-ES-CAO | 2026-12-22 |
| papop:es-place | Spain: the years after which each post is reached are assumed by this book | 0 / 2--3 / 5 / 10 | years | PM-ES-CAO | 2026-12-22 |
| papop:es-night | Spain, same tables: a night brings 16.89 to 18.30 euros more | 16.89--18.30 | EUR a night | PM-ES-TAB | 2026-12-22 |
| papop:pt-tab | Portugal, The Navigator Company, monthly pay from January 2026: A1 first step 1,002; A2 1,087, third step 1,157; B1 1,192; B2 1,346; C1 1,524; C2 1,800, last step 2,549 | 1002--2549 | EUR a month | PM-PT-NVG | 2026-12-22 |
| papop:pt-time | Portugal, same agreement: shortest time in a level before the next: A1 3 years, A2 3, B1 4, B2 4, C1 5; no promotion in four years brings one step | 3 / 3 / 4 / 4 / 5 | years | PM-PT-NVG | 2026-12-22 |
| papop:pt-shift | Portugal, same agreement: two shifts 10 or 15 %, three shifts 20 %, three shifts without any stop 25 % of basic pay | 10--25 | % | PM-PT-NVG | 2026-12-22 |
| papop:pt-entry | Portugal, same agreement: on hiring twelve years of school or the same level, basic English (tested) and a medical examination | 12 | years of school | PM-PT-NVG | 2026-12-22 |
| papop:pt-train | Portugal, same agreement, training for the post, course length: wet part of the paper machine 1,728 hours, dry part 1,428, winder first operator 1,584, stock preparation 1,236, chemical additives 792, rewinders 672 | 672--1728 | hours | PM-PT-NVG | 2026-12-22 |
| papop:pt-areas | Portugal, same agreement: the posts with their own training also cover the recovery boiler, turbines, effluent treatment and laboratory work | 4 | areas | PM-PT-NVG | 2026-12-22 |
| papop:br-floor | Brazil, Santa Catarina, paper workers, agreement of 11 December 2025: floor 2,031; bonus of at least 700; food basket of at least 300 | 2031 | BRL a month | PM-BR-FET | 2026-12-22 |
| papop:br-fic | Brazil, federal guide of short courses: Operador de Processo em Fabricação de Papel, 240 hours, for people who finished secondary school: runs the making of paper by the operating procedures and the rules of safety, quality and environment | 240 | hours | IR-BR-FIC | 2026-12-22 |
| papop:in-jt | India, Security Paper Mill, notice of 2021: junior technician at level W-1, 7 posts: ITI trade certificate (fitter, machinist, turner, printing, attendant operator of chemical plant) with the national apprenticeship certificate of one year; age 18 to 25 | 7 | posts | PM-IN-SPM21 | 2026-12-22 |
| papop:in-sup | India, same mill, notice of 2023: supervisor in production or laboratory, level S-1, 27,600--95,910 basic pay: first-class diploma in pulp and paper, chemical technology or chemical engineering; age 18 to 30; 4 posts; online examination | 27600--95910 | INR a month | PM-IN-SPM23 | 2026-12-22 |
| papop:id-siak | Indonesia, district of Siak (Riau), sectoral minimum wage 2026 (rounded in the source to thousands); the general minimum of the district is 4,001,000 | 4023000 | IDR a month | PM-ID-SIAK | 2026-12-22 |
| papop:id-27 | Indonesia, Riau, sectoral minimum wage for pulp and paper from January 2027: Siak 4,325,096; Pelalawan 4,160,080 | 4160080--4325096 | IDR a month | PM-ID-27 | 2026-12-22 |
| papop:us-tasks | United States, paper goods machine operators: set the machine for the order; start it and set speed, tension and heat; watch for faults; check the finished goods; take machines apart to replace worn parts | 5 | tasks | PM-US-ONET | 2026-12-22 |
| papop:us-ctx | United States, same group: loud noise daily 96 %; protective equipment daily 94 %; high or very high responsibility for the safety of others 90 %; hot or cold surroundings daily 36 %; repeated movements always 35 %; 40 hours a week 70 %, more 30 %; never sit 56 % | 96 / 94 / 90 / 36 / 35 / 70 / 56 | % of answers | PM-US-ONET | 2026-12-22 |
| papop:us-edu | United States, same group, asked of a new hire: high-school diploma 69 % | 69 | % of answers | PM-US-ONET | 2026-12-22 |
| papop:us-emp | United States, same group: 96,100 employees in 2025; employment expected to fall by 1 % or more by 2035 | 96100 | employees | PM-US-ONET | 2026-12-22 |
| papop:uk-job | United Kingdom, papermaker: works alone or in a team on pulping, drying, reeling, coating, basic maintenance and quality tests; mills make newsprint, office paper, packaging, tissue, security, medical and tea-bag paper, from wood, cotton and other fibres | 6 | duties | PM-UK-ST0296 | 2026-12-22 |
| papop:uk-skill | United Kingdom, same standard: prepare fresh and recovered fibres; run pulpers, refiners and de-inkers; mix fibres, additives and colours; change forming wires and dryer fabrics; test the running paper; clean chests, vats, silos and pits; lubricate and change filters | 7 | skills | PM-UK-ST0296 | 2026-12-22 |
| papop:uk-app | United Kingdom, same standard, level 3: typically 36 months; retired; candidates typically had GCSEs in mathematics, English and computing, possibly a science | 36 | months | PM-UK-ST0296 | 2026-12-22 |
