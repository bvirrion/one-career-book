import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="toolmaker"; prefix="toolm"; title="Toolmaker"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of
occupation 51-4111 (United States); careers service and ASHE for Britain. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`, `cncmac`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('628A','skilled mechanics who maintain industrial equipment','Outilleur; Affûteur outilleur')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("f",(3146,3280,3348,3480,3651),"toolm:nl-place","group F")
es=es_met([(7,7),(5,5),(5,4),(4,3)],"toolm:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(7,5)],"toolm:pt-place")
br=br_nuc(("A","EF","G","HI"),"toolm:br-place")
globals()["in"]=in_psu("toolm:in-place")
id=id_min()
sa=sa_w("b","craftsmen")
us=("51-4111","tool and die makers",44680,51490,64050,78770,92680)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(26000,26000,"year","",2026,"E","toolm:uk-est-0 toolm:uk-ncs","No open post with a published scale was found.","the careers service's figure for a starter"),
(34880,34880,"year","",2025,"E","toolm:uk-est-2-3 toolm:uk-ashe","","the 30th percentile of the trade"),
(39850,39850,"year","",2025,"E","toolm:uk-est-5 toolm:uk-ashe","","the median of the trade"),
(45000,45000,"year","",2026,"E","toolm:uk-est-10 toolm:uk-ncs","","the careers service's figure for an experienced worker")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP","IP-IN-BHEL")+[
("FR-CIDJ-OUT","CIDJ, Mécanicien outilleur / Mécanicienne outilleuse","https://www.cidj.com/s-orienter/metiers/mecanicien-outilleur-mecanicienne-outilleuse"),
("FR-RNCP414","France compétences, RNCP41458, CQP Outilleur de forme, moules et matrices","https://www.francecompetences.fr/recherche/rncp/41458/"),
("NL-SBB-APV","SBB, certificate supplement, Allround precisieverspaner","https://www.s-bb.nl/media/bvunynd4/allround-precisieverspaner-25624-nl.pdf"),
("ES-RD618","Real Decreto 618/2013, professional certificates FMEM0311 and FMEM0411","https://www.boe.es/buscar/doc.php?id=BOE-A-2013-9535"),
("IN-DGT-TDM","Directorate General of Training, Tool and Die Maker (Dies and Moulds), Craftsmen Training Scheme","https://dgt.gov.in/sites/default/files/2023-12/TDM%20(D_M)_CTS2.0_NSQF-4.pdf"),
("US-OPM-3416","Office of Personnel Management, job grading standard for Toolmaking, 3416","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3400/fws3416.pdf"),
("US-ONET-TDM","O*NET OnLine, Tool and Die Makers 51-4111.00","https://www.onetonline.org/link/details/51-4111.00"),
("UK-NCS-TOOL","National Careers Service, job profile Toolmaker","https://nationalcareers.service.gov.uk/job-profiles/toolmaker"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"fr-place | France, national metalworking agreement: a toolmaker placed one class above a machinist: 5 to 6 at entry, 6 to 7 after two years, 7 to 8 after five, 8 to 9 after ten, assumed by this book | 5--9 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a toolmaker placed in group F, one above the machinist, assumed by this book | F | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry, 5 from two years, 5 to 4 after five, 4 to 3 after ten, assumed by this book | 7--3 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: maker of tools, moulds and dies in grade 9 at entry, 8 after two years, 7 after five; after ten up to grade 5, technician of machining; the years are assumed by this book | 9--5 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: toolroom work is in the categories from E, under guidance and then under supervision; the first years are spent in support work | A--I | categories | IP-BR-NUCP",
"in-place | India: the two public companies hire machinists, turners and fitters; no toolmaker's post with a scale was found, and this book uses the same pay | 1 | assumption | IP-IN-BHEL",
"fr-cidj | France, toolmaker: machines the elements of the tool on a milling machine or other machine tools, fits them to each other very exactly by finishing touches, assembles them, tries the tool on the machines and checks the parts it makes; often shared between several workers, sometimes one does all | 4 | stages | FR-CIDJ-OUT",
"fr-cidj-skill | France, same sheet: must read the customer's data (cars, household appliances, building) and see the part in space from sections and views; skill in drawing and with the hands; most workshops have computer-controlled machines | 1 | list | FR-CIDJ-OUT",
"fr-cidj-study | France, same sheet: CAP outillages en outils à découper et emboutir, CQP outilleur-mouliste; bac pro Technicien en réalisation de produits mécaniques, option tooling; BTS after it | 3 | levels | FR-CIDJ-OUT",
"fr-cidj-pay | France, same sheet: gross monthly pay of a beginner | 2000 | EUR a month | FR-CIDJ-OUT",
"fr-cidj-up | France, same sheet: a worker may start with simple parts and qualify step by step; more than nine owners in ten are former workers | 90 | % (more than) | FR-CIDJ-OUT",
"fr-cidj-visit | France, same sheet: works in a workshop, and may travel to customers and industrial sites to maintain or repair tools | 1 | statement | FR-CIDJ-OUT",
"fr-cqp | France, CQP Outilleur de forme, moules et matrices, level 4: finishes and mounts moulds and dies for moulded, pressed, cut or bent parts, tests them, and repairs them as planned upkeep or after a fault; entry after a test, with a certificate one level below or work experience | 4 | level | FR-RNCP414",
"nl-apv | Netherlands, Allround precisieverspaner, mbo level 3, average length 3 years; toolrooms are among the places of work, and the holder may go on to instrument maker for research | 3 | years | NL-SBB-APV",
"es-cert | Spain, professional certificates of level 3 for making moulds for plastic and light-alloy parts (FMEM0411) and dies for sheet metal (FMEM0311), each | 630 | hours | ES-RD618",
"es-cert-jobs | Spain, same decree, jobs of the mould certificate: designer and computer-aided drawer of moulds, fitter and assembler of moulds, team leader of mould assemblers, programmer of mould production | 5 | jobs | ES-RD618",
"in-tdm | India, ITI trade Tool and Die Maker (Dies and Moulds): two years, 2,400 hours and 300 in a firm or project; entry after class 10 with science and mathematics; 24 trainees a unit | 2400 | hours | IN-DGT-TDM",
"in-tdm-content | India, same trade: first year filing, drilling, turning, milling and grinding, and drawing moulds on a computer; second year spark erosion and wire erosion to 0.02 mm, computer-controlled machines, building injection and compression moulds, repair of machines | 0.02 | mm | IN-DGT-TDM",
"us-fws | United States, federal standard for toolmaking: grade 11 makes standard cutting tools, jigs, fixtures, simple dies and gauges from detailed drawings, with advice from more experienced workers; grade 13 is the full level, plans alone, makes complex dies and moulds, works from a drawing, a sketch or a model | 11 / 13 | grades | US-OPM-3416",
"us-13 | United States, same standard, grade 13: visits the place where the tool will be used, plans the order of work, computes dimensions and tolerances, arranges heat treatment and plating, assembles the tool, checks that it works and changes it | 1 | list | US-OPM-3416",
"us-gauge | United States, same standard: jigs and fixtures hold a part or guide a cutter; punches and dies cut and shape sheet metal in a press; gauges check a size; moulds shape plastics and rubber | 4 | families | US-OPM-3416",
"us-mat | United States, same standard: must know the properties of metals, alloys, plastics and rubber, and how hardening changes the size and the working of a metal | 1 | statement | US-OPM-3416",
"us-risk | United States, same standard: flying chips, abrasive particles and hot metal; skin irritation from coolants and lubricants; danger to fingers and hands from cutters, wheels and turning parts; dirt and noise; standing, stooping, bending, lifting up to 18 kg | 18 | kg | US-OPM-3416",
"us-tasks | United States, tool and die makers: check dimensions and clearances with callipers, gauge blocks, micrometers; set up and run machine tools; study drawings and models to plan the work; fit and assemble; inspect finished dies for smoothness and defects; select metals by hardness and heat tolerance | 1 | list | US-ONET-TDM",
"us-ctx | United States, tool and die makers: being exact extremely important 80, very important 20; protective equipment every day 100; near dangerous equipment every day 69; standing more than half the time 58, almost all the time 29; consequence of an error very or extremely serious 44 and 26 | 80 / 100 / 69 / 87 / 70 | % | US-ONET-TDM",
"us-noise | United States, tool and die makers: disturbing noise every day 54; time pressure every day 40, every week 48; regular schedule 98 | 54 / 40 / 98 | % | US-ONET-TDM",
"uk-ncs | United Kingdom, careers service, toolmaker: 26,000 for a starter, 45,000 for an experienced worker; 40 to 46 hours a week, between 8 and 18, on shifts | 26000--45000 | GBP a year | UK-NCS-TOOL",
"uk-task | United Kingdom, same profile: design and manufacturing software in two and three dimensions, marking out, programming, lathes, presses, cutting machines and injection moulds, measuring, basic upkeep | 7 | tasks | UK-NCS-TOOL",
"uk-route | United Kingdom, same profile: a college course, an apprenticeship from foundation to level 3, or work as an engineering operative with further training on the job; five GCSEs for level 3 | 3 | routes | UK-NCS-TOOL",
"uk-next | United Kingdom, same profile: shift supervisor; with training engineering technician, machine maintenance engineer, quality control | 4 | next steps | UK-NCS-TOOL",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5222 Tool makers, tool fitters and markers-out, full-time employee jobs, gross annual pay: P30 34,884.4; median 39,846.8; P60 43,624.5; about 7,000 jobs | 39846.8 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the careers service's figure for a starter (toolm:uk-ncs) | 26000 | GBP a year | UK-NCS-TOOL",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 30th percentile of full-time pay, the lowest published (toolm:uk-ashe) | 34880 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of full-time pay (toolm:uk-ashe) | 39850 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the careers service's figure for an experienced worker (toolm:uk-ncs) | 45000 | GBP a year | UK-NCS-TOOL",
]
