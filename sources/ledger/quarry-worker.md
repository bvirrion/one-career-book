# Ledger --- Quarry worker (prefix `quarry`), Book 2, written 2026-12-22

Pay: INSEE unit 626B (France); company agreement of Sibelco Nederland, sand and limestone pits, May 2026 (Netherlands); agreement of the extractive, glass and ceramic industries, 2026 (Spain); agreement of natural stone and industrial minerals ASSIMAGRA, table of 2023, with the minimum wage of 2026 (Portugal); convention of the quarries of Santa Catarina, May 2026 (Brazil); legal minimum above ground in non-coal mines (India); sectoral minimum of stone, sand and clay in Lebak, Banten (Indonesia); Saudi class B; 47-5051 (United States); minimum wage and the upper figure of the National Careers Service (United Kingdom). Shared rows used: `minw`, `indpay`, `indrt`, `elec`, `miner`, `glasop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 47-5051, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/47-5051.00 |
| QU-FR-CAP | France compétences, RNCP40486, CAP Conducteur d'engins de travaux publics et carrières | https://www.francecompetences.fr/recherche/rncp/40486/ |
| QU-NL-SIB | FNV, Sibelco Nederland, cao 1 May 2026 to 30 April 2028 | https://www.fnv.nl/getmedia/3e031605-4616-466d-9122-f15397dfe81b/415-sibelco-nederland-cao-01-05-2026-tm-30-04-2028-v08072026.pdf?ext=.pdf |
| QU-NL-GEO | Geologie van Nederland (Naturalis), Zand | https://www.geologievannederland.nl/ondergrond/afzettingen-en-delfstoffen/zand |
| QU-NL-KALK | Geologie van Nederland (Naturalis), Kalksteen | https://www.geologievannederland.nl/ondergrond/afzettingen-en-delfstoffen/kalksteen |
| QU-ES-BOE | BOE-A-2026-9578, XXIII Convenio colectivo estatal, industrias extractivas, del vidrio y cerámicas | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-9578 |
| QU-PT-ASS | Boletim do Trabalho e Emprego no. 34 of 15 September 2023, agreement ASSIMAGRA--FEVICCOM | https://bte.gep.msess.gov.pt/completos/2023/bte34_2023.pdf |
| QU-BR-CCT | Sindipedras SC, Convenção coletiva de trabalho 2026/2027 | https://www.sindipedras-sc.org.br/_convencao/2026_06_08_143255.pdf |
| QU-BR-CET | CETEM, chapter on the Brazilian sector of ornamental rocks | https://mineralis.cetem.gov.br/bitstream/cetem/1739/1/CCL00180014Cap10LivroRochas.pdf |
| MI-BR-NR | Brazilian ministry of labour, NR-22 (as read for `miner`) | sources/ledger/miner.md |
| MW-IN-SGC | Minimum wages of the central sphere, India (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| QU-IN-DGT | DGT, India, Stone Mining Machine Operator, curriculum | https://dgt.gov.in/sites/default/files/2025-01/Stone%20Mining%20Machine%20Operator_CTS2.0_NSQF-3.5.pdf |
| QU-ID-BANT | Governor of Banten, decree on the sectoral minimum wages of the districts 2026 | https://ppid.bantenprov.go.id/informasi-publik/download/kepgub-banten-upah-minimum-sektoral-kabupaten-dan-kota-tahun-2026-202512241555.pdf |
| QU-US-SPLIT | O*NET OnLine, Rock Splitters, Quarry 47-5051.00 | https://www.onetonline.org/link/details/47-5051.00 |
| QU-US-LOAD | O*NET OnLine, Excavating and Loading Machine and Dragline Operators, Surface Mining 47-5022.00 | https://www.onetonline.org/link/details/47-5022.00 |
| QU-US-BLAST | O*NET OnLine, Explosives Workers, Ordnance Handling Experts, and Blasters 47-5032.00 | https://www.onetonline.org/link/details/47-5032.00 |
| QU-US-P46 | MSHA, Parts 46 and 48 reference guide | https://www.msha.gov/sites/default/files/Training_Education/OT%2056%20-%20Parts%2046%20&%2048%20Reference%20Guide.pdf |
| QU-US-TRAIN | MSHA, Training and education | https://www.msha.gov/training-education |
| QU-US-DEAD | MSHA, Metal and nonmetal fatalities | https://www.msha.gov/metalnonmetal-fatalities |
| QU-UK-NCS | National Careers Service, Quarry worker | https://nationalcareers.service.gov.uk/job-profiles/quarry-worker |
| QU-UK-STD | Skills England, ST0144, Mineral processing mobile and static plant operator | https://skillsengland.education.gov.uk/apprenticeships/st0144-v1-0 |
| QU-UK-REG | United Kingdom, The Quarries Regulations 1999 | https://www.legislation.gov.uk/uksi/1999/2024/made |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| quarry:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 626B Autres opérateurs et ouvriers qualifiés : métallurgie, production verrière, matériaux de construction, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| quarry:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (quarry:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| quarry:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (quarry:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| quarry:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (quarry:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| quarry:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (quarry:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| quarry:us-oes | United States, wages of rock splitters, quarry (SOC 47-5051), May 2025: P10 37,340, P25 42,670, median 48,740, P75 60,030, P90 67,710 | 48740 | USD a year | ONET-W | 2026-12-22 |
| quarry:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (quarry:us-oes) | 37340 | USD a year | ONET-W | 2026-12-22 |
| quarry:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (quarry:us-oes) | 42670 | USD a year | ONET-W | 2026-12-22 |
| quarry:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (quarry:us-oes) | 45700 | USD a year | ONET-W | 2026-12-22 |
| quarry:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (quarry:us-oes) | 48740 | USD a year | ONET-W | 2026-12-22 |
| quarry:br-est-2-3 | Estimate, Brazil, 2--3 years: the floor of the convention (quarry:br-cct) times half a grade of 3 % (indpay:br-imb-step, a public body): 2,250 x 1.015 | 2283.75 | BRL a month | QU-BR-CCT | 2026-12-22 |
| quarry:br-est-5 | Estimate, Brazil, 5 years: the floor of the convention (quarry:br-cct) times one grade of 3 % (indpay:br-imb-step, a public body): 2,250 x 1.03 | 2317.50 | BRL a month | QU-BR-CCT | 2026-12-22 |
| quarry:br-est-10 | Estimate, Brazil, 10 years: the floor of the convention (quarry:br-cct) times two grades of 3 % (indpay:br-imb-step, a public body): 2,250 x 1.0609 | 2387.03 | BRL a month | QU-BR-CCT | 2026-12-22 |
| quarry:in-est-2-3 | Estimate, India, 2--3 years: the legal minimum for semi-skilled work above ground (minw:in-mines), 704 x 26 days a month (assumed); the step for the years is assumed | 18304 | INR a month | MW-IN-SGC | 2026-12-22 |
| quarry:in-est-5 | Estimate, India, 5 years: the legal minimum for skilled work above ground (minw:in-mines), 840 x 26 days a month (assumed); the step for the years is assumed | 21840 | INR a month | MW-IN-SGC | 2026-12-22 |
| quarry:in-est-10 | Estimate, India, 10 years: the legal minimum for highly skilled work above ground (minw:in-mines), 979 x 26 days a month (assumed); the step for the years is assumed | 25454 | INR a month | MW-IN-SGC | 2026-12-22 |
| quarry:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (quarry:id-lebak, quarry:id-lebak) times the seniority factor 1.0315 (indpay:id-sen) | 3597000--3597000 | IDR a month | QU-ID-BANT | 2026-12-22 |
| quarry:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (quarry:id-lebak, quarry:id-lebak) times the seniority factor 1.064 (indpay:id-sen) | 3711000--3711000 | IDR a month | QU-ID-BANT | 2026-12-22 |
| quarry:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (quarry:id-lebak, quarry:id-lebak) times the seniority factor 1.1677 (indpay:id-sen) | 4073000--4073000 | IDR a month | QU-ID-BANT | 2026-12-22 |
| quarry:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 35,000 is the figure of the careers service for experienced workers (quarry:uk-pay) | 24780 | GBP a year | QU-UK-NCS | 2026-12-22 |
| quarry:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (35,000 - 24,780), rounded; 35,000 is the figure of the careers service for experienced workers (quarry:uk-pay) | 27340 | GBP a year | QU-UK-NCS | 2026-12-22 |
| quarry:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (35,000 - 24,780), rounded; 35,000 is the figure of the careers service for experienced workers (quarry:uk-pay) | 29890 | GBP a year | QU-UK-NCS | 2026-12-22 |
| quarry:fr-cap | France, CAP for drivers of machines in public works and quarries: diggers, loaders, bulldozers, rollers and transport machines; extraction, transport and grading of materials | 5 | kinds of machine | QU-FR-CAP | 2026-12-22 |
| quarry:nl-tab | Netherlands, Sibelco, monthly pay from May 2026: group C (loader driver at Heerlen, production and loading worker at Winterswijk) starting step 2,626, after 2 years 2,904, 3 years 2,971, 5 years 3,104, 6 years 3,164; group D (field operator) last step 3,325; group H (shift foreman) up to 4,709 | 2626--4709 | EUR a month | QU-NL-SIB | 2026-12-22 |
| quarry:nl-extra | Netherlands, same agreement: 40 hours a week, holiday pay 8 %, end-of-year payment 8.33 % | 40 / 8 / 8.33 | hours / % / % | QU-NL-SIB | 2026-12-22 |
| quarry:nl-sand | Netherlands: sand with more than 99.6 % quartz is called silver sand and is dug near Heerlen in South Limburg | 99.6 | % quartz | QU-NL-GEO | 2026-12-22 |
| quarry:nl-lime | Netherlands: limestone quarries near Maastricht and at Winterswijk; footprints of reptiles were found in the stone at Winterswijk | 2 | places | QU-NL-KALK | 2026-12-22 |
| quarry:es-place | Spain, agreement of the extractive, glass and ceramic industries, posts in extraction: loader and unloader, miller and crusher in group 2; second-class driller in group 3; first-class driller and keeper of the explosives store in group 4; head of the quarry in group 6; 1,747 hours in 2026 | 2 / 3 / 4 / 6 | groups | QU-ES-BOE | 2026-12-22 |
| quarry:pt-tab | Portugal, agreement of natural stone and industrial minerals, monthly table of 2023: group VII 800 (extraction operator III), VI 850 (II), V 950 (I), IV 1,000 (principal), III 1,100 (head of a pit) | 800--1100 | EUR a month | QU-PT-ASS | 2026-12-22 |
| quarry:pt-task | Portugal, same agreement, extraction operator: prepares the face by the plan, cuts channels, drills, saws the rock with a diamond wire or a blade, brings the cut wall down with wedges, cushions or machines | 5 | tasks | QU-PT-ASS | 2026-12-22 |
| quarry:br-cct | Brazil, Santa Catarina, convention of the workers who extract coal, stone and sand: wage floor 2,250 from 1 May 2026; all pay raised by 5 % | 2250 / 5 | BRL a month / % | QU-BR-CCT | 2026-12-22 |
| quarry:br-night | Brazil, same convention: night work, from 22.00 to 5.00, is paid 30 % more | 30 | % | QU-BR-CCT | 2026-12-22 |
| quarry:br-diamond | Brazil, ornamental rock: more and more diamond wire in the quarries and saw mills; much of the output is sold abroad as slabs to the United States and as blocks to China | 2 | markets | QU-BR-CET | 2026-12-22 |
| quarry:br-train | Brazil, NR-22, quarries of stone, sand and clay: 12 hours of general training and 40 for the post before the start, then at least 20 days worked beside a trained colleague | 12 / 40 / 20 | hours / hours / days | MI-BR-NR | 2026-12-22 |
| quarry:br-wet | Brazil, NR-22: unpaved roads for vehicles are kept damp or treated in other ways against dust; limit for crystalline silica 0.05 mg in a cubic metre of air | 0.05 | mg per cubic metre | MI-BR-NR | 2026-12-22 |
| quarry:in-iti | India, state trade certificate for stone mining machines: one year, 1,200 hours and 150 at work; tenth class with science and mathematics; kinds of stone, drilling, blasting, wire sawing, turning over the cut block with jacks and air bags, cranes, dust and water pollution | 1 / 1200 / 150 | years / hours / hours | QU-IN-DGT | 2026-12-22 |
| quarry:id-lebak | Indonesia, Banten, district of Lebak, sectoral minimum wage 2026, sector 1, with quarries of ornamental and building stone and sand pits | 3487636.85 | IDR a month | QU-ID-BANT | 2026-12-22 |
| quarry:us-ctx | United States, rock splitters: outdoors in all weather daily 92 %; contaminants daily 71 %; noise daily 57 %; dangerous machines daily 48 %; vibration of the whole body daily 48 %; very hot or cold daily 47 %; a week of 40 hours 75 % | 92 / 71 / 57 / 48 / 48 / 47 / 75 | % of answers | QU-US-SPLIT | 2026-12-22 |
| quarry:us-split | United States, same group: read the grain of the rock to see how it will split; drive wedges into drilled holes with a sledgehammer; free pieces with jackhammers; mark the cuts with rule and chalk line | 4 | tasks | QU-US-SPLIT | 2026-12-22 |
| quarry:us-load | United States, drivers of digging and loading machines in surface mines: check the machine before use, study the digging plan, watch the signals; more than 40 hours a week 81 %; 34,700 employees; median 57,430 in May 2025 | 81 / 34700 / 57430 | % / employees / USD a year | QU-US-LOAD | 2026-12-22 |
| quarry:us-blast | United States, blasters: study the area and the charge, lay the pattern of holes, tie in delays, set cones and signal until the place is clear, fire; median 61,390 in May 2025, one in ten above 99,360 | 61390 / 99360 | USD a year | QU-US-BLAST | 2026-12-22 |
| quarry:us-emp | United States, rock splitters in quarries: 3,500 employees in 2025, expected to grow by 5 to 6 % by 2035; half of those asked say that a new hire needs no high school diploma | 3500 / 5--6 / 50 | employees / % / % | QU-US-SPLIT | 2026-12-22 |
| quarry:us-24 | United States, granite, sand, gravel, lime and cement: new miners get 24 hours of training | 24 | hours | QU-US-P46 | 2026-12-22 |
| quarry:us-46 | United States: part 46 of the mining rules covers granite, sand, gravel, lime and cement operations | 46 | part | QU-US-TRAIN | 2026-12-22 |
| quarry:us-dead | United States, metal and nonmetal mines, stone, sand and gravel pits among them: 25 deaths among 265,965 workers in 2025, 18 among 260,469 in 2024 | 25 / 18 | deaths | QU-US-DEAD | 2026-12-22 |
| quarry:uk-pay | United Kingdom, quarry worker: 22,000 for starters, 35,000 for experienced workers | 22000 / 35000 | GBP a year | QU-UK-NCS | 2026-12-22 |
| quarry:uk-hours | United Kingdom, same page: 40 to 48 hours a week, weekends, shifts; dusty, noisy and physically demanding; quarries are usually in the country, and a car or motorcycle may be needed | 40--48 | hours a week | QU-UK-NCS | 2026-12-22 |
| quarry:uk-tasks | United Kingdom, same page: dig rock, clay, sand, gravel and slate with machines, run crushers and graders, drill, maintain machines, set off explosives, move material to the plant | 6 | tasks | QU-UK-NCS | 2026-12-22 |
| quarry:uk-route | United Kingdom, same page: an intermediate apprenticeship of up to 2 years with some GCSEs, or a direct application with experience in building, mining or heavy machines; a card of the plant competence scheme may be asked for | 2 | years | QU-UK-NCS | 2026-12-22 |
| quarry:uk-next | United Kingdom, same page: site supervisor, mineral products technician, quarry manager; also quality control or shotfiring | 5 | posts | QU-UK-NCS | 2026-12-22 |
| quarry:uk-app | United Kingdom, apprenticeship ST0144, level 2, 18 to 24 months, now retired and replaced by a newer version: each apprentice masters one machine, such as dumper, excavator, loading shovel, crusher | 18--24 | months | QU-UK-STD | 2026-12-22 |
| quarry:uk-reg | United Kingdom, quarries regulations 1999: danger areas are marked, with barriers against entry; faces and tips are assessed by a specialist; shots are fired only under an appointed shotfirer | 3 | rules | QU-UK-REG | 2026-12-22 |
