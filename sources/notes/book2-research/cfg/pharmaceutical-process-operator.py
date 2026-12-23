import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="pharmaceutical-process-operator"; prefix="phaop"; title="Pharmaceutical process operator"
intro="""Pay: INSEE unit 625C (France), company agreement of the tablet maker Delpharm Meppel (Netherlands), chemical agreement groups 2 to 4 (Spain), chemical agreement (Portugal, estimate: the agreement of the medicine makers was not found), chemical floor of São Paulo state (Brazil, estimate), notice of the state company HLL Lifecare 2026 (India), sectoral minimum for medicines in Central Java (Indonesia), Saudi class C, wage percentiles of 51-9023 (United States), ASHE 8113 (United Kingdom). Shared rows used: `cheop`, `indpay`, `indrt`, `biot`, `plineop`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("625C","Autres opérateurs et ouvriers qualifiés de la chimie (y.c. pharmacie) et de la plasturgie")
_n="phaop:nl-tab phaop:nl-post"
nl=[(2618,2618,"month",13,2025,"A",_n,"Company agreement of Delpharm in Meppel, July 2025: production operator, then all-round production operator; the speed of the rise is assumed; 13 payments, and 13.5 to 28\\,\\% on top for shifts.","scale 4 at 70\\,\\%"),
(3179,3179,"month",13,2025,"A",_n,"","scale 4 at 85\\,\\%"),(3740,3740,"month",13,2025,"A",_n,"","scale 4 at 100\\,\\%"),(4147,4147,"month",13,2025,"A",_n,"","scale 5 at 100\\,\\%")]
_e="indpay:es-qui-def phaop:es-place"
es=[(21733.25,21733.25,"year","",2026,"A",_e+" indpay:es-qui-1","Chemical industry agreement, 2026, guaranteed yearly pay; the groups for the years are assumed; shift pay comes on top.","group 2"),
(23561.31,23561.31,"year","",2026,"A",_e+" indpay:es-qui-3","","group 3"),(23561.31,26201.81,"year","",2026,"A",_e+" indpay:es-qui-3","","groups 3 and 4"),(26201.81,26201.81,"year","",2026,"A",_e+" indpay:es-qui-3","","group 4")]
_p="indpay:pt-qui-low indpay:pt-qui-high phaop:pt-place elec:pt-14"
pt=[(930,935,"month",14,2026,"E",_p,"Chemical industry agreement, 2026, used as an indication: the agreement of the medicine makers was not found; 14 payments.","group X"),
(935,945,"month",14,2026,"E",_p,"","group IX"),(942,955,"month",14,2026,"E",_p,"","group VIII"),(950,999,"month",14,2026,"E",_p,"","group VII")]
br=[]
for p,k,t in (("0",1,""),("2-3",1.03,"one grade"),("5",1.0609,"two grades"),("10",1.0927,"three grades")):
    v=round(2354.98*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the lowest pay of chemical firms with 50 employees and more (cheop:br-floor)"+(f" times {t} of 3 % (indpay:br-imb-step), as a technical school diploma is common in this trade: 2,354.98 x {k}" if t else "")+f" | {v:.2f} | BRL a month | CO-BR-VIN")
    br.append((v,v,"month",13,2025,"E",f"phaop:br-est-{p} cheop:br-floor elec:br-13"+(" indpay:br-imb-step" if t else ""),"" if t else "Lowest pay of larger chemical firms in part of São Paulo state, 2025; no agreement for operators in medicine factories was read; 13 payments.",f"the chemical floor raised by {t} of 3\\,\\%" if t else "the chemical floor"))
globals()["in"]=[]
for p,k,t in (("0",1.03**-3,"lowered by 3\\,\\% a year for three years"),("2-3",1,""),("5",1.03**2,"raised by 3\\,\\% a year"),("10",1.03**7,"raised by 3\\,\\% a year")):
    v=round(19770*k,-1) if t else 19770
    if t: R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: 19,770 rupees after three years of experience (phaop:in-hll), moved by the 3 % yearly increment of central public companies (indpay:in-bhel): x {k:.4f} | {v:.0f} | INR a month | PH-IN-HLL")
    globals()["in"].append((v,v,"month",12,2026,"E" if t else "S",(f"phaop:in-est-{p} " if t else "")+"phaop:in-hll"+(" indpay:in-bhel" if t else ""),"State company HLL Lifecare, notice of August 2026: gross pay of a senior production assistant (pharma) with three years of experience, on a contract of two years; the other points are estimated from it." if p=="0" else "",("the pay after three years "+t) if t else ""))
id=id_sector("phaop",R,2327692.98,2327692.98,"phaop:id-jt","phaop:id-jt","Legal minimum of 2026 for makers of medicines in Central Java, medium and large firms; districts set higher ones.")
id=[tuple(("IDR" if False else x) for x in t) for t in id]
sa=sa_w("c","assistant technician, a group that includes factory workers")
us=("51-9023","mixing and blending machine operators",36790,42850,48990,59860,70200)
R.append("uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8113 Chemical and related process operatives, full-time employee jobs (16.0 thousand): gross annual pay, P10 24,238, P20 28,203, P30 30,305, P40 32,417, median 33,902 | 33902 | GBP a year | ONS-ASHE-T14")
uk=[]
for p,v,t in (("0",24784.5,"legal minimum of 2026 for a full-time year (indpay:uk-floor), just above the 10th"),("2-3",28203,"20th"),("5",30305,"30th"),("10",32417,"40th")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: the {t} percentile of chemical and related process operatives (phaop:uk-ashe), below the group's median because the US median of mixing operators is below that of chemical plant operators (phaop:us-oes, cheop:us-oes) | {v} | GBP a year | ONS-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"phaop:uk-est-{p} phaop:uk-ashe","Survey of 2025 for chemical and related process operatives, medicines among them; the lower half of the group is used." if p=="0" else "",f"the {t} percentile"))
S=[("IR-ID-SPEK","Indonesian list of vocational programmes of 2016 (as read for `indrt`)","sources/ledger/study-industrial-routes.md"),("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("CO-BR-VIN","Convenção coletiva 2025/2027, chemical employers of São Paulo (as read for `cheop`)","https://sindan.org.br/wp-content/uploads/2025/11/CCT-VINHEDO-2025-2027.pdf"),
("IP-ES-QUI","Spanish agreement of the chemical industry (as read for `indpay`)",L),("IP-PT-QUI","Portuguese agreement of the chemical industry (as read for `indpay`)",L),
("IP-ID-JT","Governor of Central Java, decree 100.3.3.1/504 of 2025, provincial and sectoral minimum wages 2026","https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-504_th_2025/sk_100.3.3.1-504_th_2025_auten.pdf"),
("PH-NL-DELP","FNV, Delpharm Meppel, cao 1 July 2025 to 30 June 2026","https://www.fnv.nl/getmedia/86c31892-7047-49ce-82d0-3a9d47b139b3/15-delpharm-meppel-cao-01-07-2025-tm-30-06-2026-v15122025.pdf?ext=.pdf"),
("PH-IN-HLL","HLL Lifecare, career opportunities, Kanagala factory, 12 August 2026","https://www.lifecarehll.com/file/download/reference/1ef619e8db0fbdda6140ec29412b3ba0hYSHfHk"),
("PH-ES-RD832","Real Decreto 832/2014, Técnico Superior en Fabricación de productos farmacéuticos, biotecnológicos y afines","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2014-10872"),
("PH-FR-RNCP","France compétences, RNCP41775, Conducteur de ligne de conditionnement","https://www.francecompetences.fr/recherche/rncp/41775/"),
("PH-UK-SE","Skills England, occupational map, Science manufacturing process operative","https://occupational-maps.skillsengland.education.gov.uk/maps/occupation/OCC0422"),
("PH-US-ONET","O*NET OnLine, Mixing and Blending Machine Setters, Operators, and Tenders 51-9023.00","https://www.onetonline.org/link/details/51-9023.00")]
R+=[
"fr-line | France, industry certificate, line operator in the packing of medicines: runs primary or secondary packing lines by the rules of good manufacturing practice; prepares production; first technical help (dismantling, cleaning, checks of tools, simple changes of format, settings); records every operation so that it can be traced | 4 | activities | PH-FR-RNCP",
"fr-emp | France, same sheet: employers are the medicine companies; posts: packing equipment operator, automated line operator | 2 | posts | PH-FR-RNCP",
"nl-tab | Netherlands, Delpharm Meppel, monthly pay July 2025 at 70 %, 100 % and 120 %: scale 4 2,618; 3,740; 4,489; scale 5 2,904; 4,147; 4,976; 85 % of scale 4 derived 3,179; scale 7 at 100 % 5,042 | 2618--5042 | EUR a month | PH-NL-DELP",
"nl-post | Netherlands, same agreement: production operator and warehouse operator in scale 4, all-round production operator and pharma mechanic in 5, analyst in 6, group leader production in 7; the rise in the scale with the years is assumed by this book | 4--7 | scales | PH-NL-DELP",
"nl-shift | Netherlands, same agreement: extra pay for two shifts 13.5 %, three 21.5 %, four 28 % | 13.5--28 | % | PH-NL-DELP",
"nl-start | Netherlands, same agreement: people without enough experience for the post start in a lower scale than the one of the post; the rise depends on the yearly review | rule | text | PH-NL-DELP",
"es-place | Spain: groups 2 and 3 for the first years, group 4 at ten, assumed by this book | 2--4 | groups | IP-ES-QUI",
"es-tit | Spain, Técnico Superior en Fabricación de productos farmacéuticos, biotecnológicos y afines: 2000 hours; private or public companies, production or packing; posts such as control technician, bioreactor team leader, supervisor of a production or packing area | 2000 | hours | PH-ES-RD832",
"pt-place | Portugal: groups X, IX, VIII and VII for the years, assumed by this book | VII--X | groups | IP-PT-QUI",
"in-hll | India, HLL Lifecare, August 2026: senior production assistant (pharma): diploma in pharmacy or a science degree, three years of experience in the production of a medicine plant or similar; scale 10,000--20,000, about 19,770 rupees a month in all; two places; two-year contract, can be extended | 19770 / 2 | INR a month / places | PH-IN-HLL",
"in-iti | India, same notice: production assistant: trade certificate as fitter or electrician, five years of experience; about 17,793 a month | 17793 | INR a month | PH-IN-HLL",
"id-jt | Indonesia, Central Java, sectoral minimum wage of the province 2026, makers of medicines for people, medium and large firms | 2327692.98 | IDR a month | IP-ID-JT",
"id-smk | Indonesia, vocational secondary schools, list of 2016: industrial pharmacy, and clinical and community pharmacy | 2 | programmes | IR-ID-SPEK",
"us-tasks | United States, mixing and blending machine operators: read the work order; weigh or measure the ingredients; start the machine and mix for the time set; watch the equipment; stop it when the quality is reached and pump the mixture on | 5 | tasks | PH-US-ONET",
"us-ctx | United States, same group: protective or safety clothing daily 100 %; standing almost all the time 77 %; time pressure daily 85 %; contaminants daily 84 %; noise daily 61 %; exactness extremely important 68 %; 40 hours a week 70 %, more 30 %; hands always in use 63 % | 100 / 77 / 85 / 84 / 61 / 68 / 70 / 63 | % of answers | PH-US-ONET",
"us-mask | United States, same group: special protection such as breathing apparatus daily 45 % | 45 | % of answers | PH-US-ONET",
"us-edu | United States, same group, asked of a new hire: high-school diploma 80 % | 80 | % of answers | PH-US-ONET",
"us-emp | United States, same group, all industries: 97,300 employees in 2025; employment expected to fall by 1 % or more by 2035; 7,900 openings a year | 97300 / 7900 | employees / openings | PH-US-ONET",
"uk-job | United Kingdom, science manufacturing process operative, products such as drugs, proteins, solvents: check and prepare materials, run the plant by standard operating procedures, watch the process and act on deviations, keep the work area, complete the records; reports to a shift manager or team leader | 5 | duties | PH-UK-SE",
"uk-cond | United Kingdom, same page: shift work, sites often run all day and all year; highly regulated; protective equipment; some places physically demanding | 24 | hours a day | PH-UK-SE",
]
