import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="biomedical-equipment-technician"; prefix="bioeq"; title="Biomedical equipment technician"
intro="""Pay: hospital civil service grid (France, technicien supérieur hospitalier); hospital agreement (Netherlands, group assumed); Balearic health service, specialist technician (Spain); traders' agreement of Porto (Portugal); Ebserh technical level (Brazil, assumed);
central pay matrix, level 4 (India, assumed); civil service II/c (Indonesia); Saudi class D; national wages of occupation 49-9062 (United States); NHS bands named in notices (United Kingdom).
Shared rows used: `indpay`, `elec`, `minw`, and the hospital scales read for Books 4 and 5 (`dopt`, `slt`, `nurse`, `audio`, `lpn`, `occth`, `phtech`, `arth`)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_n="First grade of the higher hospital technician, public hospitals: basic pay by the statutory waiting times, 2026, or the minimum wage where it is higher; the hospital supplement of \\eur{183} net comes on top."
fr=[(1897.35,1897.35,"month",12,2026,"S","bioeq:fr-tsh minw:fr-smic bioeq:fr-sheet nurse:fr-cti",_n,"the minimum wage, above step 1"),
(1897.35,1897.35,"month",12,2026,"S","bioeq:fr-tsh minw:fr-smic","","the minimum wage, above step 3"),
(1944.50,1944.50,"month",12,2026,"S","bioeq:fr-tsh","","step 4"),(2170.95,2170.95,"month",12,2026,"S","bioeq:fr-tsh","","step 7")]
_n="nurse:nl-periodiek bioeq:nl-place"
nl=[(3228,3463,"month",12,2026,"A","dopt:nl-fwg45 slt:nl-fwg50 "+_n,"Hospital agreement, August 2026, groups 45 and 50 assumed, a step a year; holiday allowance and year-end bonus on top.","step 0"),
(3548,3959,"month",12,2026,"A","dopt:nl-fwg45 slt:nl-fwg50 "+_n,"","step 3"),(3724,4246,"month",12,2026,"A","dopt:nl-fwg45 slt:nl-fwg50 "+_n,"","step 5"),(4158,4726,"month",12,2026,"A","dopt:nl-fwg45 slt:nl-fwg50 "+_n,"","step 10")]
es=[(27983.84,27983.84,"year","",2026,"S","audio:es-est-0 bioeq:es-sas bioeq:es-place","Specialist technician of the public health service, group C1, here the table of the Balearic Islands, with the supplements for years of service.",""),
(28400,28400,"year","",2026,"S","audio:es-est-2-3 bioeq:es-place","",""),(28400,28400,"year","",2026,"S","audio:es-est-5 bioeq:es-place","",""),(29300,29300,"year","",2026,"S","audio:es-est-10 bioeq:es-place","","")]
_p="bioeq:pt-porto elec:pt-14"
pt=[(940,1030,"month",14,2026,"A",_p,"Trade agreement of the Porto district and others, July 2026, technicians of medical electronics, by years of service; 14 payments.","assistant, or grade III under two years"),
(1065,1065,"month",14,2026,"A",_p,"","grade III, two to four years"),(1145,1145,"month",14,2026,"A",_p,"","grade III, over four years"),(1145,1246,"month",14,2026,"A",_p,"","grade III to grade II")]
br=[]
for p,k,v in zip(P4,(1,1,1.03,1.0609),(5007.89,5007.89,5158.13,5312.87)):
    R.append(f"br-est-{p} | Estimate, Brazil, {rng(p)} years: the technical level of the federal hospital company Ebserh, 40 hours (lpn:br-ebserh), taken for the equipment technician, x {k}: one grade of 3 % after every five years, as in another federal company (indpay:br-imb-step) | {v:.2f} | BRL a month | BIO-BR-EBS")
    br.append((v,v,"month",13,2026,"E",f"bioeq:br-est-{p} lpn:br-ebserh indpay:br-imb-step elec:br-13","" if br else "Technical level of the federal hospital company Ebserh, 40 hours a week, taken for the equipment technician; 3\\,\\% more after five years; 13 payments.","first level" if k==1 else "first level x yearly steps"))
x=in_matrix(4,"bioeq:in-place","Central pay matrix, level 4, with 63\\,\\% dearness allowance, taken for the technician of a central government hospital; no notice for the post was found.")
globals()["in"]=[(a,b,c,d,e,"E",g,h,i) for a,b,c,d,e,f,g,h,i in x]
id=[(v,v,"month",12,2026,"S","occth:id-2c occth:id-grade","" if i else "Civil service, grade II/c, the entry grade with a Diploma III: basic pay alone, below the minimum wage of Jakarta; allowances come on top and differ by region.","") for i,v in enumerate((2485900,2564200,2645000,2902800))]
sa=sa_w("d","a skilled technician, assumed")
_u="bioeq:us-va-pay"
us=("49-9062","medical equipment repairers",38490,47470,61660,78500,98280)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(28392,32073,"year","",2026,"S","phtech:uk-b4 occth:uk-b5 bioeq:uk-sath bioeq:uk-nca","National Health Service, England, April 2026: band 4 or 5 on entry, band 6 for senior posts.","band 4 to band 5"),
(34592,34592,"year","",2026,"S","occth:uk-b5 bioeq:uk-nca","","band 5, second step"),(39043,39043,"year","",2026,"S","occth:uk-b5 bioeq:uk-nca","","band 5, top step"),(39043,48117,"year","",2026,"S","occth:uk-b5 arth:uk-b6 bioeq:uk-place","","band 5 top to band 6 top")]
S=SS("IP-IN-7CPC")+[
("BIO-PT-BTE27","Boletim do Trabalho e Emprego 27/2026, agreement between the Porto traders' association and others and CESP","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte27_2026.pdf"),
("BIO-FR-MIN","Ministry of Health (France), job sheet Technicien(ne) biomédical, 7 April 2026","https://sante.gouv.fr/technicienne-biomedical"),
("BIO-FR-TSH","RDV Emploi Public, grid of the technicien supérieur hospitalier de 2e classe (secondary copy of the statutory grid)","https://rdvemploipublic.fr/grilles-indiciaires/hospitaliere/technicien-superieur-hospitalier-tsh/technicien-superieur-hospitalier-de-2eme-classe"),
("BIO-NL-DELT","Deltion College, brochure Technicus Engineering / Medisch Technicus, December 2026","https://www.deltion.nl/brochure/download/393"),
("BIO-ES-RD838","Real Decreto 838/2015, Técnico Superior en Electromedicina Clínica","https://www.boe.es/eli/es/rd/2015/09/21/838"),
("BIO-ES-SAS","Servicio Andaluz de Salud, call for a temporary Técnico/a Especialista en Electromedicina, Málaga, June 2026","https://www.sspa.juntadeandalucia.es/servicioandaluzdesalud/ooe_file/391872/82474/101450"),
("BIO-BR-IFB","Instituto Federal de Brasília, course plan Técnico em Equipamentos Biomédicos, 2018","https://www.ifb.edu.br/attachments/article/8347/PPC%20Reformulado%20-%20TEB%20-%20Final%20-%202018%20-%20Timbrado.pdf"),
("BIO-BR-EBS","HU Brasil (Ebserh), pay structure from October 2026 (as read for `lpn`)","https://www.gov.br/hubrasil/pt-br/acesso-a-informacao/agentes-publicos/legislacao-e-normas-de-gestao-de-pessoas/carreira/plano-de-cargos-carreiras-e-salarios-07.2026"),
("BIO-IN-DGT","Directorate General of Training, curriculum of the Technician Medical Electronics trade","https://www.dgt.gov.in/sites/default/files/2026-09/Technician_Medical_Electronics_CTS3.0_NSQF-4.pdf"),
("BIO-ID-PMK65","Ministry of Health (Indonesia), regulation 65 of 2016, standard of the service of the elektromedis","https://jdih.kemkes.go.id/storage/documents/pdfs/2016permenkes065.pdf"),
("BIO-ID-D3","Ministry of Health (Indonesia), curriculum of the Diploma III in Teknologi Elektro-medis, 2017","https://repositori-ditjen-nakes.kemkes.go.id/50/1/Diploma-3-TEM_2017.pdf"),
("BIO-US-VA","USAJOBS, Department of Veterans Affairs, Biomedical Equipment Support Specialist, Spokane, 2026","https://www.usajobs.gov/job/878901900"),
("BIO-US-ONET","O*NET OnLine, Medical Equipment Repairers 49-9062.00","https://www.onetonline.org/link/details/49-9062.00"),
("BIO-UK-SATH","NHS Jobs, notice C9223-26-0374, Shrewsbury and Telford Hospital, medical equipment technologist, 2026","https://www.jobs.nhs.uk/candidate/jobadvert/C9223-26-0374"),
("BIO-UK-BARTS","NHS Jobs, notice C9259-26-0339, Barts Health, medical equipment, 2026","https://www.jobs.nhs.uk/candidate/jobadvert/C9259-26-0339"),
("BIO-UK-NCA","NHS Jobs, notice C9236-26-0412, Northern Care Alliance, biomedical engineer, 2026","https://www.jobs.nhs.uk/candidate/jobadvert/C9236-26-0412"),
("BIO-UK-NCS","National Careers Service, Clinical engineer","https://nationalcareers.service.gov.uk/job-profiles/clinical-engineer"),
]
R+=[
"fr-sheet | France, hospital job sheet of the ministry: maintenance, upkeep and installation of biomedical devices, may work on medical gas networks; corps of the higher hospital technicians; works with the wards, suppliers, technical, logistic and finance services, the officer for device incidents, radiation protection | 1 | post | BIO-FR-MIN",
"fr-study | France, same sheet: two or three years after the baccalaureate in biomedical technology, electronics, electrotechnics, industrial computing or physical measurement; also the title TSIBH and a vocational bachelor | 2--3 | years | BIO-FR-MIN",
"fr-trend | France, same sheet, change: simple devices (sterilisation, operating theatre, beds, patient lifts and scales) move away from the technicians' hands; more imaging and biomedical computing; technical English, written and spoken; equipment is put on the network | 1 | trend | BIO-FR-MIN",
"fr-work | France, same sheet, tasks: buying in the field, advice and training of users, checks, repairs, procedures, maintenance software whose data the technician answers for | 6 | tasks | BIO-FR-MIN",
"fr-next | France, same sheet, moves: head of biomedical maintenance, adviser in biomedical engineering, head of electrical or automation maintenance | 3 | moves | BIO-FR-MIN",
"fr-tsh | France, higher hospital technician, 2nd class, gross a month by step (waiting time): 1 1,850.97 (1 year); 2 1,855.89 (1); 3 1,890.35 (2); 4 1,944.50 (2); 5 1,998.65 (2); 6 2,072.49 (2); 7 2,170.95 (3); 12 2,653.38 | 1850.97--2653.38 | EUR a month | BIO-FR-TSH",
"nl-place | Netherlands, hospital agreement: the medical technician placed in groups 45 to 50, assumed by this book | 45--50 | groups | BIO-NL-DELT",
"nl-delt | Netherlands, medical technician at Deltion College, mbo level 4: four years, five days a week at school, placements of ten weeks in the first and second years and twenty in the third and fourth; how the body works, use and design of devices, adapting them, advice on buying, the whole life of a device | 4 | years | BIO-NL-DELT",
"nl-cost | Netherlands, same brochure: fees 1,554 euros for 2027-2028, books about 500, material and examination of the medical technology certificate about 850; three hospitals pay the last sum back after a year of work with them | 1554 / 500 / 850 | EUR | BIO-NL-DELT",
"nl-entry | Netherlands, same brochure: vmbo diploma, transfer to the fourth year of havo or vwo, or an mbo diploma of level 2 or 3; may go on to universities of applied sciences; work in a hospital or with a maker of medical or care technology; starts only with enough participants | 1 | rule | BIO-NL-DELT",
"es-title | Spain, Técnico Superior en Electromedicina Clínica, 2,000 hours: manages, installs and maintains clinical equipment; writes purchase plans, start-up tests, preventive maintenance; keeps usable parts of old devices; works in public and private health centres and for makers and distributors | 2000 | hours | BIO-ES-RD838",
"es-jobs | Spain, same decree, jobs: installer and repairer, team leader, coordinator, applications specialist, product specialist, technical adviser; on one's own account or employed | 6 | jobs | BIO-ES-RD838",
"es-trend | Spain, same decree, outlook: more management and planning, telemedicine, European safety rules, an ageing society | 4 | trends | BIO-ES-RD838",
"es-sas | Spain, Andalusian health service, June 2026, specialist technician in electromedicine, temporary post in Málaga: that title; or another higher electronics title with a level 3 certificate; or at least three years of the work | 3 | ways | BIO-ES-SAS",
"es-place | Spain: the Balearic pay table (specialist technician, C1) taken for the same kind of post in the regional health services, assumed by this book | 1 | table | BIO-ES-SAS",
"pt-porto | Portugal, traders' agreement of Porto, 2026, pay table B, technicians of electromedicine and medical electronics, a month: trainee 930; assistant 940 (at most 12 months); grade III under two years 1,030, two to four 1,065, over four 1,145; grade II 1,246; grade I 1,351; head of the workshop 1,445 | 930--1445 | EUR a month | BIO-PT-BTE27",
"pt-porto2 | Portugal, same agreement, definitions: the assistant repairs electrical faults and exchanges parts; grade III repairs and calibrates physiotherapy equipment; grade II also tests and adjusts equipment for recovery and electrocardiograms, and may teach | 3 | grades | BIO-PT-BTE27",
"br-ifb | Brazil, Instituto Federal de Brasília, technician in biomedical equipment: 1,250 hours, three half-years, in the evening, after secondary school; places drawn by lot; 22.73 applicants for a place, the most wanted of its evening-type technical courses; about six technical schools in the country offer the course | 1250 / 22.73 | hours / applicants a place | BIO-BR-IFB",
"br-work | Brazil, same plan, duties: prepare and start equipment, work orders, estimates, reports, spare parts, calibration certificates, training of teams; oximeters, monitors, incubators, X-ray sets, laboratory analysers | 7 | duties | BIO-BR-IFB",
"br-hist | Brazil, same plan: in the 1990s a ministry estimated that 20 to 40 % of the medical equipment stood idle for want of repair, parts, supplies or installation; the state then paid for technician courses; hospitals need at least two technicians so that one checks the work of the other | 20--40 | % of equipment | BIO-BR-IFB",
"in-dgt | India, ITI trade Technician Medical Electronics: two years; 24 places a unit; entry after class 10 with science and mathematics; 150 hours in a firm or project | 2 / 24 | years / places | BIO-IN-DGT",
"in-dgt2 | India, same trade: circuits, amplifiers, then power supplies, hospital wiring, cameras, the intensive care unit and its calibration, dental chairs and dental X-ray, imaging; ECG, ventilators, defibrillators, dialysis; safety tests; helps the biomedical engineer | 2 | years | BIO-IN-DGT",
"in-place | India: level 4 of the pay matrix taken for the medical equipment technician of a central government hospital, assumed by this book; no notice for the post was found | 4 | level | IP-IN-7CPC",
"id-std | Indonesia, elektromedis service standard: plans, installs, tests, calibrates, maintains, repairs, gives technical advice; works in hospitals, test institutes, makers and distributors; the head of the service holds a registration (STR-E) and a practice permit (SIP-E); devices must be tested or calibrated at regular times | 1 | standard | BIO-ID-PMK65",
"id-d3 | Indonesia, Diploma III in electro-medical technology, a curriculum of the Ministry of Health | 1 | diploma | BIO-ID-D3",
"us-va | United States, Department of Veterans Affairs, biomedical equipment support specialist: from the choice of a device to its disposal; imaging, life support, dialysis, monitoring; incoming inspection, repairs, networks and their security, recalls and safety alerts, training of staff; patient simulators, electrical safety analysers | 1 | notice | BIO-US-VA",
"us-va-entry | United States, same notice, ways in: associate degree in biomedical technology, a military training programme, or a certificate in the field; Monday to Friday, 7:30 to 4; travel up to 25 % of the time | 25 | % travel | BIO-US-VA",
"us-va-pay | United States, same notice, a year: GS-5 40,948; GS-7 53,033; GS-9 64,870; GS-11 78,487 to 102,039 | 40948--102039 | USD a year | BIO-US-VA",
"us-steps | United States, GS-11 at Spokane, ten equal steps between 78,487 and 102,039 (2,617 each): step 3, 83,721; step 6, 91,571 | 83721 / 91571 | USD a year | BIO-US-VA",
"us-ctx | United States, medical equipment repairers: exactness extremely important 73 %; constant contact with others 64 %; teamwork extremely important 62 %; in a vehicle every day 45 %; time pressure every day 34 %; error extremely serious 35 %, serious 25 %; irregular schedule 43 %; 40 hours 62 %, more 28 %; hazardous conditions every week 33 %, every day 23 %; not automated 48 %; heated or cooled rooms every day 88 % | 73 / 64 / 62 / 45 / 34 / 35 / 43 / 62 / 48 / 88 | % of answers | BIO-US-ONET",
"us-tasks | United States, same group: test and calibrate; preventive maintenance; find faults; keep records; replace defective parts such as motors; check that equipment is used properly | 6 | tasks | BIO-US-ONET",
"us-edu | United States, same group, asked of a new hire: two-year degree 39 %, high-school diploma 35 % | 39 / 35 | % of answers | BIO-US-ONET",
"us-emp | United States, same group: 71,800 employees in 2025; growth of 7 % or more to 2035; 8,200 openings a year | 71800 / 8200 | employees / openings | BIO-US-ONET",
"uk-sath | United Kingdom, Shrewsbury and Telford Hospital, band 4, 28,392 to 31,157 pounds: checks, repairs and looks after equipment of hospitals and clinics, records, spare parts, training; the department also serves three kidney units and dialysis patients at home | 28392--31157 | GBP a year | BIO-UK-SATH",
"uk-barts | United Kingdom, Barts Health, London, band 5, 37,259 to 45,356 pounds with London weighting: rotation between sites, planned maintenance, repair, calibration, acceptance tests, work on the wards, equipment library, seven-day system; degree or equivalent experience, voluntary register of clinical technologists; courses by makers | 37259--45356 | GBP a year | BIO-UK-BARTS",
"uk-nca | United Kingdom, Northern Care Alliance, band 5, 32,073 to 39,043 pounds: higher national certificate in electronics; with little experience a start in band 4 with a plan to reach band 5; drives to community sites; helps to investigate incidents and recalls | 32073--39043 | GBP a year | BIO-UK-NCA",
"uk-place | United Kingdom: a senior post in band 6 at ten years, assumed by this book | 6 | band | BIO-UK-NCA",
"uk-ncs | United Kingdom, clinical engineer: 26,000 to 75,000 pounds; three-year NHS training programme for people without a degree, employed while they study, 5 GCSEs and 2 A levels; technologists already in the NHS may apply; degree apprenticeship; engineers register with the health professions council | 26000--75000 | GBP a year | BIO-UK-NCS",
]
