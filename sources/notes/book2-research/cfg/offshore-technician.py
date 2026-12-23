import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="offshore-technician"; prefix="ofs"; title="Offshore oil and gas technician"
intro="""Pay: none in France and Portugal (no production at sea); company agreement of NAM, April 2026 (Netherlands); agreement of the Enagás group, base table of 2024 with its raises (Spain); Petrobras agreement 2023--2025, table for offshore work with 10 % confinement supplement (Brazil); Oil India scale, grade VII, wells on land (India); sectoral minimum of oil and gas extraction in East Kalimantan (Indonesia); Saudi class D; medians of four oil-field groups (United States); Energy Services Agreement 2022 (United Kingdom). Shared rows used: `indpay`, `indrt`, `plineop`, `cheop`, `refop`, `ppop`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("none","ofs:fr-none"); pt=("none","ofs:pt-none")
_n="ofs:nl-tab ofs:nl-place"
nl=[(36953,36953,"year","",2026,"A",_n,"Company agreement of NAM, April 2026, yearly base with all 14 payments; the groups of the first years are assumed; 25\\,\\% for two weeks on and two off, and 2.5\\,\\% of a month for each night at sea, come on top.","group 10, minimum"),
(41247,41247,"year","",2026,"A",_n,"","group 9, minimum"),(48014,48014,"year","",2026,"A",_n,"","the agreement's example of an operator, group 8"),(56488,56488,"year","",2026,"A",_n,"","group 8, normal top")]
_e="ofs:es-tab ofs:es-level"
def _y(v): return round(v*1.0175*1.015,2)
es=[(_y(29184.80),)*2+("year","",2026,"A",_e,"Agreement of the Enagás group, which runs the Gaviota platform: technical specialists, table of 2024 with the raises agreed for 2025 and 2026; pluses for days, nights and the crane at sea come on top.","level 18"),
(_y(35020.96),)*2+("year","",2026,"A",_e,"","level 16"),(_y(41428.96),)*2+("year","",2026,"A",_e,"","level 13, the basic level"),(_y(41428.96),_y(44691.36),"year","",2026,"A",_e,"","levels 13 to 12")]
_b="ofs:br-tab ofs:br-level elec:br-13"
br=[(8729.19,8729.19,"month",13,2023,"A",_b,"Petrobras agreement 2023--2025, pay with the supplements for on-call work at sea and the lowest confinement supplement (10\\,\\%), first region; the levels after the first years are assumed; 13 payments.","level 437"),
(9060.79,9405.12,"month",13,2023,"A",_b,"","levels 438 and 439"),(10133.50,10133.50,"month",13,2023,"A",_b,"","level 441"),(11763.84,11763.84,"month",13,2023,"A",_b,"","level 445")]
globals()["in"]=[]
for p,k in (("0",0),("2-3",2.5),("5",5),("10",10)):
    v=round(37500*1.591*12*1.03**k,-2)
    globals()["in"].append((v,v,"year","",2026,"E",f"ofs:in-est-{p} ofs:in-oil indpay:in-ida indpay:in-bhel","" if k else "Scale of Oil India for diploma holders at its wells on land, with 59.1\\,\\% dearness allowance and 3\\,\\% more a year; it stands in for the pay on the platforms, which was not found.","first step x dearness allowance"+(" x 1.03 a year" if k else "")))
    R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: 37,500 (ofs:in-oil) x 1.591 (indpay:in-ida) x 12"+(f" x 1.03^{k} (indpay:in-bhel)" if k else "")+f"; wells on land stand in for platforms | {v:.0f} | INR a year | OF-IN-OIL")
id=id_sector("ofs",R,3968518,4975637,"ofs:id-prov","ofs:id-bont","Legal minimum of 2026 for oil and gas extraction in East Kalimantan, off which many fields lie: the province, and the city of Bontang.")
R[:]=[r.replace("IP-ID-JT","OF-ID-BONT") for r in R]
sa=sa_w("d","a skilled technician, assumed")
_u="ofs:us-oes"
us=[]
for p,v,t in (("0",38850,"25th percentile of roustabouts"),("2-3",46960,"median of roustabouts"),("5",58620,"median of derrick operators"),("10",67890,"median of rotary drill operators")):
    R.append(f"us-est-{p} | Estimate, United States, {rng(p)} years: the {t} (ofs:us-oes), on land and at sea together; the order of the posts is assumed | {v} | USD a year | OF-US-W")
    us.append((v,v,"year","",2025,"E",f"ofs:us-est-{p} ofs:us-oes","Survey of 2025 for oil-field workers on land and at sea: from deck hand to derrick operator and driller; the years are assumed." if p=="0" else "",f"the {t}"))
_k="ofs:uk-tab ofs:uk-grades"
uk=[(37176.30,37176.30,"year","",2022,"A",_k,"Energy Services Agreement for the British shelf, lowest rates from July 2022, 189 paid days a year; later rates were not found; the years for each grade are assumed.","grade 5, general assistant"),
(52984.26,52984.26,"year","",2022,"A",_k,"","grade 4, deck operator"),(59988.60,59988.60,"year","",2022,"A",_k,"","grade 1, production technician"),(59988.60,59988.60,"year","",2022,"A",_k,"","grade 1, production technician")]
S=[("OF-FR-SEN","French Senate, report no. 297 (2025--2026) on hydrocarbons in the overseas territories","https://www.senat.fr/rap/l25-297/l25-297_mono.html"),
("OF-PT-PROD","DGEG, Portugal, Recursos minerais energéticos, produção","https://www.dgeg.gov.pt/pt/estatistica/geologia/recursos-minerais-energeticos/producao/"),
("OF-PT-HIST","DGEG, Portugal, Petroleum geology, exploration history","https://www.dgeg.gov.pt/en/vertical-areas/geology/petroleum-co2-geological-storage/petroleum-geology/exploration-history/"),
("OF-PT-BAN","DGEG, Portugal, Pesquisa e exploração de petróleo, areas granted","https://www.dgeg.gov.pt/pt/areas-setoriais/geologia/petroleo-armazenamento-de-co2/publicitacao-areas-atribuidas/pesquisa-e-exploracao-de-petroleo/"),
("OF-NL-NAM","FNV, NAM, cao 1 April 2026 to 31 March 2029","https://www.fnv.nl/getmedia/96031c25-a2a8-4626-8f70-deba5afe12fb/27-nam-de-nederlandse-aardolie-maatschappij-cao-01-04-2026-tm-31-03-2029-v09092026.pdf?ext=.pdf"),
("OF-NL-NZL","Noordzeeloket (Dutch government), Oil and gas extraction","https://noordzeeloket.nl/en/functions-use/olie-gaswinning/"),
("OF-ES-ENA","BOE-A-2024-8345, IV Convenio colectivo del Grupo Enagás","https://www.boe.es/buscar/doc.php?id=BOE-A-2024-8345"),
("OF-ES-STO","Enagás, Almacenamientos subterráneos","https://www.enagas.es/es/transicion-energetica/red-gasista/infraestructuras-energeticas/almacenamientos-subterraneos/"),
("OF-ES-CAS","BOE-A-2024-27477, permission to seal the wells of the Casablanca platform","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2024-27477"),
("OF-BR-ACT","Petrobras, Acordo coletivo de trabalho 2023--2025, published by FUP","https://fup.org.br/wp-content/uploads/2023/12/Petrobras-Acordo_Coletivo_de_Trabalho_ACT_2023-2025.pdf"),
("OF-BR-IFRN","IFRN, Técnico subsequente em Petróleo e Gás","https://portal.ifrn.edu.br/cursos/tecnicos/tecnico-subsequente/petroleo-e-gas/"),
("RF-BR-PETRO","Petrobras, notice of December 2023 (as read for `refop`)","sources/ledger/refinery-operator.md"),
("OF-IN-OIL","Oil India, advertisement HRAQ/REC-WP-B/2023-66 of 28 March 2023","https://www.oil-india.com/download-current-opening-document?odetail=NlVheA%3D%3D"),
("OF-ID-PROV","Governor of East Kalimantan, decree 100.3.3.1/K.482/2025, sectoral minimum wages of the province 2026","https://disnakertrans.kaltimprov.go.id/download/kaltim-umsp-tahun-2026/?wpdmdl=1261"),
("OF-ID-BONT","Governor of East Kalimantan, announcement of the district and sectoral minimum wages 2026, December 2025","https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209"),
("OF-SA-SADA","Saudi Arabian Drilling Academy, Admission","https://sada.edu.sa/admission-2/"),
("OF-US-W","O*NET OnLine, wages of 47-5071.00, 47-5011.00, 47-5012.00 and 47-5013.00","https://www.onetonline.org/link/localwages/47-5071.00"),
("OF-US-ONET","O*NET OnLine, Service Unit Operators, Oil and Gas 47-5013.00","https://www.onetonline.org/link/details/47-5013.00"),
("OF-US-ROUST","O*NET OnLine, Roustabouts, Oil and Gas 47-5071.00","https://www.onetonline.org/link/details/47-5071.00"),
("OF-UK-ESA","Energy Services Agreement, issue 5, July 2022, published by industriAll Europe","https://news.industriall-europe.eu/documents/upload/2022/12/638070592763028272_ESA.pdf"),
("OF-UK-HSE","HSE, Offshore statistics and regulatory activity report 2025","https://www.hse.gov.uk/offshore/assets/docs/hsr2025.pdf"),
("OF-UK-NCS","National Careers Service, Offshore drilling worker","https://nationalcareers.service.gov.uk/job-profiles/offshore-drilling-worker"),
("OF-UK-OPITO","OPITO, Basic Offshore Safety Induction and Emergency Training (BOSIET) with CA-EBS","https://opito.com/standards-and-qualifications/industry-standards-library/basic-offshore-safety-induction-and-emergency-training-bosiet-with-compressed-air-emergency-breathing-system-ca-ebs-stcw-95-2010-conversion")]
R+=[
"fr-none | France: about 550,000 tonnes of crude oil were produced in 2024, about 1 % of what the country uses, only from wells on land, mainly in the Paris and Aquitaine basins; there is no production at sea | 0 | offshore production | OF-FR-SEN",
"pt-none | Portugal: the energy directorate states that the country produces no oil, coal or natural gas and imports all of it | 0 | production | OF-PT-PROD",
"pt-wells | Portugal: of 25 wells drilled at sea until 1985, 6 showed oil and samples were recovered in 2 | 25 / 6 / 2 | wells | OF-PT-HIST",
"pt-ban | Portugal: law 98/2021, article 45, forbids new concessions to search for or produce oil and gas in the country | 2021 | year of the law | OF-PT-BAN",
"nl-tab | Netherlands, NAM, yearly base pay from April 2026 (13th and 14th month included): group 10 from 36,953 to 45,531, group 9 from 41,247 to 50,898, group 8 from 45,718 to 56,488 (normal top), 67,258 (highest); example in the agreement: a technician of 25 with some years of work, taken on as operator in group 8, has 48,014 | 36953--56488 | EUR a year | OF-NL-NAM",
"nl-place | Netherlands, same agreement: groups are given by points and the posts are not listed; groups 10 and 9 for the first years are assumed by this book | 10 / 9 / 8 | groups | OF-NL-NAM",
"nl-rota | Netherlands, same agreement: at sea two shifts, 14 days on and 14 days off; 11 hours of work and 1 of break a day, by day from 06.45 to 18.45; for each day on, one day off | 14 / 14 / 11 | days on / days off / hours | OF-NL-NAM",
"nl-extra | Netherlands, same agreement: shift supplement 25 % of the month's pay for 14 days on and off; sea supplement 2.5 % of the basic month's pay for each night at sea; night shift 2.5 % for each night | 25 / 2.5 / 2.5 | % | OF-NL-NAM",
"nl-fields | Netherlands: about 160 production locations in the Dutch part of the North Sea; no ship may come within 500 metres of a platform; platforms no longer in use must be removed | 160 / 500 | locations / metres | OF-NL-NZL",
"es-tab | Spain, Enagás group, yearly pay 2024: level 18 29,184.80, level 16 35,020.96, level 13 41,428.96, level 12 44,691.36; raises agreed 1.75 % for 2025 and 1.50 % for 2026 | 29184.80--44691.36 | EUR a year | OF-ES-ENA",
"es-level | Spain, same agreement: technical specialists enter at level 18 and gain one level a year up to level 13 after five years; levels 12 to 7 come by development | 18 / 13 | levels | OF-ES-ENA",
"es-plus | Spain, same agreement, platform, 2026: 33.70 for each day and 33.70 for each night at sea, 47.93 for a night worked, 99.56 for each day in charge of the crane | 33.70 / 47.93 / 99.56 | EUR a day | OF-ES-ENA",
"es-fly | Spain, same agreement: crews go to the platform from the airport of Sondika in weekly turns; when the weather keeps them from leaving, the extra stay is paid as overtime | 1 | week | OF-ES-ENA",
"es-spec | Spain, same agreement: technical specialists hold vocational training of middle or higher grade, or the same knowledge | list | schooling | OF-ES-ENA",
"es-store | Spain: Enagás runs three underground gas stores, at Serrablo, Gaviota (off Biscay) and Yela, in old gas fields or deep water-bearing rock | 3 | stores | OF-ES-STO",
"es-casa | Spain: the oil platform Casablanca, about 50 km from the coast of Tarragona, stopped for good in June 2021; its wells are being sealed | 2021 / 50 | year / km | OF-ES-CAS",
"br-tab | Brazil, Petrobras, agreement 2023--2025, on-call work with 10 % confinement supplement, region 1, monthly: level 437A 8,729.19; 438A 9,060.79; 439A 9,405.12; 441A 10,133.50; 445A 11,763.84; with 30 % confinement level 437A has 9,619.87; basic pay of 437A 3,446.23 | 8729.19--11763.84 | BRL a month | OF-BR-ACT",
"br-level | Brazil: a new technician starts at a basic pay of 3,446.23 (notice of December 2023), which is level 437A; the levels for 2--3, 5 and 10 years are assumed by this book | 437A | level | RF-BR-PETRO",
"br-conf | Brazil, same agreement: confinement supplement of 10, 15 or 30 %, due from the first day on board however short the stay; on-call supplement 40 % | 10 / 15 / 30 / 40 | % | OF-BR-ACT",
"br-ballast | Brazil, Petrobras notice of December 2023, ballast operation: runs the ballast, mooring, engine and pump systems, and the loading, unloading and shifting of cargo on the platform; technical course of secondary level (oil and gas, mechanics, electrics, shipbuilding and others) and registration with the professional council | 1 | post | RF-BR-PETRO",
"br-ifrn | Brazil, federal institute IFRN, technician in oil and gas after secondary school: 1,715 hours in two years | 1715 / 2 | hours / years | OF-BR-IFRN",
"in-oil | India, Oil India, notice of March 2023, grade VII: pay scale 37,500--145,000 for a three-year diploma in mechanical, civil or instrumentation engineering; grade III 26,600--90,000 after twelfth class; shifts in remote installations, described as arduous and hazardous; fields on land in Assam and Arunachal Pradesh | 37500 / 26600 | INR a month | OF-IN-OIL",
"id-prov | Indonesia, East Kalimantan, provincial minimum wage 2026 for oil extraction, gas extraction and their services | 3968518 | IDR a month | OF-ID-PROV",
"id-bont | Indonesia, East Kalimantan, city of Bontang, sectoral minimum wage 2026 for gas extraction and services to oil and gas extraction | 4975637 | IDR a month | OF-ID-BONT",
"sa-sada | Saudi Arabia, drilling academy, diploma of drilling operator or of well service operator (work on land and at sea): high-school leavers with 70 % on average and 60 % in the national aptitude test, English at level A2, age 18 to 24; monthly stipend | 70 / 60 / 18--24 | % / % / years | OF-SA-SADA",
"us-oes | United States, wages of May 2025: roustabouts P25 38,850, median 46,960; derrick operators median 58,620; service unit operators median 58,160; rotary drill operators median 67,890, P90 101,860 | 38850--67890 | USD a year | OF-US-W",
"us-ctx | United States, service unit operators: outdoors in all weather daily 100 %; protective equipment daily 97 %; more than 40 hours a week 86 %; hazardous equipment daily 87 %; contaminants daily 77 %; noise daily 76 %; very hot or cold daily 74 %; very high responsibility for the safety of others 70 %; breathing apparatus, harness or other special gear daily 73 % | 100 / 97 / 86 / 87 / 77 / 76 / 74 / 70 / 73 | % of answers | OF-US-ONET",
"us-tasks | United States, same group: safety checks of equipment; listen to engines and rotary chains for faults or unusual well conditions; fit devices that control the pressure on wellheads; run pumps that clear sand from the well; read instruments; close and seal wells no longer in use | 6 | tasks | OF-US-ONET",
"us-roust | United States, roustabouts: tighten and loosen pipes with wrenches and tongs; guide cranes that move loads on deck; walk flow lines to find and repair leaks; supply the drill floor | 4 | tasks | OF-US-ROUST",
"us-emp | United States, service unit operators: 43,800 employees in 2025; employment expected to grow by 1 to 2 % by 2035; 3,800 openings a year | 43800 / 3800 | employees / openings | OF-US-ONET",
"uk-tab | United Kingdom, Energy Services Agreement, lowest base rates from July 2022, yearly example for 189 paid days: grade 1 59,988.60; grade 2 57,006.18; grade 3 55,800.36; grade 4 52,984.26; grade 5 37,176.30; night shift 26.50 a day more | 37176.30--59988.60 | GBP a year | OF-UK-ESA",
"uk-grades | United Kingdom, same agreement: grade 1 process, production, operations and instrument technicians and control room operators; grade 3 crane operators, riggers, scaffolders, welders; grade 4 deck operators and helideck attendants; grade 5 general assistants; the years for each grade are assumed by this book | 5 | grades | OF-UK-ESA",
"uk-trip | United Kingdom, same agreement: many patterns of work exist; no planned stay at sea is longer than 21 days | 21 | days | OF-UK-ESA",
"uk-work | United Kingdom, same agreement: covers construction, commissioning, changes, maintenance, operations and decommissioning at sea | 6 | kinds of work | OF-UK-ESA",
"uk-fte | United Kingdom, 2025: 4.0 million days at sea, equal to about 24,000 full-time workers; shifts of 12 hours on average | 24000 / 12 | workers / hours | OF-UK-HSE",
"uk-inj | United Kingdom, at sea, 2025: 1 death (3 in ten years) and 98 other injuries, 409 injuries for every 100,000 full-time workers; fractures 31 %; slips, trips and falls on the level 31 %, handling loads 22 % | 1 / 3 / 98 / 409 | deaths / deaths / injuries / rate | OF-UK-HSE",
"uk-leak | United Kingdom, at sea, 2025: 67 releases of oil or gas reported; 151 inspections at 123 installations | 67 / 151 / 123 | releases / inspections / installations | OF-UK-HSE",
"uk-ncs | United Kingdom, offshore drilling worker: 10 to 12 hours a day for two weeks, then two weeks of leave; basic safety and emergency training, offshore medical certificate, over 18 | 10--12 / 2 / 2 / 18 | hours / weeks / weeks / years | OF-UK-NCS",
"uk-start | United Kingdom, same page: people can start as drilling labourer or roustabout and learn on the job; also a college course in engineering, or an apprenticeship such as maintenance and operations engineering technician | 3 | ways | OF-UK-NCS",
"uk-next | United Kingdom, same page: from driller to tool pusher or rig manager | 2 | posts | OF-UK-NCS",
"uk-bosiet | International, safety course before the first flight: escape from a helicopter in the water, breathing system, life at sea, self-rescue through smoke; a medical certificate is needed | 4 | parts | OF-UK-OPITO",
]
