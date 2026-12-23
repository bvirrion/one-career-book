import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="quality-inspector"; prefix="qinsp"; title="Quality inspector"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the quality controller); Nuclep (inspection under supervision, then technical
quality work); the national wages of occupation 51-9061 (United States); ASHE 8143 and the careers service for Britain.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `cncmac` (Dutch and Spanish machining courses, whose measuring part is the inspector's)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('624E','skilled workers for inspection and tests in mechanics','Contrôleur qualité (mécanique); Contrôleur de fabrication (mécanique)')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-mt-d indpay:nl-mt-e qinsp:nl-place"
nl=[(2914,2914,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, a step a year to the seventh, groups assumed; 8\\,\\% holiday allowance and 14\\,\\% for shift work on top.","group D"),
(2973,2996,"month",12,2026,"A",_n,"","group D"),(3263,3263,"month",12,2026,"A",_n,"","group E"),(3411,3411,"month",12,2026,"A",_n,"","group E, top step")]
es=es_met([(6,6),(5,5),(4,4),(4,4)],"qinsp:es-place")
pt=pt_aim([(9,9),(9,8),(8,8),(7,7)],"")
br=br_nuc(("A","E","G","H"),"qinsp:br-place")
globals()["in"]=in_asi()
id=id_min()
sa=sa_w("c","assistant technicians")
us=('51-9061', 'inspectors, testers, sorters, samplers and weighers', 35510, 39890, 48570, 61440, 77860)
uk=[(24826.9,24826.9,"year","",2025,"E","qinsp:uk-est-0 qinsp:uk-ashe","No British agreement naming inspectors was found; percentiles of the national survey are read as years.","the tenth percentile of routine inspectors and testers"),
(28161.1,28161.1,"year","",2025,"E","qinsp:uk-est-2-3 qinsp:uk-ashe","","the first quartile of routine inspectors and testers"),
(34363.9,34363.9,"year","",2025,"E","qinsp:uk-est-5 qinsp:uk-ashe","","the median of routine inspectors and testers"),
(37665.5,40000,"year","",2026,"E","qinsp:uk-est-10 qinsp:uk-ashe qinsp:uk-pay","","from the sixtieth percentile to the careers service's figure for an experienced worker in quality control")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-BR-NUCP","UK-ASHE-T14")+[
("FR-RNCP40391","France compétences, RNCP40391, CQP Agent de contrôle qualité dans l'industrie","https://www.francecompetences.fr/recherche/rncp/40391/"),
("IN-DGT-AQI","Directorate General of Training, Automotive Quality Inspection Technician, Flexi-MoU scheme, 2025","https://dgt.gov.in/sites/default/files/2025-06/Automotive_Quality_Ins_Tech_Flexi.pdf"),
("PT-AIM10-Q","Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("US-OPM-INSP","Office of Personnel Management, Federal Wage System job grading standard for Inspectors, April 1982","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/functional-guides/fwsinsp.pdf"),
("US-ONET-QI","O*NET OnLine, Inspectors, Testers, Sorters, Samplers, and Weighers 51-9061.00","https://www.onetonline.org/link/details/51-9061.00"),
("ONET-W-QI","O*NET OnLine, local wages 51-9061, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-9061.00"),
("UK-NCS-QC","National Careers Service, job profile Quality control officer","https://nationalcareers.service.gov.uk/job-profiles/quality-control-assistant"),
]
R+=[
"fr-place | France, national metalworking agreement: an inspector placed in class 3 at entry, 4 after two years, 5 after five, 6 to 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: an inspector placed in group D, then in group E from five years, assumed by this book | D / E | groups | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 6 at entry, 5 after two years, 4 from five, assumed by this book | 6 / 5 / 4 | groups | IP-ES-MET",
"br-place | Brazil, Nuclep: quality inspection under supervision is work of categories E and F, asked with two and three years of experience; technical work in quality control starts in category G, with four years, and goes on in H, with six | E / G / H | categories | IP-BR-NUCP",
"fr-job | France, quality control agent: works from precise instructions (control plan, standards, grids of criteria and tolerances); decides with measuring instruments, comparison or judgement whether the product conforms; accepts, rejects or sends to rework | 1 | description | FR-RNCP40391",
"fr-params | France, same sheet: a control is set by the features of the product, the method (measuring, comparing, judging), the frequency (every part, or samples), the type (destructive or not) and the instruments | 5 | parameters | FR-RNCP40391",
"fr-nc | France, same sheet: isolates and labels parts that do not conform, follows the rules of alert and decision, scraps them, records the controls on the follow-up sheets, proposes improvements | 1 | list | FR-RNCP40391",
"fr-where | France, same sheet: at the reception of goods, during production or at the end; by eye, by touch, by measuring; also in a warehouse, or in a laboratory with tests of elasticity, resistance, grade of the metal | 3 | places | FR-RNCP40391",
"fr-jobs | France, same sheet: production, final or reception inspector, QC operator, spectrometer operator, laboratory agent in metallurgy; some firms add their own authorisations | 6 | jobs | FR-RNCP40391",
"fr-in | France, same sheet: level 3; training starts after the candidate's skills have been placed against the certificate; assessed at work and before a panel | 3 | level | FR-RNCP40391",
"fr-stat | France, same certificate: 143 people certified in 2023; six months later 71 % in work, 58 % in this trade; 53 % in this trade after two years | 143 / 71 / 58 / 53 | people / % / % / % | FR-RNCP40391",
"pt-post | Portugal, metalworking agreement: the quality controller (controlador de qualidade) carries out the procedures that guarantee the quality of raw materials and finished products, detects and reports possible defects, may write simple reports; grades 7 to 9 | 7--9 | grades | PT-AIM10-Q",
"in-cts | India, Automotive Quality Inspection Technician: two years, 3,180 hours, of them 1,740 on the job in a plant; after class 10, from 18 years; 20 trainees in a unit | 3180 / 1740 / 20 | hours / hours / trainees | IN-DGT-AQI",
"in-know | India, same course, job role: knows the difference between accuracy and precision, measures on a surface plate, reads blueprints, tells critical from major and minor characteristics, works out sample sizes and pulls random samples, reports parts that do not conform, understands traceability | 1 | list | IN-DGT-AQI",
"in-course | India, same course: first the assembly of engines and vehicle bodies, then quality control circles, checks of incoming material, of the final line, shipment audits and reports | 2 | years | IN-DGT-AQI",
"in-next | India, same course: may become senior technician, supervisor, manager, or instructor | 4 | posts | IN-DGT-AQI",
"us-fws | United States, federal standard for inspectors of trade work: grades 5 to 15 by three factors: situation, responsibility, skill and knowledge; situation A, simple products and simple instruments, grades 5 to 9; situation B, close tolerances and precision gauges, 8 to 12; situation C, complete complex systems, 11 to 15 | 5--15 | grades | US-OPM-INSP",
"us-judge | United States, same standard, situation B: instructions are complicated and do not always fit completely; the inspector judges parts close to the tolerance and the fit of dimensions that depend on each other | 1 | rule | US-OPM-INSP",
"us-ex | United States, same standard, examples: packing inspector grade 5 to 7, bearing inspector grade 9, painting and small arms inspectors grade 10, automotive and aircraft sheet metal inspectors grade 11, piping systems grade 13 | 7--14 | grades | US-OPM-INSP",
"us-bear | United States, same standard, bearing inspector, grade 9: inspects by eye, touch, ear and gauge; looks for heat marks, fatigue, corrosion, cracks, odd noises and vibration; measures taper, runout, clearance and roughness; checks that the instruments are calibrated; keeps control charts; works alone with little technical help | 9 | grade | US-OPM-INSP",
"us-bear-phys | United States, same example: sits, walks and stands; lifts 9 to 14 kg, at times 23; often in clean rooms with coverall, hood and gloves; fumes of solvents, burns from heated parts, cuts | 9--14 / 23 | kg | US-OPM-INSP",
"us-code | United States, same standard: an inspector's job has the same occupational code as the trade inspected; the work asks for a full knowledge of that trade | 1 | rule | US-OPM-INSP",
"us-tasks | United States, inspectors and testers: discard or reject, mark items with grade or status, measure with rulers, calipers, gauges or micrometers, tell supervisors about problems, analyse test data, compare arriving materials with the order, clean and calibrate instruments, write reports | 1 | list | US-ONET-QI",
"us-ctx | United States, same group: safety equipment every day 93; contaminants every day 69; halls without climate control every day 66; disturbing noise every day 52; standing almost all the time 41; time pressure every day 27 | 93 / 69 / 66 / 52 / 41 / 27 | % | US-ONET-QI",
"us-exact | United States, same group: exactness extremely or very important 60 + 36; teamwork extremely or very important 64 + 22; constant contact with others 57 | 96 / 86 / 57 | % | US-ONET-QI",
"us-week | United States, same group: more than 40 hours a week 51, 40 hours 49; regular schedule 74 | 51 / 49 / 74 | % | US-ONET-QI",
"us-entry | United States, same group: a new hire needs a high-school diploma in 70 % of the answers, a certificate after it in 27 % | 70 / 27 | % | US-ONET-QI",
"us-emp | United States, same group: 602,000 employees in 2025; average growth to 2035 (3 to 4 %); 66,700 openings a year | 602000 / 66700 | employees / openings | US-ONET-QI",
"uk-job | United Kingdom, quality control officer: inspects and tests products and processes, checks that standards are met, finds gaps, reports to managers; laboratory, factory, office or visits | 1 | list | UK-NCS-QC",
"uk-week | United Kingdom, same job: 37 to 42 hours a week, evenings, weekends, shifts | 37--42 | hours a week | UK-NCS-QC",
"uk-route | United Kingdom, same job: start as a quality control assistant and train on the job; or a Quality Practitioner higher apprenticeship (level 4), 1 to 2 years, with 4 or 5 GCSEs at grades 9 to 4 and A levels; or a foundation degree or degree | 1--2 | years | UK-NCS-QC",
"uk-pay | United Kingdom, same job, starter to experienced | 25000--40000 | GBP a year | UK-NCS-QC",
"uk-next | United Kingdom, same job: quality manager, consultant, research; also health and safety, project management, business analysis | 6 | posts | UK-NCS-QC",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8143 Routine inspectors and testers, full-time employee jobs, gross annual pay: P10 24,826.9; P25 28,161.1; median 34,363.9; P60 37,665.5; P75 44,009.9 | 34363.9 | GBP a year | UK-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the tenth percentile of routine inspectors and testers (qinsp:uk-ashe) | 24826.9 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the same group (qinsp:uk-ashe) | 28161.1 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (qinsp:uk-ashe) | 34363.9 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: from the sixtieth percentile of the same group to the careers service's figure for an experienced worker (qinsp:uk-pay) | 37665.5--40000 | GBP a year | UK-ASHE-T14",
]
