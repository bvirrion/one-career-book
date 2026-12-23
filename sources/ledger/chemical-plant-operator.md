# Ledger --- Chemical plant operator (prefix `cheop`), Book 2, written 2026-12-22

Pay: chemical industries agreement (France), company agreement of Lanxess in Rotterdam (Netherlands), chemical agreement groups 3 to 5 (Spain), chemical agreement groups VIII to VI (Portugal), floor of the industrial chemicals employers in São Paulo state (Brazil), notice of the state company RCF 2026 (India), minimum wage of the city of Cilegon (Indonesia), Saudi class C, wage percentiles of 51-8091 (United States), ASHE 8113 (United Kingdom). Shared rows used: `indpay`, `indrt`, `plineop`, `chemt`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS625A | INSEE, PCS 2003, unit 625a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/625a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-8091, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-8091.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| CO-NL-LANX | FNV, Lanxess Chemical B.V., cao 2026--2027 | https://www.fnv.nl/getmedia/f5b353e0-8a71-4cff-9923-027284fe097a/177-lanxess-chemical-cao-01-01-2025-tm-31-03-2026-v13052025.pdf?ext=.pdf |
| CO-NL-ICL | FNV, ICL-IP Terneuzen, cao 1 April 2026 to 31 March 2028 | https://www.fnv.nl/getmedia/24ffdcf4-9e5d-446e-a003-23d6d745681a/225-icl-ip-te-rneuzen-cao-01-04-2026-tm-31-03-2028-v18112026.pdf?ext=.pdf |
| CO-BR-VIN | Convenção coletiva de trabalho 2025/2027, chemical employers of São Paulo and the workers' union of Vinhedo | https://sindan.org.br/wp-content/uploads/2025/11/CCT-VINHEDO-2025-2027.pdf |
| CO-IN-RCF | Rashtriya Chemicals and Fertilizers, detailed advertisement, Operator (Chemical) Trainee, 10 April 2026 | https://www.rcfltd.com/files/Final%20Detailed%20Advertisement%20Operator%2010%2004%202026%20Rev(1).pdf |
| CO-ID-BTN | Governor of Banten, decree on the minimum wages of districts and cities 2026, 24 December 2025 | https://ppid.bantenprov.go.id/storage/document/kepgub-banten-upah-minimum-kabupaten-dan-kota-tahun-2026-202512241557.pdf |
| CO-ES-RD178 | Real Decreto 178/2008, Técnico en Planta Química | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2008-3958 |
| CO-FR-AFPA | Afpa, Conducteur d'appareils de l'industrie de la chimie | https://www.afpa.fr/formation-qualifiante/conducteur-d-appareils-de-l-industrie-de-la-chimie |
| CO-US-ONET | O*NET OnLine, Chemical Plant and System Operators 51-8091.00 | https://www.onetonline.org/link/details/51-8091.00 |
| CO-US-ONEQ | O*NET OnLine, Chemical Equipment Operators and Tenders 51-9011.00 | https://www.onetonline.org/link/details/51-9011.00 |
| CO-UK-NCS | National Careers Service, Chemical plant process operator | https://nationalcareers.service.gov.uk/job-profiles/chemical-plant-process-operator |
| IP-FR-CHIM | French agreement of the chemical industries (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-QUI | Spanish agreement of the chemical industry (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-QUI | Portuguese agreement of the chemical industry (as read for `indpay`) | sources/ledger/study-industrial-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| cheop:fr-pcs | France, INSEE's list of trades for unit 625A (operators in charge of large plants in food, chemicals, plastics and energy) names: Opérateur de salle de commande; Rondier polyvalent; Tableautiste (chimie) | 625A | unit | INSEE-PCS625A | 2026-12-23 |
| cheop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625A operators in charge of large plants in food, chemicals, plastics and energy, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 30 000 à 34 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cheop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (cheop:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cheop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (cheop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cheop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (cheop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cheop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (cheop:fr-bts), work taken to start at about 20, age group ages 31--34; the band of ages 27--30 dips below the younger one, so the next older one is taken | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| cheop:us-oes | United States, wages of chemical plant and system operators (SOC 51-8091), May 2025: P10 48,400, P25 60,330, median 78,120, P75 98,660, P90 111,930 | 78120 | USD a year | ONET-W | 2026-12-22 |
| cheop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (cheop:us-oes) | 48400 | USD a year | ONET-W | 2026-12-22 |
| cheop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (cheop:us-oes) | 60330 | USD a year | ONET-W | 2026-12-22 |
| cheop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (cheop:us-oes) | 69220 | USD a year | ONET-W | 2026-12-22 |
| cheop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (cheop:us-oes) | 78120 | USD a year | ONET-W | 2026-12-22 |
| cheop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8113 Chemical and related process operatives, full-time employee jobs (16.0 thousand): gross annual pay, P10 24,238, P25 29,299, median 33,902, P75 42,439 | 33902 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cheop:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (cheop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cheop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (cheop:uk-ashe) | 29300 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cheop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (cheop:uk-ashe) | 31600 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cheop:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (cheop:uk-ashe) | 33900 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| cheop:br-est-2-3 | Estimate, Brazil, 2--3 years: the lowest pay (cheop:br-floor) times half a grade of 3 % (indpay:br-imb-step): 2,295.81 and 2,354.98 x 1.015 | 2330.25--2390.30 | BRL a month | CO-BR-VIN | 2026-12-22 |
| cheop:br-est-5 | Estimate, Brazil, 5 years: the lowest pay (cheop:br-floor) times one grade of 3 % (indpay:br-imb-step): 2,295.81 and 2,354.98 x 1.03 | 2364.68--2425.63 | BRL a month | CO-BR-VIN | 2026-12-22 |
| cheop:br-est-10 | Estimate, Brazil, 10 years: the lowest pay (cheop:br-floor) times two grades of 3 % (indpay:br-imb-step): 2,295.81 and 2,354.98 x 1.0609 | 2435.62--2498.40 | BRL a month | CO-BR-VIN | 2026-12-22 |
| cheop:in-est-2-3 | Estimate, India, 2--3 years: 47,800 (cheop:in-rcf) raised by the 3 % yearly increment of central public companies (indpay:in-bhel), 2 years after training | 50710 | INR a month | CO-IN-RCF | 2026-12-22 |
| cheop:in-est-5 | Estimate, India, 5 years: 47,800 (cheop:in-rcf) raised by the 3 % yearly increment of central public companies (indpay:in-bhel), 4.5 years after training | 54600 | INR a month | CO-IN-RCF | 2026-12-22 |
| cheop:in-est-10 | Estimate, India, 10 years: 47,800 (cheop:in-rcf) raised by the 3 % yearly increment of central public companies (indpay:in-bhel), 9.5 years after training | 63300 | INR a month | CO-IN-RCF | 2026-12-22 |
| cheop:id-est-2-3 | Estimate, Indonesia, 2--3 years: the minimum of Cilegon (cheop:id-cil) times the seniority factor 1.0315 (indpay:id-sen) | 5642000 | IDR a month | CO-ID-BTN | 2026-12-22 |
| cheop:id-est-5 | Estimate, Indonesia, 5 years: the minimum of Cilegon (cheop:id-cil) times the seniority factor 1.064 (indpay:id-sen) | 5820000 | IDR a month | CO-ID-BTN | 2026-12-22 |
| cheop:id-est-10 | Estimate, Indonesia, 10 years: the minimum of Cilegon (cheop:id-cil) times the seniority factor 1.1677 (indpay:id-sen) | 6387000 | IDR a month | CO-ID-BTN | 2026-12-22 |
| cheop:fr-place | France: coefficients 175 to 190 on entry, 205 from two years, 225 at five, 250 at ten, assumed by this book | 175--250 | coefficient | IP-FR-CHIM | 2026-12-22 |
| cheop:fr-afpa | France, public course: about 6 months (980 hours) to the title of apparatus operator of the chemical industry, at the level of a CAP; three modules (physical operations such as filtration and crystallisation; a chemical reaction; a complex operation such as distillation), six weeks in a firm | 980 | hours | CO-FR-AFPA | 2026-12-22 |
| cheop:fr-job | France, same page: valves to open and shut, machines to watch, temperature, pressure and flow, faults to find, product to fill into drums, pails, bags; posts: production operator, line operator, control-room operator, operator on rounds | 4 | posts | CO-FR-AFPA | 2026-12-22 |
| cheop:fr-age | France, same page: reading, writing and counting asked; under 18 it is hard to be taken by plants of the highest hazard class (Seveso) and by those that work in teams | 18 | years | CO-FR-AFPA | 2026-12-22 |
| cheop:fr-next | France, same page: a further course leads to production technician of the chemical industry, at the level of a vocational baccalaureate | 1 | step | CO-FR-AFPA | 2026-12-22 |
| cheop:nl-lanx | Netherlands, Lanxess, monthly pay April 2026, minimum, middle, maximum: E 3,129, 3,558, 3,987; F 3,266, 3,757, 4,248; G 3,476, 4,043, 4,608; H 3,781, 4,441, 5,101; I 4,154, 4,918, 5,680; a thirteenth month | 3129--5680 | EUR a month | CO-NL-LANX | 2026-12-22 |
| cheop:nl-post | Netherlands, same agreement: learner operator E, field operator F, panel operator G, all-round operator H, support operator and assistant shift supervisor I; the years are assumed by this book | 5 | groups | CO-NL-LANX | 2026-12-22 |
| cheop:nl-shift | Netherlands, same agreement: 30.5 % on top of the monthly pay for round-the-clock work in five teams | 30.5 | % | CO-NL-LANX | 2026-12-22 |
| cheop:nl-old | Netherlands, same agreement: from age 57 overtime cannot be imposed | 57 | years | CO-NL-LANX | 2026-12-22 |
| cheop:nl-cert | Netherlands, same agreement: a training and promotion plan for operators who do not have all certificates yet | rule | text | CO-NL-LANX | 2026-12-22 |
| cheop:nl-icl | Netherlands, ICL-IP Terneuzen, posts in production: process operator in training (work-and-learn route), second process operator, first process operator, leader of the day shift | 4 | posts | CO-NL-ICL | 2026-12-22 |
| cheop:es-place | Spain, chemical agreement: group 3 on entry, group 4 from two years, group 5 at ten years, assumed by this book | 3--5 | groups | IP-ES-QUI | 2026-12-22 |
| cheop:es-tit | Spain, Técnico en Planta Química, middle-grade title: 2000 hours; posts such as operator in chemical treatment, distillation and reaction, filtration, water treatment, oil and gas refining, fertiliser equipment | 2000 | hours | CO-ES-RD178 | 2026-12-22 |
| cheop:pt-place | Portugal, chemical agreement: group IX on entry, VIII from two years, VII at five, VI at ten, assumed by this book | VI--IX | groups | IP-PT-QUI | 2026-12-22 |
| cheop:br-floor | Brazil, São Paulo state, November 2025: lowest pay 2,295.81 reais a month in firms of up to 49 employees and 2,354.98 from 50 | 2295.81--2354.98 | BRL a month | CO-BR-VIN | 2026-12-22 |
| cheop:in-rcf | India, RCF, April 2026: stipend 22,000 rupees a month and free shared lodging during six months of training on the job; then operator grade II, scale 22,000--60,000, about 47,800 a month in all | 22000--47800 | INR a month | CO-IN-RCF | 2026-12-22 |
| cheop:in-entry | India, same notice: a science degree in chemistry with the national certificate of attendant operator, or a diploma in chemical engineering with a year of training after it; 55 % of marks; upper age 30 in the general category; 188 places | 188 / 30 / 55 | places / years / % | CO-IN-RCF | 2026-12-22 |
| cheop:in-test | India, same notice: online test of 100 questions in 90 minutes, 80 on the subject and 20 on English, numbers, reasoning and general knowledge; then a skill test | 100 / 90 | questions / minutes | CO-IN-RCF | 2026-12-22 |
| cheop:in-shift | India, same notice: rotating shifts, nights included; open to all genders | rule | text | CO-IN-RCF | 2026-12-22 |
| cheop:id-cil | Indonesia, Banten, legal minimum wage of 2026 in the city of Cilegon | 5469922.59 | IDR a month | CO-ID-BTN | 2026-12-22 |
| cheop:us-tasks | United States, chemical plant and system operators: watch recorders, flow meters and panel lights; change settings; draw samples; note process data; patrol the tanks | 5 | tasks | CO-US-ONET | 2026-12-22 |
| cheop:us-ctx | United States, same group: safety clothing daily 100 %; more than 40 hours a week 82 %; time pressure daily 78 %; contaminants daily 69 %; noise daily 63 %; outdoors in all weathers daily 56 %; high places daily 49 %; hazardous conditions daily 49 %; pace set by the equipment extremely important 47 % | 100 / 82 / 78 / 69 / 63 / 56 / 49 / 49 / 47 | % of answers | CO-US-ONET | 2026-12-22 |
| cheop:us-edu | United States, same group, asked of a new hire: high-school diploma 68 %, certificate after school 30 %; training on the job from a few days to one year | 68 / 30 / 1 | % / % / year | CO-US-ONET | 2026-12-22 |
| cheop:us-emp | United States, same group: 16,700 employees in 2025; employment expected to fall by 1 % or more by 2035; 1,300 openings a year | 16700 / 1300 | employees / openings | CO-US-ONET | 2026-12-22 |
| cheop:us-equip | United States, chemical equipment operators and tenders: observe safety rules against fire and explosion; patrol for leaks; shut equipment down if needed; exactness extremely important 96 %; hazardous conditions daily 79 %; breathing or other special protection daily 66 % | 96 / 79 / 66 | % of answers | CO-US-ONEQ | 2026-12-22 |
| cheop:us-stand | United States, chemical equipment operators: standing always 40 %, more than half the time 40 %; plant operators: sitting less than half the time 36 %, about half the time 29 % | 40 / 40 / 36 / 29 | % of answers | CO-US-ONEQ | 2026-12-22 |
| cheop:uk-job | United Kingdom, chemical plant process operator: products such as paints, plastics, solvents, cosmetics; set up machinery, mix and load raw materials into tanks, watch instruments, take samples, pack, clean and maintain the lines | 6 | tasks | CO-UK-NCS | 2026-12-22 |
| cheop:uk-route | United Kingdom, same page: process operative level 2 apprenticeship, or level 3 apprenticeships for technicians, two to three years; some GCSEs, or five at grades 9 to 4 for level 3; direct application is possible; forklift training helps | 2--3 | years | CO-UK-NCS | 2026-12-22 |
| cheop:uk-pay | United Kingdom, same page: 22,000 pounds for a starter and 34,000 with experience; 40 to 44 hours a week, evenings and weekends | 22000--34000 | GBP a year | CO-UK-NCS | 2026-12-22 |
| cheop:uk-next | United Kingdom, same page, next steps: shift supervision, quality control, machine maintenance, health and safety, training | 5 | fields | CO-UK-NCS | 2026-12-22 |
