import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="recycling-plant-operative"; prefix="recyc"; title="Recycling plant operative"
intro="""Pay: INSEE unit 684B (France); agreement for waste firms, scale B, table of 2025 (Netherlands); national agreement for recovery and recycling, 2026 (Spain); company agreement of the waste service of Madeira (Portugal); cleaning agreement of Teresina, 2026, general services at the landfill with 40 per cent for unhealthy work (Brazil); legal minimum for cleaning in small towns, central sphere (India); sector minimum of the district of Tangerang, which names recovery of materials (Indonesia); Saudi class A; BLS 53-7062 (United States); National Careers Service with the legal minimum (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("684B","unskilled workers of waste treatment")
i="recyc:nl-geo"
nl=[(2768,2768,"month",12,2025,"A",i,"Agreement for waste firms, Services part, table of April 2025, scale B, where it puts sorting workers; one step a year is assumed; the scale ends after five.","scale B, step 2"),(2897,2943,"month",12,2025,"A",i,"","scale B, steps 4 and 5"),(2943,2943,"month",12,2025,"A",i,"","scale B, last step"),(2943,2943,"month",12,2025,"A",i,"","scale B, last step")]
i="recyc:es-boe"
es=[(17196.08,17196.08,"year","",2026,"A",i,"National agreement for recovery and recycling, table of 2026: a labourer at entry, then a worker with a trade of the yard; 5\\,\\% on base pay after five years and 10\\,\\% after ten; the change of post is assumed.","labourer"),
(17317.82,17317.82,"year","",2026,"A",i,"","skilled worker"),(18090.94,18090.94,"year","",2026,"A",i+" recyc:es-ant","","skilled worker, five years"),(18864.05,18864.05,"year","",2026,"A",i+" recyc:es-ant","","skilled worker, ten years")]
i="recyc:pt-arm elec:pt-14"
pt=[(984.90,984.90,"month",14,2026,"A",i,"Agreement of the public water and waste company of Madeira, 2026, operational assistant; the levels over the years are assumed; 4.09 euros for every day of sorting come on top; 14 payments.","level 1"),(984.90,1014.90,"month",14,2026,"A",i,"","levels 1 to 2"),(1014.90,1014.90,"month",14,2026,"A",i,"","level 2"),(1044.90,1044.90,"month",14,2026,"A",i,"","level 3")]
i="recyc:br-ter recyc:br-terv elec:br-13"
br=[(2276.57,2276.57,"month",13,2026,"A",i,"Agreement for public cleaning in Teresina, 2026, general services at the landfill, with 40\\,\\% for unhealthy work, one sum whatever the years; 13 payments." if k==0 else "","general services, with 40\\,\\%") for k in range(4)]
globals()["in"]=in_day(prefix,R,565,"minw:in-clean","sweeping and cleaning in area C","Legal minimum in the central government's sphere for sweeping and cleaning outside the larger cities, October 2026.")
id=id_veh(prefix,R,5252909,"roadt:id-tan2","Sector minimum of 2026 of the district of Tangerang, near Jakarta, which names the recovery of materials, at entry.","RT-ID-BAN")
sa=sa_w("a","an unskilled worker, the lowest group")
us=("53-7062","hand labourers and material movers",31270,36090,40240,46920,55140)
us_note="Wages of hand labourers and material movers in May 2025, the group that takes in recycling workers."
uk=uk_ncs(prefix,R,42,30000,"RY-UK-NCS",("recyc:uk-ncs","recyc:uk-ncs"))
S=SS("RT-ID-BAN","MW-IN-SGC2")+[
("RY-UK-NCS","National Careers Service, Recycling operative","https://nationalcareers.service.gov.uk/job-profiles/recycling-operative"),
("RY-FR-CQP","Réseau des Carif-Oref, CQP opérateur de tri manuel des industries du recyclage","https://www.intercariforef.org/formations/certification-113596.html"),
("RY-NL-GEO","FNV and employers, Cao Grondstoffen, Energie en Omgeving, Services, 1 April 2024 to 31 March 2026","https://fnv.nl/getmedia/266a05ae-691f-4566-ad3b-7145f2af6e58/1771-grondstoffen-energie-en-omgeving-geo-services-cao-01-04-2024-tm-31-03-2026-v22072024.pdf?ext=.pdf"),
("RY-ES-BOE","Boletín Oficial del Estado, 21 November 2025, national agreement for the recovery and recycling of waste and secondary raw materials","https://boe.es/boe/dias/2025/11/21/pdfs/BOE-A-2025-23593.pdf"),
("RY-PT-ARM","Jornal Oficial da Região Autónoma da Madeira, 3 August 2026, company agreement of ARM","https://joram.madeira.gov.pt/joram/3serie/Ano%20de%202026/IIISerie-015-2026-08-03.pdf"),
("RY-BR-TER","Collective agreement for public cleaning in Teresina, 2026","https://irp.cdn-website.com/f9ca31d9/files/uploaded/CCT+LIMPEZA+PUBLICA+CAPITAL+2026+REGISTRADA.pdf"),
("RY-UK-HSE","Health and Safety Executive, Transport in the waste industry","https://www.hse.gov.uk/waste/transport.htm"),
("RY-US-ONET","O*NET OnLine, Recycling and Reclamation Workers 53-7062.04","https://www.onetonline.org/link/details/53-7062.04"),
]
R+=[
"uk-ncs | United Kingdom, recycling operative: 40 to 45 hours a week, on shifts; 23,000 for starters, 30,000 for experienced workers | 40--45 / 23000 / 30000 | hours a week / GBP a year | RY-UK-NCS",
"uk-tasks | United Kingdom, same page: loads and unloads collection vehicles; weighs and records waste and scrap; picks materials off a moving conveyor; removes what cannot be recycled or can burn; shreds scrap with hydraulic cutters; grades metal by hand or machine; stacks bales with a forklift or crane; reports illegal or hazardous waste | 8 | tasks | RY-UK-NCS",
"uk-kinds | United Kingdom, same page: plastics, glass and paper, scrapped vehicles, household appliances, electrical and electronic waste; pollutants are disposed of safely | 5 | materials | RY-UK-NCS",
"uk-app | United Kingdom, same page: metal recycling general operative, level 2 apprenticeship, usually with some GCSEs; or a direct application without particular qualifications; forklift, telehandler or lorry licence an advantage | 2 | level | RY-UK-NCS",
"uk-env | United Kingdom, same page: partly outdoors, dirty and physically demanding; protective clothing may be needed | 3 | conditions | RY-UK-NCS",
"uk-next | United Kingdom, same page: supervisor or manager of a site; weighbridge operator; lorry or forklift driver; health and safety | 5 | moves | RY-UK-NCS",
"fr-cqp | France, certificate of the recycling industry for manual sorting, level 3: receives and checks what arrives; prepares it; sorts by positive sorting (takes out what will be recycled) or negative sorting (takes out what cannot be); dismantles; packs; clears simple faults and warns of others; cleans the post | 3 | level | RY-FR-CQP",
"fr-info | France, same certificate: tells suppliers what they need to know about their load, moves it to the right area, checks the quality of the sorted material before it goes on | 3 | tasks | RY-FR-CQP",
"nl-geo | Netherlands, agreement for waste firms, Services, table of April 2025: sorting worker in scale B, steps 2 to 5: 2,768; 2,791; 2,897; 2,943 | 2768--2943 | EUR a month | RY-NL-GEO",
"nl-fun | Netherlands, same agreement, scales: sorting workers B; workers at a recycling yard for residents, weighbridge workers and skilled operators D, up to 3,303; machinists and depot keepers E, up to 3,580 | 3303 / 3580 | EUR a month | RY-NL-GEO",
"nl-list | Netherlands, same agreement: sorting workers stand in the same scale as loaders of refuse lorries; residents' yard and weighbridge in the same scale as drivers who load | 2 | scales | RY-NL-GEO",
"nl-week | Netherlands, same agreement: full time is 40 hours a week on average over the year, as a rule on at most five days | 40 | hours a week | RY-NL-GEO",
"es-boe | Spain, recovery and recycling, table of 2026, a year: labourer 17,196.08; skilled worker of the yard 17,317.82; forklift driver, mechanic, torch cutter 18,585.34; machine operator 18,641.29; foreperson 20,883.64 | 17196.08--20883.64 | EUR a year | RY-ES-BOE",
"es-ant | Spain, same agreement: 5 % of base pay after five years, 10 % after ten, up to 25 % after twenty-five; derived for the skilled worker, base 1,030.82, 15 payments: + 773.12 = 18,090.94; + 1,546.23 = 18,864.05 | 5 / 10 / 25 | % | RY-ES-BOE",
"es-press | Spain, same agreement, operator of a paper press: clears jams in shredder and press, puts in new rolls of wire, cleans the press, watches the oil, mends small faults | 6 | tasks | RY-ES-BOE",
"es-crane | Spain, same agreement: machine operators run shears, shredders, presses and loading cranes with a grab or a magnet; torch cutters cut metal structures into pieces | 2 | posts | RY-ES-BOE",
"es-hrs | Spain, same agreement: 1,776 hours a year; a monthly hygiene allowance of 15 % of base pay | 1776 / 15 | hours a year / % | RY-ES-BOE",
"pt-arm | Portugal, Madeira, public company for water and waste, scale of 2026: levels 1 to 4: 984.90; 1,014.90; 1,044.90; 1,074.90 a month; operational assistants begin at the foot of the scale | 984.90--1074.90 | EUR a month | RY-PT-ARM",
"pt-sub | Portugal, same agreement: an allowance for heavy and unhealthy work of 4.09 for each day of sorting waste, 6.81 for treating hospital waste | 4.09 / 6.81 | EUR a day | RY-PT-ARM",
"br-ter | Brazil, Teresina, public cleaning, 2026: general services with removal of waste at lagoons, galleries and the landfill 1,626.12 a month and 40 % for unhealthy work; 44 hours a week | 1626.12 / 40 / 44 | BRL a month / % / hours | RY-BR-TER",
"br-terv | Brazil, derived: 1,626.12 x 1.40 = 2,276.57 | 2276.57 | BRL a month | RY-BR-TER",
"uk-totting | United Kingdom, safety authority: picking by hand from a heap while a shovel or grab turns it over is a high-risk activity; several pickers have been killed by machines because people and vehicles were not kept apart | 1 | risk | RY-UK-HSE",
"uk-zone | United Kingdom, same page: sort before the heap where possible, keep others out, give pickers a protected place to withdraw to before the shovel comes, high-visibility clothing at all times, clear signals with the driver | 5 | measures | RY-UK-HSE",
"uk-veh | United Kingdom, same page: sites use lorries of all sizes, forklifts, excavators, front loading shovels and mobile cranes | 5 | machines | RY-UK-HSE",
"us-tasks | United States, recycling workers: sort metals, glass, wood, paper and plastics; separate copper, brass and aluminium; dismantle appliances and draw the refrigerant out of them; press bales; keep logs; sweep the yard; oil and repair small things on the equipment | 7 | tasks | RY-US-ONET",
"us-kit | United States, same page: cleans, inspects, oils and repairs star gears, finger sorters, destoners, belts and grinders; runs fibre sorters and grinders that sort, crush or grind; loads bales for shipping to smelters and other works | 5 | machines | RY-US-ONET",
"us-log | United States, same page: keeps logs of recycled materials and of waste chemicals taken out of products | 2 | logs | RY-US-ONET",
"es-extra | Spain, same agreement: three extra payments a year, in March, July and December; an allowance for each child up to 16; a transport allowance for each day worked | 3 / 16 | payments / years of age | RY-ES-BOE",
"es-help | Spain, same agreement: a labourer does work that asks only for physical effort and attention; a skilled worker is over eighteen, runs machines of the trade and answers directly for the work | 18 | years of age | RY-ES-BOE",
"uk-skill | United Kingdom, same page: teamwork, attention to detail, control of equipment, knowledge of recycling and of public safety, observing and recording, basic tasks on a hand-held device | 6 | skills | RY-UK-NCS",
"us-build | United States, same page: rubble has its own sorting, with concrete, plasterboard, plastics and wood in separate containers | 4 | materials | RY-US-ONET",
"us-ctx | United States, recycling workers: protective equipment daily 93 %; contaminants daily 78 %; outdoors in all weather daily 70 %; more than 40 hours a week 69 %; loud noise daily 61 %; on their feet almost all the time 59 %; same movements almost all the time 51 % | 93 / 78 / 70 / 69 / 61 / 59 / 51 | % of answers | RY-US-ONET",
]
S+=[("UK-SE-0507","Skills England, apprenticeship standard Metal recycling general operative (version for delivery in December 2026)","https://skillsengland.education.gov.uk/apprenticeships/st0507-v1-1")]
R+=["uk-std | England, apprenticeship standard Metal recycling general operative, level 2: typical duration, without the assessment | 12 | months | UK-SE-0507"]
