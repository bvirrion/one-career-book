# Ledger --- Mechatronics and robotics technician (prefix `mectro`), Book 2, written 2026-12-22

Pay: metal agreements (France, Netherlands, Madrid region, Portugal) with placing assumed; INB (Brazil, technician in electromechanics); HAL (India, operators with a trade certificate, on tenure); Jakarta minimum wage; Saudi class D;
national wages of occupation 17-3024 (United States); ASHE 3113 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `mplan` (Spanish title), `autotec` (Dutch course), `indmaint` (Portuguese course, Postal Service).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS477B | INSEE, PCS 2003, unit 477b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/477b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 17-3024, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/17-3024.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-HAL | HAL Nashik, operators on tenure basis, December 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-MEC | CIDJ, Mécatronicien / Mécatronicienne | https://www.cidj.com/s-orienter/metiers/mecatronicien-mecatronicienne |
| FR-INRS-ROB | INRS, Robots collaboratifs, ce qu'il faut retenir | https://www.inrs.fr/risques/robots-collaboratifs/ce-qu-il-faut-retenir.html |
| NL-KM-MEC | KiesMBO, Eerste monteur mechatronica | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-mechatronica |
| ES-RD1576 | Real Decreto 1576/2011, Técnico Superior en Mecatrónica Industrial (as read for `mplan`) | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19351 |
| IN-DGT-MEC | Directorate General of Training, curriculum of the Technician Mechatronics trade | https://www.dgt.gov.in/sites/default/files/2024-01/Technician%20Mechatronics_CTS2.0_NSQF-4%20%281%29.pdf |
| ID-POLMAN-ME | Politeknik Manufaktur Bandung, programmes of study | https://polman-bandung.ac.id/sarjana-terapan-teknologi-rekayasa-mekatronika/ |
| US-USPS-JOB | United States Postal Service, maintenance jobs | https://about.usps.com/careers/job-types/maintenance/ |
| US-USPS-CHS | United States Postal Service, South Carolina newsroom, electronic technicians in Charleston | https://about.usps.com/newsroom/local-releases/sc/2025/0305-postal-service-seeking-to-hire-maintenance-electronic-technicians-in-charleston-sc-area.htm |
| US-APWU-26B | American Postal Workers Union, pay table from March 2026 (as read for `indmaint`) | https://apwu.org/wp-content/uploads/2026/03/APWU-Rates-Effective-March-07-2026_v2.pdf |
| US-ONET-MEC | O*NET OnLine, Electro-Mechanical and Mechatronics Technologists and Technicians 17-3024.00 | https://www.onetonline.org/link/details/17-3024.00 |
| UK-SE-1326 | Skills England, ST1326, Mechatronics maintenance technician | https://skillsengland.education.gov.uk/apprenticeships/st1326 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| mectro:fr-pcs | France, INSEE's list of trades for unit 477B (installation and maintenance technicians for industrial equipment, outside computing) names: Technicien en automatisme (entretien, dépannage, industrie) | 477B | unit | INSEE-PCS477B | 2026-12-23 |
| mectro:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 477B installation and maintenance technicians for industrial equipment, outside computing, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 40 000 à 49 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mectro:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (mectro:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mectro:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (mectro:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mectro:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (mectro:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mectro:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (mectro:fr-bts), work taken to start at about 20, age group ages 27--30 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mectro:us-oes | United States, wages of electro-mechanical and mechatronics technologists and technicians (SOC 17-3024), May 2025: P10 47,840, P25 59,780, median 73,900, P75 88,540, P90 109,890 | 73900 | USD a year | ONET-W | 2026-12-23 |
| mectro:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (mectro:us-oes) | 47840 | USD a year | ONET-W | 2026-12-23 |
| mectro:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (mectro:us-oes) | 59780 | USD a year | ONET-W | 2026-12-23 |
| mectro:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (mectro:us-oes) | 66840 | USD a year | ONET-W | 2026-12-23 |
| mectro:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (mectro:us-oes) | 73900 | USD a year | ONET-W | 2026-12-23 |
| mectro:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3113 engineering technicians, full-time employee jobs (80.0 thousand): gross annual pay, P10 27,927, P25 35,148, median 44,890, P75 56,435 | 44890 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mectro:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (mectro:uk-ashe) | 27930 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mectro:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (mectro:uk-ashe) | 35150 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mectro:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (mectro:uk-ashe) | 40020 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mectro:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (mectro:uk-ashe) | 44890 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mectro:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| mectro:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| mectro:in-est-2-3 | Estimate, India, 2--3 years: the first step (mectro:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 40,502 x 1.03^2.5 | 43610 | INR a month | IP-IN-HAL | 2026-12-22 |
| mectro:in-est-5 | Estimate, India, 5 years: the first step (mectro:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 40,502 x 1.03^5 | 46950 | INR a month | IP-IN-HAL | 2026-12-22 |
| mectro:in-est-10 | Estimate, India, 10 years: the first step (mectro:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 40,502 x 1.03^10 | 54430 | INR a month | IP-IN-HAL | 2026-12-22 |
| mectro:fr-place | France, national metalworking agreement: the mechatronics technician placed in classes 5 to 6 on entry, 6 to 7 from two years, 7 at five, 8 at ten, assumed by this book | 5--8 | classes | IP-FR-MET | 2026-12-22 |
| mectro:nl-place | Netherlands, metal and engineering agreement: the mechatronics technician placed in group F, in group G from five years, assumed by this book | F / G | groups | IP-NL-MT | 2026-12-22 |
| mectro:es-place | Spain, Madrid metal agreement: groups 5 to 4 on entry, 4 from two years, 4 to 3 at five, 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET | 2026-12-22 |
| mectro:pt-place | Portugal, metalworking agreement: grade 8 on entry, 7 from two years, 6 at five, 5 to 4 at ten, assumed by this book | 8--4 | grades | IP-PT-AIM10 | 2026-12-22 |
| mectro:in-hal-m | India, derived: HAL operator with a trade certificate (C5), a month: 22,000 x (1 + 59.1 % dearness allowance + 25 % allowances) (indpay:in-hal, indpay:in-ida) | 40502 | INR a month | IP-IN-HAL | 2026-12-22 |
| mectro:us-apwu | United States, Postal Service, basic pay a year from March 2026: grade 10 from 78,237 (step D) by 920 a step: 80,997 after three steps, 82,837 after five; grade 11 from 81,094 (step D) by 1,034 a step: 89,366 after eight steps, 93,502 at the top (P) | 78237--93502 | USD a year | US-APWU-26B | 2026-12-22 |
| mectro:fr-def | France: mechatronics joins mechanics, electronics and computing; found in anti-lock brakes, automatic guided vehicles, washing machines, camera focus, drones, robots that work beside people, numerically controlled machines, medical devices, the armed forces | 3 | subjects | FR-CIDJ-MEC | 2026-12-22 |
| mectro:fr-tech | France, same page: the technician finds the cause of faults; repairs and prevents them on systems of mechanical, hydraulic, pneumatic, electrical and electronic parts; installs, starts up, adjusts; orders parts and writes reports; the engineer designs new products on the computer and tests them in the laboratory | 5 | kinds of parts | FR-CIDJ-MEC | 2026-12-22 |
| mectro:fr-where | France, same page: cars, aircraft and space, building, chemicals, energy equipment; on an industrial site, in an assembly shop, a design office, an after-sales service, the armed forces | 5 | places | FR-CIDJ-MEC | 2026-12-22 |
| mectro:fr-study | France, same page: open to technicians from one or two years after the baccalaureate; five years for design posts; BTS in the design and building of automatic systems; BTS in naval mechatronics; vocational bachelor in mechatronics and robotics | 1--2 | years | FR-CIDJ-MEC | 2026-12-22 |
| mectro:fr-inrs | France, robots that work beside people have moving parts (arm, gripper, tool, the piece they carry) that can crush or strike; also burns, poisoning, vibration, and strain of body and mind | 1 | group of hazards | FR-INRS-ROB | 2026-12-22 |
| mectro:nl-km | Netherlands, first mechanic in mechatronics, mbo: 2 to 3 years, at school or four days of work and one of school a week; metal, electrical and control engineering; subjects electrical engineering, electronics, computing, hydraulics, compressed air; advises the designers; changing workplaces; a school may ask for mathematics or physics; 77 % passed in the last school year | 77 | % passed | NL-KM-MEC | 2026-12-22 |
| mectro:es-tsm | Spain, Técnico Superior en Mecatrónica Industrial, 2,000 hours: plans and supervises the installation and maintenance of machinery and automated lines, tests and starts them up; jobs: team leader of fitters or of maintainers; foresees that electric drives slowly replace compressed air and hydraulics | 2000 | hours | ES-RD1576 | 2026-12-22 |
| mectro:in-dgt | India, ITI trade Technician Mechatronics: two years, 2,400 hours and 300 in a firm or project; entry after class 10 with science and mathematics; 24 places a unit | 2400 / 24 | hours / places | IN-DGT-MEC | 2026-12-22 |
| mectro:in-dgt2 | India, same trade: first year fitting, drilling, turning, milling, grinding, then electricity, soldering, panel wiring, microcontrollers; second year numerically controlled machines, sensors, hydraulics, compressed air, robotics; a working model as a project, for example a pick-and-place system | 2 | years | IN-DGT-MEC | 2026-12-22 |
| mectro:id-pol | Indonesia, state polytechnic for manufacturing in Bandung: a department for the automation of manufacturing and mechatronics, with an applied bachelor in mechatronics engineering technology | 1 | department | ID-POLMAN-ME | 2026-12-22 |
| mectro:us-usps-et | United States, Postal Service, electronic technician: complex testing, diagnosis, maintenance, alignment, calibration and overhaul of hardware and software of mail machines, customer service and building equipment; finds and corrects malfunctions; training by the employer | 1 | post | US-USPS-JOB | 2026-12-22 |
| mectro:us-usps-chs | United States, Postal Service, Charleston, March 2025: electronic technicians, age 18 or over, drug screening, criminal background check, citizenship or permanent residence, a test of maintenance knowledge (test 955) | 18 | years of age | US-USPS-CHS | 2026-12-22 |
| mectro:us-tasks | United States, mechatronics technicians: test assemblies with oscilloscopes and voltmeters; install or program software in systems with microprocessors; read drawings; repair electrical, electronic and mechanical parts; solder and assemble | 5 | tasks | US-ONET-MEC | 2026-12-22 |
| mectro:us-ctx | United States, same group: exactness extremely important 70 %; more than 40 hours a week 71 %; heated or cooled rooms every day 80 %; time pressure every day 49 %; constant contact with others 56 %; hands in use all the time 52 %; error extremely serious 44 %; very high responsibility for the safety of others 33 %; regular schedule 83 %; safety equipment every day 64 %; noise every day 36 % | 70 / 71 / 80 / 49 / 56 / 52 / 44 / 33 / 83 / 64 / 36 | % of answers | US-ONET-MEC | 2026-12-22 |
| mectro:us-edu | United States, same group, asked of a new hire: certificate after high school 32 %, associate degree 30 %, bachelor 11 % | 32 / 30 / 11 | % of answers | US-ONET-MEC | 2026-12-22 |
| mectro:us-emp | United States, same group: 15,700 employees in 2025; growth of 3 to 4 % to 2035; 1,400 openings a year | 15700 / 1400 | employees / openings | US-ONET-MEC | 2026-12-22 |
| mectro:uk-app | England, apprenticeship mechatronics maintenance technician (ST1326), which replaced the electromechanical option of an older one at the end of 2025; employers who wrote it include an airport, makers of cars, engines, diggers and soft drinks, the Royal Mail and the armed forces | 1 | apprenticeship | UK-SE-1326 | 2026-12-22 |
