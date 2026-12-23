import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="industrial-electrician"; prefix="indele"; title="Industrial electrician"
intro="""Pay: INSEE pay bands for 628B (France); CBS electricians 0761 (Netherlands); metal agreement (Madrid region); electrical goods agreement (Portugal, qualified trades, which name the electrician); INB (Brazil, technician in electrotechnics);
BEML (India, operators, electricians among them); Jakarta minimum wage; Saudi class C; national wages of occupation 47-2111 (United States); ASHE 5241 (United Kingdom).
Shared rows used: `indpay`, `elec` (licences, titles), `machop` (BEML test), `minw`, `indrt`, `indmaint`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("628B","electromechanics and skilled electricians who maintain industrial equipment")
nl=nl_mt("e",(3002,3111,3154,3263,3411),"indele:nl-place","group E")  # 2026-12-23: same agreement as chapters 39 and 40; the survey stays in the text
es=es_met([(5,5),(5,5),(4,4),(4,3)],"indele:es-place")
_p="indpay:pt-ani-pq elec:pt-cct-pq elec:pt-14"
pt=[(960,960,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, qualified trades, which include the electrician; 14 payments; the grade does not rise after the skilled worker.","trainee"),
(988,1108,"month",14,2026,"A",_p,"","pre-skilled to skilled worker"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker"),(1108,1108,"month",14,2026,"A",_p,"","skilled worker")]
br=br_inb("indele",R,"a technician in electrotechnics")
globals()["in"]=grow3("indele",R,"in",26888,"indpay:in-beml indpay:in-ida machop:in-beml-test","India","INR a month","IP-IN-BEML",("month",12,2026),"Pay of an operator, a post open to electricians, on tenure at the public company BEML: basic pay with 59.1\\,\\% dearness allowance.")
id=id_min()
sa=sa_w("c","an assistant technician, assumed")
us=("47-2111","electricians",42640,49430,63190,83940,108510)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("5241","electricians and electrical fitters")
S=SS("IP-ES-MET","NL-CBS-86355","IP-NL-MT")+[
("FR-CIDJ-ELM","CIDJ, Electricien / Electricienne de maintenance","https://www.cidj.com/s-orienter/metiers/electricien-electricienne-de-maintenance"),
("NL-KM-EII","KiesMBO, Eerste monteur elektrotechnische industriële installaties en systemen","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/eerste-monteur-elektrotechnische-industriele-installaties-en-systemen"),
("BR-SENAI-EE","SENAI São Paulo, Técnico em Eletroeletrônica","https://www.sp.senai.br/curso/tecnico-em-eletroeletronica/107748"),
("IN-DGT-ELE","Directorate General of Training, curriculum of the Electrician trade","https://www.dgt.gov.in/sites/default/files/2026-08/Electrician_CTS3.0_NSQF-4.pdf"),
("US-OPM-2805","Office of Personnel Management, federal wage system standard 2805, Electrician, June 1989","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2800/fws2805.pdf"),
("US-ONET-EL","O*NET OnLine, Electricians 47-2111.00","https://www.onetonline.org/link/details/47-2111.00"),
("UK-HSE-EQ","Health and Safety Executive, Electrical safety, work on electrical equipment, machinery or installations","https://www.hse.gov.uk/electricity/withequip.htm"),
("UK-HSE-ISO","Health and Safety Executive, Electrician suffered shock when electrical supply had not been properly isolated","https://www.hse.gov.uk/electricity/maintenance/isolate.htm"),
("UK-SE-1426","Skills England, ST1426, Engineering maintenance technician, level 3 (as read for `indmaint`)","https://skillsengland.education.gov.uk/apprenticeships/st1426"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: the industrial electrician placed in group E, like the maintenance technician, assumed by this book | E | group | IP-NL-MT",
"nl-cbs | Netherlands, 2025, hourly pay of electricians and electronics fitters (BRC 0761): P25 20.5, median 25.1, P75 29.4 | 20.5--29.4 | EUR an hour | NL-CBS-86355",
"nl-est-0 | Estimate, Netherlands, entry: the first quartile of electricians (indele:nl-cbs), 1,976 hours a year | 20.50 | EUR an hour | NL-CBS-86355",
"nl-est-2-3 | Estimate, Netherlands, 2--3 years: half-way from the first quartile to the median (indele:nl-cbs): (20.5 + 25.1) / 2 | 22.80 | EUR an hour | NL-CBS-86355",
"nl-est-5 | Estimate, Netherlands, 5 years: the median (indele:nl-cbs) | 25.10 | EUR an hour | NL-CBS-86355",
"nl-est-10 | Estimate, Netherlands, 10 years: the third quartile (indele:nl-cbs) | 29.40 | EUR an hour | NL-CBS-86355",
"es-place | Spain, Madrid metal agreement: group 5 (craftsmen) on entry and at two years, 4 at five, 4 to 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET",
"fr-work | France, maintenance electrician of industrial sites and buildings: checks, measures, cleans, tightens and replaces contacts, terminals, contactors, circuit breakers; multimeter and thermal camera; reads wiring diagrams, equipment plans and the rules for switching on again | 4 | kinds of parts | FR-CIDJ-ELM",
"fr-fault | France, same page: measures heat, insulation, voltage, current and frequency; after a failure finds the origin by a series of tests, decides, replaces the part or changes the wiring, does the tests required before restarting, fills in and signs the record | 5 | quantities measured | FR-CIDJ-ELM",
"fr-cond | France, same page: noise, uncomfortable positions, sometimes heights, strong currents; shifts, nights, weekends or on-call duty; frequent travel between sites; ear protection, safety shoes, gloves, glasses, breathing protection by job; works for industrial or transport companies | 5 | kinds of protection | FR-CIDJ-ELM",
"fr-bac | France, same page: the vocational baccalaureate in electricity and its connected environments is among the diplomas for the job | 1 | diploma | FR-CIDJ-ELM",
"nl-km | Netherlands, first mechanic for electrical industrial installations and systems, mbo: 2 to 3 years, school or work-based (four days of work a week); learns to lay cables, connect and install parts of technical systems, work safely, divide the work of a team; entry with a vmbo or an mbo level 2 diploma; 64 % passed in the last school year | 64 | % passed | NL-KM-EII",
"br-senai | Brazil, SENAI São Paulo, technician in electro-electronics: 1,200 hours; projects, installation and maintenance of low-voltage systems | 1200 | hours | BR-SENAI-EE",
"in-ele | India, ITI trade Electrician, 2 years: circuits, wiring, earthing, meters in the first year; motors, alternators, winding, control cabinets, speed control, inverters, charging stations for vehicles in the second | 2 | years | IN-DGT-ELE",
"us-2805 | United States, federal standard, electrician: grade 8 repairs outlets, switches, relays to a work order; grade 10, the full performance level, plans and lays out industrial systems from drawings, with little or no check; grade 11 builds prototypes and changes controls | 8 / 10 / 11 | grades | US-OPM-2805",
"us-2805-cond | United States, same standard: ladders, scaffolds, cranes at 9 metres or more; loads of up to 9 kilograms often, up to 18 kilograms less often; inside and outside, sometimes in bad weather, noise, dirt, grease, manholes, ships; danger of falls, shock, burns and rotating motors | 9 | metres | US-OPM-2805",
"us-2805-elt | United States, same standard: some electricians need basic electronics: diagrams, testers, finding a defective board and replacing it, or passing it to an electronics mechanic | 1 | description | US-OPM-2805",
"us-ctx | United States, electricians of all kinds: safety equipment every day 95 %; hands in use almost all the time 96 %; hazardous conditions such as high voltage every day 73 %; hazardous equipment every day 66 %; small burns or cuts every day 65 %; bending or twisting almost all the time 84 %; standing almost all the time 66 %; ladders or scaffolds almost all the time 66 %; exactness extremely important 76 %; very high responsibility for the safety of others 69 % | 95 / 96 / 73 / 66 / 65 / 84 / 66 / 66 / 76 / 69 | % of answers | US-ONET-EL",
"us-tools | United States, same group: oscilloscopes, ammeters, test lamps; connect wires to circuit breakers and transformers; draw or follow plans; a certificate after high school asked of a new hire 62 %, high-school diploma 31 % | 62 / 31 | % of answers | US-ONET-EL",
"us-han | United States, Hanford site agreement, electricians, an hour in 2026: journeyman wireman 63.00; foreman 10 to 20 % more, general foreman 30 % more; apprentices by hours of work, 25.20 in the first 1,600 hours, 53.55 from 6,501 to 8,000 | 25.20--63.00 | USD an hour | IP-US-HAN",
"uk-hse | United Kingdom: before work, all sources of energy are isolated and released (electrical, mechanical, hydraulic, pneumatic), and the isolation is secured; only competent people, or people under supervision, may work on electrical equipment | 4 | sources of energy | UK-HSE-EQ",
"uk-hse-dead | United Kingdom: supplies should be made dead and proved dead before the work starts; an electrician had a severe shock because the supply had not been isolated, and the company was fined | 1 | case | UK-HSE-ISO",
"uk-app | England, apprenticeship engineering maintenance technician, level 3: one of the three fields is electrical maintenance | 3 | fields | UK-SE-1426",
]
S+=SS("IP-US-HAN","IP-BR-INB","IP-IN-BEML")
