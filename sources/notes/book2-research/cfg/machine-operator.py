import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="machine-operator"; prefix="machop"; title="Machine operator"
intro="""Pay: indicative cells in France, India, Indonesia, the US, the UK and the later points of Brazil.
Shared rows used: `indpay`, `indrt`, `minw`, `stappr`, `elec`, `gaseng` (Madrid metal agreement), `plineop` (process operators, supervisors)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("623G","Opérateurs qualifiés d'usinage des métaux sur autres machines (sauf moulistes)")
nl=nl_mt("c",(2857,2899,2923,2969,3025),"machop:nl-place","group C assumed")
_e="indpay:es-met-g4 gaseng:es-met-map machop:es-place"
es=[(20687.47,20687.47,"year","",2026,"A",_e,"Yearly minimum of the Madrid metal agreement, 2026: group 7 (third-class craftsman) at entry, group 5 (first- and second-class craftsman) after, placing assumed; seniority and shift pay on top.","group 7")]+[(22263.68,22263.68,"year","",2026,"A",_e,"","group 5")]*3
_p="indpay:pt-ani-pq elec:pt-14"
pt=[(960,960,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, qualified trades (milling and grinding operators among them): trainee, pre-skilled worker, skilled worker, in 14 payments.",""),
    (988,988,"month",14,2026,"A",_p,"",""),(1108,1108,"month",14,2026,"A",_p,"",""),(1108,1108,"month",14,2026,"A",_p,"","")]
br=br_range("machop",2096.15,2417.63,"indpay:br-imb-op","indpay:br-imb-ferr","First pay steps of an industrial production worker and of a toolroom worker at the federal company IMBEL, April 2026; 13 payments; later points add the company's 3\\,\\% a grade every five years.",R)
globals()["in"]=[(a,b,"year","",2026,"E",f"machop:in-est-{p} indpay:in-est-{p} indpay:in-beml indpay:in-ida","" if i else "From the mean wage per factory worker (2024--25) to the pay of a certified operator at the public company BEML, dearness allowance added.","low: the survey mean; high: BEML's basic pay with its allowance; 3\\,\\% a year") for i,(p,a,b) in enumerate(((("0",196700,322700)),("2-3",211800,347400),("5",228000,374000),("10",264400,433600)))]
for p,k,v in (("0","0",322700),("2-3","2.5",347400),("5","5",374000),("10","10",433600)):
    R.append(f"in-est-{p} | Estimate, India, machine operator with a trade certificate, {p.replace('-','--')} years, upper end: BEML basic pay 16,900 (indpay:in-beml) x 1.591 (dearness allowance, indpay:in-ida) x 12 x 1.03^{k}, house rent not counted; the lower end is indpay:in-est-{p} | {v} | INR a year | IP-IN-BEML")
id=id_min(); sa=sa_w("c","assistant technician, a group that includes factory workers")
us=("51-4081","Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic",35780,39420,47180,57800,74450)
uk=("8120","Metal working machine operatives")
S=SS("IP-NL-MT","IP-BR-IMB","IP-IN-BEML","IP-ES-MET","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-OOH-MM","US Bureau of Labor Statistics, Occupational Outlook Handbook, Metal and Plastic Machine Workers","https://www.bls.gov/ooh/production/metal-and-plastic-machine-workers.htm"),
("US-ONET-MM","O*NET OnLine, Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic 51-4081.00, tasks, work context and wages","https://www.onetonline.org/link/details/51-4081.00"),
("US-ONET-W","O*NET OnLine, local wages, 49-9041 Industrial Machinery Mechanics and 51-4041 Machinists (BLS wage data 2025)","https://www.onetonline.org/link/localwages/49-9041.00"),
("UK-ST0537","Skills England, apprenticeship standard ST0537 Engineering operative","https://skillsengland.education.gov.uk/apprenticeships/st0537"),
("UK-NCS-EO","National Careers Service, job profile Engineering operative","https://nationalcareers.service.gov.uk/job-profiles/engineering-operative"),
("NL-SBB-MB","SBB, certificate supplement, Mechanisch operator B (crebo 25336)","https://s-bb.nl/doc/pdf/995209/nl-NL"),
("NL-SBB-OC","SBB, qualification file Industriële processen, Operator C","https://kwalificatie-mijn.s-bb.nl/Details/DownloadDocument/1100740"),
("FR-AFPA-CIMA","Afpa, Conducteur d'installation et de machines automatisées, training course and results 2025","https://www.afpa.fr/formation-qualifiante/conducteur-d-installation-et-de-machines-automatisees"),
("FR-INRS-M1","INRS, Machines, ce qu'il faut retenir","https://www.inrs.fr/risques/machines/ce-qu-il-faut-retenir.html"),
("FR-INRS-M2","INRS, press release of 4 March 2025, campaign on machines","https://www.inrs.fr/header/presse/cp-risques-lies-machines.html"),
("ES-RD1398","Real Decreto 1398/2007, título de Técnico en Mecanizado","https://www.boe.es/buscar/doc.php?id=BOE-A-2007-20203"),
("ES-EDUCAWEB","Educaweb, notas de corte, Técnico en Mecanizado, Andalucía, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/fabricacion-mecanica/tecnico-mecanizado/andalucia/"),
("IN-CTS-MACH","Directorate General of Training, competency-based curriculum Machinist, CTS, revised July 2022","https://dgt.gov.in/sites/default/files/2023-12/Machinist_CTS%202.0_NSQF-4.pdf"),
("IN-GOA-FAR","Directorate of Skill Development, Goa, Farmagudi ITI, trade-wise intake","https://dsde.goa.gov.in/farmagudi-iti-summary/"),
]
R+=[
"us-ooh-jobs | United States, metal and plastic machine workers, jobs in 2025; fabricated metal products 25 %, plastics and rubber 15 %, transportation equipment 14 %, primary metal 12 %, machinery 10 % | 963000 | jobs | US-OOH-MM",
"us-ooh-look | United States, metal and plastic machine workers, projected change in jobs 2025--2035, to 900,000, because of numerically controlled tools and robots; about 78,100 openings a year, all replacements | -7 | % | US-OOH-MM",
"us-ooh-train | United States, metal and plastic machine workers: a high-school diploma; basic operators learn in a few months, operators of numerically controlled tools in up to a year; no certificate required | few months--1 year | training | US-OOH-MM",
"us-ooh-duty | United States: setters prepare the machine, make test runs and the first pieces, inspect them, then hand over; operators load, watch, adjust speeds, check parts, change worn tools, fix small faults and call a mechanic for the rest; many do both | 2 | roles | US-OOH-MM",
"us-ooh-pay | United States, median pay by machine, May 2025: milling 52,800; computer-controlled tool operators 50,690; lathe 50,620; drilling 49,080; forging 49,030; extruding 47,720; grinding 46,550; cutting and press 46,330; molding and casting 44,350; plating 43,960 | 43960--52800 | USD a year | US-OOH-MM",
"us-ooh-adv | United States: operators commonly move into setup or machinery maintenance; setters may become industrial machinery mechanics, machinists or tool and die makers; some become supervisors | 1 rule | rule | US-OOH-MM",
"us-prog | United States, median pay of programmers of computer-controlled tools, May 2025 | 68120 | USD a year | US-OOH-MM",
"us-ppe | United States, multiple machine tool setters and operators who wear common protective equipment every day | 98 | % | US-ONET-MM",
"us-stand | United States, same workers standing almost all the time 63, more than half the time 23 | 63 / 23 | % | US-ONET-MM",
"us-exact | United States, same workers for whom being exact is extremely important 73, very important 23 | 73 / 23 | % | US-ONET-MM",
"us-week | United States, same workers with more than 40 hours a week 61, 40 hours 39 | 61 / 39 | % | US-ONET-MM",
"us-pace | United States, same workers for whom the pace of the equipment is extremely important 39, very important 29 | 39 / 29 | % | US-ONET-MM",
"us-auto | United States, same workers whose job is highly automated 42, moderately automated 31 | 42 / 31 | % | US-ONET-MM",
"us-noise | United States, same workers exposed to distracting or uncomfortable noise every day 43; to contaminants every day 41; to minor burns, cuts, bites or stings every day 39 | 43 / 41 / 39 | % | US-ONET-MM",
"us-err | United States, same workers for whom an error would be very serious 39, serious 37 | 39 / 37 | % | US-ONET-MM",
"us-tasks | United States, same workers, tasks: reading blueprints or job orders; placing and securing the work; fitting drills, cutters, dies and guides; setting speeds, feeds and coolants; inspecting with rules, templates and gauges; removing burrs; changing worn tools; oiling and cleaning; recording data; instructing others | 10 | tasks | US-ONET-MM",
"us-mech | United States, median pay of industrial machinery mechanics 64,520 and of machinists 58,750, May 2025 | 58750--64520 | USD a year | US-ONET-W",
"uk-st | England, engineering operative apprenticeship ST0537, level 2: typical duration without the assessment (12 to 18 months in the text); each employer sets the selection criteria; roles include machine setter and operative | 12 | months | UK-ST0537",
"uk-st-emp | England, employers that wrote the engineering operative standard, among them JCB, Roquette, Siemens, Renishaw, Severfield and the Ministry of Defence | 6 | employers named | UK-ST0537",
"uk-st-do | England, engineering operative, materials role: plans the operation, prepares equipment and tooling, completes the set-up, runs it within safe practice, checks quality during and after | 5 | duties | UK-ST0537",
"uk-ncs | United Kingdom, engineering operative, average pay shown: starter 22,000, experienced 33,000; 40 to 44 hours a week, evenings and weekends, on shifts | 22000--33000 | GBP a year | UK-NCS-EO",
"uk-ncs-gcse | United Kingdom: usual requirements for an apprenticeship, foundation level none; intermediate level some GCSEs with English and maths; advanced level 5 GCSEs at grades 9 to 4 | 3 | levels | UK-NCS-EO",
"nl-mb | Netherlands, Mechanisch operator B, mbo level 3: average length (4,800 study hours); runs, watches and maintains the equipment, rebuilds it for the next product, connects components, checks the product, guides and instructs colleagues; the profession is not regulated | 3 | years | NL-SBB-MB",
"nl-mb-where | Netherlands, Mechanisch operator B: firms of food, textiles, paper, printing, petroleum, chemicals, medicines, rubber and plastics, metals, machines, electrical goods, vehicles, wood and furniture | 15 | industries named | NL-SBB-MB",
"nl-oc | Netherlands: from Mechanisch operator B (level 3) the usual next step is Operator C, level 4 | 4 | level | NL-SBB-OC",
"nl-place | Netherlands, metal and engineering agreement: placing of a machine operator in group C, one above the line operator, from entry to ten years, assumed by this book | C | group | IP-NL-MT",
"nl-cbs | Netherlands, 2025, machine operators (BRC 0771), hourly pay: P25 18.5, median 22.9, P75 29.3; 66,000 employees | 22.9 | EUR an hour | NL-CBS-86355",
"fr-cima | France, title Conducteur d'installations et de machines automatisées, level 3, at Afpa: about 5 months, 700 hours, of which 175 in a firm; reading, writing and counting wished; preparing, starting, running, first-level maintenance | 700 | hours | FR-AFPA-CIMA",
"fr-cima-res | France, same course at Afpa, 2025: passed the title 85.9; found work within six months 78.3 | 85.9 / 78.3 | % | FR-AFPA-CIMA",
"fr-cima-next | France, same course: further titles of production technician or maintenance technician, level 4 | 4 | level | FR-AFPA-CIMA",
"fr-inrs | France: machines are involved in 10 to 15 % of the work accidents with four days off or more, about 55,000 a year, some twenty of them deadly; above 20 % in metalworking, wood, textiles, paper and chemicals | 55000 | accidents a year | FR-INRS-M1",
"fr-inrs-when | France: share of the accidents with machines that happen during maintenance, cleaning or setting, not production | 60 | % | FR-INRS-M2",
"es-mec | Spain, Técnico en Mecanizado (middle grade): length; outcomes include operator of machine tools, operator of machines to work metals, operator of industrial robots, metal polisher | 2000 | hours | ES-RD1398",
"es-cut | Spain, Andalusia 2025, Técnico en Mecanizado, 22 results: cut-off mark of the main group from 5.00 (everyone admitted) to 6.58 at IES Ostippo, Estepa; IES El Arenal, Dos Hermanas 6.47; IES Pintor Pedro Gómez, Huelva 6.16; IES El Valle, Jaén 5.00 | 5.00--6.58 | mark out of 10 | ES-EDUCAWEB",
"es-place | Spain, Madrid metal agreement: placing of a machine operator in group 7 at entry and group 5 from two years, assumed by this book from the annex on groups (gaseng:es-met-map) | 7 / 5 | group | IP-ES-MET",
"es-ees | Spain, 2022, operators of fixed plant and machinery (CNO-11 subgroup 81), gross annual pay: P10 15,076, P25 19,815, median 25,846, P75 35,348, P90 46,555 | 25846 | EUR a year | ES-EES-OCC",
"in-mach | India, Craftsmen Training Scheme trade Machinist: two years after class 10 with science and mathematics, 2,400 hours and 300 of project or work, national level 4; minimum age 14; conventional milling, turning and grinding, then computer-controlled milling, to 0.02 mm | 2 | years | IN-CTS-MACH",
"in-goa | India, Goa, Farmagudi industrial training institute, yearly intake: Machinist 20, Turner 20, Fitter 20 | 20 | places | IN-GOA-FAR",
"in-beml-test | India, BEML 2026, operators on tenure: 40 machinists, 93 turners, 127 fitters, 44 welders, 58 electricians; first-class trade certificate (60 %) and apprenticeship certificate; a two-hour computer test of 100 questions, 60 on the trade; pass mark 45 %; selection on the test; engagement for at most four years; the company makes rail, mining, construction and defence equipment | 40 / 93 | posts | IP-IN-BEML",
"uk-sup | United Kingdom, 2025, production, factory and assembly supervisors (SOC 8160), all jobs, median pay | 34998 | GBP a year | UK-ASHE-T14",
]
