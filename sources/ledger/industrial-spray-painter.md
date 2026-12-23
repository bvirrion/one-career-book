# Ledger --- Industrial spray painter (prefix `spray`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the painter); Nuclep; painter posts of Cochin Shipyard; the national wages of occupation 51-9124 (United States); for Britain the careers service and ASHE 5323. Vehicle refinishing is the vehicle paint technician's.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `surft` (Spanish certificate), `boat` (Cochin Shipyard).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS624F | INSEE, PCS 2003, unit 624f, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/624f |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9124, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9124.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-US-FWS | Federal wage schedule, Norfolk area, November 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| FR-RNCP41815 | France compétences, RNCP41815, Peintre industriel | https://www.francecompetences.fr/recherche/rncp/41815/ |
| FR-CIDJ-PN | CIDJ, Peintre en construction navale | https://www.cidj.com/s-orienter/metiers/peintre-en-construction-navale |
| FR-AFPA-PI | Afpa, CQP Peintre industriel | https://www.afpa.fr/certificat-de-qualification-professionnelle/cqp-peintre-industriel |
| NL-SBB-LAK | SBB, certificate supplement Industrieel lakverwerker, crebo 25010, July 2015 | https://s-bb.nl/media/rtaoqu2p/industrieel-lakverwerker-25010-1516-nl-juli2015.pdf |
| ES-BOE-TS | Real Decreto 684/2011, Anexo IV, Tratamientos Superficiales FMEH0309 | https://www.boe.es/buscar/doc.php?id=BOE-A-2011-10534 |
| IN-DGT-IP | Directorate General of Training, Industrial Painter, Craftsmen Training Scheme | https://www.dgt.gov.in/sites/default/files/2024-12/Industrial%20Painter_CTS2.0_NSQF-3.5.pdf |
| IN-CSL-P | Cochin Shipyard, permanent ITI workmen, notice 2025/6 of 5 January 2026 (as read for `boat`) | sources/ledger/boat-builder.md |
| IN-CSL-C | Cochin Shipyard, contract workmen, notice 2025/14 of 20 January 2026 (as read for `boat`) | sources/ledger/boat-builder.md |
| US-OPM-4102 | Office of Personnel Management, job grading standard for Painting, 4102, November 1969 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/4100/fws4102.pdf |
| US-OPM-5423 | Office of Personnel Management, job grading standard for Sandblasting, 5423 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5400/fws5423.pdf |
| US-ONET-SP | O*NET OnLine, Coating, Painting, and Spraying Machine Setters, Operators, and Tenders 51-9124.00 | https://www.onetonline.org/link/details/51-9124.00 |
| ONET-W-SP | O*NET OnLine, local wages 51-9124, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9124.00 |
| UK-SE-0963 | Skills England, ST0963, Surface finisher, level 3 | https://skillsengland.education.gov.uk/apprenticeships/st0963-v1-0 |
| UK-NCS-PS | National Careers Service, job profile Paint sprayer | https://nationalcareers.service.gov.uk/job-profiles/paint-sprayer |
| UK-HSE-ISO | Health and Safety Executive, Working with isocyanate paints | https://www.hse.gov.uk/MVR/bodyshop/isocyanates.htm |
| UK-HSE-MR2 | Health and Safety Executive, sheet MR2, Spraying two-pack products in a spray booth or room | https://www.hse.gov.uk/pubns/guidance/mr2.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| spray:fr-pcs | France, INSEE's list of trades for unit 624F (skilled workers in heat and surface treatment of metals) names: Peintre au pistolet (industrie); Peintre carrossier (industrie) | 624F | unit | INSEE-PCS624F | 2026-12-23 |
| spray:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 624F skilled workers in heat and surface treatment of metals, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| spray:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (spray:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| spray:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (spray:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| spray:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (spray:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| spray:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (spray:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| spray:us-oes | United States, wages of coating, painting and spraying machine setters, operators and tenders (SOC 51-9124), May 2025: P10 36,260, P25 40,590, median 48,250, P75 59,680, P90 74,730 | 48250 | USD a year | ONET-W | 2026-12-22 |
| spray:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (spray:us-oes) | 36260 | USD a year | ONET-W | 2026-12-22 |
| spray:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (spray:us-oes) | 40590 | USD a year | ONET-W | 2026-12-22 |
| spray:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (spray:us-oes) | 44420 | USD a year | ONET-W | 2026-12-22 |
| spray:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (spray:us-oes) | 48250 | USD a year | ONET-W | 2026-12-22 |
| spray:fr-place | France, national metalworking agreement: a painter placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET | 2026-12-22 |
| spray:nl-place | Netherlands, metal and engineering agreement: a painter placed in group C, then in group D from five years, assumed by this book | C / D | groups | IP-NL-MT | 2026-12-22 |
| spray:es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET | 2026-12-22 |
| spray:pt-post | Portugal, metalworking agreement: the painter (pintor) in grades 7 to 10; the years for each grade are assumed by this book | 7--10 | grades | IP-PT-AIM10 | 2026-12-22 |
| spray:br-place | Brazil, Nuclep: blasting and painting of metal are among the work of categories D to G; D after two years, F after five, G after ten, by the experience asked | A / D / F / G | categories | IP-BR-NUCP | 2026-12-22 |
| spray:in-csl-con | India, Cochin Shipyard, contract workmen, January 2026: painter, 11 posts; ITI certificate and three years of experience; 23,300 a month and up to 5,830 for extra hours | 23300 | INR a month | IN-CSL-C | 2026-12-22 |
| spray:in-csl-perm | India, Cochin Shipyard, permanent workmen, January 2026: painter, 9 posts, grade W6 (total at the start as for the shipwright, boat:in-csl-perm); class 10, ITI and national apprenticeship certificate as painter, fitter or sheet metal worker, five years as a marine painter in a yard or an engineering company | 41795 | INR a month | IN-CSL-P | 2026-12-22 |
| spray:fr-job | France, industrial painter: in a workshop, mostly in a ventilated booth, or on a site; on metal, plastic, composites or wood; in industry, aircraft, protection against rust; follows the technical documents and makes the records needed for tracing | 1 | description | FR-RNCP41815 | 2026-12-22 |
| spray:fr-tasks | France, same sheet: prepares the surface by hand or with tools, masks, prepares one- and two-component paints, sprays liquid or powder paint with a gun, keeps drying and curing times, checks, analyses faults, retouches with gun or brush | 8 | activities | FR-RNCP41815 | 2026-12-22 |
| spray:fr-need | France, same sheet: industrial painting firms of all branches are permanently looking for qualified staff | 1 | statement | FR-RNCP41815 | 2026-12-22 |
| spray:fr-jobs | France, same sheet: also lacquerer, powder coater, blaster-painter, painter in shipbuilding or on metal structures, retoucher, varnisher; metal, plastics, boat and wood industries | 14 | jobs | FR-RNCP41815 | 2026-12-22 |
| spray:fr-stat | France, same certificate: 165 people certified in 2023 and 110 in 2022; in work after six months 82 % and 78 %; in this trade 70 % and 69 %; in this trade after two years 64 % and 64 % | 165 / 82 / 70 / 64 | people / % / % / % | FR-RNCP41815 | 2026-12-22 |
| spray:fr-navy | France, ship painter: blasts with sand, sands, degreases, marks out; sprays from a set distance and angle for an even layer; paints guard against rust, and a smooth hull burns less fuel | 1 | description | FR-CIDJ-PN | 2026-12-22 |
| spray:fr-navy-cond | France, ship painter: often on high scaffolding or in a varnishing booth; many products are toxic; protective clothing, and a mask when spraying | 1 | statement | FR-CIDJ-PN | 2026-12-22 |
| spray:fr-navy-pay | France, ship painter: a beginner is paid the legal minimum | 1 | statement | FR-CIDJ-PN | 2026-12-22 |
| spray:fr-navy-study | France, ship painter: no basic diploma of its own; close ones are the CAP of car painter, boat maintenance or coating painter, a BP or a bac pro; later laminator or filler of hulls | 1 | list | FR-CIDJ-PN | 2026-12-22 |
| spray:fr-afpa | France, Afpa, CQP Peintre industriel (metal industry certificate PI 0128): about 4 months, 595 hours, with 6 weeks in a firm; 8,855 euros, often paid by a public body or a firm; for job seekers | 595 | hours | FR-AFPA-PI | 2026-12-22 |
| spray:fr-afpa-in | France, same course: asks for reading, writing and counting, and no allergy to dust or solvents; seven sessions planned on 22 December 2026 | 7 | sessions | FR-AFPA-PI | 2026-12-22 |
| spray:nl-len | Netherlands, same qualification: average length 2 years, 3,200 hours of study; entry with a vmbo diploma of the basic path or a course of the same level | 2 | years | NL-SBB-LAK | 2026-12-22 |
| spray:nl-paths | Netherlands, same qualification: mostly at school with 20 to 60 % of practice, or four days a week in a training firm and one at school | 2 | paths | NL-SBB-LAK | 2026-12-22 |
| spray:nl-sbb | Netherlands, Industrieel lakverwerker, mbo level 2: prepares the work and the surface, applies lacquer, paint or powder, cleans up, hands over | 2 | level | NL-SBB-LAK | 2026-12-22 |
| spray:nl-where | Netherlands, same qualification: machines, furniture, household goods, bicycles, doors and stairs; ships, containers, bridges, pylons; yachts; aircraft bodies, inside and outside | 1 | list | NL-SBB-LAK | 2026-12-22 |
| spray:nl-next | Netherlands, same qualification: may specialise in aircraft, powder, metal protection, yachts or lacquer; next step skilled painter at level 3 | 5 | specialities | NL-SBB-LAK | 2026-12-22 |
| spray:es-mod | Spain, certificate Tratamientos Superficiales, module on painting and finishing: 170 hours, of them 80 on work with the equipment | 170 / 80 | hours | ES-BOE-TS | 2026-12-22 |
| spray:es-control | Spain, same module: the painter sets distance, pressure and nozzle, watches humidity, temperature and drying time; the paint has a limited life once mixed; checks that the layer is even and without marks; does not start the plant unless the protection against toxic air is on | 1 | list | ES-BOE-TS | 2026-12-22 |
| spray:in-cts | India, trade Industrial Painter: one year, 1,200 hours and 150 in industry or on a project; after class 10; from 14 years; 24 trainees in a unit | 1200 / 150 / 24 | hours / hours / trainees | IN-DGT-IP | 2026-12-22 |
| spray:in-course | India, same trade: wood, sheet metal, pipes, some welding; cleaning and painting of metal; repair of paint guns; mixing paint, hardener and thinner in the right ratio; removing dents; powder coating; colour codes of pipes; quality tests of paint films | 1 | list | IN-DGT-IP | 2026-12-22 |
| spray:us-fws | United States, federal standard for painting: grade 7 paints by brush, roller and gun with materials mixed by precise directions, so that there are no runs or bare spots; grade 9 plans the work with little advice, mixes, tints and matches colours, builds up and levels surfaces, keeps to a set thickness | 7 / 9 | grades | US-OPM-4102 | 2026-12-22 |
| spray:us-tools | United States, same standard, grade 9: reads directions on epoxy, teflon, precoats and paint against marine growth; viscosity testers, thickness gauges for wet paint | 1 | list | US-OPM-4102 | 2026-12-22 |
| spray:us-phys | United States, same standard: works from ladders, scaffolds and platforms, in cramped places, inside and outside, at times in bad weather; carries up to 5 kg often, 18 kg and more at times; dirt, spray and fumes; cuts and bruises | 5 / 18 | kg | US-OPM-4102 | 2026-12-22 |
| spray:us-tasks | United States, painting and spraying machine workers: hold the gun, spray primers and top coats in set amounts, watch for blisters and streaks and correct the cause, take sprayers apart to clean them, fill hoppers, dispose of hazardous waste | 1 | list | US-ONET-SP | 2026-12-22 |
| spray:us-ctx | United States, same group: hands in use almost all the time 87; noise every day 79; contaminants every day 74; standing almost all the time 69; time pressure every day 68; hazardous conditions every day 58; special protection such as breathing equipment every day 55; very hot or cold every day 48 | 87 / 79 / 74 / 69 / 68 / 58 / 55 / 48 | % | US-ONET-SP | 2026-12-22 |
| spray:us-entry | United States, same group: usually a high-school diploma, though some posts ask for none | 1 | rule | US-ONET-SP | 2026-12-22 |
| spray:us-week | United States, same group: 40 hours a week 51, more 34; regular schedule 77 | 51 / 34 / 77 | % | US-ONET-SP | 2026-12-22 |
| spray:us-exact | United States, same group: exactness very or extremely important 65 + 16; repeated movements almost all the time 70; team work extremely or very important 47 + 22; work not automated at all 63 | 81 / 70 / 69 / 63 | % | US-ONET-SP | 2026-12-22 |
| spray:us-oes2 | United States, coating, painting and spraying machine workers, May 2025: P10 36,260; P25 40,590; median 48,250; P75 59,680; P90 74,730 | 48250 | USD a year | ONET-W-SP | 2026-12-22 |
| spray:us-blast | United States, federal standard for sandblasting, grade 5: runs a preset machine or cabinet, loads it, sets the timer, scrapes off what is left of tar, scale and paint, looks after the equipment | 5 | grade | US-OPM-5423 | 2026-12-22 |
| spray:uk-std | England, Surface finisher, level 3: boats, aircraft and vehicles, in wood, metal or composite; job titles from marine sprayer to aviation paint technician; works with production, quality staff, welders, boat builders and electricians | 3 | options | UK-SE-0963 | 2026-12-22 |
| spray:uk-duties | England, same standard: checks temperature and humidity against the maker's sheets; masks and blanks; measures wet and dry film thickness, matches colour; looks after booths and has the extraction tested; keeps application records; removes all masking at the end | 13 | duties | UK-SE-0963 | 2026-12-22 |
| spray:uk-ncs | United Kingdom, paint sprayer, typical week; weekends, shifts | 40--48 | hours a week | UK-NCS-PS | 2026-12-22 |
| spray:uk-app | United Kingdom, paint sprayer: advanced apprenticeships, Surface Finisher among them, take 2 to 3 years; usually 5 GCSEs at grades 9 to 4 with English and mathematics; college courses in body and paint work | 2--3 | years | UK-NCS-PS | 2026-12-22 |
| spray:uk-pay | United Kingdom, paint sprayer, starter to experienced | 23000--45000 | GBP a year | UK-NCS-PS | 2026-12-22 |
| spray:uk-next | United Kingdom, paint sprayer: senior technician, shift supervisor, quality control inspector, workshop manager, a business of one's own | 5 | posts | UK-NCS-PS | 2026-12-22 |
| spray:uk-iso | United Kingdom, paints with isocyanate: one of the main causes of occupational asthma reported; most of the vehicle sprayers diagnosed have to leave the industry; even a very low exposure can then trigger an attack | 1 | statement | UK-HSE-ISO | 2026-12-22 |
| spray:uk-iso-train | United Kingdom, same page: employers have a legal duty to see that every sprayer has completed the required training before using isocyanate paints; repeated at least every 5 years | 5 | years | UK-HSE-ISO | 2026-12-22 |
| spray:uk-iso-check | United Kingdom, same page: urine samples to check exposure, lung tests and skin checks; the visor stays down until the booth has cleared, because the mist is invisible | 3 | checks | UK-HSE-ISO | 2026-12-22 |
| spray:uk-booth | United Kingdom, sheet MR2: airline breathing apparatus for anyone in the booth during spraying and clearance; only trained and authorised people enter; the booth is kept under slight negative pressure; the clearance time is displayed | 1 | rule | UK-HSE-MR2 | 2026-12-22 |
| spray:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5323 Painters and decorators, full-time employee jobs, gross annual pay: P25 28,809.7; median 33,274.2; P75 39,739.4 | 33274.2 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| spray:uk-est-0 | Estimate, United Kingdom, entry: the National Living Wage for a full-time year (indpay:uk-floor), above the careers service's 23,000 | 24784.5 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| spray:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of painters and decorators (spray:uk-ashe) | 28810 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| spray:uk-est-5 | Estimate, United Kingdom, 5 years: the median of painters and decorators (spray:uk-ashe) | 33270 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| spray:uk-est-10 | Estimate, United Kingdom, 10 years: from that median to the careers service's figure for an experienced paint sprayer (spray:uk-pay) | 33270--45000 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
