# Ledger --- Metal fabricator (prefix `metfab`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the federal wage schedule of
the Norfolk area; the British agreement of engineering construction. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634B | INSEE, PCS 2003, unit 634b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-2041, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2041.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AIM10 | Portugal, metalworking agreement, posts and grades, 2010 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-NUCP | Nuclep, plan of posts, careers and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-US-FWS | Federal wage schedule, Norfolk area, November 2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-UK-NAECIB | National Agreement for the Engineering Construction Industry 2024--2025 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-ME | CIDJ, Métallier / Métallière | https://www.cidj.com/s-orienter/metiers/metallier-metalliere |
| FR-CIDJ-CH | CIDJ, Chaudronnier / Chaudronnière | https://www.cidj.com/s-orienter/metiers/chaudronnier-chaudronniere |
| IN-DGT-WS | Directorate General of Training, Welder (Structural), Craftsmen Training Scheme | https://dgt.gov.in/sites/default/files/2023-12/Welder%20(Structural)_CTS2.0_NSQF-3.pdf |
| US-OPM-3820 | Office of Personnel Management, job grading standard for Shipfitting, 3820 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3820.pdf |
| US-ONET-MF | O*NET OnLine, Structural Metal Fabricators and Fitters 51-2041.00 | https://www.onetonline.org/link/details/51-2041.00 |
| ONET-W-MF | O*NET OnLine, local wages 51-2041, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-2041.00 |
| UK-SE-0607 | Skills England, ST0607, Metal fabricator, level 3, version 1.3 | https://skillsengland.education.gov.uk/apprenticeships/st0607-v1-3 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| metfab:fr-pcs | France, INSEE's list of trades for unit 634B (skilled metalworkers and locksmiths) names: Serrurier construction métallique; Charpentier métallier; Métallier | 634B | unit | INSEE-PCS634B | 2026-12-23 |
| metfab:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634B skilled metalworkers and locksmiths, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| metfab:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (metfab:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| metfab:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (metfab:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| metfab:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (metfab:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| metfab:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (metfab:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| metfab:us-oes | United States, wages of Structural Metal Fabricators and Fitters (SOC 51-2041), May 2025: P10 37,960, P25 45,610, median 51,330, P75 61,250, P90 72,280 | 51330 | USD a year | ONET-W | 2026-12-22 |
| metfab:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (metfab:us-oes) | 37960 | USD a year | ONET-W | 2026-12-22 |
| metfab:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (metfab:us-oes) | 45610 | USD a year | ONET-W | 2026-12-22 |
| metfab:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (metfab:us-oes) | 48470 | USD a year | ONET-W | 2026-12-22 |
| metfab:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (metfab:us-oes) | 51330 | USD a year | ONET-W | 2026-12-22 |
| metfab:fr-place | France, national metalworking agreement: a metal fabricator placed in classes 3 to 4 at entry, 4 to 5 after two years, 5 to 6 after five, 6 to 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET | 2026-12-22 |
| metfab:nl-place | Netherlands, metal and engineering agreement: a metal fabricator placed in group E, with the machinist, assumed by this book | E | group | IP-NL-MT | 2026-12-22 |
| metfab:es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years, groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET | 2026-12-22 |
| metfab:pt-place | Portugal, metalworking agreement: serralheiro civil, who makes, mounts and repairs metal structures and frames, in grade 9 at entry, 8 after two years, 7 from five; the years are assumed by this book | 9--7 | grades | IP-PT-AIM10 | 2026-12-22 |
| metfab:br-place | Brazil, Nuclep: plate work and tracing are in categories E to G, under guidance and then under supervision; from H planning and guiding others | A--I | categories | IP-BR-NUCP | 2026-12-22 |
| metfab:in-place | India: the two public companies hire fitters and welders, who build the structures; this book uses their pay | 1 | assumption | IP-IN-BHEL | 2026-12-22 |
| metfab:uk-est-0 | Estimate, United Kingdom, entry: the National Living Wage for a full-time year (indpay:uk-floor) | 24784.5 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| metfab:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: from the first quartile of metal machine operatives (forgew:uk-ashe-op) to the 30th percentile of plate workers, smiths and moulders (metfab:uk-ashe) | 27270--32960 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| metfab:uk-est-5 | Estimate, United Kingdom, 5 years: the 30th percentile to the median of plate workers, smiths and moulders (metfab:uk-ashe) | 32960--36690 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| metfab:uk-est-10 | Estimate, United Kingdom, 10 years: the median to the 60th percentile of the same group (metfab:uk-ashe) | 36690--40020 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| metfab:fr-cidj | France, métallier: traces and cuts metal in sheets, plates or tubes from drawings or models; hand tools, bending machines, shears, rollers; joins by welding, bolts, rivets or glue; in industry traces by computer | 1 | list | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-cidj-cond | France, same sheet: noisy workshop, often in shifts; strict safety rules and special clothing; heavy loads moved often, with or without trolleys and overhead cranes | 1 | list | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-cidj-where | France, same sheet: small and medium firms for cars, machines, aircraft, petrochemicals, energy and valves; in building makes and fits doors, windows, gates and locks | 1 | list | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: from the legal minimum to 2,100 | 2100 | EUR a month | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-cidj-study | France, same sheet: CAP métallier, CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Ouvrages du bâtiment: métallerie; BTS Architectures en métal | 3 | levels | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-cidj-next | France, same sheet: with a further certificate team or workshop leader; in small craft firms may start a business and work on building sites | 1 | statement | FR-CIDJ-ME | 2026-12-22 |
| metfab:fr-chaud | France, bac pro Technicien en chaudronnerie industrielle and BTS after it, for plate, pipes and structures | 2 | levels | FR-CIDJ-CH | 2026-12-22 |
| metfab:in-weld | India, ITI trade Welder (Structural): one year, 1,200 hours and 150 in a firm or project; entry after class 8; 20 trainees a unit; cutting of plates by gas and plasma, welding of plates and tubes, bending and straightening for structures | 1200 | hours | IN-DGT-WS | 2026-12-22 |
| metfab:us-fws | United States, federal standard for shipfitting, grade 10: lays out plates and beams from drawings and templates, rolls, bends and cuts them, assembles them along working lines, checks positions again and again, braces the assembly against the distortion of welding, fits it with jacks, wedges and hammers; straightens parts with torches; also tanks, buildings, bridges and cranes | 10 | grade | US-OPM-3820 | 2026-12-22 |
| metfab:us-risk | United States, same standard: often lifts, pulls and carries up to 23 kg; stands, stoops, kneels, crawls, climbs ladders and stagings; works in shops and aboard ships, often in bad weather; vibration, noise, fumes, flying particles, welding flashes; eyes, lungs, broken bones, burns, falls from ladders | 23 | kg | US-OPM-3820 | 2026-12-22 |
| metfab:us-tasks | United States, structural metal fabricators and fitters: study drawings for materials and order of tasks; lay out; run brakes, rolls, shears, flame cutters and drills; position, align, fit and weld parts; move parts by hand or crane; check with squares and tapes | 1 | list | US-ONET-MF | 2026-12-22 |
| metfab:us-ctx | United States, structural metal fabricators and fitters: contaminants every day 81; noise every day 76; standing almost all the time 51; near dangerous equipment every day 52; minor cuts and burns every day 52; very hot or cold every day 33; being exact extremely important 48 | 81 / 76 / 51 / 52 / 52 / 33 / 48 | % | US-ONET-MF | 2026-12-22 |
| metfab:us-ctx2 | United States, same group: being exact or accurate extremely important 48, very important 38, together | 86 | % | US-ONET-MF | 2026-12-22 |
| metfab:us-week | United States, same group: more than 40 hours a week 65, 40 hours 35; time pressure every day 43; protective equipment every day 100; teamwork extremely important 49 | 65 / 35 / 43 / 100 / 49 | % | US-ONET-MF | 2026-12-22 |
| metfab:uk-app | United Kingdom, Metal fabricator apprenticeship, level 3: 42 months | 42 | months | UK-SE-0607 | 2026-12-22 |
| metfab:uk-work | United Kingdom, same standard: rolled steel joists, columns, channels, plate and sheet; bridges, oil rigs, ships and submarines, petrochemical plants, cranes, platforms, aircraft, car and machine parts; alone or in teams, in factories or on site; steel, aluminium and titanium from 0.5 to over 20 mm; from parts lifted by hand to structures that need several cranes | 0.5--20 | mm | UK-SE-0607 | 2026-12-22 |
| metfab:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5212 Metal plate workers, smiths, moulders and related occupations, full-time employee jobs, gross annual pay: P30 32,959.1; median 36,685.8; P60 40,024.6 | 36685.8 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
