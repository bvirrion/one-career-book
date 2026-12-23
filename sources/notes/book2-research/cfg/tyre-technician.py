import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="tyre-technician"; prefix="tyret"; title="Tyre technician"
intro="""Pay: agreement of the car trade, October 2026, which places the tyre operator (France); agreement of the tyre and wheel trade, July 2026, with the job handbook that places the tyre fitter (Netherlands); vehicle workshops of Navarra, 2025 (Spain); fuel and tyre-service agreement of Madeira, 2026, which names the tyre fitter (Portugal); town notice in Goiás (Brazil); legal minimum of the automobile workshops of Puducherry, which name the tyreman (India); sectoral minimum of Tangerang for the tyre industry (Indonesia); Saudi class B; 49-3093 (United States); legal minimum and ASHE 8145 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('682A','unskilled metalworkers, locksmiths and repairers in mechanics','Mécanicien (transport routier, réparation automobile), unskilled; tyre fitters are not named apart')  # 2026-12-23: survey band (notes, Stint 11)
def _nl(a,b): return round(a*12.96),round(b*12.96)
_n="tyret:nl-tab tyret:nl-hol tyret:nl-grp"
nl=[_nl(2502.40,2502.40)+("year","",2026,"A",_n,"Agreement of the tyre and wheel trade, table of July 2026, 38 hours a week, with 8\\,\\% holiday pay; the groups for the years are assumed.","group A, start"),
_nl(2636.36,2681.86)+("year","",2026,"A",_n,"","group B, after 2 and 3 years"),
_nl(2823.76,2823.76)+("year","",2026,"A",_n,"","group C, after 5 years"),
_nl(2953.03,3154.51)+("year","",2026,"A",_n,"","last steps of groups C and D")]
es=es_nav("sss3")
_p="tyret:pt-mad elec:pt-14"
pt=[(980,980,"month",14,2026,"A",_p,"Agreement of the fuel and tyre-service trade of Madeira, January 2026, which names the tyre fitter; the mainland was not found; 14 payments.","apprentice"),(990,990,"month",14,2026,"A",_p,"","tyre fitter"),(1027,1027,"month",14,2026,"A",_p,"","specialised tyre fitter"),(1027,1037,"month",14,2026,"A",_p,"","from specialised fitter to foreman")]
br=br_sma(prefix,R,3200,"a tyre repairer")
globals()["in"]=in_py(prefix,R,14316,14701,"helper","tyreman")
id=id_veh(prefix,R,5480396.78,"veh:id-tyre","Sectoral minimum wage of 2026 for the tyre industry and retreading in the city of Tangerang, near Jakarta; tyre shops elsewhere fall under lower minimum wages.","VH-ID-BAN")
sa=sa_w("b","a craftsman, assumed")
us=("49-3093","tire repairers and changers",30010,34690,37710,45300,50230)
uk=[(24784.5,24784.5,"year","",2026,"E","tyret:uk-est-0 indpay:uk-floor","The legal minimum at entry, then the survey of full-time pay of 2025.","the legal minimum for a full-time year"),
(26880,26880,"year","",2025,"E","tyret:uk-est-2-3 tyret:uk-ashe","","the first quartile of tyre, exhaust and windscreen fitters"),
(28690,28690,"year","",2025,"E","tyret:uk-est-5 tyret:uk-ashe","","half-way from that quartile to the median"),
(30500,30500,"year","",2025,"E","tyret:uk-est-10 tyret:uk-ashe","","the median")]
S=SS("VH-FR-SAL","VH-UK-WHL","VH-UK-TYR","VH-BR-SMA","VH-IN-PY","VH-ID-BAN","UK-ASHE-T14")+[
("TY-NL-CAO","FNV, agreement of the tyre and wheel trade (Banden- en wielenbranche), 1 June 2025 to 31 March 2027, version of 10 March 2026","https://www.fnv.nl/getmedia/77844e03-453a-4e41-a2a3-f2f6883e0555/921-banden-en-wielenbranche-cao-01-06-2025-tm-31-03-2027-v10032026.pdf?ext=.pdf"),
("TY-PT-MAD","Madeira, agreement of fuel stations, tyre-service stations, car parks and washing, 2026","https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/CCT_COMBUST%C3%8DVEIS_2026.pdf"),
("TY-FR-42847","France compétences, RNCP42847, Opérateur spécialiste maintenance pneumatiques VI","https://www.francecompetences.fr/recherche/rncp/42847/"),
("TY-FR-ANFA","ANFA, RNQSA, sheet A.6.3, Opérateur spécialiste service rapide","https://www.anfa-auto.fr/sites/default/files/fiches/rnqsa/2025-07/A-6-3-Operateur-specialiste-service-rapide.pdf"),
("TY-BR-FIC","Ministry of Education, Brazil, Guia Pronatec de Cursos FIC, 3rd edition","https://portal2015.iff.edu.br/reitoria/arquivo/arquivos-2016/guia-pronatec-de-cursos-fic-3a-edicao-portaria-mec-899-2013.pdf"),
("TY-UK-NCS","National Careers Service, Motor vehicle fitter (fast fit technician)","https://nationalcareers.service.gov.uk/job-profiles/motor-vehicle-fitter"),
("TY-US-ONET","O*NET OnLine, Tire Repairers and Changers 49-3093.00","https://www.onetonline.org/link/details/49-3093.00"),
]
R+=[
"nl-tab | Netherlands, tyre and wheel trade, monthly pay from July 2026, 38 hours a week: group A 2,502.40 at the start; B 2,636.36 after 2 years, 2,681.86 after 3; C 2,609.66 at the start, 2,823.76 after 5 years, 2,953.03 at the last step; D 2,686.55 at the start, 3,154.51 at the last step | 2502.40--3154.51 | EUR a month | TY-NL-CAO",
"nl-hol | Netherlands, same agreement: holiday pay of 8 % of the wages paid | 8 | % | TY-NL-CAO",
"nl-grp | Netherlands, same agreement, job handbook: assistant wheel technician group A; basic technician for car tyres B; all-round technician C; specialist, and tyre fitter for heavy vehicles, D | A--D | groups | TY-NL-CAO",
"nl-load | Netherlands, same handbook: tyre fitters for cars handle some 5 to 15 kg up to about 60 times a day in the seasonal peaks; those for heavy vehicles 5 to 60 kg about 20 times a day, also outdoors | 5--60 | kg | TY-NL-CAO",
"nl-tasks | Netherlands, same handbook: balancing, cleaning hubs and rims, wheel alignment, repairs, final check with a test drive if needed, sensors for tyre pressure replaced and programmed, steering sensors reset; noting the state of the vehicle and advising the customer | 7 | tasks | TY-NL-CAO",
"nl-adv | Netherlands, same handbook, basic technician: carries out repairs on tyres and, as an expert, looks further than the question of the customer | 1 | rule | TY-NL-CAO",
"nl-heavy | Netherlands, same handbook, fitter for heavy vehicles: work in the shop and at the customer's site, breakdown service as well; loads the mobile unit, makes the place safe, checks as many of the vehicles present as possible; advises on regrooving by distance driven and wear | 5 | tasks | TY-NL-CAO",
"pt-mad | Portugal, Madeira, pay from January 2026, a month: foreman 1,037.00; specialised tyre fitter 1,027.00; tyre fitter 990.00; apprentice 980.00 | 980--1037 | EUR a month | TY-PT-MAD",
"nl-top | Netherlands, group D less group B at the last step, a month: 3,154.51 less 2,814.46 | 340.05 | EUR a month | TY-NL-CAO",
"pt-app | Portugal, Madeira, same agreement: apprentice up to two years, apprentice with more than two years, tyre fitter, specialised tyre fitter | 2 | years | TY-PT-MAD",
"br-tyre | Brazil, federal guide of short courses, tyre repairer, aligner and balancer: 160 hours, primary education completed; mounting and removing, alignment, regrooving, cold and hot repairs, inner tubes, balancing, help to vehicles on the road | 160 | hours | TY-BR-FIC",
"br-req | Brazil, São Miguel do Araguaia, notice of 2026: the tyre repairer needs a qualification course for the trade | 1 | rule | VH-BR-SMA",
"fr-vi | France, certificate for tyres of lorries, farm and building machines: mounting, balancing, regrooving, rotating; pressure; wheel geometry; connected tyres; sorting of used tyres; breakdown jobs done alone; reports on the state of a fleet's tyres; a level 3 vehicle certificate is advised before it; tyres of lorries are left to specialists because of their technical demands | 9 | tasks | TY-FR-42847",
"fr-sr | France, car trade, fast-service operator: routine maintenance, fitting accessories, finding wear, receiving customers, quotations and selling further products; step 6 of the trade's ladder, 7 and 8 with added tasks | 6--8 | steps | TY-FR-ANFA",
"uk-hours | United Kingdom, fast fit technician: 42 to 44 hours a week, evenings, weekends and holidays on shifts possible; 21,000 for starters, 30,000 for experienced workers | 42--44 | hours a week | TY-UK-NCS",
"uk-route | United Kingdom, same page: a college course, for instance in tyre fitting; an apprenticeship as autocare technician, level 2, up to 3 years, usually with some GCSEs; or a direct application with experience in motor mechanics | 3 | years | TY-UK-NCS",
"uk-tasks | United Kingdom, same page: checks batteries, lights, exhausts, tyres, brakes and suspension; replaces faulty parts and windscreens; advises customers | 6 | parts | TY-UK-NCS",
"uk-next | United Kingdom, same page: workshop supervisor or service centre manager; breakdown and recovery, parts sales, general mechanics, training | 6 | moves | TY-UK-NCS",
"uk-hse | United Kingdom, tyre work: nearly half of the reported accidents come from lifting, a quarter from tools such as tyre levers; accidents with compressed air are the ones that maim and kill; above 15 psi a restraint is used for lorry, bus and light commercial tyres | 15 | psi | VH-UK-TYR",
"uk-split | United Kingdom, wheels made of several parts: most explosions happen while the tyre is filled again; the tyre is emptied before the wheel comes off; the rim is examined for cracks, rust and bends, and a wheel with a dangerous fault is not repaired on the spot but taken out of use | 4 | rules | VH-UK-WHL",
"uk-big | United Kingdom, same page: the largest tyres of farms and quarries may not fit into any cage; a safe method has to be worked out for them | 1 | warning | VH-UK-TYR",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8145 Tyre, exhaust and windscreen fitters, full-time employee jobs (13.0 thousand): gross annual pay, P10 23,016, P25 26,879, median 30,500, P75 37,246 | 30500 | GBP a year | UK-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 12.71 an hour for 37.5 hours a week (indpay:uk-floor) | 24784.5 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: P25 of the full-time pay (tyret:uk-ashe), rounded | 26880 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: half-way from P25 to the median (tyret:uk-ashe), rounded | 28690 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the median (tyret:uk-ashe) | 30500 | GBP a year | UK-ASHE-T14",
"us-ctx | United States, tyre repairers: indoors without climate control daily 95 %; protective equipment daily 94 %; hands busy almost all the time 76 %; outdoors in all weathers daily 65 %; contaminants daily 61 %; cuts and burns daily 60 %; noise daily 56 %; cramped or awkward positions daily 56 %; standing almost all the time 53 %; very hot or cold daily 49 %; more than 40 hours a week 44 % | 95 / 94 / 76 / 65 / 61 / 60 / 56 / 56 / 53 / 49 / 44 | % of answers | TY-US-ONET",
"us-tasks | United States, same group: raise the vehicle, unbolt the wheel, separate tyre and rim, look for the hole, in a water bath if needed, patch or plug it, replace the valve, put the tyre back, balance the wheel with weights, remount it, change the places of the tyres; drive a service truck to sites and emergency calls | 11 | tasks | TY-US-ONET",
"us-emp | United States: 112,200 employees in 2025, expected to grow by 3 to 4 % by 2035; 12,900 openings a year | 112200 / 3--4 / 12900 | employees / % / openings | TY-US-ONET",
]
