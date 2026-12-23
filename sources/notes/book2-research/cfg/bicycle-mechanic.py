import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="bicycle-mechanic"; prefix="bicym"; title="Bicycle mechanic"
intro="""Pay: agreement of the car, motorcycle and bicycle trade, October 2026, which places the bicycle mechanic (France); agreement of the car and two-wheeler trade, which has a job family for bicycles, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); minimum wage and metalworking agreement (Portugal); regional minimum of Paraná (Brazil); legal minimum of the automobile workshops of Puducherry, fitter's helper and assistant fitter (India); minimum wage of a town in Central Java (Indonesia); Saudi class B; 49-3091 (United States); careers service (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `minw`, `gaseng`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634C','skilled mechanics who maintain and repair motor vehicles','Mécanicien en cycles et motocycles; Mécanicien réparateur de cycles motocycles')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mvt(("B","C","D","E"),"")
es=es_nav("ss33")  # 2026-12-23: one Spanish agreement for chapters 60 to 67
_a=pt_aim([(10,10),(10,10),(9,9),(8,8)],"",note="The minimum wage at entry, then the agreement of the metalworking industry, April 2026, by grades that are assumed; no agreement for bicycle shops was found; 14 payments.")
pt=[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14",_a[0][7],"the national minimum wage")]+_a[1:]
br=br_prs(prefix,R,2250.04,"indpay:br-pr-3","Regional minimum of the state of Paraná for industrial production workers, 2026, taken for repair shops too; 13 payments.")
globals()["in"]=in_py(prefix,R,14481,14796,"fitter's helper","assistant fitter",note="Legal minimum of 2024 for the automobile workshops of Puducherry, before a cost-of-living allowance that is not counted; no notice for bicycle shops was found.")
id=id_veh(prefix,R,2500000,"veh:id-suk","Minimum wage of 2026 in a district of Central Java; in Jakarta it is more than twice as high.")
sa=sa_w("b","a craftsman, assumed")
us=("49-3091","bicycle repairers",31220,36360,42780,48020,55000)
uk=uk_ncs(prefix,R,40,30000,"BI-UK-NCS",("bicym:uk-hours","bicym:uk-hours"))
S=SS("VH-FR-RNQ","VH-FR-SAL","IP-BR-PR2","VH-IN-PY","VH-ID-JT")+[
("BI-UK-NCS","National Careers Service, Cycle mechanic","https://nationalcareers.service.gov.uk/job-profiles/cycle-mechanic"),
("BI-US-ONET","O*NET OnLine, Bicycle Repairers 49-3091.00","https://www.onetonline.org/link/details/49-3091.00"),
("BI-NL-2","KiesMBO, Fietstechnicus","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/fietstechnicus"),
("BI-NL-3","KiesMBO, Eerste fietstechnicus","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/eerste-fietstechnicus"),
("BI-FR-37007","France compétences, RNCP37007, Mécanicien cycles","https://www.francecompetences.fr/recherche/rncp/37007/"),
]
R+=[
"uk-hours | United Kingdom, cycle mechanic: 37 to 44 hours a week, evenings, weekends and holidays on a rota possible; 23,000 for starters, 30,000 for experienced workers | 37--44 | hours a week | BI-UK-NCS",
"uk-route | United Kingdom, same page: a college course in cycle maintenance; an apprenticeship as bicycle mechanic, level 2, 1 to 2 years, usually with some GCSEs; starting as a shop assistant and becoming a trainee mechanic; qualifications of the trade itself | 1--2 | years | BI-UK-NCS",
"uk-tasks | United Kingdom, same page: talks with customers to find the problem; estimates the cost; repairs and safety checks; builds new bicycles to the customer's wishes; orders parts and keeps the stock; goes to cycling events to repair | 6 | tasks | BI-UK-NCS",
"uk-next | United Kingdom, same page: workshop supervisor, head mechanic, training instructor, own repair business, mechanic of the national racing team | 5 | moves | BI-UK-NCS",
"us-ctx | United States, bicycle repairers: face-to-face talks daily 98 %; telephone daily 92 %; standing almost all the time 78 %; indoors without climate control once a week or more 76 %; a lot of freedom to make decisions 65 % and to set the order of tasks 62 %; constant contact with others 41 %; outdoors daily 26 %; contaminants daily 24 % | 98 / 92 / 78 / 76 / 65 / 62 / 41 / 26 / 24 | % of answers | BI-US-ONET",
"us-tasks | United States, same group: installs and adjusts gears, brakes, tyres; puts new bicycles together; writes estimates; cleans and greases; orders parts; sells bicycles and accessories; aligns wheels; adjusts the bicycle to its rider; builds wheels with new spokes; tyres without tubes | 10 | tasks | BI-US-ONET",
"us-emp | United States: 12,200 employees in 2025, a decline expected by 2035; 1,200 openings a year | 12200 / 1200 | employees / openings | BI-US-ONET",
"nl-2 | Netherlands, bicycle technician, level 2: 1 to 2 years, at school or at work; wheel bearings, lights, drive, brake cables, electric bicycles, new bicycles made ready for the customer; the vmbo diploma of any track; 50 % of students passed in the last school year | 1--2 / 50 | years / % | BI-NL-2",
"nl-3 | Netherlands, first bicycle technician, level 3: 2 to 3 years; ordinary, racing and mountain bicycles and e-bikes, with electrical engineering; finding faults, difficult repairs, selling; the vmbo diploma of the middle or upper track, or level 2 | 2--3 | years | BI-NL-3",
"nl-film2 | Netherlands, film of an apprentice: mending punctures, tightening and greasing chains, replacing crank axles, brake and gear cables, setting gears, repairing lights; his trainer checks the motor and the software of electric bicycles | 7 | tasks | BI-NL-2",
"nl-film3 | Netherlands, film of an apprentice from Italy: he came for the bicycle trade and wants to open an Italian bicycle shop of his own in ten years; his trainer names patience, love of technique, contact with customers and the computer, since electric bicycles are read out with it and the till is automatic; it takes years to master the trade; one can also work as a mobile bicycle mechanic | 6 | statements | BI-NL-3",
"fr-cyc | France, certificate Mécanicien cycles, level 3, active to October 2027: routine and periodic maintenance; assembling and setting new and used bicycles; first-level jobs on electric bicycles; workshop documents; advice to customers | 5 | tasks | BI-FR-37007",
"fr-shops | France, same sheet: specialised shops sell 21 % of the bicycles but make 58 % of the turnover of the trade, because of the technical ones, electric bicycles above all; 2.789 million bicycles were sold in 2021 | 21 / 58 | % | BI-FR-37007",
"fr-auto | France, same sheet: car centres sell electric bicycles as well and are named among the new players of the trade | 1 | statement | BI-FR-37007",
"fr-rnq9 | France, list of posts of the trade 2026: technical adviser for bicycles, step 9, with 10 and 11 for added tasks; expert adviser step 12 | 9 | step | VH-FR-RNQ",
"fr-box | France, same sheet: on delivery the mechanic checks new bicycles for damage from transport, such as knocks on the frame, and for missing parts, and then assembles them | 2 | checks | BI-FR-37007",
"fr-grow | France, same sheet: 2.789 million bicycles sold in 2021, 5 % more than in 2019 | 2.789 / 5 | million / % | BI-FR-37007",
"us-fit | United States, same group: helps customers choose a bicycle that fits their body size and the use they have in mind | 1 | task | BI-US-ONET",
"es-step | Spain, Madrid metal agreement 2026 (indpay:es-met-g4): group 7 20,687.47 and group 6 22,030.78 a year; difference | 1343.31 | EUR a year | BI-UK-NCS",
]
R=[r for r in R if not r.startswith("es-step")]
