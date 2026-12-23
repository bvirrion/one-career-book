import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="watchmaker"; prefix="wtchm"; title="Watchmaker"
intro="""Pay: jewellery and watch agreement BJOH (France); gold and silver trade agreement, taken as the nearest (Netherlands); Madrid metal agreement, which names watches (Spain); traders' agreement of Porto, watch repairers (Portugal); jewellery and watch convention of Minas Gerais (Brazil);
one employer's notice (India); Jakarta minimum wage; Saudi class B (assumed); BLS percentiles 49-9064 (United States); ASHE 5224 (United Kingdom).
Shared rows used: `indpay`, `elec`, `minw`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="wtchm:fr-bjoh wtchm:fr-place"
fr=('634D','skilled mechanics who maintain and repair equipment outside industry','Horloger réparateur; Micromécanicien')  # 2026-12-23: survey band (notes, Stint 11)
_h="the gold and silver trade agreement, taken as the nearest"
nl=[(2914,2914,"month",12,2026,"E","wtchm:nl-gz wtchm:nl-place","Agreement of the gold and silver trade, March 2026, taken as the nearest because no agreement for watch repair was found; group D, then E and F.",_h+", group D, year 0"),
(2973,2996,"month",12,2026,"E","wtchm:nl-gz wtchm:nl-place","",_h+", group D, years 2 and 3"),(3263,3263,"month",12,2026,"E","wtchm:nl-gz wtchm:nl-place","",_h+", group E, year 5"),(3651,3651,"month",12,2026,"E","wtchm:nl-gz wtchm:nl-place","",_h+", group F, top step")]
es=es_met([(6,6),(5,5),(5,5),(4,4)],"wtchm:es-place wtchm:es-scope")
_p="wtchm:pt-porto elec:pt-14"
pt=[(960,990,"month",14,2026,"A",_p,"Trade agreement of the Porto district and others, July 2026, repairers of watches; the classes for the years are assumed; 14 payments.","level VII to VI, before and in the third class"),
(1010,1010,"month",14,2026,"A",_p,"","level V, second class"),(1060,1060,"month",14,2026,"A",_p,"","level IV, first class"),(1090,1090,"month",14,2026,"A",_p,"","level III, specialised")]
_b="wtchm:br-mg elec:br-13"
br=[(1621,1783,"month",13,2026,"A",_b+" minw:br-sm","Convention for jewellery and watches in Minas Gerais, March 2026: the floor after one year in the firm; before that, at least the national minimum wage; 13 payments.","minimum wage to floor"),(1783,1783,"month",13,2026,"A",_b,"","floor after one year")]
for p,k in (("5",1.03),("10",1.0609)):
    v=round(1783*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {p} years: the floor of the convention (wtchm:br-mg) raised by one grade of 3 % for every five years, as in a federal company (indpay:br-imb-step): 1,783 x {k} | {v:.2f} | BRL a month | WT-BR-MG")
    br.append((v,v,"month",13,2026,"E",f"wtchm:br-est-{p} {_b} indpay:br-imb-step","","the floor raised by 3\\,\\% every five years"))
_i="wtchm:in-titan"
R.append("in-est-10 | Estimate, India, 10 years: the top of the range of the notice (wtchm:in-titan) raised by 3 % a year for five years (indpay:in-bhel): 22,000 x 1.03^5 | 25504 | INR a month | WT-IN-NSDC")
globals()["in"]=[(18000,18000,"month",12,2026,"E",_i,"One notice of a large watch company on the public skills portal, May 2026, for zero to six years of experience, cost to the employer.","bottom of the range of one notice"),
(18000,22000,"month",12,2026,"E",_i,"","range of one notice"),(22000,22000,"month",12,2026,"E",_i,"","top of the range of one notice"),(25504,25504,"month",12,2026,"E","wtchm:in-est-10 wtchm:in-titan indpay:in-bhel","","top of the range raised by 3\\,\\% a year")]
id=id_min()
sa=[(a,b,c,d,e,"E",g+" wtchm:sa-place",("Basic pay of a Saudi government wage earner of class B, taken because no pay for watchmakers was found; other nationals are paid by contract." if not k else ""),"class B of the public scale, assumed") for k,(a,b,c,d,e,f,g,h,i) in enumerate(sa_w("b","assumed"))]
us=("49-9064","Watch and Clock Repairers",34240,47650,67230,91490,109990)
uk=("5224","precision instrument makers and repairers")
S=SS("IP-ES-MET")+[
("WT-SA-WAGE","HRSD, regulation of the government wage earners' item (basic pay scale, classes A to D), file of November 2025",'https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf'),
("WT-FR-CIDJ","CIDJ, Horloger / Horlogère","https://www.cidj.com/s-orienter/metiers/horloger-horlogere"),
("WT-FR-BJOH","BJOH branch, agreement of 9 June 2026 on minimum pay","https://cfdt-fgmm.fr/wp-content/uploads/BJO-Accord-Salaire-090626.pdf"),
("WT-FR-CAP","Éducation nationale, reference document of the CAP Horlogerie","https://referentiels-professionnels.eduscol.education.fr/b232/b232c3.pdf"),
("WT-FR-AFPA","Afpa, Horloger","https://www.afpa.fr/formation-qualifiante/horloger"),
("WT-FR-RNCP","France compétences, RNCP 39179, Titre professionnel Horloger","https://www.francecompetences.fr/recherche/rncp/39179/"),
("WT-NL-SBB","SBB, Arbeidsmarktverkenning ten behoeve van de Uurwerktechniek, 2022","https://www.s-bb.nl/media/o3vf2vcx/arbeidsmarktrapport-uurwerktechniek-2022.pdf"),
("WT-NL-ZAD","Zadkine, Vakschool Schoonhoven, Uurwerktechnisch restauratiespecialist, mbo level 4","https://www.zadkine.nl/opleidingen/vakschool-schoonhoven/uurwerktechnisch-restauratiespecialist-bol"),
("WT-NL-GZ","FNV, Cao Goud- en zilvernijverheid, 1 February 2026 to 31 January 2028","https://www.fnv.nl/getmedia/2f6f7339-1617-4d99-a040-d54b771d0c52/527-metaal-en-techniek-goud-en-zilvernijverheid-cao-01-02-2026-tm-31-01-2028-v20112026.pdf?ext=.pdf"),
("WT-ES-CERT","Real Decreto 985/2013, certificates of the crafts family, Annex II (ARTB0112)","https://www.boe.es/boe/dias/2014/02/14/pdfs/BOE-A-2014-1583.pdf"),
("WT-ES-MAD","Metal agreement of the Madrid region 2024--2026, text (CCOO)","https://industriamadrid.ccoo.es/b34c5d01f7fa698f10d310fa1d4b04fa000060.pdf"),
("WT-PT-CPL","Casa Pia de Lisboa, notice of 2025/2026, teachers of technical subjects","https://casapia.pt/wp-content/uploads/2025/07/AvisoAbertura_Con_FDC_2025_2026.pdf"),
("WT-PT-BTE27","Boletim do Trabalho e Emprego 27/2026, agreement between the Porto traders' association and others and CESP","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte27_2026.pdf"),
("WT-BR-MG","Sindijoias MG and SINTRAJÓIAS MG, Convenção Coletiva de Trabalho 2026/2027","https://sindijoiasajomig.com.br/wp-content/uploads/2026/03/CCT-2026-2027-devidamente-assinada.pdf"),
("WT-IN-NSDC","NSDC JobX (National Skill Development Corporation), job 76394, technician, May 2026","https://nsdcjobx.com/homejob_view?id=76394"),
("WT-IN-CTS","Directorate General of Training, list of the trades of the Craftsmen Training Scheme","https://www.dgt.gov.in/en/cts-details"),
("WT-US-ONET","O*NET OnLine, Watch and Clock Repairers 49-9064.00","https://www.onetonline.org/link/details/49-9064.00"),
("ONET-W-WT","O*NET OnLine, local wages 49-9064, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/49-9064.00"),
("WT-US-NSC","North Seattle College, Watch Technology Institute","https://www.northseattle.edu/programs/watch-technology-institute"),
("WT-US-CB","Career Bridge, Washington State, Watch Technology certificate","https://careerbridge.wa.gov/learn/program/1585"),
("WT-UK-SE","Skills England, apprenticeship standard ST0395 Watchmaker","https://skillsengland.education.gov.uk/apprenticeships/st0395-v1-2"),
("WT-UK-NCS","National Careers Service, Watch or clock repairer","https://nationalcareers.service.gov.uk/job-profiles/watch-or-clock-repairer"),
]
R+=[
"fr-bjoh | France, jewellery and watch branch, minimum pay for 151.67 hours a month from 1 July 2026: level 2, 2,030 / 2,071 / 2,111 / 2,174; level 3, 2,205 / 2,269 / 2,402 / 2,575; level 4, 2,632 to 3,060 | 2030--2575 | EUR a month | WT-FR-BJOH",
"fr-place | France, BJOH agreement: the watchmaker placed at level 2 on entry, level 3 from five years, assumed by this book | 2--3 | levels | WT-FR-BJOH",
"fr-job | France, watchmaker: finds and explains faults, cleans, replaces or solders parts, changes circuits, tests water resistance; strong magnifiers, very fine tweezers; mostly alone, seated at the bench, in a room as free of dust as possible, artificial light; regular hours with busy seasons; travels for public clocks and clocks in houses; own business, jeweller, or quick-repair shop in a shopping centre | 1 | statement | WT-FR-CIDJ",
"fr-next | France, same page: with experience watch technician, head of a workshop or of after-sales service; old and collectors' models; own shop | 4 | moves | WT-FR-CIDJ",
"fr-cap | France, CAP Horlogerie: skilled worker for watches and common clocks, not complicated watches; brand workshops, technical service stations, watch and jewellery shops; repairs, casing, machining of parts, receives customers and explains the bill; works on the tasks alone under a technical head | 1 | certificate | WT-FR-CAP",
"fr-afpa | France, professional title Horloger at Afpa: about seven months, 945 hours, and four weeks in a firm; 14 weeks on simple mechanical and quartz watches, 7 on complicated ones; 13,283 euros, can be funded; entry with the level of the last school years, a watch or mechanics certificate, or experience | 945 / 13283 | hours / EUR | WT-FR-AFPA",
"fr-rncp | France, the title: watches of low price, mostly quartz, and of high price; estimate, diagnosis, repair; shop workshop with customers, after-sales centre of a brand, where the watchmaker may do only a part of the watch, or assembly of new watches in a manufacture; brands authorise watchmakers for their own models | 3 | places | WT-FR-RNCP",
"nl-sbb | Netherlands, survey of 2022: 314 firms, 328 ten years earlier; 2.28 people a firm, the owner included; 580 full-time posts in all, 427 in 2012; 62 % of the owners are 55 or older; 49 % of the employees are women; 48 % work part time | 314 / 580 / 62 / 49 / 48 | firms / posts / % | WT-NL-SBB",
"nl-parts | Netherlands, same survey: brands refuse to deliver parts to independent repairers; a small problem for 36 % and a great one for 29 % of the firms, and 50 % expect a great one; 46 % are ready to train for a certificate of a brand | 36 / 29 / 50 / 46 | % of firms | WT-NL-SBB",
"nl-jobs | Netherlands, same survey: 64 % call the chance of work after the course good or very good; vacancies often take one to three months, or up to six, to fill; 54 % never hire people straight from school; the usual first post is that of a beginning repairer | 64 / 54 | % of firms | WT-NL-SBB",
"nl-advice | Netherlands, same survey, experts: the job is much repairing, with targets and quality goals; for large clocks employed posts are rare and most start their own firm soon; parts are ever harder to find, and some have to be made | 3 | statements | WT-NL-SBB",
"nl-zad | Netherlands, watch technology and restoration at Zadkine in Schoonhoven, mbo level 4: four years at school with placements in the third and fourth years; after two years a choice: luxury watches, restoration, or design; turning, milling, filing; quotations and customers; certificates of brands; visits to a brand in Geneva or a museum in Neuchâtel; entry with vmbo or a pass to the fourth year of havo or vwo; the only school for the trade in the country in 2022 | 4 | years | WT-NL-ZAD",
"nl-gz | Netherlands, gold and silver trade agreement, table of 1 March 2026, a month: D 2,914 at year 0, 2,973 at 2, 2,996 at 3; E 3,263 at 5; F 3,651 at 7 | 2914--3651 | EUR a month | WT-NL-GZ",
"nl-place | Netherlands: the watchmaker placed in the gold and silver trade agreement, group D, then E from five and F at ten years, assumed by this book; the text does not name watch repair | D--F | groups | WT-NL-GZ",
"es-cert | Spain, certificate Reposición, montaje y mantenimiento de elementos de relojería fina, level 2: 550 hours; quartz, electronic and hybrid watches; works in shops and workshops under a head or on one's own account | 550 | hours | WT-ES-CERT",
"es-scope | Spain, Madrid metal agreement: covers jewellery and watches | 1 | scope | WT-ES-MAD",
"es-place | Spain, Madrid metal agreement: group 6 on entry, 5 from two years, 4 at ten, assumed by this book | 6--4 | groups | IP-ES-MET",
"pt-cpl | Portugal, Casa Pia de Lisboa: vocational course for watch technicians in the school year 2025/2026 | 1 | course | WT-PT-CPL",
"pt-porto | Portugal, traders' agreement of Porto, 2026, watch repairers: specialised (level III) 1,090; first class 1,060; second class 1,010; third class 990; before that 960 | 960--1090 | EUR a month | WT-PT-BTE27",
"pt-porto2 | Portugal, same agreement: adjusts, repairs and regulates the parts of a watch, makes some of them, such as balance staffs, cleans and oils; a watchmaker may ask at any time for an examination to rise a class, and then stays in it for at least twelve months | 12 | months | WT-PT-BTE27",
"br-mg | Brazil, Minas Gerais, convention of the makers of jewellery and watches and their workers, from March 2026: floor 1,783 reais a month, not for beginners with less than a year in the firm | 1783 | BRL a month | WT-BR-MG",
"in-titan | India, notice of the watch company Titan for a technician near Delhi (Sonipat), 2026: 18,000 to 22,000 rupees a month, cost to the employer; zero to six years of experience; industrial training certificate in any trade; day work; mechanical and quartz watches, batteries, straps, crowns, glass, water resistance test, records | 18000--22000 | INR a month | WT-IN-NSDC",
"in-cts | India: no trade for watches in the present list of the national scheme for industrial training institutes | 0 | trades | WT-IN-CTS",
"sa-place | Saudi Arabia: class B of the public wage scale taken for the watchmaker, assumed by this book; no pay or course for the trade was found in the searches made | B | class | WT-SA-WAGE",
"us-ctx | United States, watch and clock repairers: hands in use all the time 100 %; heated or cooled rooms 100 %; exactness extremely important 86 %; seated almost all the time 69 %; time pressure every day 22 %; regular schedule 87 %; more than 40 hours a week 47 %, 40 hours 40 %; not automated at all 95 %; dust or fumes every week 60 % | 100 / 86 / 69 / 22 / 87 / 47 / 95 | % of answers | WT-US-ONET",
"us-tasks | United States, same group: take watches apart and look for worn, bent or rusty parts under a loupe; clean them in ultrasonic machines; adjust the timing with a rate recorder; demagnetise; batteries; records; order supplies; make parts on a small lathe | 8 | tasks | WT-US-ONET",
"us-emp | United States, same group: 1,400 employees in 2025; little or no change to 2035; 100 openings a year | 1400 / 100 | employees / openings | WT-US-ONET",
"us-nsc | United States, North Seattle College: two years full time, 3,000 hours, with the support of Rolex; certificate or associate degree; one new class every autumn, more applications than places, a personal statement; micromechanics, lathe, escapements, hairsprings, precision timing; the college sees a shortage of watchmakers; service centres are mostly in large cities | 3000 | hours | WT-US-NSC",
"us-cb | United States, same programme: tuition 20,925 dollars, books and supplies 6,500; no school diploma named as a condition; programmes of this type: 93 % employed, median 57,000 dollars a year | 20925 / 6500 / 57000 | USD | WT-US-CB",
"uk-se | England, apprenticeship Watchmaker, level 3, 24 months before the assessment: quartz and mechanical watches, worn parts, casing, test of water resistance; with a jeweller, a service company or a brand; later chronographs, restoration, making watches | 24 | months | WT-UK-SE",
"uk-ncs | United Kingdom, watch or clock repairer: 21,000 pounds for a starter, 30,000 with experience; 42 to 44 hours a week; courses of training bodies, a foundation degree in clocks, 5 GCSEs useful for the apprenticeship; on the day of reading no apprenticeship was offered in England | 21000--30000 | GBP a year | WT-UK-NCS",
"uk-ncs2 | United Kingdom, same page, next steps: manage a workshop or a shop, own business, luxury brands, museums, valuer for an auction house | 5 | moves | WT-UK-NCS",
]
