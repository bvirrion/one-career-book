# Ledger --- Electronics technician (prefix `eltech`), Book 2, written 2026-12-22

Pay: INSEE pay bands for 473C (France); metal agreements (Netherlands, Madrid region); electrical goods agreement (Portugal); INB (Brazil, technician in electronics); CSIR-CMERI, Technician (1), electronics mechanic, level 2 (India);
Jakarta minimum wage; Saudi class C; national wages of occupation 17-3023 (United States); ASHE 3112 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `ltec` (entry to Spanish higher titles).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 17-3023, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/17-3023.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-ANI | Portugal, electrical and electronic goods agreement, 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-PIB-DA | Dearness allowance from July 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-ELN | CIDJ, Electronicien / Electronicienne | https://www.cidj.com/s-orienter/metiers/electronicien-electronicienne |
| NL-KM-T4 | KiesMBO, Technicus elektrotechnische industriële systemen en installaties | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/technicus-elektrotechnische-industriele-systemen-en-installaties |
| ES-RD1578 | Real Decreto 1578/2011, Técnico Superior en Mantenimiento Electrónico | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19528 |
| BR-SENAI-ELE | SENAI São Paulo, Técnico em Eletroeletrônica | https://www.sp.senai.br/curso/tecnico-em-eletroeletronica/107748 |
| IN-DGT-EM | Directorate General of Training, curriculum of the Electronics Mechanic trade | https://www.dgt.gov.in/sites/default/files/2026-08/Electronics_Mechanic_CTS3.0_NSQF-4.pdf |
| IN-CMERI-26 | CSIR-Central Mechanical Engineering Research Institute, Advertisement No. 01/2026, Technician (1) | https://www.cmeri.res.in/sites/default/files/vacancy/Detail-Advt.No_.01_2026.pdf |
| US-OPM-2604 | Office of Personnel Management, federal wage system standard 2604, Electronics Mechanic, December 1997 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2600/fws2604.pdf |
| US-ONET-ELT | O*NET OnLine, Electrical and Electronic Engineering Technologists and Technicians 17-3023.00 | https://www.onetonline.org/link/details/17-3023.00 |
| UK-NCS-ELT | National Careers Service, Electronics engineering technician | https://nationalcareers.service.gov.uk/job-profiles/electronics-engineering-technician |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| eltech:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 473C technicians for production and quality control in electricity, electromechanics and electronics, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| eltech:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (eltech:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| eltech:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (eltech:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| eltech:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (eltech:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| eltech:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (eltech:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| eltech:us-oes | United States, wages of electrical and electronic engineering technologists and technicians (SOC 17-3023), May 2025: P10 49,510, P25 61,610, median 78,190, P75 97,650, P90 115,700 | 78190 | USD a year | ONET-W | 2026-12-23 |
| eltech:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (eltech:us-oes) | 49510 | USD a year | ONET-W | 2026-12-23 |
| eltech:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (eltech:us-oes) | 61610 | USD a year | ONET-W | 2026-12-23 |
| eltech:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (eltech:us-oes) | 69900 | USD a year | ONET-W | 2026-12-23 |
| eltech:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (eltech:us-oes) | 78190 | USD a year | ONET-W | 2026-12-23 |
| eltech:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3112 electrical and electronics technicians, full-time employee jobs (15.0 thousand): gross annual pay, P10 25,656, P25 27,868, median 34,983 | 34983 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| eltech:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (eltech:uk-ashe) | 25660 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| eltech:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (eltech:uk-ashe) | 27870 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| eltech:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (eltech:uk-ashe) | 31430 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| eltech:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (eltech:uk-ashe) | 34980 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| eltech:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| eltech:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| eltech:nl-place | Netherlands, metal and engineering agreement: the electronics technician placed in group E, in group F from five years, assumed by this book | E / F | groups | IP-NL-MT | 2026-12-22 |
| eltech:es-place | Spain, Madrid metal agreement: group 5 on entry, 4 from two years, 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET | 2026-12-22 |
| eltech:pt-place | Portugal, electrical goods agreement: the electronics technician placed among the operational technicians, without a trainee stage, assumed by this book | 1 | group | IP-PT-ANI | 2026-12-22 |
| eltech:fr-jobs | France, electronics technicians by post: design office (draws the circuit, tests the model, may program the microprocessors); test (prototypes and products, vibration, tolerance; results go back to the design office); methods (new ways to produce, better and cheaper); maintenance (repairs circuit cards of computers, scanners, aircraft); home automation; sales | 6 | posts | FR-CIDJ-ELN | 2026-12-22 |
| eltech:fr-qual | France, same page: initiative, curiosity, care for detail; makers of components and cards, cars, aircraft, consumer goods, subcontractors, defence, transport, engineering companies | 3 | qualities | FR-CIDJ-ELN | 2026-12-22 |
| eltech:fr-study | France, same page: BTS, university diploma of technology (BUT) and vocational bachelor suit the technician, after a technological or vocational baccalaureate of the field; five years for engineers | 2--5 | years | FR-CIDJ-ELN | 2026-12-22 |
| eltech:nl-km | Netherlands, technician for industrial electrical systems, mbo level 4, 3 to 4 years, work-based: drives, controls, much mathematics; wiring, setting and adjusting controls; entry with a vmbo or an mbo level 2 or 3 diploma; may go on to a university of applied sciences; 43 % passed in the last school year | 43 | % passed | NL-KM-T4 | 2026-12-22 |
| eltech:es-tsme | Spain, Técnico Superior en Mantenimiento Electrónico, 2,000 hours: keeps and repairs professional, industrial and consumer electronics and plans the maintenance; twelve jobs or more: radio and television, audio and video, broadcasting, home automation and security, local networks, industrial equipment | 2000 | hours | ES-RD1578 | 2026-12-22 |
| eltech:es-waste | Spain, same decree: European and national rules on waste will ask for ways to use parts and materials again | 1 | trend | ES-RD1578 | 2026-12-22 |
| eltech:br-senai | Brazil, SENAI São Paulo, technician in electro-electronics, 1,200 hours: projects, installation and maintenance of low-voltage systems, with connectivity and energy saving | 1200 | hours | BR-SENAI-ELE | 2026-12-22 |
| eltech:in-dgt | India, ITI trade Electronics Mechanic (curriculum revised in August 2025): two years, 2,400 hours and 300 in a firm or project; 24 places a unit; entry after class 10 with science and mathematics | 2400 / 24 | hours / places | IN-DGT-EM | 2026-12-22 |
| eltech:in-dgt2 | India, same trade: first year filing and drilling, oscilloscope, batteries, printed circuit boards, soldering, amplifiers and timers; second year tiny surface-mounted parts, computers, radio, sensors, robotics, optical fibre, power supplies, solar panels, mobile telephones and television sets | 2 | years | IN-DGT-EM | 2026-12-22 |
| eltech:in-cmeri | India, CSIR-CMERI (public research institute for mechanical engineering), notice of 2026, Technician (1), electronics or instrument mechanic: level 2, 19,900 to 63,200, about 39,000 a month with allowances; 4 posts of 27; class 10 with 55 % of the marks and an ITI certificate; repairs circuits, makes boards, solders, wires, programs microcontrollers, field trials; at most 28 years old | 19900 / 4 | INR a month / posts | IN-CMERI-26 | 2026-12-22 |
| eltech:us-2604 | United States, federal standard, electronics mechanic: builds, installs, tests and repairs radio, radar, sonar, satellite, microwave, laser, navigation and similar equipment on the ground, in aircraft and on ships; grades 8, 10, 11 and 12 | 8--12 | grades | US-OPM-2604 | 2026-12-22 |
| eltech:us-2604-8 | United States, same standard, grade 8: routine work on circuit cards and chassis with automatic test equipment, voltmeter, oscilloscope, signal generator; removes and replaces parts others have found faulty; detailed instructions; solders with micro soldering units | 8 | grade | US-OPM-2604 | 2026-12-22 |
| eltech:us-2604-11 | United States, same standard, grade 11: whole systems of many linked parts, such as air traffic control radar, aircraft navigation, satellite links, a television studio; reads the pilots' reports of trouble | 11 | grade | US-OPM-2604 | 2026-12-22 |
| eltech:us-2604-cond | United States, same standard: well-lit, heated and ventilated rooms; sometimes in aircraft or ships, in high and narrow places, in heat, cold and bad weather; lifts items of up to 18 kilograms often; magnifying glasses and microscopes for tiny parts | 18 | kilograms | US-OPM-2604 | 2026-12-22 |
| eltech:us-ctx | United States, electrical and electronic engineering technicians: 40 hours a week 85 %; regular schedule 85 %; heated or cooled rooms every day 71 %; teamwork extremely important 69 %; error extremely serious 26 %; noise every day 22 %; hands in use more than half the time 36 % | 85 / 85 / 71 / 69 / 26 / 22 / 36 | % of answers | US-ONET-ELT | 2026-12-22 |
| eltech:us-tasks | United States, same group: read wiring diagrams; assemble and test circuits; repair and change equipment; keep logs and records; check plans against rules | 5 | tasks | US-ONET-ELT | 2026-12-22 |
| eltech:us-edu | United States, same group, asked of a new hire: associate degree 34 %, some college 21 %, high-school diploma 16 % | 34 / 21 / 16 | % of answers | US-ONET-ELT | 2026-12-22 |
| eltech:us-emp | United States, same group: 96,900 employees in 2025; growth of 1 to 2 % to 2035; 8,100 openings a year | 96900 / 8100 | employees / openings | US-ONET-ELT | 2026-12-22 |
| eltech:uk-ncs | United Kingdom, electronics engineering technician: 26,000 pounds for a starter, 42,000 with experience; may work evenings, weekends and bank holidays; in a plant, a laboratory or an office; may become project team leader, maintenance manager or electronics engineer | 26000--42000 | GBP a year | UK-NCS-ELT | 2026-12-22 |
| eltech:uk-ncs2 | United Kingdom, same page, ways in: college course, T Level with 4 or 5 GCSEs at grades 9 to 4, apprenticeship as engineering technician (level 3) with 5 GCSEs, higher national diploma, the Army; computer drawing of printed circuit boards; calibrating instruments | 5 | GCSEs | UK-NCS-ELT | 2026-12-22 |
