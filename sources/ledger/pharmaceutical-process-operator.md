# Ledger --- Pharmaceutical process operator (prefix `phaop`), Book 2, written 2026-12-22

Pay: INSEE unit 625C (France), company agreement of the tablet maker Delpharm Meppel (Netherlands), chemical agreement groups 2 to 4 (Spain), chemical agreement (Portugal, estimate: the agreement of the medicine makers was not found), chemical floor of São Paulo state (Brazil, estimate), notice of the state company HLL Lifecare 2026 (India), sectoral minimum for medicines in Central Java (Indonesia), Saudi class C, wage percentiles of 51-9023 (United States), ASHE 8113 (United Kingdom). Shared rows used: `cheop`, `indpay`, `indrt`, `biot`, `plineop`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9023, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9023.00 |
| IR-ID-SPEK | Indonesian list of vocational programmes of 2016 (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| CO-BR-VIN | Convenção coletiva 2025/2027, chemical employers of São Paulo (as read for `cheop`) | https://sindan.org.br/wp-content/uploads/2025/11/CCT-VINHEDO-2025-2027.pdf |
| IP-ES-QUI | Spanish agreement of the chemical industry (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-QUI | Portuguese agreement of the chemical industry (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Governor of Central Java, decree 100.3.3.1/504 of 2025, provincial and sectoral minimum wages 2026 | https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-504_th_2025/sk_100.3.3.1-504_th_2025_auten.pdf |
| PH-NL-DELP | FNV, Delpharm Meppel, cao 1 July 2025 to 30 June 2026 | https://www.fnv.nl/getmedia/86c31892-7047-49ce-82d0-3a9d47b139b3/15-delpharm-meppel-cao-01-07-2025-tm-30-06-2026-v15122025.pdf?ext=.pdf |
| PH-IN-HLL | HLL Lifecare, career opportunities, Kanagala factory, 12 August 2026 | https://www.lifecarehll.com/file/download/reference/1ef619e8db0fbdda6140ec29412b3ba0hYSHfHk |
| PH-ES-RD832 | Real Decreto 832/2014, Técnico Superior en Fabricación de productos farmacéuticos, biotecnológicos y afines | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2014-10872 |
| PH-FR-RNCP | France compétences, RNCP41775, Conducteur de ligne de conditionnement | https://www.francecompetences.fr/recherche/rncp/41775/ |
| PH-UK-SE | Skills England, occupational map, Science manufacturing process operative | https://occupational-maps.skillsengland.education.gov.uk/maps/occupation/OCC0422 |
| PH-US-ONET | O*NET OnLine, Mixing and Blending Machine Setters, Operators, and Tenders 51-9023.00 | https://www.onetonline.org/link/details/51-9023.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| phaop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625C Autres opérateurs et ouvriers qualifiés de la chimie (y.c. pharmacie) et de la plasturgie, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| phaop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (phaop:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| phaop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (phaop:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| phaop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (phaop:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| phaop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (phaop:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| phaop:us-oes | United States, wages of mixing and blending machine operators (SOC 51-9023), May 2025: P10 36,790, P25 42,850, median 48,990, P75 59,860, P90 70,200 | 48990 | USD a year | ONET-W | 2026-12-22 |
| phaop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (phaop:us-oes) | 36790 | USD a year | ONET-W | 2026-12-22 |
| phaop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (phaop:us-oes) | 42850 | USD a year | ONET-W | 2026-12-22 |
| phaop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (phaop:us-oes) | 45920 | USD a year | ONET-W | 2026-12-22 |
| phaop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (phaop:us-oes) | 48990 | USD a year | ONET-W | 2026-12-22 |
| phaop:br-est-0 | Estimate, Brazil, 0 years: the lowest pay of chemical firms with 50 employees and more (cheop:br-floor) | 2354.98 | BRL a month | CO-BR-VIN | 2026-12-22 |
| phaop:br-est-2-3 | Estimate, Brazil, 2--3 years: the lowest pay of chemical firms with 50 employees and more (cheop:br-floor) times one grade of 3 % (indpay:br-imb-step), as a technical school diploma is common in this trade: 2,354.98 x 1.03 | 2425.63 | BRL a month | CO-BR-VIN | 2026-12-22 |
| phaop:br-est-5 | Estimate, Brazil, 5 years: the lowest pay of chemical firms with 50 employees and more (cheop:br-floor) times two grades of 3 % (indpay:br-imb-step), as a technical school diploma is common in this trade: 2,354.98 x 1.0609 | 2498.40 | BRL a month | CO-BR-VIN | 2026-12-22 |
| phaop:br-est-10 | Estimate, Brazil, 10 years: the lowest pay of chemical firms with 50 employees and more (cheop:br-floor) times three grades of 3 % (indpay:br-imb-step), as a technical school diploma is common in this trade: 2,354.98 x 1.0927 | 2573.29 | BRL a month | CO-BR-VIN | 2026-12-22 |
| phaop:in-est-0 | Estimate, India, 0 years: 19,770 rupees after three years of experience (phaop:in-hll), moved by the 3 % yearly increment of central public companies (indpay:in-bhel): x 0.9151 | 18090 | INR a month | PH-IN-HLL | 2026-12-22 |
| phaop:in-est-5 | Estimate, India, 5 years: 19,770 rupees after three years of experience (phaop:in-hll), moved by the 3 % yearly increment of central public companies (indpay:in-bhel): x 1.0609 | 20970 | INR a month | PH-IN-HLL | 2026-12-22 |
| phaop:in-est-10 | Estimate, India, 10 years: 19,770 rupees after three years of experience (phaop:in-hll), moved by the 3 % yearly increment of central public companies (indpay:in-bhel): x 1.2299 | 24310 | INR a month | PH-IN-HLL | 2026-12-22 |
| phaop:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (phaop:id-jt, phaop:id-jt) times the seniority factor 1.0315 (indpay:id-sen) | 2401000--2401000 | IDR a month | IP-ID-JT | 2026-12-22 |
| phaop:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (phaop:id-jt, phaop:id-jt) times the seniority factor 1.064 (indpay:id-sen) | 2477000--2477000 | IDR a month | IP-ID-JT | 2026-12-22 |
| phaop:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (phaop:id-jt, phaop:id-jt) times the seniority factor 1.1677 (indpay:id-sen) | 2718000--2718000 | IDR a month | IP-ID-JT | 2026-12-22 |
| phaop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8113 Chemical and related process operatives, full-time employee jobs (16.0 thousand): gross annual pay, P10 24,238, P20 28,203, P30 30,305, P40 32,417, median 33,902 | 33902 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| phaop:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 2026 for a full-time year (indpay:uk-floor), just above the 10th percentile of chemical and related process operatives (phaop:uk-ashe), below the group's median because the US median of mixing operators is below that of chemical plant operators (phaop:us-oes, cheop:us-oes) | 24784.5 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| phaop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 20th percentile of chemical and related process operatives (phaop:uk-ashe), below the group's median because the US median of mixing operators is below that of chemical plant operators (phaop:us-oes, cheop:us-oes) | 28203 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| phaop:uk-est-5 | Estimate, United Kingdom, 5 years: the 30th percentile of chemical and related process operatives (phaop:uk-ashe), below the group's median because the US median of mixing operators is below that of chemical plant operators (phaop:us-oes, cheop:us-oes) | 30305 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| phaop:uk-est-10 | Estimate, United Kingdom, 10 years: the 40th percentile of chemical and related process operatives (phaop:uk-ashe), below the group's median because the US median of mixing operators is below that of chemical plant operators (phaop:us-oes, cheop:us-oes) | 32417 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| phaop:fr-line | France, industry certificate, line operator in the packing of medicines: runs primary or secondary packing lines by the rules of good manufacturing practice; prepares production; first technical help (dismantling, cleaning, checks of tools, simple changes of format, settings); records every operation so that it can be traced | 4 | activities | PH-FR-RNCP | 2026-12-22 |
| phaop:fr-emp | France, same sheet: employers are the medicine companies; posts: packing equipment operator, automated line operator | 2 | posts | PH-FR-RNCP | 2026-12-22 |
| phaop:nl-tab | Netherlands, Delpharm Meppel, monthly pay July 2025 at 70 %, 100 % and 120 %: scale 4 2,618; 3,740; 4,489; scale 5 2,904; 4,147; 4,976; 85 % of scale 4 derived 3,179; scale 7 at 100 % 5,042 | 2618--5042 | EUR a month | PH-NL-DELP | 2026-12-22 |
| phaop:nl-post | Netherlands, same agreement: production operator and warehouse operator in scale 4, all-round production operator and pharma mechanic in 5, analyst in 6, group leader production in 7; the rise in the scale with the years is assumed by this book | 4--7 | scales | PH-NL-DELP | 2026-12-22 |
| phaop:nl-shift | Netherlands, same agreement: extra pay for two shifts 13.5 %, three 21.5 %, four 28 % | 13.5--28 | % | PH-NL-DELP | 2026-12-22 |
| phaop:nl-start | Netherlands, same agreement: people without enough experience for the post start in a lower scale than the one of the post; the rise depends on the yearly review | rule | text | PH-NL-DELP | 2026-12-22 |
| phaop:es-place | Spain: groups 2 and 3 for the first years, group 4 at ten, assumed by this book | 2--4 | groups | IP-ES-QUI | 2026-12-22 |
| phaop:es-tit | Spain, Técnico Superior en Fabricación de productos farmacéuticos, biotecnológicos y afines: 2000 hours; private or public companies, production or packing; posts such as control technician, bioreactor team leader, supervisor of a production or packing area | 2000 | hours | PH-ES-RD832 | 2026-12-22 |
| phaop:pt-place | Portugal: groups X, IX, VIII and VII for the years, assumed by this book | VII--X | groups | IP-PT-QUI | 2026-12-22 |
| phaop:in-hll | India, HLL Lifecare, August 2026: senior production assistant (pharma): diploma in pharmacy or a science degree, three years of experience in the production of a medicine plant or similar; scale 10,000--20,000, about 19,770 rupees a month in all; two places; two-year contract, can be extended | 19770 / 2 | INR a month / places | PH-IN-HLL | 2026-12-22 |
| phaop:in-iti | India, same notice: production assistant: trade certificate as fitter or electrician, five years of experience; about 17,793 a month | 17793 | INR a month | PH-IN-HLL | 2026-12-22 |
| phaop:id-jt | Indonesia, Central Java, sectoral minimum wage of the province 2026, makers of medicines for people, medium and large firms | 2327692.98 | IDR a month | IP-ID-JT | 2026-12-22 |
| phaop:id-smk | Indonesia, vocational secondary schools, list of 2016: industrial pharmacy, and clinical and community pharmacy | 2 | programmes | IR-ID-SPEK | 2026-12-22 |
| phaop:us-tasks | United States, mixing and blending machine operators: read the work order; weigh or measure the ingredients; start the machine and mix for the time set; watch the equipment; stop it when the quality is reached and pump the mixture on | 5 | tasks | PH-US-ONET | 2026-12-22 |
| phaop:us-ctx | United States, same group: protective or safety clothing daily 100 %; standing almost all the time 77 %; time pressure daily 85 %; contaminants daily 84 %; noise daily 61 %; exactness extremely important 68 %; 40 hours a week 70 %, more 30 %; hands always in use 63 % | 100 / 77 / 85 / 84 / 61 / 68 / 70 / 63 | % of answers | PH-US-ONET | 2026-12-22 |
| phaop:us-mask | United States, same group: special protection such as breathing apparatus daily 45 % | 45 | % of answers | PH-US-ONET | 2026-12-22 |
| phaop:us-edu | United States, same group, asked of a new hire: high-school diploma 80 % | 80 | % of answers | PH-US-ONET | 2026-12-22 |
| phaop:us-emp | United States, same group, all industries: 97,300 employees in 2025; employment expected to fall by 1 % or more by 2035; 7,900 openings a year | 97300 / 7900 | employees / openings | PH-US-ONET | 2026-12-22 |
| phaop:uk-job | United Kingdom, science manufacturing process operative, products such as drugs, proteins, solvents: check and prepare materials, run the plant by standard operating procedures, watch the process and act on deviations, keep the work area, complete the records; reports to a shift manager or team leader | 5 | duties | PH-UK-SE | 2026-12-22 |
| phaop:uk-cond | United Kingdom, same page: shift work, sites often run all day and all year; highly regulated; protective equipment; some places physically demanding | 24 | hours a day | PH-UK-SE | 2026-12-22 |
