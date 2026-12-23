import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="textile-machine-operator"; prefix="texop"; title="Textile machine operator"
intro="""Pay: textile agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("627A","Ouvriers qualifiés de la filature, du tissage, de la teinture et des autres industries textiles")
nl=nl_mitt(3,5,"indpay:nl-mitt indpay:nl-mitt-tex indpay:nl-mitt-hours","Fashion, interior, carpet and textile agreement, April 2026, from group 3 (spinning operator) to group 5 (weaving mill, finishing), a step a year; 38 hours a week; 8\\,\\% holiday allowance and shift supplements on top.","groups 3 to 5")
es=es_tex(((1118.74,1118.74),(1118.86,1197.28),(1197.28,1197.28),(1197.28,1197.28)),0.044,"indpay:es-tex-cot indpay:es-tex-rule minw:es-smi texop:es-place","National textile agreement, cotton industry, 2026: spinning or weaving official, then weaver, with the agreement's bonuses; 14 payments.",("spinning official","weaving official, weaver","weaver","weaver"))
_p="indpay:pt-tex indpay:pt-tex-def texop:pt-place elec:pt-14"
pt=[(927,927,"month",14,2026,"A",_p,"Textile agreement, wool industry, 2026: weaver, then weaver with three, four to eight, nine to twelve automatic looms; the years are assumed; 14 payments.","group H"),
    (931,931,"month",14,2026,"A",_p,"","group F"),(956,956,"month",14,2026,"A",_p,"","group E"),(986,986,"month",14,2026,"A",_p,"","group D")]
br=br_floor("texop",R,1936.00,2050.40,"indpay:br-sc-tex","Convention of the textile industry in the Rodeio region, Santa Catarina: least pay on hiring and after 90 days; 13 payments.")
globals()["in"]=in_asi()
id=id_sector("texop",R,3137685,5729876,"indpay:id-jt-cloth","minw:id-ump","From the 2026 minimum of the textile-printing industry in Demak, Central Java, to the general minimum of Jakarta.")
sa=sa_w("c","assistant technician, a group that includes workers of factories")
us=("51-6063","Textile Knitting and Weaving Machine Setters, Operators, and Tenders",29960,36390,39530,45220,49130)
uk=("8112","Textile process operatives")
S=SS("IP-ID-JT","IP-IN-ASI","IP-BR-SCT","IP-ES-TEXB","IP-PT-FES","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-ONET-TX","O*NET OnLine, Textile Knitting and Weaving Machine Setters, Operators, and Tenders 51-6063.00","https://www.onetonline.org/link/details/51-6063.00"),
("UK-NCS-TX","National Careers Service, job profile Textile operative","https://nationalcareers.service.gov.uk/job-profiles/textile-operative"),
("UK-ST0458","Skills England, apprenticeship standard ST0458 Textile manufacturing operative","https://skillsengland.education.gov.uk/apprenticeships/st0458-v1-2"),
("UK-HSE-SP","Health and Safety Executive, textiles: spinning","https://www.hse.gov.uk/textiles/machinery/spinning.htm"),
("UK-HSE-WV","Health and Safety Executive, textiles: weaving and warping","https://www.hse.gov.uk/textiles/machinery/weaving-and-warping.htm"),
("UK-HSE-DU","Health and Safety Executive, textiles: dust","https://www.hse.gov.uk/textiles/dust.htm"),
("UK-HSE-NO","Health and Safety Executive, textiles: noise","https://www.hse.gov.uk/textiles/noise.htm"),
("ES-RD1591","Real Decreto 1591/2011, título de Técnico en Fabricación y Ennoblecimiento de Productos Textiles","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19540"),
("ES-EDU-TX","Educaweb, notas de corte, Técnico en Fabricación y Ennoblecimiento de Productos Textiles, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/textil-confeccion-piel/tecnico-fabricacion-ennoblecimiento-productos-textiles/"),
]
R+=[
"es-place | Spain, cotton industry: spinning or weaving official at entry, weaver from two to five years, the years assumed by this book | 2 | posts | IP-ES-TEXB",
"pt-place | Portugal, wool industry: one loom at entry, three automatic looms after two years, four to eight after five, nine to twelve after ten, the years assumed by this book | 4 | groups | IP-PT-FES",
"us-tasks | United States, knitting and weaving machine operators: thread yarn through guides, needles and rollers; watch woven cloth for defects; remove defects; find why a loom stopped (warp filling, broken harness, mechanical fault); inspect products; start machines and adjust; report faults | 7 | tasks | US-ONET-TX",
"us-jobs | United States, knitting and weaving machine operators, employees in 2025; openings a year 1,300; the number of jobs is projected to fall until 2035 | 13900 | jobs | US-ONET-TX",
"us-hands | United States, operators who use their hands almost all the time | 87 | % | US-ONET-TX",
"us-noise | United States, operators exposed to distracting or uncomfortable noise every day | 81 | % | US-ONET-TX",
"us-ppe | United States, operators who wear common protective equipment every day | 85 | % | US-ONET-TX",
"us-pace | United States, operators for whom keeping pace with the equipment is extremely important | 49 | % | US-ONET-TX",
"us-stand | United States, operators standing almost all the time 57; walking or running almost all the time 57 | 57 / 57 | % | US-ONET-TX",
"us-auto | United States, operators whose job is not automated at all 50, moderately automated 31 | 50 / 31 | % | US-ONET-TX",
"us-press | United States, operators under time pressure every day | 50 | % | US-ONET-TX",
"us-dust | United States, operators exposed to contaminants every day 59, never 35 | 59 | % | US-ONET-TX",
"us-entry | United States, operators: high-school diploma usually required, for some posts less | 1 | rule | US-ONET-TX",
"uk-tasks | United Kingdom, textile operative: sets up machines and enters instructions; runs looms that knit and weave; prepares, combs and cleans fibres and twists them into yarn; spins and winds onto bobbins or cones; records machine data and reports problems; treats fabrics against stains and creases; checks quality and cleans | 7 | tasks | UK-NCS-TX",
"uk-ncs | United Kingdom, textile operative, starter to experienced pay | 22000--29000 | GBP a year | UK-NCS-TX",
"uk-hours | United Kingdom, textile operative: 37 to 40 hours a week, on shifts | 37--40 | hours a week | UK-NCS-TX",
"uk-app | United Kingdom, textile manufacturing operative apprenticeship, level 2: between 1 and 2 years; some GCSEs, usually with English and maths; direct application is possible | 1--2 | years | UK-NCS-TX",
"uk-useful | United Kingdom, textile operative: experience in textile manufacturing, sewing or knitting machine work useful, not essential | 1 | rule | UK-NCS-TX",
"uk-next | United Kingdom, textile operative: may move to machine maintenance or quality control after training, to production supervisor and then shift manager with experience | 4 | posts | UK-NCS-TX",
"uk-app-emp | England, textile manufacturing operative standard, written with Antich and Sons, A W Hainsworth and Sons, Burberry, Camira Fabrics and Heathcoats | 5 | employers | UK-ST0458",
"uk-spin | Great Britain, spinning: guarded wheels and drives, interlocks on high-speed frames, written safe systems where ends are still pieced by hand, no loose clothing, jewellery or loose hair | 4 | rules | UK-HSE-SP",
"uk-weave | Great Britain, weaving: moving parts of the shedding mechanism enclosed or out of reach, start buttons distinguishable by touch, power locked off for repairs | 3 | rules | UK-HSE-WV",
"uk-dust | Great Britain, textiles: cotton dust can cause byssinosis; wool and cotton dust can cause occupational asthma and irritation; the dusty steps are the opening, blending and carding of the fibres, and for cotton also spinning and winding | 1 | rule | UK-HSE-DU",
"uk-noise | Great Britain: noise is one of the commonest health problems of the textile industry, and builds up over time | 1 | rule | UK-HSE-NO",
"es-cycle | Spain, Técnico en Fabricación y Ennoblecimiento de Productos Textiles (middle grade), length; posts named: operator of machines that prepare, open and mix fibres, spinning operator, operator of warping and sizing, of shuttle and jacquard looms, of circular knitting machines, of nonwovens, of desizing and bleaching | 2000 | hours | ES-RD1591",
"es-cut | Spain 2025, same cycle, cut-off mark of the main group at the public schools IES de Terrassa, IES Jaume I (Ontinyent) and IES Milà i Fontanals (Igualada): everyone admitted | 5.00 | mark out of 10 | ES-EDU-TX",
]
R+=[
"us-setup | United States, textile machine operators: study loom patterns, samples and specification sheets; install and align needles, guides and cutters; adjust heat, tension and speed; run tests and take samples | 4 | tasks | US-ONET-TX",
"us-team | United States, textile machine operators for whom work in a team is extremely important | 34 | % | US-ONET-TX",
"us-cuts | United States, textile machine operators exposed to minor cuts, burns or stings every day 46, never 47 | 46 / 47 | % | US-ONET-TX",
"us-air | United States, textile machine operators who work every day in heated or cooled rooms | 63 | % | US-ONET-TX",
]
S+=[
('FR-LMD', 'La Martinière Diderot (Lyon), BTS Innovation textile', 'https://www.lamartinierediderot.fr/bts-innovation-textile/'),
('FR-PS-8202', 'Parcoursup, BTS Innovations textiles, option Traitements, lycée La Martinière-Diderot, figures of 2026', 'https://dossier.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod=8202'),
('FR-CIDJ-TX', 'CIDJ, Conducteur de machines de fabrication de produits textiles', 'https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-machines-de-fabrication-de-produits-textiles'),
]
R+=[
'fr-tech | France, BTS Innovation textile, La Martinière Diderot: options structures (yarns and fabrics) and treatments (dyeing, printing, finishing); placements of 4 weeks at the end of the first year and 6 in the second; leads to production manager, quality technician, technical sales | 2 | years | FR-LMD',
'fr-tech-adm | France, same course, option treatments, 2026: 15 places, 123 applicants, 73 ranked, 60 received an offer, 11 entered | 15 | places | FR-PS-8202',
'fr-cidj | France, textile machine operator: open without a diploma, although a CAP or a bac pro helps; loads bobbins or fabric, starts, sets and programs the machines, first-level maintenance, fills in the production report; works in crews (2x8, 3x8) in noise, mostly in small and medium firms; the experienced coordinate operators; next team leader, workshop or production manager | 1 | description | FR-CIDJ-TX',
]
