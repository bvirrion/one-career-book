import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="electronics-assembler"; prefix="elasm"; title="Electronics assembler"
intro="""Pay: metal agreements (France, Netherlands, Madrid region) and electrical goods agreement (Portugal) with placing assumed; floors of the Manaus convention (Brazil); mean factory wage (India); Batam minimum wage (Indonesia);
Saudi class B; wage percentiles (United States); ASHE 8141 (United Kingdom).
Shared rows used: `indpay`, `elec`, `chipfab` (Batam minimum wage), `eltech` (Indian course)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('672A','unskilled workers in electricity and electronics','Câbleur (électricité, électronique); Monteur câbleur de circuits imprimés')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("c",(2857,2899,2923,2969,3025),"elasm:nl-place","group C")
es=es_met([(7,7),(7,6),(6,6),(6,5)],"elasm:es-place")
_p="indpay:pt-ani-op indpay:pt-ani-def elec:pt-14"
pt=[(960,960,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, specialised operator; the steps are automatic; 14 payments.","third class"),
(988,988,"month",14,2026,"A",_p,"","second class"),(988,988,"month",14,2026,"A",_p,"","second class"),(1035,1048,"month",14,2026,"A",_p,"","first class or senior")]
_b="elasm:br-cct elec:br-13"
br=[(1858.41,2368.30,"month",13,2025,"A",_b,"Pay floors of the Manaus metal and electrical industry from August 2025: makers of electrical components (low) and of finished goods (high); 13 payments.","floors by branch"),
(1858.41,2368.30,"month",13,2025,"A",_b,"","floors by branch")]
for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
    a,b=round(1858.41*k,2),round(2368.30*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {p} years: the two floors of the Manaus convention (elasm:br-cct) times {t} of 3 % (indpay:br-imb-step): x {k} | {a}--{b} | BRL a month | BR-SIMMMEM")
    br.append((a,b,"month",13,2025,"E",f"elasm:br-est-{p} elasm:br-cct indpay:br-imb-step","",f"the floors raised by {t} of 3\\,\\%"))
globals()["in"]=in_asi()
id=id_btm("The Batam minimum wage of 2026 at entry; the island makes electronics for export.")
sa=sa_w("b","a craftsman or factory worker, assumed")
us_url="51-2022"  # the page of the group 51-2028
us=("51-2028","Electrical, Electronic, and Electromechanical Assemblers",35350,38380,45850,51670,62950)
uk=("8141","assemblers of electrical and electronic products")
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET")+[
("BR-SIMMMEM","SIMMMEM, metal industry employers of Manaus, collective convention 2025/2027","https://www.simmmem.org.br/wp-content/uploads/2026/01/CONVENCAO-COLETIVA-DE-TRABALHO-2025-2027.pdf"),
("FR-CIDJ-CAB","CIDJ, Monteur-câbleur / Monteuse-câbleuse","https://www.cidj.com/s-orienter/metiers/monteur-cableur-monteuse-cableuse"),
("FR-REAC-AMCE","Ministry of Labour, professional title Agent de montage et de câblage en électronique, reference of activities and skills, February 2024","https://certifpro.francecompetences.fr/api/fiches/refActivity/25402/506716"),
("FR-AFPA-AMCE","Afpa, Agent de montage et de câblage en électronique","https://www.afpa.fr/formation-qualifiante/agent-de-montage-et-de-cablage-en-electronique"),
("FR-INRS-TMS","INRS, Troubles musculosquelettiques, ce qu'il faut retenir","https://www.inrs.fr/risques/tms-troubles-musculosquelettiques/ce-qu-il-faut-retenir.html"),
("ES-RD127","Real Decreto 127/2014, Título Profesional Básico en Electricidad y Electrónica (annex II)","https://www.boe.es/buscar/doc.php?id=BOE-A-2014-2360"),
("IN-DGT-EM","Directorate General of Training, curriculum of the Electronics Mechanic trade (as read for `eltech`)","https://www.dgt.gov.in/sites/default/files/2026-08/Electronics_Mechanic_CTS3.0_NSQF-4.pdf"),
("IN-ESSC-EHA","Electronics Sector Skills Council of India, model curriculum Electronic Hardware Assembly Operator, December 2021","https://essc-india.org/images/QPs/MC_Electronic%20Hardware%20Assembly%20Operator.pdf"),
("US-ONET-ASM","O*NET OnLine, Electrical and Electronic Equipment Assemblers 51-2022.00","https://www.onetonline.org/link/details/51-2022.00"),
("ONET-W-ASM","O*NET OnLine, local wages 51-2022 (group 51-2028), Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-2022.00"),
("UK-HSE-SOL","Health and Safety Executive, Solder fume and you, INDG248","https://www.hse.gov.uk/pubns/indg248.pdf"),
("UK-NCS-PRW","National Careers Service, Production worker (manufacturing)","https://nationalcareers.service.gov.uk/job-profiles/production-worker-manufacturing"),
]
R+=[
"fr-place | France, national metalworking agreement: the electronics assembler placed in classes 1 to 2 on entry, 2 to 3 from two years, 3 at five, 4 at ten, assumed by this book | 1--4 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: the electronics assembler placed in group C, assumed by this book | C | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 on entry, 7 to 6 from two years, 6 at five, 6 to 5 at ten, assumed by this book | 7--5 | groups | IP-ES-MET",
"br-cct | Brazil, Manaus, metal, mechanical and electrical industry, pay floors from 1 August 2025 to 31 July 2026: motorcycles, batteries, solar inverters 2,600.00; finished goods, air conditioners 2,368.30; components of vehicles and other firms 1,998.16; electrical components, cable harnesses 1,858.41; small firms 1,752.81; a lower first floor is possible with a monthly education allowance | 1752.81--2600.00 | BRL a month | BR-SIMMMEM",
"br-meals | Brazil, same convention: breakfast, a main meal and a snack at the end of the working day, three meals by shift; a clause on transport | 3 | meals | BR-SIMMMEM",
"fr-cab | France, electrical and electronics wirer: mounts components in a chassis or a box or solders them on a printed circuit; reads the wiring plan; knows parts and wires by their colours; checks the solder joints and measures; tools: wire stripper, screwdriver, soldering iron, drill, voltmeter, machines that place, solder and unsolder components | 6 | steps | FR-CIDJ-CAB",
"fr-cab-cond | France, same page: alone or in a team, workshop, site, laboratory, rooms with controlled air; dust, vibration, radio waves; protective clothing; shifts possible, also evenings and weekends on call | 4 | places | FR-CIDJ-CAB",
"fr-cab-study | France, same page: vocational baccalaureate in electronics and networks or in electricity, at school or in an apprenticeship; with experience team leader or site foreman; with training automated systems, maintenance, production management or production control | 2 | diplomas | FR-CIDJ-CAB",
"es-fpb | Spain, basic vocational title in electricity and electronics: 2,000 hours, two school years; helps to assemble, connect and maintain electrical and electronic equipment; jobs listed: assembler of electrical and electronic equipment, tester and adjuster of boards and equipment | 2000 | hours | ES-RD127",
"fr-reac | France, professional title assembler and wirer in electronics (2024): solders components by hand or on a machine, wires boards into a larger unit, one piece or a small series; also repairs boards; often at a small subcontractor; mostly seated, sometimes in shifts; magnifying devices because the parts get smaller; movements can be repetitive; checks the own work against the file | 2 | activities | FR-REAC-AMCE",
"fr-afpa | France, Afpa course for the same title (level 3): about seven months, 1,015 hours; reading, writing and counting are asked; further courses: wirer in aircraft, or electronics technician of control and maintenance (level 4) | 1015 | hours | FR-AFPA-AMCE",
"fr-tms | France, disorders of muscles and joints: more than 80 % of the recognised occupational diseases; repeated movements, force and awkward postures are among the causes | 80 | % of recognised diseases | FR-INRS-TMS",
"in-esd | India, trade Electronics Mechanic: precautions against electrostatic discharge are taught with the handling of surface-mounted parts | 1 | topic | IN-DGT-EM",
"in-essc | India, sector skills council, Electronic Hardware Assembly Operator: 450 hours at most, 150 of them in a firm; age 18; entry after class 12, or class 10 with two years of a trade certificate or of experience; inspects components, assembles with hand and power tools, mounts them in the chassis, tests, finds the cause of a bad result | 450 | hours | IN-ESSC-EHA",
"us-tasks | United States, electrical and electronic equipment assemblers: put parts, units and wiring together with rivets, bolts, solder or micro-welding; test the wiring and record results; clean parts; pack finished goods; explain the work to others; speak with supervisors and engineers about problems | 6 | tasks | US-ONET-ASM",
"us-ctx | United States, same group: hands in use all the time 84 %; exactness extremely important 84 %; safety equipment every day 75 %; time pressure every day 45 %, once a week or more 40 %; pace of the equipment very important 41 %, extremely important 30 %; regular schedule 100 %; dust or fumes every day 41 %; noise every day 14 %; slightly automated 52 %, not at all 27 % | 84 / 84 / 75 / 45 / 40 / 41 / 30 / 100 / 41 / 14 / 52 / 27 | % of answers | US-ONET-ASM",
"us-edu | United States, same group, asked of a new hire: high-school diploma 46 %, less 35 % | 46 / 35 | % of answers | US-ONET-ASM",
"us-emp | United States, assemblers of electrical, electronic and electromechanical goods: 246,300 employees in 2025; growth of 5 to 6 % to 2035; 25,900 openings a year | 246300 / 25900 | employees / openings | US-ONET-ASM",
"uk-solder | United Kingdom, fume from solder flux with rosin can cause asthma and skin disease; cough, wheezing, tight chest have to be reported; extraction at the bench, at the tip of the iron or by a hood; the face stays out of the fume | 2 | illnesses | UK-HSE-SOL",
"uk-ncs | United Kingdom, production worker: 22,000 pounds for a starter, 28,000 with experience; direct application or apprenticeship (levels 2 and 3); some employers ask for school certificates or a practical test at the interview; may become shift supervisor, line manager or move into quality control | 22000--28000 | GBP a year | UK-NCS-PRW",
]
