# Ledger --- Shoemaker (prefix `shoe`), Book 2, written 2026-12-22

Pay: agreements of the footwear trade in the Netherlands, Spain and Portugal; the wage floor for footwear workers of Rio Grande do Sul;
the footwear minimum of Semarang; general scales elsewhere. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `chemt`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS635A | INSEE, PCS 2003, unit 635a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/635a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-6042, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-6042.00 |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| NL-CNV-SCH | CNV, Loontabel cao Schoentechniek 2026--2028 | https://www.cnv.nl/documents/6527/Loontabel_cao_Schoentechniek_2026-2028.pdf |
| NL-SBB-SCH | SBB, Schoenherstellers en schoenmakers, leer- en ontwikkelmogelijkheden, revision of May 2022 | https://s-bb.nl/media/fwobx0ji/lr_137007_brochure_schoenherstellers-en-schoenmakers_v2.pdf |
| ES-BOE-CALZ | Convenio colectivo de la Industria del Calzado 2026--2029, BOE-A-2026-22595 | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-22595 |
| ES-RD257 | Real Decreto 257/2011, título de Técnico en Calzado y Complementos de Moda | https://www.boe.es/eli/es/rd/2011/02/28/257 |
| PT-CFPIC | Centro de Formação Profissional da Indústria de Calçado, home page | https://www.cfpic.pt/ |
| IP-PT-FESC | FESETE, notice of the footwear agreement 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| BR-RS | Lei RS 16.514 of 20 May 2026, wage floors of Rio Grande do Sul | https://www.legisweb.com.br/legislacao/?id=496030 |
| IN-DGT-FM | Directorate General of Training, Footwear Maker, Craftsmen Training Scheme, NSQF 2.5 | https://www.dgt.gov.in/sites/default/files/2024-12/Footwear%20Maker_CTS2.0_NSQF-2.5.pdf |
| IN-FDDI | Footwear Design and Development Institute, Admission guideline 2026 | https://www.fddiindia.com/pdf/admission-guideline2026.pdf |
| FR-ISF-FC | Institut pour les Savoir-Faire Français, Fabricant de chaussures | https://www.institut-savoirfaire.fr/les-metiers-dart/cuir/fabricant-de-chaussures |
| FR-ISF-BM | Institut pour les Savoir-Faire Français, Bottier main | https://www.institut-savoirfaire.fr/les-metiers-dart/cuir/bottier-main |
| FR-RNCP42122 | France compétences, RNCP42122, CAP Cordonnerie multiservice | https://www.francecompetences.fr/recherche/rncp/42122/ |
| US-ONET-SM | O*NET OnLine, Shoe Machine Operators and Tenders 51-6042.00 | https://www.onetonline.org/link/details/51-6042.00 |
| US-ONET-SW | O*NET OnLine, Shoe and Leather Workers and Repairers 51-6041.00 | https://www.onetonline.org/link/details/51-6041.00 |
| UK-ST0202 | Skills England, ST0202 Footwear manufacturer, version 1.1 | https://skillsengland.education.gov.uk/apprenticeships/st0202-v1-1 |
| UK-HSE-SR22 | HSE, SR22 Solvent-based adhesives (small-scale work) | https://www.hse.gov.uk/PUBNS/guidance/sr22.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| shoe:fr-pcs | France, INSEE's list of trades for unit 635A (tailors, skilled fabric workers and craftsmen in leather) names: Cordonnier; Réparateur de chaussures | 635A | unit | INSEE-PCS635A | 2026-12-23 |
| shoe:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 635A tailors, skilled fabric workers and craftsmen in leather, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| shoe:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (shoe:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| shoe:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (shoe:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| shoe:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (shoe:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| shoe:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (shoe:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| shoe:us-oes | United States, wages of Shoe Machine Operators and Tenders (SOC 51-6042), May 2025: P10 26,560, P25 29,090, median 35,650, P75 43,090, P90 47,700 | 35650 | USD a year | ONET-W | 2026-12-22 |
| shoe:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (shoe:us-oes) | 26560 | USD a year | ONET-W | 2026-12-22 |
| shoe:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (shoe:us-oes) | 29090 | USD a year | ONET-W | 2026-12-22 |
| shoe:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (shoe:us-oes) | 32370 | USD a year | ONET-W | 2026-12-22 |
| shoe:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (shoe:us-oes) | 35650 | USD a year | ONET-W | 2026-12-22 |
| shoe:br-est-5 | Estimate, Brazil, 5 years: the entry range (shoe:br-rs, shoe:br-rs) times one grade of 3 % (indpay:br-imb-step): 1,928.15 x 1.03; 1,928.15 x 1.03 | 1985.99--1985.99 | BRL a month | IP-BR-IMB | 2026-12-22 |
| shoe:br-est-10 | Estimate, Brazil, 10 years: the entry range (shoe:br-rs, shoe:br-rs) times two grades of 3 % (indpay:br-imb-step): 1,928.15 x 1.0609; 1,928.15 x 1.0609 | 2045.57--2045.57 | BRL a month | IP-BR-IMB | 2026-12-22 |
| shoe:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-shoe, indpay:id-jt-shoe) times the seniority factor 1.0315 (indpay:id-sen) | 3824000--3824000 | IDR a month | IP-ID-JT | 2026-12-22 |
| shoe:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-shoe, indpay:id-jt-shoe) times the seniority factor 1.064 (indpay:id-sen) | 3945000--3945000 | IDR a month | IP-ID-JT | 2026-12-22 |
| shoe:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-shoe, indpay:id-jt-shoe) times the seniority factor 1.1677 (indpay:id-sen) | 4329000--4329000 | IDR a month | IP-ID-JT | 2026-12-22 |
| shoe:nl-3 | Netherlands, shoe trade agreement, monthly pay from 1 April 2026, scale 3, steps 0 to 7: 2,527.63; 2,527.63; 2,717.00; 2,768.05; 2,820.74; 2,871.79; 2,921.19; 2,977.17 | 2527.63--2977.17 | EUR a month | NL-CNV-SCH | 2026-12-22 |
| shoe:nl-place | Netherlands, same agreement: seven scales; scale 3 for a trained shoemaker, assumed by this book | 3 | scale | NL-CNV-SCH | 2026-12-22 |
| shoe:nl-7 | Netherlands, same agreement, April 2026: scale 7 from 3,411.89 after a year to 3,810.39 after seven | 3411.89--3810.39 | EUR a month | NL-CNV-SCH | 2026-12-22 |
| shoe:nl-count | Netherlands: more than 1,500 shoe repairers, 550 of them employees, in about 720 firms, 43 % of these one-person firms; about 550 makers of made-to-measure shoes (2010) in about 250 firms | 1500 | people | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-mbo | Netherlands, Dutch HealthTec Academy (MBO Amersfoort): shoe repairer level 2 and repairer with own business level 3, both by work and school (BBL); shoe developer level 4, at school | 2--4 | level | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-work | Netherlands, same brochure (2022): of the holders of the level-2 diploma 86 % go to work, of level 3 100 %; many shoemakers look for staff and many workshops are for sale; owners are reaching retirement | 86 / 100 | % | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-maker | Netherlands, same brochure: the maker of made-to-measure shoes designs and makes; a first trial shoe, mostly of transparent plastic, shows where the last must be changed, a second is a rough version of the shoe | 2 | trial shoes | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-care | Netherlands, same brochure: repairers get more small orthopaedic work and changes to ready-made shoes, depending on the rules of the health insurers | 1 | trend | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-rep | Netherlands, same brochure: the repairer mends shoes and other leather goods and sells shoes, laces and polish; leather is a natural material, so each piece differs; the mended shoe keeps its fit and model | 1 | list | NL-SBB-SCH | 2026-12-22 |
| shoe:nl-course | Netherlands, private craft course in shoemaking, length | 3 | years | NL-SBB-SCH | 2026-12-22 |
| shoe:es-lev | Spain, footwear agreement 2026, manufacture, yearly pay: level 1 17,500.53; level 2 17,685.50; level 3 17,955.28; level 4 18,614.23; level 5 19,273.17 | 17500.53--19273.17 | EUR a year | ES-BOE-CALZ | 2026-12-22 |
| shoe:es-place | Spain, same agreement: levels 2 to 5 for a shoemaker as experience grows, assumed by this book | 4 | levels | ES-BOE-CALZ | 2026-12-22 |
| shoe:es-rep | Spain, same agreement, repairers of shoes and cutters of keys, yearly pay 2026: first year 16,877.90; one to six years 18,284.76; more than six 18,943.68 | 16877.90--18943.68 | EUR a year | ES-BOE-CALZ | 2026-12-22 |
| shoe:es-season | Spain, same agreement: seasonal permanent contracts exist for articles of fashion and season made to firm order; people are called back by seniority in each section | 1 | rule | ES-BOE-CALZ | 2026-12-22 |
| shoe:es-hours | Spain, same agreement: working year of 1,776 hours in 2026, four hours less each year to 2029 | 1776 | hours a year | ES-BOE-CALZ | 2026-12-22 |
| shoe:es-tec | Spain, Técnico en Calzado y Complementos de Moda, middle grade: 2,000 hours; posts named: cutter of leather, operator of lasting, sole and finishing machines, industrial sewer, assembler of shoes | 2000 | hours | ES-RD257 | 2026-12-22 |
| shoe:es-comp | Spain, same title: prepares lasts and adapts patterns, cuts, joins, lasts and finishes, in series and to measure; makes shoes for the stage from the costume drawing, and orthopaedic shoes on a doctor's prescription; does first-level upkeep of the machines | 1 | list | ES-RD257 | 2026-12-22 |
| shoe:pt-place | Portugal, footwear agreement: degrees VII, V, IV and III as experience grows, assumed by this book | 4 | degrees | IP-PT-FESC | 2026-12-22 |
| shoe:pt-cfpic | Portugal, training centre of the footwear industry (CFPIC): courses after class 12, courses for people out of work, short certified modules | 3 | kinds | PT-CFPIC | 2026-12-22 |
| shoe:br-rs | Brazil, state of Rio Grande do Sul, wage floor by law of 20 May 2026, clothing and footwear industries; for workers without a floor set by a federal law or a collective agreement | 1928.15 | BRL a month | BR-RS | 2026-12-22 |
| shoe:in-job | India, ITI trade Footwear Maker, hand shoemaker: measures the feet, marks and cuts the leather, thins the edges, glues the lining, sews, punches eyelets, pulls the upper on the last, stitches sole and heel, trims, colours and polishes; may repair | 1 | list | IN-DGT-FM | 2026-12-22 |
| shoe:in-ortho | India, same curriculum, orthopaedic shoemaker: footwear for people with deformed feet or legs, with a last made to need, at times from a plaster cast | 1 | description | IN-DGT-FM | 2026-12-22 |
| shoe:in-cts | India, same trade: one year, 1,200 hours and 150 hours in industry or a group project; entry after class 8; 20 trainees a unit | 1200 | hours | IN-DGT-FM | 2026-12-22 |
| shoe:in-next | India, same trade: may progress to senior maker, supervisor and manager, or become an instructor | 1 | path | IN-DGT-FM | 2026-12-22 |
| shoe:in-fddi | India, Footwear Design and Development Institute: B.Des. in footwear design and production, 4 years, after class 12, age limit 25 | 4 | years | IN-FDDI | 2026-12-22 |
| shoe:fr-ops | France, maker of shoes: more than 150 operations; an object with volume made from flat pieces; works in a workshop or factory, mostly of luxury shoes, or in a workshop of their own | 150 | operations | FR-ISF-FC | 2026-12-22 |
| shoe:fr-ind | France, footwear industry in 2017: 99 firms, 4,997 employees, 21.7 million pairs; 33 firms of 11 to 50 employees; 39 firms in Nouvelle-Aquitaine, 19 in Pays de la Loire | 99 | firms | FR-ISF-FC | 2026-12-22 |
| shoe:fr-dip | France: CAP Cordonnier bottier 2 years, CAP Chaussure 2 years, Bac pro Métiers du cuir, chaussures, 3 years; further certificate in stitching uppers 1 year; BTS 2 years | 2--3 | years | FR-ISF-FC | 2026-12-22 |
| shoe:fr-ctc | France, same page: the training centre of CTC offers three certificates of the trade (CQP) in cutting, stitching and making; Institut Colbert, Cholet: pattern maker for shoes, 13 months by turns at school and in a firm | 13 | months | FR-ISF-FC | 2026-12-22 |
| shoe:fr-own | France, same page: demand is small and the name of the house matters much, which makes it difficult to set up a firm; the best-known houses belong to luxury groups | 1 | statement | FR-ISF-FC | 2026-12-22 |
| shoe:fr-bott | France, bottier main: made-to-measure shoes from the outline and print of the foot, on a wooden last; about thirty left in France | 30 | makers | FR-ISF-BM | 2026-12-22 |
| shoe:fr-close | France, same page: for some twenty years the industry has been marked by closures and restructuring, against competition from abroad, China and Italy above all | 20 | years | FR-ISF-BM | 2026-12-22 |
| shoe:fr-ortho | France, same page: training in orthopaedic shoemaking (podo-orthèse) can lead to bespoke shoes, the bases being alike | 1 | path | FR-ISF-BM | 2026-12-22 |
| shoe:fr-cord | France, CAP Cordonnerie multiservice: receives and returns repairs, usual work on shoes, copies keys, engraves, sharpens, sells care products; small firms, craft, industrial or franchised | 1 | list | FR-RNCP42122 | 2026-12-22 |
| shoe:us-tasks | United States, shoe machine operators: study work orders, align parts and stitch along the seams, join, reinforce and finish with machines, staple the sides, cut off thread, inspect finished shoes | 1 | list | US-ONET-SM | 2026-12-22 |
| shoe:us-jobs | United States, shoe machine operators, employees in 2025; decline expected to 2035; openings a year 400 | 4600 | jobs | US-ONET-SM | 2026-12-22 |
| shoe:us-jobs-rep | United States, shoe and leather workers and repairers, employees in 2025; decline expected to 2035; openings a year 1,000; median pay 37,800 | 10300 | jobs | US-ONET-SW | 2026-12-22 |
| shoe:us-hands | United States, shoe machine operators: use the hands almost all the time 100; repeat the same movements almost all the time 88 | 100 / 88 | % | US-ONET-SM | 2026-12-22 |
| shoe:us-time | United States, same occupation: under time pressure every day | 54 | % | US-ONET-SM | 2026-12-22 |
| shoe:us-haz | United States, same occupation: every day dangerous equipment 69, contaminants 52, disturbing noise 48 | 69 / 52 / 48 | % | US-ONET-SM | 2026-12-22 |
| shoe:us-ppe | United States, same occupation: protective equipment every day | 77 | % | US-ONET-SM | 2026-12-22 |
| shoe:us-week | United States, same occupation: less than 40 hours a week 30, more 14 | 30 / 14 | % | US-ONET-SM | 2026-12-22 |
| shoe:us-edu | United States, same occupation: some jobs ask for a high-school diploma, some for less | 1 | rule | US-ONET-SM | 2026-12-22 |
| shoe:uk-team | United Kingdom, same standard: the maker works in a team under a team leader, a supervisor or the owner; in small firms may deal with clients and designers; reports faults in materials | 1 | list | UK-ST0202 | 2026-12-22 |
| shoe:uk-app | United Kingdom, footwear manufacturer apprenticeship, level 2: typically 12 to 15 months; employers set the entry conditions; funding 5,000 pounds | 12--15 | months | UK-ST0202 | 2026-12-22 |
| shoe:uk-steps | United Kingdom, same standard: cutting (clicking), thinning the edges (skiving), stitching the upper (closing), stretching it over the last (lasting), attaching sole, heel and welt, finishing, checking, packing | 8 | steps | UK-ST0202 | 2026-12-22 |
| shoe:uk-ind | United Kingdom, same standard: about 30 larger footwear makers and 60 small specialised ones | 90 | firms | UK-ST0202 | 2026-12-22 |
| shoe:uk-next | United Kingdom, same standard: some stay in production, others become team leader or manager; more training may lead to posts of high craft | 1 | path | UK-ST0202 | 2026-12-22 |
| shoe:uk-sr22 | Great Britain, regulator, solvent adhesives, for example in re-soling shoes: vapours can cause headache, dizziness and nausea; contact can lead to skin disease; glue with n-hexane, which damages nerves, should be avoided; extraction for more than 30 minutes of gluing a day | 30 | minutes a day | UK-HSE-SR22 | 2026-12-22 |
| shoe:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5412 Footwear and leather working trades, full-time employee jobs: median gross annual pay 25,341, mean 27,254, 40th percentile 24,581, 60th 27,834; no other percentile is published | 25341 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| shoe:uk-est-0 | Estimate, United Kingdom, 0 and 2--3 years: no lower percentile is published, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| shoe:uk-est-5 | Estimate, United Kingdom, 5 years: the median of full-time pay (shoe:uk-ashe) | 25340 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| shoe:uk-est-10 | Estimate, United Kingdom, 10 years: from the median to the 60th percentile of full-time pay (shoe:uk-ashe), the highest one published | 25340--27830 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
