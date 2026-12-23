import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="power-plant-operator"; prefix="ppop"; title="Power plant operator"
intro="""Pay: grid of the French electricity and gas industry (hiring coefficients of the 2026 text times the national base salary), company agreements of ENGIE Energie (Netherlands), Naturgy (Spain) and EEM Madeira (Portugal), notice of Itaipu (Brazil), notice of the Odisha grid company (India), district minimum wages of Central Java (Indonesia), Saudi class C, national wages of occupation 51-8013 (United States), ASHE 2025 mean of SOC 8133 (United Kingdom). Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `plineop`, `bls`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="ppop:fr-coef ppop:fr-snb ppop:fr-place"
fr=('625H','skilled workers of other industries: water, gas, energy, heating',"Pilote d'installation, Surveillant opérateur, Opérateur de salle de commande (eau, énergie); Rondier EDF")  # 2026-12-23: survey band (notes, Stint 11)
_n="ppop:nl-scale ppop:nl-step ppop:nl-place"
nl=[(2926,2926,"month",12,2026,"A",_n,"Agreement of ENGIE Energie, January 2026, scale A7 assumed from the sector's list of posts; shift pay and holiday allowance come on top.","scale A7, minimum"),
(3195,3339,"month",12,2026,"A",_n,"","two to three yearly rises"),(3611,3611,"month",12,2026,"A",_n,"","five rises"),(4227,4227,"month",12,2026,"A",_n,"","ten rises")]
_e="ppop:es-tab ppop:es-step ppop:es-place"
es=[(26535.95,26535.95,"year","",2026,"A",_e,"Agreement of the energy group Naturgy, table of 2026, technical-operative group: a level a year up to the fourth; the later levels are assumed.","level 1"),
(29216.75,30288.47,"year","",2026,"A",_e,"","levels 3 and 4"),(30288.47,31899.17,"year","",2026,"A",_e,"","levels 4 and 5"),(31899.17,34042.03,"year","",2026,"A",_e,"","levels 5 and 6")]
_p="ppop:pt-tab ppop:pt-place elec:pt-14"
pt=[(1187,1187,"month",14,2025,"A",_p,"Company agreement of Empresa de Eletricidade da Madeira, 2025; the pay bases are assumed; 14 payments, shift pay on top.","base 13"),
(1251,1251,"month",14,2025,"A",_p,"","base 14"),(1323,1403,"month",14,2025,"A",_p,"","bases 15 and 16"),(1453,1527,"month",14,2025,"A",_p,"","bases 17 and 18")]
br=[(5071.34,5071.34,"month",13,2023,"S","ppop:br-itaipu elec:br-13","Plant operator at Itaipu Binacional, the dam on the border with Paraguay, notice of October 2023; 13 payments.","on admission")]
for p,k,t in (("2-3",1.015,"half a grade"),("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(5071.34*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the pay on admission at Itaipu (ppop:br-itaipu) times {t} of 3 % (indpay:br-imb-step, another public company): 5,071.34 x {k} | {v:.2f} | BRL a month | PP-BR-ITAIPU")
    br.append((v,v,"month",13,2023,"E",f"ppop:br-est-{p} ppop:br-itaipu indpay:br-imb-step","",f"the pay on admission raised by {t} of 3\\,\\%"))
_in=[(17000,17000,"month",12,2025,"S","ppop:in-optcl","Junior maintenance and operator trainee at the public grid company of Odisha, 2025: stipend of the training year, then the basic pay of the post with the central dearness allowance of 63\\,\\%, 3\\,\\% more a year.","training year")]
for p,a,b in (("2-3",2,3),("5",5,5),("10",10,10)):
    lo,hi=[round(25600*1.03**(n-1)*1.63,-2) for n in (a,b)]
    R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: initial basic pay of 25,600 (ppop:in-optcl) raised by 3 % a year after the training year, times 1.63 for the central dearness allowance (indpay:in-l2); the state's own rate was not read | {lo:.0f}--{hi:.0f} | INR a month | PP-IN-OPTCL")
    _in.append((lo,hi,"month",12,2025,"E",f"ppop:in-est-{p} ppop:in-optcl","","basic pay of 25,600 with 3\\,\\% a year and the central dearness allowance"))
globals()["in"]=_in
id=id_sector("ppop",R,2756501,3701709,"indpay:id-jt-dist","indpay:id-jt-dist","District minimum wages of 2026 on the north coast of Central Java, from Jepara to the city of Semarang; the pay of the state power company was not found.")
sa=sa_w("c","assistant technicians, assumed")
us=("51-8013","power plant operators",61790,79690,102040,119080,131940)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[]
for i,(p,k,t) in enumerate((("0",.73,"20th percentile"),("2-3",.77,"25th percentile"),("5",.87,"half-way from the 25th percentile to the median"),("10",.98,"median"))):
    v=round(51940.3*k,-1)
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: the mean pay of full-time energy plant operatives (ppop:uk-ashe, no percentile published) times {k:.2f}, the relation of the {t} to the mean among water plant operatives (ppop:uk-ratio) | {v:.0f} | GBP a year | ONS-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"ppop:uk-est-{p} ppop:uk-ashe ppop:uk-ratio","" if i else "Mean pay of full-time energy plant operatives in the survey of 2025, spread as among water plant operatives, for whom percentiles exist.",f"mean of the group times {k:.2f}"))
S=[("PP-FR-IEG","FNME-CGT, copy of the final text of May 2026 on the pay grid of the electricity and gas industry (IEG), articles 2 to 4 and annexes 1 and 3","https://fnme-cgt.fr/wp-content/uploads/2026/05/projet-final-accord-de-branche-relatif-a-la-modernisation-de-la-grille-de-remuneration-des-ieg.pdf"),
("PP-FR-EDF","EDF, Opératrice / Opérateur","https://www.edf.fr/edf-recrute/nos-metiers/decouvrez-les-metiers-du-groupe-edf/rejoignez-nos-equipes-de-la-production-et-de-l-ingenierie-nucleaire-et-thermique/operatrice-operateur"),
("PP-FR-HYD","EDF Hydro, Agent / agente d'exploitation en barrage et centrale, 2023","https://www.edf.fr/sites/groupe/files/2023-11/EDF%20Hydro_FicheM%C3%A9tier_Agent%20agente%20d%E2%80%99exploitation%20en%20barrage%20et%20centrale.pdf"),
("PP-NL-PLB","FNV, Cao Energie Productie- en Leveringsbedrijven 2025--2026","https://www.fnv.nl/getmedia/5cb79e43-9c88-44a1-9039-f2603d3d736a/1380-productie-en-leveringsbedrijven-plb-cao-01-01-2025-tm-31-12-2026-v-20052025.pdf?ext=.pdf"),
("PP-NL-ENGIE","FNV, Bedrijfs-cao ENGIE Energie Nederland 2026","https://www.fnv.nl/getmedia/15ec7aed-a9b0-4b2e-8ffb-646f3c2dfe32/2043-bedrijfs-cao-engie-energie-nederland-2026-v04032026.pdf?ext=.pdf"),
("PP-ES-NAT","BOE-A-2026-18632, IV Convenio colectivo del Grupo Naturgy","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-18632"),
("PP-ES-RD258","Real Decreto 258/2011, Técnico Superior en Centrales Eléctricas","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-6234"),
("PP-PT-EEM","JORAM, III Série, no. 19 of 10 October 2025, company agreement of Empresa de Eletricidade da Madeira, annex VI","https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/AE_EEM%20E%20SINERGIA_2025.pdf"),
("PP-BR-ITAIPU","Cebraspe, Itaipu Binacional, notice no. 1 of 2023, post 29","https://cdn.cebraspe.org.br/concursos/ITAIPU_23/arquivos/ED_1_2023_ITAIPU_ABERTURA.PDF"),
("PP-IN-DGT","Directorate General of Training, curriculum Operator cum Mechanic Power Plant","https://dgt.gov.in/sites/default/files/2024-02/Operator_cum_Mechanic_Power_Plant.pdf"),
("PP-IN-OPTCL","Odisha Power Transmission Corporation, advertisement 2025-26, Junior Maintenance and Operator Trainee","https://optcl.co.in/Writereaddata/NewsArea/Advertisement_2025-26_-_NEW_-_JUNIOR_MAINTANENCE___OPERATOR_TRAINEE.pdf"),
("PP-US-USACE","USAJOBS, Corps of Engineers, Power Plant Trainee, notices 875305900 and 878537800 of 2026","https://www.usajobs.gov/job/875305900"),
("PP-US-RECL","USAJOBS, Bureau of Reclamation, Powerplant Operator, Hungry Horse, February 2026","https://www.usajobs.gov/job/858359500"),
("PP-US-ONET","O*NET OnLine, Power Plant Operators 51-8013.00","https://www.onetonline.org/link/details/51-8013.00"),
("PP-UK-ST0154","Skills England, Maintenance and operations engineering technician, ST0154","https://skillsengland.education.gov.uk/apprenticeships/st0154-v1-6"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (as read for `indpay`)",L),
("IP-ID-JT","Central Java, district and sector minimum wages 2026 (as read for `indpay`)",L),
]
R+=[
"fr-coef | France, electricity and gas industry, hiring coefficients: no diploma 272.61; CAP 277.79; vocational baccalauréat 282.88; BTS 325.02; floors of groups 9 and 10 331.88 and 364.58; pay = base salary x (1 + place) x coefficient/100 x seniority; the text's examples use 24 and 25 % for the place, 1.02 from three to six years and 1.037 from six; the thirteenth month comes on top | 272.61--364.58 | coefficient | PP-FR-IEG",
"fr-snb | France, national base salary of the industry on 1 January 2026, derived from the example of annex 3: 2,945.18 / (1.25 x 3.676 x 1.18) = 543.18, and from that of article 4.2: 2,801.51 / (1.24 x 4.0778 x 1.02) = 543.18 | 543.18 | EUR a month | PP-FR-IEG",
"fr-place | France, derived for 24 %: 543.18 x 1.24 x 2.8288 = 1,905.30; x 3.2502 = 2,189.17, x 1.02 = 2,232.95; x 3.3188 x 1.02 = 2,280.08; x 1.037 = 2,318.08; x 3.6458 x 1.037 = 2,546.48; the coefficients after the first are assumed by this book | 1905.30--2546.48 | EUR a month | PP-FR-IEG",
"fr-edf | France, EDF, operator of a plant: member of the control team in continuous service; runs and watches the installations to meet the production programme; coordinates work in the field, watches parameters, handles emergencies, keeps the record; two or three years after the baccalauréat in chemistry, automation, mechanics, electricity or industrial computing, and solid industrial experience; closed space of the control room | 2--3 | years of study | PP-FR-EDF",
"fr-edfpay | France, same page: 30,000 to 35,000 euros a year by the diploma, with variable pay and social cover, more with experience | 30000--35000 | EUR a year | PP-FR-EDF",
"fr-next | France, same page, next posts: head of operations, coordinator of technical work, operations engineering, trainer | 4 | posts | PP-FR-EDF",
"fr-hyd | France, EDF Hydro, operating agent at a dam and plant: takes part in watching and running the installations, everyday maintenance, small work sites, water safety, passage of floods; rounds and travel; from CAP to vocational baccalauréat in electromechanics, electrical engineering, maintenance or boilermaking; next step technician | 3 | levels of diploma | PP-FR-HYD",
"nl-func | Netherlands, energy producers, post of production technician, scale 7: helps to keep electricity production undisturbed by operating and checking in the control room and on site (boiler house, turbine hall), with first-line maintenance, under a senior; senior secondary vocational level or diploma of engineer in power plants | 7 | scale | PP-NL-PLB",
"nl-shift | Netherlands, same agreement: shift workers get an extra on the scale pay and time off, by the weight of the roster; hours from 21.00 to 7.00 and at weekends weigh more | rule | text | PP-NL-PLB",
"nl-scale | Netherlands, ENGIE Energie, January 2026, scale A7: minimum 2,926, norm 4,179, maximum 5,016 | 2926--5016 | EUR a month | PP-NL-ENGIE",
"nl-step | Netherlands, same agreement, yearly rise by the place in the scale: 4.5 % from 70 to 80 % of the norm, 3.5 % to 90, 3 % to 100, 2.5 % to 110, 2 % to 120 | 2--4.5 | % a year | PP-NL-ENGIE",
"nl-place | Netherlands, derived: 2,926 raised by that table: after 2 years 3,195, 3 years 3,339, 5 years 3,611, 10 years 4,227; the operator placed in scale A7 by this book, after scale 7 of the sector | 3195--4227 | EUR a month | PP-NL-ENGIE",
"es-tab | Spain, Naturgy, technical-operative group, yearly pay 2026 after the signature: level 1 26,535.95; 2 28,143.84; 3 29,216.75; 4 30,288.47; 5 31,899.17; 6 34,042.03; 7 35,384.42 | 26535.95--35384.42 | EUR a year | PP-ES-NAT",
"es-step | Spain, same agreement: the three lowest levels are entry levels, passed automatically, one a year; the next is the basic level, full command of the post; the higher ones reward development; the post of generation worker is in the technical-operative group | 3 | levels | PP-ES-NAT",
"es-place | Spain, same agreement: levels 4 to 5 at five years and 5 to 6 at ten, assumed by this book | 4--6 | levels | PP-ES-NAT",
"es-hours | Spain, same agreement: 1,672 hours of work a year | 1672 | hours | PP-ES-NAT",
"es-tit | Spain, Técnico Superior en Centrales Eléctricas: 2,000 hours, higher grade; jobs: plant worker and control operator of a thermal power station, operator of a control centre of hydroelectric stations, technician for operation and maintenance; plants on coal, gas, diesel, biomass, solar heat, and water | 2000 | hours | PP-ES-RD258",
"es-boiler | Spain, same decree: the course covers the knowledge asked for the card of industrial boiler operator | rule | text | PP-ES-RD258",
"pt-tab | Portugal, Empresa de Eletricidade da Madeira, pay bases 2025 (total): 12 1,130; 13 1,187; 14 1,251; 15 1,323; 16 1,403; 17 1,453; 18 1,527; 20 1,726 | 1130--1726 | EUR a month | PP-PT-EEM",
"pt-place | Portugal, same agreement: the operator placed at base 13 on entry, 14 from two years, 15 to 16 at five, 17 to 18 at ten, assumed by this book | 13--18 | bases | PP-PT-EEM",
"pt-shift | Portugal, same agreement: three shifts with rotating days off add 25 % of the monthly pay, up to 496.73 euros; two shifts 17.5 %, up to 347.45; 14.90 euros a month for each year of service | 25 / 17.5 / 14.90 | % / % / EUR | PP-PT-EEM",
"br-itaipu | Brazil, Itaipu Binacional, plant operator: 5,071.34; technical diploma in electro-electronics, electrotechnics, electromechanics, mechanics or mechatronics, registration with the professional council, rotating shifts, physical fitness | 5071.34 | BRL a month | PP-BR-ITAIPU",
"br-work | Brazil, same notice: periodic readings of generating units and transmission lines; daily inspections of the plant, main dam, spillway and substations; switching to procedures; signals and alarms; noise, heights, electrical risk; long periods standing, on foot or by bicycle; fixed ladders | 5 | tasks | PP-BR-ITAIPU",
"br-test | Brazil, same notice: written test of 50 questions, 30 of them on the subject; shifts of six or eight hours | 50 / 30 | questions | PP-BR-ITAIPU",
"in-dgt | India, trade Operator cum Mechanic Power Plant: apprenticeship of two years (six months of basic training, 18 months in the plant), twelve months for holders of an ITI certificate; class 10 | 2 | years | PP-IN-DGT",
"in-job | India, same curriculum, the operator: runs boilers, turbines, generators; adjusts boiler controls to give steam at the right temperature and pressure; synchronises an incoming generator and closes the breaker at the exact instant; samples of oil and water; notes faults on the log sheet; pumps, fans, coal mills, condensers | 6 | tasks | PP-IN-DGT",
"in-optcl | India, public grid company of Odisha, junior maintenance and operator trainee: class 10 and an ITI certificate as electrician with 60 %; stipend 17,000 for one year, then scale 25,600 to 81,200 with allowances | 17000 / 25600 | INR a month | PP-IN-OPTCL",
"us-trainee | United States, Corps of Engineers, power plant trainee: a four-year programme, the first year common to operators, electricians and mechanics, then the craft; 36.58 dollars an hour in one notice of 2026 and 37.72 in another | 36.58 / 37.72 | USD an hour | PP-US-USACE",
"us-body | United States, same notice: much walking and climbing of ladders and stairs, awkward and cramped positions, objects of up to 45 pounds (20 kilograms); large valves; good distant vision and basic colours asked | 45 | pounds | PP-US-USACE",
"us-recl | United States, Reclamation, Hungry Horse dam: 51.66 dollars an hour at first, 53.81 after a year, 55.96 after two | 51.66--55.96 | USD an hour | PP-US-RECL",
"us-hydro | United States, same notice: starts, stops and controls generators to meet needs of water or power; switching at up to 230 kilovolts; controls gates and valves to steer the flow of the river; US citizens only | 230 | kilovolts | PP-US-RECL",
"us-ctx | United States, power plant operators: more than 40 hours a week 78 %; hazardous conditions every day 65 %; noise every day 61 %; very hot or cold every day 57 %; high places every day 40 %; an error extremely serious 70 %; contaminants every day 53 % | 78 / 65 / 61 / 57 / 40 / 70 / 53 | % of answers | PP-US-ONET",
"us-tasks | United States, same group: match the generator to the phase, frequency and voltage; act on readings of charts and meters at set times; start and stop generators, pumps and turbines; watch for signs of trouble | 4 | tasks | PP-US-ONET",
"us-edu | United States, same group, asked of a new hire: high-school diploma 60 %, two-year degree 14 % | 60 / 14 | % of answers | PP-US-ONET",
"us-emp | United States, same group: 29,800 employees in 2025; employment expected to fall by 1 % or more by 2035; 2,300 openings a year | 29800 / 2300 | employees / openings | PP-US-ONET",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8133 Energy plant operatives, full-time: mean 51,940.3, no median or percentile published | 51940 | GBP a year | ONS-ASHE-T14",
"uk-ratio | United Kingdom, same table, SOC 8134 Water and sewerage plant operatives, full-time: percentiles against the mean | 0.73 / 0.77 / 0.87 / 0.98 | ratio | ONS-ASHE-T14",
"uk-app | United Kingdom, apprenticeship of maintenance and operations engineering technician, typically 36 to 42 months, 3 GCSEs at grade C or higher with mathematics, English and science; its option for plant operations closed on 31 December 2025, replaced by engineering maintenance technician | 36--42 | months | PP-UK-ST0154",
]
