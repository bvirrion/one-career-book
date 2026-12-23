import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="sewing-machinist"; prefix="sewmac"; title="Sewing machinist"
intro="""Pay: clothing agreements in four countries, public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("627B","Ouvriers qualifiés de la coupe des vêtements et de l'habillement, autres opérateurs de confection qualifiés")
nl=nl_mitt(2,4,"indpay:nl-mitt indpay:nl-mitt-sew indpay:nl-mitt-hours","Fashion, interior, carpet and textile agreement, April 2026, from group 2 (sewing-room worker) to group 4 (sample sewer), a step a year; 38 hours a week; 8\\,\\% holiday allowance on top.","groups 2 to 4")
es=es_tex(((1140.65,1140.65),(1196.39,1196.39),(1196.39,1250.62),(1250.62,1283.21)),0.03,"indpay:es-tex-conf indpay:es-tex-rule minw:es-smi sewmac:es-place","National textile agreement, clothing industry, 2026: second craftsman, then first and specialised, with the agreement's bonuses; 14 payments.",("second craftsman","first craftsman","first craftsman, second specialised","specialised craftsman"))
_p="indpay:pt-vest indpay:pt-vest-def indpay:pt-vest-car elec:pt-14"
pt=[(921,921,"month",14,2026,"A",_p,"Clothing agreement, April 2026: sewer, specialised sewer after two years, then qualified sewer, printed at ten years though the post depends on the work done; 14 payments.","sewer"),
    (922,922,"month",14,2026,"A",_p,"","specialised sewer"),(922,922,"month",14,2026,"A",_p,"","specialised sewer"),(924,924,"month",14,2026,"A",_p,"","qualified sewer")]
br=br_floor("sewmac",R,1969.00,2101.00,"indpay:br-sc-vest","Clothing convention of Blumenau, Santa Catarina, October 2026: least pay on hiring and after 90 days; 13 payments.")
globals()["in"]=in_asi()
id=id_sector("sewmac",R,2500000,3701709,"indpay:id-jt-dist","indpay:id-jt-dist","The 2026 minimum wages of the districts of Central Java, from Sukoharjo to the city of Semarang.")
sa=sa_w("b","craftsmen, tailors among them")
us=("51-6031","Sewing Machine Operators",27860,31960,36670,42830,47840)
uk=("8146","Sewing machinists")
S=SS("IP-ID-JT","IP-IN-ASI","IP-BR-SCT","IP-ES-TEXB","IP-PT-FES","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-ONET-SW","O*NET OnLine, Sewing Machine Operators 51-6031.00","https://www.onetonline.org/link/details/51-6031.00"),
("UK-NCS-SW","National Careers Service, job profile Sewing machinist","https://nationalcareers.service.gov.uk/job-profiles/sewing-machinist"),
("UK-ST0549","Skills England, apprenticeship standard ST0549 Sewing machinist","https://skillsengland.education.gov.uk/apprenticeships/st0549-v1-2"),
("UK-HSE-SW","Health and Safety Executive, textiles: sewing machines","https://www.hse.gov.uk/textiles/machinery/sewing-machines.htm"),
("ES-RD955","Real Decreto 955/2008, título de Técnico en Confección y Moda","https://www.boe.es/buscar/doc.php?id=BOE-A-2008-10638"),
("ES-EDU-CM","Educaweb, notas de corte, Técnico en Confección y Moda, Andalucía, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-medio/textil-confeccion-piel/tecnico-confeccion-moda/andalucia/"),
]
R+=[
"es-place | Spain, clothing industry: second craftsman at entry, first craftsman from two years, specialised craftsman from five to ten, the years assumed by this book | 3 | posts | IP-ES-TEXB",
"us-tasks | United States, sewing machine operators: watch for defective stitching, thread breaks and machine faults; place spools, insert bobbins and thread the machine; position items under the needle; guide garment parts under needle and presser foot; match cloth pieces, dye lots and patterns; fold or stretch edges; remove finished items | 7 | tasks | US-ONET-SW",
"us-jobs | United States, sewing machine operators, employees in 2025; openings a year 9,800; the number of jobs is projected to fall until 2035 | 117200 | jobs | US-ONET-SW",
"us-hands | United States, operators who use their hands almost all the time | 84 | % | US-ONET-SW",
"us-rep | United States, operators who make repetitive motions almost all the time | 71 | % | US-ONET-SW",
"us-sit | United States, operators who sit almost all the time | 70 | % | US-ONET-SW",
"us-press | United States, operators under time pressure every day | 62 | % | US-ONET-SW",
"us-noise | United States, operators exposed to disturbing noise every day 33, never 48 | 33 / 48 | % | US-ONET-SW",
"us-week | United States, operators whose usual week is 40 hours 64, more than 40 hours 25 | 64 / 25 | % | US-ONET-SW",
"us-auto | United States, operators whose job is not automated at all 46, slightly automated 26 | 46 / 26 | % | US-ONET-SW",
"us-entry | United States, operators: a high-school diploma, or less | 1 | rule | US-ONET-SW",
"uk-tasks | United Kingdom, sewing machinist: follows instructions for each job; uses different yarns and fabrics; changes machine settings and needles; stitches clothes, product samples, upholstery; checks work against the pattern instructions; quality checks; cleans and oils machines | 7 | tasks | UK-NCS-SW",
"uk-place | United Kingdom, sewing machinist: factory, creative studio or home; the place may be noisy | 3 | places | UK-NCS-SW",
"uk-ncs | United Kingdom, sewing machinist, starter to experienced pay | 23000--27000 | GBP a year | UK-NCS-SW",
"uk-hours | United Kingdom, sewing machinist, typical week | 38--42 | hours a week | UK-NCS-SW",
"uk-app | United Kingdom, apprenticeships: sewing machinist level 2 (some GCSEs) and garment maker level 3 (5 GCSEs at grades 9 to 4); direct application is possible | 2 | levels | UK-NCS-SW",
"uk-next | United Kingdom, sewing machinist: with experience workshop supervisor, trainer or production manager; or sample machinist for a designer, dressmaker or tailor | 4 | posts | UK-NCS-SW",
"uk-app-emp | England, sewing machinist standard, written among others with Brook Taverner, Cameron Balloons, David Nieper and DFS | 4 | employers | UK-ST0549",
"uk-hse | Great Britain, sewing machines: needle guards adjusted to each operator's finger size, weekly inspection of guards and needles, feet off the treadle when threading or changing needles, power off for adjustments, enough light, seats that allow a good posture | 6 | rules | UK-HSE-SW",
"es-cycle | Spain, Técnico en Confección y Moda (middle grade), length; posts named: operator of industrial sewing and embroidery machines, sewer-assembler, cutter of garments, marker, presser-finisher, assistant in tailoring and dressmaking | 2000 | hours | ES-RD955",
"es-cut | Spain 2025, Técnico en Confección y Moda, cut-off mark of the main group in Andalusia, eight public schools listed: IES Pablo Picasso (Seville) 5.95, IES Vicente Espinel (Málaga) 5.89, IES La Arboleda (Lepe) 5.58; IES Sierra Morena (Andújar), Guadalquivir (Córdoba), Colonial (Fuente Palmera), Carmen Pantión (Priego de Córdoba) and Luís Bueno Crespo (Armilla) 5.00 | 5.00--5.95 | mark out of 10 | ES-EDU-CM",
]
R+=[
"us-extra | United States, sewing machine operators: cut threads and excess cloth; choose thread and fasteners; attach tapes, elastic, buttons, zips; measure finished articles with rulers; record the quantities; repair items | 6 | tasks | US-ONET-SW",
"us-sched | United States, sewing machine operators with a regular schedule 65, irregular 33 | 65 / 33 | % | US-ONET-SW",
"us-bend | United States, sewing machine operators who bend or twist the body almost all the time | 34 | % | US-ONET-SW",
"us-pace | United States, sewing machine operators for whom the speed of the machine is extremely important for the pace 26, not important at all 24 | 26 / 24 | % | US-ONET-SW",
"us-error | United States, sewing machine operators for whom an error has no serious consequence | 56 | % | US-ONET-SW",
]
S+=[
('FR-CIDJ-CAP', 'CIDJ, Après la 3ème, pourquoi pas un CAP ?', 'https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap'),
('FR-SPF-ME', 'Savoir pour faire (committee of the French fashion and luxury industry), Mécanicienne couturière en confection (18 November 2022)', 'https://www.savoirpourfaire.fr/medias/metier-couturiere-confection'),
('FR-SPF-RE', 'Savoir pour faire, Recrutements: les branches Couture et Habillement', 'https://www.savoirpourfaire.fr/metiers-couture-habillement-recrutement'),
('FR-RNCP38729', 'France compétences, RNCP38729, bac pro Métiers de la couture et de la confection', 'https://www.francecompetences.fr/recherche/rncp/38729/'),
('FR-SEPR-C', 'SEPR (Lyon), bac pro Métiers de la couture et de la confection', 'https://www.sepr.edu/formations/bac-pro-metiers-de-la-couture-et-de-la-confection/'),
('FR-ISF-CO', 'Institut pour les Savoir-Faire Français, training directory, bac pro Métiers de la couture et de la confection', 'https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=couture%20et%20de%20la%20confection&training_type=initial'),
]
R+=[
'fr-job | France, sewing machinist (mécanicienne couturière en confection): does all or part of the operations that make a garment; assembles the fabrics on the sewing machine and checks the quality; patience, rigour, a good eye; asks for real technical skill | 1 | description | FR-SPF-ME',
'fr-cap | France, a CAP (here métiers de la mode) is prepared in two years after lower secondary, in a vocational lycée or as an apprentice | 2 | years | FR-CIDJ-CAP',
'fr-bac | France, bac pro Métiers de la couture et de la confection, length at the SEPR in Lyon, school route; 17 candidates registered in 2026, all routes together, 94.4 % passed; next step a BTS in fashion or work | 3 | years | FR-SEPR-C',
'fr-lyc | France, lycées listed for the bac pro, among them Heinlex (Saint-Nazaire), Léon Blum (Le Creusot), Jean Guéhenno (Fougères), François Clouet (Tours) | 4 | schools | FR-ISF-CO',
'fr-houses | France, holders of the bac pro sew for clothing, protective equipment, sport, medicine (lumbar belts, corsets, surgical drapes) and industry (tarpaulins, airbags, textile gaskets, packaging) | 5 | markets | FR-RNCP38729',
'fr-next | France, same diploma: may specialise as production inspector, cutting technician or production instructor; with further training production manager, pattern maker, prototype maker, workshop head | 7 | posts | FR-RNCP38729',
'fr-need | France, clothing branch: sewers, cutters, prototype makers and pattern makers are among the jobs firms struggle to fill; often permanent contracts; newcomers are accompanied on arrival | 4 | jobs | FR-SPF-RE',
]
R+=["fr-bac-do | France, same diploma: organises and sets the post, prepares the operations, makes the products within the time given and checks them, takes part in improving production | 4 | activities | FR-RNCP38729"]
