# Ledger --- Millwright (prefix `milwrt`), Book 2, written 2026-12-22

Pay: INSEE pay bands for 628A (France); CBS machine fitters 0744 (Netherlands); metal agreements (Madrid region, Portugal); Nuclep (Brazil); Mazagon Dock (India, whose notice of 2023 names the millwright mechanic); Jakarta minimum wage;
Saudi class B; national wages of occupation 49-9044 (United States); engineering construction agreement (United Kingdom). The Hanford and Carpenters' rates are printed in the text only.
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `gaseng`, `indmaint` (routes of maintenance mechanics), `boilm`, `bls`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-9044, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-9044.00 |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| NL-CBS-86355 | CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| IP-US-FWS | Federal wage schedule, Norfolk area, November 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-UK-NAECIB | National Agreement for the Engineering Construction Industry 2024--2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-US-HAN | Hanford Site Stabilization Agreement, Appendix A, wage rates of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-RNCP-39083 | France compétences, TP Monteur qualifié d'équipements industriels, RNCP39083 | https://www.francecompetences.fr/recherche/rncp/39083/ |
| FR-AFPA-MEI | Afpa, Monteur qualifié d'équipements industriels | https://www.afpa.fr/formation-qualifiante/monteur-qualifie-d-equipements-industriels-1 |
| NL-KM-SOW | KiesMBO, Eerste monteur service en onderhoud werktuigbouw (as read for `indmaint`) | https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-service-en-onderhoud-werktuigbouw |
| BR-SENAI-MMEI | SENAI São Paulo, Montador de Máquinas e Equipamentos Industriais | https://www.sp.senai.br/curso/montador-de-maquinas-e-equipamentos-industriais/109820 |
| IN-MDL-23 | Mazagon Dock Shipbuilders, advertisement MDL/HR-TA-CC-MP/97/2023, August 2023 | https://mazagondock.in/app/writereaddata/career/Advertisement_Ref_NoMDL_HR-TA-CC-MP_97_2023_RECRUITMENT_OF_NON-EXECUTIVES_ON_FIX_TERM_CONTRACT_11082023_11-08-2023124121.pdf |
| IN-MDL-RTI | Mazagon Dock Shipbuilders, monthly remuneration (right to information) | https://mazagondock.in/images/pdf/RTI/Updated%20Monthly%20remuneration.pdf |
| US-NY-MW | New York State Department of Labor, training outline Millwright, updated April 2022 | https://dol.ny.gov/millwright-time |
| US-OR-MW | Oregon Bureau of Labor and Industries, standards of the Western States Carpenters Training Fund, Millwright, MA 1057, October 2025 | https://www.oregon.gov/boli/apprenticeship/Standards/1057_0335.0.pdf |
| US-OPM-5352 | Office of Personnel Management, federal wage system standard 5352, Industrial Equipment Mechanic, November 1980 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5300/fws5352.pdf |
| US-ONET-MW | O*NET OnLine, Millwrights 49-9044.00 | https://www.onetonline.org/link/details/49-9044.00 |
| UK-ECITB-MF | ECITB, level 3 diploma in installing engineering construction plant and systems, mechanical fitting | https://www.ecitb.org.uk/qualifications/level-3-diploma-installing-engineering-construction-plant-systems-rqf-mechanical-fitting/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| milwrt:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 628A skilled mechanics who maintain industrial equipment, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| milwrt:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (milwrt:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| milwrt:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (milwrt:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| milwrt:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (milwrt:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| milwrt:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (milwrt:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| milwrt:us-oes | United States, wages of millwrights (SOC 49-9044), May 2025: P10 46,290, P25 56,390, median 65,700, P75 81,500, P90 93,600 | 65700 | USD a year | ONET-W | 2026-12-23 |
| milwrt:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (milwrt:us-oes) | 46290 | USD a year | ONET-W | 2026-12-23 |
| milwrt:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (milwrt:us-oes) | 56390 | USD a year | ONET-W | 2026-12-23 |
| milwrt:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (milwrt:us-oes) | 61040 | USD a year | ONET-W | 2026-12-23 |
| milwrt:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (milwrt:us-oes) | 65700 | USD a year | ONET-W | 2026-12-23 |
| milwrt:in-est-2-3 | Estimate, India, 2--3 years: the first step (milwrt:in-mdl milwrt:in-mdl-scale indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,047 x 1.03^2.5 | 29120 | INR a month | IN-MDL-RTI | 2026-12-22 |
| milwrt:in-est-5 | Estimate, India, 5 years: the first step (milwrt:in-mdl milwrt:in-mdl-scale indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,047 x 1.03^5 | 31350 | INR a month | IN-MDL-RTI | 2026-12-22 |
| milwrt:in-est-10 | Estimate, India, 10 years: the first step (milwrt:in-mdl milwrt:in-mdl-scale indpay:in-ida) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,047 x 1.03^10 | 36350 | INR a month | IN-MDL-RTI | 2026-12-22 |
| milwrt:nl-place | Netherlands, metal and engineering agreement: the millwright placed in group E, like the maintenance technician, assumed by this book | E | group | IP-NL-MT | 2026-12-22 |
| milwrt:nl-cbs | Netherlands, 2025, hourly pay of machine fitters (BRC 0744): P25 20.9, median 25.7, P75 30.7 | 20.9--30.7 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| milwrt:nl-est-0 | Estimate, Netherlands, entry: the first quartile of machine fitters (milwrt:nl-cbs), 1,976 hours a year | 20.90 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| milwrt:nl-est-2-3 | Estimate, Netherlands, 2--3 years: half-way from the first quartile to the median (milwrt:nl-cbs): (20.9 + 25.7) / 2 | 23.30 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| milwrt:nl-est-5 | Estimate, Netherlands, 5 years: the median (milwrt:nl-cbs) | 25.70 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| milwrt:nl-est-10 | Estimate, Netherlands, 10 years: the third quartile (milwrt:nl-cbs) | 30.70 | EUR an hour | NL-CBS-86355 | 2026-12-22 |
| milwrt:es-place | Spain, Madrid metal agreement: groups 7 to 6 on entry, 5 from two years, 4 at ten, assumed by this book | 7--4 | groups | IP-ES-MET | 2026-12-22 |
| milwrt:pt-place | Portugal, metalworking agreement: the millwright placed as a fitter, grade 9 on entry, 8 from two years, 7 from five; the years are assumed by this book | 9--7 | grades | IP-PT-AIM10 | 2026-12-22 |
| milwrt:br-place | Brazil, Nuclep: the millwright placed in category A without experience, D at two years, F at five, H at ten, assumed by this book | A / D / F / H | categories | IP-BR-NUCP | 2026-12-22 |
| milwrt:us-place | United States: grade 8 on entry, grade 10 from two years, the steps by the waiting times, assumed by this book; the federal service has no job called millwright, and the industrial equipment mechanic stands for it | 8 / 10 | grades | IP-US-FWS | 2026-12-22 |
| milwrt:uk-place | United Kingdom, engineering construction agreement: grade 4 (craft) after the training, 4 to 5 from two years, 5 at five, 5 to 6 at ten; the years are assumed by this book | 4--6 | grades | IP-UK-NAECIB | 2026-12-22 |
| milwrt:fr-tp | France, title Monteur qualifié d'équipements industriels (RNCP39083, registered from 10 June 2024 to 9 June 2029), level 3: assembles, adapts and sets mechanical systems, special machines and prototypes from plans; fits pneumatic, hydraulic and electrical elements; takes part in the start-up; reports by word and in writing | 3 | level | FR-RNCP-39083 | 2026-12-22 |
| milwrt:fr-site | France, same title: works in the workshop or at the customer's; travel in France or abroad from one day to several months; hours may run over at the start-up; follows the access rules of the site (work permit, fire permit) | 1 day to several months | duration | FR-RNCP-39083 | 2026-12-22 |
| milwrt:fr-afpa | France, Afpa course for this title: about 6 months, 910 hours, with 3 weeks in a firm; three modules: frames and supports, mechanical assemblies, pneumatic, hydraulic and electrical equipment; a further course leads to maintenance technician (level 4) | 910 | hours | FR-AFPA-MEI | 2026-12-22 |
| milwrt:br-senai | Brazil, SENAI São Paulo, apprenticeship course for assemblers of industrial machines and equipment: 1,600 hours; mechanical, hydraulic, electrical and pneumatic systems | 1600 | hours | BR-SENAI-MMEI | 2026-12-22 |
| milwrt:in-mdl | India, Mazagon Dock, notice of August 2023: Millwright Mechanic, skilled grade I (IDA-V), 17,000 to 64,360 a month, 2 posts; national apprenticeship certificate as millwright mechanic or mechanic for machine tool maintenance, and one year in shipbuilding | 17000--64360 | INR a month | IN-MDL-23 | 2026-12-22 |
| milwrt:in-mdl-scale | India, Mazagon Dock, list of monthly pay: ID-5, skilled grade I, 17,000 to 64,360; ID-6, skilled grade II, 18,000 to 68,120; ID-8 21,000 to 79,380; ID-9 Mistry 22,000 to 83,180; derived: 17,000 x 1.591 = 27,047 | 17000--83180 | INR a month | IN-MDL-RTI | 2026-12-22 |
| milwrt:us-ny | United States, New York State training outline for millwrights: 5,200 to 8,000 hours: general knowledge 325 to 500, machine components 1,000 to 1,700, installation 1,000 to 1,700, alignment 1,000 to 1,700, supplemental skills 975 to 1,500, one industry 900 | 5200--8000 | hours | US-NY-MW | 2026-12-22 |
| milwrt:us-ny2 | United States, same outline: unloading, unpacking and inspecting machines; choosing cables, ropes and chains; cranes; grouting; motors, bearings, seals, gearboxes, clearances; fastening to the foundation; conveyors, pumps, compressors, fans, turbines, generators; test run; alignment by dial, optical and wire methods; metal cutting, welding, scaffolding, taking machines apart | 20 | tasks | US-NY-MW | 2026-12-22 |
| milwrt:us-ny3 | United States, same outline, thermal expansion and blueprints among the general knowledge; industries: aerospace, cars, food, lumber, handling, mining, nuclear, petrochemical, power, pulp and paper; first aid, asbestos awareness | 10 | industries | US-NY-MW | 2026-12-22 |
| milwrt:us-or | United States, Western States Carpenters, Oregon: millwright apprenticeship 8,000 hours, about 80 hours of school in each of eight periods; age 18, high-school diploma or equivalent; no entry test; the employer may ask for a drug test and a background check | 8000 | hours | US-OR-MW | 2026-12-22 |
| milwrt:us-or-work | United States, same standards, work processes: about 900 hours of introduction (safety, names and care of tools, simple machine tools, materials, good order, some carpentry); erection and assembly of all machinery, moving installations, tightening of bolts, testing | 900 | hours | US-OR-MW | 2026-12-22 |
| milwrt:us-or-pay | United States, same standards: the average journey-level pay on 1 June 2026 was 61.57 dollars an hour; apprentices get 60 % of it in the first period, 95 % in the last | 61.57 | USD an hour | US-OR-MW | 2026-12-22 |
| milwrt:us-han | United States, Hanford site agreement, millwrights and machine erectors, an hour from 1 June 2026: journeyman 62.92; foreman 10 % more, general foreman 15 % more; benefits come on top | 62.92 | USD an hour | IP-US-HAN | 2026-12-22 |
| milwrt:us-5352 | United States, federal standard, industrial equipment mechanic: installs and repairs the machines that serve a plant; practical knowledge of mechanical, hydraulic and pneumatic systems; grades 8 and 10 | 8 / 10 | grades | US-OPM-5352 | 2026-12-22 |
| milwrt:us-tasks | United States, millwrights: replace parts and adjust clearances; align machines with hoists, jacks, squares, micrometers, lasers or plumb bobs; insert shims; signal to the crane operator and align the unit to the centre line; grease and repair; assemble and install | 6 | tasks | US-ONET-MW | 2026-12-22 |
| milwrt:us-ctx | United States, millwrights: safety equipment every day 100 %; noise every day 77 %; exactness extremely important 91 %; error extremely serious 59 %; very high responsibility for the safety of others 73 %; time pressure every day 68 %; more than 40 hours a week 82 %; hands in use almost all the time 77 % | 100 / 77 / 91 / 59 / 73 / 68 / 82 / 77 | % of answers | US-ONET-MW | 2026-12-22 |
| milwrt:us-ctx2 | United States, millwrights: outdoors in all weather every day 45 %, and as many once a week or more; cramped space every day 27 %, once a week or more 55 %; high places every day 32 %; irregular schedule 50 %; teamwork extremely important 68 %; bending or twisting almost all the time 41 %; very hot or cold every day 41 % | 45 / 27 / 55 / 32 / 50 / 68 / 41 / 41 | % of answers | US-ONET-MW | 2026-12-22 |
| milwrt:us-emp | United States, millwrights: 40,700 employees in 2025; growth of 1 to 2 % to 2035; 3,200 openings a year; high-school diploma asked of a new hire 45 % | 40700 / 3200 | employees / openings | US-ONET-MW | 2026-12-22 |
| milwrt:uk-dip | United Kingdom, level 3 diploma in mechanical fitting for the engineering construction industry: 36 months or 1,749 hours on average, of which 1,138 with a trainer; no compulsory entry requirement; GCSE grade 5 in English and mathematics advised | 36 | months | UK-ECITB-MF | 2026-12-22 |
