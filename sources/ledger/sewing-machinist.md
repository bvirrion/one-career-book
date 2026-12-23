# Ledger --- Sewing machinist (prefix `sewmac`), Book 2, written 2026-12-22

Pay: clothing agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-6031, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-6031.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-SCT | SINTEX conventions 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-TEXB | Textile and clothing agreement 2024--2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-FES | FESETE, agreements of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-SW | O*NET OnLine, Sewing Machine Operators 51-6031.00 | https://www.onetonline.org/link/details/51-6031.00 |
| UK-NCS-SW | National Careers Service, job profile Sewing machinist | https://nationalcareers.service.gov.uk/job-profiles/sewing-machinist |
| UK-ST0549 | Skills England, apprenticeship standard ST0549 Sewing machinist | https://skillsengland.education.gov.uk/apprenticeships/st0549-v1-2 |
| UK-HSE-SW | Health and Safety Executive, textiles: sewing machines | https://www.hse.gov.uk/textiles/machinery/sewing-machines.htm |
| ES-RD955 | Real Decreto 955/2008, título de Técnico en Confección y Moda | https://www.boe.es/buscar/doc.php?id=BOE-A-2008-10638 |
| ES-EDU-CM | Educaweb, notas de corte, Técnico en Confección y Moda, Andalucía, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/textil-confeccion-piel/tecnico-confeccion-moda/andalucia/ |
| FR-CIDJ-CAP | CIDJ, Après la 3ème, pourquoi pas un CAP ? | https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap |
| FR-SPF-ME | Savoir pour faire (committee of the French fashion and luxury industry), Mécanicienne couturière en confection (18 November 2022) | https://www.savoirpourfaire.fr/medias/metier-couturiere-confection |
| FR-SPF-RE | Savoir pour faire, Recrutements: les branches Couture et Habillement | https://www.savoirpourfaire.fr/metiers-couture-habillement-recrutement |
| FR-RNCP38729 | France compétences, RNCP38729, bac pro Métiers de la couture et de la confection | https://www.francecompetences.fr/recherche/rncp/38729/ |
| FR-SEPR-C | SEPR (Lyon), bac pro Métiers de la couture et de la confection | https://www.sepr.edu/formations/bac-pro-metiers-de-la-couture-et-de-la-confection/ |
| FR-ISF-CO | Institut pour les Savoir-Faire Français, training directory, bac pro Métiers de la couture et de la confection | https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=couture%20et%20de%20la%20confection&training_type=initial |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| sewmac:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 627B Ouvriers qualifiés de la coupe des vêtements et de l'habillement, autres opérateurs de confection qualifiés, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 26 000 à 27 999 euros; 27-30 26 000 à 27 999 euros; 31-34 26 000 à 27 999 euros; all ages 24 000 à 25 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sewmac:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (sewmac:fr-bts), work taken to start at about 20, age group ages 23--26; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sewmac:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (sewmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sewmac:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (sewmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sewmac:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (sewmac:fr-bts), work taken to start at about 20, age group ages 27--30 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sewmac:us-oes | United States, wages of Sewing Machine Operators (SOC 51-6031), May 2025: P10 27,860, P25 31,960, median 36,670, P75 42,830, P90 47,840 | 36670 | USD a year | ONET-W | 2026-12-22 |
| sewmac:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (sewmac:us-oes) | 27860 | USD a year | ONET-W | 2026-12-22 |
| sewmac:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (sewmac:us-oes) | 31960 | USD a year | ONET-W | 2026-12-22 |
| sewmac:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (sewmac:us-oes) | 34320 | USD a year | ONET-W | 2026-12-22 |
| sewmac:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (sewmac:us-oes) | 36670 | USD a year | ONET-W | 2026-12-22 |
| sewmac:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8146 Sewing machinists, full-time employee jobs (9.0 thousand): gross annual pay, P20 21,705, P25 22,577, median 24,781 | 24781 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| sewmac:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (sewmac:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| sewmac:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (sewmac:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| sewmac:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (sewmac:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| sewmac:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (sewmac:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| sewmac:br-est-5 | Estimate, Brazil, 5 years: the floor after 90 days (indpay:br-sc-vest) times one grade of 3 % (indpay:br-imb-step): 2,101.00 x 1.03 | 2164.03 | BRL a month | IP-BR-SCT | 2026-12-22 |
| sewmac:br-est-10 | Estimate, Brazil, 10 years: the floor after 90 days (indpay:br-sc-vest) times two grades of 3 % (indpay:br-imb-step): 2,101.00 x 1.0609 | 2228.95 | BRL a month | IP-BR-SCT | 2026-12-22 |
| sewmac:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.0315 (indpay:id-sen) | 2579000--3818000 | IDR a month | IP-ID-JT | 2026-12-22 |
| sewmac:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.064 (indpay:id-sen) | 2660000--3939000 | IDR a month | IP-ID-JT | 2026-12-22 |
| sewmac:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-dist) times the seniority factor 1.1677 (indpay:id-sen) | 2919000--4322000 | IDR a month | IP-ID-JT | 2026-12-22 |
| sewmac:es-place | Spain, clothing industry: second craftsman at entry, first craftsman from two years, specialised craftsman from five to ten, the years assumed by this book | 3 | posts | IP-ES-TEXB | 2026-12-22 |
| sewmac:us-tasks | United States, sewing machine operators: watch for defective stitching, thread breaks and machine faults; place spools, insert bobbins and thread the machine; position items under the needle; guide garment parts under needle and presser foot; match cloth pieces, dye lots and patterns; fold or stretch edges; remove finished items | 7 | tasks | US-ONET-SW | 2026-12-22 |
| sewmac:us-jobs | United States, sewing machine operators, employees in 2025; openings a year 9,800; the number of jobs is projected to fall until 2035 | 117200 | jobs | US-ONET-SW | 2026-12-22 |
| sewmac:us-hands | United States, operators who use their hands almost all the time | 84 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-rep | United States, operators who make repetitive motions almost all the time | 71 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-sit | United States, operators who sit almost all the time | 70 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-press | United States, operators under time pressure every day | 62 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-noise | United States, operators exposed to disturbing noise every day 33, never 48 | 33 / 48 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-week | United States, operators whose usual week is 40 hours 64, more than 40 hours 25 | 64 / 25 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-auto | United States, operators whose job is not automated at all 46, slightly automated 26 | 46 / 26 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-entry | United States, operators: a high-school diploma, or less | 1 | rule | US-ONET-SW | 2026-12-22 |
| sewmac:uk-tasks | United Kingdom, sewing machinist: follows instructions for each job; uses different yarns and fabrics; changes machine settings and needles; stitches clothes, product samples, upholstery; checks work against the pattern instructions; quality checks; cleans and oils machines | 7 | tasks | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-place | United Kingdom, sewing machinist: factory, creative studio or home; the place may be noisy | 3 | places | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-ncs | United Kingdom, sewing machinist, starter to experienced pay | 23000--27000 | GBP a year | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-hours | United Kingdom, sewing machinist, typical week | 38--42 | hours a week | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-app | United Kingdom, apprenticeships: sewing machinist level 2 (some GCSEs) and garment maker level 3 (5 GCSEs at grades 9 to 4); direct application is possible | 2 | levels | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-next | United Kingdom, sewing machinist: with experience workshop supervisor, trainer or production manager; or sample machinist for a designer, dressmaker or tailor | 4 | posts | UK-NCS-SW | 2026-12-22 |
| sewmac:uk-app-emp | England, sewing machinist standard, written among others with Brook Taverner, Cameron Balloons, David Nieper and DFS | 4 | employers | UK-ST0549 | 2026-12-22 |
| sewmac:uk-hse | Great Britain, sewing machines: needle guards adjusted to each operator's finger size, weekly inspection of guards and needles, feet off the treadle when threading or changing needles, power off for adjustments, enough light, seats that allow a good posture | 6 | rules | UK-HSE-SW | 2026-12-22 |
| sewmac:es-cycle | Spain, Técnico en Confección y Moda (middle grade), length; posts named: operator of industrial sewing and embroidery machines, sewer-assembler, cutter of garments, marker, presser-finisher, assistant in tailoring and dressmaking | 2000 | hours | ES-RD955 | 2026-12-22 |
| sewmac:es-cut | Spain 2025, Técnico en Confección y Moda, cut-off mark of the main group in Andalusia, eight public schools listed: IES Pablo Picasso (Seville) 5.95, IES Vicente Espinel (Málaga) 5.89, IES La Arboleda (Lepe) 5.58; IES Sierra Morena (Andújar), Guadalquivir (Córdoba), Colonial (Fuente Palmera), Carmen Pantión (Priego de Córdoba) and Luís Bueno Crespo (Armilla) 5.00 | 5.00--5.95 | mark out of 10 | ES-EDU-CM | 2026-12-22 |
| sewmac:us-extra | United States, sewing machine operators: cut threads and excess cloth; choose thread and fasteners; attach tapes, elastic, buttons, zips; measure finished articles with rulers; record the quantities; repair items | 6 | tasks | US-ONET-SW | 2026-12-22 |
| sewmac:us-sched | United States, sewing machine operators with a regular schedule 65, irregular 33 | 65 / 33 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-bend | United States, sewing machine operators who bend or twist the body almost all the time | 34 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-pace | United States, sewing machine operators for whom the speed of the machine is extremely important for the pace 26, not important at all 24 | 26 / 24 | % | US-ONET-SW | 2026-12-22 |
| sewmac:us-error | United States, sewing machine operators for whom an error has no serious consequence | 56 | % | US-ONET-SW | 2026-12-22 |
| sewmac:fr-job | France, sewing machinist (mécanicienne couturière en confection): does all or part of the operations that make a garment; assembles the fabrics on the sewing machine and checks the quality; patience, rigour, a good eye; asks for real technical skill | 1 | description | FR-SPF-ME | 2026-12-22 |
| sewmac:fr-cap | France, a CAP (here métiers de la mode) is prepared in two years after lower secondary, in a vocational lycée or as an apprentice | 2 | years | FR-CIDJ-CAP | 2026-12-22 |
| sewmac:fr-bac | France, bac pro Métiers de la couture et de la confection, length at the SEPR in Lyon, school route; 17 candidates registered in 2026, all routes together, 94.4 % passed; next step a BTS in fashion or work | 3 | years | FR-SEPR-C | 2026-12-22 |
| sewmac:fr-lyc | France, lycées listed for the bac pro, among them Heinlex (Saint-Nazaire), Léon Blum (Le Creusot), Jean Guéhenno (Fougères), François Clouet (Tours) | 4 | schools | FR-ISF-CO | 2026-12-22 |
| sewmac:fr-houses | France, holders of the bac pro sew for clothing, protective equipment, sport, medicine (lumbar belts, corsets, surgical drapes) and industry (tarpaulins, airbags, textile gaskets, packaging) | 5 | markets | FR-RNCP38729 | 2026-12-22 |
| sewmac:fr-next | France, same diploma: may specialise as production inspector, cutting technician or production instructor; with further training production manager, pattern maker, prototype maker, workshop head | 7 | posts | FR-RNCP38729 | 2026-12-22 |
| sewmac:fr-need | France, clothing branch: sewers, cutters, prototype makers and pattern makers are among the jobs firms struggle to fill; often permanent contracts; newcomers are accompanied on arrival | 4 | jobs | FR-SPF-RE | 2026-12-22 |
| sewmac:fr-bac-do | France, same diploma: organises and sets the post, prepares the operations, makes the products within the time given and checks them, takes part in improving production | 4 | activities | FR-RNCP38729 | 2026-12-22 |
