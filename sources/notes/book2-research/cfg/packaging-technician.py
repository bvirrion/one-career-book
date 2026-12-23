import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="packaging-technician"; prefix="packtec"; title="Packaging technician"
intro="""Pay: indicative cells in France, the later points of Brazil, India, Indonesia, the US and the UK.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `foodop`, `machop`, `plineop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("625F","Autres opérateurs travaillant sur installations ou machines : industrie agroalimentaire")
_n="packtec:nl-zoet packtec:nl-place"
nl=[(2458,2643,"month",13,2026,"A",_n,"Confectionery-industry agreement from 1 October 2026, pay per period of four weeks (13 a year) for 36 hours a week, group 5 (packing operator B): starter step to step 0, then a step a year; holiday allowance and shift pay on top.","group 5"),
    (2914,2968,"month",13,2026,"A",_n,"","group 5, steps 2 and 3"),(3082,3082,"month",13,2026,"A",_n,"","group 5, step 5"),(3196,3196,"month",13,2026,"A",_n,"","group 5, top step (7)")]
_q="indpay:es-qui-def packtec:es-place"
es=[(21733.25,21733.25,"year","",2026,"A","indpay:es-qui-1 "+_q,"Yearly minimum of the national chemical-industry agreement, 2026: group 2 (watching machines, packing) at entry, group 3 (setting and running machines) after, placing assumed; shift and night pay on top.","group 2")]+[(23561.31,23561.31,"year","",2026,"A","indpay:es-qui-3 "+_q,"","group 3")]*3
_p="indpay:pt-lat packtec:pt-place elec:pt-14"
pt=[(936,936,"month",14,2026,"A",_p,"Dairy agreement 2026: production operator at entry, specialised production operator after two years, placing assumed, in 14 payments.","")]+[(1020,1020,"month",14,2026,"A",_p,"","")]*3
br=br_range("packtec",2096.15,2250.04,"indpay:br-imb-op","indpay:br-pr-3","From the first pay step of an industrial production worker at the federal company IMBEL to the regional floor of the state of Paraná for industrial production workers, 2026; 13 payments; later points add IMBEL's 3\\,\\% every five years.",R)
globals()["in"]=[(a,b,"year","",2026,"E",f"machop:in-est-{p} indpay:in-est-{p} indpay:in-beml indpay:in-ida","" if i else "From the mean wage per factory worker (2024--25) to the pay of a certified operator at the public company BEML, dearness allowance added.","low: the survey mean; high: BEML's basic pay with its allowance; 3\\,\\% a year") for i,(p,a,b) in enumerate((("0",196700,322700),("2-3",211800,347400),("5",228000,374000),("10",264400,433600)))]
id=id_min(); sa=sa_w("c","assistant technician, a group that includes factory workers")
us=("51-9111","Packaging and Filling Machine Operators and Tenders",33390,36850,43220,49070,60030)
uk=("8139","Plant and machine operatives n.e.c.")
S=SS("IP-BR-IMB","IP-ES-QUIG","IP-IN-BEML","UK-ASHE-T14")+[
("US-ONET-PK","O*NET OnLine, Packaging and Filling Machine Operators and Tenders 51-9111.00, tasks and work context","https://www.onetonline.org/link/details/51-9111.00"),
("US-ONET-PKS","O*NET OnLine, summary of 51-9111.00","https://www.onetonline.org/link/summary/51-9111.00"),
("US-ONET-PKT","O*NET OnLine, national employment trends, 51-9111.00","https://www.onetonline.org/link/localtrends/51-9111.00"),
("US-ONET-PMMI","O*NET OnLine, certification PMMI Mechatronics: Mechanical Components 1","https://www.onetonline.org/link/certinfo/9508-A"),
("UK-NCS-PK","National Careers Service, job profile Packer","https://nationalcareers.service.gov.uk/job-profiles/packer"),
("UK-NCS-PT","National Careers Service, job profile Packaging technologist","https://nationalcareers.service.gov.uk/job-profiles/packaging-technologist"),
("UK-HSE-MACH","Health and Safety Executive, food processing machinery","https://www.hse.gov.uk/food/safety-hazards/machinery.htm"),
("NL-FNV-ZOET","FNV, cao Zoetwarenindustrie, 1 October 2026 to 1 October 2027","https://www.fnv.nl/getmedia/9ecf1202-4057-4d27-a229-58b30c11cd7c/1565-zoetwarenindustrie-cao-01-10-2024-tm-30-09-2026-v06052025.pdf?ext=.pdf"),
("IP-PT-LAT","Portugal, dairy agreement 2026 (as read for `indpay`)",L),
("BR-FIC","Brazil, guide of federal short courses (as read for `indrt`)","sources/ledger/study-industrial-routes.md"),
("IN-FICSI","Food Industry Capacity and Skill Initiative, list of qualifications with practical guides","https://www.ficsi.in/practical-guides"),
]
R+=[
"us-tasks | United States, packaging machine operators: watch the line for pile-ups, jams or glue that does not stick; stop, clear and reset machines; check that filled and packed products meet the standard; weigh and adjust; put on labels and lot numbers; remove rejects | 6 | tasks | US-ONET-PK",
"us-titles | United States, job titles reported: closing machine operator, filler operator, packaging operator, packing machine operator, bundler | 5 | titles | US-ONET-PKS",
"us-pace | United States, packaging machine operators for whom keeping pace with the equipment is extremely important | 69 | % | US-ONET-PK",
"us-press | United States, packaging machine operators under time pressure every day | 63 | % | US-ONET-PK",
"us-stand | United States, packaging machine operators who stand almost all the time 70, more than half the time 20 | 70 / 20 | % | US-ONET-PK",
"us-noise | United States, packaging machine operators exposed to distracting or uncomfortable noise every day | 56 | % | US-ONET-PK",
"us-rep | United States, packaging machine operators making repetitive motions almost all the time | 53 | % | US-ONET-PK",
"us-ppe | United States, packaging machine operators who wear common protective equipment every day | 81 | % | US-ONET-PK",
"us-haz | United States, packaging machine operators exposed to hazardous equipment every day | 64 | % | US-ONET-PK",
"us-auto | United States, packaging machine operators whose job is moderately automated 40, not at all automated 30 | 40 / 30 | % | US-ONET-PK",
"us-week | United States, packaging machine operators who work 40 hours a week 58, more than 40 hours 30 | 58 / 30 | % | US-ONET-PK",
"us-exact | United States, packaging machine operators for whom exactness is extremely important 48, very important 46 | 48 / 46 | % | US-ONET-PK",
"us-jobs | United States, packaging and filling machine operators: jobs in 2025, 377,700; projected for 2035, 393,300 | 377700--393300 | jobs | US-ONET-PKT",
"us-grow | United States, derived: change from 377,700 to 393,300 jobs (packtec:us-jobs), 15,600 / 377,700 | 4 | % | US-ONET-PKT",
"us-entry | United States: a high-school diploma usually required | 1 rule | rule | US-ONET-PK",
"us-pmmi | United States, certificate of the packaging-machinery trade association on mechanical components (shafts, belts, chains, cams, gears): an examination; no training after high school and no more than two years of experience required | 1 rule | rule | US-ONET-PMMI",
"uk-pack | United Kingdom, packer: packs, checks samples, seals and labels, moves goods, keeps records; starter 23,000, experienced 28,000; 37 to 42 hours a week, evenings, weekends, shifts | 23000--28000 | GBP a year | UK-NCS-PK",
"uk-pack-in | United Kingdom, packer: no set qualification; apprenticeship food and drink process operator, about a year, some GCSEs; full training at the start; vacancies often through agencies | 1 | year | UK-NCS-PK",
"uk-tech | United Kingdom, packaging technologist, average pay shown: starter 25,000, experienced 40,000 | 25000--40000 | GBP a year | UK-NCS-PT",
"uk-hse | Great Britain, food and drink industries, share of machinery accidents by machine: conveyors 30; palletisers and depalletisers, strapping and taping machines 4 each; wrapping machines 3; bottling machinery 2; cartoning, labelling and shrink-wrapping machines 1 each | 30 | % | UK-HSE-MACH",
"uk-hse-when | Great Britain, food and drink industries: share of conveyor accidents that happen in normal operations, such as production and the clearing of blockages; guards with interlocks keep the machine from running when they are removed | 90 | % | UK-HSE-MACH",
"uk-place | United Kingdom: the ASHE group 8139, other plant and machine operatives, taken for the technician who sets packaging machines; packers (9132) had a full-time median of 26,260; choice of this book | 8139 | SOC 2020 | UK-ASHE-T14",
"nl-zoet | Netherlands, confectionery agreement, group 5 (packing operator B), pay per period of four weeks from 1 October 2026: starter step 2,458; steps 0 to 7: 2,643; 2,860; 2,914; 2,968; 3,020; 3,082; 3,133; 3,196 | 2458--3196 | EUR a four-week period | NL-FNV-ZOET",
"nl-zoet-g | Netherlands, same agreement, reference posts and pay from starter to top step: packer A, group 2, 2,345 to 2,864; packer B, group 3, 2,383 to 2,934; packing operator B, group 5; production operator B, group 6, 2,505 to 3,382 | 2345--3382 | EUR a four-week period | NL-FNV-ZOET",
"nl-place | Netherlands: the packaging technician placed in group 5 of the confectionery agreement (its reference post packing operator B) from entry to ten years, assumed by this book | 5 | group | NL-FNV-ZOET",
"es-place | Spain, chemical-industry agreement: placing of a packaging technician in group 2 at entry and group 3 from two years, assumed by this book from the group definitions (indpay:es-qui-def) | 2--3 | group | IP-ES-QUIG",
"pt-place | Portugal, dairy agreement: production operator at entry, specialised production operator from two years, assumed by this book | 2 | steps | IP-PT-LAT",
"br-emb | Brazil, federal short course Embalador (packer): prepares machines and post for packing and filling, packs, bales, weighs; entry with completed lower secondary school | 160 | hours | BR-FIC",
"in-ficsi | India, qualifications of the food-industry skill council: Packing Machine Worker, level 3, 270 hours; Food Products Packaging Technician, level 4, 280 hours; Food Packaging Developer, level 5, 400 hours | 270--400 | hours | IN-FICSI",
]
R+=[
"us-more | United States, packaging machine operators: regulate flow, speed or temperature; feed spindles, conveyors and hoppers; replenish wrapping paper, plastic sheet, boxes, glue, ink and labels; clean, oil and make small repairs; count finished and rejected packs; stack or wrap the finished goods | 6 | tasks | US-ONET-PK",
"us-raw | United States, packaging machine operators: remove damaged or inferior material before it is packed; tie, sew, glue or staple packs by hand where needed | 2 | tasks | US-ONET-PK",
]
S+=[
('FR-CIDJ-LA', 'CIDJ, Conducteur de ligne de production alimentaire', 'https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-ligne-de-production-alimentaire'),
]
R+=[
'fr-pla | France, operator of a food production and packing line: sets the machines to the specification, starts, watches and corrects the run; checks throughout; fills in the production records; most factories run in cycles of two or three crews (2x8, 3x8), weekends and public holidays possible | 1 | description | FR-CIDJ-LA',
'fr-pla-pay | France, same job, gross monthly pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-LA',
'fr-pla-fix | France, same job: makes the first diagnosis and routine maintenance, and reports major incidents to the maintenance technicians; in some firms coordinates a small team; after some years team leader, workshop or production coordinator, trainer, or, with further training, maintenance and quality | 5 | posts | FR-CIDJ-LA',
'fr-pla-body | France, same job: long standing, repeated movements, heavy or bulky loads, noise of the machines; rooms at a controlled temperature, sometimes cold | 5 | demands | FR-CIDJ-LA',
]
