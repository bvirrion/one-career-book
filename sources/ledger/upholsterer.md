# Ledger --- Upholsterer (prefix `uphol`), Book 2, written 2026-12-22

Pay: agreements in four countries, a public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-6093, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-6093.00 |
| IP-NL-IBM | Interior-fitting and furniture agreement 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MUR | Murcia carpentry, cabinetmaking and upholstery agreement 2026--2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AVE | Aveiro trade and services agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-CHAP | Chapecó pay notice, January 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-ASI | Annual Survey of Industries 2024--25 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-UP | O*NET OnLine, Upholsterers 51-6093.00 | https://www.onetonline.org/link/details/51-6093.00 |
| UK-ST0656 | Skills England, apprenticeship standard ST0656 Advanced upholsterer | https://skillsengland.education.gov.uk/apprenticeships/st0656-v1-0 |
| UK-NCS-FM | National Careers Service, job profile Furniture maker | https://nationalcareers.service.gov.uk/job-profiles/furniture-maker |
| FR-CIDJ-TA | CIDJ, Tapissier d'ameublement (9 December 2024) | https://www.cidj.com/s-orienter/metiers/tapissier-tapissiere-d-ameublement |
| FR-ISF-TA | Institut pour les Savoir-Faire Français, job sheet Tapissier d'ameublement et/ou tapissier décorateur | https://www.institut-savoirfaire.fr/les-metiers-dart/ameublement-et-decoration/tapissier-dameublement-etou-tapissier-decorateur |
| FR-ISF-TS | Institut pour les Savoir-Faire Français, training directory, CAP Tapissier d'ameublement en siège | https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=tapissier%20si%C3%A8ge&training_type=initial |
| FR-RNCP37248 | France compétences, RNCP37248, CAP Tapissier d'ameublement en siège | https://www.francecompetences.fr/recherche/rncp/37248/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| uphol:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 635A Tailleurs et couturières qualifiés, ouvriers qualifiés du travail des étoffes (sauf fabrication de vêtements), ouvriers qualifiés de type artisanal du travail du cuir, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| uphol:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (uphol:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| uphol:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (uphol:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| uphol:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (uphol:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| uphol:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (uphol:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| uphol:us-oes | United States, wages of Upholsterers (SOC 51-6093), May 2025: P10 31,690, P25 37,340, median 46,340, P75 54,580, P90 63,770 | 46340 | USD a year | ONET-W | 2026-12-22 |
| uphol:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (uphol:us-oes) | 31690 | USD a year | ONET-W | 2026-12-22 |
| uphol:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (uphol:us-oes) | 37340 | USD a year | ONET-W | 2026-12-22 |
| uphol:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (uphol:us-oes) | 41840 | USD a year | ONET-W | 2026-12-22 |
| uphol:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (uphol:us-oes) | 46340 | USD a year | ONET-W | 2026-12-22 |
| uphol:br-est-5 | Estimate, Brazil, 5 years: the floor of an upholsterer (indpay:br-sc-est) times one grade of 3 % (indpay:br-imb-step): 2,562.45 x 1.03 | 2639.32 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| uphol:br-est-10 | Estimate, Brazil, 10 years: the floor of an upholsterer (indpay:br-sc-est) times two grades of 3 % (indpay:br-imb-step): 2,562.45 x 1.0609 | 2718.50 | BRL a month | IP-BR-CHAP | 2026-12-22 |
| uphol:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-furn) times the seniority factor 1.0315 (indpay:id-sen) | 2843000--3237000 | IDR a month | IP-ID-JT | 2026-12-22 |
| uphol:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-furn) times the seniority factor 1.064 (indpay:id-sen) | 2933000--3338000 | IDR a month | IP-ID-JT | 2026-12-22 |
| uphol:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-dist, indpay:id-jt-furn) times the seniority factor 1.1677 (indpay:id-sen) | 3219000--3664000 | IDR a month | IP-ID-JT | 2026-12-22 |
| uphol:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5411 Upholsterers, full-time employee jobs: gross annual pay, 40th percentile 27,377, median 29,365, mean 30,175, 60th percentile 30,647; no other percentile is published | 27377--30647 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| uphol:uk-est-0 | Estimate, United Kingdom, at entry: no lower percentile is published, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| uphol:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: from the legal minimum (indpay:uk-floor) to the 40th percentile (uphol:uk-ashe) | 24780--27380 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| uphol:uk-est-5 | Estimate, United Kingdom, 5 years: from the 40th percentile to the median (uphol:uk-ashe) | 27380--29360 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| uphol:uk-est-10 | Estimate, United Kingdom, 10 years: from the median to the 60th percentile (uphol:uk-ashe) | 29360--30650 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| uphol:nl-place | Netherlands, upholsterer: group C (upholsterer A) at entry and after two to three years, group D (upholsterer B) from five years, the years assumed by this book | 2 | groups | IP-NL-IBM | 2026-12-22 |
| uphol:es-place | Spain, Murcia: helper at entry, second-class craftsman after two to three years, second to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-MUR | 2026-12-22 |
| uphol:pt-place | Portugal, upholsterer: third class at entry, second after two to three years, first from five, the years assumed by this book | 3 | classes | IP-PT-AVE | 2026-12-22 |
| uphol:us-tasks | United States, upholsterers: examine frames, springs and webbing for defects; adjust or replace webbing, padding or springs; build up stuffing of loose fibre, cotton, felt or foam; measure and cut covers from patterns; fit and secure material on frames with hand and power tools, glue or staples; read work orders to decide how much material is needed | 6 | tasks | US-ONET-UP | 2026-12-22 |
| uphol:us-jobs | United States, upholsterers, employees in 2025; openings a year on average 1,700; the number of jobs is projected to fall until 2035 | 22700 | jobs | US-ONET-UP | 2026-12-22 |
| uphol:us-hands | United States, upholsterers who use their hands almost all the time | 89 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-stand | United States, upholsterers who stand almost all the time | 80 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-repeat | United States, upholsterers who make the same movements almost all the time | 50 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-bend | United States, upholsterers who bend or twist the body almost all the time | 40 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-cuts | United States, upholsterers exposed to minor cuts, burns or stings every day | 47 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-ppe | United States, upholsterers who wear ordinary protective equipment every day | 57 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-press | United States, upholsterers under time pressure every day | 39 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-noise | United States, upholsterers exposed every day to noise that disturbs 42, never 31 | 42 / 31 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-week | United States, upholsterers whose usual week is more than 40 hours | 22 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-auto | United States, upholsterers whose job is not automated at all | 84 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-entry | United States, upholsterers: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-UP | 2026-12-22 |
| uphol:uk-job | England, advanced upholsterer: prepares and cuts fabrics, creates or repairs frames and joints, chooses and fits suspensions, upholsters the frame; traditional or modern option; alone or in small teams, mostly small craft workshops, also larger factories; deals with colleagues, suppliers and customers | 1 | description | UK-ST0656 | 2026-12-22 |
| uphol:uk-trad | England, traditional upholsterer: makes single new pieces or renovates old and antique ones by hand, layer by layer, with coil springs, animal hair, coir, hessian, linen scrim and wadding | 1 | description | UK-ST0656 | 2026-12-22 |
| uphol:uk-mod | England, modern upholsterer: understands frame construction; adds padding, springs and covers to chairs and sofas, to a specification | 1 | description | UK-ST0656 | 2026-12-22 |
| uphol:uk-titles | England, job titles of the standard: automotive, development, furniture, marine, traditional upholsterer, upholstery technician | 6 | titles | UK-ST0656 | 2026-12-22 |
| uphol:uk-hides | England, advanced upholsterer: finds the faults in leather hides and proposes how to use them | 1 | rule | UK-ST0656 | 2026-12-22 |
| uphol:uk-app | England, advanced upholsterer apprenticeship, level 3, typical duration | 24 | months | UK-ST0656 | 2026-12-22 |
| uphol:uk-app-emp | England, employers that helped write the standard, among others: Harrison Spinks, DFS, Silentnight, Hypnos, G Plan, Duresta, Senator, Rolls-Royce | 8 | employers | UK-ST0656 | 2026-12-22 |
| uphol:uk-app-ent | United Kingdom, advanced (level 3) apprenticeship: usually five GCSEs at grades 9 to 4 or equivalent, English and maths included; colleges teach traditional and modern upholstery | 5 | GCSEs | UK-NCS-FM | 2026-12-22 |
| uphol:uk-hours | United Kingdom, furniture maker, typical week; evenings, weekends or shifts possible | 40--44 | hours a week | UK-NCS-FM | 2026-12-22 |
| uphol:uk-manage | England, advanced upholsterer: may lead team members; reports to a production manager or a managing director | 1 | rule | UK-ST0656 | 2026-12-22 |
| uphol:uk-next | United Kingdom, furniture making: with experience workshop supervisor or quality control manager; with training furniture or interior design, restoration of antiques; own business in bespoke pieces | 5 | posts | UK-NCS-FM | 2026-12-22 |
| uphol:us-customers | United States, upholsterers: talk over fabrics, colours and styles with customers and give a price; work with interior designers; keep a record of the time spent on each job; collect and deliver furniture | 4 | tasks | US-ONET-UP | 2026-12-22 |
| uphol:us-finish | United States, upholsterers: sew rips, make tufting with needle and thread; fix buttons, buckles, trims and grommets; bind the edges of cut fabric so that they do not fray | 3 | tasks | US-ONET-UP | 2026-12-22 |
| uphol:us-exact | United States, upholsterers for whom exactness is extremely important | 48 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-kneel | United States, upholsterers who kneel, crouch or stoop about half the time | 58 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-pace | United States, upholsterers for whom the speed of a machine does not set the pace at all | 52 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-sched | United States, upholsterers with a regular schedule 89, seasonal work 11 | 89 / 11 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-contact | United States, upholsterers in constant contact with others 48 | 48 | % | US-ONET-UP | 2026-12-22 |
| uphol:us-air | United States, upholsterers who work every day in heated or cooled rooms | 62 | % | US-ONET-UP | 2026-12-22 |
| uphol:uk-fire | England, advanced upholsterer: knows the rules of the trade, on the flammability of furniture among others | 1 | rule | UK-ST0656 | 2026-12-22 |
| uphol:uk-leather | England, faults of leather an upholsterer has to spot: scuffs, scratches, stains, burn marks, water marks, discolouration | 6 | faults | UK-ST0656 | 2026-12-22 |
| uphol:uk-lead | England, advanced upholsterer: runs projects from the idea to the finished piece, gives estimates, writes specifications and working procedures, coaches a team | 4 | duties | UK-ST0656 | 2026-12-22 |
| uphol:uk-polish | England, traditional upholsterer: knows the finishes of the wood that stays visible, French polishing for example | 1 | rule | UK-ST0656 | 2026-12-22 |
| uphol:fr-job | France, tapissier d'ameublement: measures, cuts, pads with horsehair or latex foam, fixes the fabric, adds trimmings; also curtains, wall hangings, bedspreads, covers, cushions, mattresses; may lay carpets and blinds | 1 | description | FR-CIDJ-TA | 2026-12-22 |
| uphol:fr-style | France, CAP tapissier en siège: the holder identifies the style of a seat, takes it apart, glues loose blocks again, builds up natural padding (plant fibre, horsehair), draws the cutting plan, covers, adds trimmings and decorative nails | 7 | activities | FR-RNCP37248 | 2026-12-22 |
| uphol:fr-visits | France, small firm: regular trips to customers; in industry fewer trips, and work that is more repetitive and more specialised | 1 | rule | FR-CIDJ-TA | 2026-12-22 |
| uphol:fr-work | France, craft upholstery, share of turnover: making 51 %, restoration 38 %; customers are private people, hotels, offices, cultural places, events | 51 / 38 | % | FR-ISF-TA | 2026-12-22 |
| uphol:fr-firms | France, craft firms of upholstery in 2015, against 6,550 in 2005 (figures of the trade union UNAMA) | 4400 | firms | FR-ISF-TA | 2026-12-22 |
| uphol:fr-own | France, upholstery and saddlery: 12,800 people at work, 44 % of them not employees; an upholsterer mostly has craft status, with a workshop and shop, and employs one or two upholsterers on average | 44 | % | FR-ISF-TA | 2026-12-22 |
| uphol:fr-cap | France, CAP tapissier d'ameublement en siège or en décor 1 to 3 years; then bac pro artisanat et métiers d'art 2 years, BP or BTM 2 years | 1--3 | years | FR-ISF-TA | 2026-12-22 |
| uphol:fr-start | France, pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-TA | 2026-12-22 |
| uphol:fr-after | France, tapissier d'ameublement: may move to interior decoration, to restoration, or set up a business; also sells fabrics and accessories in the shop | 3 | paths | FR-CIDJ-TA | 2026-12-22 |
| uphol:fr-lyc | France, schools listed for the CAP en siège, among others: lycée Napoléon (L'Aigle), lycée de l'Atlantique (Royan), La Bonne Graine (Paris), the campus of Joué-lès-Tours, the centre of Liffol-le-Grand | 5 | schools | FR-ISF-TS | 2026-12-22 |
