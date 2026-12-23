import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="cabinetmaker-and-furniture-maker"; prefix="cabin"; title="Cabinetmaker and furniture maker"
intro="""Pay: agreements in four countries, public scales in India and Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("627D","Ouvriers qualifiés de scierie, de la menuiserie industrielle et de l'ameublement")
nl=nl_ibm((("b",1,1),("c",2,3),("d",4,5),("e",5,7)),"cabin:nl-place","Interior-fitting and furniture agreement, July 2026: furniture maker A to D, groups B to E, a step a year, the moves assumed; 8.33\\,\\% holiday allowance on top.")
es=es_wood("mur",(("VI","VI"),("V","V"),("IV","IV"),("IV","IV")),"cabin:es-place","Carpentry, cabinetmaking and upholstery agreement of Murcia, 2026: helper, second-class, then first-class craftsman, the years assumed; attendance bonus on top.")
pt=pt_cct(((928,949,"pre-craftsman to second class"),(949,983,"second to first class"),(983,983,"first class"),(983,1014,"first class to carver")),"cabin:pt-place","Construction agreement, minimum pay from 31 July 2026, cabinetmaker; the years are assumed; 14 payments.")
br=br_pr("cabin",R,"Furniture convention of the state of Paraná, May 2026, floors by level; the years are assumed; 13 payments.")
globals()["in"]=in_matrix(2,"indpay:in-vitm","Carpenter (Technician A) of a central government museum, pay level 2, a cell a year, dearness allowance of 63\\,\\% added; private workshops are not covered.")
id=id_sector("cabin",R,2756501,2756501,"indpay:id-jt-dist","indpay:id-jt-dist","The 2026 minimum wage of the Jepara district, Central Java.")
sa=sa_w("b","craftsmen")
us=("51-7011","Cabinetmakers and Bench Carpenters",35650,38830,46680,55760,63720)
uk=("5442","Furniture makers and other craft woodworkers")
S=SS("IP-NL-IBM","IP-ES-MUR","IP-PT-CCT37","IP-BR-SIMOV","IP-ID-JT","IP-IN-7CPC","IP-IN-PIB-DA","IP-IN-VITM","UK-ASHE-T14")+[
("US-ONET-CA","O*NET OnLine, Cabinetmakers and Bench Carpenters 51-7011.00","https://www.onetonline.org/link/details/51-7011.00"),
("UK-ST0639","Skills England, apprenticeship standard ST0639 Bespoke furniture maker","https://skillsengland.education.gov.uk/apprenticeships/st0639-v1-1"),
("UK-NCS-FM","National Careers Service, job profile Furniture maker","https://nationalcareers.service.gov.uk/job-profiles/furniture-maker"),
("UK-HSE-WD","Health and Safety Executive, Woodworking: wood dust","https://www.hse.gov.uk/woodworking/wooddust.htm"),
("UK-HSE-WN","Health and Safety Executive, Woodworking: noise","https://www.hse.gov.uk/woodworking/noise.htm"),
("FR-BOULLE","Lycée des métiers de l'ameublement (École Boulle), CAP ébénisterie en 2 ans, March 2026","https://ecole-boulle.org/site/assets/files/1097/cap_2_ans_ebeniste_formation_2026.pdf"),
("FR-ISF","Institut pour les savoir-faire français, job sheet Ébéniste","https://www.institut-savoirfaire.fr/les-metiers-dart/ameublement-et-decoration/ebeniste"),
]
R+=[
"nl-place | Netherlands, furniture maker: group B at entry, C after two to three years, D at five, E (working foreman) at ten, the years assumed by this book | 4 | groups | IP-NL-IBM",
"es-place | Spain, Murcia: helper at entry, second-class craftsman after two to three years, first class from five, the years assumed by this book | 3 | classes | IP-ES-MUR",
"pt-place | Portugal, cabinetmaker: pre-craftsman or second class at entry, second to first class after two to three years, first class from five, up to the pay of a carver at ten, the years assumed by this book | 3 | classes | IP-PT-CCT37",
"us-tasks | United States, cabinetmakers: measure and mark parts from drawings; cut timber, shape and trim joints with planes, chisels and files; set up and run saws, jointers, mortisers, tenoners, moulders or shapers; match materials for colour, grain and texture; sand and scrape surfaces and joints; check sizes and fit | 6 | tasks | US-ONET-CA",
"us-jobs | United States, cabinetmakers and bench carpenters, employees in 2025; openings a year on average 6,900; the number of jobs is projected to fall until 2035 | 81800 | jobs | US-ONET-CA",
"us-stand | United States, cabinetmakers who stand almost all the time | 99 | % | US-ONET-CA",
"us-hands | United States, cabinetmakers who use their hands almost all the time | 95 | % | US-ONET-CA",
"us-exact | United States, cabinetmakers for whom exactness is extremely important | 54 | % | US-ONET-CA",
"us-ppe | United States, cabinetmakers who wear ordinary protective equipment every day | 65 | % | US-ONET-CA",
"us-cuts | United States, cabinetmakers exposed to minor cuts, burns or stings every day | 40 | % | US-ONET-CA",
"us-week | United States, cabinetmakers whose usual week is more than 40 hours | 27 | % | US-ONET-CA",
"us-auto | United States, cabinetmakers whose job is not automated at all 68, moderately automated 30 | 68 / 30 | % | US-ONET-CA",
"us-entry | United States, cabinetmakers: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-CA",
"uk-job | England, bespoke furniture maker: makes and assembles single pieces to a customer's wishes, tables, chairs, cabinets, office furniture, kitchens, bedrooms, in wood, metal, glass, plastics and fabric; reads and challenges designs; machines and hand tools; prototypes, jigs and templates; design meetings on feasibility and cost; alone or in small teams, small craft workshops or larger factories; mentors apprentices | 1 | description | UK-ST0639",
"uk-duties | England, bespoke furniture maker: works out a schedule, makes components, sets up machines, assembles, checks quality, finishes | 6 | duties | UK-ST0639",
"uk-app | England, bespoke furniture maker apprenticeship, level 3, duration | 24 | months | UK-ST0639",
"uk-app-emp | England, employers that wrote the standard, among others: Senator, Simpsons of Greenfield Mill, Mascari, Harrison Spinks, Hypnos, Burbidge, DFS, Mills and Scott | 8 | employers | UK-ST0639",
"uk-app-ent | United Kingdom, advanced (level 3) apprenticeship: usually five GCSEs at grades 9 to 4 or equivalent, English and maths included; level 2 apprenticeships ask for some GCSEs | 5 | GCSEs | UK-NCS-FM",
"uk-ncs | United Kingdom, furniture maker, starter to experienced pay | 23000--32000 | GBP a year | UK-NCS-FM",
"uk-hours | United Kingdom, furniture maker, typical week; evenings, weekends or shifts possible | 40--44 | hours a week | UK-NCS-FM",
"uk-next | United Kingdom, furniture maker: with experience workshop supervisor or quality control manager; with training furniture or interior design, restoration of antiques; in larger firms estimating, buying, marketing, training; own business in bespoke pieces | 7 | posts | UK-NCS-FM",
"uk-dust | United Kingdom, wood dust: carpenters and joiners are four times more likely to get asthma than other workers; hardwood dust can cause cancer, of the nose in particular; exposure limits over eight hours 3 mg/m3 for hardwood, 5 for softwood; extraction at the machines is required | 4 | times | UK-HSE-WD",
"uk-noise | United Kingdom, most woodworking shops are likely to exceed the upper action value of 85 decibels | 85 | dB | UK-HSE-WN",
"fr-boulle | France, École Boulle site, CAP ébénisterie: some 30 hours a week, 12 weeks in firms over two years; places through Affelnet for pupils of the academies of Paris, Créteil and Versailles only; a favourable motivation interview after a short trial placement gives an advantage | 12 | weeks | FR-BOULLE",
"fr-firms | France, furniture making, 2021: firms, of which 96 % with fewer than 10 employees; 40,127 employees | 12449 | firms | FR-ISF",
"fr-shift | France, the cabinetmaker now makes more fitted pieces than whole rooms of furniture | 1 | rule | FR-ISF",
]
R+=[
"uk-jigs | England, bespoke furniture maker: makes jigs and templates, writes cutting lists, knows boards such as plywood, MDF and melamine-faced chipboard, veneers and laminates | 4 | skills | UK-ST0639",
"uk-finish | England, bespoke furniture maker: applies stains, lacquers, paints, waxes and oils by hand and with the spray gun, and corrects runs, blisters and scratches | 2 | skills | UK-ST0639",
"uk-challenge | England, bespoke furniture maker: questions a design, for instance whether it can be made or uses the wrong kind of wood, and offers solutions; coaches apprentices | 2 | duties | UK-ST0639",
"uk-test | England, bespoke furniture maker: attaches brackets, hinges, runners and handles, then tests the piece, for example opens and closes the drawers | 1 | task | UK-ST0639",
"us-cost | United States, cabinetmakers: talk projects over with customers, estimate amounts, kinds and costs of materials, use drawing programs and program computer-controlled machines | 4 | tasks | US-ONET-CA",
"us-bend | United States, cabinetmakers who bend or twist the body almost all the time | 32 | % | US-ONET-CA",
"us-kneel | United States, cabinetmakers who kneel, crouch or stoop less than half the time | 62 | % | US-ONET-CA",
"us-press | United States, cabinetmakers under time pressure every day 16, at least once a week but not every day 44 | 16 / 44 | % | US-ONET-CA",
"us-sched | United States, cabinetmakers with a regular schedule | 96 | % | US-ONET-CA",
]
S+=[
('FR-CIDJ-EB', 'CIDJ, Ébéniste (21 December 2024)', 'https://www.cidj.com/s-orienter/metiers/ebeniste'),
('FR-ISF-CE', 'Institut pour les Savoir-Faire Français, training directory, CAP Ébéniste', 'https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=CAP%20%C3%A9b%C3%A9niste&training_type=initial'),
('FR-RNCP37538', 'France compétences, RNCP37538, CAP Ébéniste', 'https://www.francecompetences.fr/recherche/rncp/37538/'),
]
R+=[
'fr-job | France, ébéniste: defines the model with the customer, chooses the wood, draws the plan, cuts, makes the joints, veneers, fits the metal parts; mostly in the workshop; knows the history of furniture; copies or restores old pieces; interior fittings, also in boats and aircraft | 1 | description | FR-CIDJ-EB',
'fr-cond | France, ébéniste: mostly standing, in noise and dust | 3 | demands | FR-CIDJ-EB',
'fr-own | France, ébéniste: self-employed craftsman or employee, mostly of small craft firms; after some years workshop head or own business; a beginner has the minimum wage | 1 | rule | FR-CIDJ-EB',
'fr-cap | France, CAP ébéniste 2 years; then BMA ébéniste 2 years, or the craft diplomas BTM and BTMS | 2 | years | FR-ISF',
'fr-cap-do | France, CAP ébéniste: works under a head of firm or workshop; makes simple pieces, draws plans, prepares the finish, protects and packs, helps with the installation; after some months in the firm works more on their own; jobs ébéniste, wood carver | 5 | activities | FR-RNCP37538',
'fr-clients | France, ébéniste: customers are mostly private people; single pieces or small series; wood, but also Corian, textile, metal and glass; restoration is a speciality; fitting-out is a growing market | 1 | rule | FR-ISF',
"fr-lyc | France, schools listed for the CAP ébéniste, among others: lycée Napoléon (L'Aigle), lycée du Pays d'Aunis (Surgères), lycée Boutet de Monvel (Lunéville), La Bonne Graine (Paris) | 4 | schools | FR-ISF-CE",
]
