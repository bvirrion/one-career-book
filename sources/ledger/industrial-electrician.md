# Ledger --- Industrial electrician (prefix `indele`), Book 2, written 2026-12-22

Pay: INSEE pay bands for 628B (France); CBS electricians 0761 (Netherlands); metal agreement (Madrid region); electrical goods agreement (Portugal, qualified trades, which name the electrician); INB (Brazil, technician in electrotechnics);
BEML (India, operators, electricians among them); Jakarta minimum wage; Saudi class C; national wages of occupation 47-2111 (United States); ASHE 5241 (United Kingdom).
Shared rows used: `indpay`, `elec` (licences, titles), `machop` (BEML test), `minw`, `indrt`, `indmaint`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 47-2111, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/47-2111.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-ELM | CIDJ, Electricien / Electricienne de maintenance | https://www.cidj.com/s-orienter/metiers/electricien-electricienne-de-maintenance |
| NL-KM-EII | KiesMBO, Eerste monteur elektrotechnische industriële installaties en systemen | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/eerste-monteur-elektrotechnische-industriele-installaties-en-systemen |
| BR-SENAI-EE | SENAI São Paulo, Técnico em Eletroeletrônica | https://www.sp.senai.br/curso/tecnico-em-eletroeletronica/107748 |
| IN-DGT-ELE | Directorate General of Training, curriculum of the Electrician trade | https://www.dgt.gov.in/sites/default/files/2026-08/Electrician_CTS3.0_NSQF-4.pdf |
| US-OPM-2805 | Office of Personnel Management, federal wage system standard 2805, Electrician, June 1989 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2800/fws2805.pdf |
| US-ONET-EL | O*NET OnLine, Electricians 47-2111.00 | https://www.onetonline.org/link/details/47-2111.00 |
| UK-HSE-EQ | Health and Safety Executive, Electrical safety, work on electrical equipment, machinery or installations | https://www.hse.gov.uk/electricity/withequip.htm |
| UK-HSE-ISO | Health and Safety Executive, Electrician suffered shock when electrical supply had not been properly isolated | https://www.hse.gov.uk/electricity/maintenance/isolate.htm |
| UK-SE-1426 | Skills England, ST1426, Engineering maintenance technician, level 3 (as read for `indmaint`) | https://skillsengland.education.gov.uk/apprenticeships/st1426 |
| IP-US-HAN | Hanford Site Stabilization Agreement, Appendix A, wage rates of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BEML | BEML, operators on tenure basis, notice of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| indele:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 628B electromechanics and skilled electricians who maintain industrial equipment, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| indele:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (indele:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| indele:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (indele:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| indele:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (indele:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| indele:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (indele:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| indele:us-oes | United States, wages of electricians (SOC 47-2111), May 2025: P10 42,640, P25 49,430, median 63,190, P75 83,940, P90 108,510 | 63190 | USD a year | ONET-W | 2026-12-23 |
| indele:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (indele:us-oes) | 42640 | USD a year | ONET-W | 2026-12-23 |
| indele:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (indele:us-oes) | 49430 | USD a year | ONET-W | 2026-12-23 |
| indele:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (indele:us-oes) | 56310 | USD a year | ONET-W | 2026-12-23 |
| indele:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (indele:us-oes) | 63190 | USD a year | ONET-W | 2026-12-23 |
| indele:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5241 electricians and electrical fitters, full-time employee jobs (89.0 thousand): gross annual pay, P10 24,370, P25 32,003, median 39,714, P75 49,476 | 39714 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| indele:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (indele:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| indele:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (indele:uk-ashe) | 32000 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| indele:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (indele:uk-ashe) | 35860 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| indele:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (indele:uk-ashe) | 39710 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| indele:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| indele:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| indele:in-est-2-3 | Estimate, India, 2--3 years: the first step (indpay:in-beml indpay:in-ida machop:in-beml-test) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,888 x 1.03^2.5 | 28950 | INR a month | IP-IN-BEML | 2026-12-22 |
| indele:in-est-5 | Estimate, India, 5 years: the first step (indpay:in-beml indpay:in-ida machop:in-beml-test) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,888 x 1.03^5 | 31170 | INR a month | IP-IN-BEML | 2026-12-22 |
| indele:in-est-10 | Estimate, India, 10 years: the first step (indpay:in-beml indpay:in-ida machop:in-beml-test) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,888 x 1.03^10 | 36140 | INR a month | IP-IN-BEML | 2026-12-22 |
| indele:nl-place | Netherlands, metal and engineering agreement: the industrial electrician placed in group E, like the maintenance technician, assumed by this book | E | group | IP-NL-MT | 2026-12-22 |
| indele:nl-cbs | Netherlands, 2025, hourly pay of electricians and electronics fitters (BRC 0761): P25 20.5, median 25.1, P75 29.4 | 20.5--29.4 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| indele:nl-est-0 | Estimate, Netherlands, entry: the first quartile of electricians (indele:nl-cbs), 1,976 hours a year | 20.50 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| indele:nl-est-2-3 | Estimate, Netherlands, 2--3 years: half-way from the first quartile to the median (indele:nl-cbs): (20.5 + 25.1) / 2 | 22.80 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| indele:nl-est-5 | Estimate, Netherlands, 5 years: the median (indele:nl-cbs) | 25.10 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| indele:nl-est-10 | Estimate, Netherlands, 10 years: the third quartile (indele:nl-cbs) | 29.40 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| indele:es-place | Spain, Madrid metal agreement: group 5 (craftsmen) on entry and at two years, 4 at five, 4 to 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET | 2026-12-22 |
| indele:fr-work | France, maintenance electrician of industrial sites and buildings: checks, measures, cleans, tightens and replaces contacts, terminals, contactors, circuit breakers; multimeter and thermal camera; reads wiring diagrams, equipment plans and the rules for switching on again | 4 | kinds of parts | FR-CIDJ-ELM | 2026-12-22 |
| indele:fr-fault | France, same page: measures heat, insulation, voltage, current and frequency; after a failure finds the origin by a series of tests, decides, replaces the part or changes the wiring, does the tests required before restarting, fills in and signs the record | 5 | quantities measured | FR-CIDJ-ELM | 2026-12-22 |
| indele:fr-cond | France, same page: noise, uncomfortable positions, sometimes heights, strong currents; shifts, nights, weekends or on-call duty; frequent travel between sites; ear protection, safety shoes, gloves, glasses, breathing protection by job; works for industrial or transport companies | 5 | kinds of protection | FR-CIDJ-ELM | 2026-12-22 |
| indele:fr-bac | France, same page: the vocational baccalaureate in electricity and its connected environments is among the diplomas for the job | 1 | diploma | FR-CIDJ-ELM | 2026-12-22 |
| indele:nl-km | Netherlands, first mechanic for electrical industrial installations and systems, mbo: 2 to 3 years, school or work-based (four days of work a week); learns to lay cables, connect and install parts of technical systems, work safely, divide the work of a team; entry with a vmbo or an mbo level 2 diploma; 64 % passed in the last school year | 64 | % passed | NL-KM-EII | 2026-12-22 |
| indele:br-senai | Brazil, SENAI São Paulo, technician in electro-electronics: 1,200 hours; projects, installation and maintenance of low-voltage systems | 1200 | hours | BR-SENAI-EE | 2026-12-22 |
| indele:in-ele | India, ITI trade Electrician, 2 years: circuits, wiring, earthing, meters in the first year; motors, alternators, winding, control cabinets, speed control, inverters, charging stations for vehicles in the second | 2 | years | IN-DGT-ELE | 2026-12-22 |
| indele:us-2805 | United States, federal standard, electrician: grade 8 repairs outlets, switches, relays to a work order; grade 10, the full performance level, plans and lays out industrial systems from drawings, with little or no check; grade 11 builds prototypes and changes controls | 8 / 10 / 11 | grades | US-OPM-2805 | 2026-12-22 |
| indele:us-2805-cond | United States, same standard: ladders, scaffolds, cranes at 9 metres or more; loads of up to 9 kilograms often, up to 18 kilograms less often; inside and outside, sometimes in bad weather, noise, dirt, grease, manholes, ships; danger of falls, shock, burns and rotating motors | 9 | metres | US-OPM-2805 | 2026-12-22 |
| indele:us-2805-elt | United States, same standard: some electricians need basic electronics: diagrams, testers, finding a defective board and replacing it, or passing it to an electronics mechanic | 1 | description | US-OPM-2805 | 2026-12-22 |
| indele:us-ctx | United States, electricians of all kinds: safety equipment every day 95 %; hands in use almost all the time 96 %; hazardous conditions such as high voltage every day 73 %; hazardous equipment every day 66 %; small burns or cuts every day 65 %; bending or twisting almost all the time 84 %; standing almost all the time 66 %; ladders or scaffolds almost all the time 66 %; exactness extremely important 76 %; very high responsibility for the safety of others 69 % | 95 / 96 / 73 / 66 / 65 / 84 / 66 / 66 / 76 / 69 | % of answers | US-ONET-EL | 2026-12-22 |
| indele:us-tools | United States, same group: oscilloscopes, ammeters, test lamps; connect wires to circuit breakers and transformers; draw or follow plans; a certificate after high school asked of a new hire 62 %, high-school diploma 31 % | 62 / 31 | % of answers | US-ONET-EL | 2026-12-22 |
| indele:us-han | United States, Hanford site agreement, electricians, an hour in 2026: journeyman wireman 63.00; foreman 10 to 20 % more, general foreman 30 % more; apprentices by hours of work, 25.20 in the first 1,600 hours, 53.55 from 6,501 to 8,000 | 25.20--63.00 | USD an hour | IP-US-HAN | 2026-12-22 |
| indele:uk-hse | United Kingdom: before work, all sources of energy are isolated and released (electrical, mechanical, hydraulic, pneumatic), and the isolation is secured; only competent people, or people under supervision, may work on electrical equipment | 4 | sources of energy | UK-HSE-EQ | 2026-12-22 |
| indele:uk-hse-dead | United Kingdom: supplies should be made dead and proved dead before the work starts; an electrician had a severe shock because the supply had not been isolated, and the company was fined | 1 | case | UK-HSE-ISO | 2026-12-22 |
| indele:uk-app | England, apprenticeship engineering maintenance technician, level 3: one of the three fields is electrical maintenance | 3 | fields | UK-SE-1426 | 2026-12-22 |
