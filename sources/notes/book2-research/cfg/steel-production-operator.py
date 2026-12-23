import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="steel-production-operator"; prefix="steelop"; title="Steel production operator"
intro="""Pay: steel makers' own agreements first: Tata Steel IJmuiden (Netherlands), Usiminas Ipatinga (Brazil, floor), and national wages of occupation 51-4051 (United States); metal agreements of
France, the Madrid region and Portugal; BEML and BHEL; ASHE 8115 for Britain. Refused or closed: usw.org and observatoire-metallurgie.fr (robots.txt closed to AI readers,
not read), sailcareers.com (inner pages answer 500; the pay scales of SAIL were seen on exam-coaching sites only and are not used), sec.gov (asks for a contact address,
not used). Looked for and not found: a Spanish steel maker's table (one search), a British steel maker's scale (one search: salary sites only). Shared rows used:
`indpay`, `indrt`, `minw`, `elec`, `machop`, `boilm`, `foundw`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('626B','other skilled operators: metal making, glass, building materials','Premier fondeur; Lamineur (outside large automated plants, which are unit 626A, without bands before the age of 31)')  # 2026-12-23: survey band (notes, Stint 11)
_t="steelop:nl-cao steelop:nl-steps steelop:nl-place"
nl=[(2994.08,2994.08,"month",12,2026,"A",_t,"Agreement of Tata Steel IJmuiden, May 2026, without the shift allowance of up to 29\\,\\%; the groups are assumed.","group 9, step 0"),
(3217.08,3415.83,"month",12,2026,"A",_t,"","group 9, step 4 to group 10, step 6"),
(3610.33,3736.58,"month",12,2026,"A",_t,"","groups 10 and 11, step 9"),
(3934.50,4099.50,"month",12,2026,"A",_t,"","groups 10 and 11, step 14")]
es=es_met([(7,7),(6,6),(5,5),(5,5)],"steelop:es-place")
pt=pt_aim([(10,10),(9,9),(8,8),(8,8)],"steelop:pt-place")
_b="steelop:br-usi elec:br-13"
br=[(2284.61,2284.61,"month",13,2025,"A",_b,"Agreement of the steelworks of Usiminas at Ipatinga, floor from November 2025, without the shift pay; 13 payments.","the floor"),
(2284.61,2284.61,"month",13,2025,"A",_b,"","the floor"),
(2353.15,2353.15,"month",13,2025,"E","steelop:br-est-5 indpay:br-imb-step "+_b,"","the floor raised by one grade of 3\\,\\%"),
(2423.74,2423.74,"month",13,2025,"E","steelop:br-est-10 indpay:br-imb-step "+_b,"","the floor raised by two grades of 3\\,\\%")]
globals()["in"]=in_psu("steelop:in-place")
id=id_min()
sa=sa_w("c","assistant technicians, among them workers of factories")
_u="steelop:us-bla steelop:us-jobs steelop:us-place"
us=("51-4051","metal-refining furnace operators and tenders",39200,46080,54430,62810,74470)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(24784.5,24784.5,"year","",2026,"E","steelop:uk-est-0 indpay:uk-floor","No British steel maker's scale was found.","the legal minimum for a full-time year"),
(27570,27570,"year","",2025,"E","steelop:uk-est-2-3 steelop:uk-ashe","","the first quartile of metal making and treating operatives"),
(30970,30970,"year","",2025,"E","steelop:uk-est-5 steelop:uk-ashe","","the 40th percentile"),
(32860,36310,"year","",2025,"E","steelop:uk-est-10 steelop:uk-ashe","","the median to the 60th percentile")]
S=SS("IP-FR-MET","IP-ES-MET","IP-PT-AIM10","IP-IN-BHEL")+[
("ONET-W-RO","O*NET OnLine, local wages 51-4023, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-4023.00"),
("NL-CAO-TATA","Cao Tata Steel IJmuiden, 1 April 2026 to 31 March 2027, published by FNV","https://www.fnv.nl/getmedia/0afbb9ee-d5ce-4d06-8a01-121cc8021e0e/147-tata-steel-cao-010426-310327-v210926.pdf?ext=.pdf&dtime=20261002152528"),
("BR-USI","Acordo Coletivo de Trabalho 2025/2026, Sindipa and Usiminas, Ipatinga works","https://www.sindipa.org.br/convencoes/1777044398.pdf"),
("US-CLIFFS","Agreement between Cleveland-Cliffs Steel LLC and the United Steelworkers, 2022 Basic Labor Agreement, Appendix A and D","https://static1.squarespace.com/static/6479ca89e05b641f883ffc4c/t/64836850704bc34894ae7f86/1686333520412/2022+BLA+Printer+Version+-+ClevelandCliffs+Steel+LLC.pdf"),
("US-ONET-FU","O*NET OnLine, Metal-Refining Furnace Operators and Tenders 51-4051.00","https://www.onetonline.org/link/details/51-4051.00"),
("US-ONET-RO","O*NET OnLine, Rolling Machine Setters, Operators, and Tenders, Metal and Plastic 51-4023.00","https://www.onetonline.org/link/details/51-4023.00"),
("WSTEEL","World Steel Association, Safety and health in the steel industry, data report 2026","https://worldsteel.org/safety-and-health/safety-and-health-in-the-steel-industry-data-reports/safety-and-health-in-the-steel-industry-data-report-2026/"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"us-oes-roll | United States, wages of rolling machine operators, metal and plastic (SOC 51-4023), May 2025: median 50,140 | 50140 | USD a year | ONET-W-RO",
"fr-place | France, national metalworking agreement: a steel operator placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET",
"nl-cao | Netherlands, Tata Steel IJmuiden, adult monthly salaries from 1 May 2026: group 9 from 2,994.08 (step 0), 3,217.08 (4), 3,830.33 (15); group 10 from 3,026.83, 3,415.83 (6), 3,610.33 (9), 3,934.50 (14); group 11 from 3,083.33, 3,736.58 (9), 4,099.50 (14), 4,317.25 (17); 2 % more from January 2027 | 2994.08--4317.25 | EUR a month | NL-CAO-TATA",
"nl-steps | Netherlands, same agreement, articles 7.3.4: for normal work two steps a year up to step 8, then one | 2 / 1 | steps a year | NL-CAO-TATA",
"nl-shift | Netherlands, same agreement, article 7.8: allowance of 15 % in two shifts, 23.5 to 24.5 % in three shifts of 16 turns, 29 % in five shifts | 15--29 | % | NL-CAO-TATA",
"nl-hours | Netherlands, same agreement, article 4.1: average week 33.6 hours in five shifts, 36 in other shifts | 33.6 / 36 | hours | NL-CAO-TATA",
"nl-pupil | Netherlands, same agreement: the works has salary scales for its own trainees (leerlingen), from 1 May 2026: 1,261.50 a month at 17, 1,381.08 at 18, 2,559.58 from 21 | 1261.50--2559.58 | EUR a month | NL-CAO-TATA",
"nl-raise | Netherlands, same agreement: general rises of 3 % on 1 May 2026 and 2 % on 1 January 2027 | 3 / 2 | % | NL-CAO-TATA",
"nl-older | Netherlands, same agreement, article 6.1: up to 10 extra days off a year in the last two years before the state pension age and up to 5 in the three years before those, paid at 85 %; article 6.2: in the two years before full retirement part time of 90 % and then 80 % with full income | 10 / 5 | days | NL-CAO-TATA",
"nl-place | Netherlands: an operator in group 9 at entry, 9 to 10 after two to three years, 10 to 11 after five and ten, assumed by this book | 9--11 | groups | NL-CAO-TATA",
"es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: grades 10, 9, 8 and 8, those of the qualified machine operator and the operator of material treatments, assumed by this book | 8--10 | grades | IP-PT-AIM10",
"br-usi | Brazil, Usiminas steelworks at Ipatinga (Minas Gerais), agreement from 1 November 2025 for one year: pay floor 2,284.61; the agreement on shift work is separate and runs to the end of 2027 | 2284.61 | BRL a month | BR-USI",
"br-usi-night | Brazil, same agreement: 20 % more for night work from 10 p.m. to the end of the night shift, at present 6.50 a.m.; pay rise 4.49 % | 20 | % | BR-USI",
"br-est-5 | Estimate, Brazil, 5 years: the floor (steelop:br-usi) times one grade of 3 % (indpay:br-imb-step): 2,284.61 x 1.03 | 2353.15 | BRL a month | BR-USI",
"br-est-10 | Estimate, Brazil, 10 years: the floor (steelop:br-usi) times two grades of 3 % (indpay:br-imb-step): 2,284.61 x 1.0609 | 2423.74 | BRL a month | BR-USI",
"in-place | India: the pay pages of the public steel maker SAIL could not be read; this book uses operators and artisans in two public engineering companies | 1 | assumption | IP-IN-BHEL",
"us-bla | United States, Cleveland-Cliffs, base rates from 7 September 2025: grade 1 28.51; 2 31.21; 3 34.32; 4 36.12; 5 38.37 | 28.51--38.37 | USD an hour | US-CLIFFS",
"us-jobs | United States, same agreement: grade 1 utility person (general labour); 2 service technician; 3 operating technician; 4 maintenance technician; 5 senior operating technician | 5 | grades | US-CLIFFS",
"us-role3 | United States, same agreement, operating technician: operates and assists on producing units; skilled crane work; helps with maintenance | 1 | statement | US-CLIFFS",
"us-role5 | United States, same agreement, senior operating technician: operates and answers for all functions of a producing unit, directs the crew, speaks with maintenance | 1 | statement | US-CLIFFS",
"us-sunday | United States, same agreement: Sunday hours paid one and a half times; shift premium 0.25 dollars an hour | 1.5 / 0.25 | times / USD an hour | US-CLIFFS",
"us-start | United States, same agreement: probation of 1,040 hours of work; the lower starting rate of 80 % is suspended for the term of the agreement | 1040 | hours | US-CLIFFS",
"us-maint | United States, same agreement: maintenance trainees are paid grade 3; up to 640 hours of instruction and 1,440 hours of work and practice, ten tests; then grade 4 | 640 / 1440 | hours | US-CLIFFS",
"us-term | United States, same agreement, in force from 1 September 2022: ends sixty days after either side gives notice, not before 1 September 2026; no later text was found on a page open to this book | 2026 | year | US-CLIFFS",
"us-auto | United States, metal furnace operators: job highly automated 24, moderately automated 24 | 24 / 24 | % | US-ONET-FU",
"us-furn | United States, metal furnace operators: control fuel, air, current and cooling water; draw samples and work out the materials to add; weigh the charge; keep the log; watch gauges, colour and fluidity; discharge; inspect for wear | 1 | list | US-ONET-FU",
"us-furn-ctx | United States, furnace operators: protective equipment every day 100; contaminants every day 97; small burns or cuts every day 92; noise every day 88; very hot or cold every day 84; more than 40 hours a week 64; error extremely serious 58; very high responsibility for the safety of others 58 | 100 / 97 / 92 / 88 / 84 / 64 / 58 / 58 | % | US-ONET-FU",
"us-furn-team | United States, furnace operators: team work extremely or very important 59 + 26; high-school diploma for some jobs, less for others | 85 | % | US-ONET-FU",
"us-roll | United States, rolling machine operators: read rolling orders and schedules; set the distance between the rolls; start the mill; watch for jams; adjust to reduce thickness and remove defects; measure | 1 | list | US-ONET-RO",
"us-roll-ctx | United States, rolling machine operators: time pressure every day 72; exactness extremely or very important 50 + 39; team work extremely important 73 | 72 / 89 / 73 | % | US-ONET-RO",
"ws-dead | World, members of the World Steel Association, 2025: 74 deaths at work reported, 21 employees, 49 contractors, 4 from indirect data on China | 74 | deaths | WSTEEL",
"ws-risk | World, same report: deaths are concentrated in high-risk work outside the routine: at height, maintenance, vehicles, forklifts | 1 | statement | WSTEEL",
"ws-near | World, same report: steelmakers should better identify, manage and report near misses and injuries with the potential to cause deaths; about 20 % of incidents have that potential | 20 | % | WSTEEL",
"ws-cause | World, same report: five main causes of deaths over ten years: falls from height, moving machinery, gassing and asphyxiation, road vehicles on the site, falling objects | 5 | causes | WSTEEL",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8115 Metal making and treating process operatives, full-time employee jobs, gross annual pay: P25 27,566.2; P30 28,680.3; P40 30,968.2; median 32,860.8; P60 36,313.3; P70 38,457.4 | 32860.8 | GBP a year | ONS-ASHE-T14",
"uk-ashe-jobs | United Kingdom, same table, full-time employee jobs in the group, in thousands | 11 | thousand jobs | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the lowest tenth of the group is not published; the National Living Wage for a full-time year is used (indpay:uk-floor) | 24784.5 | GBP a year | ONS-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the group (steelop:uk-ashe) | 27570 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the 40th percentile of the group (steelop:uk-ashe) | 30970 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the median to the 60th percentile of the group (steelop:uk-ashe) | 32860--36310 | GBP a year | ONS-ASHE-T14",
]
