# Ledger --- Sheet metal worker (prefix `sheetm`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the national wages of
occupation 47-2211 (United States); the British agreement of heating, ventilating and air-conditioning. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS623A | INSEE, PCS 2003, unit 623a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/623a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 47-2211, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/47-2211.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-UK-BESA | BESA and Unite, operative wage settlement 2025--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-RNCP41425 | France compétences, RNCP41425, CQP Opérateur en tôlerie | https://www.francecompetences.fr/recherche/rncp/41425 |
| FR-CIDJ-CH | CIDJ, Chaudronnier / Chaudronnière | https://www.cidj.com/s-orienter/metiers/chaudronnier-chaudronniere |
| FR-CIDJ-ME | CIDJ, Métallier / Métallière | https://www.cidj.com/s-orienter/metiers/metallier-metalliere |
| IN-DGT-SMW | Directorate General of Training, Sheet Metal Worker, Craftsmen Training Scheme | https://dgt.gov.in/sites/default/files/Sheet%20Metal%20Worker_CTS2.0_NSQF-3.pdf |
| US-OPM-3806 | Office of Personnel Management, job grading standard for Sheet Metal Mechanic, 3806, March 2007 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3806.pdf |
| US-ONET-SM | O*NET OnLine, Sheet Metal Workers 47-2211.00 | https://www.onetonline.org/link/details/47-2211.00 |
| UK-SE-0607 | Skills England, ST0607, Metal fabricator, level 3, version 1.3 | https://skillsengland.education.gov.uk/apprenticeships/st0607-v1-3 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| sheetm:fr-pcs | France, INSEE's list of trades for unit 623A (industrial boilermakers and sheet metal workers, forge and forming operators, tracers) names: Tôlier (industrie); Tôlier traceur | 623A | unit | INSEE-PCS623A | 2026-12-23 |
| sheetm:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 623A industrial boilermakers and sheet metal workers, forge and forming operators, tracers, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sheetm:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (sheetm:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sheetm:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (sheetm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sheetm:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (sheetm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sheetm:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (sheetm:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| sheetm:us-oes | United States, wages of sheet metal workers (SOC 47-2211), May 2025: P10 38,630, P25 47,830, median 61,800, P75 81,610, P90 105,650 | 61800 | USD a year | ONET-W | 2026-12-23 |
| sheetm:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (sheetm:us-oes) | 38630 | USD a year | ONET-W | 2026-12-23 |
| sheetm:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (sheetm:us-oes) | 47830 | USD a year | ONET-W | 2026-12-23 |
| sheetm:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (sheetm:us-oes) | 54820 | USD a year | ONET-W | 2026-12-23 |
| sheetm:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (sheetm:us-oes) | 61800 | USD a year | ONET-W | 2026-12-23 |
| sheetm:fr-place | France, national metalworking agreement: a sheet metal worker placed in classes 3 to 4 at entry, 4 to 5 after two years, 5 to 6 after five, 6 to 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET | 2026-12-22 |
| sheetm:nl-place | Netherlands, metal and engineering agreement: a sheet metal worker placed in group D, one below the machinist, assumed by this book | D | group | IP-NL-MT | 2026-12-22 |
| sheetm:es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years, groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET | 2026-12-22 |
| sheetm:pt-place | Portugal, metalworking agreement: metalworker (serralheiro civil, who makes and repairs metal structures and other metal elements) in grade 9 at entry, 8 after two years, 7 from five; the years are assumed by this book | 9--7 | grades | IP-PT-AIM10 | 2026-12-22 |
| sheetm:br-place | Brazil, Nuclep: cutting and forming of metal is in categories D to G, after support work in A to C; category D after two years, F after five, G after ten, by the experience asked | A / D / F / G | categories | IP-BR-NUCP | 2026-12-22 |
| sheetm:in-place | India: the two public companies hire fitters and welders; no sheet metal worker's post with a scale was found, and this book uses the same pay | 1 | assumption | IP-IN-BHEL | 2026-12-22 |
| sheetm:uk-place | United Kingdom, heating, ventilating and air-conditioning agreement: adult trainee at entry, installer to craftsperson after two years, craftsperson after five, senior craftsperson after ten; the grades for the years and a week of 37.5 hours are assumed by this book | 37.5 | hours a week | IP-UK-BESA | 2026-12-22 |
| sheetm:fr-cqp | France, CQP Opérateur en tôlerie, level 3: works with sheets, in general of steel and under 3 mm thick, for precision parts such as protective covers and cabinets; draws the flat shape on the sheet, cuts it with a guillotine shear, a nibbler or snips, and bends or rolls it | 3 | mm (under) | FR-RNCP41425 | 2026-12-22 |
| sheetm:fr-cqp-bend | France, same certificate: bending presses the sheet between a punch and a V-shaped die; the force is read from a chart; with several bends the order matters, or the worker is stuck and the part hits the machine | 1 | rule | FR-RNCP41425 | 2026-12-22 |
| sheetm:fr-cqp-auto | France, same certificate: works on manual or half-automatic machines, following the lines drawn, and also on automatic ones | 2 | kinds | FR-RNCP41425 | 2026-12-22 |
| sheetm:fr-cidj | France, chaudronnier-tôlier: draws the shapes on the sheet, cuts, bends, rolls, finishes, joins by welding and riveting; machines set by computer control, laser welding, cutting from a scan; must see volumes in space | 1 | list | FR-CIDJ-CH | 2026-12-22 |
| sheetm:fr-cidj-where | France, same sheet: ship, car, rail, aircraft, space and nuclear firms, and sheet metal firms that work for them; noise, almost always standing; may work in rotating shifts | 1 | statement | FR-CIDJ-CH | 2026-12-22 |
| sheetm:fr-cidj-study | France, same sheet: CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Technicien en chaudronnerie industrielle; BTS after it; extra authorisations may be asked in some fields such as nuclear welding | 3 | levels | FR-CIDJ-CH | 2026-12-22 |
| sheetm:fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum for a worker, about 2,000 for a technician | 2000 | EUR a month | FR-CIDJ-CH | 2026-12-22 |
| sheetm:fr-metal | France, métallier: with a further certificate may become team or workshop leader; in small craft firms may start a business | 1 | statement | FR-CIDJ-ME | 2026-12-22 |
| sheetm:in-ctsm | India, ITI trade Sheet Metal Worker: one year, 1,200 hours and 150 in a firm or project; entry after class 10; 20 trainees a unit; marking, shearing, bending, riveting, soldering and several kinds of welding | 1200 | hours | IN-DGT-SMW | 2026-12-22 |
| sheetm:in-metals | India, same document: sheet steel, copper, tin, brass, aluminium, zinc and galvanised iron | 7 | metals | IN-DGT-SMW | 2026-12-22 |
| sheetm:us-fws | United States, federal standard for sheet metal work: grade 8 makes objects with straight edges and regular curves, under guidance; grade 10 develops patterns for ducts, bulkheads, airframes with irregular angles and curves; grade 11 makes one-of-a-kind items and prototypes for ships and aircraft | 8--11 | grades | US-OPM-3806 | 2026-12-22 |
| sheetm:us-pattern | United States, same standard: patterns are worked out with shop mathematics: parallel lines, radial lines and triangles | 3 | methods | US-OPM-3806 | 2026-12-22 |
| sheetm:us-seam | United States, same standard, grade 8: joins by folded seams, bolts, screws, rivets, spot welds and solder; tools from snips and hammers to shears, folders and brakes | 6 | ways | US-OPM-3806 | 2026-12-22 |
| sheetm:us-risk | United States, same standard, grade 8: climbs, bends, crawls, works in confined spaces for long periods; often lifts up to 9 kg, at times 23 kg with help; cuts, bruises, muscle strains, falls from ladders and scaffolds | 9 / 23 | kg | US-OPM-3806 | 2026-12-22 |
| sheetm:us-air | United States, same standard: work may be outdoors, in parked aircraft or in noise | 1 | statement | US-OPM-3806 | 2026-12-22 |
| sheetm:us-tasks | United States, sheet metal workers: mark dimensions with callipers, scribers, dividers and rulers; make ducts for heating and air conditioning; fasten seams with welds, bolts, rivets, solder; take prefabricated parts to building sites; install ducts and gutters | 1 | list | US-ONET-SM | 2026-12-22 |
| sheetm:us-ctx | United States, sheet metal workers: standing almost all the time 89; hands in use almost all the time 63; being exact extremely important 59; contaminants every day 73; minor cuts and burns every day 55; near dangerous equipment every day 50 | 89 / 63 / 59 / 73 / 55 / 50 | % | US-ONET-SM | 2026-12-22 |
| sheetm:us-week | United States, sheet metal workers: 40 hours a week 72, more than 40 hours 28; repetitive movements almost all the time 44; responsibility for the safety of others very high 52 | 72 / 28 / 44 / 52 | % | US-ONET-SM | 2026-12-22 |
| sheetm:uk-app | United Kingdom, Metal fabricator apprenticeship, level 3: 42 months; plate and sheet from 0.5 to over 20 mm, in steel, aluminium and titanium; sheet metal enclosures among the products | 42 | months | UK-SE-0607 | 2026-12-22 |
| sheetm:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5211 Sheet metal workers, full-time employee jobs, gross annual pay: P20 26,580.4; P25 26,956.4; median 32,276.0; P70 35,999.5; about 8,000 jobs | 32276 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
