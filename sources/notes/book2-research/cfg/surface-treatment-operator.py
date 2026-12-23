import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="surface-treatment-operator"; prefix="surft"; title="Surface treatment operator"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the operator of material treatments); Nuclep; BEML and BHEL; the national wages of occupation 51-4193 (United States); ASHE 8115 for Britain. Looked for and not found: a careers-service profile for electroplaters
in Britain (one search), a French careers page for the operator (404; the technician's page was read). Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `steelop`, `machop`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('624F','skilled workers in heat and surface treatment of metals','the heat and surface treatments of metals')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("c",(2857,2899,2923,2969,3025),"surft:nl-place","group C")
es=es_met([(7,7),(6,6),(5,5),(5,5)],"surft:es-place")
pt=pt_aim([(10,10),(9,9),(8,8),(8,8)],"surft:pt-post")
br=br_nuc(("A","D","F","G"),"surft:br-place")
globals()["in"]=in_psu("surft:in-place")
id=id_min()
sa=sa_w("c","assistant technicians, among them workers of factories")
us=('51-4193', 'plating machine setters, operators and tenders', 33790, 37260, 43960, 49600, 60370)
uk=[(24784.5,24784.5,"year","",2026,"E","steelop:uk-est-0 indpay:uk-floor","No British agreement or scale for platers was found.","the legal minimum for a full-time year"),
(27570,27570,"year","",2025,"E","steelop:uk-est-2-3 steelop:uk-ashe","","the first quartile of metal making and treating operatives"),
(28680,30970,"year","",2025,"E","surft:uk-est-5 steelop:uk-ashe","","the 30th to the 40th percentile"),
(32860,32860,"year","",2025,"E","surft:uk-est-10 steelop:uk-ashe","","the median")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP","IP-IN-BHEL","IP-US-FWS")+[
("FR-CIDJ-TM","CIDJ, Technicien / Technicienne en traitement des matériaux","https://www.cidj.com/s-orienter/metiers/technicien-technicienne-en-traitement-des-materiaux"),
("ES-BOE-TS","Real Decreto 684/2011, Anexo IV, Tratamientos Superficiales FMEH0309","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-10534"),
("IN-DGT-EP","Directorate General of Training, Electroplater, Craftsmen Training Scheme","https://dgt.gov.in/sites/default/files/Electroplater_CTS2.0_NSQF-4.pdf"),
("US-OPM-3711","Office of Personnel Management, job grading standard for Electroplating, 3711, May 1973","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3700/fws3711.pdf"),
("US-ONET-PL","O*NET OnLine, Plating Machine Setters, Operators, and Tenders, Metal and Plastic 51-4193.00","https://www.onetonline.org/link/details/51-4193.00"),
("ONET-W-PL","O*NET OnLine, local wages 51-4193, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-4193.00"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"fr-place | France, national metalworking agreement: a treatment operator placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a treatment operator placed in group C, assumed by this book | C | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET",
"pt-post | Portugal, metalworking agreement: the operator of material treatments (operador de tratamentos de materiais) applies protection or coatings and cleans parts by chemical, electrochemical, thermal or mechanical processes; grades 8 to 10; the years are assumed by this book | 8--10 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: heat treatment, blasting and painting of metal are among the work of categories D to G; D after two years, F after five, G after ten, by the experience asked | A / D / F / G | categories | IP-BR-NUCP",
"in-place | India: no electroplater's post with a scale was found; this book uses operators and artisans in two public companies | 1 | assumption | IP-IN-BHEL",
"fr-cidj | France, treatment technician: protects parts against wear and corrosion, makes them stronger or decorates them; glass, plastic, metal, ceramics; prepares the part, fixes it on the machine, sets and controls heating, cooling, chemical baths by software; fills in the production and tracing documents; first maintenance | 1 | list | FR-CIDJ-TM",
"fr-cidj-skill | France, same sheet: rigour, precision, team work, strict safety because some products are dangerous; often technical English | 1 | list | FR-CIDJ-TM",
"fr-cidj-where | France, same sheet: mostly small and medium firms specialised in treatment; also aircraft and car factories, testing laboratories | 1 | statement | FR-CIDJ-TM",
"fr-cidj-cond | France, same sheet: often two shifts (2x8); pay from the legal minimum, by experience and diploma | 1 | statement | FR-CIDJ-TM",
"fr-cidj-study | France, same sheet: bac pro Traitements des matériaux; BTS and BUT; the level bac + 2 preferred for the technician; after some years team leader | 3 | levels | FR-CIDJ-TM",
"es-cert | Spain, certificate Tratamientos Superficiales, level 2: 530 hours: surface treatments 190, painting and finishing 170, automatic systems 120, practice in a firm 80 (one 30-hour unit counted once) | 530 | hours | ES-BOE-TS",
"es-jobs | Spain, same certificate, jobs: galvaniser, enameller, operator of metal coating, cleaning, deburring and polishing machines, metal sprayer | 6 | jobs | ES-BOE-TS",
"es-prep | Spain, same certificate: the surface is cleaned, degreased, stripped of oxide; zones that must not be touched are masked with tape, templates or liquid | 1 | list | ES-BOE-TS",
"es-safety | Spain, same certificate: a unit of 30 hours on the risks to people and the environment; it gives the basic level of occupational risk prevention | 30 | hours | ES-BOE-TS",
"es-auto | Spain, same certificate: automatic control of treatment lines 60 hours, programming of the systems 60 hours | 60 / 60 | hours | ES-BOE-TS",
"in-cts | India, trade Electroplater: two years, 2,400 hours and 300 hours in a firm or on a project; class 10 with science and mathematics; from 14 years; 20 trainees in a unit | 2400 / 300 / 20 | hours / hours / trainees | IN-DGT-EP",
"in-job | India, same trade: the electroplater hangs degreased parts in the solution, connects the current, leaves them in for the time that the metal and the thickness need, rinses in hot and cold water, dries; gilder with gold, anodiser with aluminium | 1 | list | IN-DGT-EP",
"in-dry | India, same trade: dries the parts in sawdust or in a centrifugal air dryer; may prepare the solution under the shop supervisor; repairs and maintains the machines of the shop | 1 | list | IN-DGT-EP",
"in-galv | India, same trade: the galvaniser dips iron parts through acid, flux and molten zinc at a controlled speed and skims the dirt from the bath | 1 | list | IN-DGT-EP",
"in-course | India, same trade: copper, nickel, chromium, silver and gold, also on plastic; circuit boards; anodising; powder coating; tests of adhesion, porosity, thickness and corrosion | 1 | list | IN-DGT-EP",
"us-fws | United States, federal standard for electroplating: grade 7 works by set processes with cadmium, tin, copper, nickel, silver, cleans, racks, adjusts current and level of the baths, work checked; grade 9 does treatments without set processes, rare and precious metals, exactly limited areas, with little detailed instruction | 7 / 9 | grades | US-OPM-3711",
"us-calc | United States, same standard, grade 7: works out the surface of the part to set current and voltage; measures the deposit with micrometer and gauges | 1 | list | US-OPM-3711",
"us-risk | United States, same standard, grade 7: acids, solvents, hot wax, noxious fumes, great humidity, caustic chemicals; burns, scalds, skin irritation; rubber gloves and aprons, goggles, face shield, respirator, called uncomfortable; loads up to 5 kg often, 18 kg at times | 5 / 18 | kg | US-OPM-3711",
"us-tasks | United States, plating machine operators: dip parts for set times, regulate current and voltage, inspect for bubbles and uneven cover, watch gauges, stop the machine when something is wrong | 1 | list | US-ONET-PL",
"us-ctx | United States, plating machine operators: time pressure every day 94; protective equipment every day 93; contaminants every day 86; hazardous conditions every day 73; noise every day 73; very hot or cold every day 64; 40 hours a week 66, more 34 | 94 / 93 / 86 / 73 / 73 / 64 / 66 | % | US-ONET-PL",
"us-exact | United States, same group: exactness very or extremely important 46 + 40; team work extremely or very important 48 + 26; standing almost all the time 53 | 86 / 74 / 53 | % | US-ONET-PL",
"us-oes2 | United States, plating machine operators, May 2025: P10 33,790; P25 37,260; median 43,960; P75 49,600; P90 60,370 | 43960 | USD a year | ONET-W-PL",
"uk-est-5 | Estimate, United Kingdom, 5 years: the 30th to the 40th percentile of metal making and treating operatives (steelop:uk-ashe) | 28680--30970 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the median of the group (steelop:uk-ashe) | 32860 | GBP a year | ONS-ASHE-T14",
]
