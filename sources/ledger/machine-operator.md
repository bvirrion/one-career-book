# Ledger --- Machine operator (prefix `machop`), Book 2, written 2026-12-22

Pay: indicative cells in France, India, Indonesia, the US, the UK and the later points of Brazil.
Shared rows used: `indpay`, `indrt`, `minw`, `stappr`, `elec`, `gaseng` (Madrid metal agreement), `plineop` (process operators, supervisors).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-4081, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-4081.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BEML | BEML, operators on tenure basis, notice of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-OOH-MM | US Bureau of Labor Statistics, Occupational Outlook Handbook, Metal and Plastic Machine Workers | https://www.bls.gov/ooh/production/metal-and-plastic-machine-workers.htm |
| US-ONET-MM | O*NET OnLine, Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic 51-4081.00, tasks, work context and wages | https://www.onetonline.org/link/details/51-4081.00 |
| US-ONET-W | O*NET OnLine, local wages, 49-9041 Industrial Machinery Mechanics and 51-4041 Machinists (BLS wage data 2025) | https://www.onetonline.org/link/localwages/49-9041.00 |
| UK-ST0537 | Skills England, apprenticeship standard ST0537 Engineering operative | https://skillsengland.education.gov.uk/apprenticeships/st0537 |
| UK-NCS-EO | National Careers Service, job profile Engineering operative | https://nationalcareers.service.gov.uk/job-profiles/engineering-operative |
| NL-SBB-MB | SBB, certificate supplement, Mechanisch operator B (crebo 25336) | https://s-bb.nl/doc/pdf/995209/nl-NL |
| NL-SBB-OC | SBB, qualification file Industriële processen, Operator C | https://kwalificatie-mijn.s-bb.nl/Details/DownloadDocument/1100740 |
| FR-AFPA-CIMA | Afpa, Conducteur d'installation et de machines automatisées, training course and results 2025 | https://www.afpa.fr/formation-qualifiante/conducteur-d-installation-et-de-machines-automatisees |
| FR-INRS-M1 | INRS, Machines, ce qu'il faut retenir | https://www.inrs.fr/risques/machines/ce-qu-il-faut-retenir.html |
| FR-INRS-M2 | INRS, press release of 4 March 2025, campaign on machines | https://www.inrs.fr/header/presse/cp-risques-lies-machines.html |
| ES-RD1398 | Real Decreto 1398/2007, título de Técnico en Mecanizado | https://www.boe.es/buscar/doc.php?id=BOE-A-2007-20203 |
| ES-EDUCAWEB | Educaweb, notas de corte, Técnico en Mecanizado, Andalucía, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/fabricacion-mecanica/tecnico-mecanizado/andalucia/ |
| IN-CTS-MACH | Directorate General of Training, competency-based curriculum Machinist, CTS, revised July 2022 | https://dgt.gov.in/sites/default/files/2023-12/Machinist_CTS%202.0_NSQF-4.pdf |
| IN-GOA-FAR | Directorate of Skill Development, Goa, Farmagudi ITI, trade-wise intake | https://dsde.goa.gov.in/farmagudi-iti-summary/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| machop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 623G Opérateurs qualifiés d'usinage des métaux sur autres machines (sauf moulistes), full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| machop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (machop:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| machop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (machop:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| machop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (machop:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| machop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (machop:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| machop:us-oes | United States, wages of Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic (SOC 51-4081), May 2025: P10 35,780, P25 39,420, median 47,180, P75 57,800, P90 74,450 | 47180 | USD a year | ONET-W | 2026-12-22 |
| machop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (machop:us-oes) | 35780 | USD a year | ONET-W | 2026-12-22 |
| machop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (machop:us-oes) | 39420 | USD a year | ONET-W | 2026-12-22 |
| machop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (machop:us-oes) | 43300 | USD a year | ONET-W | 2026-12-22 |
| machop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (machop:us-oes) | 47180 | USD a year | ONET-W | 2026-12-22 |
| machop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8120 Metal working machine operatives, full-time employee jobs (12.0 thousand): gross annual pay, P10 24,379, P25 27,273, median 31,332, P75 39,167 | 31332 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| machop:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (machop:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| machop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (machop:uk-ashe) | 27270 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| machop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (machop:uk-ashe) | 29300 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| machop:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (machop:uk-ashe) | 31330 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| machop:br-est-5 | Estimate, Brazil, 5 years: the entry range (indpay:br-imb-op, indpay:br-imb-ferr) times one grade of 3 % (indpay:br-imb-step): 2,096.15 x 1.03; 2,417.63 x 1.03 | 2159.03--2490.16 | BRL a month | IP-BR-IMB | 2026-12-22 |
| machop:br-est-10 | Estimate, Brazil, 10 years: the entry range (indpay:br-imb-op, indpay:br-imb-ferr) times two grades of 3 % (indpay:br-imb-step): 2,096.15 x 1.0609; 2,417.63 x 1.0609 | 2223.81--2564.86 | BRL a month | IP-BR-IMB | 2026-12-22 |
| machop:in-est-0 | Estimate, India, machine operator with a trade certificate, 0 years, upper end: BEML basic pay 16,900 (indpay:in-beml) x 1.591 (dearness allowance, indpay:in-ida) x 12 x 1.03^0, house rent not counted; the lower end is indpay:in-est-0 | 322700 | INR a year | IP-IN-BEML | 2026-12-22 |
| machop:in-est-2-3 | Estimate, India, machine operator with a trade certificate, 2--3 years, upper end: BEML basic pay 16,900 (indpay:in-beml) x 1.591 (dearness allowance, indpay:in-ida) x 12 x 1.03^2.5, house rent not counted; the lower end is indpay:in-est-2-3 | 347400 | INR a year | IP-IN-BEML | 2026-12-22 |
| machop:in-est-5 | Estimate, India, machine operator with a trade certificate, 5 years, upper end: BEML basic pay 16,900 (indpay:in-beml) x 1.591 (dearness allowance, indpay:in-ida) x 12 x 1.03^5, house rent not counted; the lower end is indpay:in-est-5 | 374000 | INR a year | IP-IN-BEML | 2026-12-22 |
| machop:in-est-10 | Estimate, India, machine operator with a trade certificate, 10 years, upper end: BEML basic pay 16,900 (indpay:in-beml) x 1.591 (dearness allowance, indpay:in-ida) x 12 x 1.03^10, house rent not counted; the lower end is indpay:in-est-10 | 433600 | INR a year | IP-IN-BEML | 2026-12-22 |
| machop:us-ooh-jobs | United States, metal and plastic machine workers, jobs in 2025; fabricated metal products 25 %, plastics and rubber 15 %, transportation equipment 14 %, primary metal 12 %, machinery 10 % | 963000 | jobs | US-OOH-MM | 2026-12-22 |
| machop:us-ooh-look | United States, metal and plastic machine workers, projected change in jobs 2025--2035, to 900,000, because of numerically controlled tools and robots; about 78,100 openings a year, all replacements | -7 | % | US-OOH-MM | 2026-12-22 |
| machop:us-ooh-train | United States, metal and plastic machine workers: a high-school diploma; basic operators learn in a few months, operators of numerically controlled tools in up to a year; no certificate required | few months--1 year | training | US-OOH-MM | 2026-12-22 |
| machop:us-ooh-duty | United States: setters prepare the machine, make test runs and the first pieces, inspect them, then hand over; operators load, watch, adjust speeds, check parts, change worn tools, fix small faults and call a mechanic for the rest; many do both | 2 | roles | US-OOH-MM | 2026-12-22 |
| machop:us-ooh-pay | United States, median pay by machine, May 2025: milling 52,800; computer-controlled tool operators 50,690; lathe 50,620; drilling 49,080; forging 49,030; extruding 47,720; grinding 46,550; cutting and press 46,330; molding and casting 44,350; plating 43,960 | 43960--52800 | USD a year | US-OOH-MM | 2026-12-22 |
| machop:us-ooh-adv | United States: operators commonly move into setup or machinery maintenance; setters may become industrial machinery mechanics, machinists or tool and die makers; some become supervisors | 1 rule | rule | US-OOH-MM | 2026-12-22 |
| machop:us-prog | United States, median pay of programmers of computer-controlled tools, May 2025 | 68120 | USD a year | US-OOH-MM | 2026-12-22 |
| machop:us-ppe | United States, multiple machine tool setters and operators who wear common protective equipment every day | 98 | % | US-ONET-MM | 2026-12-22 |
| machop:us-stand | United States, same workers standing almost all the time 63, more than half the time 23 | 63 / 23 | % | US-ONET-MM | 2026-12-22 |
| machop:us-exact | United States, same workers for whom being exact is extremely important 73, very important 23 | 73 / 23 | % | US-ONET-MM | 2026-12-22 |
| machop:us-week | United States, same workers with more than 40 hours a week 61, 40 hours 39 | 61 / 39 | % | US-ONET-MM | 2026-12-22 |
| machop:us-pace | United States, same workers for whom the pace of the equipment is extremely important 39, very important 29 | 39 / 29 | % | US-ONET-MM | 2026-12-22 |
| machop:us-auto | United States, same workers whose job is highly automated 42, moderately automated 31 | 42 / 31 | % | US-ONET-MM | 2026-12-22 |
| machop:us-noise | United States, same workers exposed to distracting or uncomfortable noise every day 43; to contaminants every day 41; to minor burns, cuts, bites or stings every day 39 | 43 / 41 / 39 | % | US-ONET-MM | 2026-12-22 |
| machop:us-err | United States, same workers for whom an error would be very serious 39, serious 37 | 39 / 37 | % | US-ONET-MM | 2026-12-22 |
| machop:us-tasks | United States, same workers, tasks: reading blueprints or job orders; placing and securing the work; fitting drills, cutters, dies and guides; setting speeds, feeds and coolants; inspecting with rules, templates and gauges; removing burrs; changing worn tools; oiling and cleaning; recording data; instructing others | 10 | tasks | US-ONET-MM | 2026-12-22 |
| machop:us-mech | United States, median pay of industrial machinery mechanics 64,520 and of machinists 58,750, May 2025 | 58750--64520 | USD a year | US-ONET-W | 2026-12-22 |
| machop:uk-st | England, engineering operative apprenticeship ST0537, level 2: typical duration without the assessment (12 to 18 months in the text); each employer sets the selection criteria; roles include machine setter and operative | 12 | months | UK-ST0537 | 2026-12-22 |
| machop:uk-st-emp | England, employers that wrote the engineering operative standard, among them JCB, Roquette, Siemens, Renishaw, Severfield and the Ministry of Defence | 6 | employers named | UK-ST0537 | 2026-12-22 |
| machop:uk-st-do | England, engineering operative, materials role: plans the operation, prepares equipment and tooling, completes the set-up, runs it within safe practice, checks quality during and after | 5 | duties | UK-ST0537 | 2026-12-22 |
| machop:uk-ncs | United Kingdom, engineering operative, average pay shown: starter 22,000, experienced 33,000; 40 to 44 hours a week, evenings and weekends, on shifts | 22000--33000 | GBP a year | UK-NCS-EO | 2026-12-22 |
| machop:uk-ncs-gcse | United Kingdom: usual requirements for an apprenticeship, foundation level none; intermediate level some GCSEs with English and maths; advanced level 5 GCSEs at grades 9 to 4 | 3 | levels | UK-NCS-EO | 2026-12-22 |
| machop:nl-mb | Netherlands, Mechanisch operator B, mbo level 3: average length (4,800 study hours); runs, watches and maintains the equipment, rebuilds it for the next product, connects components, checks the product, guides and instructs colleagues; the profession is not regulated | 3 | years | NL-SBB-MB | 2026-12-22 |
| machop:nl-mb-where | Netherlands, Mechanisch operator B: firms of food, textiles, paper, printing, petroleum, chemicals, medicines, rubber and plastics, metals, machines, electrical goods, vehicles, wood and furniture | 15 | industries named | NL-SBB-MB | 2026-12-22 |
| machop:nl-oc | Netherlands: from Mechanisch operator B (level 3) the usual next step is Operator C, level 4 | 4 | level | NL-SBB-OC | 2026-12-22 |
| machop:nl-place | Netherlands, metal and engineering agreement: placing of a machine operator in group C, one above the line operator, from entry to ten years, assumed by this book | C | group | IP-NL-MT | 2026-12-22 |
| machop:nl-cbs | Netherlands, 2025, machine operators (BRC 0771), hourly pay: P25 18.5, median 22.9, P75 29.3; 66,000 employees | 22.9 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| machop:fr-cima | France, title Conducteur d'installations et de machines automatisées, level 3, at Afpa: about 5 months, 700 hours, of which 175 in a firm; reading, writing and counting wished; preparing, starting, running, first-level maintenance | 700 | hours | FR-AFPA-CIMA | 2026-12-22 |
| machop:fr-cima-res | France, same course at Afpa, 2025: passed the title 85.9; found work within six months 78.3 | 85.9 / 78.3 | % | FR-AFPA-CIMA | 2026-12-22 |
| machop:fr-cima-next | France, same course: further titles of production technician or maintenance technician, level 4 | 4 | level | FR-AFPA-CIMA | 2026-12-22 |
| machop:fr-inrs | France: machines are involved in 10 to 15 % of the work accidents with four days off or more, about 55,000 a year, some twenty of them deadly; above 20 % in metalworking, wood, textiles, paper and chemicals | 55000 | accidents a year | FR-INRS-M1 | 2026-12-22 |
| machop:fr-inrs-when | France: share of the accidents with machines that happen during maintenance, cleaning or setting, not production | 60 | % | FR-INRS-M2 | 2026-12-22 |
| machop:es-mec | Spain, Técnico en Mecanizado (middle grade): length; outcomes include operator of machine tools, operator of machines to work metals, operator of industrial robots, metal polisher | 2000 | hours | ES-RD1398 | 2026-12-22 |
| machop:es-cut | Spain, Andalusia 2025, Técnico en Mecanizado, 22 results: cut-off mark of the main group from 5.00 (everyone admitted) to 6.58 at IES Ostippo, Estepa; IES El Arenal, Dos Hermanas 6.47; IES Pintor Pedro Gómez, Huelva 6.16; IES El Valle, Jaén 5.00 | 5.00--6.58 | mark out of 10 | ES-EDUCAWEB | 2026-12-22 |
| machop:es-place | Spain, Madrid metal agreement: placing of a machine operator in group 7 at entry and group 5 from two years, assumed by this book from the annex on groups (gaseng:es-met-map) | 7 / 5 | group | IP-ES-MET | 2026-12-22 |
| machop:es-ees | Spain, 2022, operators of fixed plant and machinery (CNO-11 subgroup 81), gross annual pay: P10 15,076, P25 19,815, median 25,846, P75 35,348, P90 46,555 | 25846 | EUR a year | ES-EES-OCC | 2026-12-22 |
| machop:in-mach | India, Craftsmen Training Scheme trade Machinist: two years after class 10 with science and mathematics, 2,400 hours and 300 of project or work, national level 4; minimum age 14; conventional milling, turning and grinding, then computer-controlled milling, to 0.02 mm | 2 | years | IN-CTS-MACH | 2026-12-22 |
| machop:in-goa | India, Goa, Farmagudi industrial training institute, yearly intake: Machinist 20, Turner 20, Fitter 20 | 20 | places | IN-GOA-FAR | 2026-12-22 |
| machop:in-beml-test | India, BEML 2026, operators on tenure: 40 machinists, 93 turners, 127 fitters, 44 welders, 58 electricians; first-class trade certificate (60 %) and apprenticeship certificate; a two-hour computer test of 100 questions, 60 on the trade; pass mark 45 %; selection on the test; engagement for at most four years; the company makes rail, mining, construction and defence equipment | 40 / 93 | posts | IP-IN-BEML | 2026-12-22 |
| machop:uk-sup | United Kingdom, 2025, production, factory and assembly supervisors (SOC 8160), all jobs, median pay | 34998 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
