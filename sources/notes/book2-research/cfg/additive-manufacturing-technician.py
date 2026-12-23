import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="additive-manufacturing-technician"; prefix="addman"; title="Additive manufacturing technician"
intro="""Pay: collective agreements of metal and electrical industries in three countries, public scales in Brazil, India and Saudi Arabia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("474C","Techniciens de fabrication et de contrôle-qualité en construction mécanique et travail des métaux")
nl=nl_mt("e",(3002,3111,3154,3263,3411),"addman:nl-place","group E assumed")
_e="indpay:es-met-g4 addman:es-place"
es=[(22263.68,22263.68,"year","",2026,"A",_e,"Madrid metal agreement, 2026, yearly pay of groups 5, 4 and 3; the placing and the years are assumed.","group 5"),
    (23930.65,23930.65,"year","",2026,"A",_e,"","group 4"),(23930.65,23930.65,"year","",2026,"A",_e,"","group 4"),(26768.79,26768.79,"year","",2026,"A",_e,"","group 3")]
_p="indpay:pt-ani-to elec:pt-14 addman:pt-place"
pt=[(1108,1108,"month",14,2026,"A",_p,"Electrical and electronic goods agreement, April 2026: operational technician by years in the grade; 14 payments.","years 1 and 2"),
    (1108,1223,"month",14,2026,"A",_p,"","years 1 to 4"),(1244,1244,"month",14,2026,"A",_p,"","years 5 and 6"),(1373,1373,"month",14,2026,"A",_p,"","over six years")]
br=br_range("addman",2642.33,2642.33,"indpay:br-imb-tec","indpay:br-imb-tec","Federal defence company IMBEL, April 2026: first pay step of a specialised industrial technician; 13 payments.",R)
globals()["in"]=in_matrix(2,"indpay:in-vitm addman:in-place","Pay level 2 of central government with dearness allowance: technician with a trade certificate in a public science museum.")
id=id_min()
sa=sa_w("c","assistant technician with a training certificate")
us=("17-3026","Industrial Engineering Technologists and Technicians",47300,55760,66120,80280,99150)
uk=("3119","Science, engineering and production technicians n.e.c.")
S=SS("IP-BR-IMB","IP-IN-7CPC","IP-NL-MT","IP-ES-MET","IP-PT-ANI","NL-CBS-86355","ES-EES-OCC","UK-ASHE-T14")+[
("US-ONET-IE","O*NET OnLine, Industrial Engineering Technologists and Technicians 17-3026.00","https://www.onetonline.org/link/details/17-3026.00"),
("UK-NCS-3D","National Careers Service, job profile 3D printing technician","https://nationalcareers.service.gov.uk/job-profiles/3d-printing-technician"),
("ES-RD280","Real Decreto 280/2021, curso de especialización en Fabricación aditiva","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-8974"),
("FR-RNCP41288","France compétences, RNCP41288, CQP Opérateur en fabrication additive : poudres métalliques ou polymères ou sables","https://www.francecompetences.fr/recherche/rncp/41288/"),
("FR-RNCP36168","France compétences, RNCP36168, technicien supérieur en fabrication additive","https://www.francecompetences.fr/recherche/rncp/36168/"),
("FR-INRS-ED144","INRS, ED 144, Fabrication additive ou impression 3D utilisant les poudres métalliques","https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-144.pdf"),
("FR-INRS-FA","INRS, Fabrication additive, ce qu'il faut retenir","https://www.inrs.fr/risques/fabrication-additive/ce-qu-il-faut-retenir.html"),
("NL-SBB-APV","SBB, certificate supplement, Allround precisieverspaner (crebo 25624)","https://www.s-bb.nl/media/bvunynd4/allround-precisieverspaner-25624-nl.pdf"),
("SA-UJ","University of Jeddah, Applied College, 3D Printing Technology","https://ac.uj.edu.sa/en/3d-printing-technology"),
("BR-CTI","Governo Federal, treinamento em técnicas de manufatura aditiva, CTI Renato Archer","https://www.gov.br/pt-br/servicos/solicitar-treinamento-em-tecnicas-de-manufatura-aditiva-cti-renato-archer"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: additive manufacturing technician placed in group E, assumed by this book | 1 | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 5 at entry, group 4 from two years, group 3 after ten, assumed by this book | 3 | groups | IP-ES-MET",
"pt-place | Portugal, electrical and electronic goods agreement: no post names the printing of parts; the operational technician is taken, assumed by this book | 1 | grade | IP-PT-ANI",
"in-place | India, a technician of level 2 with a one-year trade certificate and two years of experience, taken for a holder of the one-year ITI trade, assumed by this book | 1 | level | IP-IN-7CPC",
"uk-tasks | United Kingdom, 3D printing technician: transfers design files to the printer, loads plastics, resins or metal powders, programs scanning and print settings, runs and watches the printing, cleans, sands, polishes and finishes, checks quality, maintains printers and scanners | 7 | tasks | UK-NCS-3D",
"uk-ncs | United Kingdom, 3D printing technician, starter to experienced pay | 27000--45000 | GBP a year | UK-NCS-3D",
"uk-hours | United Kingdom, 3D printing technician: 37 to 42 hours a week, between 8 am and 6 pm, on a rota | 37--42 | hours a week | UK-NCS-3D",
"uk-routes | United Kingdom, 3D printing technician: degree, foundation degree or higher national diploma (3D design, engineering, materials science); college course or T Level; apprenticeship; or start as an assistant and train on the job; experience in manufacturing, model making or printing helps | 4 | routes | UK-NCS-3D",
"uk-app | United Kingdom, apprenticeships named: Engineering Technician and Engineering and Manufacturing Support Technician (level 3), Lean Manufacturing Operative (level 2); 5 GCSEs at grades 9 to 4 with English and maths for level 3; 1 or 2 A levels for a foundation degree | 5 | GCSEs | UK-NCS-3D",
"uk-home | United Kingdom, the careers service suggests a home printer and online tutorials to learn the basics | 1 | suggestion | UK-NCS-3D",
"uk-place | United Kingdom, 3D printing technician: manufacturing plant, workshop or creative studio; may be noisy; protective clothing | 3 | places | UK-NCS-3D",
"uk-next | United Kingdom, 3D printing technician: may move to prototype and product design, research on materials and processes, printing software, or specialise in prosthetics, architectural models or car parts | 4 | moves | UK-NCS-3D",
"us-jobs | United States, industrial engineering technicians, employees in 2025; openings a year 6,600; growth to 2035 3 to 4 % | 76700 | jobs | US-ONET-IE",
"us-title | United States: 3D printing technician and additive manufacturing technician are among the seven registered apprenticeship titles of the occupation | 7 | titles | US-ONET-IE",
"us-exact | United States, industrial engineering technicians for whom being exact is extremely important | 51 | % | US-ONET-IE",
"us-week | United States, industrial engineering technicians who work 40 hours a week 54, more than 40 hours 43 | 54 / 43 | % | US-ONET-IE",
"us-sit | United States, industrial engineering technicians who sit about half the time 37, stand about half the time 41 | 37 / 41 | % | US-ONET-IE",
"us-ac | United States, industrial engineering technicians who work every day in heated or cooled rooms | 69 | % | US-ONET-IE",
"us-noise | United States, industrial engineering technicians exposed to disturbing noise every day | 46 | % | US-ONET-IE",
"us-press | United States, industrial engineering technicians under time pressure every day 27, once a week or more 34 | 27 / 34 | % | US-ONET-IE",
"us-team | United States, industrial engineering technicians for whom team work is extremely important | 65 | % | US-ONET-IE",
"us-mail | United States, industrial engineering technicians who use e-mail every day | 86 | % | US-ONET-IE",
"us-zone | United States, same occupation: preparation of medium length, by vocational school, experience at work or an associate's degree | 1 | rule | US-ONET-IE",
"fr-op | France, CQP opérateur en fabrication additive (powders of metal or polymer, or sand), level 3: receives and checks materials; loads the print file supplied; prepares the powder; checks scrapers, filters and build plates; sets and watches the machine; removes the powder in the machine or in a station; recycles powder; prepares parts for finishing and control; first-line maintenance | 3 | level | FR-RNCP41288",
"fr-why | France, same sheet: parts for aircraft (lighter, very complex shapes) and custom medical devices (implants, prostheses); mostly small series and parts of high value; a part is made in one go, with no remelting if something goes wrong; machines still very expensive | 1 | description | FR-RNCP41288",
"fr-tech | France, technicien supérieur en fabrication additive: studies feasibility, draws or repairs the 3D model, scans an existing part to copy it, chooses material, prints prototypes, sets the parameters, makes the parts, presents the solution to customers; may work on restoring works of art or replacement parts | 1 | description | FR-RNCP36168",
"fr-powder | France, metal powders: most are a health risk if breathed or on the skin; for most the risk of fire and explosion adds to it; preparing and recovering powder, finishing and maintenance expose workers more than the printing; closed circuit, extraction, organisation of the work | 1 | rule | FR-INRS-ED144",
"fr-proc | France, additive manufacturing: seven families of processes in the standard ISO/ASTM 52900; three of them can use metal powder, the most widespread is powder bed fusion | 7 | processes | FR-INRS-ED144",
"fr-inrs | France, additive manufacturing: parts built by adding layers, from a file drawn on a computer or scanned; plastics, metals, ceramics as powder, wire or liquid; first for prototypes, now also for working parts; risks of burns, falls, muscle and joint trouble, solvents and flammable powders such as titanium | 1 | description | FR-INRS-FA",
"es-spec | Spain, specialisation course Fabricación aditiva, length; for holders of higher technician diplomas, from mechanical production and moulding to hearing-aid fitting, footwear, prosthetics, kitchen management and make-up; posts: expert in additive manufacturing systems, 3D printing, product design for printing, 3D scanning, rapid prototyping | 600 | hours | ES-RD280",
"nl-apv | Netherlands, Allround precisieverspaner, mbo level 3 qualification of precision technology: prepares and carries out machining, writes and tests CNC programs, measures; works in a workshop or clean room for transport, medical, optical, aerospace and high-tech firms | 3 | level | NL-SBB-APV",
"sa-uj | Saudi Arabia, University of Jeddah, Applied College, diploma in 3D printing technology: design for printing, running, maintenance and repair of the machines, finishing | 1 | diploma | SA-UJ",
"br-cti | Brazil, federal research centre CTI Renato Archer: training on request, paid or exchanged, in printing techniques (powder bed, extrusion, resin) with metals, polymers and ceramics, for researchers, students, companies and inventors | 1 | service | BR-CTI",
"us-edu | United States, industrial engineering technicians: respondents who say a new hire needs a bachelor's degree 53, a two-year degree 29 | 53 / 29 | % | US-ONET-IE",
"fr-gas | France, metal powders: argon or nitrogen keeps some metals from oxidising or catching fire; a leak, or a machine opened too early, lowers the oxygen in the air of the room | 1 | rule | FR-INRS-ED144",
"fr-ppe | France, metal powders: nitrile gloves, mask with P2 or P3 filter, antistatic protective clothing and shoes, access limited to authorised people; most of the powders form hydrogen with water; oxides of nickel, chromium and cobalt cause cancer | 1 | rule | FR-INRS-ED144",
"fr-acc | France, CQP opérateur en fabrication additive: entry after an assessment of the candidate's skills | 1 | rule | FR-RNCP41288",
"fr-posts | France, posts of the technicien supérieur en fabrication additive: production technician in 3D printing, prototyping technician, machining and additive manufacturing technician, fab lab technician; electrical safety authorisation from the employer for non-electricians | 5 | posts | FR-RNCP36168",
"es-why | Spain, same decree: industry uses additive manufacturing on a growing scale, for tools and for finished parts; it allows complex shapes that the usual processes did not, and lighter structures | 1 | reason | ES-RD280",
"es-school | Spain, schools that offer the specialisation must teach at least one of the diplomas that give access to it | 1 | rule | ES-RD280",
"fr-watch | France, technicien supérieur en fabrication additive: keeps a permanent watch on new technologies and materials | 1 | task | FR-RNCP36168",
"fr-solv | France, additive manufacturing: solvents such as acetone and isopropanol, and powders such as titanium, can catch fire | 1 | rule | FR-INRS-FA",
]
S+=[("UK-SE-0457","Skills England, apprenticeship standard Engineering technician (version for delivery in December 2026)","https://skillsengland.education.gov.uk/apprenticeships/st0457-v1-6")]
R+=["uk-std | England, apprenticeship standard Engineering technician, level 3: typical duration, without the assessment | 42 | months | UK-SE-0457"]
