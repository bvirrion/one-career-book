import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="non-destructive-testing-inspector"; prefix="ndti"; title="Non-destructive testing inspector"
intro="""Pay: metal agreements of France, the Netherlands and Portugal; the Spanish agreement of inspection companies; the Brazilian agreement of inspection companies in Sao Paulo (which names the post);
the artisan scale of BHEL; the Batam minimum wage; Saudi class D; the national wages of the wide group 17-3029 (United States); careers service for the United Kingdom.
Shared rows used: `indpay`, `elec`, `minw`, `chipfab` (Batam minimum wage)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('474C','technicians for production and quality control in mechanics and metalwork','Technicien de contrôle-qualité en mécanique, travail des métaux (tests of parts are not named apart)')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-mt-e indpay:nl-mt-f indpay:nl-mt-g ndti:nl-place"
nl=[(3002,3002,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, a step a year to the seventh, groups assumed; 8\\,\\% holiday allowance on top.","group E"),
(3154,3280,"month",12,2026,"A",_n,"","groups E to F"),(3480,3480,"month",12,2026,"A",_n,"","group F"),(3651,3742,"month",12,2026,"A",_n,"","groups F to G")]
es=es_ing([(6,6),(6,5),(5,5),(5,4)],"ndti:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(6,6)],"ndti:pt-place")
_b="ndti:br-cct elec:br-13"
br=[(4973,4973,"month",13,2026,"A",_b,"Inspection companies of the state of São Paulo, March 2026, 44 hours a week, floor of the inspector of non-destructive testing; 13 payments; the agreement has no steps by years, only a supplement for work outside.","floor of the post"),
(4973,5323,"month",13,2026,"A",_b,"","without and with the outside supplement"),(4973,5323,"month",13,2026,"A",_b,"","without and with the outside supplement"),(4973,5323,"month",13,2026,"A",_b,"","without and with the outside supplement")]
globals()["in"]=in_bhel("ndti:in-place")
id=id_btm()
sa=sa_w("d","the highest class of the scale, assumed")
_u="indpay:us-pnsy indpay:us-pnsy13 indpay:us-fws-step ndti:us-place"
us=("17-3029","the group of other engineering technologists and technicians, non-destructive testing specialists among them",47030,60390,78350,99310,118330)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(28000,28000,"year","",2026,"E","ndti:uk-pay","No British agreement naming the trade was found; the careers service gives the first and the last figure, the two between lie on a straight line.","careers service, starter"),
(33500,33500,"year","",2026,"E","ndti:uk-est-2-3 ndti:uk-pay","","a quarter of the way to the experienced figure"),
(39000,39000,"year","",2026,"E","ndti:uk-est-5 ndti:uk-pay","","half of the way"),
(50000,50000,"year","",2026,"E","ndti:uk-pay","","careers service, experienced")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-ING24","IP-IN-BHEL","IP-US-PNSY")+[
("PT-AIM10-N","Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("BR-SINTAC26","SINTAC and SIVESP, collective agreement 2026/2027 of the inspection companies of the state of São Paulo","https://sivesp.org.br/quemsomos/arquivos/CCT-ITL-2026-2027-%20SivespSintac.pdf"),
("FR-CIDJ-CND","CIDJ, Technicien / Technicienne de contrôle non destructif","https://www.cidj.com/s-orienter/metiers/technicien-technicienne-de-controle-non-destructif"),
("FR-ASNR-CAMARI","ASNR, CAMARI, general conditions of the examination, August 2026","https://recherche-expertise.asnr.fr/sites/default/files/2026-08/ASNR_CAMARI_Conditions-generales-de-l-examen.pdf"),
("NL-HSKO","Hobéon SKO, rules for the certification of non-destructive testers, version 7.14, February 2021","https://www.hobeon.nl/system/files/inline/reg_skndo_7_14_08mrt21_0.pdf"),
("ES-AEND","AEND (Spanish association for non-destructive testing), certification process","https://www.aend.org/proceso-cert.php"),
("PT-RELACRE","RELACRE, certification of non-destructive testing personnel according to EN ISO 9712:2022, edition 10","https://www.relacre.pt/assets/relacreassets/files/personnelcertification/DDE_CER_010_Ed_10_EN.pdf"),
("IN-BARC-RT2","Bhabha Atomic Research Centre, information brochure, radiography testing and radiological safety level 2","https://www.barc.gov.in/careers/information_brochure_rtl2.pdf"),
("SA-NTI-HND","National training institute NTI (Saudi Arabia), HND in Inspection Technology","https://nti.edu.sa/hnd/"),
("US-CFR34","Code of Federal Regulations, title 10, sections 34.41 to 34.43, edition of 1 January 2024","https://www.govinfo.gov/content/pkg/CFR-2024-title10-vol1/pdf/CFR-2024-title10-vol1-sec34-43.pdf"),
("US-JOB-BEALE","USAJOBS, Air Force Reserve, Beale (California), Nondestructive Tester, WG-3705-10, April 2026","https://www.usajobs.gov/job/864205300"),
("NASA-CR134963","NASA CR-134963, NDE: an effective approach to improved reliability and safety, 1976, overview of the methods","https://ntrs.nasa.gov/api/citations/19760018489/downloads/19760018489.pdf"),
("US-ONET-NDT","O*NET OnLine, Non-Destructive Testing Specialists 17-3029.01","https://www.onetonline.org/link/details/17-3029.01"),
("UK-NCS-NDT","National Careers Service, Non-destructive testing technician","https://nationalcareers.service.gov.uk/job-profiles/non-destructive-testing-technician"),
("UK-SE-0358","ST0358, Non-destructive testing (NDT) operator, level 2","https://skillsengland.education.gov.uk/apprenticeships/st0358"),
]
R+=[
"fr-place | France, national metalworking agreement: an inspector placed in class 4 at entry, 5 after two years, 6 after five, 7 after ten, assumed by this book | 4--7 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: an inspector placed in group E, then F, then on the step from F to G after ten years, assumed by this book | E / F / G | groups | IP-NL-MT",
"es-place | Spain, agreement of inspection companies: no level names the non-destructive tester; level 6 (technician second class) at entry, 5 (first class) by the third year, up to 4 after ten, assumed by this book | 6 / 5 / 4 | levels | IP-ES-ING24",
"pt-place | Portugal, metalworking agreement: no post of this name; grades of the quality controller (9 to 7), then the first of the quality technician (6), assumed by this book | 9--6 | grades | PT-AIM10-N",
"br-cct | Brazil, state of São Paulo, inspection companies, from 1 March 2026, 44 hours a week: floor of the safety inspector of non-destructive tests; supplement of 350 for an outside inspector; vehicle inspector 2,627 | 4973 | BRL a month | BR-SINTAC26",
"in-place | India: the artisan scale of BHEL, a public maker of boilers and turbines, stands for the inspector, assumed by this book; no notice naming the post was found | 1 | rule | IP-IN-BHEL",
"us-meth | Methods, NASA report: penetrant is a coloured or fluorescent liquid that shows surface defects in non-porous materials, simple and cheap; magnetic particles gather at flaws at or near the surface, only in ferromagnetic metals such as steel; ultrasound finds minute flaws deep inside, from one surface only, and needs good contact with the part; eddy-current probes find flaws near the surface in metals, much used for tubes; a radiograph is a shadow picture made by radiation, a permanent record, costly and with a radiation hazard | 5 | methods | NASA-CR134963",
"us-meth-man | Methods, NASA report: penetrant and magnetic particle tests depend on the skill and attention of the operator; reading ultrasonic signals by hand asks for ability, training and experience; some shapes that are no defects also give an indication | 1 | rule | NASA-CR134963",
"us-yard8 | United States, naval shipyard, examining worker, grade 8: routine work of a non-destructive tester; visual, magnetic particle and liquid penetrant inspections; must qualify as a radiation worker | 8 | grade | IP-US-PNSY",
"us-yard13 | United States, same shipyard, inspector, grade 13: tests mechanical components, piping systems and structures, inspects parts of nuclear reactor plants and propulsion systems, checks the equipment before and after, keeps records subject to audit | 13 | grade | IP-US-PNSY",
"us-beale | United States, Air Force Reserve, non-destructive tester, grade 10: ultrasonic, eddy current, radiographic, magnetic particle and penetrant tests of aircraft parts; may be a one-worker shop, fully responsible; some parts have no adequate procedure or acceptance standard; trains reservists; lifts 20 to 36 kg at times; good near vision | 88322--103015 | USD a year | US-JOB-BEALE",
"fr-job | France, non-destructive testing technician: looks for wear, corrosion, cracks, breaks, faults of structure without harming the part; chooses the technique (penetrant, magnetic particles, industrial radiography, ultrasound, eddy currents), sets the devices, interprets, writes the report, proposes measures | 5 | techniques | FR-CIDJ-CND",
"fr-where | France, same page: aircraft and space, ships, cars, railways, metallurgy, steel, nuclear power, construction, petrochemistry; in production and in maintenance; makers, energy companies, testing firms | 9 | sectors | FR-CIDJ-CND",
"fr-cofrend | France, same page: Cofrend certification is needed to do the job, renewed every five years; a base in metallurgy, welding or mechanics is ideal; courses from the baccalauréat level to three years after it | 5 | years | FR-CIDJ-CND",
"fr-next | France, same page: team leader, plant inspector, quality or production manager, expert inspector; beginner 2,000 euros gross a month | 2000 | EUR a month | FR-CIDJ-CND",
"fr-camari | France, certificate for industrial radiography devices (CAMARI): written examination after training; provisional certificate; at least 3 months of probation under a certificate holder within a year; then an oral examination with a report; valid five years | 3 | months | FR-ASNR-CAMARI",
"nl-hours | Netherlands, minimum training for direct entry at level 2: magnetic particles 40 hours, penetrant 40, visual 40, eddy currents 88, ultrasound 120, radiography 64 | 40--120 | hours | NL-HSKO",
"es-aend | Spain, certification by CERTIAEND, the body of the association AEND: training and experience asked depend on the method, the level and the sector; experience under the eyes of a person of level 2 or 3; proof of eyesight; examination different for each level, method and sector | 3 | conditions | ES-AEND",
"pt-levels | Portugal, certification after EN ISO 9712: level 1 sets up the equipment, tests by written instructions under supervision and does not interpret; level 2 chooses the technique, writes instructions, interprets, supervises; level 3 establishes and approves procedures | 3 | levels | PT-RELACRE",
"pt-hours | Portugal, same rules, minimum training from no certificate to level 2: ultrasound 144 hours, film radiography 120, magnetic particles, penetrant and visual 40 each | 40--144 | hours | PT-RELACRE",
"pt-exp | Portugal, same rules, supervised experience for welds and metallic materials: radiography and ultrasound level 1 45 days, level 2 135 more, or 180 directly; magnetic particles and penetrant 15 and 45, or 60 directly | 60--180 | days | PT-RELACRE",
"pt-exp3 | Portugal, same rules, level 3 in radiography or ultrasound for welds and metallic materials: 450 days of supervised experience after level 2, 630 days directly | 450 / 630 | days | PT-RELACRE",
"pt-abroad | Portugal, same rules: training from another country may be accepted if a similar accredited certification body recognises it | 1 | rule | PT-RELACRE",
"es-iso | Spain, Portugal, Netherlands: the certification bodies AEND, RELACRE and Hobéon work after the standard ISO 9712 | 3 | bodies | ES-AEND",
"nl-exp | Netherlands, same rules: the experience asked is fixed by method and level in a table, gained under qualified supervision; near vision checked before certification and every year | 1 | rule | NL-HSKO",
"pt-eyes | Portugal, same rules: near vision checked before certification and every year, with or without glasses; colour vision at certification and renewal; certificate valid five years | 5 | years | PT-RELACRE",
"in-rt2 | India, four-week full-time course of the Bhabha Atomic Research Centre in radiography testing and radiation safety, level 2: for certified radiographers with class 12 in science and 36 months of practice, or a diploma or science degree and 12 months | 4 / 36 / 12 | weeks / months / months | IN-BARC-RT2",
"sa-hnd | Saudi Arabia, higher national diploma in inspection technology at the training institute NTI: two years after high school; non-destructive testing, quality assurance, metallurgy, corrosion, heat treatment, welding; for oil, gas, petrochemicals, power and water | 2 | years | SA-NTI-HND",
"us-rule | United States, federal rule on industrial radiography: a radiographer needs training in radiation safety, at least two months of training on the job and a certificate; outside a permanent installation a second qualified person must be present | 2 | months / persons | US-CFR34",
"us-tasks | United States, same group: interprets results of all methods, evaluates them by codes and standards, finds defects by ultrasound, makes radiographic images, selects and calibrates equipment, writes reports | 6 | tasks | US-ONET-NDT",
"us-sched | United States, same group: irregular schedule 77; more than 40 hours a week 73, 40 hours 23; time pressure every day 36, every week 59 | 77 / 73 / 23 / 36 / 59 | % | US-ONET-NDT",
"us-ctx | United States, same group: outdoors in all weather every day 14, every week 71; radiation every day 23, every week 27; high places every week 38; cramped spaces every week 45; noise every day 32, every week 45; safety equipment every day 77 | 14 / 71 / 23 / 27 / 38 / 45 | % | US-ONET-NDT",
"us-err | United States, same group: an error would be extremely serious 38, very serious 29; exactness extremely important 59, very important 36; very high responsibility for the safety of others 41 | 38 / 29 / 59 / 36 / 41 | % | US-ONET-NDT",
"us-cust | United States, same group: dealing with customers very or extremely important 78 | 78 | % | US-ONET-NDT",
"us-entry | United States, same group: a new hire needs a high-school diploma in 68 % of the answers | 68 | % | US-ONET-NDT",
"us-emp | United States, same group: 62,400 employees in 2025; average growth (3 to 4 %) to 2035; 5,400 openings a year | 62400 / 5400 | employees / openings | US-ONET-NDT",
"uk-pay | United Kingdom, non-destructive testing technician, starter to experienced | 28000--50000 | GBP a year | UK-NCS-NDT",
"uk-hours | United Kingdom, same page: 37 to 42 hours a week; weekends, shifts | 37--42 | hours a week | UK-NCS-NDT",
"uk-job | United Kingdom, same page: writes a testing plan, looks for internal and external cracks, uses X-rays, ultrasound, staining and visual inspection, checks welds on pipelines and pressure vessels, compares results with the specification, follows wear over time, writes reports with risks and recommendations; factory, workshop or laboratory | 8 | tasks | UK-NCS-NDT",
"uk-route | United Kingdom, same page: apprenticeships at level 2, 3 or 6, two to four years; level 3 asks 5 GCSEs at grades 9 to 4 with English and mathematics; personal certification (PCN) needed in most industries | 2--4 | years | UK-NCS-NDT",
"uk-next | United Kingdom, same page: senior technician or specialist; quality assurance, project management, technical sales, research; degree part-time to become an engineer | 4 | directions | UK-NCS-NDT",
"uk-op | England, apprenticeship NDT operator, level 2: typically 18 months; no formal schooling asked by the standard; good eyesight, tested, and physical fitness | 18 | months | UK-SE-0358",
"uk-est-2-3 | Estimate, United Kingdom, 2.5 years: a quarter of the way from the starter to the experienced figure of the careers service (ndti:uk-pay): 28,000 + 0.25 x 22,000 | 33500 | GBP a year | UK-NCS-NDT",
"uk-est-5 | Estimate, United Kingdom, 5 years: half of the way: 28,000 + 0.5 x 22,000 | 39000 | GBP a year | UK-NCS-NDT",
]
