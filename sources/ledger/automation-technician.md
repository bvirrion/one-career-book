# Ledger --- Automation and PLC technician (prefix `autotec`), Book 2, written 2026-12-22

Pay: INSEE pay bands for 473B (France); metal agreements (Netherlands, Madrid region); electrical goods agreement (Portugal, operational technician); INB (Brazil, technician in automation); HAL (India, diploma operators, on tenure);
Jakarta minimum wage; Saudi class C; national wages of occupation 49-2094 (United States); ASHE 5249 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `ltec` (entry to Spanish higher titles), `instec` (Spanish title), `indmaint`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-2094, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-2094.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-ANI | Portugal, electrical and electronic goods agreement, 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-HAL | HAL Nashik, operators on tenure basis, December 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-AUTO | CIDJ, Automaticien / Automaticienne | https://www.cidj.com/s-orienter/metiers/automaticien-automaticienne |
| ES-RD1581 | Real Decreto 1581/2011, Técnico Superior en Automatización y Robótica Industrial | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19530 |
| PT-CENFIM-ARM | CENFIM, Técnico/a Especialista em Automação, Robótica e Manutenção Industrial | https://www.cenfim.pt/uploads/fichas/APZmais/FCurso_APZmais_Automacao-Robotica-Manutencao-Industrial_Q1BE0519.pdf |
| BR-SENAI-AUT | SENAI São Paulo, Técnico em Automação Industrial | https://www.sp.senai.br/curso/tecnico-em-automacao-industrial/95708 |
| IN-DGT-AUT | Directorate General of Training, curriculum of the Manufacturing Process Control and Automation Technician trade | https://www.dgt.gov.in/sites/default/files/2025-01/Mfg%20Process%20Control%20%26%20Automation%20Tech._CTS3.0_NSQF-3.5.pdf |
| NL-KM-MEC | KiesMBO, Eerste monteur mechatronica | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-mechatronica |
| US-OPM-2606 | Office of Personnel Management, federal wage system standard 2606, Electronic Industrial Controls Mechanic, April 1987 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2600/fws2606.pdf |
| US-ONET-EIR | O*NET OnLine, Electrical and Electronics Repairers, Commercial and Industrial Equipment 49-2094.00 | https://www.onetonline.org/link/details/49-2094.00 |
| UK-SE-0662 | Skills England, ST0662, Automation and controls engineering technician, level 4 | https://skillsengland.education.gov.uk/apprenticeships/st0662 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| autotec:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 473B technicians for development and production methods in electricity, electromechanics and electronics, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| autotec:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (autotec:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| autotec:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (autotec:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| autotec:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (autotec:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| autotec:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (autotec:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| autotec:us-oes | United States, wages of repairers of electrical and electronic equipment in industry and commerce (SOC 49-2094), May 2025: P10 46,840, P25 60,040, median 74,090, P75 88,710, P90 105,590 | 74090 | USD a year | ONET-W | 2026-12-23 |
| autotec:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (autotec:us-oes) | 46840 | USD a year | ONET-W | 2026-12-23 |
| autotec:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (autotec:us-oes) | 60040 | USD a year | ONET-W | 2026-12-23 |
| autotec:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (autotec:us-oes) | 67060 | USD a year | ONET-W | 2026-12-23 |
| autotec:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (autotec:us-oes) | 74090 | USD a year | ONET-W | 2026-12-23 |
| autotec:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5249 electrical and electronic trades not named elsewhere, full-time employee jobs (20.0 thousand): gross annual pay, P10 31,234, P25 37,905, median 48,148, P75 59,514 | 48148 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| autotec:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (autotec:uk-ashe) | 31230 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| autotec:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (autotec:uk-ashe) | 37900 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| autotec:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (autotec:uk-ashe) | 43030 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| autotec:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (autotec:uk-ashe) | 48150 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| autotec:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| autotec:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| autotec:in-est-2-3 | Estimate, India, 2--3 years: the first step (autotec:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 42,343 x 1.03^2.5 | 45590 | INR a month | IP-IN-HAL | 2026-12-22 |
| autotec:in-est-5 | Estimate, India, 5 years: the first step (autotec:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 42,343 x 1.03^5 | 49090 | INR a month | IP-IN-HAL | 2026-12-22 |
| autotec:in-est-10 | Estimate, India, 10 years: the first step (autotec:in-hal-m indpay:in-hal indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 42,343 x 1.03^10 | 56910 | INR a month | IP-IN-HAL | 2026-12-22 |
| autotec:nl-place | Netherlands, metal and engineering agreement: the automation technician placed in group G, assumed by this book | G | group | IP-NL-MT | 2026-12-22 |
| autotec:es-place | Spain, Madrid metal agreement: group 4 on entry and from two years, 3 at five, 3 to 2 at ten, assumed by this book | 4--2 | groups | IP-ES-MET | 2026-12-22 |
| autotec:pt-place | Portugal, electrical goods agreement: the automation technician placed among the operational technicians, without a trainee stage, principal technician at ten years at most, assumed by this book | 1 | group | IP-PT-ANI | 2026-12-22 |
| autotec:in-hal-m | India, derived: HAL operator with an engineering diploma (D6), a month: 23,000 x (1 + 59.1 % dearness allowance + 25 % allowances) (indpay:in-hal, indpay:in-ida) | 42343 | INR a month | IP-IN-HAL | 2026-12-22 |
| autotec:fr-def | France, automation specialist: designs, installs, programs, sets or repairs automated equipment, machine tools or robots; mechanics, electronics, compressed air, hydraulics, computing | 5 | fields | FR-CIDJ-AUTO | 2026-12-22 |
| autotec:fr-maint | France, same page: checks, sets, cleans or replaces cylinders, solenoid valves, contactors, relays; reprograms controllers in their own languages; connects with a hand-held unit or a portable computer; changes parameters when production changes (speed, flow); replaces batteries | 4 | kinds of parts | FR-CIDJ-AUTO | 2026-12-22 |
| autotec:fr-steps | France, same page: reads the maintenance documents and identifies the controller, checks the parts at a standstill, looks for the fault with instruments, does the work, makes sure the circuit works; understands why it happened (a drifting value, overheating); fills in and signs the record | 6 | steps | FR-CIDJ-AUTO | 2026-12-22 |
| autotec:fr-cond | France, same page: mostly two or three shifts; method and logic, working alone, adapting to new equipment; food, aircraft, cars, water, nuclear; in a factory, at a maker or at an engineering company; every level of diploma opens some posts; the BTS Maintenance des systèmes among them | 2--3 | shifts | FR-CIDJ-AUTO | 2026-12-22 |
| autotec:fr-eng | France, same page: the automation engineer, at a higher level, designs controllers and programs and follows their complex maintenance and sale | 1 | post | FR-CIDJ-AUTO | 2026-12-22 |
| autotec:es-auto | Spain, higher title in industrial automation and robotics, 2,000 hours, jobs listed: team leader for assembly or maintenance of automation systems, start-up technician, designer of control systems and of networks, programmer of industrial robots | 2000 | hours | ES-RD1581 | 2026-12-22 |
| autotec:pt-cenfim | Portugal, CENFIM, specialist technician for automation, robotics and industrial maintenance, level 5: 1,025 hours and 650 hours of practice in a firm; ages 18 to 29, 12 years of school; units on programmable controllers, operator panels, drives, robots, networks, electronics, faults, English | 1675 | hours | PT-CENFIM-ARM | 2026-12-22 |
| autotec:br-senai | Brazil, SENAI São Paulo, technician in industrial automation: 1,200 hours; develops and integrates automation systems by standards, quality and safety | 1200 | hours | BR-SENAI-AUT | 2026-12-22 |
| autotec:in-dgt | India, ITI trade Manufacturing Process Control and Automation Technician: one year, 1,200 hours and 150 in a firm or project; entry after class 10; 20 places a unit; programmable controllers, operator panels, supervision software; checks, repairs, wiring | 1200 / 20 | hours / places | IN-DGT-AUT | 2026-12-22 |
| autotec:nl-mec | Netherlands, first mechanic in mechatronics, mbo level 3: 2 to 3 years, school or work-based; metal, electrical and control engineering, hydraulics, compressed air, computing; entry with a vmbo or an mbo level 2 diploma | 2--3 | years | NL-KM-MEC | 2026-12-22 |
| autotec:us-2606 | United States, federal standard, electronic industrial controls mechanic: installs, maintains, repairs and calibrates electronic controls of machines, automated stores, test stands and energy systems, small computers that control machines included; grades 8, 10, 11 and 12 | 8--12 | grades | US-OPM-2606 | 2026-12-22 |
| autotec:us-2606-8 | United States, same standard, grade 8: repairs circuit cards and power supplies of simple design; in a team checks and connects cables and changes parts that others have found faulty | 8 | grade | US-OPM-2606 | 2026-12-22 |
| autotec:us-2606-11 | United States, same standard: grade 10 works on simpler machines with one or two axes; grade 11 on machining centres, nuclear plant controls, computer-controlled warehouses; follows a signal through the whole system, digital, electrical and mechanical, and has to know the process as well | 10 / 11 | grades | US-OPM-2606 | 2026-12-22 |
| autotec:us-tasks | United States, repairers of industrial electronics: test equipment with instruments or software; keep a log; set up and test machines; look for loose connections and frayed wires; show others how to use the equipment | 5 | tasks | US-ONET-EIR | 2026-12-22 |
| autotec:us-ctx | United States, same group: safety equipment every day 100 %; indoors with heating or cooling every day 88 %; teamwork extremely important 75 %; constant contact with others 69 %; error serious 42 %, very serious 34 %; more than 40 hours a week 44 %; irregular schedule 55 %; noise once a week or more, not daily 37 % | 100 / 88 / 75 / 69 / 42 / 34 / 44 / 55 / 37 | % of answers | US-ONET-EIR | 2026-12-22 |
| autotec:us-edu | United States, same group, asked of a new hire: associate degree 46 %, certificate after high school 32 % | 46 / 32 | % of answers | US-ONET-EIR | 2026-12-22 |
| autotec:us-emp | United States, same group: 65,500 employees in 2025; little or no change to 2035; 4,700 openings a year | 65500 / 4700 | employees / openings | US-ONET-EIR | 2026-12-22 |
| autotec:uk-app | England, apprenticeship automation and controls engineering technician, level 4, 48 months without the assessment; installs, maintains, finds faults and improves hardware and software: programmable controllers, operator panels, robots, industrial networks; builds control panels and lays cables | 48 | months | UK-SE-0662 | 2026-12-22 |
| autotec:uk-app2 | England, same apprenticeship: in a factory, or with a supplier as the link to the customer (installing, starting up, finding faults, support); systems are watched in the control room, in the office or from a distance; in a small firm more responsibility, with a supplier more work alone; car, food, oil and gas, medicines, building, logistics | 2 | kinds of post | UK-SE-0662 | 2026-12-22 |
