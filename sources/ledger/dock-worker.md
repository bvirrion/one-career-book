# Ledger --- Dock worker (prefix `dockw`), Book 2, written 2026-12-22

Pay: legal minimum, then INSEE unit 652B (France); agreement of the firms that supply workers to bulk terminals in the port of Rotterdam, January 2026 (Netherlands); agreement of ship agents and stevedores of Las Palmas, 2026 (Spain); company agreement of the port operator OPERFOZ, 2026 (Portugal); regional minimum of Paraná, group III (Brazil); scale of the New Mangalore Port Authority (India); sector minimum of the city of Samarinda for sea transport (Indonesia); Saudi class B; master contract of the ports on the Atlantic and the Gulf, October 2026 (United States); National Careers Service (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS652B | INSEE, PCS 2003, unit 652b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/652b |
| RT-IN-NMP | New Mangalore Port Authority, pay structure (as read for `roadt`) | sources/ledger/study-road-transport.md |
| RT-ID-KAL | Governor of East Kalimantan, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| IP-BR-PR2 | Paraná, regional minimum 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| DW-UK-NCS | National Careers Service, Port operative | https://nationalcareers.service.gov.uk/job-profiles/port-operative |
| DW-UK-HSE | Health and Safety Executive, Ports | https://www.hse.gov.uk/ports/index.htm |
| DW-FR-CQP | France compétences, RNCP42037, professional qualification certificate Ouvrier docker | https://www.francecompetences.fr/recherche/rncp/42037/ |
| DW-NL-CAO | FNV, cao Verhurende bedrijven bulksector Rotterdams havengebied 2025--2027 | https://www.fnv.nl/getmedia/5b2ce4c7-bfaa-4c90-9aff-037a8ee5e9c1/1446-verhurende-bedrijven-bulksector-cao-2025-2027-v10022026.pdf?ext=.pdf |
| DW-ES-LPA | Agreement of ship agents and stevedores of the ports of La Luz and Las Palmas | https://ccoo.app/wp-content/uploads/ccoo-covenants/convenio-colectivo-consignatarias-de-buques-estibadoras-y-puertos-de-la-luz-y-las-palmas-de-las-palmas-de-las-palmas.pdf |
| DW-ES-RDL | Real Decreto-ley 8/2017 on dock workers, BOE-A-2017-5270 | https://www.boe.es/buscar/act.php?id=BOE-A-2017-5270 |
| DW-PT-OPF | Boletim do Trabalho e Emprego no. 27 of 22 July 2026, company agreement of OPERFOZ | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte27_2026.pdf |
| DW-BR-NR29 | Ministry of Labour, NR-29, safety and health in port work | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-29.pdf |
| DW-US-ILA | USMX and ILA, Master Contract 2024--2030 | https://usmx.com/wp-content/uploads/2026/08/2024-2030_USMX-ILA_Master_Contract.pdf |
| DW-US-1918 | 29 CFR 1918.85, containerized cargo operations, Cornell Legal Information Institute | https://www.law.cornell.edu/cfr/text/29/1918.85 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| dockw:fr-pcs | France, INSEE's list of trades for unit 652B (dockers) names: Docker; Cariste docker | 652B | unit | INSEE-PCS652B | 2026-12-23 |
| dockw:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 652B dockers, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 40 000 à 49 999 euros; 27-30 50 000 euros et plus; 31-34 50 000 euros et plus; all ages 50 000 euros et plus | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| dockw:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (dockw:fr-bts), work taken to start at about 20, age group ages 23--26; no band is published for the younger | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| dockw:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (dockw:fr-bts), work taken to start at about 20, age group ages 23--26 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| dockw:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (dockw:fr-bts), work taken to start at about 20, age group ages 23--26 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| dockw:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (dockw:fr-bts), work taken to start at about 20, age group ages 27--30 | 50000--50000 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| dockw:br-est-5 | Estimate, Brazil, 5 years: the regional minimum (indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.03 | 2317.54 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| dockw:br-est-10 | Estimate, Brazil, 10 years: the regional minimum (indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.0609 | 2387.07 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| dockw:in-est-2-3 | Estimate, lascar and labourer of the New Mangalore port, 2--3 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 22,300 x 1.03^2.5 | 24010 | INR a month | RT-IN-NMP | 2026-12-22 |
| dockw:in-est-5 | Estimate, lascar and labourer of the New Mangalore port, 5 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 22,300 x 1.03^5 | 25850 | INR a month | RT-IN-NMP | 2026-12-22 |
| dockw:in-est-10 | Estimate, lascar and labourer of the New Mangalore port, 10 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 22,300 x 1.03^10 | 29970 | INR a month | RT-IN-NMP | 2026-12-22 |
| dockw:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-sam, roadt:id-sam) times the seniority factor 1.0315 (indpay:id-sen) | 4171000--4171000 | IDR a month | RT-ID-KAL | 2026-12-22 |
| dockw:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-sam, roadt:id-sam) times the seniority factor 1.064 (indpay:id-sen) | 4302000--4302000 | IDR a month | RT-ID-KAL | 2026-12-22 |
| dockw:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-sam, roadt:id-sam) times the seniority factor 1.1677 (indpay:id-sen) | 4722000--4722000 | IDR a month | RT-ID-KAL | 2026-12-22 |
| dockw:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 31,000 is the figure of the careers service for experienced workers (dockw:uk-ncs) | 24780 | GBP a year | DW-UK-NCS | 2026-12-22 |
| dockw:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (31,000 - 24,780), rounded; 31,000 is the figure of the careers service for experienced workers (dockw:uk-ncs) | 26340 | GBP a year | DW-UK-NCS | 2026-12-22 |
| dockw:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (31,000 - 24,780), rounded; 31,000 is the figure of the careers service for experienced workers (dockw:uk-ncs) | 27890 | GBP a year | DW-UK-NCS | 2026-12-22 |
| dockw:fr-n | France, INSEE Base Tous salariés 2023, PCS-ESE 652B dockers, full-time jobs held all year: 392 in the sample of one in twelve, which stands for 4,704 | 392 / 4704 | jobs | INSEE-BTS2023 | 2026-12-22 |
| dockw:fr-cqp | France, professional qualification certificate of the docker: moves, carries, loads and unloads goods, bulk, containers and vehicles, by hand and in a team under a leader; on quays, terminals, in sheds and on board | 4 | places | DW-FR-CQP | 2026-12-22 |
| dockw:fr-cqpt | France, same certificate: enters the zones of the port with a badge; checks protective equipment; chooses and checks slings and lashing gear; secures the load; raises the alarm; reports by word of mouth | 6 | tasks | DW-FR-CQP | 2026-12-22 |
| dockw:nl-tab | Netherlands, workers hired out to bulk terminals in Rotterdam, a month from 1 January 2026, steps 1, 2, 3: group 2 3,197.66; 3,537.04; 3,639.26; group 3 3,708.72; 3,806.49; 3,973.76; group 4 4,039.70; 4,150.31; 4,233.91 | 3197.66--4233.91 | EUR a month | DW-NL-CAO | 2026-12-22 |
| dockw:nl-grp | Netherlands, same agreement: group 2 trimmers, bosuns, drivers of small loaders; group 3 loaders of barges, wagons and lorries, drivers of machines up to 35--37 tonnes; group 4 larger loaders from 51--52 tonnes; 80 shifts on such a machine within 12 months lead to the higher group | 80 | shifts | DW-NL-CAO | 2026-12-22 |
| dockw:es-lpa | Spain, Las Palmas, table of 2026, a year: machine handler of category A 25,239.03; category B 21,685.52, 22,423.69 and 24,086.78 by level; labourer 21,314.33 to 24,516.50 | 21314.33--25239.03 | EUR a year | DW-ES-LPA | 2026-12-22 |
| dockw:es-lpaw | Spain, same agreement: handlers of category A drive cranes, loading shovels and forklifts, those of category B help them with simpler tasks; category A comes automatically after three years; levels every six years | 3 / 6 | years | DW-ES-LPA | 2026-12-22 |
| dockw:es-rdl | Spain, dock workers' law of 2017: firms hire dock workers freely; the work is reserved for holders of the professional certificate for port operations, with exceptions for those who were already in the trade; port employment centres may train workers and lend them to firms | 1 | certificate | DW-ES-RDL | 2026-12-22 |
| dockw:pt-tab | Portugal, OPERFOZ, port of Figueira da Foz, a month from July 2026, base pay and shift supplement: level IX 1,259.96; VIII 1,468.80; VII 1,737.22; VI 1,870.85; V 2,138.12; IV 2,290.84; III 2,545.37; co-ordinator 2,672.65; head of operations 2,799.91 | 1259.96--2799.91 | EUR a month | DW-PT-OPF | 2026-12-22 |
| dockw:pt-up | Portugal, same agreement: from level IX to VIII within two years; from VIII up to III by merit, judged once a year | 2 | years | DW-PT-OPF | 2026-12-22 |
| dockw:uk-buoy | United Kingdom, port operative, marine operations: places marker buoys in the harbour; helps to guide vessels to the quayside | 2 | tasks | DW-UK-NCS | 2026-12-22 |
| dockw:pt-shift | Portugal, same agreement: as a rule nobody works more than two shifts in a row | 2 | shifts | DW-PT-OPF | 2026-12-22 |
| dockw:br-hold | Brazil, NR-29: cargo is stowed so that it cannot tip or slide onto people in the hold; pipes and coils are lashed at once; loose material never travels on top of a slung load; ways to the ladders stay free | 4 | rules | DW-BR-NR29 | 2026-12-22 |
| dockw:br-lad | Brazil, NR-29: a ladder into the hold is at most 7 metres long, fixed to the ship and one metre above the edge; two decks of the same hold are never worked at the same time on the same side; cargo keeps one metre from a hatch that will be opened later | 7 / 1 | metres | DW-BR-NR29 | 2026-12-22 |
| dockw:br-dg | Brazil, NR-29: dangerous goods in ports, such as explosives, compressed gases and flammable liquids, are kept apart from one another and handled under rules of their own | 3 | groups | DW-BR-NR29 | 2026-12-22 |
| dockw:us-ilam | United States, master contract: work from 8 to 12 and from 13 to 17 o'clock; meals at 6, 12, 18 and 24 o'clock, but the work goes on through the meal hour when a ship arrives or sails | 4 | meal hours | DW-US-ILA | 2026-12-22 |
| dockw:br-sig | Brazil, NR-29: a trained signaller guides every load in the air, stands where the whole area can be seen, wears a vest of another colour and, at night, light gloves and reflecting material | 1 | signaller | DW-BR-NR29 | 2026-12-22 |
| dockw:br-gas | Brazil, NR-29: precautions against noise and toxic gases in holds; exhaust of machines drawn off; life jackets; closed cabs against dust | 4 | precautions | DW-BR-NR29 | 2026-12-22 |
| dockw:uk-ncs | United Kingdom, port operative: 40 to 45 hours a week, with shifts; 24,000 for starters, 31,000 for experienced workers | 40--45 / 31000 | hours a week / GBP a year | DW-UK-NCS | 2026-12-22 |
| dockw:uk-route | United Kingdom, same page: apprenticeship of one to two years with some GCSEs; or a direct application with experience of warehouses, mobile cranes, plant or forklifts; the port gives safety training at the start | 1--2 | years | DW-UK-NCS | 2026-12-22 |
| dockw:uk-tasks | United Kingdom, same page: loads and unloads containers with cranes of ship or quay; moves cargo with shovels or forklifts; runs conveyors and pumps for grain, gravel and fuel; helps passengers and directs vehicles on ferries; guides ships to the quay | 5 | tasks | DW-UK-NCS | 2026-12-22 |
| dockw:uk-next | United Kingdom, same page: foreperson, supervisor, superintendent, port operations manager; or engineering, looking after the machines | 5 | moves | DW-UK-NCS | 2026-12-22 |
| dockw:uk-hse | United Kingdom, safety authority, main topics in ports: vehicles, lifting, freight containers, work at height | 4 | topics | DW-UK-HSE | 2026-12-22 |
| dockw:us-ila | United States, master contract, basic wage an hour from 1 October 2026 by years of service: none 30; one 36; two 42; three 48; four or more 54 | 30--54 | USD an hour | DW-US-ILA | 2026-12-22 |
| dockw:us-ilah | United States, same contract: a working day of eight hours, Monday to Friday; work on nights, weekends and holidays when required; one and a half times the basic wage after eight hours and at weekends | 8 / 1.5 | hours / times | DW-US-ILA | 2026-12-22 |
| dockw:us-top | United States, federal rule: containers are lifted with devices that cannot let go by accident; whoever has to work on top of a container is protected against falls | 2 | rules | DW-US-1918 | 2026-12-22 |
