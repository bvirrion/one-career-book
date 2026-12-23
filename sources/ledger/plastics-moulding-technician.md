# Ledger --- Plastics moulding technician (prefix `plasmo`), Book 2, written 2026-12-22

Pay: plastics or chemical agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `plineop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-4072, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4072.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-FET | Notice on the plastics convention of Chapecó 2026/2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-QUIG | XXI Convenio general de la industria química, group definitions (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-QUI | Chemical industry agreement 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-PL | O*NET OnLine, Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic 51-4072.00 | https://www.onetonline.org/link/details/51-4072.00 |
| UK-ST1328 | Skills England, occupation OCC1328 Polymer processing technician | https://skillsengland.education.gov.uk/occupations/OCC1328 |
| UK-ST1328A | Skills England, apprenticeship standard ST1328 Polymer processing technician | https://skillsengland.education.gov.uk/apprenticeships/st1328-v1-0 |
| UK-NCS-CH | National Careers Service, job profile Chemical plant process operator | https://nationalcareers.service.gov.uk/job-profiles/chemical-plant-process-operator |
| UK-PPIS4 | Health and Safety Executive, Plastics Processing Sheet No 4, Safety at injection moulding machines | https://www.hse.gov.uk/pubns/ppis4.pdf |
| UK-PPIS13 | Health and Safety Executive, Plastics Processing Sheet No 13, Controlling fume during plastics processing | https://www.hse.gov.uk/pubns/ppis13.pdf |
| UK-HSE-PN | Health and Safety Executive, noise in plastics manufacture | https://www.hse.gov.uk/noise/goodpractice/plastics.htm |
| ES-RD387 | Real Decreto 387/2011, título de Técnico en Conformado por Moldeo de Metales y Polímeros | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-6712 |
| ES-EDU-PL | Educaweb, notas de corte, Técnico en Conformado por Moldeo de Metales y Polímeros, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/fabricacion-mecanica/tecnico-conformado-moldeo-metales-polimeros/ |
| FR-CIDJ-EX | CIDJ, Opérateur / opératrice extrusion en plasturgie | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-extrusion-plasturgie |
| FR-RNCP38566 | France compétences, RNCP38566, bac pro Plastiques et composites | https://www.francecompetences.fr/recherche/rncp/38566/ |
| FR-RNCP38904 | France compétences, RNCP38904, CQP Conducteur régleur de presse à injecter | https://www.francecompetences.fr/recherche/rncp/38904/ |
| FR-PLCAMPUS | Plasticampus, bac pro Plastiques et composites | https://www.plasticampus.fr/formations/bac-pro-plastiques-et-composites-pc/ |
| FR-POLYVIA | Polyvia, press file of the annual conference 2026 | https://www.polyvia.fr/sites/default/files/2026-01/DP%20Polyvia%20-%20Conf%C3%A9rence%20annuelle%202026%20V2_0.pdf |
| IN-CIPET | CIPET Chennai, admissions 2026-27 | https://www.cipet.gov.in/centres/cipet-chennai/downloads/12-05-2026-001/CSTS_ADMISSION_2026-27.pdf |
| SA-HIPF | Higher Institute for Plastics Industries (Riyadh), diploma | https://www.hipf.edu.sa/diploma/ |
| SA-HIPF-R | Higher Institute for Plastics Industries (Riyadh), registration | https://www.hipf.edu.sa/registration-at-the-institute/ |
| BR-FIC | Ministério da Educação, guide of short courses (Guia Pronatec de cursos FIC), as read for `indrt` | sources/ledger/study-industrial-routes.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| plasmo:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625C PCS title, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| plasmo:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (plasmo:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| plasmo:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (plasmo:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| plasmo:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (plasmo:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| plasmo:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (plasmo:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| plasmo:us-oes | United States, wages of Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic (SOC 51-4072), May 2025: P10 34,170, P25 37,270, median 44,350, P75 51,020, P90 61,600 | 44350 | USD a year | ONET-W | 2026-12-22 |
| plasmo:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (plasmo:us-oes) | 34170 | USD a year | ONET-W | 2026-12-22 |
| plasmo:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (plasmo:us-oes) | 37270 | USD a year | ONET-W | 2026-12-22 |
| plasmo:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (plasmo:us-oes) | 40810 | USD a year | ONET-W | 2026-12-22 |
| plasmo:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (plasmo:us-oes) | 44350 | USD a year | ONET-W | 2026-12-22 |
| plasmo:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8114 Plastics process operatives, full-time employee jobs (10.0 thousand): gross annual pay, P20 23,826, P25 24,560, median 31,678 | 31678 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| plasmo:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (plasmo:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| plasmo:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (plasmo:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| plasmo:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (plasmo:uk-ashe) | 28120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| plasmo:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (plasmo:uk-ashe) | 31680 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| plasmo:br-est-5 | Estimate, Brazil, 5 years: the floor once confirmed in the post (indpay:br-sc-plas) times one grade of 3 % (indpay:br-imb-step): 2,200.00 x 1.03 | 2266.00 | BRL a month | IP-BR-FET | 2026-12-22 |
| plasmo:br-est-10 | Estimate, Brazil, 10 years: the floor once confirmed in the post (indpay:br-sc-plas) times two grades of 3 % (indpay:br-imb-step): 2,200.00 x 1.0609 | 2333.98 | BRL a month | IP-BR-FET | 2026-12-22 |
| plasmo:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-plast, indpay:id-jt-plast) times the seniority factor 1.0315 (indpay:id-sen) | 3237000--3820000 | IDR a month | IP-ID-JT | 2026-12-22 |
| plasmo:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-plast, indpay:id-jt-plast) times the seniority factor 1.064 (indpay:id-sen) | 3338000--3941000 | IDR a month | IP-ID-JT | 2026-12-22 |
| plasmo:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-plast, indpay:id-jt-plast) times the seniority factor 1.1677 (indpay:id-sen) | 3664000--4325000 | IDR a month | IP-ID-JT | 2026-12-22 |
| plasmo:es-place | Spain, chemical industry agreement: group 3 until five years, group 4 from then on, the years assumed by this book | 2 | groups | IP-ES-QUIG | 2026-12-22 |
| plasmo:pt-place | Portugal, chemical industry agreement: semi-skilled at entry, skilled after two years, specialist from five, the years assumed by this book | 3 | groups | IP-PT-QUI | 2026-12-22 |
| plasmo:us-tasks | United States, moulding machine setters and operators: measure and inspect products with precision instruments; watch automatic machines and detect jams; set up and run moulding machines; regulate pressure, temperature, speed and cycle times; read specifications and work orders; record temperatures, pressures and cycle times | 6 | tasks | US-ONET-PL | 2026-12-22 |
| plasmo:us-mould | United States, same workers: place dies with hoists and install them on machines, connect water hoses to the cooling of the dies, remove the dies when a run ends, clean the inner surfaces of moulds, clean and oil machines | 5 | tasks | US-ONET-PL | 2026-12-22 |
| plasmo:us-trim | United States, same workers: trim excess material with knives and grind scrap plastic into powder for reuse; load materials; keep count of materials and finished products | 3 | tasks | US-ONET-PL | 2026-12-22 |
| plasmo:us-jobs | United States, moulding and casting machine setters and operators, metal and plastic, employees in 2025; openings 2025 to 2035 13,800 a year; the number of jobs is projected to fall | 150000 | jobs | US-ONET-PL | 2026-12-22 |
| plasmo:us-ppe | United States, same workers who wear common protective equipment every day | 100 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-stand | United States, same workers standing almost all the time | 76 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-dust | United States, same workers exposed to contaminants every day | 77 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-noise | United States, same workers exposed to distracting or uncomfortable noise every day | 72 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-burns | United States, same workers exposed to minor burns, cuts, bites or stings every day | 59 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-heat | United States, same workers exposed to very hot or cold temperatures every day | 56 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-haz | United States, same workers exposed to hazardous equipment every day | 61 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-pace | United States, same workers for whom keeping pace with the equipment is extremely important | 53 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-week | United States, same workers who work more than 40 hours a week 64, 40 hours 36 | 64 / 36 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-auto | United States, same workers whose job is moderately automated 40, not automated at all 25 | 40 / 25 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-sched | United States, same workers on a regular schedule | 83 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-team | United States, same workers for whom work in a team is extremely important | 40 | % | US-ONET-PL | 2026-12-22 |
| plasmo:us-entry | United States, same workers: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-PL | 2026-12-22 |
| plasmo:uk-role | United Kingdom, polymer processing technician: sets up equipment and tooling, prepares materials, runs and monitors the process and adjusts it, quality control, work records; uses extrusion, blow moulding, thermoforming, rotational moulding, injection moulding, internal mixing, calendering; may work shifts; usually reports to a production manager | 7 | processes | UK-ST1328 | 2026-12-22 |
| plasmo:uk-duties | United Kingdom, same standard: changes tools, sets the machine, adjusts speed, temperature, pressure and time; tests melt flow index, moisture and tensile strength; hands over to the next shift; first-line maintenance; process trials with new tools or materials; looks for the root cause of defects | 6 | duties | UK-ST1328 | 2026-12-22 |
| plasmo:uk-prod | United Kingdom, same standard: rubber for tyres and seals, PVC for water pipes, window frames and cable insulation, plastics for phones, cars, medical devices, water bottles | 1 | list | UK-ST1328 | 2026-12-22 |
| plasmo:uk-emp | United Kingdom, same standard, employers in the group that wrote it: Berry Plastics, Rutland Plastics, Veka, Numatic, Sumitomo (SHI) Demag and others | 5 | employers | UK-ST1328A | 2026-12-22 |
| plasmo:uk-app | United Kingdom, polymer processing technician, advanced apprenticeship (level 3): the careers service gives 2 to 3 years for the apprenticeships of this field and 5 GCSEs at grades 9 to 4, with English and maths, for the advanced level | 2--3 | years | UK-NCS-CH | 2026-12-22 |
| plasmo:uk-guard | Great Britain, injection moulding machines: two-channel interlock on the front guard so that the mould cannot close while it is open; presence sensing where a whole body fits between the mould halves; guarded nozzle against splashes of molten plastic; insulation or guards where surfaces can exceed 80 degrees Celsius | 4 | rules | UK-PPIS4 | 2026-12-22 |
| plasmo:uk-purge | Great Britain, plastics processing: purging is done at low speed and pressure; some purged material heats itself in contact with air and is put into cold water at once | 1 | rule | UK-PPIS13 | 2026-12-22 |
| plasmo:uk-fume | Great Britain: plastics fume can irritate the eyes, nose and lungs severely, and may contain respiratory sensitisers and carcinogens; the right melt temperature and time in the barrel keep it down; one grade of acetal is safe for 7 minutes at 240 degrees Celsius and 20 at 205 | 7 / 20 | minutes | UK-PPIS13 | 2026-12-22 |
| plasmo:uk-noise | Great Britain: example noise level at injection moulding machines | 97--100 | dB | UK-HSE-PN | 2026-12-22 |
| plasmo:es-cycle | Spain, Técnico en Conformado por Moldeo de Metales y Polímeros (middle grade), length; posts named: setter of injection and low-pressure machines, operator of injection, extrusion and calendering machines, hand moulder, resin and composites operator, rubber vulcanising operator | 2000 | hours | ES-RD387 | 2026-12-22 |
| plasmo:es-cut | Spain 2025, same cycle, cut-off mark of the main group (ESO route): IES La Foia (Ibi, Alicante) 5.20; IES Fernando III (Martos, Jaén) 5.00; IES Virgen del Pilar (Zaragoza) 5.00; these are the only three centres listed | 5.00--5.20 | mark out of 10 | ES-EDU-PL | 2026-12-22 |
| plasmo:fr-job | France, extrusion operator in plastics: noisy and hot workshop, heavy tools, repeated movements, shifts possible; beginner paid about the minimum wage; from CAP to bac level; forklift certificate may be asked; next team leader, line head, maintenance, setting or trainer | 1 | description | FR-CIDJ-EX | 2026-12-22 |
| plasmo:fr-bacpro | France, bac pro Plastiques et composites, level 4: prepares the post, mounts, dismounts and sets the tooling, sets temperature, colourant dose and rate, pilots a production zone; posts production technician, fitter-setter, press setter; sectors cars, aircraft, ships, trains, household appliances, sport, packaging | 4 | level | FR-RNCP38566 | 2026-12-22 |
| plasmo:fr-cqp | France, CQP injection press operator-setter: molten material is pushed under pressure into the cavity of a mould; sets pressure, temperature, speed and injection time; works with robots; greases the mould and the tie bars, purges the screw; large series | 1 | certificate | FR-RNCP38904 | 2026-12-22 |
| plasmo:fr-camp | France, bac pro Plastiques et composites at Plasticampus: 22 weeks of placements in firms; next BTS Europlastics et composites, option tool design or option production | 22 | weeks | FR-PLCAMPUS | 2026-12-22 |
| plasmo:fr-size | France, plastics and composites industry, 2024: employees 203,000, establishments 3,976 | 203000 | employees | FR-POLYVIA | 2026-12-22 |
| plasmo:in-cipet | India, CIPET Chennai 2026-27: diplomas in plastics technology and in plastics mould technology, 3 years after class 10 with maths, science and English; 2 years by direct entry to the second year, after class 12 with physics and chemistry or class 10 and a two-year ITI trade | 3 | years | IN-CIPET | 2026-12-22 |
| plasmo:sa-hipf | Saudi Arabia, Higher Institute for Plastics Industries, Riyadh: one two-year diploma of 84 training weeks in running plastics forming machines; first term 25 hours of English a week, second year 35 hours a week in workshops with industrial machines | 2 | years | SA-HIPF | 2026-12-22 |
| plasmo:sa-hipf-adm | Saudi Arabia, same institute: open to secondary graduates of every stream, not registered in social insurance and not already supported by the Human Resources Development Fund, who pass an interview; free of charge; days from 7:15, Sunday to Thursday, eight hours | 1 | rule | SA-HIPF-R | 2026-12-22 |
| plasmo:br-min | Brazil, short course Operador de Injetores para Termoplásticos: complete primary schooling (nine years); Operador de Injetora e Extrusora de Plástico: second stage of primary school begun | 2 | rules | BR-FIC | 2026-12-22 |
