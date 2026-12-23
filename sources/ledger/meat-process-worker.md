# Ledger --- Meat process worker (prefix `meatpw`), Book 2, written 2026-12-22

Pay: indicative cells in France, the later points of Brazil, India, Indonesia, the US and the UK.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `foodop`, `plineop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-3023, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-3023.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| US-OOH-MEAT | US Bureau of Labor Statistics, Occupational Outlook Handbook, Meat, Poultry, and Fish Processing Workers | https://www.bls.gov/ooh/production/butchers-and-meat-cutters.htm |
| US-ONET-SL | O*NET OnLine, Slaughterers and Meat Packers 51-3023.00, tasks and work context | https://www.onetonline.org/link/details/51-3023.00 |
| US-ONET-CT | O*NET OnLine, Meat, Poultry, and Fish Cutters and Trimmers 51-3022.00, tasks and work context | https://www.onetonline.org/link/details/51-3022.00 |
| UK-COC | GOV.UK, Get a certificate of competence or licence to slaughter or kill animals | https://www.gov.uk/guidance/get-a-certificate-of-competence-or-licence-to-slaughter-or-kill-animals |
| UK-COC-FULL | GOV.UK, Apply for a full Certificate of Competence to slaughter or kill animals | https://www.gov.uk/guidance/apply-for-a-full-certificate-of-competence-to-slaughter-or-kill-animals |
| UK-COC-TEMP | GOV.UK, Apply for a temporary Certificate of Competence to slaughter or kill animals | https://www.gov.uk/guidance/apply-for-a-temporary-certificate-of-competence-to-slaughter-or-kill-animals |
| UK-SE-LIST | Skills England, list of apprenticeships | https://skillsengland.education.gov.uk/apprenticeships/?keywords=butcher |
| UK-HSE-FOOD | Health and Safety Executive, common risks in food and drink manufacturing industries | https://www.hse.gov.uk/food/industries/ |
| FR-INRS-V | INRS, Filière viandes | https://www.inrs.fr/metiers/agroalimentaire/filiere-viande.html |
| FR-RNCP-42067 | France compétences, RNCP42067, CQP Opérateur en première transformation des viandes | https://www.francecompetences.fr/recherche/rncp/42067/ |
| NL-FNV-VLEES | FNV, cao Vleeswarenindustrie, 1 March 2026 to 28 February 2027 | https://www.fnv.nl/getmedia/7ebb6ac8-412b-4e6e-8f5a-973588ccad73/510-vleeswarenindustrie-cao-01-03-2026-tm-28-02-2027-v14102026.pdf?ext=.pdf |
| NL-SBB-VERS | SBB, certificate supplement Medewerker versindustrie, crebo 25568 | https://s-bb.nl/media/gdmfoj0y/medewerker-versindustrie-25568-1718-nl.pdf |
| ES-BOE-CARN | BOE-A-2025-13965, Convenio colectivo estatal de industrias cárnicas | https://www.boe.es/buscar/doc.php?id=BOE-A-2025-13965 |
| ES-BOE-CARN26 | BOE-A-2026-3593, industrias cárnicas, the tables of 2025 become definitive | https://www.boe.es/boe/dias/2026/02/16/pdfs/BOE-A-2026-3593.pdf |
| ES-RD646 | Real Decreto 646/2011 (BOE-A-2011-9931), certificate INAI0208 Sacrificio, faenado y despiece de animales | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-9931 |
| PT-BTE9 | Boletim do Trabalho e Emprego 9, 8 March 2026, agreement ANCAVE--SETAAB | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf |
| BR-NR36 | Brazil, regulatory standard NR-36, slaughter and meat processing, 2024 text | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-36-atualizada-2024.pdf |
| BR-FIC | Brazil, guide of federal short courses (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| SA-MEWA-AGR | Ministry of Environment, Water and Agriculture, Implementing Regulations of the Agriculture Law | https://www.mewa.gov.sa/en/Ministry/AboutMinistry/RulesAndConditions/RulesLibrary/Docs/Implementing%20Regulations%20of%20The%20Agriculture%20Law.pdf |
| ID-UGM | Universitas Gadjah Mada, training and competence test of halal slaughterers, May 2025 | https://ugm.ac.id/id/berita/44-peserta-ikuti-pelatihan-dan-uji-kompetensi-juleha/ |
| ID-BPJPH | BPJPH, need for halal slaughterers, November 2025 | https://bpjph.halal.go.id/read/sestama-bpjph-kebutuhan-juru-sembelih-halal-semakin-mendesak-di-tengah-persaingan-produk-halal-global |
| IN-FICSI | Food Industry Capacity and Skill Initiative, list of qualifications with practical guides | https://www.ficsi.in/practical-guides |
| FR-CMAB | CMA Formation Bretagne, CAP Boucher | https://www.cma-formation-bretagne.fr/diplomes/cap-boucher/ |
| FR-OBSAL | Observatoire prospectif des métiers et des qualifications dans les métiers de l'alimentation, Synthèse des formations (data 2021/22) | https://www.observatoire-metiers-alimentation.fr/wp-content/uploads/2024/01/Synthese_Formations_alimentation-V28-08.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| meatpw:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625D Opérateurs de la transformation des viandes, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 28 000 à 29 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| meatpw:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (meatpw:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| meatpw:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (meatpw:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| meatpw:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (meatpw:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| meatpw:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (meatpw:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| meatpw:us-oes | United States, wages of Slaughterers and Meat Packers (SOC 51-3023), May 2025: P10 33,340, P25 36,150, median 40,130, P75 46,870, P90 51,090 | 40130 | USD a year | ONET-W | 2026-12-22 |
| meatpw:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (meatpw:us-oes) | 33340 | USD a year | ONET-W | 2026-12-22 |
| meatpw:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (meatpw:us-oes) | 36150 | USD a year | ONET-W | 2026-12-22 |
| meatpw:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (meatpw:us-oes) | 38140 | USD a year | ONET-W | 2026-12-22 |
| meatpw:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (meatpw:us-oes) | 40130 | USD a year | ONET-W | 2026-12-22 |
| meatpw:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5431 Butchers, full-time employee jobs (18.0 thousand): gross annual pay, P10 23,157, P25 25,991, median 28,812, P75 32,061 | 28812 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (meatpw:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (meatpw:uk-ashe) | 25990 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (meatpw:uk-ashe) | 27400 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (meatpw:uk-ashe) | 28810 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:br-est-5 | Estimate, Brazil, 5 years: the entry range (minw:br-sm, indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step): 1,621.00 x 1.03; 2,250.04 x 1.03 | 1669.63--2317.54 | BRL a month | IP-BR-IMB | 2026-12-22 |
| meatpw:br-est-10 | Estimate, Brazil, 10 years: the entry range (minw:br-sm, indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step): 1,621.00 x 1.0609; 2,250.04 x 1.0609 | 1719.72--2387.07 | BRL a month | IP-BR-IMB | 2026-12-22 |
| meatpw:us-ooh | United States, meat, poultry and fish processing workers, jobs in 2025: 359,300, of which cutters and trimmers 149,800, butchers and meat cutters 138,400, slaughterers and meat packers 71,200; half work in animal slaughtering and processing, 35 % in food retail | 359300 | jobs | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-ooh-do | United States: slaughterers prepare live animals, do specialised slaughtering tasks, saw carcasses into smaller portions, separate edible from inedible parts; cutters and trimmers do routine cutting by hand and remove defects | 2 | jobs described | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-ooh-env | United States: long periods in rooms at about 40 degrees Fahrenheit; standing, repetitive cuts, carcasses or boxes that may weigh more than 50 pounds; cut-resistant gloves, heavy aprons, non-slip footwear; butchers, cutters and trimmers have some of the highest rates of injury and illness of all occupations | 40 / 50 | degrees F / pounds | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-ooh-train | United States: no diploma usually required, some employers prefer a high-school diploma; the trade is learnt on the job, with training in food safety | 1 rule | rule | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-ooh-pay | United States, median pay May 2025: slaughterers and meat packers 40,130; butchers and meat cutters 40,140; cutters and trimmers 38,300 | 38300--40140 | USD a year | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-ooh-look | United States, projected change in jobs 2025--2035: slaughterers and meat packers 2, cutters and trimmers 6, all meat processing workers 4; about 39,800 openings a year; cutting is not easily automated, machines limit the need for slaughterers | 2 / 6 | % | US-OOH-MEAT | 2026-12-22 |
| meatpw:us-tasks | United States, slaughterers and meat packers: remove bones and cut meat into standard cuts; tend assembly lines, making a few of the many cuts that a carcass needs; shackle, bleed, open, eviscerate and trim | 5 | tasks | US-ONET-SL | 2026-12-22 |
| meatpw:us-tasks-c | United States, cutters and trimmers: cut and trim with knives, saws and bandsaws; weigh and tag; inspect for defects and bruises; separate meat and by-products; prepare cuts for retail | 5 | tasks | US-ONET-CT | 2026-12-22 |
| meatpw:us-ppe | United States, slaughterers and meat packers who wear common protective equipment every day | 96 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-stand | United States, slaughterers and meat packers who stand almost all the time 77; cutters and trimmers 100 | 77 / 100 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-pace | United States, slaughterers and meat packers for whom keeping pace with the equipment is extremely important 57, important 20 | 57 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-week | United States, slaughterers and meat packers who work more than 40 hours a week 58, 40 hours 26 | 58 / 26 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-serious | United States, slaughterers and meat packers for whom an error would be extremely serious 39, serious 49 | 39 / 49 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-team | United States, slaughterers and meat packers for whom work in a team is extremely important 62, very important 32 | 62 / 32 | % | US-ONET-SL | 2026-12-22 |
| meatpw:us-rep | United States, cutters and trimmers making repetitive motions almost all the time | 89 | % | US-ONET-CT | 2026-12-22 |
| meatpw:us-press | United States, cutters and trimmers under time pressure every day | 86 | % | US-ONET-CT | 2026-12-22 |
| meatpw:us-cold | United States, cutters and trimmers exposed to very hot or cold temperatures every day | 62 | % | US-ONET-CT | 2026-12-22 |
| meatpw:uk-coc | England and Wales: a certificate of competence, or a temporary one, is needed to handle, restrain, stun, shackle or bleed animals, to check stunning and to slaughter by religious rite in an approved slaughterhouse; it names the operation, the animals and, for stunning, the equipment | 1 rule | rule | UK-COC | 2026-12-22 |
| meatpw:uk-coc-age | England and Wales, minimum age for the certificate; at 16 or 17 only for the care of animals before restraint and for shackling live poultry | 18 | years | UK-COC | 2026-12-22 |
| meatpw:uk-coc-fee | England and Wales, fee of the first full certificate of competence | 25 | GBP | UK-COC-FULL | 2026-12-22 |
| meatpw:uk-coc-temp | England and Wales, temporary certificate: for a worker registered on an approved course and supervised by a holder of the full certificate, valid for | 3 | months | UK-COC-TEMP | 2026-12-22 |
| meatpw:uk-app | England: the level-2 abattoir worker apprenticeship (typical length 16 months) was retired on 18 April 2024 | 16 | months | UK-SE-LIST | 2026-12-22 |
| meatpw:uk-hse | Great Britain, main causes of injury and ill health in work with meat, poultry and fish: hand tools including knives, especially during boning; lifting heavy and awkward loads; wet or greasy floors; machines such as bandsaws, derinders and skinning machines; upper-limb disorders from cutting and boning; noise; infections; long work at low temperature | 10 | causes | UK-HSE-FOOD | 2026-12-22 |
| meatpw:uk-place | United Kingdom: the ASHE group 5431 Butchers taken for the worker trained with the knife, instead of the group of food process operatives (8111), chosen by this book | 5431 | SOC 2020 | ONS-ASHE-T14 | 2026-12-22 |
| meatpw:fr-inrs | France, meat industry: accidents at work 2 to 3 times the national average; slaughter and cutting in 2008: 150 accidents with days off per 1,000 employees, against 38 on average; high turnover and absence | 150 / 38 | per 1,000 employees | FR-INRS-V | 2026-12-22 |
| meatpw:fr-inrs-slip | France, meat industry, share of slips and falls on the level in accidents with days off | 20 | % | FR-INRS-V | 2026-12-22 |
| meatpw:fr-inrs-knife | France, meat industry: a knife that is badly kept loses its edge quickly, so that the movements become more numerous and harder; sharpening is to be part of the working time and posts are to rotate | 1 rule | rule | FR-INRS-V | 2026-12-22 |
| meatpw:fr-cqp | France, CQP Opérateur en première transformation des viandes, level 3: slaughter line, carcass preparation, tripe and offal; candidates are attached to a firm of the meat branch; a certificate of competence for the protection of animals at killing may be asked, depending on the task | 3 | level | FR-RNCP-42067 | 2026-12-22 |
| meatpw:nl-cao | Netherlands, meat-products agreement, monthly pay from 1 March 2026 for 36 hours a week, group D by years in the job: 1: 2,452.48; 2: 2,828.11; 3: 2,887.99; 4: 2,915.21; 5: 2,945.15; 6: 2,975.09; 7: 3,002.31; 8: 3,032.26; 9: 3,059.48 | 2452.48--3059.48 | EUR a month | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-cao-g | Netherlands, same agreement, top step of other groups: C 3,026.81; E 3,092.14; F 3,116.64; G 3,192.85 | 3026.81--3192.85 | EUR a month | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-groups | Netherlands, same agreement: group C simple work in stables, slaughterhouse and gut room; D routine workers who carry out several operations, such as trimmers of hams and shoulders; E skilled all-round workers; G those who lead a small group in the cutting halls | 4 | groups | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-shift | Netherlands, same agreement, supplement for work in two shifts 14, in three shifts 20 | 14 / 20 | % | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-hol | Netherlands, same agreement, holiday allowance | 8 | % | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-place | Netherlands: the meat worker placed in group D from entry to ten years, first step at entry, assumed by this book | D | group | NL-FNV-VLEES | 2026-12-22 |
| meatpw:nl-mbo | Netherlands, Medewerker versindustrie, mbo level 2: production work with meat, poultry, fish, fruit and vegetables, and the slaughter of cattle, calves or pigs; average length | 2 | years | NL-SBB-VERS | 2026-12-22 |
| meatpw:es-cao | Spain, meat industries, yearly pay 2025: assistants 20,459.93 (20,459.925 in the table); second-class workers 21,083.40; first-class workers 21,393.23 (21,393.225); foremen 22,615.10; labourers 19,804.15; made definitive in February 2026, no table of 2026 found | 20459.93--21393.23 | EUR a year | ES-BOE-CARN | 2026-12-22 |
| meatpw:es-def | Spain, meat industries: the provisional tables of 2025 became the definitive ones, the base of any rise for 2026 | 1 rule | rule | ES-BOE-CARN26 | 2026-12-22 |
| meatpw:es-week | Spain, meat industries, yearly working time from 2025 | 1748 | hours a year | ES-BOE-CARN | 2026-12-22 |
| meatpw:es-place | Spain, meat agreement: assistant at entry, second-class worker after two or three years, first-class from five years, assumed by this book | 3 | steps | ES-BOE-CARN | 2026-12-22 |
| meatpw:es-cert | Spain, professional certificate INAI0208 Sacrificio, faenado y despiece de animales, level 2: total hours, 80 of them in a firm | 470 | hours | ES-RD646 | 2026-12-22 |
| meatpw:pt-ancave | Portugal, poultry slaughter and processing, pay table of the agreement published on 8 March 2026: group VI (meat-processing operator) 930; group V 934; group I (slaughterhouse foreman) 1,056; the seniority supplement is only for workers hired before May 2014 | 930--1056 | EUR a month | PT-BTE9 | 2026-12-22 |
| meatpw:pt-ancave-n | Portugal, same agreement: firms 46 and workers 6,500 covered; 40 hours a week | 6500 | workers | PT-BTE9 | 2026-12-22 |
| meatpw:pt-do | Portugal, same agreement, meat-processing operator: cuts carcasses into pieces, bones and cleans them with the right techniques and tools, and takes part in processing | 1 | definition | PT-BTE9 | 2026-12-22 |
| meatpw:br-cold | Brazil, slaughter and meat processing: after 1 hour 40 minutes of continuous work in an artificially cold place, rest of | 20 | minutes | BR-NR36 | 2026-12-22 |
| meatpw:br-pause | Brazil, same standard, pauses for repetitive or straining work: 20 minutes in a day of up to 6 hours, 45 up to 7 hours 20, 60 up to 8 hours 48, in parts of 10 to 20 minutes, counted as working time | 20--60 | minutes a day | BR-NR36 | 2026-12-22 |
| meatpw:br-mag | Brazil, federal short course Magarefe (slaughterman), entry without completed lower secondary school | 200 | hours | BR-FIC | 2026-12-22 |
| meatpw:br-oper | Brazil, federal short course Operador de Processos de Produção de Carnes e Derivados, entry without completed primary school | 390 | hours | BR-FIC | 2026-12-22 |
| meatpw:sa-cert | Saudi Arabia: a slaughterer holds a professional certificate that authorises slaughter and a valid health certificate; slaughterhouse workers are examined before they are hired, and again regularly, and know the requirements of slaughter under Sharia | 1 rule | rule | SA-MEWA-AGR | 2026-12-22 |
| meatpw:id-ugm | Indonesia, training of halal slaughterers with a competence test at Universitas Gadjah Mada, May 2025, 44 participants | 3 | days | ID-UGM | 2026-12-22 |
| meatpw:id-need | Indonesia: the halal agency says that demand for certified halal slaughterers rose significantly once halal certification became compulsory; the national work competency standard is the reference | 1 rule | rule | ID-BPJPH | 2026-12-22 |
| meatpw:in-meat | India, food-industry skill council: food-safety training Advance for Meat Products among its courses | listed | rule | IN-FICSI | 2026-12-22 |
| meatpw:fr-cap | France, CAP boucher in two years as an apprentice: 12 weeks a year at the centre, 40 in the firm; it leads to a butcher's shop, the meat counter of a supermarket, a processing workshop, an industrial firm or a canteen kitchen | 2 | years | FR-CMAB | 2026-12-22 |
| meatpw:fr-cap-out | France, CAP boucher, only by apprenticeship: 5,590 apprentices in 2021/22, 128 training centres in 2021, 81 % passed in 2021; 48 % went on studying, and the employment rate six months after the course was 68 % | 5590 | apprentices | FR-OBSAL | 2026-12-22 |
