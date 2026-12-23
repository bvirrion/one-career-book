# Ledger --- Textile machine operator (prefix `texop`), Book 2, written 2026-12-22

Pay: textile agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-6063, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-6063.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-SCT | SINTEX conventions 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-TEXB | Textile and clothing agreement 2024--2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-FES | FESETE, agreements of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-TX | O*NET OnLine, Textile Knitting and Weaving Machine Setters, Operators, and Tenders 51-6063.00 | https://www.onetonline.org/link/details/51-6063.00 |
| UK-NCS-TX | National Careers Service, job profile Textile operative | https://nationalcareers.service.gov.uk/job-profiles/textile-operative |
| UK-ST0458 | Skills England, apprenticeship standard ST0458 Textile manufacturing operative | https://skillsengland.education.gov.uk/apprenticeships/st0458-v1-2 |
| UK-HSE-SP | Health and Safety Executive, textiles: spinning | https://www.hse.gov.uk/textiles/machinery/spinning.htm |
| UK-HSE-WV | Health and Safety Executive, textiles: weaving and warping | https://www.hse.gov.uk/textiles/machinery/weaving-and-warping.htm |
| UK-HSE-DU | Health and Safety Executive, textiles: dust | https://www.hse.gov.uk/textiles/dust.htm |
| UK-HSE-NO | Health and Safety Executive, textiles: noise | https://www.hse.gov.uk/textiles/noise.htm |
| ES-RD1591 | Real Decreto 1591/2011, título de Técnico en Fabricación y Ennoblecimiento de Productos Textiles | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19540 |
| ES-EDU-TX | Educaweb, notas de corte, Técnico en Fabricación y Ennoblecimiento de Productos Textiles, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/textil-confeccion-piel/tecnico-fabricacion-ennoblecimiento-productos-textiles/ |
| FR-LMD | La Martinière Diderot (Lyon), BTS Innovation textile | https://www.lamartinierediderot.fr/bts-innovation-textile/ |
| FR-PS-8202 | Parcoursup, BTS Innovations textiles, option Traitements, lycée La Martinière-Diderot, figures of 2026 | https://dossier.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod=8202 |
| FR-CIDJ-TX | CIDJ, Conducteur de machines de fabrication de produits textiles | https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-machines-de-fabrication-de-produits-textiles |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| texop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 627A Ouvriers qualifiés de la filature, du tissage, de la teinture et des autres industries textiles, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 not published; 27-30 26 000 à 27 999 euros; 31-34 30 000 à 34 999 euros; all ages 28 000 à 29 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| texop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (texop:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| texop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (texop:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| texop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (texop:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| texop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (texop:fr-bts), work taken to start at about 20, age group ages 27--30 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| texop:us-oes | United States, wages of Textile Knitting and Weaving Machine Setters, Operators, and Tenders (SOC 51-6063), May 2025: P10 29,960, P25 36,390, median 39,530, P75 45,220, P90 49,130 | 39530 | USD a year | ONET-W | 2026-12-22 |
| texop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (texop:us-oes) | 29960 | USD a year | ONET-W | 2026-12-22 |
| texop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (texop:us-oes) | 36390 | USD a year | ONET-W | 2026-12-22 |
| texop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (texop:us-oes) | 37960 | USD a year | ONET-W | 2026-12-22 |
| texop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (texop:us-oes) | 39530 | USD a year | ONET-W | 2026-12-22 |
| texop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8112 Textile process operatives, full-time employee jobs (6.0 thousand): gross annual pay, P20 24,162, P25 24,532, median 27,919 | 27919 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| texop:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (texop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| texop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (texop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| texop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (texop:uk-ashe) | 26230 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| texop:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (texop:uk-ashe) | 27920 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| texop:br-est-5 | Estimate, Brazil, 5 years: the floor after 90 days (indpay:br-sc-tex) times one grade of 3 % (indpay:br-imb-step): 2,050.40 x 1.03 | 2111.91 | BRL a month | IP-BR-SCT | 2026-12-22 |
| texop:br-est-10 | Estimate, Brazil, 10 years: the floor after 90 days (indpay:br-sc-tex) times two grades of 3 % (indpay:br-imb-step): 2,050.40 x 1.0609 | 2175.27 | BRL a month | IP-BR-SCT | 2026-12-22 |
| texop:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-cloth, minw:id-ump) times the seniority factor 1.0315 (indpay:id-sen) | 3237000--5910000 | IDR a month | IP-ID-JT | 2026-12-22 |
| texop:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-cloth, minw:id-ump) times the seniority factor 1.064 (indpay:id-sen) | 3338000--6097000 | IDR a month | IP-ID-JT | 2026-12-22 |
| texop:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-cloth, minw:id-ump) times the seniority factor 1.1677 (indpay:id-sen) | 3664000--6691000 | IDR a month | IP-ID-JT | 2026-12-22 |
| texop:es-place | Spain, cotton industry: spinning or weaving official at entry, weaver from two to five years, the years assumed by this book | 2 | posts | IP-ES-TEXB | 2026-12-22 |
| texop:pt-place | Portugal, wool industry: one loom at entry, three automatic looms after two years, four to eight after five, nine to twelve after ten, the years assumed by this book | 4 | groups | IP-PT-FES | 2026-12-22 |
| texop:us-tasks | United States, knitting and weaving machine operators: thread yarn through guides, needles and rollers; watch woven cloth for defects; remove defects; find why a loom stopped (warp filling, broken harness, mechanical fault); inspect products; start machines and adjust; report faults | 7 | tasks | US-ONET-TX | 2026-12-22 |
| texop:us-jobs | United States, knitting and weaving machine operators, employees in 2025; openings a year 1,300; the number of jobs is projected to fall until 2035 | 13900 | jobs | US-ONET-TX | 2026-12-22 |
| texop:us-hands | United States, operators who use their hands almost all the time | 87 | % | US-ONET-TX | 2026-12-22 |
| texop:us-noise | United States, operators exposed to distracting or uncomfortable noise every day | 81 | % | US-ONET-TX | 2026-12-22 |
| texop:us-ppe | United States, operators who wear common protective equipment every day | 85 | % | US-ONET-TX | 2026-12-22 |
| texop:us-pace | United States, operators for whom keeping pace with the equipment is extremely important | 49 | % | US-ONET-TX | 2026-12-22 |
| texop:us-stand | United States, operators standing almost all the time 57; walking or running almost all the time 57 | 57 / 57 | % | US-ONET-TX | 2026-12-22 |
| texop:us-auto | United States, operators whose job is not automated at all 50, moderately automated 31 | 50 / 31 | % | US-ONET-TX | 2026-12-22 |
| texop:us-press | United States, operators under time pressure every day | 50 | % | US-ONET-TX | 2026-12-22 |
| texop:us-dust | United States, operators exposed to contaminants every day 59, never 35 | 59 | % | US-ONET-TX | 2026-12-22 |
| texop:us-entry | United States, operators: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-TX | 2026-12-22 |
| texop:uk-tasks | United Kingdom, textile operative: sets up machines and enters instructions; runs looms that knit and weave; prepares, combs and cleans fibres and twists them into yarn; spins and winds onto bobbins or cones; records machine data and reports problems; treats fabrics against stains and creases; checks quality and cleans | 7 | tasks | UK-NCS-TX | 2026-12-22 |
| texop:uk-ncs | United Kingdom, textile operative, starter to experienced pay | 22000--29000 | GBP a year | UK-NCS-TX | 2026-12-22 |
| texop:uk-hours | United Kingdom, textile operative: 37 to 40 hours a week, on shifts | 37--40 | hours a week | UK-NCS-TX | 2026-12-22 |
| texop:uk-app | United Kingdom, textile manufacturing operative apprenticeship, level 2: between 1 and 2 years; some GCSEs, usually with English and maths; direct application is possible | 1--2 | years | UK-NCS-TX | 2026-12-22 |
| texop:uk-useful | United Kingdom, textile operative: experience in textile manufacturing, sewing or knitting machine work useful, not essential | 1 | rule | UK-NCS-TX | 2026-12-22 |
| texop:uk-next | United Kingdom, textile operative: may move to machine maintenance or quality control after training, to production supervisor and then shift manager with experience | 4 | posts | UK-NCS-TX | 2026-12-22 |
| texop:uk-app-emp | England, textile manufacturing operative standard, written with Antich and Sons, A W Hainsworth and Sons, Burberry, Camira Fabrics and Heathcoats | 5 | employers | UK-ST0458 | 2026-12-22 |
| texop:uk-spin | Great Britain, spinning: guarded wheels and drives, interlocks on high-speed frames, written safe systems where ends are still pieced by hand, no loose clothing, jewellery or loose hair | 4 | rules | UK-HSE-SP | 2026-12-22 |
| texop:uk-weave | Great Britain, weaving: moving parts of the shedding mechanism enclosed or out of reach, start buttons distinguishable by touch, power locked off for repairs | 3 | rules | UK-HSE-WV | 2026-12-22 |
| texop:uk-dust | Great Britain, textiles: cotton dust can cause byssinosis; wool and cotton dust can cause occupational asthma and irritation; the dusty steps are the opening, blending and carding of the fibres, and for cotton also spinning and winding | 1 | rule | UK-HSE-DU | 2026-12-22 |
| texop:uk-noise | Great Britain: noise is one of the commonest health problems of the textile industry, and builds up over time | 1 | rule | UK-HSE-NO | 2026-12-22 |
| texop:es-cycle | Spain, Técnico en Fabricación y Ennoblecimiento de Productos Textiles (middle grade), length; posts named: operator of machines that prepare, open and mix fibres, spinning operator, operator of warping and sizing, of shuttle and jacquard looms, of circular knitting machines, of nonwovens, of desizing and bleaching | 2000 | hours | ES-RD1591 | 2026-12-22 |
| texop:es-cut | Spain 2025, same cycle, cut-off mark of the main group at the public schools IES de Terrassa, IES Jaume I (Ontinyent) and IES Milà i Fontanals (Igualada): everyone admitted | 5.00 | mark out of 10 | ES-EDU-TX | 2026-12-22 |
| texop:us-setup | United States, textile machine operators: study loom patterns, samples and specification sheets; install and align needles, guides and cutters; adjust heat, tension and speed; run tests and take samples | 4 | tasks | US-ONET-TX | 2026-12-22 |
| texop:us-team | United States, textile machine operators for whom work in a team is extremely important | 34 | % | US-ONET-TX | 2026-12-22 |
| texop:us-cuts | United States, textile machine operators exposed to minor cuts, burns or stings every day 46, never 47 | 46 / 47 | % | US-ONET-TX | 2026-12-22 |
| texop:us-air | United States, textile machine operators who work every day in heated or cooled rooms | 63 | % | US-ONET-TX | 2026-12-22 |
| texop:fr-tech | France, BTS Innovation textile, La Martinière Diderot: options structures (yarns and fabrics) and treatments (dyeing, printing, finishing); placements of 4 weeks at the end of the first year and 6 in the second; leads to production manager, quality technician, technical sales | 2 | years | FR-LMD | 2026-12-22 |
| texop:fr-tech-adm | France, same course, option treatments, 2026: 15 places, 123 applicants, 73 ranked, 60 received an offer, 11 entered | 15 | places | FR-PS-8202 | 2026-12-22 |
| texop:fr-cidj | France, textile machine operator: open without a diploma, although a CAP or a bac pro helps; loads bobbins or fabric, starts, sets and programs the machines, first-level maintenance, fills in the production report; works in crews (2x8, 3x8) in noise, mostly in small and medium firms; the experienced coordinate operators; next team leader, workshop or production manager | 1 | description | FR-CIDJ-TX | 2026-12-22 |
