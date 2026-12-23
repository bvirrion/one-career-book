import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="electrical-panel-builder"; prefix="panelb"; title="Electrical panel builder"
intro="""Pay: INSEE pay bands of qualified electrical wirers (France); metal agreements (Netherlands, Madrid region) with placing assumed; electrical goods agreement (Portugal); floor of the Manaus convention (Brazil);
estimate from the BHEL semi-skilled scale (India); Jakarta minimum wage (Indonesia); Saudi class C; wage percentiles (United States); two ASHE groups (United Kingdom).
Shared rows used: `indpay`, `elec`, `elasm` (Manaus convention, American employment, British solder leaflet), `autotec` and `elasm` (ASHE estimates), `indrt`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("622C","qualified electrical wirers")
nl=nl_mt("d",(2914,2973,2996,3053,3144),"panelb:nl-place","group D")
es=es_met([(6,6),(5,5),(5,5),(4,4)],"panelb:es-place")
_p="indpay:pt-ani-pq elec:pt-14"
pt=[(960,988,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, qualified trades; 14 payments.","trainee to pre-skilled"),
(988,1108,"month",14,2026,"A",_p,"","pre-skilled to skilled"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker")]
_b="elasm:br-cct elec:br-13"
br=[(1998.16,2600,"month",13,2025,"A",_b,"Pay floors of the Manaus metal and electrical industry from August 2025: general floor (low) and makers of solar inverters (high); 13 payments.","floors by branch"),
(1998.16,2600,"month",13,2025,"A",_b,"","floors by branch")]
for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
    a,b=round(1998.16*k,2),round(2600*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {p} years: the two floors of the Manaus convention (elasm:br-cct) times {t} of 3 % (indpay:br-imb-step): x {k} | {a}--{b} | BRL a month | IP-BR-IMB")
    br.append((a,b,"month",13,2025,"E",f"panelb:br-est-{p} elasm:br-cct indpay:br-imb-step","",f"the floors raised by {t} of 3\\,\\%"))
_i=[]
for p,y in (("0",0),("2-3",3),("5",5),("10",10)):
    v=round(24000*1.591*1.03**y,-1)
    R.append(f"in-est-{p} | Estimate, India, {p.replace('-','--')} years: the semi-skilled scale of the public company BHEL (24,000 basic pay, indpay:in-bhel) x (1 + 59.1 % dearness allowance, indpay:in-ida), 3 % more a year, {y} years | {v:.0f} | INR a month | IP-IN-BHEL")
    _i.append((int(v),int(v),"month",12,2026,"E",f"panelb:in-est-{p} indpay:in-bhel indpay:in-ida","" if y else "Estimate from the semi-skilled scale of the public company BHEL, with the dearness allowance of 59.1\\,\\%; private workshops pay less than this.","the scale raised by 3\\,\\% a year"))
globals()["in"]=_i
id=id_min(); sa=sa_w("c","an assistant technician, assumed")
us_url="51-2022"  # the page of the group 51-2028
us=("51-2028","Electrical, Electronic, and Electromechanical Assemblers",35350,38380,45850,51670,62950)
_u=[]
for p,a,b,l in (("0",24780,31230,"10th percentile, not under the legal minimum"),("2-3",25950,37900,"25th percentile"),("5",27280,43030,"half-way from the 25th percentile to the median"),("10",28610,48150,"median")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {p.replace('-','--')} years: {l} of the full-time pay of assemblers of electrical goods (elasm:uk-ashe) and of electrical trades not named elsewhere (autotec:uk-ashe), as a range | {a}--{b} | GBP a year | UK-ASHE-T14")
    _u.append((a,b,"year","",2025,"E",f"panelb:uk-est-{p} elasm:uk-ashe autotec:uk-ashe","" if p!="0" else "ONS earnings survey, full-time pay of two groups: assemblers of electrical goods (low) and electrical trades not named elsewhere (high).",l+" of each group"))
uk=_u
S=SS("IP-NL-MT","IP-ES-MET","IP-BR-IMB")+[
("IP-IN-BHEL","BHEL, basic pay scales (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("UK-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("FR-REAC-MCI","Ministry of Labour, professional title Monteur câbleur intégrateur en équipements électroniques et électrotechniques, reference of activities and skills, February 2021","https://certifpro.francecompetences.fr/api/fiches/refActivity/20863/203644"),
("FR-AFPA-MC","Afpa, Monteur câbleur en électricité","https://www.afpa.fr/formation-professionnalisante/securisation-des-parcours-et-orientation-dans-le-travail-temporaire-monteur-cableur-en-electricite"),
("NL-KM-IND","KiesMBO, Eerste monteur elektrotechnische industriële installaties en systemen","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/eerste-monteur-elektrotechnische-industriele-installaties-en-systemen/"),
("BR-SENAI-MEE","SENAI-SP, Montador de Equipamentos Elétricos","https://www.sp.senai.br/curso/montador-de-equipamentos-eletricos/107834"),
("US-ONET-EMA","O*NET OnLine, Electromechanical Equipment Assemblers 51-2023.00","https://www.onetonline.org/link/details/51-2023.00"),
("UK-SE-0432","Skills England, apprenticeship Engineering fitter ST0432","https://skillsengland.education.gov.uk/apprenticeships/st0432"),
("UK-HSE-TEST","Health and Safety Executive, Safety in electrical testing at work, INDG354","https://www.hse.gov.uk/pubns/indg354.pdf"),
("UK-NCS-ELE","National Careers Service, Electrician","https://nationalcareers.service.gov.uk/job-profiles/electrician"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: the panel builder placed in group D, assumed by this book | D | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 6 on entry, 5 from two years, 4 at ten years, assumed by this book | 6--4 | groups | IP-ES-MET",
"fr-reac | France, professional title wirer and integrator (2021): makes cable harnesses on a template or a nail board; places and earths sub-units in a cabinet, with signals and controls on its door; cuts, strips, crimps, lays wires in ducts, connects and labels them; checks by eye, tightening, continuity and insulation, voltage; loads settings | 6 | skills | FR-REAC-MCI",
"fr-reac-cond | France, same title: works for subcontractors or makers of electrical equipment (transport, defence, health, energy, machines); harnesses in a workshop, mostly alone, often seated, regular hours; cabinets in assembly halls in a team beside other trades, in confined places and several positions; sometimes at the customer's | 2 | settings | FR-REAC-MCI",
"fr-reac-check | France, same title: limited autonomy; checks the own work and writes it on a follow-up sheet; the equipment is under voltage only during test and configuration; a fault found in the test is put right under a technician's control | 1 | rule | FR-REAC-MCI",
"fr-reac-esd | France, same title: sensitive components are handled with care for static electricity; an industry standard for cable assemblies is followed; awkward postures are taught as a cause of joint and muscle disorders | 3 | rules | FR-REAC-MCI",
"fr-afpa | France, Afpa, wirer in electricity: about three months, 450 hours; 70 hours on placing and connecting in cabinets with plan reading; 56 hours on safety with the preparation for electrical habilitation; reading, writing and counting are asked | 450 | hours | FR-AFPA-MC",
"nl-kies | Netherlands, first mechanic of electrical industrial installations and systems, mbo level 3: two to three years, at school or work-based with four days of work a week; cabling, wiring, connecting parts, safety, guiding mechanics; entry with a vmbo or an mbo level 2 diploma; 64 % of the students passed in the last year counted | 2--3 | years | NL-KM-IND",
"br-senai | Brazil, SENAI Sao Paulo, apprentice course assembler of electrical equipment: 800 hours, in class | 800 | hours | BR-SENAI-MEE",
"us-tasks | United States, electromechanical equipment assemblers: read plans; position, align and fasten parts to frames with hand and power tools; connect cables, tubes and wires; measure with callipers; inspect, test and adjust the finished units | 6 | tasks | US-ONET-EMA",
"us-ctx | United States, same job: heated indoor rooms every day 99 %; safety equipment every day 98 %; hands in use all the time 70 %; exactness very important 48 %, extremely 39 %; team work very or extremely important 81 %; time pressure every day 35 %; pace of equipment not important 43 %; standing less than half the time 48 %, all the time 29 %; noise every day 26 %; dangerous conditions never 42 %, once a week or more 35 %; 40 hours 72 %, more 28 %; regular schedule 87 %; not automated 36 %, moderately 26 % | 99 / 98 / 70 / 48 / 39 / 81 / 35 / 43 / 48 / 29 / 26 / 42 / 35 / 72 / 28 / 87 / 36 / 26 | % of answers | US-ONET-EMA",
"us-err | United States, same job: an error would be fairly serious 54 %, serious 19 % | 54 / 19 | % of answers | US-ONET-EMA",
"fr-age | France, INSEE 2023, qualified electrical wirers (PCS 622C), median band of gross annual pay by age: 19 to 22 years 28,000 to 29,999; 23 to 26 30,000 to 34,999; 27 to 30 35,000 to 39,999; 31 to 34 40,000 to 49,999; every band from 35 to 58 35,000 to 39,999 | 28000--49999 | EUR a year | INSEE-BTS2023",
"us-edu | United States, same job: a new hire needs a high-school diploma, according to 53 % | 53 | % of answers | US-ONET-EMA",
"uk-fit | England, apprenticeship engineering fitter, level 3, 42 months; electrical fitter is one of its job titles; complex products in low numbers; drawings, circuit diagrams, checking against the standard, hand-over; workshop or the customer's premises | 42 | months | UK-SE-0432",
"uk-test | United Kingdom, electrical testing at work: shock can be fatal, voltages above 50 V alternating or 120 V direct are dangerous, short circuits burn; tests are done on isolated equipment where possible; a separate test area, barriers and screens where it is not | 50 / 120 | volts | UK-HSE-TEST",
"uk-ncs | United Kingdom, electrician: building electrical control panels is one of the possible duties | 1 | duty | UK-NCS-ELE",
]
