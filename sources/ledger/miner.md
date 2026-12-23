# Ledger --- Miner (prefix `miner`), Book 2, written 2026-12-22

Pay: INSEE unit 621G (France); none in the Netherlands (last mine closed in 1974); company agreement of the Asturian fluorspar mines, 2026 (Spain); agreement of the extractive industry ANIET, 2026 (Portugal); wage floor of Vale, November 2025 (Brazil); legal minimum below ground in non-coal mines and starting pay of a mining sirdar, 2026 (India); sectoral minimum of coal mining in two districts of East Kalimantan (Indonesia); Saudi class C; 47-5041 (United States); ASHE 8132 (United Kingdom). Shared rows used: `minw`, `indpay`, `indrt`, `elec`, `ofs`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 47-5041, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/47-5041.00 |
| MI-NL-CBS | Statistics Netherlands (CBS), Tijdlijn steenkoolwinning, De steenkoolwinning | https://www.cbs.nl/nl-nl/longread/diversen/2025/tijdlijn-steenkoolwinning/1-de-steenkoolwinning |
| MI-ES-MPD | Bulletin of the Principality of Asturias no. 125 of 1 July 2026, agreement of Minerales y Productos Derivados | https://www.asturias.es/bopa/2026/07/01/2026-05370.pdf |
| MI-ES-EST | BOE-A-1984-165, Real Decreto 3255/1983, Estatuto del Minero | https://www.boe.es/buscar/act.php?id=BOE-A-1984-165 |
| MI-ES-JUB | BOE-A-1985-806, Real Decreto 2366/1984, retirement age of miners | https://www.boe.es/buscar/doc.php?id=BOE-A-1985-806 |
| MI-ES-TIT | BOE-A-2011-19541, Real Decreto 1592/2011, Técnico en Excavaciones y Sondeos | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19541 |
| MI-ES-CERT | BOE-A-2025-7588, Real Decreto 210/2025, certificate IEX_C_004_4B | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-7588 |
| MI-PT-ANIET | Boletim do Trabalho e Emprego no. 18 of 15 May 2026, agreement ANIET--SETACCOP | https://bte.gep.msess.gov.pt/completos/2026/bte18_2026.pdf |
| MI-PT-SOM | Boletim do Trabalho e Emprego no. 33 of 8 September 2019, company agreement of Somincor | https://bte.dgcp.mtsss.gov.pt/completos/2019/bte33_2019.pdf |
| MI-PT-EXP | gov.pt, licence of the operator of explosives in mines and quarries | https://www.gov.pt/servicos/operador-de-substancias-explosivas-explosivos-ou-polvoras-em-minas-e-pedreiras-emissao-de-cedula |
| MI-FR-SALT | Mineralinfo (French geological survey), extension of the salt concessions of Rosières-aux-Salines and others | https://www.mineralinfo.fr/fr/actualite/actualite/prolongation-des-concessions-de-mines-de-sel-dites-rosieres-aux-salines-saint |
| MI-FR-ECO | French ministry of ecology, Gestion de l'après-mine | https://www.ecologie.gouv.fr/politiques-publiques/gestion-lapres-mine |
| MI-BR-VALE | Vale, Acordo coletivo de trabalho 2025/2026, published by the miners' union | https://irp.cdn-website.com/d31199a1/files/uploaded/ACT+VALE+2025-2026+3.pdf |
| MI-BR-NR | Brazilian ministry of labour, NR-22, safety and health in mining, text of 2026 | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-22-atualizada-2026.pdf |
| MI-BR-IFRN | IFRN, Técnico subsequente em Mineração | https://portal.ifrn.edu.br/cursos/tecnicos/tecnico-subsequente/mineracao/ |
| MI-IN-WCL | Western Coalfields, employment notification 2026/69 of 16 July 2026 | https://docs.westerncoal.in/strapi/uploads/Recruitment_Not_English_58616ee33e.pdf |
| MW-IN-SGC | Minimum wages of the central sphere, India (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| OF-ID-BONT | Governor of East Kalimantan, announcement of the district and sectoral minimum wages 2026, December 2025 | https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209 |
| MI-SA-NBU | Northern Border University, Applied College, academic programmes | https://applied-college-ar.nbu.edu.sa/en/accredited-spoken-academic-programs |
| MI-US-CMM | O*NET OnLine, Continuous Mining Machine Operators 47-5041.00 | https://www.onetonline.org/link/details/47-5041.00 |
| MI-US-BOLT | O*NET OnLine, Roof Bolters, Mining 47-5043.00 | https://www.onetonline.org/link/details/47-5043.00 |
| MI-US-CFR | United States, 30 CFR part 48, edition of July 2025 | https://www.govinfo.gov/content/pkg/CFR-2025-title30-vol1/pdf/CFR-2025-title30-vol1-part48.pdf |
| MI-US-COAL | MSHA, Coal fatalities for 1900 through 2025 | https://www.msha.gov/coal-fatalities |
| MI-UK-REG | United Kingdom, The Mines Regulations 2014 | https://www.legislation.gov.uk/uksi/2014/3248/made |
| MI-UK-BGS | British Geological Survey, scientists 1,100 metres underground at Boulby | https://www.bgs.ac.uk/news/the-scientists-going-1100-metres-underground-in-search-of-answers-to-energy-storage/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| miner:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 621G Mineurs de fond qualifiés et autres ouvriers qualifiés des industries d'extraction, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| miner:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (miner:fr-bts), work taken to start at about 20, age group ages 23--26; no band is published for the younger | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| miner:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (miner:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| miner:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (miner:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| miner:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (miner:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| miner:us-oes | United States, wages of continuous mining machine operators (SOC 47-5041), May 2025: P10 46,770, P25 51,610, median 61,810, P75 77,570, P90 86,210 | 61810 | USD a year | ONET-W | 2026-12-22 |
| miner:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (miner:us-oes) | 46770 | USD a year | ONET-W | 2026-12-22 |
| miner:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (miner:us-oes) | 51610 | USD a year | ONET-W | 2026-12-22 |
| miner:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (miner:us-oes) | 56710 | USD a year | ONET-W | 2026-12-22 |
| miner:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (miner:us-oes) | 61810 | USD a year | ONET-W | 2026-12-22 |
| miner:br-est-2-3 | Estimate, Brazil, 2--3 years: the floor of Vale (miner:br-vale) times half a grade of 3 % (indpay:br-imb-step, a public body): 2,330 x 1.015 | 2364.95 | BRL a month | MI-BR-VALE | 2026-12-22 |
| miner:br-est-5 | Estimate, Brazil, 5 years: the floor of Vale (miner:br-vale) times one grade of 3 % (indpay:br-imb-step, a public body): 2,330 x 1.03 | 2399.90 | BRL a month | MI-BR-VALE | 2026-12-22 |
| miner:br-est-10 | Estimate, Brazil, 10 years: the floor of Vale (miner:br-vale) times two grades of 3 % (indpay:br-imb-step, a public body): 2,330 x 1.0609 | 2471.90 | BRL a month | MI-BR-VALE | 2026-12-22 |
| miner:in-est-2-3 | Estimate, India, 2--3 years: the legal minimum for semi-skilled, below ground (minw:in-mines), 840 x 26 days a month (assumed); the step for the years is assumed | 21840 | INR a month | MW-IN-SGC | 2026-12-22 |
| miner:in-est-5 | Estimate, India, 5 years: the legal minimum for skilled, below ground (minw:in-mines), 979 x 26 days a month (assumed); the step for the years is assumed | 25454 | INR a month | MW-IN-SGC | 2026-12-22 |
| miner:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (miner:id-kukar, miner:id-kutim) times the seniority factor 1.0315 (indpay:id-sen) | 4211000--4404000 | IDR a month | OF-ID-BONT | 2026-12-22 |
| miner:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (miner:id-kukar, miner:id-kutim) times the seniority factor 1.064 (indpay:id-sen) | 4344000--4543000 | IDR a month | OF-ID-BONT | 2026-12-22 |
| miner:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (miner:id-kukar, miner:id-kutim) times the seniority factor 1.1677 (indpay:id-sen) | 4767000--4986000 | IDR a month | OF-ID-BONT | 2026-12-22 |
| miner:uk-est-0 | Estimate, United Kingdom, 0 years: the 30th percentile of mining and quarry workers (miner:uk-ashe), the lowest and highest points published; the years are assumed | 33098.1 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| miner:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 40th percentile of mining and quarry workers (miner:uk-ashe), the lowest and highest points published; the years are assumed | 38257.2 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| miner:uk-est-5 | Estimate, United Kingdom, 5 years: the median of mining and quarry workers (miner:uk-ashe), the lowest and highest points published; the years are assumed | 38443.7 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| miner:uk-est-10 | Estimate, United Kingdom, 10 years: the 60th percentile of mining and quarry workers (miner:uk-ashe), the lowest and highest points published; the years are assumed | 41127.9 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| miner:nl-none | Netherlands: the coal mines were closed one after the other; the last, Oranje-Nassau I in Heerlen, opened in 1899 and closed in 1974 | 1974 | year | MI-NL-CBS | 2026-12-22 |
| miner:es-base | Spain, fluorspar mines Moscona and Emilio, base pay a day 2026: miner's helper 35.8958, driller's helper 40.0089, driller 41.3586 | 35.8958 / 40.0089 / 41.3586 | EUR a day | MI-ES-MPD | 2026-12-22 |
| miner:es-inc | Spain, same agreement, output bonus, lowest average a day 2026: driller 54.0768, driller's helper 37.4685, miner's helper 80 to 90 % of the driller's helper; the 225 days of work a year used in the table are this book's assumption | 54.0768 / 37.4685 / 80--90 | EUR a day / EUR a day / % | MI-ES-MPD | 2026-12-22 |
| miner:es-extra | Spain, same agreement: three extra payments a year, in March, July and December, of 30 days of base pay each | 3 / 30 | payments / days | MI-ES-MPD | 2026-12-22 |
| miner:es-sen | Spain, same agreement, seniority: 6.70 % from 3 years, 13.35 % from 6 to 11 years, up to 66.70 % after 26, on a base of 19.76 a day in 2026 | 6.70 / 13.35 / 66.70 | % | MI-ES-MPD | 2026-12-22 |
| miner:es-water | Spain, same agreement: 7.24 a day for work at a face with heavy water; attendance bonus 2.90 a day | 7.24 / 2.90 | EUR a day | MI-ES-MPD | 2026-12-22 |
| miner:es-barbara | Spain, same agreement: Saint Barbara award of 509.30, paid once, after 20 years of work below ground or 25 on the surface | 509.30 / 20 | EUR / years | MI-ES-MPD | 2026-12-22 |
| miner:es-shift | Spain, same agreement: 7 hours and 10 minutes at the mine, Monday to Friday, with a break of 20 minutes | 7:10 / 20 | hours / minutes | MI-ES-MPD | 2026-12-22 |
| miner:es-hours | Spain, statute of the miner: 35 hours a week below ground, counted from the entry of the first workers into the shaft or gallery; six hours a day in abnormal heat or damp; at most five hours for people who work soaked from the start; two days of rest a week | 35 / 6 / 5 / 2 | hours / hours / hours / days | MI-ES-EST | 2026-12-22 |
| miner:es-retire | Spain: the retirement age of miners is lowered by the years worked times a coefficient, 0.50 for drillers, their helpers and others at the face, 0.40 and less for others | 0.50 / 0.40 | years for each year | MI-ES-JUB | 2026-12-22 |
| miner:es-title | Spain, middle-grade title in excavation and drilling: 2,000 hours; named jobs include miner, driller and shotfirer; its training covers what the shotfirer's card and the card for mining machines ask for | 2000 | hours | MI-ES-TIT | 2026-12-22 |
| miner:es-cert | Spain, professional certificate for excavation below ground and in the open with explosives, about 640 hours | 640 | hours | MI-ES-CERT | 2026-12-22 |
| miner:pt-tab | Portugal, agreement of the extractive industry, monthly pay 2026: group VIII helper 925; group V, among them hammer operator and operator of explosives, 1,010; group IV team leader and foreman 1,180; meal allowance 7.50 a day | 925 / 1010 / 1180 | EUR a month | MI-PT-ANIET | 2026-12-22 |
| miner:pt-scope | Portugal, same agreement: covers the extraction of mineral masses and mineral deposits; 220 employers and 9,000 workers | 220 / 9000 | employers / workers | MI-PT-ANIET | 2026-12-22 |
| miner:pt-somincor | Portugal, company agreement of the Neves-Corvo mine, 2019, for work below ground: a working day of up to 10 hours and 42 minutes in return for more days off; one hour of rest and meal, taken in the mine and counted as work; people bring their own meal; Saint Barbara's day, 4 December, is a day off with pay | 10:42 / 1 | hours / hour | MI-PT-SOM | 2026-12-22 |
| miner:pt-explo | Portugal, licence for explosives in mines and quarries: over 21 years of age, compulsory schooling, an examination; valid for five years | 21 / 5 | years of age / years | MI-PT-EXP | 2026-12-22 |
| miner:fr-salt | France: near Nancy the only French mine that digs rock salt below ground, 200 metres deep in a bed 4.5 metres thick, by rooms and pillars; 200,000 tonnes a year, for the winter roads of the east | 200 / 4.5 / 200000 | metres / metres / tonnes a year | MI-FR-SALT | 2026-12-22 |
| miner:fr-end | France: last iron mine closed in 1995, uranium in 2001, potash in 2003, the last coal face stopped in 2004; what is left is salt, bauxite and oil and gas | 1995 / 2001 / 2003 / 2004 | years | MI-FR-ECO | 2026-12-22 |
| miner:br-vale | Brazil, Vale, agreement signed November 2025: lowest pay 2,225 for trainees and 2,330 for all other posts | 2225 / 2330 | BRL a month | MI-BR-VALE | 2026-12-22 |
| miner:br-train | Brazil, NR-22: before work below ground at least 24 hours of general training and 48 of training for the post; then, for named risky tasks, at least 45 days worked beside a trained colleague on the same shift | 24 / 48 / 45 | hours / hours / days | MI-BR-NR | 2026-12-22 |
| miner:br-two | Brazil, NR-22: teams of at least two below ground to bring down loose rock, support the rock, drill, load explosives and blast; machines may allow one person for some of it | 2 | persons | MI-BR-NR | 2026-12-22 |
| miner:br-blast | Brazil, NR-22: before firing, the person in charge makes sure that nobody is left at the face to be blasted | 1 | rule | MI-BR-NR | 2026-12-22 |
| miner:br-dust | Brazil, NR-22, water is sprayed at the faces to wash the gases and settle the dust during and after a blast; limit for crystalline silica 0.05 mg in a cubic metre of air | 0.05 | mg per cubic metre | MI-BR-NR | 2026-12-22 |
| miner:br-gas | Brazil, NR-22: at more than 1 % of methane work stops and the area is cleared; at 2 % nobody may enter; a lamp for each person is compulsory below ground, with spare lamps near the work | 1 / 2 | % | MI-BR-NR | 2026-12-22 |
| miner:br-ifrn | Brazil, federal institute IFRN, technician in mining after secondary school: 1,674 hours in two years; among the tasks, watching the stability of the rock in mines below ground | 1674 / 2 | hours / years | MI-BR-IFRN | 2026-12-22 |
| miner:in-sirdar | India, Western Coalfields, July 2026: mining sirdar, first basic pay 47,330.25, allowances on top; 220 posts; needs a certificate of competency, a gas testing certificate, a first-aid certificate and three years of work below ground, or a mining diploma with the overman's certificate; age from 18 to 30 | 47330.25 / 220 / 3 | INR a month / posts / years | MI-IN-WCL | 2026-12-22 |
| miner:id-kukar | Indonesia, East Kalimantan, Kutai Kartanegara, sectoral minimum wage 2026 for coal mining | 4082582 | IDR a month | OF-ID-BONT | 2026-12-22 |
| miner:id-kutim | Indonesia, East Kalimantan, East Kutai, sectoral minimum wage 2026 for coal mining | 4269679 | IDR a month | OF-ID-BONT | 2026-12-22 |
| miner:sa-nbu | Saudi Arabia, applied college in Arar, intermediate diploma in mining; graduates are qualified as mining, mine, drilling or blasting technicians; the intermediate diploma takes two years with two summer placements | 2 | years | MI-SA-NBU | 2026-12-22 |
| miner:us-cmm | United States, continuous mining machine operators: contaminants daily 100 %, protective equipment daily 100 %, noise daily 96 %, dangerous machines daily 93 %, bad light daily 73 %, cramped places daily 50 %; for 62 % an error could be extremely serious | 100 / 100 / 96 / 93 / 73 / 50 / 62 | % of answers | MI-US-CMM | 2026-12-22 |
| miner:us-tasks | United States, same group: hang ventilation tubes and curtains, check for methane, check the support of roof and walls before mining, steer the machine that cuts the coal and passes it on to floor or shuttle car | 4 | tasks | MI-US-CMM | 2026-12-22 |
| miner:us-bolt | United States, roof bolters: position bolting machines, drill holes for bolts into the roof at set distances, pull down loose rock that cannot be held; standing all the time 96 %; dangerous machines daily 99 % | 96 / 99 | % of answers | MI-US-BOLT | 2026-12-22 |
| miner:us-boltpay | United States, roof bolters, wages of May 2025: median 78,540; machine operators at the face median 61,810 | 78540 / 61810 | USD a year | MI-US-BOLT | 2026-12-22 |
| miner:us-emp | United States: 14,000 machine operators at the face and 2,200 roof bolters in 2025; expected to 2035: growth of 3 to 4 % for the first, decline for the second | 14000 / 2200 | employees | MI-US-CMM | 2026-12-22 |
| miner:us-school | United States, machine operators at the face: 81 % of those asked say that a new hire needs a high school diploma | 81 | % of answers | MI-US-CMM | 2026-12-22 |
| miner:us-40 | United States, rule for new miners below ground: at least 40 hours of training before any work, about 8 of them at the mine, with the map, the ways out and emergency drills | 40 / 8 | hours | MI-US-CFR | 2026-12-22 |
| miner:us-dead | United States, coal mines, above and below ground: 8 deaths among 62,246 miners in 2025; 3,242 among 680,492 in 1907, the worst year; 260 in 1970 | 8 / 3242 / 260 | deaths | MI-US-COAL | 2026-12-22 |
| miner:uk-ashe | United Kingdom, mining and quarry workers and related operatives (SOC 8132), all employees: 30th percentile 33,098.1; 40th 38,257.2; median 38,443.7; 60th 41,127.9; the other points are not published | 33098.1--41127.9 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| miner:uk-comp | United Kingdom, mines regulations 2014, regulation 11: nobody works in a mine without being competent for the task, or under the instruction and supervision of someone who is | 1 | rule | MI-UK-REG | 2026-12-22 |
| miner:uk-boulby | United Kingdom, Boulby in Yorkshire, the country's deepest mine, rock salt and polyhalite: 1,100 metres down, up to 35 degrees, very dry; the ride down takes about seven minutes; visitors wear shorts, a bright T-shirt and shin pads | 1100 / 35 / 7 | metres / degrees Celsius / minutes | MI-UK-BGS | 2026-12-22 |
