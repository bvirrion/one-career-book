import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="chemical-plant-operator"; prefix="cheop"; title="Chemical plant operator"
intro="""Pay: chemical industries agreement (France), company agreement of Lanxess in Rotterdam (Netherlands), chemical agreement groups 3 to 5 (Spain), chemical agreement groups VIII to VI (Portugal), floor of the industrial chemicals employers in São Paulo state (Brazil), notice of the state company RCF 2026 (India), minimum wage of the city of Cilegon (Indonesia), Saudi class C, wage percentiles of 51-8091 (United States), ASHE 8113 (United Kingdom). Shared rows used: `indpay`, `indrt`, `plineop`, `chemt`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="indpay:fr-chim cheop:fr-place"
fr=('625A','operators in charge of large plants in food, chemicals, plastics and energy','Opérateur de salle de commande; Rondier polyvalent; Tableautiste (chimie)')  # 2026-12-23: survey band (notes, Stint 11)
_n="cheop:nl-lanx cheop:nl-post"
nl=[(3129,3129,"month",13,2026,"A",_n,"Company agreement of Lanxess in Rotterdam, April 2026: learner, field operator, panel operator, all-round operator; the years are assumed; 13 payments, and 30.5\\,\\% on top for round-the-clock shifts.","learner, group E"),
(3266,3757,"month",13,2026,"A",_n,"","field operator, lower half of group F"),(4043,4043,"month",13,2026,"A",_n,"","panel operator, middle of group G"),(4441,5101,"month",13,2026,"A",_n,"","all-round operator, upper half of group H")]
_e="indpay:es-qui-def indpay:es-qui-3 cheop:es-place"
es=[(23561.31,23561.31,"year","",2026,"A",_e,"Chemical industry agreement, 2026, guaranteed yearly pay: group 4 covers process operators; group 3 on entry and group 5 after ten years are assumed; shift pay comes on top.","group 3"),
(26201.81,26201.81,"year","",2026,"A",_e,"","group 4"),(26201.81,26201.81,"year","",2026,"A",_e,"","group 4"),(29856.97,29856.97,"year","",2026,"A",_e+" indpay:es-qui-5","","group 5")]
_p="indpay:pt-qui-low indpay:pt-qui-high cheop:pt-place elec:pt-14"
pt=[(935,945,"month",14,2026,"A",_p,"Chemical industry agreement, 2026, smaller and larger firms; the groups for the years are assumed; 14 payments.","group IX"),
(942,955,"month",14,2026,"A",_p,"","group VIII"),(950,999,"month",14,2026,"A",_p,"","group VII"),(970,1042,"month",14,2026,"A",_p,"","group VI")]
br=[]
for p,k,t in (("0",1,""),("2-3",1.015,"half a grade"),("5",1.03,"one grade"),("10",1.0609,"two grades")):
    a,b=round(2295.81*k,2),round(2354.98*k,2)
    if k==1: br.append((a,b,"month",13,2025,"A","cheop:br-floor elec:br-13","Agreement of the makers of industrial chemicals, paints, plastics and others with the workers of Vinhedo, São Paulo, November 2025: lowest pay in smaller and larger firms; 13 payments.","")); continue
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the lowest pay (cheop:br-floor) times {t} of 3 % (indpay:br-imb-step): 2,295.81 and 2,354.98 x {k} | {a:.2f}--{b:.2f} | BRL a month | CO-BR-VIN")
    br.append((a,b,"month",13,2025,"E",f"cheop:br-est-{p} cheop:br-floor indpay:br-imb-step","",f"the lowest pay raised by {t} of 3\\,\\%"))
globals()["in"]=[(22000,47800,"month",12,2026,"S","cheop:in-rcf","State fertiliser company RCF, notice of April 2026: monthly stipend during six months of training, then all pay in Mumbai, the housing allowance included.","stipend, then grade A6")]
for p,k in (("2-3",2),("5",4.5),("10",9.5)):
    v=round(47800*1.03**k,-1)
    R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: 47,800 (cheop:in-rcf) raised by the 3 % yearly increment of central public companies (indpay:in-bhel), {k} years after training | {v:.0f} | INR a month | CO-IN-RCF")
    globals()["in"].append((v,v,"month",12,2026,"E",f"cheop:in-est-{p} cheop:in-rcf indpay:in-bhel","","the pay after training raised by 3\\,\\% a year"))
id=[]
for p,k in zip(P4,(1,1.0315,1.0640,1.1677)):
    v=5469922.59 if k==1 else round(5469922.59*k,-3)
    if k==1: id.append((v,v,"month",12,2026,"S","cheop:id-cil","Legal minimum of 2026 in the city of Cilegon in Banten; no published pay of a plant was found.","")); continue
    R.append(f"id-est-{p} | Estimate, Indonesia, {rng(p)} years: the minimum of Cilegon (cheop:id-cil) times the seniority factor {k} (indpay:id-sen) | {v:.0f} | IDR a month | CO-ID-BTN")
    id.append((v,v,"month",12,2026,"E",f"cheop:id-est-{p} cheop:id-cil indpay:id-sen","","the minimum of Cilegon times the seniority steps of the civil service"))
sa=sa_w("c","assistant technician, a group that includes factory workers")
us=("51-8091","chemical plant and system operators",48400,60330,78120,98660,111930)
uk=("8113","Chemical and related process operatives")
S=[("CO-NL-LANX","FNV, Lanxess Chemical B.V., cao 2026--2027","https://www.fnv.nl/getmedia/f5b353e0-8a71-4cff-9923-027284fe097a/177-lanxess-chemical-cao-01-01-2025-tm-31-03-2026-v13052025.pdf?ext=.pdf"),
("CO-NL-ICL","FNV, ICL-IP Terneuzen, cao 1 April 2026 to 31 March 2028","https://www.fnv.nl/getmedia/24ffdcf4-9e5d-446e-a003-23d6d745681a/225-icl-ip-te-rneuzen-cao-01-04-2026-tm-31-03-2028-v18112026.pdf?ext=.pdf"),
("CO-BR-VIN","Convenção coletiva de trabalho 2025/2027, chemical employers of São Paulo and the workers' union of Vinhedo","https://sindan.org.br/wp-content/uploads/2025/11/CCT-VINHEDO-2025-2027.pdf"),
("CO-IN-RCF","Rashtriya Chemicals and Fertilizers, detailed advertisement, Operator (Chemical) Trainee, 10 April 2026","https://www.rcfltd.com/files/Final%20Detailed%20Advertisement%20Operator%2010%2004%202026%20Rev(1).pdf"),
("CO-ID-BTN","Governor of Banten, decree on the minimum wages of districts and cities 2026, 24 December 2025","https://ppid.bantenprov.go.id/storage/document/kepgub-banten-upah-minimum-kabupaten-dan-kota-tahun-2026-202512241557.pdf"),
("CO-ES-RD178","Real Decreto 178/2008, Técnico en Planta Química","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2008-3958"),
("CO-FR-AFPA","Afpa, Conducteur d'appareils de l'industrie de la chimie","https://www.afpa.fr/formation-qualifiante/conducteur-d-appareils-de-l-industrie-de-la-chimie"),
("CO-US-ONET","O*NET OnLine, Chemical Plant and System Operators 51-8091.00","https://www.onetonline.org/link/details/51-8091.00"),
("CO-US-ONEQ","O*NET OnLine, Chemical Equipment Operators and Tenders 51-9011.00","https://www.onetonline.org/link/details/51-9011.00"),
("CO-UK-NCS","National Careers Service, Chemical plant process operator","https://nationalcareers.service.gov.uk/job-profiles/chemical-plant-process-operator"),
("IP-FR-CHIM","French agreement of the chemical industries (as read for `indpay`)",L),
("IP-ES-QUI","Spanish agreement of the chemical industry (as read for `indpay`)",L),
("IP-PT-QUI","Portuguese agreement of the chemical industry (as read for `indpay`)",L)]
R+=[
"fr-place | France: coefficients 175 to 190 on entry, 205 from two years, 225 at five, 250 at ten, assumed by this book | 175--250 | coefficient | IP-FR-CHIM",
"fr-afpa | France, public course: about 6 months (980 hours) to the title of apparatus operator of the chemical industry, at the level of a CAP; three modules (physical operations such as filtration and crystallisation; a chemical reaction; a complex operation such as distillation), six weeks in a firm | 980 | hours | CO-FR-AFPA",
"fr-job | France, same page: valves to open and shut, machines to watch, temperature, pressure and flow, faults to find, product to fill into drums, pails, bags; posts: production operator, line operator, control-room operator, operator on rounds | 4 | posts | CO-FR-AFPA",
"fr-age | France, same page: reading, writing and counting asked; under 18 it is hard to be taken by plants of the highest hazard class (Seveso) and by those that work in teams | 18 | years | CO-FR-AFPA",
"fr-next | France, same page: a further course leads to production technician of the chemical industry, at the level of a vocational baccalaureate | 1 | step | CO-FR-AFPA",
"nl-lanx | Netherlands, Lanxess, monthly pay April 2026, minimum, middle, maximum: E 3,129, 3,558, 3,987; F 3,266, 3,757, 4,248; G 3,476, 4,043, 4,608; H 3,781, 4,441, 5,101; I 4,154, 4,918, 5,680; a thirteenth month | 3129--5680 | EUR a month | CO-NL-LANX",
"nl-post | Netherlands, same agreement: learner operator E, field operator F, panel operator G, all-round operator H, support operator and assistant shift supervisor I; the years are assumed by this book | 5 | groups | CO-NL-LANX",
"nl-shift | Netherlands, same agreement: 30.5 % on top of the monthly pay for round-the-clock work in five teams | 30.5 | % | CO-NL-LANX",
"nl-old | Netherlands, same agreement: from age 57 overtime cannot be imposed | 57 | years | CO-NL-LANX",
"nl-cert | Netherlands, same agreement: a training and promotion plan for operators who do not have all certificates yet | rule | text | CO-NL-LANX",
"nl-icl | Netherlands, ICL-IP Terneuzen, posts in production: process operator in training (work-and-learn route), second process operator, first process operator, leader of the day shift | 4 | posts | CO-NL-ICL",
"es-place | Spain, chemical agreement: group 3 on entry, group 4 from two years, group 5 at ten years, assumed by this book | 3--5 | groups | IP-ES-QUI",
"es-tit | Spain, Técnico en Planta Química, middle-grade title: 2000 hours; posts such as operator in chemical treatment, distillation and reaction, filtration, water treatment, oil and gas refining, fertiliser equipment | 2000 | hours | CO-ES-RD178",
"pt-place | Portugal, chemical agreement: group IX on entry, VIII from two years, VII at five, VI at ten, assumed by this book | VI--IX | groups | IP-PT-QUI",
"br-floor | Brazil, São Paulo state, November 2025: lowest pay 2,295.81 reais a month in firms of up to 49 employees and 2,354.98 from 50 | 2295.81--2354.98 | BRL a month | CO-BR-VIN",
"in-rcf | India, RCF, April 2026: stipend 22,000 rupees a month and free shared lodging during six months of training on the job; then operator grade II, scale 22,000--60,000, about 47,800 a month in all | 22000--47800 | INR a month | CO-IN-RCF",
"in-entry | India, same notice: a science degree in chemistry with the national certificate of attendant operator, or a diploma in chemical engineering with a year of training after it; 55 % of marks; upper age 30 in the general category; 188 places | 188 / 30 / 55 | places / years / % | CO-IN-RCF",
"in-test | India, same notice: online test of 100 questions in 90 minutes, 80 on the subject and 20 on English, numbers, reasoning and general knowledge; then a skill test | 100 / 90 | questions / minutes | CO-IN-RCF",
"in-shift | India, same notice: rotating shifts, nights included; open to all genders | rule | text | CO-IN-RCF",
"id-cil | Indonesia, Banten, legal minimum wage of 2026 in the city of Cilegon | 5469922.59 | IDR a month | CO-ID-BTN",
"us-tasks | United States, chemical plant and system operators: watch recorders, flow meters and panel lights; change settings; draw samples; note process data; patrol the tanks | 5 | tasks | CO-US-ONET",
"us-ctx | United States, same group: safety clothing daily 100 %; more than 40 hours a week 82 %; time pressure daily 78 %; contaminants daily 69 %; noise daily 63 %; outdoors in all weathers daily 56 %; high places daily 49 %; hazardous conditions daily 49 %; pace set by the equipment extremely important 47 % | 100 / 82 / 78 / 69 / 63 / 56 / 49 / 49 / 47 | % of answers | CO-US-ONET",
"us-edu | United States, same group, asked of a new hire: high-school diploma 68 %, certificate after school 30 %; training on the job from a few days to one year | 68 / 30 / 1 | % / % / year | CO-US-ONET",
"us-emp | United States, same group: 16,700 employees in 2025; employment expected to fall by 1 % or more by 2035; 1,300 openings a year | 16700 / 1300 | employees / openings | CO-US-ONET",
"us-equip | United States, chemical equipment operators and tenders: observe safety rules against fire and explosion; patrol for leaks; shut equipment down if needed; exactness extremely important 96 %; hazardous conditions daily 79 %; breathing or other special protection daily 66 % | 96 / 79 / 66 | % of answers | CO-US-ONEQ",
"us-stand | United States, chemical equipment operators: standing always 40 %, more than half the time 40 %; plant operators: sitting less than half the time 36 %, about half the time 29 % | 40 / 40 / 36 / 29 | % of answers | CO-US-ONEQ",
"uk-job | United Kingdom, chemical plant process operator: products such as paints, plastics, solvents, cosmetics; set up machinery, mix and load raw materials into tanks, watch instruments, take samples, pack, clean and maintain the lines | 6 | tasks | CO-UK-NCS",
"uk-route | United Kingdom, same page: process operative level 2 apprenticeship, or level 3 apprenticeships for technicians, two to three years; some GCSEs, or five at grades 9 to 4 for level 3; direct application is possible; forklift training helps | 2--3 | years | CO-UK-NCS",
"uk-pay | United Kingdom, same page: 22,000 pounds for a starter and 34,000 with experience; 40 to 44 hours a week, evenings and weekends | 22000--34000 | GBP a year | CO-UK-NCS",
"uk-next | United Kingdom, same page, next steps: shift supervision, quality control, machine maintenance, health and safety, training | 5 | fields | CO-UK-NCS",
]
