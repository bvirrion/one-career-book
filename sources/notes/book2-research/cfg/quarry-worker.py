import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="quarry-worker"; prefix="quarry"; title="Quarry worker"
intro="""Pay: INSEE unit 626B (France); company agreement of Sibelco Nederland, sand and limestone pits, May 2026 (Netherlands); agreement of the extractive, glass and ceramic industries, 2026 (Spain); agreement of natural stone and industrial minerals ASSIMAGRA, table of 2023, with the minimum wage of 2026 (Portugal); convention of the quarries of Santa Catarina, May 2026 (Brazil); legal minimum above ground in non-coal mines (India); sectoral minimum of stone, sand and clay in Lebak, Banten (Indonesia); Saudi class B; 47-5051 (United States); minimum wage and the upper figure of the National Careers Service (United Kingdom). Shared rows used: `minw`, `indpay`, `indrt`, `elec`, `miner`, `glasop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("626B","Autres opérateurs et ouvriers qualifiés : métallurgie, production verrière, matériaux de construction")
_n="quarry:nl-tab quarry:nl-extra"
def _n1(v): return round(v*12*1.1633)
nl=[(_n1(2626),)*2+("year","",2026,"A",_n,"Company agreement of Sibelco for its sand and limestone pits, May 2026, 40 hours a week, with 8\\,\\% holiday pay and 8.33\\,\\% at the end of the year; the step after ten years is assumed.","group C, loader driver, starting step"),
(_n1(2904),_n1(2971),"year","",2026,"A",_n,"","group C after 2 and 3 years"),(_n1(3104),)*2+("year","",2026,"A",_n,"","group C after 5 years"),(_n1(3164),_n1(3325),"year","",2026,"A",_n,"","last step of groups C and D")]
_e="quarry:es-place glasop:es-grid"
es=[(17598.35,17598.35,"year","",2026,"A",_e,"National agreement of the pits and quarries that serve the glass and ceramic industries, yearly pay 2026; the groups for the years are assumed; many provinces have agreements of their own.","group 2, loader and unloader"),
(17912.30,17912.30,"year","",2026,"A",_e,"","group 3, second-class driller"),(18904.20,18904.20,"year","",2026,"A",_e,"","group 4, first-class driller"),(20383.31,20383.31,"year","",2026,"A",_e+" glasop:es-seniority","","group 4 with three seniority supplements")]
_p="quarry:pt-tab minw:pt-rmmg elec:pt-14"
pt=[(920,920,"month",14,2026,"A",_p,"Agreement of natural stone and industrial minerals, table of 2023, the latest found; the minimum wage of 2026 where it is higher; 14 payments; the groups for the years are assumed.","group VII, raised to the minimum wage"),
(920,920,"month",14,2026,"A",_p,"","group VI, raised to the minimum wage"),(950,950,"month",14,2026,"A",_p,"","group V, extraction operator I"),(1000,1000,"month",14,2026,"A",_p,"","group IV, principal extraction operator")]
br=[(2250,2250,"month",13,2026,"A","quarry:br-cct elec:br-13","Convention of the quarry, sand and coal workers of Santa Catarina, wage floor from May 2026; 13 payments.","wage floor")]
for p,k,t in (("2-3",1.015,"half a grade"),("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(2250*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the floor of the convention (quarry:br-cct) times {t} of 3 % (indpay:br-imb-step, a public body): 2,250 x {k} | {v:.2f} | BRL a month | QU-BR-CCT")
    br.append((v,v,"month",13,2026,"E",f"quarry:br-est-{p} quarry:br-cct indpay:br-imb-step","",f"the floor raised by {t} of 3\\,\\%"))
globals()["in"]=[(565*26,565*26,"month",12,2026,"S","minw:in-mines","Legal minimum of October 2026 for work above ground in mines other than coal, quarries among them, 26 days a month assumed: unskilled, semi-skilled, skilled, highly skilled; the steps for the years are assumed.","unskilled, above ground")]
for p,v,t in (("2-3",704*26,"semi-skilled"),("5",840*26,"skilled"),("10",979*26,"highly skilled")):
    R.append(f"in-est-{p} | Estimate, India, {rng(p)} years: the legal minimum for {t} work above ground (minw:in-mines), {v//26} x 26 days a month (assumed); the step for the years is assumed | {v} | INR a month | MW-IN-SGC")
    globals()["in"].append((v,v,"month",12,2026,"E",f"quarry:in-est-{p} minw:in-mines","",f"the legal minimum for {t} work above ground"))
id=id_sector("quarry",R,3487636.85,3487636.85,"quarry:id-lebak","quarry:id-lebak","Legal minimum of 2026 for quarries of stone and sand in the district of Lebak, in the west of Java.")
R[:]=[r.replace("IP-ID-JT","QU-ID-BANT") for r in R]
sa=sa_w("b","a craftsman, assumed")
us=("47-5051","rock splitters, quarry",37340,42670,48740,60030,67710)
uk=[]
for p,v,t in (("0",24780,"legal minimum of 12.71 an hour for 37.5 hours a week"),("2-3",27340,"a quarter of the way from the first to the last step"),("5",29890,"half-way from the first to the last step")):
    how={"0":"12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks","2-3":"24,780 + 0.25 x (35,000 - 24,780)","5":"24,780 + 0.5 x (35,000 - 24,780)"}[p]
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: {how}, rounded; 35,000 is the figure of the careers service for experienced workers (quarry:uk-pay) | {v} | GBP a year | QU-UK-NCS")
    uk.append((v,v,"year","",2026,"E",f"quarry:uk-est-{p} quarry:uk-pay quarry:uk-hours minw:uk-nlw","From the legal minimum of 2026 for 44 hours a week to the figure of the careers service for experienced workers; its starting figure, \\gbp{22000}, is below the legal minimum for these hours and is not used." if p=="0" else "",t))
uk.append((35000,35000,"year","",2026,"G","quarry:uk-pay","","the careers service, experienced"))
S=[("QU-FR-CAP","France compétences, RNCP40486, CAP Conducteur d'engins de travaux publics et carrières","https://www.francecompetences.fr/recherche/rncp/40486/"),
("QU-NL-SIB","FNV, Sibelco Nederland, cao 1 May 2026 to 30 April 2028","https://www.fnv.nl/getmedia/3e031605-4616-466d-9122-f15397dfe81b/415-sibelco-nederland-cao-01-05-2026-tm-30-04-2028-v08072026.pdf?ext=.pdf"),
("QU-NL-GEO","Geologie van Nederland (Naturalis), Zand","https://www.geologievannederland.nl/ondergrond/afzettingen-en-delfstoffen/zand"),
("QU-NL-KALK","Geologie van Nederland (Naturalis), Kalksteen","https://www.geologievannederland.nl/ondergrond/afzettingen-en-delfstoffen/kalksteen"),
("QU-ES-BOE","BOE-A-2026-9578, XXIII Convenio colectivo estatal, industrias extractivas, del vidrio y cerámicas","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-9578"),
("QU-PT-ASS","Boletim do Trabalho e Emprego no. 34 of 15 September 2023, agreement ASSIMAGRA--FEVICCOM","https://bte.gep.msess.gov.pt/completos/2023/bte34_2023.pdf"),
("QU-BR-CCT","Sindipedras SC, Convenção coletiva de trabalho 2026/2027","https://www.sindipedras-sc.org.br/_convencao/2026_06_08_143255.pdf"),
("QU-BR-CET","CETEM, chapter on the Brazilian sector of ornamental rocks","https://mineralis.cetem.gov.br/bitstream/cetem/1739/1/CCL00180014Cap10LivroRochas.pdf"),
("MI-BR-NR","Brazilian ministry of labour, NR-22 (as read for `miner`)","sources/ledger/miner.md"),
("MW-IN-SGC","Minimum wages of the central sphere, India (as read for `minw`)","sources/ledger/study-minimum-wage.md"),
("QU-IN-DGT","DGT, India, Stone Mining Machine Operator, curriculum","https://dgt.gov.in/sites/default/files/2025-01/Stone%20Mining%20Machine%20Operator_CTS2.0_NSQF-3.5.pdf"),
("QU-ID-BANT","Governor of Banten, decree on the sectoral minimum wages of the districts 2026","https://ppid.bantenprov.go.id/informasi-publik/download/kepgub-banten-upah-minimum-sektoral-kabupaten-dan-kota-tahun-2026-202512241555.pdf"),
("QU-US-SPLIT","O*NET OnLine, Rock Splitters, Quarry 47-5051.00","https://www.onetonline.org/link/details/47-5051.00"),
("QU-US-LOAD","O*NET OnLine, Excavating and Loading Machine and Dragline Operators, Surface Mining 47-5022.00","https://www.onetonline.org/link/details/47-5022.00"),
("QU-US-BLAST","O*NET OnLine, Explosives Workers, Ordnance Handling Experts, and Blasters 47-5032.00","https://www.onetonline.org/link/details/47-5032.00"),
("QU-US-P46","MSHA, Parts 46 and 48 reference guide","https://www.msha.gov/sites/default/files/Training_Education/OT%2056%20-%20Parts%2046%20&%2048%20Reference%20Guide.pdf"),
("QU-US-TRAIN","MSHA, Training and education","https://www.msha.gov/training-education"),
("QU-US-DEAD","MSHA, Metal and nonmetal fatalities","https://www.msha.gov/metalnonmetal-fatalities"),
("QU-UK-NCS","National Careers Service, Quarry worker","https://nationalcareers.service.gov.uk/job-profiles/quarry-worker"),
("QU-UK-STD","Skills England, ST0144, Mineral processing mobile and static plant operator","https://skillsengland.education.gov.uk/apprenticeships/st0144-v1-0"),
("QU-UK-REG","United Kingdom, The Quarries Regulations 1999","https://www.legislation.gov.uk/uksi/1999/2024/made")]
R+=[
"fr-cap | France, CAP for drivers of machines in public works and quarries: diggers, loaders, bulldozers, rollers and transport machines; extraction, transport and grading of materials | 5 | kinds of machine | QU-FR-CAP",
"nl-tab | Netherlands, Sibelco, monthly pay from May 2026: group C (loader driver at Heerlen, production and loading worker at Winterswijk) starting step 2,626, after 2 years 2,904, 3 years 2,971, 5 years 3,104, 6 years 3,164; group D (field operator) last step 3,325; group H (shift foreman) up to 4,709 | 2626--4709 | EUR a month | QU-NL-SIB",
"nl-extra | Netherlands, same agreement: 40 hours a week, holiday pay 8 %, end-of-year payment 8.33 % | 40 / 8 / 8.33 | hours / % / % | QU-NL-SIB",
"nl-sand | Netherlands: sand with more than 99.6 % quartz is called silver sand and is dug near Heerlen in South Limburg | 99.6 | % quartz | QU-NL-GEO",
"nl-lime | Netherlands: limestone quarries near Maastricht and at Winterswijk; footprints of reptiles were found in the stone at Winterswijk | 2 | places | QU-NL-KALK",
"es-place | Spain, agreement of the extractive, glass and ceramic industries, posts in extraction: loader and unloader, miller and crusher in group 2; second-class driller in group 3; first-class driller and keeper of the explosives store in group 4; head of the quarry in group 6; 1,747 hours in 2026 | 2 / 3 / 4 / 6 | groups | QU-ES-BOE",
"pt-tab | Portugal, agreement of natural stone and industrial minerals, monthly table of 2023: group VII 800 (extraction operator III), VI 850 (II), V 950 (I), IV 1,000 (principal), III 1,100 (head of a pit) | 800--1100 | EUR a month | QU-PT-ASS",
"pt-task | Portugal, same agreement, extraction operator: prepares the face by the plan, cuts channels, drills, saws the rock with a diamond wire or a blade, brings the cut wall down with wedges, cushions or machines | 5 | tasks | QU-PT-ASS",
"br-cct | Brazil, Santa Catarina, convention of the workers who extract coal, stone and sand: wage floor 2,250 from 1 May 2026; all pay raised by 5 % | 2250 / 5 | BRL a month / % | QU-BR-CCT",
"br-night | Brazil, same convention: night work, from 22.00 to 5.00, is paid 30 % more | 30 | % | QU-BR-CCT",
"br-diamond | Brazil, ornamental rock: more and more diamond wire in the quarries and saw mills; much of the output is sold abroad as slabs to the United States and as blocks to China | 2 | markets | QU-BR-CET",
"br-train | Brazil, NR-22, quarries of stone, sand and clay: 12 hours of general training and 40 for the post before the start, then at least 20 days worked beside a trained colleague | 12 / 40 / 20 | hours / hours / days | MI-BR-NR",
"br-wet | Brazil, NR-22: unpaved roads for vehicles are kept damp or treated in other ways against dust; limit for crystalline silica 0.05 mg in a cubic metre of air | 0.05 | mg per cubic metre | MI-BR-NR",
"in-iti | India, state trade certificate for stone mining machines: one year, 1,200 hours and 150 at work; tenth class with science and mathematics; kinds of stone, drilling, blasting, wire sawing, turning over the cut block with jacks and air bags, cranes, dust and water pollution | 1 / 1200 / 150 | years / hours / hours | QU-IN-DGT",
"id-lebak | Indonesia, Banten, district of Lebak, sectoral minimum wage 2026, sector 1, with quarries of ornamental and building stone and sand pits | 3487636.85 | IDR a month | QU-ID-BANT",
"us-ctx | United States, rock splitters: outdoors in all weather daily 92 %; contaminants daily 71 %; noise daily 57 %; dangerous machines daily 48 %; vibration of the whole body daily 48 %; very hot or cold daily 47 %; a week of 40 hours 75 % | 92 / 71 / 57 / 48 / 48 / 47 / 75 | % of answers | QU-US-SPLIT",
"us-split | United States, same group: read the grain of the rock to see how it will split; drive wedges into drilled holes with a sledgehammer; free pieces with jackhammers; mark the cuts with rule and chalk line | 4 | tasks | QU-US-SPLIT",
"us-load | United States, drivers of digging and loading machines in surface mines: check the machine before use, study the digging plan, watch the signals; more than 40 hours a week 81 %; 34,700 employees; median 57,430 in May 2025 | 81 / 34700 / 57430 | % / employees / USD a year | QU-US-LOAD",
"us-blast | United States, blasters: study the area and the charge, lay the pattern of holes, tie in delays, set cones and signal until the place is clear, fire; median 61,390 in May 2025, one in ten above 99,360 | 61390 / 99360 | USD a year | QU-US-BLAST",
"us-emp | United States, rock splitters in quarries: 3,500 employees in 2025, expected to grow by 5 to 6 % by 2035; half of those asked say that a new hire needs no high school diploma | 3500 / 5--6 / 50 | employees / % / % | QU-US-SPLIT",
"us-24 | United States, granite, sand, gravel, lime and cement: new miners get 24 hours of training | 24 | hours | QU-US-P46",
"us-46 | United States: part 46 of the mining rules covers granite, sand, gravel, lime and cement operations | 46 | part | QU-US-TRAIN",
"us-dead | United States, metal and nonmetal mines, stone, sand and gravel pits among them: 25 deaths among 265,965 workers in 2025, 18 among 260,469 in 2024 | 25 / 18 | deaths | QU-US-DEAD",
"uk-pay | United Kingdom, quarry worker: 22,000 for starters, 35,000 for experienced workers | 22000 / 35000 | GBP a year | QU-UK-NCS",
"uk-hours | United Kingdom, same page: 40 to 48 hours a week, weekends, shifts; dusty, noisy and physically demanding; quarries are usually in the country, and a car or motorcycle may be needed | 40--48 | hours a week | QU-UK-NCS",
"uk-tasks | United Kingdom, same page: dig rock, clay, sand, gravel and slate with machines, run crushers and graders, drill, maintain machines, set off explosives, move material to the plant | 6 | tasks | QU-UK-NCS",
"uk-route | United Kingdom, same page: an intermediate apprenticeship of up to 2 years with some GCSEs, or a direct application with experience in building, mining or heavy machines; a card of the plant competence scheme may be asked for | 2 | years | QU-UK-NCS",
"uk-next | United Kingdom, same page: site supervisor, mineral products technician, quarry manager; also quality control or shotfiring | 5 | posts | QU-UK-NCS",
"uk-app | United Kingdom, apprenticeship ST0144, level 2, 18 to 24 months, now retired and replaced by a newer version: each apprentice masters one machine, such as dumper, excavator, loading shovel, crusher | 18--24 | months | QU-UK-STD",
"uk-reg | United Kingdom, quarries regulations 1999: danger areas are marked, with barriers against entry; faces and tips are assessed by a specialist; shots are fired only under an appointed shotfirer | 3 | rules | QU-UK-REG",
]
