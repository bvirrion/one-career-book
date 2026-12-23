import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="millwright"; prefix="milwrt"; title="Millwright"
intro="""Pay: INSEE pay bands for 628A (France); CBS machine fitters 0744 (Netherlands); metal agreements (Madrid region, Portugal); Nuclep (Brazil); Mazagon Dock (India, whose notice of 2023 names the millwright mechanic); Jakarta minimum wage;
Saudi class B; national wages of occupation 49-9044 (United States); engineering construction agreement (United Kingdom). The Hanford and Carpenters' rates are printed in the text only.
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `gaseng`, `indmaint` (routes of maintenance mechanics), `boilm`, `bls`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("628A","skilled mechanics who maintain industrial equipment")
nl=nl_mt("e",(3002,3111,3154,3263,3411),"milwrt:nl-place","group E")  # 2026-12-23: same agreement as chapters 39 and 41; the survey stays in the text
es=es_met([(7,6),(5,5),(5,5),(4,4)],"milwrt:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(7,7)],"milwrt:pt-place")
br=br_nuc(("A","D","F","H"),"milwrt:br-place")
globals()["in"]=grow3("milwrt",R,"in",27047,"milwrt:in-mdl milwrt:in-mdl-scale indpay:in-ida","India","INR a month","IN-MDL-RTI",("month",12,2026),"First step of the grade of the millwright mechanic at the public shipyard Mazagon Dock (notice of 2023), basic pay with 59.1\\,\\% dearness allowance; one more year of shipyard work is asked.")
id=id_min()
sa=sa_w("b","a skilled trade, assumed")
us=("49-9044","millwrights",46290,56390,65700,81500,93600)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=uk_naeci([(4,4),(4,5),(5,5),(5,6)],"indpay:uk-naeci-grades milwrt:uk-place")
S=SS("IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP","NL-CBS-86355","IP-US-FWS","IP-UK-NAECIB","IP-US-HAN","IP-NL-MT")+[
("FR-RNCP-39083","France compétences, TP Monteur qualifié d'équipements industriels, RNCP39083","https://www.francecompetences.fr/recherche/rncp/39083/"),
("FR-AFPA-MEI","Afpa, Monteur qualifié d'équipements industriels","https://www.afpa.fr/formation-qualifiante/monteur-qualifie-d-equipements-industriels-1"),
("NL-KM-SOW","KiesMBO, Eerste monteur service en onderhoud werktuigbouw (as read for `indmaint`)","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-service-en-onderhoud-werktuigbouw"),
("BR-SENAI-MMEI","SENAI São Paulo, Montador de Máquinas e Equipamentos Industriais","https://www.sp.senai.br/curso/montador-de-maquinas-e-equipamentos-industriais/109820"),
("IN-MDL-23","Mazagon Dock Shipbuilders, advertisement MDL/HR-TA-CC-MP/97/2023, August 2023","https://mazagondock.in/app/writereaddata/career/Advertisement_Ref_NoMDL_HR-TA-CC-MP_97_2023_RECRUITMENT_OF_NON-EXECUTIVES_ON_FIX_TERM_CONTRACT_11082023_11-08-2023124121.pdf"),
("IN-MDL-RTI","Mazagon Dock Shipbuilders, monthly remuneration (right to information)","https://mazagondock.in/images/pdf/RTI/Updated%20Monthly%20remuneration.pdf"),
("US-NY-MW","New York State Department of Labor, training outline Millwright, updated April 2022","https://dol.ny.gov/millwright-time"),
("US-OR-MW","Oregon Bureau of Labor and Industries, standards of the Western States Carpenters Training Fund, Millwright, MA 1057, October 2025","https://www.oregon.gov/boli/apprenticeship/Standards/1057_0335.0.pdf"),
("US-OPM-5352","Office of Personnel Management, federal wage system standard 5352, Industrial Equipment Mechanic, November 1980","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5300/fws5352.pdf"),
("US-ONET-MW","O*NET OnLine, Millwrights 49-9044.00","https://www.onetonline.org/link/details/49-9044.00"),
("UK-ECITB-MF","ECITB, level 3 diploma in installing engineering construction plant and systems, mechanical fitting","https://www.ecitb.org.uk/qualifications/level-3-diploma-installing-engineering-construction-plant-systems-rqf-mechanical-fitting/"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: the millwright placed in group E, like the maintenance technician, assumed by this book | E | group | IP-NL-MT",
"nl-cbs | Netherlands, 2025, hourly pay of machine fitters (BRC 0744): P25 20.9, median 25.7, P75 30.7 | 20.9--30.7 | EUR an hour | NL-CBS-86355",
"nl-est-0 | Estimate, Netherlands, entry: the first quartile of machine fitters (milwrt:nl-cbs), 1,976 hours a year | 20.90 | EUR an hour | NL-CBS-86355",
"nl-est-2-3 | Estimate, Netherlands, 2--3 years: half-way from the first quartile to the median (milwrt:nl-cbs): (20.9 + 25.7) / 2 | 23.30 | EUR an hour | NL-CBS-86355",
"nl-est-5 | Estimate, Netherlands, 5 years: the median (milwrt:nl-cbs) | 25.70 | EUR an hour | NL-CBS-86355",
"nl-est-10 | Estimate, Netherlands, 10 years: the third quartile (milwrt:nl-cbs) | 30.70 | EUR an hour | NL-CBS-86355",
"es-place | Spain, Madrid metal agreement: groups 7 to 6 on entry, 5 from two years, 4 at ten, assumed by this book | 7--4 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: the millwright placed as a fitter, grade 9 on entry, 8 from two years, 7 from five; the years are assumed by this book | 9--7 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: the millwright placed in category A without experience, D at two years, F at five, H at ten, assumed by this book | A / D / F / H | categories | IP-BR-NUCP",
"us-place | United States: grade 8 on entry, grade 10 from two years, the steps by the waiting times, assumed by this book; the federal service has no job called millwright, and the industrial equipment mechanic stands for it | 8 / 10 | grades | IP-US-FWS",
"uk-place | United Kingdom, engineering construction agreement: grade 4 (craft) after the training, 4 to 5 from two years, 5 at five, 5 to 6 at ten; the years are assumed by this book | 4--6 | grades | IP-UK-NAECIB",
"fr-tp | France, title Monteur qualifié d'équipements industriels (RNCP39083, registered from 10 June 2024 to 9 June 2029), level 3: assembles, adapts and sets mechanical systems, special machines and prototypes from plans; fits pneumatic, hydraulic and electrical elements; takes part in the start-up; reports by word and in writing | 3 | level | FR-RNCP-39083",
"fr-site | France, same title: works in the workshop or at the customer's; travel in France or abroad from one day to several months; hours may run over at the start-up; follows the access rules of the site (work permit, fire permit) | 1 day to several months | duration | FR-RNCP-39083",
"fr-afpa | France, Afpa course for this title: about 6 months, 910 hours, with 3 weeks in a firm; three modules: frames and supports, mechanical assemblies, pneumatic, hydraulic and electrical equipment; a further course leads to maintenance technician (level 4) | 910 | hours | FR-AFPA-MEI",
"br-senai | Brazil, SENAI São Paulo, apprenticeship course for assemblers of industrial machines and equipment: 1,600 hours; mechanical, hydraulic, electrical and pneumatic systems | 1600 | hours | BR-SENAI-MMEI",
"in-mdl | India, Mazagon Dock, notice of August 2023: Millwright Mechanic, skilled grade I (IDA-V), 17,000 to 64,360 a month, 2 posts; national apprenticeship certificate as millwright mechanic or mechanic for machine tool maintenance, and one year in shipbuilding | 17000--64360 | INR a month | IN-MDL-23",
"in-mdl-scale | India, Mazagon Dock, list of monthly pay: ID-5, skilled grade I, 17,000 to 64,360; ID-6, skilled grade II, 18,000 to 68,120; ID-8 21,000 to 79,380; ID-9 Mistry 22,000 to 83,180; derived: 17,000 x 1.591 = 27,047 | 17000--83180 | INR a month | IN-MDL-RTI",
"us-ny | United States, New York State training outline for millwrights: 5,200 to 8,000 hours: general knowledge 325 to 500, machine components 1,000 to 1,700, installation 1,000 to 1,700, alignment 1,000 to 1,700, supplemental skills 975 to 1,500, one industry 900 | 5200--8000 | hours | US-NY-MW",
"us-ny2 | United States, same outline: unloading, unpacking and inspecting machines; choosing cables, ropes and chains; cranes; grouting; motors, bearings, seals, gearboxes, clearances; fastening to the foundation; conveyors, pumps, compressors, fans, turbines, generators; test run; alignment by dial, optical and wire methods; metal cutting, welding, scaffolding, taking machines apart | 20 | tasks | US-NY-MW",
"us-ny3 | United States, same outline, thermal expansion and blueprints among the general knowledge; industries: aerospace, cars, food, lumber, handling, mining, nuclear, petrochemical, power, pulp and paper; first aid, asbestos awareness | 10 | industries | US-NY-MW",
"us-or | United States, Western States Carpenters, Oregon: millwright apprenticeship 8,000 hours, about 80 hours of school in each of eight periods; age 18, high-school diploma or equivalent; no entry test; the employer may ask for a drug test and a background check | 8000 | hours | US-OR-MW",
"us-or-work | United States, same standards, work processes: about 900 hours of introduction (safety, names and care of tools, simple machine tools, materials, good order, some carpentry); erection and assembly of all machinery, moving installations, tightening of bolts, testing | 900 | hours | US-OR-MW",
"us-or-pay | United States, same standards: the average journey-level pay on 1 June 2026 was 61.57 dollars an hour; apprentices get 60 % of it in the first period, 95 % in the last | 61.57 | USD an hour | US-OR-MW",
"us-han | United States, Hanford site agreement, millwrights and machine erectors, an hour from 1 June 2026: journeyman 62.92; foreman 10 % more, general foreman 15 % more; benefits come on top | 62.92 | USD an hour | IP-US-HAN",
"us-5352 | United States, federal standard, industrial equipment mechanic: installs and repairs the machines that serve a plant; practical knowledge of mechanical, hydraulic and pneumatic systems; grades 8 and 10 | 8 / 10 | grades | US-OPM-5352",
"us-tasks | United States, millwrights: replace parts and adjust clearances; align machines with hoists, jacks, squares, micrometers, lasers or plumb bobs; insert shims; signal to the crane operator and align the unit to the centre line; grease and repair; assemble and install | 6 | tasks | US-ONET-MW",
"us-ctx | United States, millwrights: safety equipment every day 100 %; noise every day 77 %; exactness extremely important 91 %; error extremely serious 59 %; very high responsibility for the safety of others 73 %; time pressure every day 68 %; more than 40 hours a week 82 %; hands in use almost all the time 77 % | 100 / 77 / 91 / 59 / 73 / 68 / 82 / 77 | % of answers | US-ONET-MW",
"us-ctx2 | United States, millwrights: outdoors in all weather every day 45 %, and as many once a week or more; cramped space every day 27 %, once a week or more 55 %; high places every day 32 %; irregular schedule 50 %; teamwork extremely important 68 %; bending or twisting almost all the time 41 %; very hot or cold every day 41 % | 45 / 27 / 55 / 32 / 50 / 68 / 41 / 41 | % of answers | US-ONET-MW",
"us-emp | United States, millwrights: 40,700 employees in 2025; growth of 1 to 2 % to 2035; 3,200 openings a year; high-school diploma asked of a new hire 45 % | 40700 / 3200 | employees / openings | US-ONET-MW",
"uk-dip | United Kingdom, level 3 diploma in mechanical fitting for the engineering construction industry: 36 months or 1,749 hours on average, of which 1,138 with a trainer; no compulsory entry requirement; GCSE grade 5 in English and mathematics advised | 36 | months | UK-ECITB-MF",
]
