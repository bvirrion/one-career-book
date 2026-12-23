# Ledger --- Composites technician (prefix `compo`), Book 2, written 2026-12-22

Pay: collective agreements of plastics, chemicals and metalworking in Europe, public companies in India and Brazil, public scale in Saudi Arabia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `plasmo`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS625C | INSEE, PCS 2003, unit 625c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/625c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-2051, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2051.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-IN-HAL | HAL Nashik, operators on tenure basis, December 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-QUIG | XXI Convenio general de la industria química, group definitions (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-MET | Madeira metal agreement 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-FL | O*NET OnLine, Fiberglass Laminators and Fabricators 51-2051.00 | https://www.onetonline.org/link/details/51-2051.00 |
| US-EVCC | Everett Community College, Aerospace Composites Technician Certificate, catalogue 2026--2027 | https://everettcc.smartcatalogiq.com/en/2026-2027/catalog/degrees-and-certificates/composites/aerospace-composites-technician-certificate |
| US-GTCC | Guilford Technical Community College, Composite Technology Programs | https://gtcc.edu/academics/academic-programs/programs/manufacturing-transportation-construction/amqcp-composite-technology-programs.php |
| UK-ST0094 | Skills England, occupation OCC0094 Composites technician | https://skillsengland.education.gov.uk/occupations/OCC0094 |
| UK-ST0094A | Skills England, apprenticeship standard ST0094 Composites technician | https://skillsengland.education.gov.uk/apprenticeships/st0094-v1-1 |
| UK-HSE-PP14 | Health and Safety Executive, Plastics Processing Sheet No 14, Styrene control in fibre-reinforced plastics contact moulding | https://www.hse.gov.uk/pubns/ppis14.pdf |
| ES-RD1153 | Real Decreto 1153/2021, curso de especialización en Materiales compuestos en la industria aeroespacial | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2022-1056 |
| FR-RNCP39881 | France compétences, RNCP39881, opérateur matériaux composites hautes performances | https://www.francecompetences.fr/recherche/rncp/39881/ |
| FR-CIDJ-ST | CIDJ, Stratifieur mouliste / Stratifieuse mouliste | https://www.cidj.com/s-orienter/metiers/stratifieur-mouliste-stratifieuse-mouliste |
| ID-PTDI | PT Dirgantara Indonesia, news of 2 September 2026 on its training centre | https://indonesian-aerospace.com/en/media/news/detail/1797/aerospace-industry-needs-ready-to-work-human-resources-ptdi-strengthens-training-center |
| BR-FIC | Ministério da Educação, guide of short courses (Guia Pronatec de cursos FIC), as read for `indrt` | sources/ledger/study-industrial-routes.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| compo:fr-pcs | France, INSEE's list of trades for unit 625C (other skilled operators of the chemical (with pharmacy) and plastics industries) names: Mouleur stratifieur | 625C | unit | INSEE-PCS625C | 2026-12-23 |
| compo:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625C other skilled operators of the chemical (with pharmacy) and plastics industries, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| compo:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (compo:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| compo:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (compo:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| compo:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (compo:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| compo:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (compo:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| compo:us-oes | United States, wages of Fiberglass Laminators and Fabricators (SOC 51-2051), May 2025: P10 36,910, P25 39,430, median 46,880, P75 54,490, P90 63,760 | 46880 | USD a year | ONET-W | 2026-12-22 |
| compo:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (compo:us-oes) | 36910 | USD a year | ONET-W | 2026-12-22 |
| compo:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (compo:us-oes) | 39430 | USD a year | ONET-W | 2026-12-22 |
| compo:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (compo:us-oes) | 43160 | USD a year | ONET-W | 2026-12-22 |
| compo:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (compo:us-oes) | 46880 | USD a year | ONET-W | 2026-12-22 |
| compo:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8114 Plastics process operatives, full-time employee jobs (10.0 thousand): gross annual pay, P20 23,826, P25 24,560, median 31,678 | 31678 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| compo:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (compo:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| compo:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (compo:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| compo:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (compo:uk-ashe) | 28120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| compo:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (compo:uk-ashe) | 31680 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| compo:br-est-5 | Estimate, Brazil, 5 years: the entry range (indpay:br-imb-op, indpay:br-imb-tec) times one grade of 3 % (indpay:br-imb-step): 2,096.15 x 1.03; 2,642.33 x 1.03 | 2159.03--2721.60 | BRL a month | IP-BR-IMB | 2026-12-22 |
| compo:br-est-10 | Estimate, Brazil, 10 years: the entry range (indpay:br-imb-op, indpay:br-imb-tec) times two grades of 3 % (indpay:br-imb-step): 2,096.15 x 1.0609; 2,642.33 x 1.0609 | 2223.81--2803.25 | BRL a month | IP-BR-IMB | 2026-12-22 |
| compo:in-est-2-3 | Estimate, India, 2--3 years: the first step (indpay:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 486,024 x 1.03^2.5 | 523300 | INR a year | IP-IN-HAL | 2026-12-22 |
| compo:in-est-5 | Estimate, India, 5 years: the first step (indpay:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 486,024 x 1.03^5 | 563440 | INR a year | IP-IN-HAL | 2026-12-22 |
| compo:in-est-10 | Estimate, India, 10 years: the first step (indpay:in-hal-y) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 486,024 x 1.03^10 | 653180 | INR a year | IP-IN-HAL | 2026-12-22 |
| compo:fr-place | France, metalworking agreement: a composites operator in class 4 at entry, class 5 after two years, 6 after five, 7 after ten, all assumed by this book | 4 | classes | IP-FR-MET | 2026-12-22 |
| compo:es-place | Spain, chemical industry agreement: composites worker in groups 2 to 3 at entry, group 3 until five years, group 4 after ten, assumed by this book | 3 | groups | IP-ES-QUIG | 2026-12-22 |
| compo:pt-place | Portugal, Madeira metal agreement: composites worker in grade 9 at entry, 8 after two years, 7 after five, 6 after ten, assumed by this book | 4 | grades | IP-PT-MET | 2026-12-22 |
| compo:us-tasks | United States, fibreglass laminators: inspect, clean and assemble moulds; wax them; choose cut mats and cloth; mix catalyst into resin; press the wet layers into the mould and smooth out bubbles; cure at room temperature, under heat lamps or in ovens; trim with diamond wheels; measure, look and tap for bubbles or dead spots; repair faulty parts | 9 | tasks | US-ONET-FL | 2026-12-22 |
| compo:us-jobs | United States, fibreglass laminators, employees in 2025; openings a year 1,700; growth to 2035 5 to 6 % | 16300 | jobs | US-ONET-FL | 2026-12-22 |
| compo:us-hands | United States, fibreglass laminators who use their hands almost all the time | 78 | % | US-ONET-FL | 2026-12-22 |
| compo:us-gear | United States, fibreglass laminators who wear breathing protection or another special suit every day 88, common protective equipment every day 97 | 88 / 97 | % | US-ONET-FL | 2026-12-22 |
| compo:us-near | United States, fibreglass laminators who work very close to others, nearly touching | 57 | % | US-ONET-FL | 2026-12-22 |
| compo:us-haz | United States, fibreglass laminators exposed to hazardous conditions every day | 55 | % | US-ONET-FL | 2026-12-22 |
| compo:us-rep | United States, fibreglass laminators who make repeated movements more than half the time | 48 | % | US-ONET-FL | 2026-12-22 |
| compo:us-stand | United States, fibreglass laminators who stand almost all the time | 97 | % | US-ONET-FL | 2026-12-22 |
| compo:us-resp | United States, fibreglass laminators with a very high responsibility for the results of others | 42 | % | US-ONET-FL | 2026-12-22 |
| compo:us-entry | United States, fibreglass laminators: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-FL | 2026-12-22 |
| compo:us-evcc | United States, Everett Community College, Aerospace Composites Technician certificate: two courses of 20 credits each, all passed with a grade C or better; a certificate on its own or a first step to a two-year degree | 40 | credits | US-EVCC | 2026-12-22 |
| compo:us-gtcc | United States, Guilford Technical Community College (North Carolina), short courses: fundamentals of composite fabrication, 4 weeks; vacuum infusion, 7 days; moulds, 7 days; adhesive bonding, 5 days | 4 | weeks | US-GTCC | 2026-12-22 |
| compo:uk-role | United Kingdom, composites technician: makes parts from a resin and a reinforcement (carbon, glass, Kevlar), mixing them or using a pre-prepared material; manual dexterity; batches, small-scale production facilities; quality checks, records; alone or in a team with little supervision | 1 | description | UK-ST0094 | 2026-12-22 |
| compo:uk-prod | United Kingdom, composites technician: industries aerospace, automotive, construction, furniture, marine, medical, motorsport, oil and gas, rail, renewables; products such as doors, prosthetic limbs, shower trays, tennis rackets | 10 | industries | UK-ST0094 | 2026-12-22 |
| compo:uk-duties | United Kingdom, composites technician: prepares mould tools and materials; follows technical instructions; checks size, appearance and weight, takes samples for the laboratory; checks tools for the next use; keeps traceability records; hands over to the next shift; keeps waste apart | 7 | duties | UK-ST0094 | 2026-12-22 |
| compo:uk-emp | United Kingdom, composites technician standard, written with Aerotron, LM Wind Power, McLaren Racing, Multi-Ply, the National Composites Centre and Teledyne CML Composites among others | 6 | employers | UK-ST0094A | 2026-12-22 |
| compo:uk-styrene | Great Britain: styrene vapour from the resin irritates nose, throat, lungs, eyes and skin, and may cause headache, drowsiness and difficulty in concentrating; long exposure may affect memory and colour vision; limit 100 parts per million over eight hours, 250 over 15 minutes | 100 / 250 | ppm | UK-HSE-PP14 | 2026-12-22 |
| compo:uk-factors | Great Britain, styrene: the vapour breathed depends on spray or hand lay-up, on the position of the head to the brush or roller, on the resin used in a day, the size of the part and the room | 5 | factors | UK-HSE-PP14 | 2026-12-22 |
| compo:es-spec | Spain, specialisation course Materiales compuestos en la industria aeroespacial, length; posts: hand laminator, operator of tape-laying machines, of autoclave and curing oven, of the machining of composite parts, inspector; open to holders of one of five higher technician diplomas; no regulated profession | 600 | hours | ES-RD1153 | 2026-12-22 |
| compo:es-sector | Spain, preamble of the same course: the country is presented as a leader in the making of key composite parts for aircraft | 1 | statement | ES-RD1153 | 2026-12-22 |
| compo:fr-cqpm | France, opérateur matériaux composites hautes performances, level 3: lays pre-impregnated fabrics, laminates dry fabric with resin, injects or infuses resin; solid parts or sandwich with a light core; repairs parts; polymerisation; full traceability; works mostly standing, in a workshop, a grey room or a clean room; days or crews; sectors aircraft, rail, boats, cars, wind power, medical | 3 | level | FR-RNCP39881 | 2026-12-22 |
| compo:fr-cidj | France, stratifieur mouliste: prepares mould and reinforcements, coats the mould, lays the layers and drives out air bubbles, dries, deburrs, sands and polishes; may specialise as a drapeur of pre-impregnated fabrics; good sight, skilled hands and a sense of touch for surfaces; mask compulsory for some operations; dust and solvent smells; teams of 2 or 3; day or 2x8, 3x8 crews | 1 | description | FR-CIDJ-ST | 2026-12-22 |
| compo:fr-next | France, stratifieur mouliste: may specialise in a technique, become team leader or workshop manager, move to quality control, methods or scheduling, or set up a business; a CAP in building or joinery can be a starting point | 5 | moves | FR-CIDJ-ST | 2026-12-22 |
| compo:id-ptdi | Indonesia, aircraft maker PTDI in Bandung: training centre opened on 29 August 2026; since January 17 kinds of training with 140 participants, 60 of them sent to Korea Aerospace Industries | 140 | participants | ID-PTDI | 2026-12-22 |
| compo:br-min | Brazil, short course Laminador de Plástico: second stage of primary school begun | 1 | rule | BR-FIC | 2026-12-22 |
