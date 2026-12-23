import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="glass-production-operator"; prefix="glasop"; title="Glass production operator"
intro="""Pay: agreements of the glass industry in France, the Netherlands (Ardagh Glass), Spain and Portugal (Normax); the wage floor of the
glass industry of Rio Grande do Sul; the minimum wages of Uttar Pradesh. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `bls`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="glasop:fr-grid glasop:fr-place minw:fr-smic"
fr=('626B','other skilled operators: metal making, glass, building materials','Verrier; Conducteur de machine formage verre creux; Conducteur de trempe')  # 2026-12-23: survey band (notes, Stint 11)
_n="glasop:nl-grid glasop:nl-steps glasop:nl-place"
nl=[(2653.79,2948.64,"month",12,2026,"A",_n,"Ardagh Glass agreement, April 2026, scale 5, a step a year; the scale is assumed; 8\\,\\% holiday allowance, 5\\,\\% year-end pay and up to 28.5\\,\\% for shifts on top.","scale 5, starter's rate of 90\\,\\% to the first step"),
    (3039.75,3081.60,"month",12,2026,"A",_n,"","scale 5"),(3175.39,3175.39,"month",12,2026,"A",_n,"","scale 5"),(3269.64,3269.64,"month",12,2026,"A",_n,"","scale 5, top step")]
_e="glasop:es-grid glasop:es-place"
es=[(17598.35,17598.35,"year","",2026,"A",_e,"State agreement for the glass and ceramics industries, table of 2026, base pay and attendance bonus, groups 2 to 4; the years are assumed.","group 2, helper"),
    (17912.30,17912.30,"year","",2026,"A",_e,"","group 3"),(18904.20,18904.20,"year","",2026,"A",_e,"","group 4, machinist"),
    (18904.20,20383.31,"year","",2026,"A",_e+" glasop:es-seniority","","group 4, up to three seniority supplements of 3\\,\\% of the base")]
_p="glasop:pt-grid glasop:pt-posts elec:pt-14"
pt=[(922.50,922.50,"month",14,2026,"A",_p,"Normax agreement (glass flasks from tube), pay from January 2026; the years after the trainee grades are assumed; 14 payments.","trainee, first year"),
    (927.50,935.50,"month",14,2026,"A",_p,"","trainee, third and fourth years"),(1188.50,1188.50,"month",14,2026,"A",_p,"","machine operator, group 6"),(1188.50,1271,"month",14,2026,"A",_p,"","machine operator to operator-setter, groups 6 to 4")]
br=br_range("glasop",2049.76,2049.76,"glasop:br-rs","glasop:br-rs","Wage floor set by law in Rio Grande do Sul, May 2026, for the glass industry; 13 payments.",R)
_i="glasop:in-up glasop:in-place"
globals()["in"]=[(12356,13690,"month",12,2026,"S",_i,"Minimum wages of Uttar Pradesh from April 2026, from the cheapest to the dearest group of districts; the skill class for each number of years is assumed.","unskilled"),
    (13590,15059,"month",12,2026,"S",_i,"","semi-skilled"),(15224,16868,"month",12,2026,"S",_i,"","skilled"),(15224,16868,"month",12,2026,"S",_i,"","skilled")]
id=id_min()
sa=sa_w("c","assistant technicians, among them workers of factories")
us=("51-9041","Extruding, Forming, Pressing, and Compacting Machine Setters, Operators, and Tenders",34630,38360,45760,52580,63450)
_u="glasop:uk-ashe"
uk=[(24780,25240,"year","",2025,"E","glasop:uk-est-0 indpay:uk-floor "+_u,"","the legal minimum to the 20th percentile of process operatives"),(26070,31710,"year","",2025,"E","glasop:uk-est-2-3 "+_u,"","the first quartile to the median of process operatives"),
(31710,36040,"year","",2025,"E","glasop:uk-est-5 "+_u,"","the median to the 70th percentile of process operatives"),(38000,40500,"year","",2026,"E","glasop:uk-est-10 glasop:uk-encirc","","the range advertised by one bottle maker for an experienced operator")]
S=SS("IP-BR-IMB")+[
("FR-669-S","Accord du 6 mars 2025 sur les salaires minima, fabrication mécanique du verre (IDCC 669)","https://presse.tripalio.fr/wp-content/uploads/2025/06/IDCC-669-Accord-collectif-salaires.pdf"),
("FR-669-C","Avenant du 18 décembre 2024 à l'accord du 10 juillet 2024, classification, IDCC 669, on fiche-paie.fr","https://fiche-paie.fr/convention-collective/industries-de-fabrication-mecanique-du-verre-0669/texte/kalitext000053320392"),
("FR-RNCP422","France compétences, RNCP42255, certificat de spécialisation Conduite d'équipements verriers","https://www.francecompetences.fr/recherche/rncp/42255/"),
("FR-RNCP391","France compétences, RNCP39191, Conducteur de machines de verrerie","https://www.francecompetences.fr/recherche/rncp/39191/"),
("LU-H2801","ADEM (Luxembourg), copy of the French occupation sheet H2801, Conduite d'équipement de transformation du verre","https://rome.adem.etat.lu/pdf/modified/H2801_ADEM.pdf"),
("NL-ARDAGH","FNV, cao Ardagh Glass Benelux, 1 April 2026--31 March 2027","https://www.fnv.nl/getmedia/fb753aba-52f4-45d9-b878-573c6e26e95f/259-ardagh-glass-benelux-cao-010426-310327-v110926.pdf?ext=.pdf"),
("ES-BOE-GL","XXIII Convenio estatal de industrias extractivas, industrias del vidrio, cerámicas y afines 2025--2027, BOE-A-2026-9578","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-9578"),
("ES-VICI","Lanbide, certificate VICI0412, Operaciones en línea automática de fabricación y transformación de vidrio","https://web.lanbide.eus/descargas/egailancas/certificados/ficha/VICI0412_FIR.pdf"),
("PT-NORMAX26","Normax and FEVICCOM, amended agreement, BTE 34/2026","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte34_2026.pdf"),
("PT-NORMAX25","Normax and FEVICCOM, consolidated agreement, BTE 39/2025","https://bte.dgcp.mtsss.gov.pt/completos/2025/bte39_2025.pdf"),
("BR-RS","Lei RS 16.514 of 20 May 2026, wage floors of Rio Grande do Sul","https://www.legisweb.com.br/legislacao/?id=496030"),
("IN-UP-MW","Uttar Pradesh, interim order on minimum wages from 1 April 2026, copy on comply4hr.com","https://comply4hr.com/mw/UP2026UP2026AP2.pdf"),
("IN-MSME-GL","MSME Technology Centre, Glass Manufacturing Technician","https://msmetcerp.cttc.gov.in/qualifications/glass-manufacturing-technician"),
("US-ONET-EX","O*NET OnLine, Extruding, Forming, Pressing, and Compacting Machine Setters, Operators, and Tenders 51-9041.00","https://www.onetonline.org/link/details/51-9041.00"),
("US-ONET-GB","O*NET OnLine, Glass Blowers, Molders, Benders, and Finishers 51-9195.04","https://www.onetonline.org/link/details/51-9195.04"),
("UK-ENC26","Encirc, vacancy IS Operator, Elton, closing 22 July 2026","https://careers.encirc360.com/jobs/job/IS-Operator/1725"),
("UK-ENC25","Encirc, vacancy IS Operator, Elton, closing 17 March 2025","https://careers.encirc360.com/jobs/job/IS-Operator/1070"),
("UK-ST0206","Apprenticeship standard ST0206/01, Glass Manufacturing Operator, 2017, on dera.ioe.ac.uk","https://dera.ioe.ac.uk/id/eprint/29459/1/Apprenticeship_Standard__Glass_Manufacturing_Operator.pdf"),
("UK-ST0206W","Skills England, ST0206 Glass manufacturing operator","https://skillsengland.education.gov.uk/apprenticeships/st0206"),
("UK-HSE-GL","Health and Safety Executive, Glass and glazing","https://www.hse.gov.uk/non-metallic-minerals/glass.htm"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("IFC-GL","International Finance Corporation, EHS guidelines for glass manufacturing, 2007","https://www.ifc.org/content/dam/ifc/doc/2000/2007-glass-manufacturing-ehs-guidelines-en.pdf"),
]
R+=[
"fr-grid | France, mechanical glass making, monthly minimum for 151.67 hours from 1 April 2025: coefficient 125 1,801.84; 165 1,880.94; 180 1,901.78; 190 1,922.70; 200 1,945.93; 215 2,023.82; 230 2,100.33; 250 2,252.23 | 1801.84--2252.23 | EUR a month | FR-669-S",
"fr-place | France, same branch, classification of December 2024: a beginner machine operator or setter who holds the post at coefficient 180 at least, a confirmed one at 190; stand-ins and staff in training are left out; the 2026 grid was not found in an open source; the years are assumed by this book | 180 / 190 | coefficients | FR-669-C",
"fr-cs | France, certificat de spécialisation Conduite d'équipements verriers, created in February 2026, first exams in 2027: prepares and approves production, runs the equipment, adjusts during production, second-level upkeep; after a CAP of production operator or electrician; the trade is often worked in three or five shift crews because the material needs continuous work; also open through validated experience | 1 | diploma | FR-RNCP422",
"fr-firms | France, same record: the industry makes tubes for medicines, perfume bottles, food and drink containers, tableware | 4 | products | FR-RNCP422",
"fr-tasks | France, older diploma for operators of glass machines: takes the instructions of the crew before, spots faults, stops a run at the right moment, passes the instructions on; takes down and fits tooling, cleans the unit, sets the new run, changes a faulty mould on a running machine, checks products at set intervals; a control room follows the mixing and melting | 1 | list | FR-RNCP391",
"fr-h2801 | France, occupation sheet H2801: sets and watches an automatic installation; samples and checks for scratches, bubbles, straightness, thickness; finds causes such as dirty moulds, badly placed shears, thermal shock; watches the lehr, the press, the feeders; materials such as sand and broken glass (calcin) | 1 | list | LU-H2801",
"fr-h2801-in | France, same sheet: open with a CAP to bac in mechanics or electricity, or with industrial experience and no diploma; cards for lift trucks may be asked; shifts, weekends, holidays or nights; safety shoes, glasses, helmet, gloves, fire-resistant suit | 1 | rule | LU-H2801",
"fr-h2801-next | France, same sheet, close jobs: food, chemical, ceramics, metal and plastics equipment operator, pilot of a glass plant; later jobs: crew supervisor, setter, maintenance | 1 | list | LU-H2801",
"nl-grid | Netherlands, Ardagh Glass (Dongen and Moerdijk), monthly scale 5 from 1 April 2026, steps 0 to 7: 2,948.64; 2,992.91; 3,039.75; 3,081.60; 3,128.47; 3,175.39; 3,222.24; 3,269.64; starter's rate of 90 % 2,653.79 | 2653.79--3269.64 | EUR a month | NL-ARDAGH",
"nl-steps | Netherlands, same agreement: a step may be given after 6, 12 or 18 months; an extra year for those three years or more at the top; the starter's rates are for people without experience or training for the post | 6--18 | months | NL-ARDAGH",
"nl-place | Netherlands, same agreement: the post of machine operator is not placed in a scale in the text read; this book assumes scale 5, in the middle of the scales 3 to 7 | 5 | scale | NL-ARDAGH",
"nl-extra | Netherlands, same agreement, on top of the salary: continuous shifts 28.5 %, three shifts 20 %, two shifts 11.7 % (Moerdijk 20 %); holiday allowance 8 %; year-end pay 5 %; heat allowance 2.75 euros a shift worked at the hot end | 28.5 | % | NL-ARDAGH",
"nl-hours | Netherlands, same agreement: 38 hours a week on average, 33.6 on continuous rosters | 33.6--38 | hours a week | NL-ARDAGH",
"es-grid | Spain, glass, ceramics and extractive industries, yearly pay 2026, base for 455 days and attendance bonus for 280: group 1 17,480.05; 2 17,598.35; 3 17,912.30; 4 18,904.20; 5 20,160.00; 6 21,593.25; 7 23,495.15 | 17480.05--23495.15 | EUR a year | ES-BOE-GL",
"es-place | Spain, same agreement, automatic container glass: first- and second-class machinist and melter in group 4; furnace and line helpers in group 3 in other branches of glass; the years are assumed by this book | 2--4 | groups | ES-BOE-GL",
"es-seniority | Spain, same agreement: 3 % of the base for every three years, six times at most; group 4 base 16,434.60, three supplements 1,479.11; sum 20,383.31 | 20383.31 | EUR a year | ES-BOE-GL",
"es-g4 | Spain, same agreement: group 4 works on its own initiative under supervision, may have helpers, and asks for upper-secondary level or a vocational certificate with experience; group 2 asks for lower secondary and a short adaptation; group 5 supervises a small team | 3 | groups | ES-BOE-GL",
"es-extra | Spain, same agreement: night hours paid 25 % more on the base; working year of 1,747 hours in 2026 | 1747 | hours a year | ES-BOE-GL",
"es-cert | Spain, professional certificate VICI0412, level 2: 580 hours, of which melting and automatic forming 160; tempering, bending and laminating 160; double glazing 90; surface treatments 90; practice in a firm 80 | 580 | hours | ES-VICI",
"pt-grid | Portugal, Normax agreement, pay from 1 January 2026: group 4 1,271; 6 1,188.50; 12 935.50; 13 930; 14 927.50; 15 925; 16 922.50; 17 920; meal allowance of 8.75 euros a day; 84 workers | 920--1271 | EUR a month | PT-NORMAX26",
"pt-posts | Portugal, same firm, posts: operator-setter of machines (tube glass) in group 4, machine operator (tube glass) in group 6; general trainee of the first year in group 16, second 15, third 14, fourth 12 | 4--16 | groups | PT-NORMAX25",
"pt-task | Portugal, same agreement: the machine operator feeds the machine with glass tube, in normal work and when the product changes, and cleans it; ampoules, flasks, tubes for tablets; the operator-setter also cleans and prepares the tooling | 1 | list | PT-NORMAX25",
"pt-course | Portugal, same agreement: a holder of a course suited to the post starts as a third-year trainee at least | 3 | trainee year | PT-NORMAX25",
"br-rs | Brazil, state of Rio Grande do Sul, wage floor by law of 20 May 2026, industries of glass, crystal, mirrors, tableware ceramics and porcelain; for workers without a floor set by a federal law or a collective agreement | 2049.76 | BRL a month | BR-RS",
"in-up | India, Uttar Pradesh, minimum wages from 1 April 2026, a month: Gautam Buddha Nagar and Ghaziabad unskilled 13,690, semi-skilled 15,059, skilled 16,868; districts with a municipal corporation 13,006, 14,306, 16,025; other districts 12,356, 13,590, 15,224 | 12356--16868 | INR a month | IN-UP-MW",
"in-place | India, same order: 74 scheduled employments, without a list in the text read, so that the cover of glass making is assumed; the skill class for each number of years is assumed by this book | 74 | employments | IN-UP-MW",
"in-msme | India, Glass Manufacturing Technician, national level 4: 1,200 hours, of which 510 of theory and 330 of practice are taught; entry after class 10 with two years of experience, or other routes; next step glass plant supervisor | 1200 | hours | IN-MSME-GL",
"us-def | United States, forming machine operators: set up, operate or tend machines such as glass-forming machines to shape products such as glassware, brick or soap; adjust speeds, pressures, temperatures; watch lights and gauges; clear jams, remove defective products; record production | 1 | list | US-ONET-EX",
"us-ctx | United States, same occupation, every day: noise 85, contaminants 79, very hot or cold temperatures 63, minor burns or cuts 54 | 85 / 79 / 63 / 54 | % | US-ONET-EX",
"us-stand | United States, same occupation: standing almost all the time 65; pace set by the machine very or extremely important 93; 40 hours a week 74, more 26 | 65 / 93 / 74 | % | US-ONET-EX",
"us-hand | United States, glass blowers, molders, benders and finishers: heat glass until it bends, shape, bend and join it with hand tools, blow tubing; work not automated at all, share of answers 74 | 74 | % | US-ONET-GB",
"uk-roles | United Kingdom, glass manufacturing operator, 2017: three main posts, batch and furnace operator, hot-end machine operator (container glass), flat-glass process operator; bottles, windows, fibre for wind turbines | 3 | posts | UK-ST0206",
"uk-hot | United Kingdom, same standard, hot-end machine operator: runs the individual-section machine, changes moulds, checks containers by hand, takes them to the lehr, lubricates the machine (swabbing), watches several sections at once, changes timings; a gob is a lump of molten glass | 1 | list | UK-ST0206",
"uk-furnace | United Kingdom, same standard, batch and furnace operator: delivers raw materials to the furnace and glass to forming, checks batch and glass levels by hand, makes hot repairs, tunes emissions and efficiency; can run the feed by hand if the automatic system stops | 1 | list | UK-ST0206",
"uk-flat | United Kingdom, same standard, flat-glass operator: runs the float process, hot repairs, checks colour, density and inclusions, handles flat glass | 1 | list | UK-ST0206",
"uk-nature | United Kingdom, same standard: hot conditions, a fast pace, strict safety rules | 1 | statement | UK-ST0206",
"uk-app | United Kingdom, same standard: 30 to 36 months; three to five GCSEs with English, mathematics and a science, typically | 30--36 | months | UK-ST0206",
"uk-wd | United Kingdom, same apprenticeship, level 3: withdrawn | withdrawn | status | UK-ST0206W",
"uk-encirc | United Kingdom, Encirc, Elton (Cheshire), individual-section machine operator, July 2026: 38,000 to 40,500 pounds; four days on, four off, 07:00 to 19:00 and nights, 39 hours a week on average; 18 days off after seven rotations; checks bottle sets for defects, gauges, watches radar systems; asks for industrial experience and an understanding of glass making | 38000--40500 | GBP a year | UK-ENC26",
"uk-enc25 | United Kingdom, same post, March 2025: 35,000 to 38,500 pounds; eight weeks of training on days, then a crew; production experience required; assessment centre | 35000--38500 | GBP a year | UK-ENC25",
"uk-enc-size | United Kingdom, same firm: more than 2,000 employees, about 3 billion bottles and jars a year, sites in Derrylin, Elton and Bristol | 2000 | employees | UK-ENC26",
"uk-hse | United Kingdom, glass: main causes of injury are handling, lifting and carrying, moving, flying or falling objects, moving machinery, slips and trips; main illnesses musculoskeletal disorders and skin disease; a code of practice covers forming machines | 4 | causes | UK-HSE-GL",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8119 Process operatives n.e.c. (glass and ceramics operatives included), full-time employee jobs, gross annual pay: P20 25,242.8; P25 26,069; median 31,710.5; P70 36,042.5 | 31710.5 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the National Living Wage for a full-time year (indpay:uk-floor) to the P20 of process operatives (glasop:uk-ashe) | 24780--25240 | GBP a year | ONS-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the P25 to the median of process operatives (glasop:uk-ashe) | 26070--31710 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median to the P70 of process operatives (glasop:uk-ashe) | 31710--36040 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the pay advertised by one bottle maker in 2026 for an operator with experience (glasop:uk-encirc) | 38000--40500 | GBP a year | UK-ENC26",
"int-noise | World Bank Group guidelines, glass: hearing loss is a typical illness of container-glass works; pressing machines reach 100 decibels or more | 100 | dB(A) | IFC-GL",
"int-heat | Same guidelines: heat exposure in furnace, forming and annealing areas and in repairs; shorter work periods in the heat; dust of raw materials and oil smoke from hot moulds; flying glass can hurt the eyes | 1 | list | IFC-GL",
"int-temp | Same guidelines: the mixture is melted at 1,500 to 1,650 degrees Celsius, then conditioned, formed, and cooled slowly in the annealing lehr | 1500--1650 | degrees Celsius | IFC-GL",
"int-refr | Same guidelines: the lining of a furnace is renewed every 6 to 12 years | 6--12 | years | IFC-GL",
]
