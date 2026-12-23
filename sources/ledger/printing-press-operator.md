# Ledger --- Printing press operator (prefix `prpress`), Book 2, written 2026-12-22

Pay: indicative cells in France, the US, the UK and the later points of India and Indonesia; every other country has a scale of the printing trade.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `occth`, `plineop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-5112, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-5112.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-PT-INCM | INCM company agreement, pay table 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-SPM | SPMCIL, Currency Note Press, advertisement of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-GRAF | FNV, cao Grafimedia, 1 January 2026 to 31 December 2027 | https://www.fnv.nl/getmedia/f5548170-e3cd-4025-9be7-d989bd1da898/385-grafimedia-cao-01-01-2026-tm-31-12-2027-v20082026.pdf?ext=.pdf |
| ES-GRAF | BOE-A-2026-19751, Convenio colectivo estatal de artes gráficas, manipulados de papel y cartón, editoriales e industrias auxiliares 2026--2029 | https://boe.es/boe/dias/2026/09/23/pdfs/BOE-A-2026-19751.pdf |
| BR-UNIRIO | UNIRIO, descriptions of the class D posts of the federal universities' technical staff | https://www.unirio.br/progepe/pcctae-nivel-d |
| BR-UFV | Universidade Federal de Viçosa, examination programme, técnico em artes gráficas | https://pgp.ufv.br/wp-content/uploads/2015/02/TECNICO-EM-ARTES-GRAFICAS.pdf |
| US-ONET-PR | O*NET OnLine, Printing Press Operators 51-5112.00, tasks, work context, wages and employment | https://www.onetonline.org/link/details/51-5112.00 |
| NL-SBB-DR | SBB, certificate supplement, Drukker (crebo 25208) | https://www.s-bb.nl/media/4mxbwkul/drukker-25208-1516-nl-juli2015.pdf |
| ES-RD1590 | Real Decreto 1590/2011, título de Técnico en Impresión Gráfica | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19539 |
| ES-EDU-IMP | Educaweb, notas de corte, Técnico en Impresión Gráfica, Andalucía, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/artes-graficas/tecnico-impresion-grafica/andalucia/ |
| UK-ST0962 | Skills England, apprenticeship standard ST0962 Print operative | https://skillsengland.education.gov.uk/apprenticeships/st0962-v1-2 |
| UK-ST0309 | Skills England, apprenticeship standard ST0309 Print technician | https://skillsengland.education.gov.uk/apprenticeships/st0309-v1-1 |
| UK-NCS-PRE | National Careers Service, job profile Pre-press operator | https://nationalcareers.service.gov.uk/job-profiles/pre-press-operator |
| UK-HSE-PR | Health and Safety Executive, printing: dermatitis, noise, fire and explosion, safeguarding of presses | https://www.hse.gov.uk/printing/index.htm |
| FR-CIDJ-PO | CIDJ, Conducteur de presse offset | https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-presse-offset |
| FR-RNCP38567 | France compétences, RNCP38567, bac pro Réalisation de produits imprimés et plurimédia | https://www.francecompetences.fr/recherche/rncp/38567/ |
| FR-SEPR | SEPR (Lyon), bac pro Réalisation de produits imprimés et plurimédia, option B | https://www.sepr.edu/formations/bac-pro-realisation-de-produits-imprimes-et-plurimedia-option-b-production-imprimee/ |
| FR-LAFAY | Lycée La Fayette (Clermont-Ferrand), same diploma | https://lycee-lafayette-clermont.fr/formation/bac-pro-produits-imprimes-et-plurimedia/ |
| FR-INSEE-IMP | INSEE Première 2122, Les entreprises de l'imprimerie depuis 2010 | https://www.insee.fr/fr/statistiques/9025306 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| prpress:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 627F Ouvriers de la composition et de l'impression, ouvriers qualifiés de la brochure, de la reliure et du façonnage du papier-carton, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prpress:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (prpress:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prpress:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (prpress:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prpress:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (prpress:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prpress:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (prpress:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| prpress:us-oes | United States, wages of Printing Press Operators (SOC 51-5112), May 2025: P10 33,330, P25 37,390, median 45,780, P75 55,740, P90 63,520 | 45780 | USD a year | ONET-W | 2026-12-22 |
| prpress:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (prpress:us-oes) | 33330 | USD a year | ONET-W | 2026-12-22 |
| prpress:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (prpress:us-oes) | 37390 | USD a year | ONET-W | 2026-12-22 |
| prpress:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (prpress:us-oes) | 41580 | USD a year | ONET-W | 2026-12-22 |
| prpress:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (prpress:us-oes) | 45780 | USD a year | ONET-W | 2026-12-22 |
| prpress:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5422 Printers, full-time employee jobs (7.0 thousand): gross annual pay, P20 25,847, P25 26,900, median 33,091 | 33091 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prpress:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (prpress:uk-ashe) | 25850 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prpress:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (prpress:uk-ashe) | 26900 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prpress:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (prpress:uk-ashe) | 30000 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prpress:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (prpress:uk-ashe) | 33090 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| prpress:in-entry | Derived, India, junior technician (printing), 0 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 | 358500 | INR a year | IP-IN-SPM | 2026-12-22 |
| prpress:in-est-2-3 | Estimate, India, junior technician (printing), 2--3 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^2.5 (yearly increment of indpay:in-beml and indpay:in-bhel) | 386000 | INR a year | IP-IN-SPM | 2026-12-22 |
| prpress:in-est-5 | Estimate, India, junior technician (printing), 5 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^5 (yearly increment of indpay:in-beml and indpay:in-bhel) | 415700 | INR a year | IP-IN-SPM | 2026-12-22 |
| prpress:in-est-10 | Estimate, India, junior technician (printing), 10 years: 18,780 (indpay:in-spm) x 1.591 (indpay:in-ida) x 12 x 1.03^10 (yearly increment of indpay:in-beml and indpay:in-bhel) | 481900 | INR a year | IP-IN-SPM | 2026-12-22 |
| prpress:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-paper, minw:id-ump) times the seniority factor 1.0315 (indpay:id-sen) | 3237000--5910000 | IDR a month | IP-ID-JT | 2026-12-22 |
| prpress:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-paper, minw:id-ump) times the seniority factor 1.064 (indpay:id-sen) | 3338000--6097000 | IDR a month | IP-ID-JT | 2026-12-22 |
| prpress:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-paper, minw:id-ump) times the seniority factor 1.1677 (indpay:id-sen) | 3664000--6691000 | IDR a month | IP-ID-JT | 2026-12-22 |
| prpress:nl-scale | Netherlands, printing and media agreement, hourly pay from 1 July 2026, minimum and maximum: scale 4 16.16 and 19.01; scale 5 16.93 and 20.29; scale 6 17.78 and 21.94; scale 7 18.79 and 23.88; scale 8 20.17 and 26.13 | 17.78--21.94 | EUR an hour | NL-GRAF | 2026-12-22 |
| prpress:nl-step | Netherlands, same agreement: 3 % more each 1 January until the top of the scale; scale 6 after two years 18.86, three 19.43, five 20.61, top 21.94 from the eighth step; a year is 4 x 36 hours x 13 | 3 | % a year | NL-GRAF | 2026-12-22 |
| prpress:nl-place | Netherlands: the press operator placed in scale 6 (the scales run up to 12), assumed by this book; the agreement text gives no list of posts by scale | 6 | scale | NL-GRAF | 2026-12-22 |
| prpress:nl-hours | Netherlands, same agreement: basic working week 36 hours; supplement of 50 % for hours between 20.00 and 24.00 | 36 | hours | NL-GRAF | 2026-12-22 |
| prpress:es-hours | Spain, graphic arts agreement, working time in 2026 and 2027 | 1760 | hours a year | ES-GRAF | 2026-12-22 |
| prpress:nl-learn | Netherlands, same agreement: a worker who does not yet master all the tasks may be paid one scale lower for up to twelve months | 12 | months | NL-GRAF | 2026-12-22 |
| prpress:es-cao | Spain, graphic arts agreement, yearly totals 2026: level 7 25,707.52; level 8 24,822.93; level 9 23,938.37; level 11 22,169.27; level 14 19,780.96; level 17 17,746.45 | 19780.96--25707.52 | EUR a year | ES-GRAF | 2026-12-22 |
| prpress:es-def | Spain, same agreement, offset printing: team leader level 7; qualified craftsman (masters the whole technology) level 8; specialist (without full mastery, carries out instructions with full responsibility) level 11; craftsman (knows part of it, without full autonomy) level 14; helper of a newspaper rotary press level 17, six months at most | 5 | posts | ES-GRAF | 2026-12-22 |
| prpress:es-fields | Spain, same agreement: pre-press, printing, binding, and transformation are separate professional areas | 4 | areas | ES-GRAF | 2026-12-22 |
| prpress:es-lead | Spain, same agreement, team leader: directs and supervises the crew; quality, prevention of risks, maintenance of machines, tutoring of trainees | 1 | description | ES-GRAF | 2026-12-22 |
| prpress:es-place | Spain: craftsman at entry, specialist after two years, qualified craftsman after ten, the years assumed by this book | 14 / 11 / 8 | level | ES-GRAF | 2026-12-22 |
| prpress:es-ees | Spain, 2022, precision metalworkers, potters, glassmakers, craft and printing workers (CNO-11 subgroup 76), median gross annual pay | 20523.96 | EUR a year | ES-EES-OCC | 2026-12-22 |
| prpress:br-post | Brazil, federal universities, post of technician in graphic arts, class D: vocational upper secondary, or upper secondary and a technical course; runs pre-press machines, plans and controls production, checks materials and the finished product | 1 | description | BR-UNIRIO | 2026-12-22 |
| prpress:br-ufv | Brazil, Universidade Federal de Viçosa, examination programme of the post: plates, offset printing in one and two colours on named presses, folding, cutting and binding, paper, safety | 7 | subjects | BR-UFV | 2026-12-22 |
| prpress:in-iti | India, SPMCIL 2026, junior technician (printing): full-time certificate of an industrial training institute, among others as litho offset machine minder, letterpress machine minder, offset printer or plate maker; age 18 to 25; computer-based test | 18--25 | years of age | IP-IN-SPM | 2026-12-22 |
| prpress:in-posts | India, SPMCIL 2026, posts of junior technician (printing): Currency Note Press Nashik 25, India Security Press Nashik 34, Bank Note Press Dewas 25, Security Printing Press Hyderabad 24, added up by this book | 108 | posts | IP-IN-SPM | 2026-12-22 |
| prpress:in-test | India, SPMCIL 2026, junior technician (printing): selection by an online examination of objective questions | 1 | rule | IP-IN-SPM | 2026-12-22 |
| prpress:in-sup | India, SPMCIL 2026, supervisor (technical operations, printing), level S-1, pay scale from 27,600 to 95,910 a month; diploma in printing technology; age 18 to 30 | 27600--95910 | INR a month | IP-IN-SPM | 2026-12-22 |
| prpress:us-tasks | United States, press operators: start presses and pull proofs to check ink coverage, density, alignment and register; read job orders; check paper and ink; take samples during the run; feed paper and adjust tension; respond to messages of the press | 6 | tasks | US-ONET-PR | 2026-12-22 |
| prpress:us-jobs | United States, press operators, employees in 2025; openings a year 12,100, although the number of jobs is projected to fall until 2035 | 144000 | jobs | US-ONET-PR | 2026-12-22 |
| prpress:us-exact | United States, press operators for whom exactness is extremely important | 81 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-press | United States, press operators under time pressure every day | 85 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-pace | United States, press operators for whom keeping pace with the equipment is extremely important | 49 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-stand | United States, press operators standing almost all the time 55, more than half the time 34 | 55 / 34 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-chem | United States, press operators exposed to contaminants every day 75; to hazardous conditions every day 60; to hazardous equipment every day 67 | 75 / 60 / 67 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-noise | United States, press operators exposed to distracting or uncomfortable noise every day 59, never 19 | 59 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-ppe | United States, press operators who wear common protective equipment every day | 54 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-week | United States, press operators who work 40 hours a week 59, more than 40 hours 41 | 59 / 41 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-auto | United States, press operators whose job is moderately automated | 51 | % | US-ONET-PR | 2026-12-22 |
| prpress:us-entry | United States, press operators: high-school diploma or equivalent usually required | 1 | rule | US-ONET-PR | 2026-12-22 |
| prpress:nl-dr | Netherlands, Drukker (printer), mbo level 3: average length (4,800 study hours); entry with the vmbo diploma of the middle vocational track or higher; plans the work, sets and runs the press, maintains it, watches quality, manages colour, solves technical problems; not a regulated profession; next step printmedia technologist, level 4 | 3 | years | NL-SBB-DR | 2026-12-22 |
| prpress:nl-where | Netherlands, Drukker: works among others on magazines, newspapers, labels, wallpaper, packaging and textiles | 6 | products | NL-SBB-DR | 2026-12-22 |
| prpress:es-cycle | Spain, Técnico en Impresión Gráfica (middle grade), length; offset, flexography, screen and digital printing; jobs such as offset machine operator and flexographic machine operator | 2000 | hours | ES-RD1590 | 2026-12-22 |
| prpress:es-cut | Spain, Andalusia 2025, Técnico en Impresión Gráfica, cut-off marks of the main group: IES Llanes, Seville 6.21; IES La Rosaleda, Málaga 5.58; IES El Tablero, Córdoba 5.00 (everyone admitted) | 5.00--6.21 | mark out of 10 | ES-EDU-IMP | 2026-12-22 |
| prpress:uk-op | England, print operative apprenticeship ST0962, level 2, length without the assessment; options pre-press, press and post-press; at least 557 hours of training | 24 | months | UK-ST0962 | 2026-12-22 |
| prpress:uk-tech | England, print technician apprenticeship ST0309, options among them press print technician; written with De La Rue, Reach, Graphic Packaging, PageBros, the employers' federation BPIF and the union Unite | 6 | bodies named | UK-ST0309 | 2026-12-22 |
| prpress:uk-ncs | United Kingdom: print apprenticeships at level 2 and level 3 take between 2 and 3 years; some GCSEs for level 2, five GCSEs at grades 9 to 4 for level 3; a print-room assistant may become an operator through training on the job | 2--3 | years | UK-NCS-PRE | 2026-12-22 |
| prpress:uk-derm | Great Britain: print workers who use chemicals risk dermatitis, on fingers and, at the press, on the backs of the hands, wrists and forearms; cleaning of litho rollers and cylinders is a high-risk task | 1 | rule | UK-HSE-PR | 2026-12-22 |
| prpress:uk-fire | Great Britain, printing: risks of fire in dryers, of explosion from solvent vapour, of fire with flammable inks in flexographic and gravure printing | 3 | risks | UK-HSE-PR | 2026-12-22 |
| prpress:uk-noise | Great Britain: noise can be a problem in the printing industry; daily exposure must stay under 85 decibels, and preferably 80 | 85 | dB | UK-HSE-PR | 2026-12-22 |
| prpress:uk-nips | Great Britain, presses: fixed or interlocked guards or light curtains close the in-running nips of cylinders, grippers and chains; there are written safe systems of work for cleaning a press | 1 | rule | UK-HSE-PR | 2026-12-22 |
| prpress:fr-job | France, offset press operator: works from the technical file (paper, colours, number of copies); sets the machine, chooses the inks by their composition and the paper, fixes the printing plate (calage); makes trials, changes the settings, gives the approval to run (bon à rouler), checks quality during the run; small maintenance of the press and its controls | 7 | tasks | FR-CIDJ-PO | 2026-12-22 |
| prpress:fr-hours | France, offset press operator: workshops often run with rotating crews; work may be at night, sometimes at weekends and on public holidays | 1 | rule | FR-CIDJ-PO | 2026-12-22 |
| prpress:fr-desk | France, offset press operator: most settings are made with automatic systems and control screens; asks for knowledge of automation, electronics, mechanics and computing | 4 | subjects | FR-CIDJ-PO | 2026-12-22 |
| prpress:fr-alone | France, offset press operator: alone at a machine that is sometimes very noisy; has to act fast after a breakdown or a printing fault | 1 | rule | FR-CIDJ-PO | 2026-12-22 |
| prpress:fr-optb | France, bac pro, option B printed products: offset, gravure, screen and digital printing; doses inks and solvents, takes part in cutting and folding; jobbing printers and newspaper printers | 4 | processes | FR-RNCP38567 | 2026-12-22 |
| prpress:fr-market | France, printing, 2023: 15,800 firms, 38,000 employees in full-time equivalents, 76 % of them in small and medium firms; some 2,000 firms lost in eight years; volume printed down by about 30 % from 2010 to 2023, newspapers by nearly half, books by 3 % | 38000 | employees | FR-INSEE-IMP | 2026-12-22 |
| prpress:fr-bac | France, bac pro Réalisation de produits imprimés et plurimédia, option B, length at the SEPR in Lyon, school route; apprentices are taken too | 3 | years | FR-SEPR | 2026-12-22 |
| prpress:fr-bac-out | France, SEPR Lyon, option B, all routes together, 2026: 6 candidates registered, all of them passed | 6 | candidates | FR-SEPR | 2026-12-22 |
| prpress:fr-bac-schools | France, lycée La Fayette, Clermont-Ferrand, same diploma, 3 years: 4 to 6 weeks in firms in the first year, 6 to 8 in the second, 8 in the last; one possible next step is the BTS ERPC | 8 | weeks | FR-LAFAY | 2026-12-22 |
| prpress:fr-next | France, offset press operator: with experience a more complex press, from four to eight colours, or head of the workshop | 2 | posts | FR-CIDJ-PO | 2026-12-22 |
