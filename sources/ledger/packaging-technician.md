# Ledger --- Packaging technician (prefix `packtec`), Book 2, written 2026-12-22

Pay: indicative cells in France, the later points of Brazil, India, Indonesia, the US and the UK.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `foodop`, `machop`, `plineop`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9111, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9111.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-QUIG | XXI Convenio general de la industria química, group definitions (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BEML | BEML, operators on tenure basis, notice of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-PK | O*NET OnLine, Packaging and Filling Machine Operators and Tenders 51-9111.00, tasks and work context | https://www.onetonline.org/link/details/51-9111.00 |
| US-ONET-PKS | O*NET OnLine, summary of 51-9111.00 | https://www.onetonline.org/link/summary/51-9111.00 |
| US-ONET-PKT | O*NET OnLine, national employment trends, 51-9111.00 | https://www.onetonline.org/link/localtrends/51-9111.00 |
| US-ONET-PMMI | O*NET OnLine, certification PMMI Mechatronics: Mechanical Components 1 | https://www.onetonline.org/link/certinfo/9508-A |
| UK-NCS-PK | National Careers Service, job profile Packer | https://nationalcareers.service.gov.uk/job-profiles/packer |
| UK-NCS-PT | National Careers Service, job profile Packaging technologist | https://nationalcareers.service.gov.uk/job-profiles/packaging-technologist |
| UK-HSE-MACH | Health and Safety Executive, food processing machinery | https://www.hse.gov.uk/food/safety-hazards/machinery.htm |
| NL-FNV-ZOET | FNV, cao Zoetwarenindustrie, 1 October 2026 to 1 October 2027 | https://www.fnv.nl/getmedia/9ecf1202-4057-4d27-a229-58b30c11cd7c/1565-zoetwarenindustrie-cao-01-10-2024-tm-30-09-2026-v06052025.pdf?ext=.pdf |
| IP-PT-LAT | Portugal, dairy agreement 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| BR-FIC | Brazil, guide of federal short courses (as read for `indrt`) | sources/ledger/study-industrial-routes.md |
| IN-FICSI | Food Industry Capacity and Skill Initiative, list of qualifications with practical guides | https://www.ficsi.in/practical-guides |
| FR-CIDJ-LA | CIDJ, Conducteur de ligne de production alimentaire | https://www.cidj.com/s-orienter/metiers/conducteur-conductrice-de-ligne-de-production-alimentaire |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| packtec:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625F Autres opérateurs travaillant sur installations ou machines : industrie agroalimentaire, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| packtec:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (packtec:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| packtec:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (packtec:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| packtec:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (packtec:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| packtec:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (packtec:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| packtec:us-oes | United States, wages of Packaging and Filling Machine Operators and Tenders (SOC 51-9111), May 2025: P10 33,390, P25 36,850, median 43,220, P75 49,070, P90 60,030 | 43220 | USD a year | ONET-W | 2026-12-22 |
| packtec:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (packtec:us-oes) | 33390 | USD a year | ONET-W | 2026-12-22 |
| packtec:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (packtec:us-oes) | 36850 | USD a year | ONET-W | 2026-12-22 |
| packtec:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (packtec:us-oes) | 40040 | USD a year | ONET-W | 2026-12-22 |
| packtec:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (packtec:us-oes) | 43220 | USD a year | ONET-W | 2026-12-22 |
| packtec:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8139 Plant and machine operatives n.e.c., full-time employee jobs (11.0 thousand): gross annual pay, P25 26,759, P25 26,759, median 29,256 | 29256 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| packtec:uk-est-0 | Estimate, United Kingdom, 0 years: the 25th percentile of the full-time pay of the occupation (packtec:uk-ashe) | 26760 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| packtec:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (packtec:uk-ashe) | 26760 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| packtec:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (packtec:uk-ashe) | 28010 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| packtec:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (packtec:uk-ashe) | 29260 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| packtec:br-est-5 | Estimate, Brazil, 5 years: the entry range (indpay:br-imb-op, indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step): 2,096.15 x 1.03; 2,250.04 x 1.03 | 2159.03--2317.54 | BRL a month | IP-BR-IMB | 2026-12-22 |
| packtec:br-est-10 | Estimate, Brazil, 10 years: the entry range (indpay:br-imb-op, indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step): 2,096.15 x 1.0609; 2,250.04 x 1.0609 | 2223.81--2387.07 | BRL a month | IP-BR-IMB | 2026-12-22 |
| packtec:us-tasks | United States, packaging machine operators: watch the line for pile-ups, jams or glue that does not stick; stop, clear and reset machines; check that filled and packed products meet the standard; weigh and adjust; put on labels and lot numbers; remove rejects | 6 | tasks | US-ONET-PK | 2026-12-22 |
| packtec:us-titles | United States, job titles reported: closing machine operator, filler operator, packaging operator, packing machine operator, bundler | 5 | titles | US-ONET-PKS | 2026-12-22 |
| packtec:us-pace | United States, packaging machine operators for whom keeping pace with the equipment is extremely important | 69 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-press | United States, packaging machine operators under time pressure every day | 63 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-stand | United States, packaging machine operators who stand almost all the time 70, more than half the time 20 | 70 / 20 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-noise | United States, packaging machine operators exposed to distracting or uncomfortable noise every day | 56 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-rep | United States, packaging machine operators making repetitive motions almost all the time | 53 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-ppe | United States, packaging machine operators who wear common protective equipment every day | 81 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-haz | United States, packaging machine operators exposed to hazardous equipment every day | 64 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-auto | United States, packaging machine operators whose job is moderately automated 40, not at all automated 30 | 40 / 30 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-week | United States, packaging machine operators who work 40 hours a week 58, more than 40 hours 30 | 58 / 30 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-exact | United States, packaging machine operators for whom exactness is extremely important 48, very important 46 | 48 / 46 | % | US-ONET-PK | 2026-12-22 |
| packtec:us-jobs | United States, packaging and filling machine operators: jobs in 2025, 377,700; projected for 2035, 393,300 | 377700--393300 | jobs | US-ONET-PKT | 2026-12-22 |
| packtec:us-grow | United States, derived: change from 377,700 to 393,300 jobs (packtec:us-jobs), 15,600 / 377,700 | 4 | % | US-ONET-PKT | 2026-12-22 |
| packtec:us-entry | United States: a high-school diploma usually required | 1 rule | rule | US-ONET-PK | 2026-12-22 |
| packtec:us-pmmi | United States, certificate of the packaging-machinery trade association on mechanical components (shafts, belts, chains, cams, gears): an examination; no training after high school and no more than two years of experience required | 1 rule | rule | US-ONET-PMMI | 2026-12-22 |
| packtec:uk-pack | United Kingdom, packer: packs, checks samples, seals and labels, moves goods, keeps records; starter 23,000, experienced 28,000; 37 to 42 hours a week, evenings, weekends, shifts | 23000--28000 | GBP a year | UK-NCS-PK | 2026-12-22 |
| packtec:uk-pack-in | United Kingdom, packer: no set qualification; apprenticeship food and drink process operator, about a year, some GCSEs; full training at the start; vacancies often through agencies | 1 | year | UK-NCS-PK | 2026-12-22 |
| packtec:uk-tech | United Kingdom, packaging technologist, average pay shown: starter 25,000, experienced 40,000 | 25000--40000 | GBP a year | UK-NCS-PT | 2026-12-22 |
| packtec:uk-hse | Great Britain, food and drink industries, share of machinery accidents by machine: conveyors 30; palletisers and depalletisers, strapping and taping machines 4 each; wrapping machines 3; bottling machinery 2; cartoning, labelling and shrink-wrapping machines 1 each | 30 | % | UK-HSE-MACH | 2026-12-22 |
| packtec:uk-hse-when | Great Britain, food and drink industries: share of conveyor accidents that happen in normal operations, such as production and the clearing of blockages; guards with interlocks keep the machine from running when they are removed | 90 | % | UK-HSE-MACH | 2026-12-22 |
| packtec:uk-place | United Kingdom: the ASHE group 8139, other plant and machine operatives, taken for the technician who sets packaging machines; packers (9132) had a full-time median of 26,260; choice of this book | 8139 | SOC 2020 | UK-ASHE-T14 | 2026-12-22 |
| packtec:nl-zoet | Netherlands, confectionery agreement, group 5 (packing operator B), pay per period of four weeks from 1 October 2026: starter step 2,458; steps 0 to 7: 2,643; 2,860; 2,914; 2,968; 3,020; 3,082; 3,133; 3,196 | 2458--3196 | EUR a four-week period | NL-FNV-ZOET | 2026-12-22 |
| packtec:nl-zoet-g | Netherlands, same agreement, reference posts and pay from starter to top step: packer A, group 2, 2,345 to 2,864; packer B, group 3, 2,383 to 2,934; packing operator B, group 5; production operator B, group 6, 2,505 to 3,382 | 2345--3382 | EUR a four-week period | NL-FNV-ZOET | 2026-12-22 |
| packtec:nl-place | Netherlands: the packaging technician placed in group 5 of the confectionery agreement (its reference post packing operator B) from entry to ten years, assumed by this book | 5 | group | NL-FNV-ZOET | 2026-12-22 |
| packtec:es-place | Spain, chemical-industry agreement: placing of a packaging technician in group 2 at entry and group 3 from two years, assumed by this book from the group definitions (indpay:es-qui-def) | 2--3 | group | IP-ES-QUIG | 2026-12-22 |
| packtec:pt-place | Portugal, dairy agreement: production operator at entry, specialised production operator from two years, assumed by this book | 2 | steps | IP-PT-LAT | 2026-12-22 |
| packtec:br-emb | Brazil, federal short course Embalador (packer): prepares machines and post for packing and filling, packs, bales, weighs; entry with completed lower secondary school | 160 | hours | BR-FIC | 2026-12-22 |
| packtec:in-ficsi | India, qualifications of the food-industry skill council: Packing Machine Worker, level 3, 270 hours; Food Products Packaging Technician, level 4, 280 hours; Food Packaging Developer, level 5, 400 hours | 270--400 | hours | IN-FICSI | 2026-12-22 |
| packtec:us-more | United States, packaging machine operators: regulate flow, speed or temperature; feed spindles, conveyors and hoppers; replenish wrapping paper, plastic sheet, boxes, glue, ink and labels; clean, oil and make small repairs; count finished and rejected packs; stack or wrap the finished goods | 6 | tasks | US-ONET-PK | 2026-12-22 |
| packtec:us-raw | United States, packaging machine operators: remove damaged or inferior material before it is packed; tie, sew, glue or staple packs by hand where needed | 2 | tasks | US-ONET-PK | 2026-12-22 |
| packtec:fr-pla | France, operator of a food production and packing line: sets the machines to the specification, starts, watches and corrects the run; checks throughout; fills in the production records; most factories run in cycles of two or three crews (2x8, 3x8), weekends and public holidays possible | 1 | description | FR-CIDJ-LA | 2026-12-22 |
| packtec:fr-pla-pay | France, same job, gross monthly pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-LA | 2026-12-22 |
| packtec:fr-pla-fix | France, same job: makes the first diagnosis and routine maintenance, and reports major incidents to the maintenance technicians; in some firms coordinates a small team; after some years team leader, workshop or production coordinator, trainer, or, with further training, maintenance and quality | 5 | posts | FR-CIDJ-LA | 2026-12-22 |
| packtec:fr-pla-body | France, same job: long standing, repeated movements, heavy or bulky loads, noise of the machines; rooms at a controlled temperature, sometimes cold | 5 | demands | FR-CIDJ-LA | 2026-12-22 |
