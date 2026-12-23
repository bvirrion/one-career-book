# Ledger --- Electronics assembler (prefix `elasm`), Book 2, written 2026-12-22

Pay: metal agreements (France, Netherlands, Madrid region) and electrical goods agreement (Portugal) with placing assumed; floors of the Manaus convention (Brazil); mean factory wage (India); Batam minimum wage (Indonesia);
Saudi class B; wage percentiles (United States); ASHE 8141 (United Kingdom).
Shared rows used: `indpay`, `elec`, `chipfab` (Batam minimum wage), `eltech` (Indian course).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS672A | INSEE, PCS 2003, unit 672a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/672a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-2028, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2022.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| BR-SIMMMEM | SIMMMEM, metal industry employers of Manaus, collective convention 2025/2027 | https://www.simmmem.org.br/wp-content/uploads/2026/01/CONVENCAO-COLETIVA-DE-TRABALHO-2025-2027.pdf |
| FR-CIDJ-CAB | CIDJ, Monteur-câbleur / Monteuse-câbleuse | https://www.cidj.com/s-orienter/metiers/monteur-cableur-monteuse-cableuse |
| FR-REAC-AMCE | Ministry of Labour, professional title Agent de montage et de câblage en électronique, reference of activities and skills, February 2024 | https://certifpro.francecompetences.fr/api/fiches/refActivity/25402/506716 |
| FR-AFPA-AMCE | Afpa, Agent de montage et de câblage en électronique | https://www.afpa.fr/formation-qualifiante/agent-de-montage-et-de-cablage-en-electronique |
| FR-INRS-TMS | INRS, Troubles musculosquelettiques, ce qu'il faut retenir | https://www.inrs.fr/risques/tms-troubles-musculosquelettiques/ce-qu-il-faut-retenir.html |
| ES-RD127 | Real Decreto 127/2014, Título Profesional Básico en Electricidad y Electrónica (annex II) | https://www.boe.es/buscar/doc.php?id=BOE-A-2014-2360 |
| IN-DGT-EM | Directorate General of Training, curriculum of the Electronics Mechanic trade (as read for `eltech`) | https://www.dgt.gov.in/sites/default/files/2026-08/Electronics_Mechanic_CTS3.0_NSQF-4.pdf |
| IN-ESSC-EHA | Electronics Sector Skills Council of India, model curriculum Electronic Hardware Assembly Operator, December 2021 | https://essc-india.org/images/QPs/MC_Electronic%20Hardware%20Assembly%20Operator.pdf |
| US-ONET-ASM | O*NET OnLine, Electrical and Electronic Equipment Assemblers 51-2022.00 | https://www.onetonline.org/link/details/51-2022.00 |
| ONET-W-ASM | O*NET OnLine, local wages 51-2022 (group 51-2028), Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2022.00 |
| UK-HSE-SOL | Health and Safety Executive, Solder fume and you, INDG248 | https://www.hse.gov.uk/pubns/indg248.pdf |
| UK-NCS-PRW | National Careers Service, Production worker (manufacturing) | https://nationalcareers.service.gov.uk/job-profiles/production-worker-manufacturing |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| elasm:fr-pcs | France, INSEE's list of trades for unit 672A (unskilled workers in electricity and electronics) names: Câbleur (électricité, électronique); Monteur câbleur de circuits imprimés | 672A | unit | INSEE-PCS672A | 2026-12-23 |
| elasm:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 672A unskilled workers in electricity and electronics, full-time jobs held all year, median band of gross annual pay by age: 19-22 20 000 à 21 999 euros; 23-26 26 000 à 27 999 euros; 27-30 26 000 à 27 999 euros; 31-34 28 000 à 29 999 euros; all ages 26 000 à 27 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| elasm:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (elasm:fr-bts), work taken to start at about 20, age group ages 19--22; its lower end is raised to the legal minimum of 2026 | 22768--22768 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| elasm:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (elasm:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| elasm:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (elasm:fr-bts), work taken to start at about 20, age group ages 23--26 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| elasm:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (elasm:fr-bts), work taken to start at about 20, age group ages 27--30 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| elasm:us-oes | United States, wages of Electrical, Electronic, and Electromechanical Assemblers (SOC 51-2028), May 2025: P10 35,350, P25 38,380, median 45,850, P75 51,670, P90 62,950 | 45850 | USD a year | ONET-W | 2026-12-22 |
| elasm:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (elasm:us-oes) | 35350 | USD a year | ONET-W | 2026-12-22 |
| elasm:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (elasm:us-oes) | 38380 | USD a year | ONET-W | 2026-12-22 |
| elasm:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (elasm:us-oes) | 42120 | USD a year | ONET-W | 2026-12-22 |
| elasm:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (elasm:us-oes) | 45850 | USD a year | ONET-W | 2026-12-22 |
| elasm:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8141 assemblers of electrical and electronic products, full-time employee jobs (17.0 thousand): gross annual pay, P10 23,065, P25 25,946, median 28,612, P75 34,569 | 28612 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| elasm:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (elasm:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| elasm:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (elasm:uk-ashe) | 25950 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| elasm:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (elasm:uk-ashe) | 27280 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| elasm:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (elasm:uk-ashe) | 28610 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| elasm:br-est-5 | Estimate, Brazil, 5 years: the two floors of the Manaus convention (elasm:br-cct) times one grade of 3 % (indpay:br-imb-step): x 1.03 | 1914.16--2439.35 | BRL a month | BR-SIMMMEM | 2026-12-22 |
| elasm:br-est-10 | Estimate, Brazil, 10 years: the two floors of the Manaus convention (elasm:br-cct) times two grades of 3 % (indpay:br-imb-step): x 1.0609 | 1971.59--2512.53 | BRL a month | BR-SIMMMEM | 2026-12-22 |
| elasm:fr-place | France, national metalworking agreement: the electronics assembler placed in classes 1 to 2 on entry, 2 to 3 from two years, 3 at five, 4 at ten, assumed by this book | 1--4 | classes | IP-FR-MET | 2026-12-22 |
| elasm:nl-place | Netherlands, metal and engineering agreement: the electronics assembler placed in group C, assumed by this book | C | group | IP-NL-MT | 2026-12-22 |
| elasm:es-place | Spain, Madrid metal agreement: group 7 on entry, 7 to 6 from two years, 6 at five, 6 to 5 at ten, assumed by this book | 7--5 | groups | IP-ES-MET | 2026-12-22 |
| elasm:br-cct | Brazil, Manaus, metal, mechanical and electrical industry, pay floors from 1 August 2025 to 31 July 2026: motorcycles, batteries, solar inverters 2,600.00; finished goods, air conditioners 2,368.30; components of vehicles and other firms 1,998.16; electrical components, cable harnesses 1,858.41; small firms 1,752.81; a lower first floor is possible with a monthly education allowance | 1752.81--2600.00 | BRL a month | BR-SIMMMEM | 2026-12-22 |
| elasm:br-meals | Brazil, same convention: breakfast, a main meal and a snack at the end of the working day, three meals by shift; a clause on transport | 3 | meals | BR-SIMMMEM | 2026-12-22 |
| elasm:fr-cab | France, electrical and electronics wirer: mounts components in a chassis or a box or solders them on a printed circuit; reads the wiring plan; knows parts and wires by their colours; checks the solder joints and measures; tools: wire stripper, screwdriver, soldering iron, drill, voltmeter, machines that place, solder and unsolder components | 6 | steps | FR-CIDJ-CAB | 2026-12-22 |
| elasm:fr-cab-cond | France, same page: alone or in a team, workshop, site, laboratory, rooms with controlled air; dust, vibration, radio waves; protective clothing; shifts possible, also evenings and weekends on call | 4 | places | FR-CIDJ-CAB | 2026-12-22 |
| elasm:fr-cab-study | France, same page: vocational baccalaureate in electronics and networks or in electricity, at school or in an apprenticeship; with experience team leader or site foreman; with training automated systems, maintenance, production management or production control | 2 | diplomas | FR-CIDJ-CAB | 2026-12-22 |
| elasm:es-fpb | Spain, basic vocational title in electricity and electronics: 2,000 hours, two school years; helps to assemble, connect and maintain electrical and electronic equipment; jobs listed: assembler of electrical and electronic equipment, tester and adjuster of boards and equipment | 2000 | hours | ES-RD127 | 2026-12-22 |
| elasm:fr-reac | France, professional title assembler and wirer in electronics (2024): solders components by hand or on a machine, wires boards into a larger unit, one piece or a small series; also repairs boards; often at a small subcontractor; mostly seated, sometimes in shifts; magnifying devices because the parts get smaller; movements can be repetitive; checks the own work against the file | 2 | activities | FR-REAC-AMCE | 2026-12-22 |
| elasm:fr-afpa | France, Afpa course for the same title (level 3): about seven months, 1,015 hours; reading, writing and counting are asked; further courses: wirer in aircraft, or electronics technician of control and maintenance (level 4) | 1015 | hours | FR-AFPA-AMCE | 2026-12-22 |
| elasm:fr-tms | France, disorders of muscles and joints: more than 80 % of the recognised occupational diseases; repeated movements, force and awkward postures are among the causes | 80 | % of recognised diseases | FR-INRS-TMS | 2026-12-22 |
| elasm:in-esd | India, trade Electronics Mechanic: precautions against electrostatic discharge are taught with the handling of surface-mounted parts | 1 | topic | IN-DGT-EM | 2026-12-22 |
| elasm:in-essc | India, sector skills council, Electronic Hardware Assembly Operator: 450 hours at most, 150 of them in a firm; age 18; entry after class 12, or class 10 with two years of a trade certificate or of experience; inspects components, assembles with hand and power tools, mounts them in the chassis, tests, finds the cause of a bad result | 450 | hours | IN-ESSC-EHA | 2026-12-22 |
| elasm:us-tasks | United States, electrical and electronic equipment assemblers: put parts, units and wiring together with rivets, bolts, solder or micro-welding; test the wiring and record results; clean parts; pack finished goods; explain the work to others; speak with supervisors and engineers about problems | 6 | tasks | US-ONET-ASM | 2026-12-22 |
| elasm:us-ctx | United States, same group: hands in use all the time 84 %; exactness extremely important 84 %; safety equipment every day 75 %; time pressure every day 45 %, once a week or more 40 %; pace of the equipment very important 41 %, extremely important 30 %; regular schedule 100 %; dust or fumes every day 41 %; noise every day 14 %; slightly automated 52 %, not at all 27 % | 84 / 84 / 75 / 45 / 40 / 41 / 30 / 100 / 41 / 14 / 52 / 27 | % of answers | US-ONET-ASM | 2026-12-22 |
| elasm:us-edu | United States, same group, asked of a new hire: high-school diploma 46 %, less 35 % | 46 / 35 | % of answers | US-ONET-ASM | 2026-12-22 |
| elasm:us-emp | United States, assemblers of electrical, electronic and electromechanical goods: 246,300 employees in 2025; growth of 5 to 6 % to 2035; 25,900 openings a year | 246300 / 25900 | employees / openings | US-ONET-ASM | 2026-12-22 |
| elasm:uk-solder | United Kingdom, fume from solder flux with rosin can cause asthma and skin disease; cough, wheezing, tight chest have to be reported; extraction at the bench, at the tip of the iron or by a hood; the face stays out of the fume | 2 | illnesses | UK-HSE-SOL | 2026-12-22 |
| elasm:uk-ncs | United Kingdom, production worker: 22,000 pounds for a starter, 28,000 with experience; direct application or apprenticeship (levels 2 and 3); some employers ask for school certificates or a practical test at the interview; may become shift supervisor, line manager or move into quality control | 22000--28000 | GBP a year | UK-NCS-PRW | 2026-12-22 |
