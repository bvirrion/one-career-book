import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="meat-process-worker"; prefix="meatpw"; title="Meat process worker"
intro="""Pay: indicative cells in France, the later points of Brazil, India, Indonesia, the US and the UK.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `foodop`, `plineop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("625D","Opérateurs de la transformation des viandes")
_n="meatpw:nl-cao meatpw:nl-place"
nl=[(2452.48,2452.48,"month",12,2026,"A",_n,"Meat-products agreement, tables of 1 March 2026 for 36 hours a week, group D (routine worker, such as a trimmer of hams and shoulders), placing assumed, a step a year; 8\\,\\% holiday allowance and shift pay on top.","group D, first step"),
    (2828.11,2887.99,"month",12,2026,"A",_n,"","group D, steps 2 and 3"),(2945.15,2945.15,"month",12,2026,"A",_n,"","group D, step 5"),(3059.48,3059.48,"month",12,2026,"A",_n,"","group D, top step (9)")]
_e="meatpw:es-cao meatpw:es-place"
es=[(20459.93,20459.93,"year","",2025,"A",_e,"National agreement of the meat industries, tables of 2025, the last ones published: assistant, second-class then first-class worker, placing assumed; seniority and night pay on top.","assistant"),
    (21083.40,21083.40,"year","",2025,"A",_e,"","second class")]+[(21393.23,21393.23,"year","",2025,"A",_e,"","first class")]*2
_p="meatpw:pt-ancave meatpw:pt-do elec:pt-14"
pt=[(930,930,"month",14,2026,"A",_p,"Agreement of the poultry slaughter and processing industry, March 2026, group VI, meat-processing operator, a single rate; 14 payments." if i==0 else "","group VI") for i in range(4)]
br=br_range("meatpw",1621.00,2250.04,"minw:br-sm","indpay:br-pr-3","From the national minimum wage of 2026 to the regional floor of the state of Paraná for industrial production workers; 13 payments; later points add the 3\\,\\% every five years of a federal company's career plan.",R)
globals()["in"]=in_asi(); id=id_min(); sa=sa_w("c","assistant technician, a group that includes factory workers")
us=("51-3023","Slaughterers and Meat Packers",33340,36150,40130,46870,51090)
uk=("5431","Butchers")
S=SS("IP-BR-IMB")+[
("US-OOH-MEAT","US Bureau of Labor Statistics, Occupational Outlook Handbook, Meat, Poultry, and Fish Processing Workers","https://www.bls.gov/ooh/production/butchers-and-meat-cutters.htm"),
("US-ONET-SL","O*NET OnLine, Slaughterers and Meat Packers 51-3023.00, tasks and work context","https://www.onetonline.org/link/details/51-3023.00"),
("US-ONET-CT","O*NET OnLine, Meat, Poultry, and Fish Cutters and Trimmers 51-3022.00, tasks and work context","https://www.onetonline.org/link/details/51-3022.00"),
("UK-COC","GOV.UK, Get a certificate of competence or licence to slaughter or kill animals","https://www.gov.uk/guidance/get-a-certificate-of-competence-or-licence-to-slaughter-or-kill-animals"),
("UK-COC-FULL","GOV.UK, Apply for a full Certificate of Competence to slaughter or kill animals","https://www.gov.uk/guidance/apply-for-a-full-certificate-of-competence-to-slaughter-or-kill-animals"),
("UK-COC-TEMP","GOV.UK, Apply for a temporary Certificate of Competence to slaughter or kill animals","https://www.gov.uk/guidance/apply-for-a-temporary-certificate-of-competence-to-slaughter-or-kill-animals"),
("UK-SE-LIST","Skills England, list of apprenticeships","https://skillsengland.education.gov.uk/apprenticeships/?keywords=butcher"),
("UK-HSE-FOOD","Health and Safety Executive, common risks in food and drink manufacturing industries","https://www.hse.gov.uk/food/industries/"),
("FR-INRS-V","INRS, Filière viandes","https://www.inrs.fr/metiers/agroalimentaire/filiere-viande.html"),
("FR-RNCP-42067","France compétences, RNCP42067, CQP Opérateur en première transformation des viandes","https://www.francecompetences.fr/recherche/rncp/42067/"),
("NL-FNV-VLEES","FNV, cao Vleeswarenindustrie, 1 March 2026 to 28 February 2027","https://www.fnv.nl/getmedia/7ebb6ac8-412b-4e6e-8f5a-973588ccad73/510-vleeswarenindustrie-cao-01-03-2026-tm-28-02-2027-v14102026.pdf?ext=.pdf"),
("NL-SBB-VERS","SBB, certificate supplement Medewerker versindustrie, crebo 25568","https://s-bb.nl/media/gdmfoj0y/medewerker-versindustrie-25568-1718-nl.pdf"),
("ES-BOE-CARN","BOE-A-2025-13965, Convenio colectivo estatal de industrias cárnicas","https://www.boe.es/buscar/doc.php?id=BOE-A-2025-13965"),
("ES-BOE-CARN26","BOE-A-2026-3593, industrias cárnicas, the tables of 2025 become definitive","https://www.boe.es/boe/dias/2026/02/16/pdfs/BOE-A-2026-3593.pdf"),
("ES-RD646","Real Decreto 646/2011 (BOE-A-2011-9931), certificate INAI0208 Sacrificio, faenado y despiece de animales","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-9931"),
("PT-BTE9","Boletim do Trabalho e Emprego 9, 8 March 2026, agreement ANCAVE--SETAAB","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf"),
("BR-NR36","Brazil, regulatory standard NR-36, slaughter and meat processing, 2024 text","https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-36-atualizada-2024.pdf"),
("BR-FIC","Brazil, guide of federal short courses (as read for `indrt`)","sources/ledger/study-industrial-routes.md"),
("SA-MEWA-AGR","Ministry of Environment, Water and Agriculture, Implementing Regulations of the Agriculture Law","https://www.mewa.gov.sa/en/Ministry/AboutMinistry/RulesAndConditions/RulesLibrary/Docs/Implementing%20Regulations%20of%20The%20Agriculture%20Law.pdf"),
("ID-UGM","Universitas Gadjah Mada, training and competence test of halal slaughterers, May 2025","https://ugm.ac.id/id/berita/44-peserta-ikuti-pelatihan-dan-uji-kompetensi-juleha/"),
("ID-BPJPH","BPJPH, need for halal slaughterers, November 2025","https://bpjph.halal.go.id/read/sestama-bpjph-kebutuhan-juru-sembelih-halal-semakin-mendesak-di-tengah-persaingan-produk-halal-global"),
("IN-FICSI","Food Industry Capacity and Skill Initiative, list of qualifications with practical guides","https://www.ficsi.in/practical-guides"),
]
R+=[
"us-ooh | United States, meat, poultry and fish processing workers, jobs in 2025: 359,300, of which cutters and trimmers 149,800, butchers and meat cutters 138,400, slaughterers and meat packers 71,200; half work in animal slaughtering and processing, 35 % in food retail | 359300 | jobs | US-OOH-MEAT",
"us-ooh-do | United States: slaughterers prepare live animals, do specialised slaughtering tasks, saw carcasses into smaller portions, separate edible from inedible parts; cutters and trimmers do routine cutting by hand and remove defects | 2 | jobs described | US-OOH-MEAT",
"us-ooh-env | United States: long periods in rooms at about 40 degrees Fahrenheit; standing, repetitive cuts, carcasses or boxes that may weigh more than 50 pounds; cut-resistant gloves, heavy aprons, non-slip footwear; butchers, cutters and trimmers have some of the highest rates of injury and illness of all occupations | 40 / 50 | degrees F / pounds | US-OOH-MEAT",
"us-ooh-train | United States: no diploma usually required, some employers prefer a high-school diploma; the trade is learnt on the job, with training in food safety | 1 rule | rule | US-OOH-MEAT",
"us-ooh-pay | United States, median pay May 2025: slaughterers and meat packers 40,130; butchers and meat cutters 40,140; cutters and trimmers 38,300 | 38300--40140 | USD a year | US-OOH-MEAT",
"us-ooh-look | United States, projected change in jobs 2025--2035: slaughterers and meat packers 2, cutters and trimmers 6, all meat processing workers 4; about 39,800 openings a year; cutting is not easily automated, machines limit the need for slaughterers | 2 / 6 | % | US-OOH-MEAT",
"us-tasks | United States, slaughterers and meat packers: remove bones and cut meat into standard cuts; tend assembly lines, making a few of the many cuts that a carcass needs; shackle, bleed, open, eviscerate and trim | 5 | tasks | US-ONET-SL",
"us-tasks-c | United States, cutters and trimmers: cut and trim with knives, saws and bandsaws; weigh and tag; inspect for defects and bruises; separate meat and by-products; prepare cuts for retail | 5 | tasks | US-ONET-CT",
"us-ppe | United States, slaughterers and meat packers who wear common protective equipment every day | 96 | % | US-ONET-SL",
"us-stand | United States, slaughterers and meat packers who stand almost all the time 77; cutters and trimmers 100 | 77 / 100 | % | US-ONET-SL",
"us-pace | United States, slaughterers and meat packers for whom keeping pace with the equipment is extremely important 57, important 20 | 57 | % | US-ONET-SL",
"us-week | United States, slaughterers and meat packers who work more than 40 hours a week 58, 40 hours 26 | 58 / 26 | % | US-ONET-SL",
"us-serious | United States, slaughterers and meat packers for whom an error would be extremely serious 39, serious 49 | 39 / 49 | % | US-ONET-SL",
"us-team | United States, slaughterers and meat packers for whom work in a team is extremely important 62, very important 32 | 62 / 32 | % | US-ONET-SL",
"us-rep | United States, cutters and trimmers making repetitive motions almost all the time | 89 | % | US-ONET-CT",
"us-press | United States, cutters and trimmers under time pressure every day | 86 | % | US-ONET-CT",
"us-cold | United States, cutters and trimmers exposed to very hot or cold temperatures every day | 62 | % | US-ONET-CT",
"uk-coc | England and Wales: a certificate of competence, or a temporary one, is needed to handle, restrain, stun, shackle or bleed animals, to check stunning and to slaughter by religious rite in an approved slaughterhouse; it names the operation, the animals and, for stunning, the equipment | 1 rule | rule | UK-COC",
"uk-coc-age | England and Wales, minimum age for the certificate; at 16 or 17 only for the care of animals before restraint and for shackling live poultry | 18 | years | UK-COC",
"uk-coc-fee | England and Wales, fee of the first full certificate of competence | 25 | GBP | UK-COC-FULL",
"uk-coc-temp | England and Wales, temporary certificate: for a worker registered on an approved course and supervised by a holder of the full certificate, valid for | 3 | months | UK-COC-TEMP",
"uk-app | England: the level-2 abattoir worker apprenticeship (typical length 16 months) was retired on 18 April 2024 | 16 | months | UK-SE-LIST",
"uk-hse | Great Britain, main causes of injury and ill health in work with meat, poultry and fish: hand tools including knives, especially during boning; lifting heavy and awkward loads; wet or greasy floors; machines such as bandsaws, derinders and skinning machines; upper-limb disorders from cutting and boning; noise; infections; long work at low temperature | 10 | causes | UK-HSE-FOOD",
"uk-place | United Kingdom: the ASHE group 5431 Butchers taken for the worker trained with the knife, instead of the group of food process operatives (8111), chosen by this book | 5431 | SOC 2020 | ONS-ASHE-T14",
"fr-inrs | France, meat industry: accidents at work 2 to 3 times the national average; slaughter and cutting in 2008: 150 accidents with days off per 1,000 employees, against 38 on average; high turnover and absence | 150 / 38 | per 1,000 employees | FR-INRS-V",
"fr-inrs-slip | France, meat industry, share of slips and falls on the level in accidents with days off | 20 | % | FR-INRS-V",
"fr-inrs-knife | France, meat industry: a knife that is badly kept loses its edge quickly, so that the movements become more numerous and harder; sharpening is to be part of the working time and posts are to rotate | 1 rule | rule | FR-INRS-V",
"fr-cqp | France, CQP Opérateur en première transformation des viandes, level 3: slaughter line, carcass preparation, tripe and offal; candidates are attached to a firm of the meat branch; a certificate of competence for the protection of animals at killing may be asked, depending on the task | 3 | level | FR-RNCP-42067",
"nl-cao | Netherlands, meat-products agreement, monthly pay from 1 March 2026 for 36 hours a week, group D by years in the job: 1: 2,452.48; 2: 2,828.11; 3: 2,887.99; 4: 2,915.21; 5: 2,945.15; 6: 2,975.09; 7: 3,002.31; 8: 3,032.26; 9: 3,059.48 | 2452.48--3059.48 | EUR a month | NL-FNV-VLEES",
"nl-cao-g | Netherlands, same agreement, top step of other groups: C 3,026.81; E 3,092.14; F 3,116.64; G 3,192.85 | 3026.81--3192.85 | EUR a month | NL-FNV-VLEES",
"nl-groups | Netherlands, same agreement: group C simple work in stables, slaughterhouse and gut room; D routine workers who carry out several operations, such as trimmers of hams and shoulders; E skilled all-round workers; G those who lead a small group in the cutting halls | 4 | groups | NL-FNV-VLEES",
"nl-shift | Netherlands, same agreement, supplement for work in two shifts 14, in three shifts 20 | 14 / 20 | % | NL-FNV-VLEES",
"nl-hol | Netherlands, same agreement, holiday allowance | 8 | % | NL-FNV-VLEES",
"nl-place | Netherlands: the meat worker placed in group D from entry to ten years, first step at entry, assumed by this book | D | group | NL-FNV-VLEES",
"nl-mbo | Netherlands, Medewerker versindustrie, mbo level 2: production work with meat, poultry, fish, fruit and vegetables, and the slaughter of cattle, calves or pigs; average length | 2 | years | NL-SBB-VERS",
"es-cao | Spain, meat industries, yearly pay 2025: assistants 20,459.93 (20,459.925 in the table); second-class workers 21,083.40; first-class workers 21,393.23 (21,393.225); foremen 22,615.10; labourers 19,804.15; made definitive in February 2026, no table of 2026 found | 20459.93--21393.23 | EUR a year | ES-BOE-CARN",
"es-def | Spain, meat industries: the provisional tables of 2025 became the definitive ones, the base of any rise for 2026 | 1 rule | rule | ES-BOE-CARN26",
"es-week | Spain, meat industries, yearly working time from 2025 | 1748 | hours a year | ES-BOE-CARN",
"es-place | Spain, meat agreement: assistant at entry, second-class worker after two or three years, first-class from five years, assumed by this book | 3 | steps | ES-BOE-CARN",
"es-cert | Spain, professional certificate INAI0208 Sacrificio, faenado y despiece de animales, level 2: total hours, 80 of them in a firm | 470 | hours | ES-RD646",
"pt-ancave | Portugal, poultry slaughter and processing, pay table of the agreement published on 8 March 2026: group VI (meat-processing operator) 930; group V 934; group I (slaughterhouse foreman) 1,056; the seniority supplement is only for workers hired before May 2014 | 930--1056 | EUR a month | PT-BTE9",
"pt-ancave-n | Portugal, same agreement: firms 46 and workers 6,500 covered; 40 hours a week | 6500 | workers | PT-BTE9",
"pt-do | Portugal, same agreement, meat-processing operator: cuts carcasses into pieces, bones and cleans them with the right techniques and tools, and takes part in processing | 1 | definition | PT-BTE9",
"br-cold | Brazil, slaughter and meat processing: after 1 hour 40 minutes of continuous work in an artificially cold place, rest of | 20 | minutes | BR-NR36",
"br-pause | Brazil, same standard, pauses for repetitive or straining work: 20 minutes in a day of up to 6 hours, 45 up to 7 hours 20, 60 up to 8 hours 48, in parts of 10 to 20 minutes, counted as working time | 20--60 | minutes a day | BR-NR36",
"br-mag | Brazil, federal short course Magarefe (slaughterman), entry without completed lower secondary school | 200 | hours | BR-FIC",
"br-oper | Brazil, federal short course Operador de Processos de Produção de Carnes e Derivados, entry without completed primary school | 390 | hours | BR-FIC",
"sa-cert | Saudi Arabia: a slaughterer holds a professional certificate that authorises slaughter and a valid health certificate; slaughterhouse workers are examined before they are hired, and again regularly, and know the requirements of slaughter under Sharia | 1 rule | rule | SA-MEWA-AGR",
"id-ugm | Indonesia, training of halal slaughterers with a competence test at Universitas Gadjah Mada, May 2025, 44 participants | 3 | days | ID-UGM",
"id-need | Indonesia: the halal agency says that demand for certified halal slaughterers rose significantly once halal certification became compulsory; the national work competency standard is the reference | 1 rule | rule | ID-BPJPH",
"in-meat | India, food-industry skill council: food-safety training Advance for Meat Products among its courses | listed | rule | IN-FICSI",
]
S+=[
('FR-CMAB', 'CMA Formation Bretagne, CAP Boucher', 'https://www.cma-formation-bretagne.fr/diplomes/cap-boucher/'),
('FR-OBSAL', "Observatoire prospectif des métiers et des qualifications dans les métiers de l'alimentation, Synthèse des formations (data 2021/22)", 'https://www.observatoire-metiers-alimentation.fr/wp-content/uploads/2024/01/Synthese_Formations_alimentation-V28-08.pdf'),
]
R+=[
"fr-cap | France, CAP boucher in two years as an apprentice: 12 weeks a year at the centre, 40 in the firm; it leads to a butcher's shop, the meat counter of a supermarket, a processing workshop, an industrial firm or a canteen kitchen | 2 | years | FR-CMAB",
'fr-cap-out | France, CAP boucher, only by apprenticeship: 5,590 apprentices in 2021/22, 128 training centres in 2021, 81 % passed in 2021; 48 % went on studying, and the employment rate six months after the course was 68 % | 5590 | apprentices | FR-OBSAL',
]
