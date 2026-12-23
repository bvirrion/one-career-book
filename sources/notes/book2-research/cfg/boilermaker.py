import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="boilermaker"; prefix="boilm"; title="Boilermaker"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of
occupation 47-2011 (United States); the British agreement of engineering construction. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`, `metfab`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('623A','industrial boilermakers and sheet metal workers, forge and forming operators, tracers','Chaudronnier; Chaudronnier soudeur')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("e",(3002,3111,3154,3263,3411),"boilm:nl-place","group E")
es=es_met([(7,7),(5,5),(5,5),(5,4)],"boilm:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(7,7)],"boilm:pt-place")
br=br_nuc(("A","EF","G","HI"),"boilm:br-place")
globals()["in"]=in_bhel("boilm:in-place")
id=id_btm()
sa=sa_w("b","craftsmen")
US="indpay:us-han-boil boilm:us-place"
us=("47-2011","boilermakers",50490,64760,76410,95430,110370)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=uk_naeci([(1,1),(3,4),(5,5),(5,6)],"indpay:uk-naeci-grades boilm:uk-place")
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP","IP-IN-BHEL","ID-BTM","IP-UK-NAECIB","IP-UK-NAECI")+[
("FR-CIDJ-CH","CIDJ, Chaudronnier / Chaudronnière","https://www.cidj.com/s-orienter/metiers/chaudronnier-chaudronniere"),
("US-OPM-3808","Office of Personnel Management, job grading standard for Boilermaking, 3808","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3808.pdf"),
("US-ONET-BO","O*NET OnLine, Boilermakers 47-2011.00","https://www.onetonline.org/link/details/47-2011.00"),
("IR-FR-AFPACH","Afpa, Technicien en chaudronnerie, titre professionnel (as read for `indrt`)","sources/ledger/study-industrial-routes.md"),
("UK-NCS-ECT","National Careers Service, job profile Engineering construction technician","https://nationalcareers.service.gov.uk/job-profiles/engineering-construction-technician"),
("UK-HSE-PS","Health and Safety Executive, About pressure systems","https://www.hse.gov.uk/pressure-systems/about.htm"),
("UK-SE-0607","Skills England, ST0607, Metal fabricator, level 3, version 1.3","https://skillsengland.education.gov.uk/apprenticeships/st0607-v1-3"),
]
R+=[
"fr-place | France, national metalworking agreement: a boilermaker placed in classes 3 to 4 at entry, 5 after two years, 6 after five, 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a boilermaker placed in group E, with the metal fabricator, assumed by this book | E | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years, groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: no post named boilermaker; the grades of the maker of metal structures (serralheiro civil) are used: 9 at entry, 8 after two years, 7 from five, assumed by this book | 9--7 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: boiler and plate work is done under guidance in category E, under supervision in F, and planned and guided from G and H; the first two years are support work | A--I | categories | IP-BR-NUCP",
"in-place | India: no boilermaker's post with a scale was found; this book uses the artisan scale of BHEL, a public engineering company, assumed | 1 | assumption | IP-IN-BHEL",
"fr-afpa-entry | France, Technicien en chaudronnerie at Afpa, entry: the four operations, fractions, proportion, surfaces and volumes, reading and writing; access after information, an application, a test of level and an interview | 1 | rule | IR-FR-AFPACH",
"fr-afpa-prog | France, same course: 10 weeks on common assemblies, 5 on preparing complex jobs and following each step, 4 in a firm, 9 on complex assemblies | 28 | weeks | IR-FR-AFPACH",
"uk-weld | United Kingdom, engineering construction agreement of 2026: extra pay an hour for proven welding skills, by category, from nothing in category A to 0.47 in category E | 0.16--0.47 | GBP an hour | IP-UK-NAECI",
"uk-away | United Kingdom, careers service, engineering construction technician: 40 to 42 hours a week, evenings, weekends, away from home | 1 | statement | UK-NCS-ECT",
"uk-place | United Kingdom, engineering construction agreement: grade 1 at entry, 3 to 4 after two years, 5 after five, 5 to 6 after ten; the years are assumed by this book | 1--6 | grades | IP-UK-NAECIB",
"fr-cidj | France, chaudronnier: forms parts of steel, copper, brass and light alloys; studies the drawing, traces it in full size on the sheet, cuts, bends, rolls, presses, heats when needed, adjusts, finishes, joins by welding and riveting | 1 | list | FR-CIDJ-CH",
"fr-cidj-made | France, same sheet: small work such as household appliances and heating boilers; heavy work such as vessels, heat exchangers, bodies of trains, storage tanks of chemical plants and refineries | 2 | kinds | FR-CIDJ-CH",
"fr-cidj-skill | France, same sheet: care, physical strength, seeing volumes in space, reading plans, computer control: folding machines, laser welding, cutting | 1 | list | FR-CIDJ-CH",
"fr-cidj-cond | France, same sheet: workshop or site, alone or in a team, noise, almost always standing; helmet, overalls, goggles; severe safety standards; shifts possible; extra authorisations in some fields such as nuclear welding | 1 | list | FR-CIDJ-CH",
"fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum for a worker, about 2,000 for a technician | 2000 | EUR a month | FR-CIDJ-CH",
"fr-cidj-study | France, same sheet: CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Technicien en chaudronnerie industrielle; BTS Conception et réalisation en chaudronnerie industrielle | 3 | levels | FR-CIDJ-CH",
"us-fws | United States, federal standard for boilermaking, grade 10: builds, repairs and tests boilers, condensers, tanks and other pressure vessels of heavy plate, in power plants and on ships; lays out parts from drawings, bends hot or cold, rolls and flanges, cuts and shapes tubes and fits them steam-tight | 10 | grade | US-OPM-3808",
"us-alone | United States, same standard: grade 10 boilermakers work alone or in a team, carry out standard work independently, decide the kind and quantity of materials and the order of the steps; helpers and intermediate jobs are graded lower under a separate standard | 1 | statement | US-OPM-3808",
"us-repair | United States, same standard: takes out boiler tubes, splits and examines them and reports; removes and lays insulating brick and firebrick; tests with acid and with water under pressure to find leaks; cleans out scale | 4 | tasks | US-OPM-3808",
"us-risk | United States, same standard: often lifts 23 kg, pushes and pulls up to 45 kg; vertical ladders aboard ship with tools in hand; crawls into furnaces and drums through manholes; vibration, noise, fumes, acids, flying particles; poor ventilation; heat; risk of gas explosion when a boiler is lit | 23 / 45 | kg | US-OPM-3808",
"us-gear | United States, same standard: safety shoes, hard hats, coveralls, safety glasses, respirators, face shields, heavy gloves, ear plugs | 8 | items | US-OPM-3808",
"us-tasks | United States, boilermakers: pressure tests, examination of vessels for leaks and weak spots, layout of plate, tube ends made leakproof, reference points on boiler foundations | 1 | list | US-ONET-BO",
"us-ctx | United States, boilermakers: more than 40 hours a week 80, 40 hours 20; being exact extremely important 55, very important 43; teamwork extremely important 55; time pressure every week 73, every day 18 | 80 / 55 / 43 / 55 / 73 | % | US-ONET-BO",
"uk-app | United Kingdom, Metal fabricator apprenticeship, level 3: 42 months; petrochemical plants, oil rigs and ships among the works; no apprenticeship named boilermaker was found | 42 | months | UK-SE-0607",
"uk-hse | United Kingdom, pressure systems: injury from the blast of an explosion or of released liquid or gas, from contact with steam; most systems need a written plan of examination by a competent person; those who install, maintain, repair or test need the training for it | 1 | rule | UK-HSE-PS",
]
