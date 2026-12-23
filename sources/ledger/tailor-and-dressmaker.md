# Ledger --- Tailor and dressmaker (prefix `tailor`), Book 2, written 2026-12-22

Pay: agreements in four countries, public scales in India and Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-6052, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-6052.00 |
| IP-ID-JT | Central Java, district and sector minimum wages 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-SINR | Clothing convention of Fortaleza 2026/2027 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-TEXB | Textile and clothing agreement 2024--2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-PT-AVE | Aveiro trade and services agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-PIB-DA | Dearness allowance from July 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| US-ONET-TA | O*NET OnLine, Tailors, Dressmakers, and Custom Sewers 51-6052.00 | https://www.onetonline.org/link/details/51-6052.00 |
| UK-NCS-TA | National Careers Service, job profile Tailor | https://nationalcareers.service.gov.uk/job-profiles/tailor |
| UK-NCS-DM | National Careers Service, job profile Dressmaker | https://nationalcareers.service.gov.uk/job-profiles/dress-maker |
| UK-ST0055 | Skills England, apprenticeship standard ST0055 Bespoke cutter and tailor | https://skillsengland.education.gov.uk/apprenticeships/st0055-v1-2 |
| ES-RD1679 | Real Decreto 1679/2011, título de Técnico Superior en Vestuario a medida y de espectáculos | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19598 |
| ES-EDU-VA | Educaweb, notas de corte, Vestuario a Medida y de Espectáculos, Andalucía, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-superior/textil-confeccion-piel/tecnico-superior-vestuario-medida-espectaculos/andalucia/ |
| ES-EDU-VC | Educaweb, notas de corte, Vestuario a Medida y de Espectáculos, Cataluña, 2025 | https://www.educaweb.com/notas-corte/ciclos-formativos-grado-superior/textil-confeccion-piel/tecnico-superior-vestuario-medida-espectaculos/cataluna/ |
| IN-AIIMS-CRE | All India Institute of Medical Sciences, Common Recruitment Examination CRE-2025, notice with the list of posts (12 January 2026) | https://aiimsrishikesh.edu.in/images/upload_documents/cre-3%20upl%20dt%2012th%20Jan%202026.pdf |
| FR-CIDJ-CAP | CIDJ, Après la 3ème, pourquoi pas un CAP ? | https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap |
| FR-ISF-TL | Institut pour les Savoir-Faire Français, job sheet Tailleur | https://www.institut-savoirfaire.fr/les-metiers-dart/mode-et-accessoires/tailleur |
| FR-ISF-CF | Institut pour les Savoir-Faire Français, job sheet Couturier, couturier flou | https://www.institut-savoirfaire.fr/les-metiers-dart/mode-et-accessoires/couturier-couturier-flou |
| FR-ISF-TV | Institut pour les Savoir-Faire Français, training directory, CAP Métiers de la mode, vêtement tailleur | https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=v%C3%AAtement%20tailleur&training_type=initial |
| FR-RNCP42125 | France compétences, RNCP42125, CAP Métiers de la mode, vêtement tailleur | https://www.francecompetences.fr/recherche/rncp/42125/ |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| tailor:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 635A Tailleurs et couturières qualifiés, ouvriers qualifiés du travail des étoffes (sauf fabrication de vêtements), ouvriers qualifiés de type artisanal du travail du cuir, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tailor:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (tailor:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tailor:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (tailor:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tailor:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (tailor:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tailor:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (tailor:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| tailor:us-oes | United States, wages of Tailors, Dressmakers, and Custom Sewers (SOC 51-6052), May 2025: P10 29,920, P25 35,230, median 41,640, P75 50,200, P90 63,670 | 41640 | USD a year | ONET-W | 2026-12-22 |
| tailor:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (tailor:us-oes) | 29920 | USD a year | ONET-W | 2026-12-22 |
| tailor:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (tailor:us-oes) | 35230 | USD a year | ONET-W | 2026-12-22 |
| tailor:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (tailor:us-oes) | 38440 | USD a year | ONET-W | 2026-12-22 |
| tailor:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (tailor:us-oes) | 41640 | USD a year | ONET-W | 2026-12-22 |
| tailor:br-est-5 | Estimate, Brazil, 5 years: the floor of a tailor (indpay:br-ce-vest) times one grade of 3 % (indpay:br-imb-step): 2,560.00 x 1.03 | 2636.80 | BRL a month | IP-BR-SINR | 2026-12-22 |
| tailor:br-est-10 | Estimate, Brazil, 10 years: the floor of a tailor (indpay:br-ce-vest) times two grades of 3 % (indpay:br-imb-step): 2,560.00 x 1.0609 | 2715.90 | BRL a month | IP-BR-SINR | 2026-12-22 |
| tailor:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (indpay:id-jt-dist, minw:id-ump) times the seniority factor 1.0315 (indpay:id-sen) | 2579000--5910000 | IDR a month | IP-ID-JT | 2026-12-22 |
| tailor:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (indpay:id-jt-dist, minw:id-ump) times the seniority factor 1.064 (indpay:id-sen) | 2660000--6097000 | IDR a month | IP-ID-JT | 2026-12-22 |
| tailor:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (indpay:id-jt-dist, minw:id-ump) times the seniority factor 1.1677 (indpay:id-sen) | 2919000--6691000 | IDR a month | IP-ID-JT | 2026-12-22 |
| tailor:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5413 Tailors and dressmakers, full-time employee jobs: median gross annual pay 25,120, mean 28,007; no other percentile is published | 25120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| tailor:uk-est-0 | Estimate, United Kingdom, 0 and 2--3 years: no lower percentile is published, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| tailor:uk-est-5 | Estimate, United Kingdom, 5 years: the median of full-time pay (tailor:uk-ashe) | 25120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| tailor:uk-est-10 | Estimate, United Kingdom, 10 years: from the median of full-time pay (tailor:uk-ashe) to the pay of an experienced tailor in the careers service's profile (tailor:uk-ncs) | 25120--40000 | GBP a year | UK-NCS-TA | 2026-12-22 |
| tailor:es-place | Spain, clothing industry: second craftsman at entry, first or second specialised craftsman from two years, specialised from five, first specialised at ten, the years assumed by this book | 4 | posts | IP-ES-TEXB | 2026-12-22 |
| tailor:pt-place | Portugal, tailor and sewer: third class at entry, second after two to three years, first from five, the years assumed by this book | 3 | classes | IP-PT-AVE | 2026-12-22 |
| tailor:in-aiims | India, AIIMS (central government hospitals), Tailor Grade III, pay level 1: 10th standard pass and a certificate in tailoring from an ITI or other recognised institution; age 18 to 27; one post, in Bhopal | 1 | post | IN-AIIMS-CRE | 2026-12-22 |
| tailor:us-tasks | United States, tailors and custom sewers: measure customers and record measurements; fit garments on customers to see the alterations needed; mark and pin alteration lines; remove stitches with rippers or razor blades; let out or take in seams; sew with needle and thread or machine | 6 | tasks | US-ONET-TA | 2026-12-22 |
| tailor:us-jobs | United States, tailors, dressmakers and custom sewers, employees in 2025; openings a year 3,700; the number of jobs is projected to fall until 2035 | 33200 | jobs | US-ONET-TA | 2026-12-22 |
| tailor:us-hands | United States, tailors who use their hands almost all the time | 95 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-exact | United States, tailors for whom exactness is extremely important | 66 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-press | United States, tailors under time pressure every day | 79 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-cust | United States, tailors for whom dealing with customers is extremely important | 50 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-sit | United States, tailors who sit more than half the time 54, almost all the time 24 | 54 / 24 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-week | United States, tailors whose usual week is more than 40 hours 43, 40 hours 37 | 43 / 37 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-auto | United States, tailors whose job is not automated at all | 58 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-noise | United States, tailors never exposed to disturbing noise | 60 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-entry | United States, tailors: usually a high-school diploma, though some posts ask for none; registered apprenticeships exist | 1 | rule | US-ONET-TA | 2026-12-22 |
| tailor:uk-tasks | United Kingdom, tailor: speaks with customers about what they want; creates designs; makes or adapts patterns; cuts and assembles the pieces; checks quality at each stage; fits the garment and makes the last adjustments before pressing; repairs and alterations; workshop or factory | 7 | tasks | UK-NCS-TA | 2026-12-22 |
| tailor:uk-ncs | United Kingdom, tailor, starter to experienced pay | 22000--40000 | GBP a year | UK-NCS-TA | 2026-12-22 |
| tailor:uk-hours | United Kingdom, typical week: tailor 36 to 39 hours, evenings and weekends possible; dressmaker 30 to 37 | 30--39 | hours a week | UK-NCS-TA; UK-NCS-DM | 2026-12-22 |
| tailor:uk-app | United Kingdom, tailor: garment maker level 3, pattern cutter level 3, bespoke tailor and cutter level 5 apprenticeships, around 2 years | 3--5 | level | UK-NCS-TA | 2026-12-22 |
| tailor:uk-srba | United Kingdom, apprenticeship programme of the Savile Row Bespoke Association, two to six years, by application to a member house; competition for places is strong | 2--6 | years | UK-NCS-TA | 2026-12-22 |
| tailor:uk-assist | United Kingdom, tailor: a person may start as assistant to a master tailor in a tailoring house | 1 | rule | UK-NCS-TA | 2026-12-22 |
| tailor:uk-folio | United Kingdom, dressmaker: keeping a portfolio of designs and work is recommended, to show skills to employers and clients | 1 | rule | UK-NCS-DM | 2026-12-22 |
| tailor:uk-next | United Kingdom, tailor: with experience supervises a workshop team, becomes head or master tailor, trains tailors, sets up a business or works freelance | 4 | posts | UK-NCS-TA | 2026-12-22 |
| tailor:uk-dress | United Kingdom, dressmaker: advises on fabrics and styles, quotes costs and time, takes measurements, cuts, tacks for fittings, sews, alters; workshop or home; may specialise in wedding dresses, dance costumes or children's clothes, or work for theatre, television and film; pay variable | 1 | description | UK-NCS-DM | 2026-12-22 |
| tailor:uk-app-emp | England, bespoke cutter and tailor standard, written among others with Kathryn Sargent, Dege and Skinner and Glyndebourne Festival Opera | 3 | employers | UK-ST0055 | 2026-12-22 |
| tailor:es-cycle | Spain, Técnico Superior en Vestuario a Medida y de Espectáculos (higher grade), length; posts named: tailor to measure, costume tailor for shows, dressmaker, pattern maker; classical tailoring is one of its modules | 2000 | hours | ES-RD1679 | 2026-12-22 |
| tailor:es-cut-a | Spain 2025, same cycle, Andalusia, one public school listed, IES Luís Bueno Crespo (Armilla), cut-off mark of the main group | 6.81 | mark out of 10 | ES-EDU-VA | 2026-12-22 |
| tailor:es-cut-c | Spain 2025, same cycle, Catalonia: IES Anna Gironella de Mundet (Barcelona) 6.89, IES de Terrassa 5.00 | 5.00--6.89 | mark out of 10 | ES-EDU-VC | 2026-12-22 |
| tailor:us-alter | United States, tailors: taper trouser legs, narrow lapels, add or remove padding, replace zips, pockets and linings, keep the drape and proportions of the garment | 5 | tasks | US-ONET-TA | 2026-12-22 |
| tailor:us-tags | United States, tailors: write the changes asked for on a tag fixed to the garment; estimate the cost from time and material | 2 | tasks | US-ONET-TA | 2026-12-22 |
| tailor:us-machine | United States, tailors for whom the speed of a machine is an extremely important part of the pace | 40 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-angry | United States, tailors who deal with unpleasant or angry people at least once a year but not every month | 52 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-sched | United States, tailors with a regular schedule 75, seasonal work 13 | 75 / 13 | % | US-ONET-TA | 2026-12-22 |
| tailor:us-air | United States, tailors who work every day in heated or cooled rooms | 83 | % | US-ONET-TA | 2026-12-22 |
| tailor:fr-job | France, tailor: makes entirely by hand suits, waistcoats, dinner jackets and coats, mostly for men, at times suits for women | 1 | description | FR-ISF-TL | 2026-12-22 |
| tailor:fr-flou | France, couturier flou: specialist of women's clothes, supple creations in flowing fabrics; pattern, cut, tacking, assembly, sewing, finishing; mostly in haute couture | 1 | description | FR-ISF-CF | 2026-12-22 |
| tailor:fr-cap | France, CAP métiers de la mode, vêtement tailleur, length; then BP vêtement sur mesure, tailor for men or for women, 2 years; complementary tailoring course at the lycée Paul Poiret (Paris), 1 year | 2 | years | FR-ISF-TL | 2026-12-22 |
| tailor:fr-cap-do | France, same CAP: structured clothes close to the body (jackets, coats, skirts, trousers), in cloth often stiffened with interlining; the holder cuts, assembles, presses and finishes, in ready-to-wear, couture or craft firms | 4 | operations | FR-RNCP42125 | 2026-12-22 |
| tailor:fr-lyc | France, schools listed for the CAP vêtement tailleur, among them the lycées Victor Lépine (Caen), Albert de Mun (Paris), Flora Tristan (Montereau), Vincent de Paul (Avignon), Toulouse-Lautrec (Bordeaux) | 5 | schools | FR-ISF-TV | 2026-12-22 |
| tailor:fr-shops | France, tailors: about 10,000 in the 1950s; today 150 workshops counted by the federation of master tailors, mostly in the large cities and above all in Paris; a few Paris workshops have 10 to 30 workers, the others are very small firms | 150 | workshops | FR-ISF-TL | 2026-12-22 |
| tailor:fr-status | France, tailor: a trained tailor needs five to ten years of practice in a workshop; most are employees of a workshop; an experienced one may work independently, by founding or taking over a firm | 5--10 | years | FR-ISF-TL | 2026-12-22 |
| tailor:fr-split | France, tailors who work at home as maker of trousers (culottier), waistcoats (giletier) or buttonholes (boutonnieriste) are paid by the piece | 3 | posts | FR-ISF-TL | 2026-12-22 |
| tailor:fr-clients | France, clients of the tailors: wealthy foreigners, bankers, lawyers, politicians, people in the media, men who value the craft; couture houses have their own tailoring workshop; theatres and operas have theirs for costumes | 4 | clients | FR-ISF-TL | 2026-12-22 |
| tailor:fr-margin | France, tailors: petite mesure adapts an existing pattern to the client's measurements, grande mesure draws a pattern for the client's own build; industrial half-measure has grown since the 1990s | 3 | services | FR-ISF-TL | 2026-12-22 |
