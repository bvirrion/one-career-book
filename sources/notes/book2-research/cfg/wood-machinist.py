import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="wood-machinist"; prefix="woodmac"; title="Wood machinist"
intro="""Pay: agreements in four countries, a public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("627D","Ouvriers qualifiés de scierie, de la menuiserie industrielle et de l'ameublement")
nl=nl_ibm((("c",1,1),("c",3,4),("d",4,6),("e",5,7)),"woodmac:nl-place","Interior-fitting and furniture agreement, July 2026: wood machine operator A, B, then wood machinist, groups C to E, a step a year, the moves assumed; 8.33\\,\\% holiday allowance on top.")
es=es_wood("rio",(("VI","VI"),("V","V"),("V","IV"),("IV","IV")),"woodmac:es-place","Agreement of the wood industries of La Rioja, 2026: machine helper, planer hand or second-class sawyer, then first-class sawyer or spindle-moulder hand, the years assumed.")
pt=pt_cct(((928,940,"pre-craftsman to second class"),(940,949,"machine posts, second to first class"),(949,983,"first class of machine posts to wood machinist"),(983,983,"first-class wood machinist")),"woodmac:pt-place","Construction agreement, minimum pay from 31 July 2026, wood machine posts; the years are assumed; 14 payments.")
br=br_post("woodmac",R,1951.80,2640.80,"indpay:br-sc-mad","Pay notice of the Chapecó region, January 2026, wood industry: from the floor of a helper to that of a sawyer or machine operator; 13 payments.","a sawyer or machine operator")
globals()["in"]=in_asi()
id=id_sector("woodmac",R,2756501,3701709,"indpay:id-jt-dist","indpay:id-jt-dist","From the 2026 minimum wage of Jepara to that of the city of Semarang, both in Central Java.")
sa=sa_w("c","assistant technicians, a group that includes factory workers")
us=("51-7042","Woodworking Machine Setters, Operators, and Tenders, Except Sawing",32110,37100,43380,48720,56830)
uk=("8131","Paper and wood machine operatives")
S=SS("IP-NL-IBM","IP-ES-RIOJA","IP-PT-CCT37","IP-BR-CHAP","IP-ID-JT","IP-IN-ASI","UK-ASHE-T14")+[
("US-ONET-WM","O*NET OnLine, Woodworking Machine Setters, Operators, and Tenders, Except Sawing 51-7042.00","https://www.onetonline.org/link/details/51-7042.00"),
("UK-NCS-WM","National Careers Service, job profile Wood machinist","https://nationalcareers.service.gov.uk/job-profiles/wood-machinist"),
("UK-ST0531","Skills England, apprenticeship standard ST0531 Wood product manufacturing operative","https://skillsengland.education.gov.uk/apprenticeships/st0531-v1-0"),
("UK-HSE-L114","Health and Safety Executive, Safe use of woodworking machinery, Approved Code of Practice L114","https://books.hse.gov.uk/gempdf/L114.pdf"),
("UK-HSE-WF","Health and Safety Executive, Woodworking: frequently asked questions","https://www.hse.gov.uk/woodworking/faqs.htm"),
("UK-HSE-WS","Health and Safety Executive, Woodworking: sawmilling","https://www.hse.gov.uk/woodworking/sawmills.htm"),
("UK-HSE-WN","Health and Safety Executive, Woodworking: noise","https://www.hse.gov.uk/woodworking/noise.htm"),
("UK-HSE-WD","Health and Safety Executive, Woodworking: wood dust","https://www.hse.gov.uk/woodworking/wooddust.htm"),
]
R+=[
"nl-place | Netherlands, wood machine operator: group C (operator A) at entry and after two to three years, D (operator B) at five, E (wood machinist) at ten, the years assumed by this book | 3 | groups | IP-NL-IBM",
"es-place | Spain, La Rioja: machine helper at entry, planer hand or second-class sawyer after two to three years, up to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-RIOJA",
"pt-place | Portugal, wood machine posts: pre-craftsman or second class at entry, second to first class after two to three years, first class or wood machinist at five, first-class wood machinist at ten, the years assumed by this book | 4 | classes | IP-PT-CCT37",
"us-tasks | United States, woodworking machine operators: set up, program and run drill presses, lathes, shapers, routers, sanders and planers; make trial cuts; watch and correct the machine; examine the stock for flaws; fit and adjust blades, cutterheads, boring bits and sanding belts; check the finished parts with hands, rules and gauges | 6 | tasks | US-ONET-WM",
"us-jobs | United States, woodworking machine operators except sawing, employees in 2025; openings a year on average 5,300; the number of jobs is projected to fall until 2035 | 60900 | jobs | US-ONET-WM",
"us-dust | United States, woodworking machine operators exposed to contaminants every day | 99 | % | US-ONET-WM",
"us-noise | United States, woodworking machine operators exposed to disturbing noise every day | 87 | % | US-ONET-WM",
"us-hazard | United States, woodworking machine operators exposed to hazardous equipment every day | 86 | % | US-ONET-WM",
"us-stand | United States, woodworking machine operators who stand almost all the time | 88 | % | US-ONET-WM",
"us-repeat | United States, woodworking machine operators who make the same movements almost all the time | 67 | % | US-ONET-WM",
"us-hot | United States, woodworking machine operators whose hall is not climate-controlled, every day | 92 | % | US-ONET-WM",
"us-week | United States, woodworking machine operators whose usual week is 40 hours 58, more than 40 hours 37 | 58 / 37 | % | US-ONET-WM",
"us-press | United States, woodworking machine operators under time pressure every day | 49 | % | US-ONET-WM",
"us-entry | United States, woodworking machine operators: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-WM",
"uk-tasks | United Kingdom, wood machinist: follows technical drawings, works out amount and type of timber, measures and marks out, cuts and shapes with saws, planes and routers, runs CNC equipment, checks quality; workshop or sawmill, dusty, physical and noisy | 6 | tasks | UK-NCS-WM",
"uk-ncs | United Kingdom, wood machinist, starter to experienced pay | 23000--31000 | GBP a year | UK-NCS-WM",
"uk-hours | United Kingdom, wood machinist, typical week; evenings, weekends or shifts possible | 40--43 | hours a week | UK-NCS-WM",
"uk-app | United Kingdom, level 2 apprenticeships, among them wood machinist and wood product manufacturing operative, around 2 years; some GCSEs usually asked | 2 | years | UK-NCS-WM",
"uk-assist | United Kingdom, a person can start as labourer in construction or assistant in a wood products or furniture firm, then specialise in machining after on-the-job training | 1 | rule | UK-NCS-WM",
"uk-next | United Kingdom, wood machinist: with experience workshop supervisor or manager; furniture making, shopfitting, kitchen and bathroom installation | 5 | posts | UK-NCS-WM",
"uk-prod | England, wood product manufacturing: roof components, windows, doors, staircases and other timber products in large, repetitive series; job titles machinist, CNC operative, finishing operative, assembler | 4 | titles | UK-ST0531",
"uk-app-emp | England, employers that wrote the standard, among others: Arbor Forest Products, Barnsdale Windows, Cotswold Manufacturing, Neville Joinery, Patchett Joinery, Stairways | 6 | employers | UK-ST0531",
"uk-acc | United Kingdom, woodworking has one of the highest accident rates in manufacturing; contact with moving machine parts keeps the major injury rate above the average of manufacturing; working against the grain can cause kickback of the piece | 1 | rule | UK-HSE-L114",
"uk-cut | United Kingdom, of 125 accidents investigated on machines that shape wood on several sides, access to the running cutters was necessary in only 17; most could have been prevented if the cutters had stopped first | 17 of 125 | accidents | UK-HSE-WF",
"uk-saw | United Kingdom, sawmilling: major injury rate more than two and a half times that of general manufacturing | 2.5 | times | UK-HSE-WS",
"uk-db | United Kingdom, noise of woodworking machines: vertical spindle moulder about 100 decibels, thicknesser 104, multi-cutter moulder 105; controls are required from 85 | 100--105 | dB | UK-HSE-WN",
"uk-lev | United Kingdom, dust extraction at woodworking machines is required, with an examination at least every 14 months; hardwood dust can cause cancer of the nose | 14 | months | UK-HSE-WD",
"uk-young | United Kingdom, high-risk woodworking machines are not for people under 18 without the necessary competence and maturity, training included; work for training is allowed under proper supervision | 18 | years | UK-HSE-L114",
"uk-comp | United Kingdom, employers have to satisfy themselves that trained workers can demonstrate competence in the work expected of them; training is given for the class and type of machine | 1 | rule | UK-HSE-L114",
]
R+=[
"uk-dutymore | England, wood product manufacturing operative: finds defects of materials and machines before and during the run, sands and positions parts, joins them with fixings and adhesives, applies stains, sealers and paints, fits hardware and glass, corrects faults, packs and stores | 7 | duties | UK-ST0531",
"uk-know | England, wood product manufacturing operative: knows kinds of wood and boards such as MDF and plywood, sanding grits and their order, adhesives, CNC programs and their tools, start-up and shut-down of machines, reuse and recycling of waste | 6 | subjects | UK-ST0531",
"uk-mach18 | United Kingdom, high-risk woodworking machines: every hand-fed machine, and however they are fed saws with a circular blade or band, planers used for surfacing and vertical spindle moulders | 4 | kinds of machine | UK-HSE-L114",
"us-team | United States, woodworking machine operators for whom work in a team is extremely important | 46 | % | US-ONET-WM",
"us-temp | United States, woodworking machine operators exposed to very hot or cold temperatures every day 25, at least once a week 33 | 25 / 33 | % | US-ONET-WM",
"us-bend | United States, woodworking machine operators who bend or twist the body almost all the time | 47 | % | US-ONET-WM",
"us-auto | United States, woodworking machine operators whose job is slightly automated 48, not at all 24 | 48 / 24 | % | US-ONET-WM",
"us-exact | United States, woodworking machine operators for whom exactness is extremely important | 55 | % | US-ONET-WM",
"us-sched | United States, woodworking machine operators with a regular schedule | 91 | % | US-ONET-WM",
"us-ppe | United States, woodworking machine operators who wear ordinary protective equipment every day | 79 | % | US-ONET-WM",
"us-resp | United States, woodworking machine operators with very high responsibility for the safety of other workers | 37 | % | US-ONET-WM",
]
S+=[
('FR-RNCP37304', 'France compétences, RNCP37304, CAP Conducteur-opérateur de scierie', 'https://www.francecompetences.fr/recherche/rncp/37304/'),
('FR-RNCP37308', 'France compétences, RNCP37308, bac pro Technicien de fabrication bois et matériaux associés', 'https://www.francecompetences.fr/recherche/rncp/37308/'),
('FR-MFB-CS', 'Métiers Forêt Bois, CAP Conducteur-opérateur de scierie', 'https://www.metiers-foret-bois.org/diplomes/cap-conducteur-operateur-de-scierie'),
('FR-MFB-TF', 'Métiers Forêt Bois, bac pro Technicien de fabrication bois et matériaux associés', 'https://www.metiers-foret-bois.org/diplomes/bac-pro-technicien-de-fabrication-bois-et-materiaux-associes'),
('FR-CIDJ-PS', 'CIDJ, Conducteur de portique de scierie', 'https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-portique-de-scierie'),
('FR-AGRESTE', 'Agreste, Récolte de bois et production de sciages en 2023 (Chiffres et données, January 2025), table of firms by region', 'https://agreste.agriculture.gouv.fr/agreste-web/download/publication/publie/Chd2501/cd2025-1_BoisSciages2023.pdf'),
]
R+=[
'fr-job | France, CAP conducteur-opérateur de scierie: chooses the logs by the order, marks the cuts so as to get the most out of the log, removes foreign bodies, cross-cuts and debarks; mounts and sets the saws, saws within the time given; dries, treats, sorts and stacks; resharpens tools, first-level maintenance | 8 | activities | FR-RNCP37304',
"fr-cabin | France, crane operator of a sawmill: unloads the logs, stores them by species, diameter and length, feeds the machines by the day's instructions, alone in the cabin; exposed to dust; has to hold the CACES for overhead and gantry cranes; a beginner has the minimum wage (minw:fr-smic); next post head of the log yard | 1 | description | FR-CIDJ-PS",
'fr-mills | France, 2023: firms with a sawmill, 298 of them in Auvergne-Rhône-Alpes, 197 in Nouvelle-Aquitaine, 173 in Grand Est, 160 in Bourgogne-Franche-Comté | 1162 | firms | FR-AGRESTE',
'fr-cap | France, CAP conducteur-opérateur de scierie, after lower secondary; five schools in the whole country; next step the bac pro technicien de scierie | 2 | years | FR-MFB-CS',
'fr-bac | France, bac pro technicien de fabrication bois et matériaux associés: 3 years after lower secondary, 2 after a CAP of the same field; 44 schools in the whole country, 38 of them full-time, 21 with apprentices | 2--3 | years | FR-MFB-TF',
'fr-next | France, same bac pro: workshop technician for small and medium series; follows and checks the production, may take responsibility in a team; one job named is sawmill manager | 1 | description | FR-RNCP37308',
]
