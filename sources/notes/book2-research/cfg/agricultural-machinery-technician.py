import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="agricultural-machinery-technician"; prefix="agmac"; title="Agricultural machinery technician"
intro="""Pay: agreement for farm, building and handling machinery, March 2026 (France); metal and engineering agreement, group E (Netherlands); metal agreement of the Madrid region, 2026 (Spain); agreement of a group of milk co-operatives that also repairs farm equipment (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry (India); minimum wage of the district of Cilacap (Indonesia); Saudi class C; 49-3041 (United States); legal minimum to the figure of the careers service (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634C','skilled mechanics who maintain and repair motor vehicles','Mécanicien réparateur machines agricoles')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("e",(3002,3111,3154,3263,3411),"agmac:nl-place","group E assumed")
es=es_met([(7,7),(6,6),(5,5),(4,4)],"")
_p="veh:pt-lac veh:pt-lacx elec:pt-14"
pt=[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14","The legal minimum of 2026 at entry; then the agreement of a group of milk co-operatives that also repairs farm equipment; the classes for the years are assumed; 14 payments.","the legal minimum"),(960,960,"month",14,2025,"A",_p,"","mechanic, second class"),(998,998,"month",14,2025,"A",_p,"","mechanic, first class"),(998,1006,"month",14,2025,"A",_p,"","mechanic, first class, to workshop chief")]
br=br_sma(prefix,R,4200,"a mechanic of light and heavy machines")
globals()["in"]=in_py(prefix,R,14970,15144,"fitter","bench fitter",note="Legal minimum of 2024 for the automobile workshops of Puducherry, taken for tractor workshops, before a cost-of-living allowance that is not counted.")
id=id_veh(prefix,R,2773184,"veh:id-cil","Minimum wage of 2026 of the district of Cilacap, Central Java, at entry.")
sa=sa_w("c","a skilled worker, assumed")
us=("49-3041","farm equipment mechanics and service technicians",37470,46450,56550,65580,78740)
uk=uk_ncs(prefix,R,41,38000,"AG-UK-NCS",("agmac:uk-hours","agmac:uk-hours"))
S=SS("VH-FR-SDLM","VH-ES-MQ","IP-NL-MT","IP-ES-MET","VH-PT-LAC","VH-BR-SMA","VH-IN-PY","VH-ID-JT")+[
("AG-UK-NCS","National Careers Service, Agricultural engineering technician","https://nationalcareers.service.gov.uk/job-profiles/agricultural-engineering-technician"),
("AG-US-ONET","O*NET OnLine, Farm Equipment Mechanics and Service Technicians 49-3041.00","https://www.onetonline.org/link/details/49-3041.00"),
("AG-UK-HSE","Health and Safety Executive, agriculture, contact with machinery","https://www.hse.gov.uk/agriculture/experience/machinery.htm"),
("AG-UK-HSEB","Health and Safety Executive, agriculture, maintenance of brakes","https://www.hse.gov.uk/agriculture/experience/maintenance-brakes.htm"),
("AG-IN-DGT","DGT, India, Mechanic Agricultural Machinery, curriculum","https://dgt.gov.in/sites/default/files/2026-09/Mech_Agricultural_Machinery_CTS3.0_NSQF-4.pdf"),
("AG-IN-DGTT","DGT, India, Mechanic Tractor, curriculum","https://dgt.gov.in/sites/default/files/2026-09/Mechanic_Tractor_CTS3.0_NSQF-3.5.pdf"),
("AG-BR-FIC","Ministério da Educação, Guia Pronatec de Cursos FIC, 3rd edition, copy of the Instituto Federal Fluminense","https://portal2015.iff.edu.br/reitoria/arquivo/arquivos-2016/guia-pronatec-de-cursos-fic-3a-edicao-portaria-mec-899-2013.pdf"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: a farm machinery technician placed in group E, assumed by this book | E | group | IP-NL-MT",
"uk-hours | United Kingdom, agricultural engineering technician: 40 to 42 hours a week, variable; evenings, weekends and bank holidays on shifts; longer hours in peak farming times; 24,000 for starters, 38,000 for experienced workers | 40--42 | hours a week | AG-UK-NCS",
"uk-route | United Kingdom, same page: apprenticeship as land-based engineer (level 2, some GCSEs) or land-based service engineering technician (level 3, 5 GCSEs including English and mathematics), around 2 years, with a maker, a repair firm or a farming college; college courses; foundation degree with 1 or 2 A levels; a full driving licence is required | 2 | years | AG-UK-NCS",
"uk-tasks | United Kingdom, same page: scheduled maintenance and repairs on site or in a workshop; call-outs to breakdowns; diagnostic tools; installs and shows new and used machines to customers; records; guides trainees; helps engineers to develop new products | 7 | tasks | AG-UK-NCS",
"uk-field | United Kingdom, same page: also machines for forestry, landscaping, leisure grounds and horticulture; work in an office, a workshop or on a farm, physically demanding, outdoors in all weathers | 4 | fields | AG-UK-NCS",
"uk-next | United Kingdom, same page: senior technician, workshop manager, agricultural engineer after more study, sales, business management, inspection, self-employed contractor, trainer | 8 | moves | AG-UK-NCS",
"us-ctx | United States, farm equipment mechanics: protective equipment daily 92 %; hands busy almost all the time 79 %; contaminants daily 70 %; noise daily 57 %; indoors without climate control daily 49 %; dangerous equipment daily 47 %; bending almost all the time 43 %; cramped positions daily 41 %; open vehicle or machine daily 39 %; time pressure daily 28 %; outdoors daily 23 % | 92 / 79 / 70 / 57 / 49 / 47 / 43 / 41 / 39 / 28 / 23 | % of answers | AG-US-ONET",
"us-cont | United States, same group: constant contact with other people 63 %; exactness extremely important 59 %; decides something every day 67 % | 63 / 59 / 67 | % of answers | AG-US-ONET",
"us-tasks | United States, same group: overhaul tractors, harvesters and irrigation systems; listen to machines, read reports and talk with customers; replace parts with machine tools and welding equipment; test wiring; drive a truck with tools to large machines; make new metal parts; straighten sheet metal; write bills from the time and parts used | 8 | tasks | AG-US-ONET",
"us-emp | United States: 41,900 employees in 2025, expected to grow by 7 % or more by 2035; 3,700 openings a year | 41900 / 7 / 3700 | employees / % / openings | AG-US-ONET",
"uk-hse | United Kingdom, farming, over one year: six people were killed after contact with unguarded machinery, or when they tried to clear a blockage or work on a machine that was still running; the cases listed include arms lost or broken in drive shafts, conveyors and harvesters | 6 | deaths | AG-UK-HSE",
"uk-hsec | United Kingdom, same page, cases: a worker of 19 injured while clearing a blockage in a harvester that stood still; a contractor who lost an arm when his clothes were caught on an unguarded drive shaft; two farm workers killed by a rope winding machine on a tractor, with a lack of training and of risk assessment | 3 | cases | AG-UK-HSE",
"uk-hseb | United Kingdom, a fatal accident with a telescopic handler: the brakes had just been serviced, but one brake pipe had been left unconnected; the owners were fined | 1 | case | AG-UK-HSEB",
"in-iti | India, trade Mechanic Agricultural Machinery: 2 years; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 24 | years / trainees | AG-IN-DGT",
"in-cont | India, same curriculum: first year sheet metal, electricity, welding, hydraulics, tractor engine, clutch, gearbox, steering, power take-off, wheels, brakes, power tillers; second year ploughs, harrows, laser levellers, seed drills, planters, pumps, irrigation valves, sprayers, reapers, threshers, combine harvesters, mowers | 2 | years | AG-IN-DGT",
"in-trac | India, trade Mechanic Tractor: 1 year, 1,200 hours and 150 hours at work; 20 to a class | 1 / 1200 / 150 / 20 | years / hours / hours at work / trainees | AG-IN-DGTT",
"br-fic | Brazil, federal short-course guide: Mecânico de Máquinas Agrícolas, length of the course; upkeep and repair of mechanical, hydraulic, pneumatic and cooling systems of farm machines; second stage of primary school, not necessarily completed | 160 | hours | AG-BR-FIC",
"es-elec | Spain, title for machinery, outlook written into the decree: electronic and computer parts will govern the systems of the machines and in many cases replace mechanical ones | 1 | statement | VH-ES-MQ",
]
