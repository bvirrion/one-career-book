import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="cnc-machinist"; prefix="cncmac"; title="CNC machinist"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of
occupation 51-4041 (United States); two British universities. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('623G','skilled operators cutting metal on other machines','Fraiseur; Tourneur sur métaux; Opérateur sur machine à commande numérique')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("e",(3002,3111,3154,3263,3411),"cncmac:nl-place","group E")
es=es_met([(7,7),(5,5),(5,5),(5,4)],"cncmac:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(7,5)],"cncmac:pt-place")
br=br_nuc(("A","EF","G","HI"),"cncmac:br-place")
globals()["in"]=in_psu()
id=id_min()
sa=sa_w("b","craftsmen")
us=("51-4041","machinists",39200,47570,58750,67700,80010)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(25000,25000,"year","",2026,"E","cncmac:uk-est-0 cncmac:uk-ncs","The last two points are grades of two universities, November and January 2026.","the careers service's figure for a starter"),
(30080,30080,"year","",2025,"E","cncmac:uk-est-2-3 cncmac:uk-ashe","","the first quartile of the trade"),
(33951,33951,"year","",2026,"S","cncmac:uk-card cncmac:uk-uni","","first step of a university's grade 5"),(36636,37694,"year","",2026,"S","cncmac:uk-card cncmac:uk-glas cncmac:uk-uni","","top steps of two university grades")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP")+[
("ONET-W-OP","O*NET OnLine, local wages 51-9161, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-9161.00"),
("FR-RNCP410","France compétences, RNCP41015, bac pro Technicien en réalisation de produits mécaniques","https://www.francecompetences.fr/recherche/rncp/41015/"),
("FR-CIDJ-CN","CIDJ, Opérateur régleur sur machine à commande numérique, February 2025","https://www.cidj.com/s-orienter/metiers/operateur-regleur-operatrice-regleuse-sur-machine-a-commande-numerique"),
("NL-SBB-APV","SBB, certificate supplement, Allround precisieverspaner","https://www.s-bb.nl/media/bvunynd4/allround-precisieverspaner-25624-nl.pdf"),
("ES-RD1398","Real Decreto 1398/2007, título de Técnico en Mecanizado","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2007-20203"),
("IN-DGT-CNC","Directorate General of Training, CNC Machining Technician, Craftsmen Training Scheme, March 2023","https://dgt.gov.in/sites/default/files/2025-01/CNC%20Machining%20Technician.pdf"),
("US-OPM-3414","Office of Personnel Management, job grading standard for Machining, 3414","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3400/fws3414.pdf"),
("US-ONET-MA","O*NET OnLine, Machinists 51-4041.00","https://www.onetonline.org/link/details/51-4041.00"),
("UK-SE-1305","Skills England, ST1305, Machining technician, level 3, occupational standard","https://skillsengland.education.gov.uk/media/6080/st1305-machining-technician-l3-standard-c41.pdf"),
("US-OPM-3416","Office of Personnel Management, job grading standard for Toolmaking, 3416","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3400/fws3416.pdf"),
("UK-NCS-CNC","National Careers Service, job profile CNC machinist","https://nationalcareers.service.gov.uk/job-profiles/cnc-machinist"),
("UK-CARD","Cardiff University, Specialist Mechanical Technician, on jobs.ac.uk, closing 1 November 2026","https://www.jobs.ac.uk/job/DTH692/specialist-mechanical-technician"),
("UK-GLAS","University of Glasgow, Mechanical Technician / Miller / Turner, internal vacancy","https://www.jobs.gla.ac.uk/job/mechanical-technician-slash-miller-slash-turner"),
("UK-HSE-MWF","Health and Safety Executive, About metalworking fluids","https://www.hse.gov.uk/metalworking/about.htm"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"us-oes-op | United States, wages of operators of computer-controlled tools (SOC 51-9161), May 2025: P10 38,140, P25 44,930, median 50,690, P75 61,760, P90 73,890 | 50690 | USD a year | ONET-W-OP",
"fr-place | France, national metalworking agreement: a machinist placed in classes 4 to 5 at entry, 5 to 6 after two years, 6 to 7 after five and 7 to 8 after ten, assumed by this book | 4--8 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a machinist placed in group E, two above the machine operator, assumed by this book | E | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years (first and second class), groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: operator of computer-controlled machine tools in grade 9 at entry, 8 after two years, 7 after five; after ten up to grade 5, technician of machining and programming; the years are assumed by this book | 9--5 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: turning, milling and boring machines are run under guidance in category F, under supervision in G, on one's own in H; the first years are spent in support work or on simpler machines | F / G / H | categories | IP-BR-NUCP",
"fr-bac | France, bac pro Technicien en réalisation de produits mécaniques, options production or tooling: studies the drawings with digital help, prepares, sets the posts, makes the parts, checks them against the specification, touches up, assembles, keeps the machines in order | 2 | options | FR-RNCP410",
"fr-cidj | France, setter-operator of computer-controlled machines: programs and runs lathes, milling, drilling and grinding machines to make series of metal parts; mounts and sets up from the production file, watches, corrects, checks, first-level upkeep; must read technical drawings | 1 | list | FR-CIDJ-CN",
"fr-cidj-where | France, same sheet: workshops of car, aircraft, ship and machine makers and of toolmakers, above all small subcontractors of the large groups; standing work, glasses and gloves; the trade is recruiting | 1 | statement | FR-CIDJ-CN",
"fr-cidj-study | France, same sheet: upper-secondary level (bac pro) and above; two- and three-year courses after it open posts of responsibility | 3 | levels | FR-CIDJ-CN",
"nl-apv | Netherlands, Allround precisieverspaner, mbo level 3: prepares, sets up the machine, machines, measures the work; writes and tests computer programs for the machine; keeps records; workshop or cleanroom, for transport, medical, optical, electrical, aircraft, car, ship and high-tech makers and toolrooms | 3 | level | NL-SBB-APV",
"nl-apv-y | Netherlands, same qualification: average length 3 years, 4,800 hours of study | 3 | years | NL-SBB-APV",
"es-tm | Spain, Técnico en Mecanizado: 2,000 hours; machines by removing chips, forming and special methods; prepares, programs and runs the machine tools; posts named include fitter-operator of machine tools, turner, miller and borer, toolmaker | 2000 | hours | ES-RD1398",
"es-short | Spain, same decree: batches of machined parts will become smaller and more varied, so that automatic systems must be more flexible | 1 | statement | ES-RD1398",
"in-cncmt | India, ITI trade CNC Machining Technician: two years, 2,400 hours and 300 in a firm or project; entry after class 10; 24 trainees a unit; turning and milling by hand first, then programs for turning centres and machining centres | 2400 | hours | IN-DGT-CNC",
"in-roles | India, same document: the operator turns parts and watches the machine; the setter-operator prepares it, loads the program, makes trial runs and corrects faults; the programmer writes, edits and proves the program | 3 | roles | IN-DGT-CNC",
"us-fws | United States, federal standard for machining: grade 8 operator runs production on one kind of machine set up by others; grade 9 sets up alone; grade 10 machinist is the full level, plans the work, sets up and runs most machines, shapes the cutting tools; grade 11 makes one-of-a-kind parts and programs on the shop floor | 8--11 | grades | US-OPM-3414",
"us-prog | United States, same standard: most parts need simple programs, entered at the machine by the machinist; shapes that move three or more axes at once need a computer-aided design system and more mathematics | 2 | levels | US-OPM-3414",
"us-mat | United States, same standard: stainless steel, aluminium, titanium, magnesium, rubber, plastics and nylon | 7 | materials | US-OPM-3414",
"us-risk | United States, same standard: noisy and dirty places; flying chips and abrasive dust; skin irritation from coolants; danger to fingers and hands from cutters, wheels and turning parts; loads often up to 40 pounds (18 kg) | 18 | kg | US-OPM-3414",
"us-tasks | United States, machinists: calculate dimensions and tolerances, machine to specification, measure finished units with precision instruments, set up machines, program, study drawings and sample parts, watch feed and speed | 1 | list | US-ONET-MA",
"us-ctx | United States, machinists: being exact extremely important 61, very important 39; standing almost all the time 62; near dangerous equipment every day 62; noise every day 56; time pressure every day 57 | 61 / 62 / 62 / 56 / 57 | % | US-ONET-MA",
"us-week | United States, machinists: more than 40 hours a week 44, 40 hours 56 | 44 / 56 | % | US-ONET-MA",
"uk-ncs | United Kingdom, careers service, CNC machinist: 25,000 for a starter, 42,000 for an experienced worker; 40 to 44 hours a week, evenings, weekends, shifts | 25000--42000 | GBP a year | UK-NCS-CNC",
"uk-task | United Kingdom, same profile: programs from drawings, works out the best order of the operations, sets cutting speeds and tolerances, watches and adjusts, solves problems, checks the parts, routine upkeep, works with engineers | 8 | tasks | UK-NCS-CNC",
"uk-route | United Kingdom, same profile: a college course, an apprenticeship from foundation to level 3 (Machining Technician), or a direct application with experience of the machines; five GCSEs for level 3 | 3 | routes | UK-NCS-CNC",
"uk-app | United Kingdom, Machining technician apprenticeship, level 3: 42 months; conventional and computer-controlled machine tools, from drawing to finished part | 42 | months | UK-SE-1305",
"us-tool | United States, federal standard for toolmaking: grades 11 and 13, so from one grade above the full-level machinist | 11 / 13 | grades | US-OPM-3416",
"uk-card | United Kingdom, Cardiff University, specialist mechanical technician, grade 5: 33,951 to 36,636; appointments are usually made at the bottom of the scale | 33951--36636 | GBP a year | UK-CARD",
"uk-glas | United Kingdom, University of Glasgow, mechanical technician, miller and turner, grade 6: 33,951 to 37,694; 35 hours a week; long experience or an apprenticeship; programs and runs computer-controlled mills and lathes; takes the lead on parts for research projects | 33951--37694 | GBP a year | UK-GLAS",
"uk-uni | United Kingdom, the two university posts: the grade is taken at the first step after five years and at the top after ten, assumed by this book | 5 / 10 | years | UK-CARD",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5221 Metal machining setters and setter-operators, full-time employee jobs, gross annual pay: P10 25,679.4; P25 30,075.4; median 35,755.3; P75 42,855.3; about 45,000 jobs | 35755.3 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the careers service's figure for a starter (cncmac:uk-ncs), above the legal minimum | 25000 | GBP a year | UK-NCS-CNC",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of full-time pay (cncmac:uk-ashe) | 30080 | GBP a year | ONS-ASHE-T14",
"uk-mwf | United Kingdom, metalworking fluids: skin contact can cause irritation and dermatitis; breathing the mist can cause asthma, bronchitis and other lung diseases; mist is to be controlled and the health of exposed workers followed | 2 | paths | UK-HSE-MWF",
]
