import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="miner"; prefix="miner"; title="Miner"
intro="""Pay: INSEE unit 621G (France); none in the Netherlands (last mine closed in 1974); company agreement of the Asturian fluorspar mines, 2026 (Spain); agreement of the extractive industry ANIET, 2026 (Portugal); wage floor of Vale, November 2025 (Brazil); legal minimum below ground in non-coal mines and starting pay of a mining sirdar, 2026 (India); sectoral minimum of coal mining in two districts of East Kalimantan (Indonesia); Saudi class C; 47-5041 (United States); ASHE 8132 (United Kingdom). Shared rows used: `minw`, `indpay`, `indrt`, `elec`, `ofs`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("621G","Mineurs de fond qualifiés et autres ouvriers qualifiés des industries d'extraction")
nl=("none","miner:nl-none")
_e="miner:es-base miner:es-inc miner:es-extra"
_s="miner:es-sen"
def _c(b,i,sen=0): return round(b*455+i*225+19.76*sen*455,2)
es=[(_c(35.8958,0.8*37.4685),_c(35.8958,0.9*37.4685),"year","",2026,"A",_e,"Company agreement of two fluorspar mines in Asturias, 2026: base pay for 455 days, the lowest output bonus for 225 days of work (assumed) and seniority; the posts for the years are assumed.","miner's helper"),
(_c(40.0089,37.4685),)*2+("year","",2026,"A",_e,"","driller's helper"),
(_c(41.3586,54.0768,.067),)*2+("year","",2026,"A",_e+" "+_s,"","driller, with the first seniority step"),
(_c(41.3586,54.0768,.1335),)*2+("year","",2026,"A",_e+" "+_s,"","driller, with the second seniority step")]
_p="miner:pt-tab elec:pt-14"
pt=[(925,925,"month",14,2026,"A",_p,"Agreement of the extractive industry, 2026, 14 payments; the groups for the years are assumed; the supplement for work below ground, set by each company, is not in it.","group VIII, helper"),
(1010,1010,"month",14,2026,"A",_p,"","group V, hammer operator"),(1010,1010,"month",14,2026,"A",_p,"","group V, operator of explosives"),(1180,1180,"month",14,2026,"A",_p,"","group IV, team leader")]
br=[(2225,2330,"month",13,2025,"A","miner:br-vale elec:br-13","Agreement 2025--2026 of the largest mining company, Vale: lowest pay of trainees and of all other posts, 13 payments.","wage floors")]
for p,k,t in (("2-3",1.015,"half a grade"),("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(2330*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the floor of Vale (miner:br-vale) times {t} of 3 % (indpay:br-imb-step, a public body): 2,330 x {k} | {v:.2f} | BRL a month | MI-BR-VALE")
    br.append((v,v,"month",13,2025,"E",f"miner:br-est-{p} miner:br-vale indpay:br-imb-step","",f"the floor raised by {t} of 3\\,\\%"))
globals()["in"]=[(704*26,704*26,"month",12,2026,"S","minw:in-mines","Legal minimum of October 2026 for work below ground in mines other than coal, 26 days a month assumed: unskilled, semi-skilled, skilled; then the first basic pay of a mining sirdar in a state coal company; the steps are assumed.","unskilled, below ground")]
for p,v,t in (("2-3",840*26,"semi-skilled, below ground"),("5",979*26,"skilled, below ground")):
    R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: the legal minimum for {t} (minw:in-mines), {v//26} x 26 days a month (assumed); the step for the years is assumed | {v} | INR a month | MW-IN-SGC")
    globals()["in"].append((v,v,"month",12,2026,"E",f"miner:in-est-{p} minw:in-mines","",f"the legal minimum for the class {t}"))
globals()["in"].append((47330.25,47330.25,"month",12,2026,"E","miner:in-sirdar","","first basic pay of a mining sirdar, a post that needs three years below ground, taken as the pay after ten years"))
id=id_sector("miner",R,4082582,4269679,"miner:id-kukar","miner:id-kutim","Legal minimum of 2026 for coal mining in two districts of East Kalimantan, Kutai Kartanegara and East Kutai.")
R[:]=[r.replace("IP-ID-JT","OF-ID-BONT") for r in R]
sa=sa_w("c","assistant technician, assumed")
us=("47-5041","continuous mining machine operators",46770,51610,61810,77570,86210)
uk=[]
for p,v,t in (("0",33098.1,"30th percentile"),("2-3",38257.2,"40th percentile"),("5",38443.7,"median"),("10",41127.9,"60th percentile")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: the {t} of mining and quarry workers (miner:uk-ashe), the lowest and highest points published; the years are assumed | {v} | GBP a year | ONS-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"miner:uk-est-{p} miner:uk-ashe","Survey of all mining and quarry workers, above and below ground, by the few points that are published, from the 30th to the 60th percentile; the years are assumed." if p=="0" else "",f"the {t}"))
S=[("MI-NL-CBS","Statistics Netherlands (CBS), Tijdlijn steenkoolwinning, De steenkoolwinning","https://www.cbs.nl/nl-nl/longread/diversen/2025/tijdlijn-steenkoolwinning/1-de-steenkoolwinning"),
("MI-ES-MPD","Bulletin of the Principality of Asturias no. 125 of 1 July 2026, agreement of Minerales y Productos Derivados","https://www.asturias.es/bopa/2026/07/01/2026-05370.pdf"),
("MI-ES-EST","BOE-A-1984-165, Real Decreto 3255/1983, Estatuto del Minero","https://www.boe.es/buscar/act.php?id=BOE-A-1984-165"),
("MI-ES-JUB","BOE-A-1985-806, Real Decreto 2366/1984, retirement age of miners","https://www.boe.es/buscar/doc.php?id=BOE-A-1985-806"),
("MI-ES-TIT","BOE-A-2011-19541, Real Decreto 1592/2011, Técnico en Excavaciones y Sondeos","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19541"),
("MI-ES-CERT","BOE-A-2025-7588, Real Decreto 210/2025, certificate IEX_C_004_4B","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-7588"),
("MI-PT-ANIET","Boletim do Trabalho e Emprego no. 18 of 15 May 2026, agreement ANIET--SETACCOP","https://bte.gep.msess.gov.pt/completos/2026/bte18_2026.pdf"),
("MI-PT-SOM","Boletim do Trabalho e Emprego no. 33 of 8 September 2019, company agreement of Somincor","https://bte.dgcp.mtsss.gov.pt/completos/2019/bte33_2019.pdf"),
("MI-PT-EXP","gov.pt, licence of the operator of explosives in mines and quarries","https://www.gov.pt/servicos/operador-de-substancias-explosivas-explosivos-ou-polvoras-em-minas-e-pedreiras-emissao-de-cedula"),
("MI-FR-SALT","Mineralinfo (French geological survey), extension of the salt concessions of Rosières-aux-Salines and others","https://www.mineralinfo.fr/fr/actualite/actualite/prolongation-des-concessions-de-mines-de-sel-dites-rosieres-aux-salines-saint"),
("MI-FR-ECO","French ministry of ecology, Gestion de l'après-mine","https://www.ecologie.gouv.fr/politiques-publiques/gestion-lapres-mine"),
("MI-BR-VALE","Vale, Acordo coletivo de trabalho 2025/2026, published by the miners' union","https://irp.cdn-website.com/d31199a1/files/uploaded/ACT+VALE+2025-2026+3.pdf"),
("MI-BR-NR","Brazilian ministry of labour, NR-22, safety and health in mining, text of 2026","https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-22-atualizada-2026.pdf"),
("MI-BR-IFRN","IFRN, Técnico subsequente em Mineração","https://portal.ifrn.edu.br/cursos/tecnicos/tecnico-subsequente/mineracao/"),
("MI-IN-WCL","Western Coalfields, employment notification 2026/69 of 16 July 2026","https://docs.westerncoal.in/strapi/uploads/Recruitment_Not_English_58616ee33e.pdf"),
("MW-IN-SGC","Minimum wages of the central sphere, India (as read for `minw`)","sources/ledger/study-minimum-wage.md"),
("OF-ID-BONT","Governor of East Kalimantan, announcement of the district and sectoral minimum wages 2026, December 2025","https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209"),
("MI-SA-NBU","Northern Border University, Applied College, academic programmes","https://applied-college-ar.nbu.edu.sa/en/accredited-spoken-academic-programs"),
("MI-US-CMM","O*NET OnLine, Continuous Mining Machine Operators 47-5041.00","https://www.onetonline.org/link/details/47-5041.00"),
("MI-US-BOLT","O*NET OnLine, Roof Bolters, Mining 47-5043.00","https://www.onetonline.org/link/details/47-5043.00"),
("MI-US-CFR","United States, 30 CFR part 48, edition of July 2025","https://www.govinfo.gov/content/pkg/CFR-2025-title30-vol1/pdf/CFR-2025-title30-vol1-part48.pdf"),
("MI-US-COAL","MSHA, Coal fatalities for 1900 through 2025","https://www.msha.gov/coal-fatalities"),
("MI-UK-REG","United Kingdom, The Mines Regulations 2014","https://www.legislation.gov.uk/uksi/2014/3248/made"),
("MI-UK-BGS","British Geological Survey, scientists 1,100 metres underground at Boulby","https://www.bgs.ac.uk/news/the-scientists-going-1100-metres-underground-in-search-of-answers-to-energy-storage/")]
R+=[
"nl-none | Netherlands: the coal mines were closed one after the other; the last, Oranje-Nassau I in Heerlen, opened in 1899 and closed in 1974 | 1974 | year | MI-NL-CBS",
"es-base | Spain, fluorspar mines Moscona and Emilio, base pay a day 2026: miner's helper 35.8958, driller's helper 40.0089, driller 41.3586 | 35.8958 / 40.0089 / 41.3586 | EUR a day | MI-ES-MPD",
"es-inc | Spain, same agreement, output bonus, lowest average a day 2026: driller 54.0768, driller's helper 37.4685, miner's helper 80 to 90 % of the driller's helper; the 225 days of work a year used in the table are this book's assumption | 54.0768 / 37.4685 / 80--90 | EUR a day / EUR a day / % | MI-ES-MPD",
"es-extra | Spain, same agreement: three extra payments a year, in March, July and December, of 30 days of base pay each | 3 / 30 | payments / days | MI-ES-MPD",
"es-sen | Spain, same agreement, seniority: 6.70 % from 3 years, 13.35 % from 6 to 11 years, up to 66.70 % after 26, on a base of 19.76 a day in 2026 | 6.70 / 13.35 / 66.70 | % | MI-ES-MPD",
"es-water | Spain, same agreement: 7.24 a day for work at a face with heavy water; attendance bonus 2.90 a day | 7.24 / 2.90 | EUR a day | MI-ES-MPD",
"es-barbara | Spain, same agreement: Saint Barbara award of 509.30, paid once, after 20 years of work below ground or 25 on the surface | 509.30 / 20 | EUR / years | MI-ES-MPD",
"es-shift | Spain, same agreement: 7 hours and 10 minutes at the mine, Monday to Friday, with a break of 20 minutes | 7:10 / 20 | hours / minutes | MI-ES-MPD",
"es-hours | Spain, statute of the miner: 35 hours a week below ground, counted from the entry of the first workers into the shaft or gallery; six hours a day in abnormal heat or damp; at most five hours for people who work soaked from the start; two days of rest a week | 35 / 6 / 5 / 2 | hours / hours / hours / days | MI-ES-EST",
"es-retire | Spain: the retirement age of miners is lowered by the years worked times a coefficient, 0.50 for drillers, their helpers and others at the face, 0.40 and less for others | 0.50 / 0.40 | years for each year | MI-ES-JUB",
"es-title | Spain, middle-grade title in excavation and drilling: 2,000 hours; named jobs include miner, driller and shotfirer; its training covers what the shotfirer's card and the card for mining machines ask for | 2000 | hours | MI-ES-TIT",
"es-cert | Spain, professional certificate for excavation below ground and in the open with explosives, about 640 hours | 640 | hours | MI-ES-CERT",
"pt-tab | Portugal, agreement of the extractive industry, monthly pay 2026: group VIII helper 925; group V, among them hammer operator and operator of explosives, 1,010; group IV team leader and foreman 1,180; meal allowance 7.50 a day | 925 / 1010 / 1180 | EUR a month | MI-PT-ANIET",
"pt-scope | Portugal, same agreement: covers the extraction of mineral masses and mineral deposits; 220 employers and 9,000 workers | 220 / 9000 | employers / workers | MI-PT-ANIET",
"pt-somincor | Portugal, company agreement of the Neves-Corvo mine, 2019, for work below ground: a working day of up to 10 hours and 42 minutes in return for more days off; one hour of rest and meal, taken in the mine and counted as work; people bring their own meal; Saint Barbara's day, 4 December, is a day off with pay | 10:42 / 1 | hours / hour | MI-PT-SOM",
"pt-explo | Portugal, licence for explosives in mines and quarries: over 21 years of age, compulsory schooling, an examination; valid for five years | 21 / 5 | years of age / years | MI-PT-EXP",
"fr-salt | France: near Nancy the only French mine that digs rock salt below ground, 200 metres deep in a bed 4.5 metres thick, by rooms and pillars; 200,000 tonnes a year, for the winter roads of the east | 200 / 4.5 / 200000 | metres / metres / tonnes a year | MI-FR-SALT",
"fr-end | France: last iron mine closed in 1995, uranium in 2001, potash in 2003, the last coal face stopped in 2004; what is left is salt, bauxite and oil and gas | 1995 / 2001 / 2003 / 2004 | years | MI-FR-ECO",
"br-vale | Brazil, Vale, agreement signed November 2025: lowest pay 2,225 for trainees and 2,330 for all other posts | 2225 / 2330 | BRL a month | MI-BR-VALE",
"br-train | Brazil, NR-22: before work below ground at least 24 hours of general training and 48 of training for the post; then, for named risky tasks, at least 45 days worked beside a trained colleague on the same shift | 24 / 48 / 45 | hours / hours / days | MI-BR-NR",
"br-two | Brazil, NR-22: teams of at least two below ground to bring down loose rock, support the rock, drill, load explosives and blast; machines may allow one person for some of it | 2 | persons | MI-BR-NR",
"br-blast | Brazil, NR-22: before firing, the person in charge makes sure that nobody is left at the face to be blasted | 1 | rule | MI-BR-NR",
"br-dust | Brazil, NR-22, water is sprayed at the faces to wash the gases and settle the dust during and after a blast; limit for crystalline silica 0.05 mg in a cubic metre of air | 0.05 | mg per cubic metre | MI-BR-NR",
"br-gas | Brazil, NR-22: at more than 1 % of methane work stops and the area is cleared; at 2 % nobody may enter; a lamp for each person is compulsory below ground, with spare lamps near the work | 1 / 2 | % | MI-BR-NR",
"br-ifrn | Brazil, federal institute IFRN, technician in mining after secondary school: 1,674 hours in two years; among the tasks, watching the stability of the rock in mines below ground | 1674 / 2 | hours / years | MI-BR-IFRN",
"in-sirdar | India, Western Coalfields, July 2026: mining sirdar, first basic pay 47,330.25, allowances on top; 220 posts; needs a certificate of competency, a gas testing certificate, a first-aid certificate and three years of work below ground, or a mining diploma with the overman's certificate; age from 18 to 30 | 47330.25 / 220 / 3 | INR a month / posts / years | MI-IN-WCL",
"id-kukar | Indonesia, East Kalimantan, Kutai Kartanegara, sectoral minimum wage 2026 for coal mining | 4082582 | IDR a month | OF-ID-BONT",
"id-kutim | Indonesia, East Kalimantan, East Kutai, sectoral minimum wage 2026 for coal mining | 4269679 | IDR a month | OF-ID-BONT",
"sa-nbu | Saudi Arabia, applied college in Arar, intermediate diploma in mining; graduates are qualified as mining, mine, drilling or blasting technicians; the intermediate diploma takes two years with two summer placements | 2 | years | MI-SA-NBU",
"us-cmm | United States, continuous mining machine operators: contaminants daily 100 %, protective equipment daily 100 %, noise daily 96 %, dangerous machines daily 93 %, bad light daily 73 %, cramped places daily 50 %; for 62 % an error could be extremely serious | 100 / 100 / 96 / 93 / 73 / 50 / 62 | % of answers | MI-US-CMM",
"us-tasks | United States, same group: hang ventilation tubes and curtains, check for methane, check the support of roof and walls before mining, steer the machine that cuts the coal and passes it on to floor or shuttle car | 4 | tasks | MI-US-CMM",
"us-bolt | United States, roof bolters: position bolting machines, drill holes for bolts into the roof at set distances, pull down loose rock that cannot be held; standing all the time 96 %; dangerous machines daily 99 % | 96 / 99 | % of answers | MI-US-BOLT",
"us-boltpay | United States, roof bolters, wages of May 2025: median 78,540; machine operators at the face median 61,810 | 78540 / 61810 | USD a year | MI-US-BOLT",
"us-emp | United States: 14,000 machine operators at the face and 2,200 roof bolters in 2025; expected to 2035: growth of 3 to 4 % for the first, decline for the second | 14000 / 2200 | employees | MI-US-CMM",
"us-school | United States, machine operators at the face: 81 % of those asked say that a new hire needs a high school diploma | 81 | % of answers | MI-US-CMM",
"us-40 | United States, rule for new miners below ground: at least 40 hours of training before any work, about 8 of them at the mine, with the map, the ways out and emergency drills | 40 / 8 | hours | MI-US-CFR",
"us-dead | United States, coal mines, above and below ground: 8 deaths among 62,246 miners in 2025; 3,242 among 680,492 in 1907, the worst year; 260 in 1970 | 8 / 3242 / 260 | deaths | MI-US-COAL",
"uk-ashe | United Kingdom, mining and quarry workers and related operatives (SOC 8132), all employees: 30th percentile 33,098.1; 40th 38,257.2; median 38,443.7; 60th 41,127.9; the other points are not published | 33098.1--41127.9 | GBP a year | ONS-ASHE-T14",
"uk-comp | United Kingdom, mines regulations 2014, regulation 11: nobody works in a mine without being competent for the task, or under the instruction and supervision of someone who is | 1 | rule | MI-UK-REG",
"uk-boulby | United Kingdom, Boulby in Yorkshire, the country's deepest mine, rock salt and polyhalite: 1,100 metres down, up to 35 degrees, very dry; the ride down takes about seven minutes; visitors wear shorts, a bright T-shirt and shin pads | 1100 / 35 / 7 | metres / degrees Celsius / minutes | MI-UK-BGS",
]
