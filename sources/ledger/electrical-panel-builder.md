# Ledger --- Electrical panel builder (prefix `panelb`), Book 2, written 2026-12-22

Pay: INSEE pay bands of qualified electrical wirers (France); metal agreements (Netherlands, Madrid region) with placing assumed; electrical goods agreement (Portugal); floor of the Manaus convention (Brazil);
estimate from the BHEL semi-skilled scale (India); Jakarta minimum wage (Indonesia); Saudi class C; wage percentiles (United States); two ASHE groups (United Kingdom).
Shared rows used: `indpay`, `elec`, `elasm` (Manaus convention, American employment, British solder leaflet), `autotec` and `elasm` (ASHE estimates), `indrt`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-2028, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2022.00 |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, basic pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| FR-REAC-MCI | Ministry of Labour, professional title Monteur câbleur intégrateur en équipements électroniques et électrotechniques, reference of activities and skills, February 2021 | https://certifpro.francecompetences.fr/api/fiches/refActivity/20863/203644 |
| FR-AFPA-MC | Afpa, Monteur câbleur en électricité | https://www.afpa.fr/formation-professionnalisante/securisation-des-parcours-et-orientation-dans-le-travail-temporaire-monteur-cableur-en-electricite |
| NL-KM-IND | KiesMBO, Eerste monteur elektrotechnische industriële installaties en systemen | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/eerste-monteur-elektrotechnische-industriele-installaties-en-systemen/ |
| BR-SENAI-MEE | SENAI-SP, Montador de Equipamentos Elétricos | https://www.sp.senai.br/curso/montador-de-equipamentos-eletricos/107834 |
| US-ONET-EMA | O*NET OnLine, Electromechanical Equipment Assemblers 51-2023.00 | https://www.onetonline.org/link/details/51-2023.00 |
| UK-SE-0432 | Skills England, apprenticeship Engineering fitter ST0432 | https://skillsengland.education.gov.uk/apprenticeships/st0432 |
| UK-HSE-TEST | Health and Safety Executive, Safety in electrical testing at work, INDG354 | https://www.hse.gov.uk/pubns/indg354.pdf |
| UK-NCS-ELE | National Careers Service, Electrician | https://nationalcareers.service.gov.uk/job-profiles/electrician |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| panelb:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 622C qualified electrical wirers, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (panelb:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (panelb:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (panelb:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (panelb:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:us-oes | United States, wages of Electrical, Electronic, and Electromechanical Assemblers (SOC 51-2028), May 2025: P10 35,350, P25 38,380, median 45,850, P75 51,670, P90 62,950 | 45850 | USD a year | ONET-W | 2026-12-22 |
| panelb:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (panelb:us-oes) | 35350 | USD a year | ONET-W | 2026-12-22 |
| panelb:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (panelb:us-oes) | 38380 | USD a year | ONET-W | 2026-12-22 |
| panelb:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (panelb:us-oes) | 42120 | USD a year | ONET-W | 2026-12-22 |
| panelb:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (panelb:us-oes) | 45850 | USD a year | ONET-W | 2026-12-22 |
| panelb:br-est-5 | Estimate, Brazil, 5 years: the two floors of the Manaus convention (elasm:br-cct) times one grade of 3 % (indpay:br-imb-step): x 1.03 | 2058.1--2678.0 | BRL a month | IP-BR-IMB | 2026-12-22 |
| panelb:br-est-10 | Estimate, Brazil, 10 years: the two floors of the Manaus convention (elasm:br-cct) times two grades of 3 % (indpay:br-imb-step): x 1.0609 | 2119.85--2758.34 | BRL a month | IP-BR-IMB | 2026-12-22 |
| panelb:in-est-0 | Estimate, India, 0 years: the semi-skilled scale of the public company BHEL (24,000 basic pay, indpay:in-bhel) x (1 + 59.1 % dearness allowance, indpay:in-ida), 3 % more a year, 0 years | 38180 | INR a month | IP-IN-BHEL | 2026-12-22 |
| panelb:in-est-2-3 | Estimate, India, 2--3 years: the semi-skilled scale of the public company BHEL (24,000 basic pay, indpay:in-bhel) x (1 + 59.1 % dearness allowance, indpay:in-ida), 3 % more a year, 3 years | 41720 | INR a month | IP-IN-BHEL | 2026-12-22 |
| panelb:in-est-5 | Estimate, India, 5 years: the semi-skilled scale of the public company BHEL (24,000 basic pay, indpay:in-bhel) x (1 + 59.1 % dearness allowance, indpay:in-ida), 3 % more a year, 5 years | 44270 | INR a month | IP-IN-BHEL | 2026-12-22 |
| panelb:in-est-10 | Estimate, India, 10 years: the semi-skilled scale of the public company BHEL (24,000 basic pay, indpay:in-bhel) x (1 + 59.1 % dearness allowance, indpay:in-ida), 3 % more a year, 10 years | 51320 | INR a month | IP-IN-BHEL | 2026-12-22 |
| panelb:uk-est-0 | Estimate, United Kingdom, 0 years: 10th percentile, not under the legal minimum of the full-time pay of assemblers of electrical goods (elasm:uk-ashe) and of electrical trades not named elsewhere (autotec:uk-ashe), as a range | 24780--31230 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| panelb:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 25th percentile of the full-time pay of assemblers of electrical goods (elasm:uk-ashe) and of electrical trades not named elsewhere (autotec:uk-ashe), as a range | 25950--37900 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| panelb:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of assemblers of electrical goods (elasm:uk-ashe) and of electrical trades not named elsewhere (autotec:uk-ashe), as a range | 27280--43030 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| panelb:uk-est-10 | Estimate, United Kingdom, 10 years: median of the full-time pay of assemblers of electrical goods (elasm:uk-ashe) and of electrical trades not named elsewhere (autotec:uk-ashe), as a range | 28610--48150 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| panelb:nl-place | Netherlands, metal and engineering agreement: the panel builder placed in group D, assumed by this book | D | group | IP-NL-MT | 2026-12-22 |
| panelb:es-place | Spain, Madrid metal agreement: group 6 on entry, 5 from two years, 4 at ten years, assumed by this book | 6--4 | groups | IP-ES-MET | 2026-12-22 |
| panelb:fr-reac | France, professional title wirer and integrator (2021): makes cable harnesses on a template or a nail board; places and earths sub-units in a cabinet, with signals and controls on its door; cuts, strips, crimps, lays wires in ducts, connects and labels them; checks by eye, tightening, continuity and insulation, voltage; loads settings | 6 | skills | FR-REAC-MCI | 2026-12-22 |
| panelb:fr-reac-cond | France, same title: works for subcontractors or makers of electrical equipment (transport, defence, health, energy, machines); harnesses in a workshop, mostly alone, often seated, regular hours; cabinets in assembly halls in a team beside other trades, in confined places and several positions; sometimes at the customer's | 2 | settings | FR-REAC-MCI | 2026-12-22 |
| panelb:fr-reac-check | France, same title: limited autonomy; checks the own work and writes it on a follow-up sheet; the equipment is under voltage only during test and configuration; a fault found in the test is put right under a technician's control | 1 | rule | FR-REAC-MCI | 2026-12-22 |
| panelb:fr-reac-esd | France, same title: sensitive components are handled with care for static electricity; an industry standard for cable assemblies is followed; awkward postures are taught as a cause of joint and muscle disorders | 3 | rules | FR-REAC-MCI | 2026-12-22 |
| panelb:fr-afpa | France, Afpa, wirer in electricity: about three months, 450 hours; 70 hours on placing and connecting in cabinets with plan reading; 56 hours on safety with the preparation for electrical habilitation; reading, writing and counting are asked | 450 | hours | FR-AFPA-MC | 2026-12-22 |
| panelb:nl-kies | Netherlands, first mechanic of electrical industrial installations and systems, mbo level 3: two to three years, at school or work-based with four days of work a week; cabling, wiring, connecting parts, safety, guiding mechanics; entry with a vmbo or an mbo level 2 diploma; 64 % of the students passed in the last year counted | 2--3 | years | NL-KM-IND | 2026-12-22 |
| panelb:br-senai | Brazil, SENAI Sao Paulo, apprentice course assembler of electrical equipment: 800 hours, in class | 800 | hours | BR-SENAI-MEE | 2026-12-22 |
| panelb:us-tasks | United States, electromechanical equipment assemblers: read plans; position, align and fasten parts to frames with hand and power tools; connect cables, tubes and wires; measure with callipers; inspect, test and adjust the finished units | 6 | tasks | US-ONET-EMA | 2026-12-22 |
| panelb:us-ctx | United States, same job: heated indoor rooms every day 99 %; safety equipment every day 98 %; hands in use all the time 70 %; exactness very important 48 %, extremely 39 %; team work very or extremely important 81 %; time pressure every day 35 %; pace of equipment not important 43 %; standing less than half the time 48 %, all the time 29 %; noise every day 26 %; dangerous conditions never 42 %, once a week or more 35 %; 40 hours 72 %, more 28 %; regular schedule 87 %; not automated 36 %, moderately 26 % | 99 / 98 / 70 / 48 / 39 / 81 / 35 / 43 / 48 / 29 / 26 / 42 / 35 / 72 / 28 / 87 / 36 / 26 | % of answers | US-ONET-EMA | 2026-12-22 |
| panelb:us-err | United States, same job: an error would be fairly serious 54 %, serious 19 % | 54 / 19 | % of answers | US-ONET-EMA | 2026-12-22 |
| panelb:fr-age | France, INSEE 2023, qualified electrical wirers (PCS 622C), median band of gross annual pay by age: 19 to 22 years 28,000 to 29,999; 23 to 26 30,000 to 34,999; 27 to 30 35,000 to 39,999; 31 to 34 40,000 to 49,999; every band from 35 to 58 35,000 to 39,999 | 28000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| panelb:us-edu | United States, same job: a new hire needs a high-school diploma, according to 53 % | 53 | % of answers | US-ONET-EMA | 2026-12-22 |
| panelb:uk-fit | England, apprenticeship engineering fitter, level 3, 42 months; electrical fitter is one of its job titles; complex products in low numbers; drawings, circuit diagrams, checking against the standard, hand-over; workshop or the customer's premises | 42 | months | UK-SE-0432 | 2026-12-22 |
| panelb:uk-test | United Kingdom, electrical testing at work: shock can be fatal, voltages above 50 V alternating or 120 V direct are dangerous, short circuits burn; tests are done on isolated equipment where possible; a separate test area, barriers and screens where it is not | 50 / 120 | volts | UK-HSE-TEST | 2026-12-22 |
| panelb:uk-ncs | United Kingdom, electrician: building electrical control panels is one of the possible duties | 1 | duty | UK-NCS-ELE | 2026-12-22 |
