import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="plastics-moulding-technician"; prefix="plasmo"; title="Plastics moulding technician"
intro="""Pay: plastics or chemical agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `plineop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("625C","PCS title")
_n="indpay:nl-krli-posts indpay:nl-krli-shift"
nl=[(2794.38,2794.38,"month",12,2026,"A","indpay:nl-krli-e "+_n,"Plastics, rubber and glue industry agreement, September 2026: injection-moulding operator (group E), then machine setter (group F) after ten years; a step a year, the move is assumed; 8\\,\\% holiday allowance and shift pay on top.","group E"),
    (2886.76,2937.25,"month",12,2026,"A","indpay:nl-krli-e "+_n,"","group E"),
    (3031.98,3031.98,"month",12,2026,"A","indpay:nl-krli-e "+_n,"","group E"),
    (3214.43,3214.43,"month",12,2026,"A","indpay:nl-krli-f "+_n,"","group F, top step")]
_e="indpay:es-qui-3 indpay:es-qui-plas plasmo:es-place"
es=[(23561.31,23561.31,"year","",2026,"A",_e,"Chemical industry agreement, 2026, guaranteed yearly pay: runs the injection machine (group 3), then also changes the moulds alone (group 4); the years are assumed.","group 3"),
    (23561.31,23561.31,"year","",2026,"A",_e,"","group 3"),(26201.81,26201.81,"year","",2026,"A",_e,"","group 4"),(26201.81,26201.81,"year","",2026,"A",_e,"","group 4")]
_p="indpay:pt-qui-low indpay:pt-qui-plas plasmo:pt-place elec:pt-14"
pt=[(925,930,"month",14,2026,"A",_p,"Chemical industry agreement, 2026, also signed by the plastics association: semi-skilled, skilled, then specialist, smaller and larger firms; the years are assumed; 14 payments.","group XI"),
    (930,935,"month",14,2026,"A",_p,"","group X"),(935,945,"month",14,2026,"A",_p,"","group IX"),(935,945,"month",14,2026,"A",_p,"","group IX")]
br=br_floor("plasmo",R,2022.00,2200.00,"indpay:br-sc-plas","Convention of the plastics industry of the Chapecó region, Santa Catarina, 2026/2027: floor on trial and once confirmed; 13 payments.","IP-BR-FET","floor once confirmed in the post")
globals()["in"]=in_asi()
id=id_sector("plasmo",R,3137685,3703651,"indpay:id-jt-plast","indpay:id-jt-plast","Sector minimum of 2026 for plastic packaging in Central Java, from the district of Demak to the city of Semarang.")
sa=sa_w("c","assistant technician, a group that includes workers of factories")
us=("51-4072","Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic",34170,37270,44350,51020,61600)
uk=("8114","Plastics process operatives")
S=SS("IP-ID-JT","IP-IN-ASI","IP-BR-FET","IP-ES-QUIG","IP-PT-QUI","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-ONET-PL","O*NET OnLine, Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic 51-4072.00","https://www.onetonline.org/link/details/51-4072.00"),
("UK-ST1328","Skills England, occupation OCC1328 Polymer processing technician","https://skillsengland.education.gov.uk/occupations/OCC1328"),
("UK-ST1328A","Skills England, apprenticeship standard ST1328 Polymer processing technician","https://skillsengland.education.gov.uk/apprenticeships/st1328-v1-0"),
("UK-NCS-CH","National Careers Service, job profile Chemical plant process operator","https://nationalcareers.service.gov.uk/job-profiles/chemical-plant-process-operator"),
("UK-PPIS4","Health and Safety Executive, Plastics Processing Sheet No 4, Safety at injection moulding machines","https://www.hse.gov.uk/pubns/ppis4.pdf"),
("UK-PPIS13","Health and Safety Executive, Plastics Processing Sheet No 13, Controlling fume during plastics processing","https://www.hse.gov.uk/pubns/ppis13.pdf"),
("UK-HSE-PN","Health and Safety Executive, noise in plastics manufacture","https://www.hse.gov.uk/noise/goodpractice/plastics.htm"),
("ES-RD387","Real Decreto 387/2011, título de Técnico en Conformado por Moldeo de Metales y Polímeros","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-6712"),
("ES-EDU-PL","Educaweb, notas de corte, Técnico en Conformado por Moldeo de Metales y Polímeros, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/fabricacion-mecanica/tecnico-conformado-moldeo-metales-polimeros/"),
("FR-CIDJ-EX","CIDJ, Opérateur / opératrice extrusion en plasturgie","https://www.cidj.com/s-orienter/metiers/operateur-operatrice-extrusion-plasturgie"),
("FR-RNCP38566","France compétences, RNCP38566, bac pro Plastiques et composites","https://www.francecompetences.fr/recherche/rncp/38566/"),
("FR-RNCP38904","France compétences, RNCP38904, CQP Conducteur régleur de presse à injecter","https://www.francecompetences.fr/recherche/rncp/38904/"),
("FR-PLCAMPUS","Plasticampus, bac pro Plastiques et composites","https://www.plasticampus.fr/formations/bac-pro-plastiques-et-composites-pc/"),
("FR-POLYVIA","Polyvia, press file of the annual conference 2026","https://www.polyvia.fr/sites/default/files/2026-01/DP%20Polyvia%20-%20Conf%C3%A9rence%20annuelle%202026%20V2_0.pdf"),
("IN-CIPET","CIPET Chennai, admissions 2026-27","https://www.cipet.gov.in/centres/cipet-chennai/downloads/12-05-2026-001/CSTS_ADMISSION_2026-27.pdf"),
("SA-HIPF","Higher Institute for Plastics Industries (Riyadh), diploma","https://www.hipf.edu.sa/diploma/"),
("SA-HIPF-R","Higher Institute for Plastics Industries (Riyadh), registration","https://www.hipf.edu.sa/registration-at-the-institute/"),
("BR-FIC","Ministério da Educação, guide of short courses (Guia Pronatec de cursos FIC), as read for `indrt`","sources/ledger/study-industrial-routes.md"),
]
R+=[
"es-place | Spain, chemical industry agreement: group 3 until five years, group 4 from then on, the years assumed by this book | 2 | groups | IP-ES-QUIG",
"pt-place | Portugal, chemical industry agreement: semi-skilled at entry, skilled after two years, specialist from five, the years assumed by this book | 3 | groups | IP-PT-QUI",
"us-tasks | United States, moulding machine setters and operators: measure and inspect products with precision instruments; watch automatic machines and detect jams; set up and run moulding machines; regulate pressure, temperature, speed and cycle times; read specifications and work orders; record temperatures, pressures and cycle times | 6 | tasks | US-ONET-PL",
"us-mould | United States, same workers: place dies with hoists and install them on machines, connect water hoses to the cooling of the dies, remove the dies when a run ends, clean the inner surfaces of moulds, clean and oil machines | 5 | tasks | US-ONET-PL",
"us-trim | United States, same workers: trim excess material with knives and grind scrap plastic into powder for reuse; load materials; keep count of materials and finished products | 3 | tasks | US-ONET-PL",
"us-jobs | United States, moulding and casting machine setters and operators, metal and plastic, employees in 2025; openings 2025 to 2035 13,800 a year; the number of jobs is projected to fall | 150000 | jobs | US-ONET-PL",
"us-ppe | United States, same workers who wear common protective equipment every day | 100 | % | US-ONET-PL",
"us-stand | United States, same workers standing almost all the time | 76 | % | US-ONET-PL",
"us-dust | United States, same workers exposed to contaminants every day | 77 | % | US-ONET-PL",
"us-noise | United States, same workers exposed to distracting or uncomfortable noise every day | 72 | % | US-ONET-PL",
"us-burns | United States, same workers exposed to minor burns, cuts, bites or stings every day | 59 | % | US-ONET-PL",
"us-heat | United States, same workers exposed to very hot or cold temperatures every day | 56 | % | US-ONET-PL",
"us-haz | United States, same workers exposed to hazardous equipment every day | 61 | % | US-ONET-PL",
"us-pace | United States, same workers for whom keeping pace with the equipment is extremely important | 53 | % | US-ONET-PL",
"us-week | United States, same workers who work more than 40 hours a week 64, 40 hours 36 | 64 / 36 | % | US-ONET-PL",
"us-auto | United States, same workers whose job is moderately automated 40, not automated at all 25 | 40 / 25 | % | US-ONET-PL",
"us-sched | United States, same workers on a regular schedule | 83 | % | US-ONET-PL",
"us-team | United States, same workers for whom work in a team is extremely important | 40 | % | US-ONET-PL",
"us-entry | United States, same workers: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-PL",
"uk-role | United Kingdom, polymer processing technician: sets up equipment and tooling, prepares materials, runs and monitors the process and adjusts it, quality control, work records; uses extrusion, blow moulding, thermoforming, rotational moulding, injection moulding, internal mixing, calendering; may work shifts; usually reports to a production manager | 7 | processes | UK-ST1328",
"uk-duties | United Kingdom, same standard: changes tools, sets the machine, adjusts speed, temperature, pressure and time; tests melt flow index, moisture and tensile strength; hands over to the next shift; first-line maintenance; process trials with new tools or materials; looks for the root cause of defects | 6 | duties | UK-ST1328",
"uk-prod | United Kingdom, same standard: rubber for tyres and seals, PVC for water pipes, window frames and cable insulation, plastics for phones, cars, medical devices, water bottles | 1 | list | UK-ST1328",
"uk-emp | United Kingdom, same standard, employers in the group that wrote it: Berry Plastics, Rutland Plastics, Veka, Numatic, Sumitomo (SHI) Demag and others | 5 | employers | UK-ST1328A",
"uk-app | United Kingdom, polymer processing technician, advanced apprenticeship (level 3): the careers service gives 2 to 3 years for the apprenticeships of this field and 5 GCSEs at grades 9 to 4, with English and maths, for the advanced level | 2--3 | years | UK-NCS-CH",
"uk-guard | Great Britain, injection moulding machines: two-channel interlock on the front guard so that the mould cannot close while it is open; presence sensing where a whole body fits between the mould halves; guarded nozzle against splashes of molten plastic; insulation or guards where surfaces can exceed 80 degrees Celsius | 4 | rules | UK-PPIS4",
"uk-purge | Great Britain, plastics processing: purging is done at low speed and pressure; some purged material heats itself in contact with air and is put into cold water at once | 1 | rule | UK-PPIS13",
"uk-fume | Great Britain: plastics fume can irritate the eyes, nose and lungs severely, and may contain respiratory sensitisers and carcinogens; the right melt temperature and time in the barrel keep it down; one grade of acetal is safe for 7 minutes at 240 degrees Celsius and 20 at 205 | 7 / 20 | minutes | UK-PPIS13",
"uk-noise | Great Britain: example noise level at injection moulding machines | 97--100 | dB | UK-HSE-PN",
"es-cycle | Spain, Técnico en Conformado por Moldeo de Metales y Polímeros (middle grade), length; posts named: setter of injection and low-pressure machines, operator of injection, extrusion and calendering machines, hand moulder, resin and composites operator, rubber vulcanising operator | 2000 | hours | ES-RD387",
"es-cut | Spain 2025, same cycle, cut-off mark of the main group (ESO route): IES La Foia (Ibi, Alicante) 5.20; IES Fernando III (Martos, Jaén) 5.00; IES Virgen del Pilar (Zaragoza) 5.00; these are the only three centres listed | 5.00--5.20 | mark out of 10 | ES-EDU-PL",
"fr-job | France, extrusion operator in plastics: noisy and hot workshop, heavy tools, repeated movements, shifts possible; beginner paid about the minimum wage; from CAP to bac level; forklift certificate may be asked; next team leader, line head, maintenance, setting or trainer | 1 | description | FR-CIDJ-EX",
"fr-bacpro | France, bac pro Plastiques et composites, level 4: prepares the post, mounts, dismounts and sets the tooling, sets temperature, colourant dose and rate, pilots a production zone; posts production technician, fitter-setter, press setter; sectors cars, aircraft, ships, trains, household appliances, sport, packaging | 4 | level | FR-RNCP38566",
"fr-cqp | France, CQP injection press operator-setter: molten material is pushed under pressure into the cavity of a mould; sets pressure, temperature, speed and injection time; works with robots; greases the mould and the tie bars, purges the screw; large series | 1 | certificate | FR-RNCP38904",
"fr-camp | France, bac pro Plastiques et composites at Plasticampus: 22 weeks of placements in firms; next BTS Europlastics et composites, option tool design or option production | 22 | weeks | FR-PLCAMPUS",
"fr-size | France, plastics and composites industry, 2024: employees 203,000, establishments 3,976 | 203000 | employees | FR-POLYVIA",
"in-cipet | India, CIPET Chennai 2026-27: diplomas in plastics technology and in plastics mould technology, 3 years after class 10 with maths, science and English; 2 years by direct entry to the second year, after class 12 with physics and chemistry or class 10 and a two-year ITI trade | 3 | years | IN-CIPET",
"sa-hipf | Saudi Arabia, Higher Institute for Plastics Industries, Riyadh: one two-year diploma of 84 training weeks in running plastics forming machines; first term 25 hours of English a week, second year 35 hours a week in workshops with industrial machines | 2 | years | SA-HIPF",
"sa-hipf-adm | Saudi Arabia, same institute: open to secondary graduates of every stream, not registered in social insurance and not already supported by the Human Resources Development Fund, who pass an interview; free of charge; days from 7:15, Sunday to Thursday, eight hours | 1 | rule | SA-HIPF-R",
"br-min | Brazil, short course Operador de Injetores para Termoplásticos: complete primary schooling (nine years); Operador de Injetora e Extrusora de Plástico: second stage of primary school begun | 2 | rules | BR-FIC",
]
