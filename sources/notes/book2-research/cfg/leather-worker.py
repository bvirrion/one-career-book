import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="leather-worker"; prefix="leath"; title="Leather worker"
intro="""Pay: agreements of the leather-goods trade in France and Spain and of trade and services in Aveiro; the pay matrix of an Indian
leather institute; the wage floors for leather goods of Rio Grande do Sul and Demak. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `chemt`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
_f="leath:fr-grid leath:fr-place minw:fr-smic"
fr=('635A','tailors, skilled fabric workers and craftsmen in leather','Maroquinier; Sellier')  # 2026-12-23: survey band (notes, Stint 11)
def hr(p,a,b,why): 
    return (a,b,"hour",1976,2026 if p=="0" else 2025,"E",f"leath:nl-est-{p} leath:nl-cbs indpay:nl-mitt-hours"+(" minw:nl-hour" if p=="0" else ""),"",why)
nl=[hr("0",14.99,16.10,"the legal minimum to the first quartile of factory helpers"),hr("2-3",17.20,17.20,"the median of factory helpers"),
    hr("5",18.20,18.20,"the first quartile of machine operators and assemblers"),hr("10",21.90,21.90,"the median of machine operators and assemblers")]
_e="leath:es-grid leath:es-year leath:es-place"
es=[(20734.74,20734.74,"year","",2026,"A",_e,"Leather-goods agreement of Madrid and nine other areas of the centre and north, table of 2026, levels 4 to 1, with extra payments, profit share and incentive; the years are assumed.","level 4"),
    (20840.10,20840.10,"year","",2026,"A",_e,"","level 3"),(20984.70,20984.70,"year","",2026,"A",_e,"","level 2"),(22006.84,22006.84,"year","",2026,"A",_e,"","level 1")]
pt=pt_ave("leath:pt-place","Trade and services agreement of the Aveiro district, 2026: saddler of the third, second and first class, from the smallest firms to the large ones; the years are assumed; 14 payments.")
br=br_range("leath",1928.15,1928.15,"leath:br-rs","leath:br-rs","Wage floor set by law in Rio Grande do Sul, May 2026, for the industries of leather goods; 13 payments.",R)
globals()["in"]=in_matrix(2,"leath:in-clri","Technician of a public leather institute, pay level 2, a cell a year, dearness allowance of 63\\,\\% added; private workshops are not covered.")
id=id_sector("leath",R,3137685,3137685,"indpay:id-jt-leather","indpay:id-jt-leather","The 2026 minimum wage of the leather-goods industry in the Demak district, Central Java.")
sa=sa_w("b","craftsmen, assumed")
us=("51-6041","Shoe and Leather Workers and Repairers",28210,31270,37800,45670,52550)
uk=[(24780,24780,"year","",2026,"E","leath:uk-est-0 indpay:uk-floor","","the legal minimum for a full-time year"),(24780,25340,"year","",2026,"E","leath:uk-est-2-3 leath:uk-ashe indpay:uk-floor","","the legal minimum to the median of the trade"),
(27830,27830,"year","",2025,"E","leath:uk-est-5 leath:uk-ashe","","the 60th percentile"),(27830,32000,"year","",2025,"E","leath:uk-est-10 leath:uk-ashe leath:uk-ncs","","the 60th percentile to the careers service's figure for an experienced worker")]
S=SS("IP-ID-JT","IP-BR-IMB","IP-PT-AVE","IP-IN-7CPC","IP-IN-PIB-DA","NL-CBS-86355")+[
("MW-FR-F2300","Service-Public F2300, Smic (as read for `minw`)",L),
("FR-THCB-26","Accord du 18 février 2026 sur les salaires minima, branche Maroquinerie (IDCC 2528), copy of the federation THCB-CGT","https://www.thcb-cgt.fr/sites/default/files/Accord%20Salaires%20Maroquinerie%2018%20f%C3%A9vrier%202026.pdf"),
("ES-BOE-M26","Tablas salariales 2026, convenio de marroquinería de Madrid y otras, BOE-A-2026-9023","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-9023"),
("ES-BOE-M24","Convenio colectivo del grupo de marroquinería, cueros repujados y similares, BOE-A-2024-6193","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2024-6193"),
("ES-BOE-MCL","Same agreement, new job classification, BOE-A-2026-5851","https://www.boe.es/boe/dias/2026/03/12/pdfs/BOE-A-2026-5851.pdf"),
("ES-JA-MARQ","Junta de Andalucía, course programme Marroquinero artesano, ARPC10","https://www.juntadeandalucia.es/export/drupaljda/plcem_Marroquinero_artesano.pdf"),
("BR-RS","Lei RS 16.514 of 20 May 2026, wage floors of Rio Grande do Sul","https://www.legisweb.com.br/legislacao/?id=496030"),
("IN-CLRI","CSIR-CLRI, notification of 1 June 2026 on the recruitment of technicians, Advt. 01/2025","https://clri.org/WriteReadData/Opportunity/2099227768Notification_Technician_Notice.pdf"),
("IN-PY-MW","Puducherry gazette of 20 September 2024, minimum wages, leather goods manufactory","https://styandptg.py.gov.in/2024/SEPTEMBER/EXTRAORDINARYPART-I/125-PART-I%20dated%2020-09-2024.pdf"),
("IN-DGT-LG","Directorate General of Training, Leather Goods Maker, Craftsmen Training Scheme, NSQF 2.5","https://www.dgt.gov.in/sites/default/files/2025-01/Leather%20Goods%20Maker_CTS2.0_NSQF-2.5.pdf"),
("FR-RNCP379","France compétences, RNCP37900, CAP Maroquinerie","https://www.francecompetences.fr/recherche/rncp/37900/"),
("FR-RNCP387","France compétences, RNCP38712, CAP Maroquinerie (new version)","https://www.francecompetences.fr/recherche/rncp/38712/"),
("FR-INSEE-122","Insee Focus 122, Le sac à main, produit phare de la maroquinerie française, July 2018","https://www.insee.fr/fr/statistiques/3591210"),
("FR-FT-CUIR","France Travail, Devenez un artisan du cuir","https://www.francetravail.fr/actualites/le-dossier/artisanat/le-fait-main-et-les-metiers-da-1/devenez-un-artisan-du-cuir.html"),
("NL-SBB-ZAD","SBB, certificate supplement, Zadel- en tuigenmaker","https://www.s-bb.nl/doc/pdf/971427/nl-nl"),
("ONU-H2S","UNIDO leather panel, How to deal with hydrogen sulphide gas","https://www.leatherpanel.org/content/unido-line-course-how-deal-hydrogen-sulphide-gas"),
("US-ONET-SW","O*NET OnLine, Shoe and Leather Workers and Repairers 51-6041.00","https://www.onetonline.org/link/details/51-6041.00"),
("UK-ST0460","Skills England, ST0460 Leather craftsperson, version 1.0","https://skillsengland.education.gov.uk/apprenticeships/st0460-v1-0"),
("UK-NCS-LC","National Careers Service, job profile Leather craftworker","https://nationalcareers.service.gov.uk/job-profiles/leather-craftworker"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"fr-grid | France, leather-goods agreement of 18 February 2026, monthly minimum for 35 hours from 1 January 2026, workers: level I 1,867; level II 1,888; level III 1,899; supervisors level III 1,953, IV 2,124, V 2,262 | 1867--2262 | EUR a month | FR-THCB-26",
"fr-place | France, same agreement: levels I and II are below the legal minimum of December 2026, 1,897.35 a month (minw:fr-smic), which applies instead; the years for each level are assumed by this book | 1897.35 | EUR a month | FR-THCB-26",
"fr-cap | France, CAP Maroquinerie: works leather and other materials for bags, purses, wallets, luggage and belts; runs machines that sew, thin, split and sand; thins and dresses the leather, finishes the edges, fits the metal parts; works by the piece, by the packet or by the batch; checks quality; first-level upkeep | 1 | list | FR-RNCP379",
"fr-cap2 | France, new version of the same diploma: firms of all sizes, craft or industrial, of the middle and high range and luxury; also cars, boats and riding; posts in trunk making, sheathing of cases and gloves; at school, by apprenticeship or in adult training | 1 | list | FR-RNCP387",
"fr-focus | France, 2016: leather goods sold by makers 3.0 billion euros, handbags nearly two thirds; the first four firms (Chanel, Hermès, Longchamp, Louis Vuitton) make nearly two thirds; nearly 10 million handbags, 18 % of the EU's, Italy 61 % | 10 | million bags | FR-INSEE-122",
"fr-emp | France, 2016: 15,700 employees in establishments making leather goods, 4,300 of them in Auvergne-Rhône-Alpes | 15700 | employees | FR-INSEE-122",
"fr-posts | France, posts of the trade: tanner turns raw hides into leather with chemical treatments; pareur thins the leather; cutter; maker of prototypes; assembler | 5 | posts | FR-FT-CUIR",
"fr-tan | France, same page: vegetable tannins, mineral salts and vegetable oils are the tanner's materials | 3 | materials | FR-FT-CUIR",
"fr-train | France, courses named: CAP Maroquinerie; bac pro Métiers du cuir, options leather goods or saddlery; BTS for tanning | 3 | courses | FR-FT-CUIR",
"fr-women | France: share of women among leather craftspeople | 70 | % | FR-FT-CUIR",
"nl-cbs | Netherlands, 2025, hourly pay: helpers in industry and construction (BRC 078) P25 16.1, median 17.2; machine operators and assemblers (BRC 077) P25 18.2, median 21.9; no group for leather | 16.1--21.9 | EUR an hour | NL-CBS-86355",
"nl-est-0 | Estimate, Netherlands, entry: the legal minimum of July 2026 (minw:nl-hour) to the P25 of factory helpers (leath:nl-cbs); 1,976 hours a year (indpay:nl-mitt-hours) | 14.99--16.10 | EUR an hour | NL-CBS-86355",
"nl-est-2-3 | Estimate, Netherlands, 2--3 years: the median of factory helpers (leath:nl-cbs) | 17.20 | EUR an hour | NL-CBS-86355",
"nl-est-5 | Estimate, Netherlands, 5 years: the P25 of machine operators and assemblers (leath:nl-cbs) | 18.20 | EUR an hour | NL-CBS-86355",
"nl-est-10 | Estimate, Netherlands, 10 years: the median of machine operators and assemblers (leath:nl-cbs) | 21.90 | EUR an hour | NL-CBS-86355",
"nl-saddle | Netherlands, saddle and harness maker, level 3, qualification file Shoes, saddles and leather goods: judges and works leather, fits fastenings, repairs, advises and sells, fits the saddle to rider and horse, fills cushions, runs a one-person firm | 3 | level | NL-SBB-ZAD",
"nl-saddle-y | Netherlands, same qualification: average length 3 years, 4,800 hours of study, depending on earlier schooling | 3 | years | NL-SBB-ZAD",
"nl-reg | Netherlands, same document: saddle and harness maker is not a regulated profession; entry with a vmbo diploma of the kader, gemengde or theoretische route or the like; at school (bol) or four days a week in a firm (bbl) | 1 | rule | NL-SBB-ZAD",
"nl-small | Netherlands, same document: the saddle maker mostly works in firms of one to a few people | 1 | statement | NL-SBB-ZAD",
"es-grid | Spain, leather-goods agreement, table of 2026, workers, monthly base and incentive: level 1 1,275.03 and 212.49; level 2 1,221.00 and 196.02; level 3 1,221.00 and 183.97; level 4 1,221.00 and 175.19 | 1221.00--1275.03 | EUR a month | ES-BOE-M26",
"es-year | Spain, same agreement: two extra payments of 30 days, a profit share of 9 % on base and extra payments, incentive paid in full where the firm has no scheme of its own; this book's sum base x 14 x 1.09 + incentive x 12: level 4 20,734.74; level 3 20,840.10; level 2 20,984.70; level 1 22,006.84 | 20734.74--22006.84 | EUR a year | ES-BOE-M24",
"es-place | Spain, same agreement: craftspeople of first class at level 1, second at 2, third at 3, specialist helpers at 4; the years for each level are assumed by this book | 4 | levels | ES-BOE-M24",
"es-seniority | Spain, same agreement: 3 % of the base pay for every three years, nine times at most | 3 | % | ES-BOE-M24",
"es-hours | Spain, same agreement: working year | 1768 | hours a year | ES-BOE-M24",
"es-posts | Spain, same agreement, posts: cutter of hides, thinner of leather (chiflador), assembler of travel goods, of belts and leather goods, machinist, preparer; helpers cut linings, glue, press, punch and paint | 6 | posts | ES-BOE-M24",
"es-new | Spain, classification of March 2026, brought in over three years at most: a beginner who does not come from the trade needs 1 to 42 months to adapt and becomes a second-class craftsperson after 42 months at the latest; the firm must train them and assess every year; first class adapts to changes of model and reports faults; the next level coordinates a team | 42 | months | ES-BOE-MCL",
"es-course | Spain, Andalusia, course Marroquinero artesano: 600 hours, 480 of them practice; designs, makes patterns, cuts, assembles, decorates and finishes leather goods; primary school certificate or the like asked | 600 | hours | ES-JA-MARQ",
"pt-place | Portugal, saddler: third class at entry, second after two to three years, first from five, the years assumed by this book | 3 | classes | IP-PT-AVE",
"br-rs | Brazil, state of Rio Grande do Sul, wage floor by law of 20 May 2026, industries of leather goods; for workers without a floor set by a federal law or a collective agreement | 1928.15 | BRL a month | BR-RS",
"in-clri | India, Central Leather Research Institute, Chennai, June 2026: technicians at pay level 2, two vacancies in the trade Leather Goods Maker kept, the one of Footwear Maker cancelled | 2 | posts | IN-CLRI",
"in-py | India, Puducherry, minimum wage in leather goods workshops from September 2024, before a cost-of-living allowance: unskilled 11,093; semi-skilled 11,515; skilled 11,937 | 11093--11937 | INR a month | IN-PY-MW",
"in-cts | India, ITI trade Leather Goods Maker: one year, 1,200 hours and 150 hours in a firm or a group project; entry after class 8; 20 trainees a unit | 1200 | hours | IN-DGT-LG",
"in-learn | India, same trade: choose leather, know hides and skins, draw and design, make patterns, cut, sew; purse, key case and belt first; then machines for pressing, strap cutting, splitting, embossing, gluing and stitching; upkeep of the tools | 1 | list | IN-DGT-LG",
"in-super | India, same document, the supervisor of leather-goods making: studies designs, decides the process, arranges the materials, has the pattern made, guides the workers and answers for the finish | 1 | list | IN-DGT-LG",
"us-tasks | United States, leather workers: check texture, colour and strength of the leather; align and stitch or glue parts; dye, soak, polish, stamp, stitch or engrave; repair trunks, saddles, belts, purses and baseball gloves | 1 | list | US-ONET-SW",
"us-jobs | United States, shoe and leather workers and repairers, employees in 2025; decline expected to 2035; openings a year 1,000 | 10300 | jobs | US-ONET-SW",
"us-hands | United States, same occupation: use the hands almost all the time 100; stand almost all the time 68 | 100 / 68 | % | US-ONET-SW",
"us-haz | United States, same occupation: every day contaminants 78, dangerous equipment 78, disturbing noise 64 | 78 / 78 / 64 | % | US-ONET-SW",
"us-free | United States, same occupation: much freedom to set one's tasks 75; speak on the telephone every day 69 | 75 / 69 | % | US-ONET-SW",
"us-edu | United States, same occupation: schooling a new hire needs, by share of answers 56 and 44, of a high-school diploma and of less | 56 / 44 | % | US-ONET-SW",
"uk-std | United Kingdom, leather craftsperson: makes the leather, or makes goods from it, for riding, golf and cricket or for luxury handbags and luggage; cuts by press or hand, splits, glues, trims, marks from templates, thins, sews, examines; in a small firm or a factory team | 1 | list | UK-ST0460",
"uk-tan | United Kingdom, same standard, making leather: raw hides are converted by chemical and mechanical work; soaking and liming (beamhouse), work after tanning, drying, surface finishing, testing and grading | 5 | steps | UK-ST0460",
"uk-app | United Kingdom, same standard: level 2, 15 months, funding up to 5,000 pounds | 15 | months | UK-ST0460",
"uk-haz | United Kingdom, same standard: must know the safety rules on noise, chemicals, fire, dust and manual handling | 5 | risks | UK-ST0460",
"uk-ncs | United Kingdom, careers service, leather craftworker: 24,000 for a starter, 32,000 for an experienced worker; 37 to 40 hours a week | 24000--32000 | GBP a year | UK-NCS-LC",
"uk-route | United Kingdom, same profile: college course, apprenticeship of level 2 or, for the bespoke saddler, level 3, of about two years, or a direct application as a trainee; some GCSEs for level 2, five for level 3; saddlery training through the Society of Master Saddlers | 2--3 | levels | UK-NCS-LC",
"uk-able | United Kingdom, same profile: employers are interested in practical ability and enthusiasm; GCSEs such as art and design can help | 1 | rule | UK-NCS-LC",
"uk-next | United Kingdom, same profile: workshop supervisor, trainer, specialist in patterns, furniture restoration or quality control, own business selling at craft fairs, trade events and online; may work in a workshop, a factory or at home | 1 | path | UK-NCS-LC",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5412 Footwear and leather working trades, full-time employee jobs: median gross annual pay 25,341, mean 27,254, 40th percentile 24,581, 60th 27,834; no other percentile is published | 25341 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the National Living Wage for a full-time year (indpay:uk-floor), above the careers service's 24,000 (leath:uk-ncs) | 24780 | GBP a year | ONS-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: from the legal minimum (indpay:uk-floor) to the median of full-time pay (leath:uk-ashe) | 24780--25340 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the 60th percentile of full-time pay (leath:uk-ashe) | 27830 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: from the 60th percentile (leath:uk-ashe) to the careers service's figure for an experienced worker (leath:uk-ncs) | 27830--32000 | GBP a year | ONS-ASHE-T14",
"un-h2s | United Nations industrial agency: hydrogen sulphide gas in tanneries and their effluent plants has killed workers many times; staff must know how to deal with it | 1 | statement | ONU-H2S",
]
