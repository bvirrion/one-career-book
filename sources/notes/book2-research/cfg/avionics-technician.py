import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="avionics-technician"; prefix="avion"; title="Avionics technician"
intro="""Pay: metalworking agreement (France); agreement of a large airline's ground staff, July 2026 (Netherlands); agreement of a regional airline's maintenance company, table of 2025 (Spain); agreement of an aircraft maintenance company, July 2025 (Portugal); basic pay of an electronics technician at the federal maker of nuclear fuel (Brazil); notices of a public aircraft maker (India); minimum wage of the city of Tangerang (Indonesia); Saudi class D; 49-2091 (United States); careers service (United Kingdom). The rows on licences, on the Dutch airline, on the Portuguese company and on the Indian maker are those of `airme`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('477C','installation and maintenance technicians for equipment outside industry','Technicien en aéronautique, avion')  # 2026-12-23: survey band (notes, Stint 11)
_n="airme:nl-klm avion:nl-place"
nl=[(2913.91,2913.91,"month",12,2026,"A",_n,"Agreement of a large airline's ground staff, scales from July 2026; the groups are assumed and the first amount of each is shown; licence, shift and holiday pay come on top.","group G, first amount"),(3099.47,3099.47,"month",12,2026,"A",_n,"","group H, first amount"),(3299.00,3299.00,"month",12,2026,"A",_n,"","group I, first amount"),(3791.96,3791.96,"month",12,2026,"A",_n,"","group K, first amount")]
_e="avion:es-aen avion:es-place"
es=[(22982.37,22982.37,"year","",2025,"A",_e,"Agreement of a regional airline's maintenance company, table for 2025, yearly total with its fixed allowances; the levels are assumed within the times it sets.","assistant 2"),(25191.76,29076.43,"year","",2025,"A",_e,"","assistant 1 to the first grade of craftsman"),(35356.83,38009.44,"year","",2025,"A",_e,"","third-class craftsman, B and A"),(41739.10,47728.26,"year","",2025,"A",_e,"","second-class craftsman, C to A")]
_p="airme:pt-ogma airme:pt-prog elec:pt-14"
pt=[(1150.50,1150.50,"month",14,2025,"A",_p,"Agreement of a large aircraft maintenance company, July 2025; the higher amounts at five and ten years are for holders of a B or C licence; 14 payments; certificates and shifts are paid on top.","level 14"),(1270.50,1334.50,"month",14,2025,"A",_p,"","levels 16 and 17"),(1404.50,1581.50,"month",14,2025,"A",_p,"","levels 18 and 20"),(1581.50,1795.50,"month",14,2025,"A",_p,"","levels 20 and 22")]
br=br_inb(prefix,R,"a technician in electronics",note="Basic pay of a technician in electronics at INB, the federal maker of nuclear fuel, notice of 2026, in place of the pay of aircraft electronics, which was not found; 13 payments.")
_h="airme:in-hal avion:in-calc indpay:in-ida"
globals()["in"]=[(36593,36593,"month",12,2026,"S",_h,"Public aircraft maker, diploma technicians, February 2026: basic pay of 23,000 with 59.1\\,\\% dearness allowance and 3\\,\\% more a year; the posts are for four years and may be extended; house rent and other allowances not counted.","diploma technician, scale D-6"),(38822,39986,"month",12,2026,"S",_h,"","two to three increments"),(42421,42421,"month",12,2026,"E",_h+" avion:in-est-5","","five increments"),(49178,49178,"month",12,2026,"E",_h+" avion:in-est-10","","ten increments")]
R+=["in-calc | India, derived: basic pay of a diploma technician, 23,000 (airme:in-hal), x 1.591 (indpay:in-ida), 3 % more a year: at entry 36,593; after two years 38,822; after three 39,986 | 36593--39986 | INR a month | AM-IN-HAL",
"in-est-5 | Estimate, India, 5 years: 23,000 x 1.03^5 x 1.591 (airme:in-hal, indpay:in-ida), if the post is extended (avion:in-hyd) | 42421 | INR a month | AM-IN-HAL",
"in-est-10 | Estimate, India, 10 years: 23,000 x 1.03^10 x 1.591 (airme:in-hal, indpay:in-ida), an assumption beyond the posts of the notice | 49178 | INR a month | AM-IN-HAL"]
id=id_veh(prefix,R,5399405.69,"avion:id-tng","Minimum wage of 2026 of the city of Tangerang, west of Jakarta, at entry; no scale of an airline or repair firm was found.",key="AV-ID-UMK")
sa=sa_w("d","a technician, assumed")
us=("49-2091","avionics technicians",49410,63900,82280,99110,113680)
uk=[]
for p,v,w in (("0",34205,"twentieth percentile"),("2-3",36353,"lower quarter"),("5",43042,"fortieth percentile"),("10",46052,"median")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: the {w} of full-time aircraft maintenance and related trades in 2025 (airme:uk-ashe), the same group as for the aircraft mechanic | {v} | GBP a year | UK-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"avion:uk-est-{p} airme:uk-ashe","Earnings survey of 2025, full-time aircraft maintenance and related trades, one group with the mechanics; the years are placed by assumption." if p=="0" else "",w))
_A="sources/ledger/aircraft-maintenance-engineer.md"
S=SS("IP-FR-MET","IP-BR-INB","UK-ASHE-T14")+[
("AM-IN-HAL","Hindustan Aeronautics Limited, notice LCA/HR/TBT/205/2026, 11 February 2026","https://hal-india.co.in/backend//wp-content/uploads/career/Diploma%20and%20ITI%20Bangalore%20Based%2011.02.2026_1770872064.pdf"),
("AM-UK-NCS","National Careers Service, Aerospace engineering technician","https://nationalcareers.service.gov.uk/job-profiles/aerospace-engineering-technician"),
("AM-NL-KLM","KLM ground staff agreement 2025--2027 (as read for `airme`)",_A),
("AV-ES-AEN","BOE-A-2024-1847, first agreement of Air Nostrum Engineering","https://www.boe.es/boe/dias/2024/01/31/pdfs/BOE-A-2024-1847.pdf"),
("AV-ES-RD","BOE, Real Decreto 1448/2018, Técnico Superior en mantenimiento de sistemas electrónicos y aviónicos en aeronaves","https://www.boe.es/eli/es/rd/2018/12/14/1448"),
("AV-IN-HYD","Hindustan Aeronautics Limited, Avionics Division Hyderabad, notice HAL/HD/HR/TM/TBE/2024/02, 7 November 2024","https://hal-india.co.in/backend/wp-content/uploads/career/TBO%20NOTIFICATION%2007.11.2024_1730975399.pdf"),
("AV-ID-UMK","Governor of Banten, decree 703 of 2025, minimum wages of the districts and cities 2026","https://ppid.bantenprov.go.id/storage/document/kepgub-banten-upah-minimum-kabupaten-dan-kota-tahun-2026-202512241557.pdf"),
("AV-US-ONET","O*NET OnLine, Avionics Technicians 49-2091.00","https://www.onetonline.org/link/details/49-2091.00"),
("AV-EU-EASA","European Union Aviation Safety Agency, questions and answers on Part-66","https://www.easa.europa.eu/en/the-agency/faqs/part-66"),
]
R+=[
"fr-place | France: classes 5 to 6 of the metalworking agreement at entry, 7 after two to three years, 8 at five, 9 at ten, assumed by this book | 5--9 | classes | IP-FR-MET",
"nl-place | Netherlands: group G of the airline's scales at entry, H after two to three years, I at five, K at ten, assumed by this book | G--K | groups | AM-NL-KLM",
"es-aen | Spain, maintenance company of a regional airline, yearly total for 2025, fixed allowances included: assistants 2 and 1 22,982.37 and 25,191.76; next grade 29,076.43; third-class craftsmen C, B, A 32,705.08; 35,356.83; 38,009.44; second-class C, B, A 41,739.10; 44,733.53; 47,728.26; first-class A 56,798.82 | 22982.37--56798.82 | EUR a year | AV-ES-AEN",
"es-place | Spain, same agreement: assistants stay two years in a grade or move up with a licence; three years in most grades of the craftsmen; third class C goes with an A licence, B with a B licence; at most 1,744 hours a year; the years in the table are assumed | 2--3 / 1744 | years / hours | AV-ES-AEN",
"es-title | Spain, title Técnico Superior en mantenimiento de sistemas electrónicos y aviónicos en aeronaves: 2,540 hours; upkeep of electrical, electronic and avionic systems on the line, in the hangar and in the workshop, and line work on engines, airframe and mechanical systems; posts for avionics, adjusting electrical and electronic equipment, line maintenance, flight simulators, assembly | 2540 | hours | AV-ES-RD",
"in-hyd | India, avionics division of the public aircraft maker, November 2024: 35 of 57 posts for diploma technicians in electronics, 14 of them at customers' air bases; four years, may be extended; a test of 160 questions, 100 of them on the subject | 35 / 57 / 160 | posts / posts / questions | AV-IN-HYD",
"eu-b2 | European Union: B2 licence for work on avionic and electrical systems, with simple mechanical tasks; B2L limited to the systems named on the licence: communication and navigation, instruments, autopilot, surveillance, airframe systems | 5 | groups of systems | AV-EU-EASA",
"id-tng | Indonesia, city of Tangerang, minimum wage of 2026 | 5399405.69 | IDR a month | AV-ID-UMK",
"us-tasks | United States, avionics technicians: test and trace faults in instruments with circuit testers, oscilloscopes and voltmeters; adjust, repair or replace parts with hand tools and soldering irons; plan and install systems after wiring diagrams; connect radios and instruments; assemble switches, controls and junction boxes; run ground tests of flight systems; read flight-test data; design changes on the computer; build prototypes; work on drones; keep records | 11 | tasks | AV-US-ONET",
"us-ctx | United States, same group: constant contact with others 69 %; hands busy almost all the time 66 %; contaminants daily 64 %; indoors with climate control daily 62 %; exactness extremely important 61 %; talks with colleagues daily 58 %; a lot of freedom to decide 45 %; indoors without climate control daily 40 %; noise daily 34 %; an error would be extremely serious 32 %; dangerous conditions daily 31 %; time pressure daily 20 % | 69 / 66 / 64 / 62 / 61 / 58 / 45 / 40 / 34 / 32 / 31 / 20 | % of answers | AV-US-ONET",
"us-team | United States, same group: coordinate their work with engineers, technicians and other maintenance staff | 1 | task | AV-US-ONET",
"es-profit | Spain, same agreement: third-class craftsmen of level A who certify with a B1 or B2 licence move to second class C after three years, if the company made a net profit after tax the year before | 3 | years | AV-ES-AEN",
"us-edu | United States, same group, asked what a new hire needs: certificate after high school 50 %, high-school diploma 18 %, two-year degree 16 %; training in vocational schools, at work or for an associate degree | 50 / 18 / 16 | % of answers | AV-US-ONET",
"us-ctx2 | United States, same group: cramped or awkward positions daily 20 %; outdoors in all weather at least weekly 30 % | 20 / 30 | % of answers | AV-US-ONET",
"us-emp | United States: 19,800 employees in 2025, expected to grow by 7 % or more by 2035; 1,700 openings a year | 19800 / 7 / 1700 | employees / % / openings | AV-US-ONET",
]
