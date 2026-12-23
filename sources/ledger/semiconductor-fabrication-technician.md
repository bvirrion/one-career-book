# Ledger --- Semiconductor fabrication technician (prefix `chipfab`), Book 2, written 2026-12-22

Pay: the agreement of the chip maker NXP in the Netherlands, the notice of India's public chip laboratory, wage floors of the
places where Brazil and Indonesia make chips; general scales elsewhere. Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9141, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9141.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-ANI | Portugal, electrical and electronic goods agreement, 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| ES-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-NXP | FNV, CAO NXP Semiconductors Netherlands, 1 January 2026 to 31 December 2027 | https://www.fnv.nl/getmedia/b2ce5dc4-99d6-4932-b654-4496558ed4ce/1571-nxp-semiconductors-netherlands-cao-1-11-2022-tm-31-10-2023-v30102023.pdf?ext=.pdf |
| IN-SCL | Semi-Conductor Laboratory, Advertisement SCL:DR:01/2026 | https://www.scl.gov.in/career/Advertisement22102026.pdf |
| BR-RS | Lei RS 16.514 of 20 May 2026, wage floors of Rio Grande do Sul | https://www.legisweb.com.br/legislacao/?id=496030 |
| BR-CEITEC | Ministério da Ciência, Tecnologia e Inovação, Ceitec prepara fábrica para chips de carbeto de silício, December 2026 | https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/noticias/2026/12/ceitec-prepara-fabrica-para-chips-de-carbeto-de-silicio |
| ID-BTM | Governor of the Riau Islands, decree on the Batam minimum wage 2026 | https://disnaker.batam.go.id/wp-content/uploads/sites/36/2025/12/SK-UMK-BATAM-TAHUN-2026.pdf |
| ID-POLI | Politeknik Negeri Batam, Diploma 3 Manufacturing Electronics Engineering | https://www.polibatam.ac.id/en/program-studi/diploma-3-manufacturing-electronics-engineering/ |
| IN-DGT | Directorate General of Training, Semiconductor Technician, Craftsmen Training Scheme | https://www.dgt.gov.in/sites/default/files/2024-08/Semiconductor%20Tech_CTS_NSQF%204.5.pdf |
| FR-RNCP42846 | France compétences, RNCP42846, opérateur micro-nanotechnologies | https://www.francecompetences.fr/recherche/rncp/42846/ |
| ES-RD588 | Real Decreto 588/2026, curso de especialización en Desarrollo de equipos y sistemas electrónicos | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-15853 |
| PT-AMKOR | Amkor Technology Portugal, careers page, December 2026 | https://amkor.com/careers/portugal/ |
| PT-ATEC | Amkor, partnership of Amkor Portugal with the training academy ATEC | https://amkor.com/blog/amkor-portugal-signs-strategic-education-partnership-with-atec/ |
| US-ONET-SC | O*NET OnLine, Semiconductor Processing Technicians 51-9141.00 | https://www.onetonline.org/link/details/51-9141.00 |
| US-NOF | US Office of Apprenticeship, Bulletin 2025-43, Semiconductor Processing Technician | https://www.apprenticeship.gov/sites/default/files/bulletins/Bulletin%202025-43%20New%20NOF%20Semiconductor_Processing_Technician_0.docx |
| US-PCC | Portland Community College, Microelectronics Technology | https://www.pcc.edu/programs/microelectronics/ |
| US-MESA | Mesa Community College, certificate in Industrial Technology for Semiconductor | https://www.mesacc.edu/programs/map/industrial-technology-semiconductor-ccl |
| UK-WJEC | WJEC, first semiconductor qualifications for learners in Wales | https://www.wjec.co.uk/articles/wjec-launches-first-ever-semiconductor-qualifications-for-learners-in-wales/ |
| UK-HSE-SC | HSE, control of hazardous substances in semiconductor manufacturers in Great Britain in 2009 | https://www.hse.gov.uk/engineering/assets/docs/semiconductor-manufacturers-report.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| chipfab:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 473C Techniciens de fabrication et de contrôle-qualité en électricité, électromécanique et électronique, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chipfab:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (chipfab:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chipfab:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (chipfab:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chipfab:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (chipfab:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chipfab:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (chipfab:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chipfab:us-oes | United States, wages of Semiconductor Processing Technicians (SOC 51-9141), May 2025: P10 37,690, P25 45,640, median 51,430, P75 65,010, P90 82,540 | 51430 | USD a year | ONET-W | 2026-12-22 |
| chipfab:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (chipfab:us-oes) | 37690 | USD a year | ONET-W | 2026-12-22 |
| chipfab:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (chipfab:us-oes) | 45640 | USD a year | ONET-W | 2026-12-22 |
| chipfab:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (chipfab:us-oes) | 48540 | USD a year | ONET-W | 2026-12-22 |
| chipfab:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (chipfab:us-oes) | 51430 | USD a year | ONET-W | 2026-12-22 |
| chipfab:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3112 Electrical and electronics technicians, full-time employee jobs (15.0 thousand): gross annual pay, P10 25,656, P25 27,868, median 34,983 | 34983 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chipfab:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (chipfab:uk-ashe) | 25660 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chipfab:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (chipfab:uk-ashe) | 27870 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chipfab:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (chipfab:uk-ashe) | 31430 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chipfab:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (chipfab:uk-ashe) | 34980 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| chipfab:br-est-5 | Estimate, Brazil, 5 years: the entry range (chipfab:br-rs, chipfab:br-rs) times one grade of 3 % (indpay:br-imb-step): 2,049.76 x 1.03; 2,388.50 x 1.03 | 2111.25--2460.16 | BRL a month | IP-BR-IMB | 2026-12-22 |
| chipfab:br-est-10 | Estimate, Brazil, 10 years: the entry range (chipfab:br-rs, chipfab:br-rs) times two grades of 3 % (indpay:br-imb-step): 2,049.76 x 1.0609; 2,388.50 x 1.0609 | 2174.59--2533.96 | BRL a month | IP-BR-IMB | 2026-12-22 |
| chipfab:id-est-0 | Estimate, Indonesia, factory worker in Batam, 0 years: the Batam minimum wage of 2026 (5,357,982) times the seniority growth of the civil-service scale (stmed:id-3b, years 0, 2, 4 and 10): x 1.0000 | 5360000 | IDR a month | ID-BTM | 2026-12-22 |
| chipfab:id-est-2-3 | Estimate, Indonesia, factory worker in Batam, 2-3 years: the Batam minimum wage of 2026 (5,357,982) times the seniority growth of the civil-service scale (stmed:id-3b, years 0, 2, 4 and 10): x 1.0315 | 5530000 | IDR a month | ID-BTM | 2026-12-22 |
| chipfab:id-est-5 | Estimate, Indonesia, factory worker in Batam, 5 years: the Batam minimum wage of 2026 (5,357,982) times the seniority growth of the civil-service scale (stmed:id-3b, years 0, 2, 4 and 10): x 1.0640 | 5700000 | IDR a month | ID-BTM | 2026-12-22 |
| chipfab:id-est-10 | Estimate, Indonesia, factory worker in Batam, 10 years: the Batam minimum wage of 2026 (5,357,982) times the seniority growth of the civil-service scale (stmed:id-3b, years 0, 2, 4 and 10): x 1.1677 | 6260000 | IDR a month | ID-BTM | 2026-12-22 |
| chipfab:nl-nxp | Netherlands, NXP agreement, monthly pay of job group 30 from 1 April 2026 at scale positions 80, 90, 95, 100 and 120: 2,579; 2,901; 3,062; 3,223; 3,868 | 2579--3868 | EUR a month | NL-NXP | 2026-12-22 |
| chipfab:nl-place | Netherlands, NXP agreement: chip-making technician placed in job group 30, entry at position 80 and reference pay after ten years, assumed by this book; groups run from 20 to G6 | 1 | group | NL-NXP | 2026-12-22 |
| chipfab:nl-rule | Netherlands, NXP agreement: an employee who meets the demands of the job reaches at least position 90, and in general grows to the reference pay (100); pay is reviewed once a year | 1 | rule | NL-NXP | 2026-12-22 |
| chipfab:nl-shift | Netherlands, NXP agreement, shift allowance: 17 for two crews; 22.5 for three crews with weekend checks; 33.5 for crews that cover 168 hours a week | 17--33.5 | % | NL-NXP | 2026-12-22 |
| chipfab:nl-hours | Netherlands, NXP agreement: crews of the five-shift rota have an average week of 31.5 to 37.5 hours | 31.5--37.5 | hours a week | NL-NXP | 2026-12-22 |
| chipfab:nl-rise | Netherlands, NXP agreement: pay rises by 3.1 % on 1 April 2026 and 3 % on 1 February 2027; the scales of groups 30 and 35 by 3.5 % in 2026 | 3.1 | % | NL-NXP | 2026-12-22 |
| chipfab:es-place | Spain, Madrid metal agreement: groups 6, 5 and 4 for a chip-making technician, assumed by this book | 3 | groups | IP-ES-MET | 2026-12-22 |
| chipfab:pt-place | Portugal, electrical and electronic goods agreement: qualified trades taken for a chip-making technician, assumed by this book; the agreement names no such post | 1 | grade | IP-PT-ANI | 2026-12-22 |
| chipfab:br-rs | Brazil, state of Rio Grande do Sul, wage floors by law of 20 May 2026: metal, mechanical and electrical-goods industries 2,049.76; technicians of middle level 2,388.50; for workers without a floor set by a federal law or a collective agreement | 2049.76--2388.50 | BRL a month | BR-RS | 2026-12-22 |
| chipfab:br-ceitec | Brazil, public chip maker Ceitec in Porto Alegre: plant idle for almost three years, now preparing a line for silicon-carbide power chips; first process qualification planned for 2027 | 2027 | year | BR-CEITEC | 2026-12-22 |
| chipfab:br-steps | Brazil, Ceitec: the front end of the new line needs about 300 process steps in a chain, on films with dimensions below one micrometre | 300 | steps | BR-CEITEC | 2026-12-22 |
| chipfab:br-tools | Brazil, Ceitec: a photolithography machine, which defines the patterns; an ion implanter, which puts chosen atoms in the material; furnaces that treat it at nearly 2,000 degrees Celsius | 3 | machines | BR-CEITEC | 2026-12-22 |
| chipfab:in-scl | India, Semi-Conductor Laboratory (Mohali), notice of October 2026: 83 posts, 41 of them Technician B, pay level 3, basic pay 21,700, about 41,940 a month with allowances; class 10, two-year ITI certificate in a trade such as electronics, instrumentation or refrigeration, and two years of experience; age 18 to 27 | 21700 | INR a month | IN-SCL | 2026-12-22 |
| chipfab:in-scl-test | India, same notice: computer-based test, at least 50 % in each part for general candidates, then a skill test that only passes or fails; the ranking follows the computer test | 50 | % | IN-SCL | 2026-12-22 |
| chipfab:in-scl-only | India, the laboratory calls itself the only maker of integrated devices in the country that goes from design to fabrication, assembly, packaging and testing | 1 | claim | IN-SCL | 2026-12-22 |
| chipfab:in-cts | India, ITI trade Semiconductor Technician: one year, 1,200 hours and 150 hours in a firm or a group project; entry after class 12 with physics and mathematics; 24 trainees a unit; covers materials, clean room, assembly and packaging, wafer probe testing, hazardous gases, vacuum, robots | 1200 | hours | IN-DGT | 2026-12-22 |
| chipfab:in-next | India, same trade: may progress to senior technician and project manager, or become an instructor | 1 | path | IN-DGT | 2026-12-22 |
| chipfab:id-btm | Indonesia, Batam minimum wage from 1 January 2026, for workers with less than one year of service; above one year the firm's own scale applies | 5357982 | IDR a month | ID-BTM | 2026-12-22 |
| chipfab:id-poli | Indonesia, Politeknik Negeri Batam, three-year diploma in manufacturing electronics: semiconductor fabrication, packaging of integrated circuits, circuit boards | 3 | diploma level | ID-POLI | 2026-12-22 |
| chipfab:fr-op | France, opérateur micro-nanotechnologies: makes very small components in a clean or ultra-clean room; starts production by software, checks and sets the machine with test pieces, changes tooling, stops a lot when something is wrong, assembles, measures with optics or X-rays, passes on to the next crew | 1 | description | FR-RNCP42846 | 2026-12-22 |
| chipfab:fr-esd | France, same sheet: rules of the clean room and against static electricity; manages consumables by their expiry date | 1 | rule | FR-RNCP42846 | 2026-12-22 |
| chipfab:fr-entry | France, same sheet: entry after a full final year of upper secondary or a course of level 4, passed or not; manual skill, rigour and respect for procedures; assessed in a simulated work situation and by a report on a placement | 4 | level | FR-RNCP42846 | 2026-12-22 |
| chipfab:fr-reg | France, same sheet: not a regulated profession; an electrical authorisation is needed | 1 | rule | FR-RNCP42846 | 2026-12-22 |
| chipfab:fr-tension | France, same sheet: shortage of operators and technicians already lasting; the market should more than double by 2035 | 2035 | year | FR-RNCP42846 | 2026-12-22 |
| chipfab:fr-where | France, same sheet: firms of microelectronics, sensors, photonics, solar cells, batteries, medical devices, space and defence; research laboratories | 1 | list | FR-RNCP42846 | 2026-12-22 |
| chipfab:es-spec | Spain, specialisation course Desarrollo de equipos y sistemas electrónicos (decree of July 2026), after one of six higher diplomas, among them electronic maintenance and industrial mechatronics; no course for chip making was found | 750 | hours | ES-RD588 | 2026-12-22 |
| chipfab:pt-qa | Portugal, Amkor (Porto region), advertisement of December 2026 for a quality laboratory technician: class 12 or a higher diploma in electronics or a near field, good English, rotating shifts, experience with a microscope preferred | 12 | class | PT-AMKOR | 2026-12-22 |
| chipfab:pt-who | Portugal, Amkor took over the Portuguese firm Nanium in 2017 for its packaging of chips at wafer level | 2017 | year | PT-AMKOR | 2026-12-22 |
| chipfab:pt-atec | Portugal, Amkor offers placements to graduates of the training academy ATEC and gives an award to the best of them | 1 | agreement | PT-ATEC | 2026-12-22 |
| chipfab:us-tasks | United States, semiconductor processing technicians: inspect materials for surface defects with microscope and test equipment; clean wafers in chemical baths; load and unload chambers; move wafers with a vacuum wand or tweezers; start and adjust the machines; etch and polish; align a mask, expose to ultraviolet light and develop; look for leaks and ask for repairs; keep records | 17 | tasks | US-ONET-SC | 2026-12-22 |
| chipfab:us-jobs | United States, semiconductor processing technicians, employees in 2025; growth to 2035 7 % or more, much faster than average; openings a year 3,400 | 31200 | jobs | US-ONET-SC | 2026-12-22 |
| chipfab:us-edu | United States, same occupation: respondents who say a new hire needs a high-school diploma 84, less 12, a two-year degree 2 | 84 / 12 / 2 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-room | United States, same occupation: work every day in a controlled room 98; protective equipment every day 75 | 98 / 75 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-time | United States, same occupation: under time pressure every day | 73 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-rep | United States, same occupation: repeat the same movements almost all the time 70; use the hands almost all the time 72 | 70 / 72 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-haz | United States, same occupation: exposed to hazardous conditions every day 54; to disturbing noise every day 51; to contaminants every day 30 | 54 / 51 / 30 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-exact | United States, same occupation: being exact is extremely important 76, very important 21 | 76 / 21 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-week | United States, same occupation: work 40 hours a week 78, more 22 | 78 / 22 | % | US-ONET-SC | 2026-12-22 |
| chipfab:us-nof | United States, registered apprenticeship Semiconductor Processing Technician, approved in February 2025: hours of learning at work | 2700--4000 | hours | US-NOF | 2026-12-22 |
| chipfab:us-pcc | United States, Portland Community College: technician in two years or less, starting pay of graduates generally 56,000 to 65,000 depending on the shift; placements at Intel, Lam Research, Qorvo, Analog Devices | 56000--65000 | USD a year | US-PCC | 2026-12-22 |
| chipfab:us-pcc-shift | United States, same page: technicians work a fixed rota of 12-hour shifts, three days one week and four the next | 12 | hours | US-PCC | 2026-12-22 |
| chipfab:us-mesa | United States, Mesa Community College (Arizona): certificate in industrial technology for semiconductors, in two terms or less: circuits, vacuum, clean-room safety, hand tools, repair | 2 | terms | US-MESA | 2026-12-22 |
| chipfab:uk-wjec | United Kingdom (Wales), qualifications since April 2024: a level 2 introduction for beginners and a level 4 Higher Technical Certificate for semiconductor technicians, after a level 3 qualification or for workers of the sector who retrain | 4 | level | UK-WJEC | 2026-12-22 |
| chipfab:uk-foundry | United Kingdom, Semiconductor Skills Foundry Wales, run from Cardiff with public money: 100 new entrants to be trained by December 2024 | 100 | people | UK-WJEC | 2026-12-22 |
| chipfab:uk-hse | Great Britain, inspection of all 17 medium-sized and large chip makers in 2009: toxic gases, strong acids and solvents; arsenic compounds in some processes; many tasks automated and enclosed, so that exposure of production operators was limited; maintenance, servicing and cleaning had the highest potential for exposure; conditions better than in an average manufacturing company | 17 | companies | UK-HSE-SC | 2026-12-22 |
| chipfab:uk-cancer | Great Britain, study of cancer at one plant in Greenock (2001): inconclusive, total number of cancers about as expected, more than expected for some kinds; further study recommended | 2001 | year | UK-HSE-SC | 2026-12-22 |
| chipfab:uk-cuts | Great Britain, same report: at the time of the visits of 2009 many of the companies had recently cut output and staff, in a world downturn | 2009 | year | UK-HSE-SC | 2026-12-22 |
