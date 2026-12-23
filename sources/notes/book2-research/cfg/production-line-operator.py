slug="production-line-operator"; prefix="plineop"; title="Production line operator"
intro="""Pay: indicative cells in every country but the Netherlands, Spain, Portugal (agreements) and Saudi Arabia (public scale).
Shared rows used: `indpay`, `indrt`, `minw`, `stappr`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
fr=("673C","Ouvriers non qualifiés de montage, contrôle en mécanique et travail des métaux")
nl=[(2750,2750,"month",12,2026,"A","indpay:nl-mt-b plineop:nl-place","Metal and engineering agreement, March 2026, group B, a step a year to the seventh, placing assumed; 8\\,\\% holiday allowance and 14\\,\\% for shift work on top.","group B assumed"),
    (2854,2874,"month",12,2026,"A","indpay:nl-mt-b plineop:nl-place plineop:nl-mt-b3","","group B, 2--3 years"),
    (2922,2922,"month",12,2026,"A","indpay:nl-mt-b plineop:nl-place","","group B, 5 years"),
    (2975,2975,"month",12,2026,"A","indpay:nl-mt-b plineop:nl-place","","group B, top step")]
es=[(20311.46,20311.46,"year","",2026,"A","indpay:es-qui-1 indpay:es-qui-def plineop:es-place","Yearly minimum of the national chemical-industry agreement, 2026: group 1 at entry, group 2 (watching machines, packing) after, placing assumed; shift and night pay on top.","group 1"),
    (21733.25,21733.25,"year","",2026,"A","indpay:es-qui-1 indpay:es-qui-def plineop:es-place","","group 2"),
    (21733.25,21733.25,"year","",2026,"A","indpay:es-qui-1 indpay:es-qui-def plineop:es-place","","group 2"),
    (23561.31,23561.31,"year","",2026,"A","indpay:es-qui-3 indpay:es-qui-def plineop:es-place","","group 3 assumed")]
_p="indpay:pt-ani-op indpay:pt-ani-def elec:pt-14"
pt=[(960,960,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, specialised operator (production): third, second and first class, with automatic steps, in 14 payments.",""),
    (988,988,"month",14,2026,"A",_p,"",""),(988,988,"month",14,2026,"A",_p,"",""),(1035,1035,"month",14,2026,"A",_p,"","")]
br=[(2096.15,2250.04,"month",13,2026,"S","indpay:br-imb-op indpay:br-pr-3 elec:br-13","From the first pay step of an industrial production worker at the federal company IMBEL to the 2026 regional floor of the state of Paraná for industrial production workers; 13 payments; later points add the company's 3\\,\\% a grade every five years.",""),
    (2096.15,2250.04,"month",13,2026,"S","indpay:br-imb-op indpay:br-pr-3 indpay:br-imb-step elec:br-13","",""),
    (2159.03,2317.54,"month",13,2026,"E","plineop:br-est-5 indpay:br-imb-op indpay:br-pr-3 indpay:br-imb-step","","the entry range raised by one grade of 3\\,\\%"),
    (2223.81,2387.07,"month",13,2026,"E","plineop:br-est-10 indpay:br-imb-op indpay:br-pr-3 indpay:br-imb-step","","the entry range raised by two grades of 3\\,\\%")]
globals()["in"]=[(x,x,"year","",2024,"E",f"indpay:in-est-{p} indpay:in-asi","" if i else "Mean wage per factory worker of the Annual Survey of Industries 2024--25, taken as the pay after five years.","the survey mean moved by 3\\,\\% a year of service") for i,(p,x) in enumerate((("0",196700),("2-3",211800),("5",228000),("10",264400)))]
id=[(x,x,"month",12,2026,"E",f"indpay:id-est-{p} minw:id-ump","" if i else "The Jakarta minimum wage of 2026 at entry; industrial districts set their own.","the Jakarta minimum wage times the seniority steps of the civil service") for i,(p,x) in enumerate((("0",5730000),("2-3",5910000),("5",6100000),("10",6690000)))]
_s="indpay:sa-c indpay:sa-def"
sa=[(4280,4280,"month",12,2026,"S",_s,"Basic pay of a Saudi government wage earner of class C (assistant technician, a group that includes factory workers), one step a year, a scale for Saudi nationals only; other nationals are paid by contract.",""),
    (4690,4895,"month",12,2026,"S",_s,"",""),(5305,5305,"month",12,2026,"S",_s,"",""),(6330,6330,"month",12,2026,"S",_s,"","")]
us=("51-2092","Team Assemblers",33280,37380,44650,51200,64880)
uk=("8149","Assemblers and routine operatives n.e.c.")
S=[
("IP-NL-MT","FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("IP-BR-IMB","IMBEL, pay table of April 2026 (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("IP-ES-QUIG","XXI Convenio general de la industria química, group definitions (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("UK-NCS-PROD","National Careers Service, job profile Production worker (manufacturing)","https://nationalcareers.service.gov.uk/job-profiles/production-worker-manufacturing"),
("UK-ST0420","Skills England, apprenticeship standard ST0420 Lean manufacturing operative, version 1.2","https://skillsengland.education.gov.uk/apprenticeships/st0420-v1-2"),
("FR-RNCP36429","France compétences, RNCP36429, CAP Conducteur d'installations de production","https://www.francecompetences.fr/recherche/rncp/36429/"),
("FR-RNCP36428","France compétences, RNCP36428, Baccalauréat professionnel Pilote de ligne de production","https://www.francecompetences.fr/recherche/rncp/36428/"),
("NL-SBB-PA","SBB, certificate supplement, Procesoperator A (crebo 25337)","https://s-bb.nl/doc/pdf/995193/nl-NL"),
("NL-SBB-PB","SBB, certificate supplement, Procesoperator B (crebo 25338)","https://s-bb.nl/doc/pdf/995201/nl-NL"),
("NL-UWV-IND","UWV, Industrie onder druk door daling vraag en personeelstekort","https://www.uwv.nl/nl/arbeidsmarktinformatie/sector/industrie/industrie-onder-druk-door-daling-vraag-en-personeelstekort"),
("ES-RD1216","Real Decreto 1216/2009 (BOE-A-2009-13787), certificado de profesionalidad FMEE0108 Operaciones auxiliares de fabricación mecánica","https://www.boe.es/boe/dias/2009/08/26/pdfs/BOE-A-2009-13787.pdf"),
("IN-ELEQ4301","Electronics Sector Skills Council of India, qualification pack ELE/Q4301 Assembly Line Operator (Electronics Modules), version 4.0, 7 October 2025","https://www.essc-india.org/images/29_Revised%20Qualifications/Assembly%20Line/ELE_Q4301_v4.0.pdf"),
("US-OOH-ASM","US Bureau of Labor Statistics, Occupational Outlook Handbook, Assemblers and Fabricators","https://www.bls.gov/ooh/production/assemblers-and-fabricators.htm"),
("US-ONET-TA","O*NET OnLine, Team Assemblers 51-2092.00, tasks and work context","https://www.onetonline.org/link/details/51-2092.00"),
("US-ONET-SUP","O*NET OnLine, local wages, 51-1011 First-Line Supervisors of Production and Operating Workers (BLS wage data 2025)","https://www.onetonline.org/link/localwages/51-1011.00"),
("UK-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("ES-EES-OCC","INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv","data/derived/PAY_DATA.md"),
("NL-CBS-86355","CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv","data/derived/PAY_DATA.md"),
]
R=[
"uk-tasks | United Kingdom, production worker: measure, grade and feed raw materials into machinery; operate equipment such as conveyor lines; assemble goods on a line; report equipment faults; monitor production and carry out basic tests and quality checks; store goods and materials with lifting equipment; clean and maintain work areas and machinery | 7 | tasks | UK-NCS-PROD",
"uk-pay | United Kingdom, production worker, average pay shown: starter 22,000, experienced 28,000 | 22000--28000 | GBP a year | UK-NCS-PROD",
"uk-hours | United Kingdom, production worker: typical hours, with evenings, weekends and bank holidays, on shifts | 40--48 | hours a week | UK-NCS-PROD",
"uk-entry | United Kingdom, production worker: an apprenticeship or a direct application; some employers ask for GCSEs at grades 9 to 3, and a practical test at interview is possible; a noisy factory or warehouse, protective clothing | 1 rule | rule | UK-NCS-PROD",
"uk-found | United Kingdom: foundation apprenticeship in engineering and manufacturing, level 2, for ages 16 to 21, no qualification asked | 2 | level | UK-NCS-PROD",
"uk-prog | United Kingdom, production worker: with experience, shift supervisor, line manager or quality control; related work: food factory worker, warehouse worker, packer, forklift driver | 1 rule | rule | UK-NCS-PROD",
"uk-st | England, lean manufacturing operative apprenticeship ST0420, level 2, typical length without the assessment (12 to 18 months in the text of the standard) | 12 | months | UK-ST0420",
"uk-st-roles | England, lean manufacturing operative: one specialist role among production and assembly, inspection and quality assurance, logistics and material handling, processing and finishing | 4 | roles | UK-ST0420",
"uk-st-know | England, lean manufacturing operative: standard operating procedures, check sheets, just in time, five steps of workplace order, seven kinds of waste, problem reports passed to a team leader | 7 | wastes | UK-ST0420",
"uk-st-emp | England, employers that wrote the lean manufacturing operative standard, among them Nissan, Toyota, JCB, Caterpillar, Perkins, Jaguar Land Rover, BMW, Cargill Meats | 8 | firms named | UK-ST0420",
"fr-cap-job | France, CAP Conducteur d'installations de production: one machine or installation, in a crew of operators coordinated by a line pilot; shift handover with instructions, preparation of the post, setting, start after approval, running with restocking, quality checks at the post | 6 | activities | FR-RNCP36429",
"fr-cap-sect | France, CAP Conducteur d'installations de production: all industries whose processes are partly or wholly automated, such as food, pharmacy, cosmetics, paper, electronics, metals, cars, textiles | 1 rule | rule | FR-RNCP36429",
"fr-bac | France, bac pro Pilote de ligne de production, level 4: prepares, runs and regulates an automated or semi-automated line, changes formats, coordinates and trains a crew of operators; open to validation of experience | 4 | level | FR-RNCP36428",
"nl-pa | Netherlands, Procesoperator A, mbo level 2: average length (3,200 study hours), entry with the vmbo diploma of the basic vocational track; prepares, runs and watches the process, measures, checks quality, maintains equipment | 2 | years | NL-SBB-PA",
"nl-pb | Netherlands, Procesoperator B, mbo level 3: average length (4,800 study hours); also regulates and improves the process, watches the planning, guides and instructs colleagues; not a regulated profession | 3 | years | NL-SBB-PB",
"nl-uwv | Netherlands, industry: production worker is the most common occupation among people from industry on unemployment benefit, December 2025 (20,100 people in all) | 10 | % | NL-UWV-IND",
"nl-uwv-short | Netherlands, industry, 2025: employers that name too little demand as the first problem 30, those that name a lack of staff 26; vacancies are above all for mechanics, operators and engineers | 30 / 26 | % | NL-UWV-IND",
"nl-place | Netherlands, metal and engineering agreement: placing of a line operator in group B from entry to ten years, assumed by this book (group A is the lowest, group C the next) | B | group | IP-NL-MT",
"nl-mt-b3 | Netherlands, metal and engineering agreement (see indpay:nl-mt-b), group B, 3 years in the post, March 2026 | 2874 | EUR a month | IP-NL-MT",
"nl-cbs | Netherlands, 2025, machine operators and assembly workers (BRC 077), hourly pay: P25 18.2, median 21.9, P75 28.1; helpers in industry and construction (BRC 078) median 17.2 | 21.9 | EUR an hour | NL-CBS-86355",
"es-cert | Spain, certificate FMEE0108, level 1: basic manufacturing 220 hours, assembly 180 hours, with a 40-hour work placement, workshops sized for groups of 15 or 25; it leads to labourers of manufacturing, helpers in automated processes and assemblers on car lines | 440 | hours | ES-RD1216",
"es-place | Spain, chemical-industry agreement: placing of a line operator in group 1 at entry, group 2 from two years, group 3 at ten years, assumed by this book from the group definitions (indpay:es-qui-def) | 1--3 | group | IP-ES-QUIG",
"es-ees | Spain, 2022, factory assemblers (CNO-11 subgroup 82), gross annual pay: P10 16,957, median 26,219, P90 40,320; manufacturing labourers (97): median 19,759 | 26219 | EUR a year | ES-EES-OCC",
"in-qp | India, Assembly Line Operator (Electronics Modules), national level 3, 13 credits, minimum age 16: entry after class 10, or class 8 with three years of experience; long hours sitting or standing at the line | 3 | level | IN-ELEQ4301",
"br-est-5 | Estimate, Brazil, 5 years: the entry range (indpay:br-imb-op, indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step): 2,096.15 x 1.03; 2,250.04 x 1.03 | 2159.03--2317.54 | BRL a month | IP-BR-IMB",
"br-est-10 | Estimate, Brazil, 10 years: the entry range (indpay:br-imb-op, indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step): 2,096.15 x 1.0609; 2,250.04 x 1.0609 | 2223.81--2387.07 | BRL a month | IP-BR-IMB",
"us-ooh | United States, assemblers and fabricators, jobs in 2025 (transportation equipment 25 %, machinery 10 %, temporary help 9 %, fabricated metal 9 %, computers and electronics 8 %); median pay 45,450 a year, May 2025 | 1799500 | jobs | US-OOH-ASM",
"us-ooh-train | United States, assemblers and fabricators: a high-school diploma, then several months of on-the-job training; more is asked in electronics, aircraft and vehicles | several months | training | US-OOH-ASM",
"us-ooh-look | United States, assemblers and fabricators, projected change in jobs 2025--2035 (all occupations 3); 177,500 openings a year, mostly replacements; robots take more tasks, batteries and semiconductors add some | 1 | % | US-OOH-ASM",
"us-ooh-ind | United States, assemblers and fabricators, median pay by industry, May 2025: transportation equipment 50,790; machinery 47,350; computers and electronics 45,540; fabricated metal 45,500; temporary help services 36,860 | 36860--50790 | USD a year | US-OOH-ASM",
"us-ooh-qual | United States, assemblers and fabricators: colour vision, dexterity, mechanical skills, stamina, strength; experienced workers may become supervisors or production managers | 1 rule | rule | US-OOH-ASM",
"us-ta-jobs | United States, team assemblers, jobs in 2025 (miscellaneous assemblers and fabricators, the group that counts them) | 1403500 | jobs | US-ONET-TA",
"us-ta-tasks | United States, team assemblers: quality checks on products and parts; reading of work orders; rotation through all the tasks of a process; training of new colleagues; cleaning; maintenance; production reports; packing for shipment | 8 | tasks | US-ONET-TA",
"us-ta-ppe | United States, team assemblers who wear common protective equipment every day | 91 | % | US-ONET-TA",
"us-ta-hands | United States, team assemblers who use their hands to handle objects or tools almost all the time | 85 | % | US-ONET-TA",
"us-ta-team | United States, team assemblers for whom work in a group or team is extremely important | 69 | % | US-ONET-TA",
"us-ta-exact | United States, team assemblers for whom being exact is extremely important | 77 | % | US-ONET-TA",
"us-ta-press | United States, team assemblers under time pressure every day | 68 | % | US-ONET-TA",
"us-ta-rep | United States, team assemblers making repetitive motions almost all the time 48, more than half the time 17 | 48 / 17 | % | US-ONET-TA",
"us-ta-stand | United States, team assemblers standing almost all the time 41, less than half the time 30 | 41 / 30 | % | US-ONET-TA",
"us-ta-noise | United States, team assemblers exposed to distracting or uncomfortable noise every day | 52 | % | US-ONET-TA",
"us-ta-pace | United States, team assemblers for whom keeping pace with the equipment is extremely important 33, not important at all 39 | 33 / 39 | % | US-ONET-TA",
"us-ta-auto | United States, team assemblers whose job is not at all automated 47, moderately automated 22 | 47 / 22 | % | US-ONET-TA",
"us-ta-week | United States, team assemblers who work more than 40 hours a week 45, 40 hours 55 | 45 / 55 | % | US-ONET-TA",
"us-ta-reg | United States, team assemblers with a regular schedule | 86 | % | US-ONET-TA",
"us-ta-cuts | United States, team assemblers exposed to minor burns, cuts, bites or stings every day 32; to hazardous equipment every day 33 | 32 / 33 | % | US-ONET-TA",
"us-sup | United States, first-line supervisors of production workers, wages, May 2025: median (P10 47,130; P25 58,630) | 74450 | USD a year | US-ONET-SUP",
"uk-sup | United Kingdom, 2025, production, factory and assembly supervisors (SOC 8160), all jobs, median pay | 34998 | GBP a year | UK-ASHE-T14",
"es-sup | Spain, 2022, supervisors in mining, manufacturing and construction (CNO-11 subgroup 32), median pay | 34852.62 | EUR a year | ES-EES-OCC",
"fr-sup | France, 2023, supervisors in food, chemical and plastics production (PCS-ESE 484A), median band of gross annual pay | 40000--49999 | EUR a year | INSEE-BTS2023",
"nl-sup | Netherlands, 2025, production leaders in industry and construction (BRC 0722), median hourly pay | 31.4 | EUR an hour | NL-CBS-86355",
]
S+=[
('FR-CIDJ-CAP', 'CIDJ, Après la 3ème, pourquoi pas un CAP ?', 'https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap'),
('FR-CIDJ-PLP', 'CIDJ, Bac professionnel PLP, pilote de ligne de production (9 September 2024)', 'https://www.cidj.com/s-orienter/diplomes/bac-professionnel-plp-pilote-de-ligne-de-production'),
('FR-AMPERE', 'Lycée Ampère (Vendôme), bac pro Pilote de ligne de production', 'https://www.lycee-ampere41.com/formation/bac-pro-pilote-de-ligne-de-production'),
('FR-RENAU', 'Lycée Renaudeau (Cholet), Pilote de ligne de production', 'https://lycee-renaudeau.fr/formations/pilote-de-ligne-de-production-plp/'),
]
R+=[
"fr-cap | France, a CAP is prepared in two years after lower secondary, in a vocational lycée or as an apprentice; time in firms on the school route 12 to 14 weeks (for the CAP Conducteur d'installations de production, level 3, see plineop:fr-cap-job) | 2 | years | FR-CIDJ-CAP",
'fr-bac-len | France, bac pro Pilote de ligne de production, length after lower secondary; about half of the 33.5 to 34.5 hours a week are vocational; 22 weeks in firms (6, 8 and 8) | 3 | years | FR-CIDJ-PLP',
'fr-ampere | France, lycée Ampère, same diploma: 20 weeks in firms over three years; school route through Affelnet after lower secondary, apprentices from 15 to 29 with a signed contract | 20 | weeks | FR-AMPERE',
'fr-renau | France, lycée Renaudeau, same diploma: 3 years, 20 weeks in firms, 29.5 hours of teaching a week; entry after lower secondary, after a CAP or after a first general year, on the school file | 20 | weeks | FR-RENAU',
]
R+=["fr-plp-week | France, bac pro Pilote de ligne de production: 33.5 to 34.5 hours of lessons a week, about half of them general subjects; 22 weeks in firms (6, 8 and 8); open also after a CAP; next a BTS, then team leading or training others | 22 | weeks | FR-CIDJ-PLP"]
