import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="dock-worker"; prefix="dockw"; title="Dock worker"
intro="""Pay: legal minimum, then INSEE unit 652B (France); agreement of the firms that supply workers to bulk terminals in the port of Rotterdam, January 2026 (Netherlands); agreement of ship agents and stevedores of Las Palmas, 2026 (Spain); company agreement of the port operator OPERFOZ, 2026 (Portugal); regional minimum of Paraná, group III (Brazil); scale of the New Mangalore Port Authority (India); sector minimum of the city of Samarinda for sea transport (Indonesia); Saudi class B; master contract of the ports on the Atlantic and the Gulf, October 2026 (United States); National Careers Service (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('652B','dockers','Docker; Cariste docker')  # 2026-12-23: survey band (notes, Stint 11)
i="dockw:nl-tab dockw:nl-grp"
nl=[(3197.66,3197.66,"month",12,2026,"A",i,"Agreement of the firms that hire out workers to bulk terminals in the port of Rotterdam, January 2026, shift supplements apart; the groups for the years are assumed.","group 2, step 1"),
(3537.04,3639.26,"month",12,2026,"A",i,"","group 2, steps 2 and 3"),(3806.49,3806.49,"month",12,2026,"A",i,"","group 3, step 2"),(4233.91,4233.91,"month",12,2026,"A",i,"","group 4, step 3")]
i="dockw:es-lpa"
es=[(21685.52,21685.52,"year","",2026,"A",i,"Agreement of ship agents and stevedoring firms of Las Palmas, 2026, machine handlers: category B in the first three years, then category A; the level for each year is assumed; seniority and overtime come on top.","handler B, level 1"),
(21685.52,21685.52,"year","",2026,"A",i,"","handler B, level 1"),(25239.03,25239.03,"year","",2026,"A",i,"","handler, category A"),(25239.03,25239.03,"year","",2026,"A",i,"","handler, category A")]
i="dockw:pt-tab elec:pt-14"
pt=[(v,v,"month",14,2026,"A",i,"Company agreement of OPERFOZ, port of Figueira da Foz, July 2026, base pay with the shift supplement; the levels after the second year are assumed; 14 payments." if k==0 else "",l) for k,(v,l) in enumerate(((1259.96,"level IX"),(1468.80,"level VIII"),(1737.22,"level VII"),(2290.84,"level IV")))]
br=br_prs(prefix,R,2250.04,"indpay:br-pr-3","Regional minimum of Paraná, the state of the port of Paranaguá, for group III, production and industrial services, 2026; casual dockers are paid by the shift or the tonne and are not in the table; 13 payments.")
globals()["in"]=grow3(prefix,R,"in",22300,"roadt:in-nmp","lascar and labourer of the New Mangalore port","INR a month","RT-IN-NMP",note="First step of the scale for lascars and labourers of the port authority of New Mangalore, before allowances.")
id=id_veh(prefix,R,4043640,"roadt:id-sam","Sector minimum of 2026 of the river port of Samarinda, East Kalimantan, for sea transport, at entry.","RT-ID-KAL")
sa=sa_w("b","a craftsman; the class is assumed")
i="dockw:us-ila"
us=[(30,30,"hour",2080,2026,"A",i,"Master contract of the container ports on the Atlantic and the Gulf of Mexico, basic wage from October 2026 by years of service, 40 hours a week all year assumed; nights and weekends pay more, and a year with fewer calls pays less.","new employee"),
(42,48,"hour",2080,2026,"A",i,"","two to three years of service"),(54,54,"hour",2080,2026,"A",i,"","four years or more"),(54,54,"hour",2080,2026,"A",i,"","four years or more")]
uk=uk_ncs(prefix,R,43,31000,"DW-UK-NCS",("dockw:uk-ncs","dockw:uk-ncs"))
S=SS("RT-IN-NMP","RT-ID-KAL","IP-BR-PR2","INSEE-BTS2023")+[
("DW-UK-NCS","National Careers Service, Port operative","https://nationalcareers.service.gov.uk/job-profiles/port-operative"),
("DW-UK-HSE","Health and Safety Executive, Ports","https://www.hse.gov.uk/ports/index.htm"),
("DW-FR-CQP","France compétences, RNCP42037, professional qualification certificate Ouvrier docker","https://www.francecompetences.fr/recherche/rncp/42037/"),
("DW-NL-CAO","FNV, cao Verhurende bedrijven bulksector Rotterdams havengebied 2025--2027","https://www.fnv.nl/getmedia/5b2ce4c7-bfaa-4c90-9aff-037a8ee5e9c1/1446-verhurende-bedrijven-bulksector-cao-2025-2027-v10022026.pdf?ext=.pdf"),
("DW-ES-LPA","Agreement of ship agents and stevedores of the ports of La Luz and Las Palmas","https://ccoo.app/wp-content/uploads/ccoo-covenants/convenio-colectivo-consignatarias-de-buques-estibadoras-y-puertos-de-la-luz-y-las-palmas-de-las-palmas-de-las-palmas.pdf"),
("DW-ES-RDL","Real Decreto-ley 8/2017 on dock workers, BOE-A-2017-5270","https://www.boe.es/buscar/act.php?id=BOE-A-2017-5270"),
("DW-PT-OPF","Boletim do Trabalho e Emprego no. 27 of 22 July 2026, company agreement of OPERFOZ","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte27_2026.pdf"),
("DW-BR-NR29","Ministry of Labour, NR-29, safety and health in port work","https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-29.pdf"),
("DW-US-ILA","USMX and ILA, Master Contract 2024--2030","https://usmx.com/wp-content/uploads/2026/08/2024-2030_USMX-ILA_Master_Contract.pdf"),
("DW-US-1918","29 CFR 1918.85, containerized cargo operations, Cornell Legal Information Institute","https://www.law.cornell.edu/cfr/text/29/1918.85"),
]
R+=[
"fr-n | France, INSEE Base Tous salariés 2023, PCS-ESE 652B dockers, full-time jobs held all year: 392 in the sample of one in twelve, which stands for 4,704 | 392 / 4704 | jobs | INSEE-BTS2023",
"fr-cqp | France, professional qualification certificate of the docker: moves, carries, loads and unloads goods, bulk, containers and vehicles, by hand and in a team under a leader; on quays, terminals, in sheds and on board | 4 | places | DW-FR-CQP",
"fr-cqpt | France, same certificate: enters the zones of the port with a badge; checks protective equipment; chooses and checks slings and lashing gear; secures the load; raises the alarm; reports by word of mouth | 6 | tasks | DW-FR-CQP",
"nl-tab | Netherlands, workers hired out to bulk terminals in Rotterdam, a month from 1 January 2026, steps 1, 2, 3: group 2 3,197.66; 3,537.04; 3,639.26; group 3 3,708.72; 3,806.49; 3,973.76; group 4 4,039.70; 4,150.31; 4,233.91 | 3197.66--4233.91 | EUR a month | DW-NL-CAO",
"nl-grp | Netherlands, same agreement: group 2 trimmers, bosuns, drivers of small loaders; group 3 loaders of barges, wagons and lorries, drivers of machines up to 35--37 tonnes; group 4 larger loaders from 51--52 tonnes; 80 shifts on such a machine within 12 months lead to the higher group | 80 | shifts | DW-NL-CAO",
"es-lpa | Spain, Las Palmas, table of 2026, a year: machine handler of category A 25,239.03; category B 21,685.52, 22,423.69 and 24,086.78 by level; labourer 21,314.33 to 24,516.50 | 21314.33--25239.03 | EUR a year | DW-ES-LPA",
"es-lpaw | Spain, same agreement: handlers of category A drive cranes, loading shovels and forklifts, those of category B help them with simpler tasks; category A comes automatically after three years; levels every six years | 3 / 6 | years | DW-ES-LPA",
"es-rdl | Spain, dock workers' law of 2017: firms hire dock workers freely; the work is reserved for holders of the professional certificate for port operations, with exceptions for those who were already in the trade; port employment centres may train workers and lend them to firms | 1 | certificate | DW-ES-RDL",
"pt-tab | Portugal, OPERFOZ, port of Figueira da Foz, a month from July 2026, base pay and shift supplement: level IX 1,259.96; VIII 1,468.80; VII 1,737.22; VI 1,870.85; V 2,138.12; IV 2,290.84; III 2,545.37; co-ordinator 2,672.65; head of operations 2,799.91 | 1259.96--2799.91 | EUR a month | DW-PT-OPF",
"pt-up | Portugal, same agreement: from level IX to VIII within two years; from VIII up to III by merit, judged once a year | 2 | years | DW-PT-OPF",
"uk-buoy | United Kingdom, port operative, marine operations: places marker buoys in the harbour; helps to guide vessels to the quayside | 2 | tasks | DW-UK-NCS",
"pt-shift | Portugal, same agreement: as a rule nobody works more than two shifts in a row | 2 | shifts | DW-PT-OPF",
"br-hold | Brazil, NR-29: cargo is stowed so that it cannot tip or slide onto people in the hold; pipes and coils are lashed at once; loose material never travels on top of a slung load; ways to the ladders stay free | 4 | rules | DW-BR-NR29",
"br-lad | Brazil, NR-29: a ladder into the hold is at most 7 metres long, fixed to the ship and one metre above the edge; two decks of the same hold are never worked at the same time on the same side; cargo keeps one metre from a hatch that will be opened later | 7 / 1 | metres | DW-BR-NR29",
"br-dg | Brazil, NR-29: dangerous goods in ports, such as explosives, compressed gases and flammable liquids, are kept apart from one another and handled under rules of their own | 3 | groups | DW-BR-NR29",
"us-ilam | United States, master contract: work from 8 to 12 and from 13 to 17 o'clock; meals at 6, 12, 18 and 24 o'clock, but the work goes on through the meal hour when a ship arrives or sails | 4 | meal hours | DW-US-ILA",
"br-sig | Brazil, NR-29: a trained signaller guides every load in the air, stands where the whole area can be seen, wears a vest of another colour and, at night, light gloves and reflecting material | 1 | signaller | DW-BR-NR29",
"br-gas | Brazil, NR-29: precautions against noise and toxic gases in holds; exhaust of machines drawn off; life jackets; closed cabs against dust | 4 | precautions | DW-BR-NR29",
"uk-ncs | United Kingdom, port operative: 40 to 45 hours a week, with shifts; 24,000 for starters, 31,000 for experienced workers | 40--45 / 31000 | hours a week / GBP a year | DW-UK-NCS",
"uk-route | United Kingdom, same page: apprenticeship of one to two years with some GCSEs; or a direct application with experience of warehouses, mobile cranes, plant or forklifts; the port gives safety training at the start | 1--2 | years | DW-UK-NCS",
"uk-tasks | United Kingdom, same page: loads and unloads containers with cranes of ship or quay; moves cargo with shovels or forklifts; runs conveyors and pumps for grain, gravel and fuel; helps passengers and directs vehicles on ferries; guides ships to the quay | 5 | tasks | DW-UK-NCS",
"uk-next | United Kingdom, same page: foreperson, supervisor, superintendent, port operations manager; or engineering, looking after the machines | 5 | moves | DW-UK-NCS",
"uk-hse | United Kingdom, safety authority, main topics in ports: vehicles, lifting, freight containers, work at height | 4 | topics | DW-UK-HSE",
"us-ila | United States, master contract, basic wage an hour from 1 October 2026 by years of service: none 30; one 36; two 42; three 48; four or more 54 | 30--54 | USD an hour | DW-US-ILA",
"us-ilah | United States, same contract: a working day of eight hours, Monday to Friday; work on nights, weekends and holidays when required; one and a half times the basic wage after eight hours and at weekends | 8 / 1.5 | hours / times | DW-US-ILA",
"us-top | United States, federal rule: containers are lifted with devices that cannot let go by accident; whoever has to work on top of a container is protected against falls | 2 | rules | DW-US-1918",
]
