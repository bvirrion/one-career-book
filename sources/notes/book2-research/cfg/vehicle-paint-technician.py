import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
SRC["VH-UK-ISO"]=("Health and Safety Executive, 2-pack isocyanate paints (as read for `veh`)",V)
slug="vehicle-paint-technician"; prefix="vpain"; title="Vehicle paint technician"
intro="""Pay: INSEE unit 634A, body repairers, taken for painters (France); agreement of the car and two-wheeler trade, job family of painting, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); road haulage agreement, workshop posts, which name the painter (Portugal); Nuclep, categories with painting (Brazil); legal minimum of the automobile workshops of Puducherry, which name the painter (India); sectoral minimum of Serang (Indonesia); Saudi class B; 51-9124 (United States); ASHE 5233 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("634A","Carrossiers d'automobiles qualifiés")
nl=nl_mvt(("B","C","D","E"),"")
es=es_nav("3321")  # 2026-12-23: one Spanish agreement for chapters 60 to 67
pt=pt_ant(((925,925,"trainee, second year"),(939,939,"painter, level 1"),(958.30,958.30,"painter, level 2"),(972.95,972.95,"principal craftsman")))
br=br_nuc(("A","C","D","E"),"indpay:br-nuc-posts")
globals()["in"]=in_py(prefix,R,14619,14970,"assistant painter","spray painter")
id=id_veh(prefix,R,5345521.19,"veh:id-ser","Sectoral minimum wage of 2026 for vehicle and bodywork factories in the Serang district, west of Jakarta, taken for repair shops too.","VH-ID-BAN")
sa=sa_w("b","a craftsman, assumed")
us=("51-9124","coating, painting and spraying machine workers",36260,40590,48250,59680,74730)
uk=[(24784.5,24784.5,"year","",2026,"E","vpain:uk-est-0 indpay:uk-floor","The legal minimum at entry, then the survey of full-time pay; the figure below the first quarter is not published.","the legal minimum for a full-time year"),
(28880,28880,"year","",2025,"E","vpain:uk-est-2-3 vpain:uk-ashe","","the first quartile of vehicle paint technicians"),
(31520,31520,"year","",2025,"E","vpain:uk-est-5 vpain:uk-ashe","","half-way from that quartile to the median"),
(34160,34160,"year","",2025,"E","vpain:uk-est-10 vpain:uk-ashe","","the median")]
S=SS("VH-UK-ISO","VH-IN-PY","VH-ID-BAN","UK-ASHE-T14")+[
("VP-US-ONET","O*NET OnLine, Coating, Painting, and Spraying Machine Setters, Operators, and Tenders 51-9124.00","https://www.onetonline.org/link/details/51-9124.00"),
("VP-UK-NCS","National Careers Service, Vehicle body repairer","https://nationalcareers.service.gov.uk/job-profiles/vehicle-body-repairer"),
("VP-NL-2","KiesMBO, Autospuiter","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/autospuiter"),
("VP-NL-3","KiesMBO, Eerste autospuiter","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/eerste-autospuiter"),
("VP-IN-DGT","DGT, India, Mechanic Auto Body Painting, curriculum","https://dgt.gov.in/sites/default/files/2025-01/Mech.%20Auto%20Body%20Painting_CTS2.0_NSQF-3.5.pdf"),
("VP-ES-CA","BOE, Real Decreto 176/2008, Técnico en Carrocería","https://www.boe.es/eli/es/rd/2008/02/08/176"),
("VP-FR-PEI","France compétences, RNCP37540, CAP Peintre automobile","https://www.francecompetences.fr/recherche/rncp/37540/"),
]
R+=[
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5233 Vehicle paint technicians, full-time employee jobs: gross annual pay, P25 28,877, median 34,156, P60 37,735; no figure is published below P25 or above P60 | 34156 | GBP a year | UK-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 12.71 an hour for 37.5 hours a week (indpay:uk-floor) | 24784.5 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: P25 of the full-time pay (vpain:uk-ashe), rounded | 28880 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: half-way from P25 to the median (vpain:uk-ashe), rounded | 31520 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the median (vpain:uk-ashe), rounded | 34160 | GBP a year | UK-ASHE-T14",
"uk-app | United Kingdom, body repair page: an advanced apprenticeship for paint technicians, next to those for panel and accident repair, usually with 5 GCSEs; a trained sprayer may apply directly; the colour is matched to the old paint; bodyshops work 42 to 44 hours a week, evenings and weekends possible | 3 / 42--44 | apprenticeships / hours a week | VP-UK-NCS",
"uk-next | United Kingdom, same page: lead technician, supervisor or bodyshop manager, damage assessor, own business, mobile repairs | 5 | moves | VP-UK-NCS",
"uk-iso2 | United Kingdom, two-pack paints: isocyanates are in some water-based paints, most base coats and almost all lacquers; once a person is affected, even very low exposure can trigger an attack | 1 | warning | VH-UK-ISO",
"us-ctx | United States, spraying workers, vehicle painters among them: hands in use almost all the time 87 %; noise every day 79 %; contaminants every day 74 %; standing almost all the time 69 %; time pressure every day 68 %; hazardous conditions every day 58 %; special protection such as breathing equipment every day 55 %; very hot or cold every day 48 % | 87 / 79 / 74 / 69 / 68 / 58 / 55 / 48 | % of answers | VP-US-ONET",
"us-tasks | United States, same group: clean off grease, dirt, rust and old paint; fill small dents and scratches; mix paint to match the original; spray primer and finish; look for blisters and streaks and correct their cause; dry with heat lamps between coats; retouch with a brush; buff and wax; take the spray gun apart and clean it; dispose of dangerous waste | 10 | tasks | VP-US-ONET",
"us-jobs | United States, same group, which holds painters of vehicles in repair shops: 164,800 employees in 2025; growth of 3 to 4 % by 2035; 15,300 openings a year | 164800 / 3--4 / 15300 | employees / % / openings | VP-US-ONET",
"nl-2 | Netherlands, car sprayer, level 2: 1 to 2 years, at school or at work; preparing vehicles for a new coat, protecting inside and outside what must not be sprayed, sanding, cleaning, priming, lacquering, finishing; entry with the vmbo diploma of any track; 25 % of students passed in the last school year | 1--2 / 25 | years / % | VP-NL-2",
"nl-3 | Netherlands, first car sprayer, level 3: 2 to 3 years; also colour theory, differences in the quality of lacquers, spray and drying booths; level 2 or the vmbo diploma | 2--3 | years | VP-NL-3",
"nl-film | Netherlands, film of an apprentice in Houten: in a white suit with a hood and a breathing mask; after the dent is beaten out the place is filled and sanded until nothing can be felt; then the car is masked, freed of grease and sprayed | 4 | steps | VP-NL-2",
"in-iti | India, trade Mechanic Auto Body Painting: 1 year (1,200 hours and 150 in a workplace), tenth class, from 14 years, 20 to a class | 1 / 20 | year / trainees | VP-IN-DGT",
"in-skills | India, same curriculum: spray guns taken apart, cleaned and put together; practice on a paint simulator; one-room and two-room booths; computer colour matching; tinting solid and metallic colours; orange peel, runs and sags corrected; wet sanding between coats; corrosion and protection against it; breathing equipment with an air supply | 9 | skills | VP-IN-DGT",
"es-jobs | Spain, posts open to holders of the bodywork title: painter of car bodies, heavy vehicles, tractors, machines for farms, mines and building sites, and trains; new effects in finishing paints are expected | 1 | post | VP-ES-CA",
"fr-place | France, holders of the painter's CAP work at an independent bodyshop, at a dealer or agent of a car maker, or at a garage; after several years they may lead a team or the paint unit; body repair is open to them as a second speciality | 3 | kinds of firm | VP-FR-PEI",
]
S+=[("UK-SE-0448","Skills England, apprenticeship standard Vehicle damage paint technician (version for delivery in December 2026)","https://skillsengland.education.gov.uk/apprenticeships/st0448-v1-2")]
R+=["uk-std | England, apprenticeship standard Vehicle damage paint technician, level 3: typical duration, without the assessment | 36 | months | UK-SE-0448"]
