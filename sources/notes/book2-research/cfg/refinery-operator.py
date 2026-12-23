import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="refinery-operator"; prefix="refop"; title="Refinery operator"
intro="""Pay: INSEE unit 625A (France), company agreement of Zeeland Refinery (Netherlands), refining agreement of Moeve, values of 2023 (Spain), company agreement of Petrogal 2026 (Portugal), Petrobras notice 2023 (Brazil), Bharat Petroleum notice July 2026 (India), sectoral minimum of oil refining in Balikpapan (Indonesia), Saudi class D, wage percentiles of 51-8093 (United States), ASHE 8113 with an apprentice's wage (United Kingdom). Shared rows used: `indpay`, `indrt`, `plineop`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("625A","Pilotes d'installation lourde des industries de transformation : agroalimentaire, chimie, plasturgie, énergie")
_n="refop:nl-tab refop:nl-post"
nl=[(2589,2589,"month",13,2025,"A",_n,"Company agreement of Zeeland Refinery, October 2025: learner, then process operator 4, 3 and 1; the years are assumed; 13 payments, and 30\\,\\% on top for round-the-clock shifts.","learner, group VIII"),
(2999,2999,"month",13,2025,"A",_n,"","process operator 4, group V, step 2"),(3408,3408,"month",13,2025,"A",_n,"","process operator 3, group IV, step 7"),(4029,4029,"month",13,2025,"A",_n,"","process operator 1, group II, step 10")]
_e="refop:es-tab refop:es-post"
es=[(24334.10,24334.10,"year","",2023,"A",_e,"Agreement of the Moeve refineries near Gibraltar and in Tenerife, final values of 2023: field operator at level 5, then 6 and 7; the levels after entry are assumed; shift pay comes on top.","level 5, first year"),
(31874.26,35851.22,"year","",2023,"A",_e,"","level 5, second and third year"),(45365.79,45365.79,"year","",2023,"A",_e,"","level 6, fifth year"),(49134.38,49134.38,"year","",2023,"A",_e,"","level 7")]
_p="refop:pt-tab refop:pt-post elec:pt-14"
pt=[(1199,1199,"month",14,2026,"A",_p,"Company agreement of Petrogal, May 2026: technician for production I, then II; the steps for the years are assumed; 14 payments.","level H, step 1"),
(1361,1468,"month",14,2026,"A",_p,"","level H, steps 2 and 3"),(1606,1740,"month",14,2026,"A",_p,"","level H, steps 4 and 5"),(2106,2201,"month",14,2026,"A",_p,"","level G, steps 1 to 3")]
br=[(5878.82,5878.82,"month",13,2023,"S","refop:br-petro elec:br-13","Technical-level post in operation at Petrobras, notice of December 2023: guaranteed lowest pay in all; 13 payments.","on admission")]
for p,k,t in (("2-3",1.015,"half a grade"),("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(5878.82*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the pay on admission (refop:br-petro) times {t} of 3 % (indpay:br-imb-step, another public body): 5,878.82 x {k} | {v:.2f} | BRL a month | RF-BR-PETRO")
    br.append((v,v,"month",13,2023,"E",f"refop:br-est-{p} refop:br-petro indpay:br-imb-step","",f"the pay on admission raised by {t} of 3\\,\\%"))
globals()["in"]=grow3("refop",R,"in",26500,"refop:in-bpcl","India","INR a month","RF-IN-BPCL",("month",12,2026),"State company Bharat Petroleum, notice of July 2026: first basic pay of a process technician; the dearness allowance and others come on top and are not in this figure.")
id=id_sector("refop",R,4024614.91,4024614.91,"refop:id-bpp","refop:id-bpp","Legal minimum of 2026 for oil refining in the city of Balikpapan, East Kalimantan, where one of the state refineries stands; no published pay of the company was found.")
R[:]=[r.replace("IP-ID-JT","RF-ID-KALTIM") for r in R]
sa=sa_w("d","a skilled technician, assumed")
us=("51-8093","petroleum pump system operators, refinery operators and gaugers",57110,77510,96710,106320,115880)
R.append("uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8113 Chemical and related process operatives, full-time employee jobs (16.0 thousand): gross annual pay, P10 24,238, P25 29,299, median 33,902, P75 42,439 | 33902 | GBP a year | ONS-ASHE-T14")
uk=[]
for p,v,t in (("0",24784.5,"the legal minimum of 2026 for a full-time year (indpay:uk-floor), just above the 10th percentile"),("2-3",33902,"the median"),("5",38170,"half-way from the median to the 75th percentile"),("10",42439,"the 75th percentile")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: {t} of chemical and related process operatives (refop:uk-ashe), placed higher than for the chemical plant operator because the US medians of the two groups differ (refop:us-oes, cheop:us-oes) | {v} | GBP a year | ONS-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"refop:uk-est-{p} refop:uk-ashe","" if p!="0" else "Survey of 2025 for chemical and related process operatives; no survey counts refineries alone, so the upper half of the group is used from the second year on.",t))
S=[]
S+=[("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("RF-NL-ZR","FNV, Zeeland Refinery, cao 1 October 2025 to 30 September 2026","https://www.fnv.nl/getmedia/18fba138-f4e5-43c4-8fc4-a3c18e9dab7d/233-zeeland-refinery-cao-01-10-2025-tm-30-09-2026-v23072026.pdf?ext=.pdf"),
("RF-ES-MOEVE","BOE-A-2026-10491, III Convenio colectivo de Refino 2023--2025, Moeve","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-10491"),
("RF-PT-BTE18","Boletim do Trabalho e Emprego 18/2026, company agreement of Petrogal","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte18_2026.pdf"),
("RF-BR-PETRO","Petrobras, notice no. 1, PSP 2023.2, technical level","https://cdn.cebraspe.org.br/concursos/petrobras_23_ntj/arquivos/ED_1_PETROBRAS_PSP_23_2_ABERTURA.PDF"),
("RF-IN-BPCL","Bharat Petroleum, recruitment of non-management staff, Kochi and Mumbai refineries, July 2026","https://www.bharatpetroleum.in/images/files/BPCL-KR-and-MR-NON-MGMT-RECT-NOTIFICATION-july-26.pdf"),
("RF-FR-CIDJ","CIDJ, Opérateur / Opératrice de raffinerie","https://www.cidj.com/s-orienter/metiers/operateur-operatrice-de-raffinerie"),
("RF-ID-KALTIM","Governor of East Kalimantan, announcement of the district and sectoral minimum wages 2026, December 2025","https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209"),
("RF-ID-KPI","Kilang Pertamina Internasional, Bisnis Kami","https://kpi.pertamina.com/id/profil-perusahaan/bisnis-kami"),
("RF-US-ONET","O*NET OnLine, Petroleum Pump System Operators, Refinery Operators, and Gaugers 51-8093.00","https://www.onetonline.org/link/details/51-8093.00"),
("RF-UK-FAA","Find an apprenticeship, Process Industry Manufacturing Technician Apprentice (Process Operator), EET Fuels, closed April 2026","https://www.findapprenticeship.service.gov.uk/apprenticeship/VAC2000022404")]
R+=[
"fr-job | France: opens and closes valves, checks pressure, reads the values, makes tests and safety trials, takes samples; sends data to the control post with connected tools; supervises outside firms on the unit; sees that nothing escapes into the environment | 5 | tasks | RF-FR-CIDJ",
"fr-cond | France, same sheet: outdoors, always on the move as the console operator directs; usually three shifts, weekends and holidays; noise, gases, chemicals; protective clothing against noise and chemicals; good sight, hearing and smell needed | rule | text | RF-FR-CIDJ",
"fr-route | France, same sheet: vocational baccalaureate in processes of chemistry, water and paper, or in production for pharmacy, food and cosmetics; or a university diploma (BUT) in energy | 3 | diplomas | RF-FR-CIDJ",
"fr-next | France, same sheet: after some years outside, console operator in the control room | 1 | step | RF-FR-CIDJ",
"nl-tab | Netherlands, Zeeland Refinery, monthly pay October 2025: group VIII step 0 2,589; V step 2 2,999; IV step 7 3,408; II step 10 4,029; I steps 0 to 18 3,592 to 4,728 (step 20 4,827); S step 0 3,890 to 18 5,550 | 2589--5550 | EUR a month | RF-NL-ZR",
"nl-post | Netherlands, same agreement: learner operator VIII and VII; process operator 5 to 1 in VI to II; II A with an A2 certificate; control-room operator I; head operator S; the years are assumed by this book | 9 | groups | RF-NL-ZR",
"nl-shift | Netherlands, same agreement: 30 % on top of the basic pay for round-the-clock shifts; a learner is hired for at most two years and may move up after one | 30 / 2 | % / years | RF-NL-ZR",
"es-tab | Spain, Moeve refineries of Gibraltar-San Roque and Tenerife, yearly basic pay with values of 2023: level 5, years 1 to 5: 24,334.10; 31,874.26; 35,851.22; 41,894.94; 41,894.94; level 6 25,499.43 to 45,365.79; level 7 28,180.80 to 49,134.38; level 8 30,802.80 to 55,503.04 | 24334.10--55503.04 | EUR a year | RF-ES-MOEVE",
"es-post | Spain, same agreement: field operator at level 5: runs, watches and keeps safe pumps, compressors, towers and reactors; level 6 after certified training in several units; levels for later years assumed by this book | 5--6 | level | RF-ES-MOEVE",
"es-relief | Spain, same agreement: a person on rotating shifts may not leave the post before the one who takes over has come; 1,680 hours a year | 1680 | hours a year | RF-ES-MOEVE",
"es-permit | Spain, same agreement: tasks that lead to level 6: signing permits for cold work, circulation permits, basic analyses of the unit | 3 | tasks | RF-ES-MOEVE",
"es-exam | Spain, same agreement: internal competitions with an examination for posts up to level 7 | 7 | level | RF-ES-MOEVE",
"pt-tab | Portugal, Petrogal, monthly base 2026: level H operational, steps 1 to 8: 1,199; 1,361; 1,468; 1,606; 1,740; 1,878; 2,011; 2,106; level G 2,106; 2,148; 2,201; 2,256; level F 2,256 to 2,404 | 1199--2404 | EUR a month | RF-PT-BTE18",
"pt-post | Portugal, same agreement: operational technician for production I in H, II in G, III in F; the years are assumed by this book | 3 | grades | RF-PT-BTE18",
"br-petro | Brazil, Petrobras, technical level, December 2023: basic pay 3,446.23 and guaranteed lowest pay 5,878.82 | 5878.82 | BRL a month | RF-BR-PETRO",
"br-route | Brazil, same notice, operation: a technical course of secondary level in chemistry, petrochemistry, oil and gas, mechanics, automation, electricity and others; registration with the professional council | 26 | courses | RF-BR-PETRO",
"br-exam | Brazil, same notice: the test for operation opens with acids, bases, salts, oxides and redox reactions | list | subjects | RF-BR-PETRO",
"in-bpcl | India, Bharat Petroleum, July 2026: grade NG-2, first basic pay 26,500 in the scale 26,500--34,000, dearness allowance and others on top | 26500 | INR a month | RF-IN-BPCL",
"in-entry | India, same notice: diploma in chemical engineering, 60 % of marks in the general category, one year of work or apprenticeship after it, age 18 to 25; 30 places for process technicians in Mumbai and 33 for process operators in Kochi | 18--25 / 30 / 33 | years / places / places | RF-IN-BPCL",
"in-test | India, same notice: computer test of 100 questions in 120 minutes, 60 on the subject and 40 general, then a skill test and a medical examination | 100 / 120 | questions / minutes | RF-IN-BPCL",
"id-bpp | Indonesia, East Kalimantan, sectoral minimum wage 2026 of the city of Balikpapan, refining of petroleum: 4,024,614.91 (general minimum of the city 3,856,694.43) | 4024614.91 | IDR a month | RF-ID-KALTIM",
"id-kpi | Indonesia, state company: refineries (Refinery Units) at Dumai, Plaju, Cilacap, Balikpapan, Balongan and Kasim | 6 | refineries | RF-ID-KPI",
"id-out | Indonesia, same page, products sold abroad: heavy fuel oils, decant oil, green coke, light naphtha, orthoxylene | 5 | products | RF-ID-KPI",
"id-green | Indonesia, same page: project of a green refinery at Cilacap, to make diesel and aviation fuel from used cooking oil | 1 | project | RF-ID-KPI",
"us-tasks | United States: signal to others by radio to open and close valves; watch gauges and meters; start pumps and regulate the flow between tanks and lines; operate panels for temperature and pressure; report equipment for repair | 5 | tasks | RF-US-ONET",
"us-ctx | United States, same group: safety clothing daily 100 %; outdoors in all weathers daily 87 %; contaminants daily 77 %; hazardous conditions daily 76 %; heat or cold daily 76 %; noise daily 67 %; high places daily 56 %; more than 40 hours a week 62 %; an error extremely serious 51 %; standing about half the time 65 % | 100 / 87 / 77 / 76 / 76 / 67 / 56 / 62 / 51 / 65 | % of answers | RF-US-ONET",
"us-auto | United States, same group: work highly automated 50 %; time pressure daily 35 % | 50 / 35 | % of answers | RF-US-ONET",
"us-edu | United States, same group, asked of a new hire: high-school diploma 97 % | 97 | % of answers | RF-US-ONET",
"us-emp | United States, same group: 32,900 employees in 2025; employment expected to fall by 1 % or more by 2035; 2,700 openings a year | 32900 / 2700 | employees / openings | RF-US-ONET",
"uk-app | United Kingdom: a refinery company in Cheshire advertised for apprentice process operators (process industry manufacturing technician) in spring 2026 | 1 | advertisement | RF-UK-FAA",
]
