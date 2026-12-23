import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="water-treatment-operator"; prefix="watop"; title="Water and wastewater treatment operator"
intro="""Pay: agreements of the water companies (France 2025, Netherlands and Spain 2026, groups assumed); company agreement of Águas e Resíduos da Madeira 2025 (Portugal); notice of Caesb (Brazil); central pay matrix, level 2, assumed (India); Jakarta minimum wage (Indonesia, estimate); Saudi class C; national wages of occupation 51-8031 (United States); ASHE 2025, SOC 8134 (United Kingdom). Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `plineop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="watop:fr-min watop:fr-place"
fr_row="fr-ins"
fr=('628E','skilled workers of sanitation and waste treatment',"Agent de station d'épuration")  # 2026-12-23: survey band (notes, Stint 11)
_n="watop:nl-scale watop:nl-step watop:nl-place"
nl=[(3111,3329,"month",12,2026,"A",_n,"Agreement of the drinking-water companies, July 2026, groups 6 and 7 assumed, 2.5\\,\\% more for each good year; the holiday allowance comes on top.","first pay of the groups"),
(3269,3585,"month",12,2026,"A",_n,"","two to three rises of 2.5\\,\\%"),(3520,3767,"month",12,2026,"A",_n,"","five rises"),(3982,4261,"month",12,2026,"A",_n,"","ten rises")]
_e="watop:es-tab watop:es-def watop:es-place"
es=[(22034.95,22034.95,"year","",2026,"A",_e,"National agreement of the water cycle, provisional table of 2026; the levels for the years are assumed.","group 2, level B"),
(22564.64,22564.64,"year","",2026,"A",_e,"","group 2, level A"),(23170.39,23170.39,"year","",2026,"A",_e,"","group 3, level B"),(23851.61,23851.61,"year","",2026,"A",_e,"","group 3, level A")]
_p="watop:pt-arm watop:pt-posts watop:pt-place elec:pt-14"
pt=[(1009.58,1069.58,"month",14,2025,"S",_p,"Company agreement of the public water company of Madeira, 2025: operators of sewage works and of desalination plants; one or two levels more with the years, assumed; 14 payments.","levels 4 and 6"),
(1039.58,1099.58,"month",14,2025,"S",_p,"","levels 5 and 7"),(1069.58,1129.58,"month",14,2025,"S",_p,"","levels 6 and 8"),(1129.58,1189.58,"month",14,2025,"S",_p,"","levels 8 and 10")]
br=[(4426.60,4426.60,"month",13,2024,"S","watop:br-caesb elec:br-13","Operator of a treatment station at Caesb, the public water company of the Federal District, notice of November 2024; 13 payments.","on admission"),
(4869.27,4869.27,"month",13,2024,"S","watop:br-caesb elec:br-13","","after the probation period")]
for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(4869.27*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {p} years: the pay at Caesb after probation (watop:br-caesb) times {t} of 3 % (indpay:br-imb-step, another public company): 4,869.27 x {k} | {v:.2f} | BRL a month | WT-BR-CAESB")
    br.append((v,v,"month",13,2024,"E",f"watop:br-est-{p} watop:br-caesb indpay:br-imb-step","",f"the pay after probation raised by {t} of 3\\,\\%"))
x=in_matrix(2,"watop:in-place","Central pay matrix, level 2, with 63\\,\\% dearness allowance, the level of technicians with an ITI certificate, taken for the operator; no notice for the post was found.")
globals()["in"]=[(a,b,c,d,e,"E",g,h,i) for a,b,c,d,e,f,g,h,i in x]
id=id_min("The Jakarta minimum wage of 2026 at entry; the pay scales of the water companies were not found.")
sa=sa_w("c","assistant technicians, assumed")
us=("51-8031","water and wastewater treatment plant and system operators",39110,48040,60020,74780,91060)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("8134","Water and sewerage plant operatives")
uk_note="Pay survey of water and sewerage plant operatives, 2025, full-time."
S=SS("IP-IN-7CPC")+[
("WT-FR-AV23","Entreprises des services d'eau et d'assainissement (IDCC 2147), avenant n° 23 of 10 June 2025, minimum pay, copy of the publisher Tripalio","https://presse.tripalio.fr/wp-content/uploads/2025/08/IDCC-2147-Avenant-salaires.pdf"),
("WT-FR-RNCP","France compétences, BTS Métiers de l'eau, RNCP37964","https://www.francecompetences.fr/recherche/rncp/37964/"),
("WT-FR-EAU","Eaufrance, Les services publics d'eau et d'assainissement","https://www.eaufrance.fr/les-services-publics-deau-et-dassainissement"),
("WT-NL-CAO","FNV, Cao Waterbedrijven, 1 July 2025--30 June 2027","https://www.fnv.nl/getmedia/6b74e9c0-57c0-4de3-af3c-644f4c31d7a5/1086-waterbedrijven-cao-01-07-2025-tm-30-06-2027-v28082025.pdf?ext=.pdf"),
("WT-NL-CIV","SER, folder of CIV Water","https://www.ser.nl/-/media/ser/downloads/thema/llo/voorbeelden/civ-water-folder.pdf"),
("WT-ES-TAB","BOE-A-2026-3450, pay tables 2025 and 2026 of the agreement of the water cycle","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-3450"),
("WT-ES-CONV","BOE-A-2025-19029, VII Convenio colectivo estatal del ciclo integral del agua","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-19029"),
("WT-ES-RD114","Real Decreto 114/2017, Técnico en Redes y Estaciones de Tratamiento de Aguas","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2017-2310"),
("WT-ES-RD3","Real Decreto 3/2023, water for human consumption, article 48","https://www.boe.es/buscar/act.php?id=BOE-A-2023-628"),
("WT-PT-ARM","JORAM, III Série, no. 4 of 27 February 2025, company agreement of ARM -- Águas e Resíduos da Madeira","https://madeira.gov.pt//Portals/25/Documentos/Legislacao/AE_ARM_2025.pdf"),
("WT-PT-IEFP","IEFP, training reference Operador/a de Sistemas de Tratamento de Águas, 2007 (copy of the municipality of Cascais)","https://www.cascais.pt/sites/default/files/anexos/gerais/operador_de_sistemas_de_tratamento_de_residuos.pdf"),
("WT-BR-CAESB","Cebraspe, Caesb, notice no. 1 of 19 November 2024, as corrected to May 2025","https://cdn.cebraspe.org.br/concursos/CAESB_24/arquivos/Ed_1_CAESB_24_abertura_atualizado_ret_8.pdf"),
("WT-BR-IFSC","Instituto Federal de Santa Catarina, course plan Técnico em Saneamento","https://xn--caador-xua.ifsc.edu.br/documents/1035121/2535379/PPC+Subsequente+-+Saneamento.pdf/0c691fca-ecc8-44fe-9548-78fe983314bc"),
("WT-IN-DGT","Directorate General of Training, curriculum Pump Operator cum Mechanic","https://www.dgt.gov.in/sites/default/files/2025-01/Pump%20Operator%20cum%20Mech_CTS2.0_NSQF-3.5.pdf"),
("WT-ID-K138","Ministry of Manpower (Indonesia), decision KEP.138/MEN/VII/2010, competence standard of the operator of drinking-water systems","https://jdih.kemnaker.go.id/peraturan/detail/809/keputusan-menteri-tenaga-kerja-dan-transmigrasi-nomor-138-tahun-2010"),
("WT-SA-SWA","Saudipedia (Ministry of Media), Saudi Water Academy","https://saudipedia.com/en/saudi-water-academy"),
("WT-SA-EWA","Energy \\& Water Academy, Wastewater Treatment Plant Program".replace("\\&","and"),"https://ewa.edu.sa/course/wastewater-treatment-plant-program/"),
("WT-US-5408","Office of Personnel Management, federal wage system standard 5408, Wastewater Treatment Plant Operating, May 1992","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5400/fws5408.pdf"),
("WT-US-5409","Office of Personnel Management, federal wage system standard 5409, Water Treatment Plant Operating, May 1992","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5400/fws5409.pdf"),
("WT-US-ONET","O*NET OnLine, Water and Wastewater Treatment Plant and System Operators 51-8031.00","https://www.onetonline.org/link/details/51-8031.00"),
("WT-US-EPA","Environmental Protection Agency, About operator certification","https://www.epa.gov/dwcapacity/about-operator-certification"),
("WT-US-USGS","US Geological Survey, A visit to a wastewater treatment plant","https://www.usgs.gov/special-topics/water-science-school/science/a-visit-a-wastewater-treatment-plant"),
("WT-US-LV","Las Virgenes Municipal Water District, general unit salary schedule 2026","https://www.lvmwd.gov/files/6d16ee367/2026+General+Unit+Salary+Schedule.pdf"),
("WT-UK-NCS","National Careers Service, Water treatment worker","https://nationalcareers.service.gov.uk/job-profiles/water-treatment-worker"),
("WT-UK-HSE","Health and Safety Executive, INDG198, Working with sewage","https://www.hse.gov.uk/pubns/indg198.pdf"),
]
R+=[
"fr-min | France, private water and sewerage companies, yearly minimum of 2025 by group: I 22,862; II 23,693; III 25,257; IV 26,407; V 30,938; VI 40,289 | 22862--40289 | EUR a year | WT-FR-AV23",
"fr-oncall | France, same amendment: at least 15.36 euros for 24 hours on call | 15.36 | EUR a day | WT-FR-AV23",
"fr-place | France, same agreement: the operator placed in group II on entry, III from two years, III to IV at five, IV to V at ten, assumed by this book | II--V | groups | WT-FR-AV23",
"fr-bts | France, BTS Métiers de l'eau, level 5: runs installations and watches their effect on the environment, handles the by-products, takes part in building them, follows instruments, automation and remote control, leads a team; jobs: technician for running drinking water, sewage or industrial water | 5 | level | WT-FR-RNCP",
"fr-sect | France, same sheet, employers: municipalities, water companies, builders of plants, industries that use water, makers of equipment, public offices for water | 6 | kinds | WT-FR-RNCP",
"fr-serv | France, the municipality or a group of them answers for drinking water and sewage; it runs the service itself or gives it to an outside company; 24,975 public services in 2022 | 24975 | services | WT-FR-EAU",
"nl-scale | Netherlands, drinking-water companies, monthly pay from 1 July 2026, first and top pay: group 5 2,888 and 3,728; 6 3,111 and 4,023; 7 3,329 and 4,316; 8 3,630 and 4,720 | 2888--4720 | EUR a month | WT-NL-CAO",
"nl-step | Netherlands, same agreement: yearly rise by the appraisal: 0 below the norm, 2.5 % on it, 3.75 % above, 5 % far above | 0--5 | % a year | WT-NL-CAO",
"nl-place | Netherlands, same agreement: the operator placed in groups 6 and 7 with 2.5 % a year, assumed by this book; derived: 3,111 x 1.025^2 = 3,269; 3,329 x 1.025^3 = 3,585; ^5 3,520 and 3,767; ^10 3,982 and 4,261 | 6--7 | groups | WT-NL-CAO",
"nl-civ | Netherlands, CIV Water: supports vocational students (mbo) in the water sector, works with firms and schools; a course Waterbeheer beside the job (bbl); an optional part of the course on waste water, with practice in a treatment plant offered by the water authorities | 2 | courses | WT-NL-CIV",
"es-tab | Spain, agreement of the water cycle, provisional yearly pay of 2026: group 1 21,490.02; 2B 22,034.95; 2A 22,564.64; 3B 23,170.39; 3A 23,851.61; group 4 24,608.53 | 21490.02--24608.53 | EUR a year | WT-ES-TAB",
"es-extra | Spain, same table: 1.98 an hour at night, 4.94 a day in shifts round the clock, 22.00 a day on call, 88.97 a year for each year of service | 4 | extras | WT-ES-TAB",
"es-def | Spain, same agreement: group 2 level B works to precise instructions under close supervision; level A shows some initiative; group 3 coordinates and supervises; one year in group 1 leads to 2B | 2--3 | groups | WT-ES-CONV",
"es-place | Spain: 2B on entry, 2A from two years, 3B at five, 3A at ten, assumed by this book | 2B--3A | levels | WT-ES-CONV",
"es-hours | Spain, same agreement: 1,712 hours of work in 2026 and 1,700 from 2027 | 1712 | hours a year | WT-ES-CONV",
"es-2030 | Spain, same agreement: firms help their workers to have their skills recognised before 2030, as royal decree 3/2023 asks for operators of drinking-water plants, tanks and networks | 2030 | year | WT-ES-CONV",
"es-tit | Spain, Técnico en Redes y Estaciones de Tratamiento de Aguas: 2,000 hours, middle grade; jobs: operator of a drinking-water plant, operator of a sewage plant, fitter of water networks | 2000 | hours | WT-ES-RD114",
"es-cont | Spain, same title, taught: screening, removal of sand and grease, settling, activated sludge, filters and disinfection, lines of sludge and of gas; coagulation and doses of chlorine; remote measurement and control; problems of settling and of smell | 9 | subjects | WT-ES-RD114",
"es-art48 | Spain, royal decree 3/2023, article 48: all staff whose work can affect the quality of drinking water must have the minimum vocational qualification | rule | text | WT-ES-RD3",
"pt-arm | Portugal, ARM, pay levels 2025: 4 1,009.58; 5 1,039.58; 6 1,069.58; 7 1,099.58; 8 1,129.58; 10 1,189.58 | 1009.58--1189.58 | EUR a month | WT-PT-ARM",
"pt-posts | Portugal, same agreement: operator of sewage treatment in Porto Santo: technician 4, first level 4; operator of desalination: technician 3, first level 6; next levels by appraisal | 4 / 6 | levels | WT-PT-ARM",
"pt-place | Portugal, same agreement: one level more at two to three years, two at five and four at ten, assumed by this book | 0--4 | levels | WT-PT-ARM",
"pt-hours | Portugal, same agreement: 35 hours a week since January 2025 | 35 | hours | WT-PT-ARM",
"pt-iefp | Portugal, public training reference, level 2: operator of drinking-water plants (ETA), of sewage plants (ETAR) or of solid waste; runs, regulates and maintains the plant alone, does physical and chemical analyses, prevents and finds faults; 815 hours for the first part | 815 | hours | WT-PT-IEFP",
"br-caesb | Brazil, Caesb, operator of a treatment station: upper secondary school; 4,426.60 on admission and 4,869.27 after probation, 220 hours a month; changes chlorine cylinders, doses chemicals, works valves and pumps, takes samples, does simple routine analyses, records flow, cleans | 4426.60 / 4869.27 | BRL a month | WT-BR-CAESB",
"br-test | Brazil, same notice: a written test of 70 questions and a test of physical fitness | 70 | questions | WT-BR-CAESB",
"br-ifsc | Brazil, federal institute of Santa Catarina, Técnico em Saneamento after secondary school: 1,200 hours in three half-years, 30 places a class, 60 a year | 1200 / 60 | hours / places | WT-BR-IFSC",
"in-dgt | India, ITI trade Pump Operator cum Mechanic: one year, 1,200 hours and 150 in a firm; class 10 with science and mathematics; 20 places a unit; jobs: pump-station operator of a waterworks, may test water for chlorine, acidity and turbidity | 1200 / 20 | hours / places | WT-IN-DGT",
"in-place | India: an operator with an ITI certificate placed in level 2 of the central pay matrix, assumed by this book | 2 | level | IP-IN-7CPC",
"id-std | Indonesia, national competence standard for the operator of drinking-water systems, 2010 | 1 | standard | WT-ID-K138",
"sa-swa | Saudi Arabia, Saudi Water Academy, of the Saudi Water Authority: programmes for operators and technicians who hold a diploma of a technical or industrial college; for workers of desalination plants; first training centres in 1982 | 1982 | year | WT-SA-SWA",
"sa-ewa | Saudi Arabia, Energy and Water Academy, programme for operating wastewater plants: diploma or higher asked; pumps, raw sewage, chemicals, laboratory instruments, reuse of treated water | 1 | programme | WT-SA-EWA",
"us-5408 | United States, federal standard, wastewater plant operator: grade 7 pretreatment and settling, routine tests to printed instructions, checked by others; grade 8 also the biological stage, oxygen demand, more sampling points | 7 / 8 | grades | WT-US-5408",
"us-5409 | United States, federal standard, water plant operator: grade 7 pumping and one or a few simple steps, keeps the level of the tanks and the pressure in the pipes; grade 8 chlorine, fluoride and other processes without filters, also swimming pools; reports checked at the end of the shift | 7 / 8 / 9 | grades | WT-US-5409",
"us-phys | United States, both standards: much walking, standing on concrete, climbing stairs and ladders, turning valves; items of up to 18 kilograms lifted often; constant noise, turning machines, chemicals, fumes; face shield, gloves, respirator | 18 | kilograms | WT-US-5408",
"us-ctx | United States, water and wastewater operators: outdoors in all weather every day 70 %; in a vehicle every day 67 %; safety equipment every day 67 %; contaminants every day 50 %; noise every day 42 %; 40 hours a week 67 %, more 33 %; moderately automated 67 %; irregular hours 43 % | 70 / 67 / 67 / 50 / 42 / 67 / 33 / 67 / 43 | % of answers | WT-US-ONET",
"us-tasks | United States, same group: collect and test samples; adjust the controls; add ammonia, chlorine or lime; read meters and record; inspect equipment | 5 | tasks | WT-US-ONET",
"us-edu | United States, same group, asked of a new hire: high-school diploma 50 %, certificate after it 38 % | 50 / 38 | % of answers | WT-US-ONET",
"us-emp | United States, same group: 131,000 employees in 2025; employment expected to fall by 1 % or more by 2035; 10,000 openings a year | 131000 / 10000 | employees / openings | WT-US-ONET",
"us-lv | United States, Las Virgenes district (California), 2026, an hour, first and last step: operator in training 30.38 and 41.81; operator I 35.23 and 48.49; II 38.89 and 53.52; III 46.23 and 63.62; senior operator 49.78 and 68.51; derived for 2,080 hours: 30.3789 x 2,080 = 63,188; 63.6196 x 2,080 = 132,329 | 30.38--68.51 | USD an hour | WT-US-LV",
"us-cert | United States, operator certification: minimum professional standards for running public water systems, managed by the states, whose requirements differ | rule | text | WT-US-EPA",
"us-visit | United States, stages of a sewage plant: screens take out wood, rocks and even dead animals; the plant lies low, so that gravity brings the sewage; air is blown through; coffee grounds and sand settle; sludge sinks and scum of grease and soap is raked off; sand filters; chlorine; the sludge stays 20 to 30 days in heated tanks where bacteria digest it; too much chlorine harms fish | 20--30 | days | WT-US-USGS",
"uk-ncs | United Kingdom, water treatment worker: 42 to 44 hours a week, evenings, weekends and bank holidays, shifts; control room; dirty, cramped, at height, outdoors; medical check and a safety passport of the water industry; next steps team leader, engineering technician, water engineer | 42--44 | hours | WT-UK-NCS",
"uk-app | United Kingdom, same page: apprenticeships in water treatment at level 2 or 3, 18 months to 4 years; 5 GCSEs at grades 9 to 4 for level 3 | 1.5--4 | years | WT-UK-NCS",
"uk-hse | United Kingdom, leaflet on sewage: most illnesses are mild upsets of the stomach, but leptospirosis (Weil's disease, from rat urine), hepatitis, asthma and infections of skin or eyes occur; the usual way in is from hand to mouth, by eating, drinking, smoking or wiping the face; treatment does not kill all the germs | 5 | illnesses | WT-UK-HSE",
]
