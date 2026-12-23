import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="semiconductor-fabrication-technician"; prefix="chipfab"; title="Semiconductor fabrication technician"
intro="""Pay: the agreement of the chip maker NXP in the Netherlands, the notice of India's public chip laboratory, wage floors of the
places where Brazil and Indonesia make chips; general scales elsewhere. Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("473C","Techniciens de fabrication et de contrôle-qualité en électricité, électromécanique et électronique")
_n="chipfab:nl-nxp chipfab:nl-place"
nl=[(2579,2579,"month",12,2026,"A",_n,"Agreement of the chip maker NXP, April 2026, job group 30, positions 80, 90, 95 and 100 of its scale; group and years assumed; 8\\,\\% holiday allowance and up to 33.5\\,\\% for shifts on top.","position 80"),
    (2901,2901,"month",12,2026,"A",_n,"","position 90"),(3062,3062,"month",12,2026,"A",_n,"","position 95"),(3223,3223,"month",12,2026,"A",_n,"","reference pay")]
_e="indpay:es-met-g4 chipfab:es-place"
es=[(22030.78,22030.78,"year","",2026,"A",_e,"Madrid metal agreement, 2026, yearly pay of groups 6, 5 and 4; the placing and the years are assumed.","group 6"),
    (22263.68,22263.68,"year","",2026,"A",_e,"","group 5"),(22263.68,23930.65,"year","",2026,"A",_e,"","groups 5 and 4"),(23930.65,23930.65,"year","",2026,"A",_e,"","group 4")]
_p="indpay:pt-ani-pq elec:pt-14 chipfab:pt-place"
pt=[(960,960,"month",14,2026,"A",_p,"Electrical and electronic goods agreement, April 2026: trainee, pre-skilled, then skilled worker; 14 payments.","trainee"),
    (988,988,"month",14,2026,"A",_p,"","pre-skilled"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker")]
br=br_range("chipfab",2049.76,2388.50,"chipfab:br-rs","chipfab:br-rs","Wage floors set by law in Rio Grande do Sul, May 2026: electrical industries, then technicians of middle level; 13 payments.",R)
globals()["in"]=in_matrix(3,"chipfab:in-scl","Pay level 3 of central government with dearness allowance: Technician B at the public Semi-Conductor Laboratory.")
id=[]
for i,(p,k) in enumerate(zip(P4,(1.0,1.0315,1.0640,1.1677))):
    v=round(5357982*k,-4)
    id.append((v,v,"month",12,2026,"E",f"chipfab:id-est-{p} chipfab:id-btm","The Batam minimum wage of 2026 at entry; law makes it a floor for the first year of service only." if not i else "","the Batam minimum wage times the seniority steps of the civil service"))
    R.append(f"id-est-{p} | Estimate, Indonesia, factory worker in Batam, {p} years: the Batam minimum wage of 2026 (5,357,982) times the seniority growth of the civil-service scale (stmed:id-3b, years 0, 2, 4 and 10): x {k:.4f} | {v:.0f} | IDR a month | ID-BTM")
sa=sa_w("c","assistant technician with a training certificate")
us=("51-9141","Semiconductor Processing Technicians",37690,45640,51430,65010,82540)
uk=("3112","Electrical and electronics technicians")
S=SS("IP-BR-IMB","IP-IN-7CPC","IP-ES-MET","IP-PT-ANI","ES-EES-OCC","NL-CBS-86355","UK-ASHE-T14")+[
("NL-NXP","FNV, CAO NXP Semiconductors Netherlands, 1 January 2026 to 31 December 2027","https://www.fnv.nl/getmedia/b2ce5dc4-99d6-4932-b654-4496558ed4ce/1571-nxp-semiconductors-netherlands-cao-1-11-2022-tm-31-10-2023-v30102023.pdf?ext=.pdf"),
("IN-SCL","Semi-Conductor Laboratory, Advertisement SCL:DR:01/2026","https://www.scl.gov.in/career/Advertisement22102026.pdf"),
("BR-RS","Lei RS 16.514 of 20 May 2026, wage floors of Rio Grande do Sul","https://www.legisweb.com.br/legislacao/?id=496030"),
("BR-CEITEC","Ministério da Ciência, Tecnologia e Inovação, Ceitec prepara fábrica para chips de carbeto de silício, December 2026","https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/noticias/2026/12/ceitec-prepara-fabrica-para-chips-de-carbeto-de-silicio"),
("ID-BTM","Governor of the Riau Islands, decree on the Batam minimum wage 2026","https://disnaker.batam.go.id/wp-content/uploads/sites/36/2025/12/SK-UMK-BATAM-TAHUN-2026.pdf"),
("ID-POLI","Politeknik Negeri Batam, Diploma 3 Manufacturing Electronics Engineering","https://www.polibatam.ac.id/en/program-studi/diploma-3-manufacturing-electronics-engineering/"),
("IN-DGT","Directorate General of Training, Semiconductor Technician, Craftsmen Training Scheme","https://www.dgt.gov.in/sites/default/files/2024-08/Semiconductor%20Tech_CTS_NSQF%204.5.pdf"),
("FR-RNCP42846","France compétences, RNCP42846, opérateur micro-nanotechnologies","https://www.francecompetences.fr/recherche/rncp/42846/"),
("ES-RD588","Real Decreto 588/2026, curso de especialización en Desarrollo de equipos y sistemas electrónicos","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-15853"),
("PT-AMKOR","Amkor Technology Portugal, careers page, December 2026","https://amkor.com/careers/portugal/"),
("PT-ATEC","Amkor, partnership of Amkor Portugal with the training academy ATEC","https://amkor.com/blog/amkor-portugal-signs-strategic-education-partnership-with-atec/"),
("US-ONET-SC","O*NET OnLine, Semiconductor Processing Technicians 51-9141.00","https://www.onetonline.org/link/details/51-9141.00"),
("US-NOF","US Office of Apprenticeship, Bulletin 2025-43, Semiconductor Processing Technician","https://www.apprenticeship.gov/sites/default/files/bulletins/Bulletin%202025-43%20New%20NOF%20Semiconductor_Processing_Technician_0.docx"),
("US-PCC","Portland Community College, Microelectronics Technology","https://www.pcc.edu/programs/microelectronics/"),
("US-MESA","Mesa Community College, certificate in Industrial Technology for Semiconductor","https://www.mesacc.edu/programs/map/industrial-technology-semiconductor-ccl"),
("UK-WJEC","WJEC, first semiconductor qualifications for learners in Wales","https://www.wjec.co.uk/articles/wjec-launches-first-ever-semiconductor-qualifications-for-learners-in-wales/"),
("UK-HSE-SC","HSE, control of hazardous substances in semiconductor manufacturers in Great Britain in 2009","https://www.hse.gov.uk/engineering/assets/docs/semiconductor-manufacturers-report.pdf"),
]
R+=[
"nl-nxp | Netherlands, NXP agreement, monthly pay of job group 30 from 1 April 2026 at scale positions 80, 90, 95, 100 and 120: 2,579; 2,901; 3,062; 3,223; 3,868 | 2579--3868 | EUR a month | NL-NXP",
"nl-place | Netherlands, NXP agreement: chip-making technician placed in job group 30, entry at position 80 and reference pay after ten years, assumed by this book; groups run from 20 to G6 | 1 | group | NL-NXP",
"nl-rule | Netherlands, NXP agreement: an employee who meets the demands of the job reaches at least position 90, and in general grows to the reference pay (100); pay is reviewed once a year | 1 | rule | NL-NXP",
"nl-shift | Netherlands, NXP agreement, shift allowance: 17 for two crews; 22.5 for three crews with weekend checks; 33.5 for crews that cover 168 hours a week | 17--33.5 | % | NL-NXP",
"nl-hours | Netherlands, NXP agreement: crews of the five-shift rota have an average week of 31.5 to 37.5 hours | 31.5--37.5 | hours a week | NL-NXP",
"nl-rise | Netherlands, NXP agreement: pay rises by 3.1 % on 1 April 2026 and 3 % on 1 February 2027; the scales of groups 30 and 35 by 3.5 % in 2026 | 3.1 | % | NL-NXP",
"es-place | Spain, Madrid metal agreement: groups 6, 5 and 4 for a chip-making technician, assumed by this book | 3 | groups | IP-ES-MET",
"pt-place | Portugal, electrical and electronic goods agreement: qualified trades taken for a chip-making technician, assumed by this book; the agreement names no such post | 1 | grade | IP-PT-ANI",
"br-rs | Brazil, state of Rio Grande do Sul, wage floors by law of 20 May 2026: metal, mechanical and electrical-goods industries 2,049.76; technicians of middle level 2,388.50; for workers without a floor set by a federal law or a collective agreement | 2049.76--2388.50 | BRL a month | BR-RS",
"br-ceitec | Brazil, public chip maker Ceitec in Porto Alegre: plant idle for almost three years, now preparing a line for silicon-carbide power chips; first process qualification planned for 2027 | 2027 | year | BR-CEITEC",
"br-steps | Brazil, Ceitec: the front end of the new line needs about 300 process steps in a chain, on films with dimensions below one micrometre | 300 | steps | BR-CEITEC",
"br-tools | Brazil, Ceitec: a photolithography machine, which defines the patterns; an ion implanter, which puts chosen atoms in the material; furnaces that treat it at nearly 2,000 degrees Celsius | 3 | machines | BR-CEITEC",
"in-scl | India, Semi-Conductor Laboratory (Mohali), notice of October 2026: 83 posts, 41 of them Technician B, pay level 3, basic pay 21,700, about 41,940 a month with allowances; class 10, two-year ITI certificate in a trade such as electronics, instrumentation or refrigeration, and two years of experience; age 18 to 27 | 21700 | INR a month | IN-SCL",
"in-scl-test | India, same notice: computer-based test, at least 50 % in each part for general candidates, then a skill test that only passes or fails; the ranking follows the computer test | 50 | % | IN-SCL",
"in-scl-only | India, the laboratory calls itself the only maker of integrated devices in the country that goes from design to fabrication, assembly, packaging and testing | 1 | claim | IN-SCL",
"in-cts | India, ITI trade Semiconductor Technician: one year, 1,200 hours and 150 hours in a firm or a group project; entry after class 12 with physics and mathematics; 24 trainees a unit; covers materials, clean room, assembly and packaging, wafer probe testing, hazardous gases, vacuum, robots | 1200 | hours | IN-DGT",
"in-next | India, same trade: may progress to senior technician and project manager, or become an instructor | 1 | path | IN-DGT",
"id-btm | Indonesia, Batam minimum wage from 1 January 2026, for workers with less than one year of service; above one year the firm's own scale applies | 5357982 | IDR a month | ID-BTM",
"id-poli | Indonesia, Politeknik Negeri Batam, three-year diploma in manufacturing electronics: semiconductor fabrication, packaging of integrated circuits, circuit boards | 3 | diploma level | ID-POLI",
"fr-op | France, opérateur micro-nanotechnologies: makes very small components in a clean or ultra-clean room; starts production by software, checks and sets the machine with test pieces, changes tooling, stops a lot when something is wrong, assembles, measures with optics or X-rays, passes on to the next crew | 1 | description | FR-RNCP42846",
"fr-esd | France, same sheet: rules of the clean room and against static electricity; manages consumables by their expiry date | 1 | rule | FR-RNCP42846",
"fr-entry | France, same sheet: entry after a full final year of upper secondary or a course of level 4, passed or not; manual skill, rigour and respect for procedures; assessed in a simulated work situation and by a report on a placement | 4 | level | FR-RNCP42846",
"fr-reg | France, same sheet: not a regulated profession; an electrical authorisation is needed | 1 | rule | FR-RNCP42846",
"fr-tension | France, same sheet: shortage of operators and technicians already lasting; the market should more than double by 2035 | 2035 | year | FR-RNCP42846",
"fr-where | France, same sheet: firms of microelectronics, sensors, photonics, solar cells, batteries, medical devices, space and defence; research laboratories | 1 | list | FR-RNCP42846",
"es-spec | Spain, specialisation course Desarrollo de equipos y sistemas electrónicos (decree of July 2026), after one of six higher diplomas, among them electronic maintenance and industrial mechatronics; no course for chip making was found | 750 | hours | ES-RD588",
"pt-qa | Portugal, Amkor (Porto region), advertisement of December 2026 for a quality laboratory technician: class 12 or a higher diploma in electronics or a near field, good English, rotating shifts, experience with a microscope preferred | 12 | class | PT-AMKOR",
"pt-who | Portugal, Amkor took over the Portuguese firm Nanium in 2017 for its packaging of chips at wafer level | 2017 | year | PT-AMKOR",
"pt-atec | Portugal, Amkor offers placements to graduates of the training academy ATEC and gives an award to the best of them | 1 | agreement | PT-ATEC",
"us-tasks | United States, semiconductor processing technicians: inspect materials for surface defects with microscope and test equipment; clean wafers in chemical baths; load and unload chambers; move wafers with a vacuum wand or tweezers; start and adjust the machines; etch and polish; align a mask, expose to ultraviolet light and develop; look for leaks and ask for repairs; keep records | 17 | tasks | US-ONET-SC",
"us-jobs | United States, semiconductor processing technicians, employees in 2025; growth to 2035 7 % or more, much faster than average; openings a year 3,400 | 31200 | jobs | US-ONET-SC",
"us-edu | United States, same occupation: respondents who say a new hire needs a high-school diploma 84, less 12, a two-year degree 2 | 84 / 12 / 2 | % | US-ONET-SC",
"us-room | United States, same occupation: work every day in a controlled room 98; protective equipment every day 75 | 98 / 75 | % | US-ONET-SC",
"us-time | United States, same occupation: under time pressure every day | 73 | % | US-ONET-SC",
"us-rep | United States, same occupation: repeat the same movements almost all the time 70; use the hands almost all the time 72 | 70 / 72 | % | US-ONET-SC",
"us-haz | United States, same occupation: exposed to hazardous conditions every day 54; to disturbing noise every day 51; to contaminants every day 30 | 54 / 51 / 30 | % | US-ONET-SC",
"us-exact | United States, same occupation: being exact is extremely important 76, very important 21 | 76 / 21 | % | US-ONET-SC",
"us-week | United States, same occupation: work 40 hours a week 78, more 22 | 78 / 22 | % | US-ONET-SC",
"us-nof | United States, registered apprenticeship Semiconductor Processing Technician, approved in February 2025: hours of learning at work | 2700--4000 | hours | US-NOF",
"us-pcc | United States, Portland Community College: technician in two years or less, starting pay of graduates generally 56,000 to 65,000 depending on the shift; placements at Intel, Lam Research, Qorvo, Analog Devices | 56000--65000 | USD a year | US-PCC",
"us-pcc-shift | United States, same page: technicians work a fixed rota of 12-hour shifts, three days one week and four the next | 12 | hours | US-PCC",
"us-mesa | United States, Mesa Community College (Arizona): certificate in industrial technology for semiconductors, in two terms or less: circuits, vacuum, clean-room safety, hand tools, repair | 2 | terms | US-MESA",
"uk-wjec | United Kingdom (Wales), qualifications since April 2024: a level 2 introduction for beginners and a level 4 Higher Technical Certificate for semiconductor technicians, after a level 3 qualification or for workers of the sector who retrain | 4 | level | UK-WJEC",
"uk-foundry | United Kingdom, Semiconductor Skills Foundry Wales, run from Cardiff with public money: 100 new entrants to be trained by December 2024 | 100 | people | UK-WJEC",
"uk-hse | Great Britain, inspection of all 17 medium-sized and large chip makers in 2009: toxic gases, strong acids and solvents; arsenic compounds in some processes; many tasks automated and enclosed, so that exposure of production operators was limited; maintenance, servicing and cleaning had the highest potential for exposure; conditions better than in an average manufacturing company | 17 | companies | UK-HSE-SC",
"uk-cancer | Great Britain, study of cancer at one plant in Greenock (2001): inconclusive, total number of cancers about as expected, more than expected for some kinds; further study recommended | 2001 | year | UK-HSE-SC",
"uk-cuts | Great Britain, same report: at the time of the visits of 2009 many of the companies had recently cut output and staff, in a world downturn | 2009 | year | UK-HSE-SC",
]
