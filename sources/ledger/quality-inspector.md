# Ledger --- Quality inspector (prefix `qinsp`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the quality controller); Nuclep (inspection under supervision, then technical
quality work); the national wages of occupation 51-9061 (United States); ASHE 8143 and the careers service for Britain.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `cncmac` (Dutch and Spanish machining courses, whose measuring part is the inspector's).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS624E | INSEE, PCS 2003, unit 624e, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/624e |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-9061, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9061.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| FR-RNCP40391 | France compétences, RNCP40391, CQP Agent de contrôle qualité dans l'industrie | https://www.francecompetences.fr/recherche/rncp/40391/ |
| IN-DGT-AQI | Directorate General of Training, Automotive Quality Inspection Technician, Flexi-MoU scheme, 2025 | https://dgt.gov.in/sites/default/files/2025-06/Automotive_Quality_Ins_Tech_Flexi.pdf |
| PT-AIM10-Q | Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| US-OPM-INSP | Office of Personnel Management, Federal Wage System job grading standard for Inspectors, April 1982 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/functional-guides/fwsinsp.pdf |
| US-ONET-QI | O*NET OnLine, Inspectors, Testers, Sorters, Samplers, and Weighers 51-9061.00 | https://www.onetonline.org/link/details/51-9061.00 |
| ONET-W-QI | O*NET OnLine, local wages 51-9061, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-9061.00 |
| UK-NCS-QC | National Careers Service, job profile Quality control officer | https://nationalcareers.service.gov.uk/job-profiles/quality-control-assistant |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| qinsp:fr-pcs | France, INSEE's list of trades for unit 624E (skilled workers for inspection and tests in mechanics) names: Contrôleur qualité (mécanique); Contrôleur de fabrication (mécanique) | 624E | unit | INSEE-PCS624E | 2026-12-23 |
| qinsp:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 624E skilled workers for inspection and tests in mechanics, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qinsp:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (qinsp:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qinsp:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (qinsp:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qinsp:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (qinsp:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qinsp:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (qinsp:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| qinsp:us-oes | United States, wages of inspectors, testers, sorters, samplers and weighers (SOC 51-9061), May 2025: P10 35,510, P25 39,890, median 48,570, P75 61,440, P90 77,860 | 48570 | USD a year | ONET-W | 2026-12-22 |
| qinsp:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (qinsp:us-oes) | 35510 | USD a year | ONET-W | 2026-12-22 |
| qinsp:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (qinsp:us-oes) | 39890 | USD a year | ONET-W | 2026-12-22 |
| qinsp:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (qinsp:us-oes) | 44230 | USD a year | ONET-W | 2026-12-22 |
| qinsp:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (qinsp:us-oes) | 48570 | USD a year | ONET-W | 2026-12-22 |
| qinsp:fr-place | France, national metalworking agreement: an inspector placed in class 3 at entry, 4 after two years, 5 after five, 6 to 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET | 2026-12-22 |
| qinsp:nl-place | Netherlands, metal and engineering agreement: an inspector placed in group D, then in group E from five years, assumed by this book | D / E | groups | IP-NL-MT | 2026-12-22 |
| qinsp:es-place | Spain, Madrid metal agreement: group 6 at entry, 5 after two years, 4 from five, assumed by this book | 6 / 5 / 4 | groups | IP-ES-MET | 2026-12-22 |
| qinsp:br-place | Brazil, Nuclep: quality inspection under supervision is work of categories E and F, asked with two and three years of experience; technical work in quality control starts in category G, with four years, and goes on in H, with six | E / G / H | categories | IP-BR-NUCP | 2026-12-22 |
| qinsp:fr-job | France, quality control agent: works from precise instructions (control plan, standards, grids of criteria and tolerances); decides with measuring instruments, comparison or judgement whether the product conforms; accepts, rejects or sends to rework | 1 | description | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-params | France, same sheet: a control is set by the features of the product, the method (measuring, comparing, judging), the frequency (every part, or samples), the type (destructive or not) and the instruments | 5 | parameters | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-nc | France, same sheet: isolates and labels parts that do not conform, follows the rules of alert and decision, scraps them, records the controls on the follow-up sheets, proposes improvements | 1 | list | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-where | France, same sheet: at the reception of goods, during production or at the end; by eye, by touch, by measuring; also in a warehouse, or in a laboratory with tests of elasticity, resistance, grade of the metal | 3 | places | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-jobs | France, same sheet: production, final or reception inspector, QC operator, spectrometer operator, laboratory agent in metallurgy; some firms add their own authorisations | 6 | jobs | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-in | France, same sheet: level 3; training starts after the candidate's skills have been placed against the certificate; assessed at work and before a panel | 3 | level | FR-RNCP40391 | 2026-12-22 |
| qinsp:fr-stat | France, same certificate: 143 people certified in 2023; six months later 71 % in work, 58 % in this trade; 53 % in this trade after two years | 143 / 71 / 58 / 53 | people / % / % / % | FR-RNCP40391 | 2026-12-22 |
| qinsp:pt-post | Portugal, metalworking agreement: the quality controller (controlador de qualidade) carries out the procedures that guarantee the quality of raw materials and finished products, detects and reports possible defects, may write simple reports; grades 7 to 9 | 7--9 | grades | PT-AIM10-Q | 2026-12-22 |
| qinsp:in-cts | India, Automotive Quality Inspection Technician: two years, 3,180 hours, of them 1,740 on the job in a plant; after class 10, from 18 years; 20 trainees in a unit | 3180 / 1740 / 20 | hours / hours / trainees | IN-DGT-AQI | 2026-12-22 |
| qinsp:in-know | India, same course, job role: knows the difference between accuracy and precision, measures on a surface plate, reads blueprints, tells critical from major and minor characteristics, works out sample sizes and pulls random samples, reports parts that do not conform, understands traceability | 1 | list | IN-DGT-AQI | 2026-12-22 |
| qinsp:in-course | India, same course: first the assembly of engines and vehicle bodies, then quality control circles, checks of incoming material, of the final line, shipment audits and reports | 2 | years | IN-DGT-AQI | 2026-12-22 |
| qinsp:in-next | India, same course: may become senior technician, supervisor, manager, or instructor | 4 | posts | IN-DGT-AQI | 2026-12-22 |
| qinsp:us-fws | United States, federal standard for inspectors of trade work: grades 5 to 15 by three factors: situation, responsibility, skill and knowledge; situation A, simple products and simple instruments, grades 5 to 9; situation B, close tolerances and precision gauges, 8 to 12; situation C, complete complex systems, 11 to 15 | 5--15 | grades | US-OPM-INSP | 2026-12-22 |
| qinsp:us-judge | United States, same standard, situation B: instructions are complicated and do not always fit completely; the inspector judges parts close to the tolerance and the fit of dimensions that depend on each other | 1 | rule | US-OPM-INSP | 2026-12-22 |
| qinsp:us-ex | United States, same standard, examples: packing inspector grade 5 to 7, bearing inspector grade 9, painting and small arms inspectors grade 10, automotive and aircraft sheet metal inspectors grade 11, piping systems grade 13 | 7--14 | grades | US-OPM-INSP | 2026-12-22 |
| qinsp:us-bear | United States, same standard, bearing inspector, grade 9: inspects by eye, touch, ear and gauge; looks for heat marks, fatigue, corrosion, cracks, odd noises and vibration; measures taper, runout, clearance and roughness; checks that the instruments are calibrated; keeps control charts; works alone with little technical help | 9 | grade | US-OPM-INSP | 2026-12-22 |
| qinsp:us-bear-phys | United States, same example: sits, walks and stands; lifts 9 to 14 kg, at times 23; often in clean rooms with coverall, hood and gloves; fumes of solvents, burns from heated parts, cuts | 9--14 / 23 | kg | US-OPM-INSP | 2026-12-22 |
| qinsp:us-code | United States, same standard: an inspector's job has the same occupational code as the trade inspected; the work asks for a full knowledge of that trade | 1 | rule | US-OPM-INSP | 2026-12-22 |
| qinsp:us-tasks | United States, inspectors and testers: discard or reject, mark items with grade or status, measure with rulers, calipers, gauges or micrometers, tell supervisors about problems, analyse test data, compare arriving materials with the order, clean and calibrate instruments, write reports | 1 | list | US-ONET-QI | 2026-12-22 |
| qinsp:us-ctx | United States, same group: safety equipment every day 93; contaminants every day 69; halls without climate control every day 66; disturbing noise every day 52; standing almost all the time 41; time pressure every day 27 | 93 / 69 / 66 / 52 / 41 / 27 | % | US-ONET-QI | 2026-12-22 |
| qinsp:us-exact | United States, same group: exactness extremely or very important 60 + 36; teamwork extremely or very important 64 + 22; constant contact with others 57 | 96 / 86 / 57 | % | US-ONET-QI | 2026-12-22 |
| qinsp:us-week | United States, same group: more than 40 hours a week 51, 40 hours 49; regular schedule 74 | 51 / 49 / 74 | % | US-ONET-QI | 2026-12-22 |
| qinsp:us-entry | United States, same group: a new hire needs a high-school diploma in 70 % of the answers, a certificate after it in 27 % | 70 / 27 | % | US-ONET-QI | 2026-12-22 |
| qinsp:us-emp | United States, same group: 602,000 employees in 2025; average growth to 2035 (3 to 4 %); 66,700 openings a year | 602000 / 66700 | employees / openings | US-ONET-QI | 2026-12-22 |
| qinsp:uk-job | United Kingdom, quality control officer: inspects and tests products and processes, checks that standards are met, finds gaps, reports to managers; laboratory, factory, office or visits | 1 | list | UK-NCS-QC | 2026-12-22 |
| qinsp:uk-week | United Kingdom, same job: 37 to 42 hours a week, evenings, weekends, shifts | 37--42 | hours a week | UK-NCS-QC | 2026-12-22 |
| qinsp:uk-route | United Kingdom, same job: start as a quality control assistant and train on the job; or a Quality Practitioner higher apprenticeship (level 4), 1 to 2 years, with 4 or 5 GCSEs at grades 9 to 4 and A levels; or a foundation degree or degree | 1--2 | years | UK-NCS-QC | 2026-12-22 |
| qinsp:uk-pay | United Kingdom, same job, starter to experienced | 25000--40000 | GBP a year | UK-NCS-QC | 2026-12-22 |
| qinsp:uk-next | United Kingdom, same job: quality manager, consultant, research; also health and safety, project management, business analysis | 6 | posts | UK-NCS-QC | 2026-12-22 |
| qinsp:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8143 Routine inspectors and testers, full-time employee jobs, gross annual pay: P10 24,826.9; P25 28,161.1; median 34,363.9; P60 37,665.5; P75 44,009.9 | 34363.9 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qinsp:uk-est-0 | Estimate, United Kingdom, entry: the tenth percentile of routine inspectors and testers (qinsp:uk-ashe) | 24826.9 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qinsp:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the same group (qinsp:uk-ashe) | 28161.1 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qinsp:uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (qinsp:uk-ashe) | 34363.9 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| qinsp:uk-est-10 | Estimate, United Kingdom, 10 years: from the sixtieth percentile of the same group to the careers service's figure for an experienced worker (qinsp:uk-pay) | 37665.5--40000 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
