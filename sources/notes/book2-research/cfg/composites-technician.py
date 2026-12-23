import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="composites-technician"; prefix="compo"; title="Composites technician"
intro="""Pay: collective agreements of plastics, chemicals and metalworking in Europe, public companies in India and Brazil, public scale in Saudi Arabia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `plasmo`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="indpay:fr-met-5 compo:fr-place"
fr=('625C','other skilled operators of the chemical (with pharmacy) and plastics industries','Mouleur stratifieur')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-krli-frp indpay:nl-krli-shift"
nl=[(2632.90,2632.90,"month",12,2026,"A","indpay:nl-krli-c "+_n,"Plastics, rubber and glue industry agreement, September 2026: polyester worker A (group C), then polyester worker B (group D); the years are assumed; 8\\,\\% holiday allowance on top.","group C"),
    (2707.42,2754.00,"month",12,2026,"A","indpay:nl-krli-d "+_n,"","group D"),(2834.75,2834.75,"month",12,2026,"A","indpay:nl-krli-d "+_n,"","group D"),
    (2927.94,2927.94,"month",12,2026,"A","indpay:nl-krli-d "+_n,"","group D, top step")]
_e="indpay:es-qui-frp indpay:es-qui-def compo:es-place"
es=[(21733.25,23561.31,"year","",2026,"A","indpay:es-qui-1 indpay:es-qui-3 "+_e,"Chemical industry agreement, 2026, which covers composites: guaranteed yearly pay of groups 2 and 3, then 4; the placing and the years are assumed.","groups 2 and 3"),
    (23561.31,23561.31,"year","",2026,"A","indpay:es-qui-3 "+_e,"","group 3"),(23561.31,23561.31,"year","",2026,"A","indpay:es-qui-3 "+_e,"","group 3"),
    (26201.81,26201.81,"year","",2026,"A","indpay:es-qui-3 "+_e,"","group 4")]
_p="indpay:pt-met compo:pt-place elec:pt-14"
pt=[(983.24,1000.40,"month",14,2026,"A",_p,"Metal agreement of Madeira, 2026, grades 9 to 6, smaller and larger firms; no scale names the trade, the placing is assumed; 14 payments.","grade 9"),
    (986,1032.50,"month",14,2026,"A",_p,"","grade 8"),(1010,1096.50,"month",14,2026,"A",_p,"","grade 7"),(1023,1112.50,"month",14,2026,"A",_p,"","grade 6")]
br=br_range("compo",2096.15,2642.33,"indpay:br-imb-op","indpay:br-imb-tec","Federal defence company IMBEL, April 2026: first pay steps of an industrial production worker and of a specialised industrial technician; 13 payments.",R)
globals()["in"]=grow3("compo",R,"in",486024,"indpay:in-hal-y","India","INR a year","IP-IN-HAL",per=("year","",2026),note="Public aircraft maker HAL, operator with a trade certificate, December 2025: basic pay, dearness allowance and allowances of 25\\,\\%.",how="the pay on induction raised by the yearly increment of 3\\,\\% of public companies")
id=id_min()
sa=sa_w("c","assistant technician, a group that includes workers of factories")
us=("51-2051","Fiberglass Laminators and Fabricators",36910,39430,46880,54490,63760)
uk=("8114","Plastics process operatives")
S=SS("IP-IN-HAL","IP-BR-IMB","IP-FR-MET","IP-ES-QUIG","IP-PT-MET","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-ONET-FL","O*NET OnLine, Fiberglass Laminators and Fabricators 51-2051.00","https://www.onetonline.org/link/details/51-2051.00"),
("US-EVCC","Everett Community College, Aerospace Composites Technician Certificate, catalogue 2026--2027","https://everettcc.smartcatalogiq.com/en/2026-2027/catalog/degrees-and-certificates/composites/aerospace-composites-technician-certificate"),
("US-GTCC","Guilford Technical Community College, Composite Technology Programs","https://gtcc.edu/academics/academic-programs/programs/manufacturing-transportation-construction/amqcp-composite-technology-programs.php"),
("UK-ST0094","Skills England, occupation OCC0094 Composites technician","https://skillsengland.education.gov.uk/occupations/OCC0094"),
("UK-ST0094A","Skills England, apprenticeship standard ST0094 Composites technician","https://skillsengland.education.gov.uk/apprenticeships/st0094-v1-1"),
("UK-HSE-PP14","Health and Safety Executive, Plastics Processing Sheet No 14, Styrene control in fibre-reinforced plastics contact moulding","https://www.hse.gov.uk/pubns/ppis14.pdf"),
("ES-RD1153","Real Decreto 1153/2021, curso de especialización en Materiales compuestos en la industria aeroespacial","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2022-1056"),
("FR-RNCP39881","France compétences, RNCP39881, opérateur matériaux composites hautes performances","https://www.francecompetences.fr/recherche/rncp/39881/"),
("FR-CIDJ-ST","CIDJ, Stratifieur mouliste / Stratifieuse mouliste","https://www.cidj.com/s-orienter/metiers/stratifieur-mouliste-stratifieuse-mouliste"),
("ID-PTDI","PT Dirgantara Indonesia, news of 2 September 2026 on its training centre","https://indonesian-aerospace.com/en/media/news/detail/1797/aerospace-industry-needs-ready-to-work-human-resources-ptdi-strengthens-training-center"),
("BR-FIC","Ministério da Educação, guide of short courses (Guia Pronatec de cursos FIC), as read for `indrt`","sources/ledger/study-industrial-routes.md"),
]
R+=[
"fr-place | France, metalworking agreement: a composites operator in class 4 at entry, class 5 after two years, 6 after five, 7 after ten, all assumed by this book | 4 | classes | IP-FR-MET",
"es-place | Spain, chemical industry agreement: composites worker in groups 2 to 3 at entry, group 3 until five years, group 4 after ten, assumed by this book | 3 | groups | IP-ES-QUIG",
"pt-place | Portugal, Madeira metal agreement: composites worker in grade 9 at entry, 8 after two years, 7 after five, 6 after ten, assumed by this book | 4 | grades | IP-PT-MET",
"us-tasks | United States, fibreglass laminators: inspect, clean and assemble moulds; wax them; choose cut mats and cloth; mix catalyst into resin; press the wet layers into the mould and smooth out bubbles; cure at room temperature, under heat lamps or in ovens; trim with diamond wheels; measure, look and tap for bubbles or dead spots; repair faulty parts | 9 | tasks | US-ONET-FL",
"us-jobs | United States, fibreglass laminators, employees in 2025; openings a year 1,700; growth to 2035 5 to 6 % | 16300 | jobs | US-ONET-FL",
"us-hands | United States, fibreglass laminators who use their hands almost all the time | 78 | % | US-ONET-FL",
"us-gear | United States, fibreglass laminators who wear breathing protection or another special suit every day 88, common protective equipment every day 97 | 88 / 97 | % | US-ONET-FL",
"us-near | United States, fibreglass laminators who work very close to others, nearly touching | 57 | % | US-ONET-FL",
"us-haz | United States, fibreglass laminators exposed to hazardous conditions every day | 55 | % | US-ONET-FL",
"us-rep | United States, fibreglass laminators who make repeated movements more than half the time | 48 | % | US-ONET-FL",
"us-stand | United States, fibreglass laminators who stand almost all the time | 97 | % | US-ONET-FL",
"us-resp | United States, fibreglass laminators with a very high responsibility for the results of others | 42 | % | US-ONET-FL",
"us-entry | United States, fibreglass laminators: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-FL",
"us-evcc | United States, Everett Community College, Aerospace Composites Technician certificate: two courses of 20 credits each, all passed with a grade C or better; a certificate on its own or a first step to a two-year degree | 40 | credits | US-EVCC",
"us-gtcc | United States, Guilford Technical Community College (North Carolina), short courses: fundamentals of composite fabrication, 4 weeks; vacuum infusion, 7 days; moulds, 7 days; adhesive bonding, 5 days | 4 | weeks | US-GTCC",
"uk-role | United Kingdom, composites technician: makes parts from a resin and a reinforcement (carbon, glass, Kevlar), mixing them or using a pre-prepared material; manual dexterity; batches, small-scale production facilities; quality checks, records; alone or in a team with little supervision | 1 | description | UK-ST0094",
"uk-prod | United Kingdom, composites technician: industries aerospace, automotive, construction, furniture, marine, medical, motorsport, oil and gas, rail, renewables; products such as doors, prosthetic limbs, shower trays, tennis rackets | 10 | industries | UK-ST0094",
"uk-duties | United Kingdom, composites technician: prepares mould tools and materials; follows technical instructions; checks size, appearance and weight, takes samples for the laboratory; checks tools for the next use; keeps traceability records; hands over to the next shift; keeps waste apart | 7 | duties | UK-ST0094",
"uk-emp | United Kingdom, composites technician standard, written with Aerotron, LM Wind Power, McLaren Racing, Multi-Ply, the National Composites Centre and Teledyne CML Composites among others | 6 | employers | UK-ST0094A",
"uk-styrene | Great Britain: styrene vapour from the resin irritates nose, throat, lungs, eyes and skin, and may cause headache, drowsiness and difficulty in concentrating; long exposure may affect memory and colour vision; limit 100 parts per million over eight hours, 250 over 15 minutes | 100 / 250 | ppm | UK-HSE-PP14",
"uk-factors | Great Britain, styrene: the vapour breathed depends on spray or hand lay-up, on the position of the head to the brush or roller, on the resin used in a day, the size of the part and the room | 5 | factors | UK-HSE-PP14",
"es-spec | Spain, specialisation course Materiales compuestos en la industria aeroespacial, length; posts: hand laminator, operator of tape-laying machines, of autoclave and curing oven, of the machining of composite parts, inspector; open to holders of one of five higher technician diplomas; no regulated profession | 600 | hours | ES-RD1153",
"es-sector | Spain, preamble of the same course: the country is presented as a leader in the making of key composite parts for aircraft | 1 | statement | ES-RD1153",
"fr-cqpm | France, opérateur matériaux composites hautes performances, level 3: lays pre-impregnated fabrics, laminates dry fabric with resin, injects or infuses resin; solid parts or sandwich with a light core; repairs parts; polymerisation; full traceability; works mostly standing, in a workshop, a grey room or a clean room; days or crews; sectors aircraft, rail, boats, cars, wind power, medical | 3 | level | FR-RNCP39881",
"fr-cidj | France, stratifieur mouliste: prepares mould and reinforcements, coats the mould, lays the layers and drives out air bubbles, dries, deburrs, sands and polishes; may specialise as a drapeur of pre-impregnated fabrics; good sight, skilled hands and a sense of touch for surfaces; mask compulsory for some operations; dust and solvent smells; teams of 2 or 3; day or 2x8, 3x8 crews | 1 | description | FR-CIDJ-ST",
"fr-next | France, stratifieur mouliste: may specialise in a technique, become team leader or workshop manager, move to quality control, methods or scheduling, or set up a business; a CAP in building or joinery can be a starting point | 5 | moves | FR-CIDJ-ST",
"id-ptdi | Indonesia, aircraft maker PTDI in Bandung: training centre opened on 29 August 2026; since January 17 kinds of training with 140 participants, 60 of them sent to Korea Aerospace Industries | 140 | participants | ID-PTDI",
"br-min | Brazil, short course Laminador de Plástico: second stage of primary school begun | 1 | rule | BR-FIC",
]
