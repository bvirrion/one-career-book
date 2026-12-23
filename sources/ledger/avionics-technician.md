# Ledger --- Avionics technician (prefix `avion`), Book 2, written 2026-12-22

Pay: metalworking agreement (France); agreement of a large airline's ground staff, July 2026 (Netherlands); agreement of a regional airline's maintenance company, table of 2025 (Spain); agreement of an aircraft maintenance company, July 2025 (Portugal); basic pay of an electronics technician at the federal maker of nuclear fuel (Brazil); notices of a public aircraft maker (India); minimum wage of the city of Tangerang (Indonesia); Saudi class D; 49-2091 (United States); careers service (United Kingdom). The rows on licences, on the Dutch airline, on the Portuguese company and on the Indian maker are those of `airme`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS477C | INSEE, PCS 2003, unit 477c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/477c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-2091, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-2091.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| UK-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| AM-IN-HAL | Hindustan Aeronautics Limited, notice LCA/HR/TBT/205/2026, 11 February 2026 | https://hal-india.co.in/backend//wp-content/uploads/career/Diploma%20and%20ITI%20Bangalore%20Based%2011.02.2026_1770872064.pdf |
| AM-UK-NCS | National Careers Service, Aerospace engineering technician | https://nationalcareers.service.gov.uk/job-profiles/aerospace-engineering-technician |
| AM-NL-KLM | KLM ground staff agreement 2025--2027 (as read for `airme`) | sources/ledger/aircraft-maintenance-engineer.md |
| AV-ES-AEN | BOE-A-2024-1847, first agreement of Air Nostrum Engineering | https://www.boe.es/boe/dias/2024/01/31/pdfs/BOE-A-2024-1847.pdf |
| AV-ES-RD | BOE, Real Decreto 1448/2018, Técnico Superior en mantenimiento de sistemas electrónicos y aviónicos en aeronaves | https://www.boe.es/eli/es/rd/2018/12/14/1448 |
| AV-IN-HYD | Hindustan Aeronautics Limited, Avionics Division Hyderabad, notice HAL/HD/HR/TM/TBE/2024/02, 7 November 2024 | https://hal-india.co.in/backend/wp-content/uploads/career/TBO%20NOTIFICATION%2007.11.2024_1730975399.pdf |
| AV-ID-UMK | Governor of Banten, decree 703 of 2025, minimum wages of the districts and cities 2026 | https://ppid.bantenprov.go.id/storage/document/kepgub-banten-upah-minimum-kabupaten-dan-kota-tahun-2026-202512241557.pdf |
| AV-US-ONET | O*NET OnLine, Avionics Technicians 49-2091.00 | https://www.onetonline.org/link/details/49-2091.00 |
| AV-EU-EASA | European Union Aviation Safety Agency, questions and answers on Part-66 | https://www.easa.europa.eu/en/the-agency/faqs/part-66 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| avion:fr-pcs | France, INSEE's list of trades for unit 477C (installation and maintenance technicians for equipment outside industry) names: Technicien en aéronautique, avion | 477C | unit | INSEE-PCS477C | 2026-12-23 |
| avion:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 477C installation and maintenance technicians for equipment outside industry, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| avion:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (avion:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| avion:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (avion:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| avion:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (avion:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| avion:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (avion:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| avion:us-oes | United States, wages of avionics technicians (SOC 49-2091), May 2025: P10 49,410, P25 63,900, median 82,280, P75 99,110, P90 113,680 | 82280 | USD a year | ONET-W | 2026-12-22 |
| avion:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (avion:us-oes) | 49410 | USD a year | ONET-W | 2026-12-22 |
| avion:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (avion:us-oes) | 63900 | USD a year | ONET-W | 2026-12-22 |
| avion:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (avion:us-oes) | 73090 | USD a year | ONET-W | 2026-12-22 |
| avion:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (avion:us-oes) | 82280 | USD a year | ONET-W | 2026-12-22 |
| avion:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| avion:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| avion:in-calc | India, derived: basic pay of a diploma technician, 23,000 (airme:in-hal), x 1.591 (indpay:in-ida), 3 % more a year: at entry 36,593; after two years 38,822; after three 39,986 | 36593--39986 | INR a month | AM-IN-HAL | 2026-12-22 |
| avion:in-est-5 | Estimate, India, 5 years: 23,000 x 1.03^5 x 1.591 (airme:in-hal, indpay:in-ida), if the post is extended (avion:in-hyd) | 42421 | INR a month | AM-IN-HAL | 2026-12-22 |
| avion:in-est-10 | Estimate, India, 10 years: 23,000 x 1.03^10 x 1.591 (airme:in-hal, indpay:in-ida), an assumption beyond the posts of the notice | 49178 | INR a month | AM-IN-HAL | 2026-12-22 |
| avion:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (avion:id-tng, avion:id-tng) times the seniority factor 1.0315 (indpay:id-sen) | 5569000--5569000 | IDR a month | AV-ID-UMK | 2026-12-22 |
| avion:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (avion:id-tng, avion:id-tng) times the seniority factor 1.064 (indpay:id-sen) | 5745000--5745000 | IDR a month | AV-ID-UMK | 2026-12-22 |
| avion:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (avion:id-tng, avion:id-tng) times the seniority factor 1.1677 (indpay:id-sen) | 6305000--6305000 | IDR a month | AV-ID-UMK | 2026-12-22 |
| avion:uk-est-0 | Estimate, United Kingdom, 0 years: the twentieth percentile of full-time aircraft maintenance and related trades in 2025 (airme:uk-ashe), the same group as for the aircraft mechanic | 34205 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| avion:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the lower quarter of full-time aircraft maintenance and related trades in 2025 (airme:uk-ashe), the same group as for the aircraft mechanic | 36353 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| avion:uk-est-5 | Estimate, United Kingdom, 5 years: the fortieth percentile of full-time aircraft maintenance and related trades in 2025 (airme:uk-ashe), the same group as for the aircraft mechanic | 43042 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| avion:uk-est-10 | Estimate, United Kingdom, 10 years: the median of full-time aircraft maintenance and related trades in 2025 (airme:uk-ashe), the same group as for the aircraft mechanic | 46052 | GBP a year | UK-ASHE-T14 | 2026-12-22 |
| avion:fr-place | France: classes 5 to 6 of the metalworking agreement at entry, 7 after two to three years, 8 at five, 9 at ten, assumed by this book | 5--9 | classes | IP-FR-MET | 2026-12-22 |
| avion:nl-place | Netherlands: group G of the airline's scales at entry, H after two to three years, I at five, K at ten, assumed by this book | G--K | groups | AM-NL-KLM | 2026-12-22 |
| avion:es-aen | Spain, maintenance company of a regional airline, yearly total for 2025, fixed allowances included: assistants 2 and 1 22,982.37 and 25,191.76; next grade 29,076.43; third-class craftsmen C, B, A 32,705.08; 35,356.83; 38,009.44; second-class C, B, A 41,739.10; 44,733.53; 47,728.26; first-class A 56,798.82 | 22982.37--56798.82 | EUR a year | AV-ES-AEN | 2026-12-22 |
| avion:es-place | Spain, same agreement: assistants stay two years in a grade or move up with a licence; three years in most grades of the craftsmen; third class C goes with an A licence, B with a B licence; at most 1,744 hours a year; the years in the table are assumed | 2--3 / 1744 | years / hours | AV-ES-AEN | 2026-12-22 |
| avion:es-title | Spain, title Técnico Superior en mantenimiento de sistemas electrónicos y aviónicos en aeronaves: 2,540 hours; upkeep of electrical, electronic and avionic systems on the line, in the hangar and in the workshop, and line work on engines, airframe and mechanical systems; posts for avionics, adjusting electrical and electronic equipment, line maintenance, flight simulators, assembly | 2540 | hours | AV-ES-RD | 2026-12-22 |
| avion:in-hyd | India, avionics division of the public aircraft maker, November 2024: 35 of 57 posts for diploma technicians in electronics, 14 of them at customers' air bases; four years, may be extended; a test of 160 questions, 100 of them on the subject | 35 / 57 / 160 | posts / posts / questions | AV-IN-HYD | 2026-12-22 |
| avion:eu-b2 | European Union: B2 licence for work on avionic and electrical systems, with simple mechanical tasks; B2L limited to the systems named on the licence: communication and navigation, instruments, autopilot, surveillance, airframe systems | 5 | groups of systems | AV-EU-EASA | 2026-12-22 |
| avion:id-tng | Indonesia, city of Tangerang, minimum wage of 2026 | 5399405.69 | IDR a month | AV-ID-UMK | 2026-12-22 |
| avion:us-tasks | United States, avionics technicians: test and trace faults in instruments with circuit testers, oscilloscopes and voltmeters; adjust, repair or replace parts with hand tools and soldering irons; plan and install systems after wiring diagrams; connect radios and instruments; assemble switches, controls and junction boxes; run ground tests of flight systems; read flight-test data; design changes on the computer; build prototypes; work on drones; keep records | 11 | tasks | AV-US-ONET | 2026-12-22 |
| avion:us-ctx | United States, same group: constant contact with others 69 %; hands busy almost all the time 66 %; contaminants daily 64 %; indoors with climate control daily 62 %; exactness extremely important 61 %; talks with colleagues daily 58 %; a lot of freedom to decide 45 %; indoors without climate control daily 40 %; noise daily 34 %; an error would be extremely serious 32 %; dangerous conditions daily 31 %; time pressure daily 20 % | 69 / 66 / 64 / 62 / 61 / 58 / 45 / 40 / 34 / 32 / 31 / 20 | % of answers | AV-US-ONET | 2026-12-22 |
| avion:us-team | United States, same group: coordinate their work with engineers, technicians and other maintenance staff | 1 | task | AV-US-ONET | 2026-12-22 |
| avion:es-profit | Spain, same agreement: third-class craftsmen of level A who certify with a B1 or B2 licence move to second class C after three years, if the company made a net profit after tax the year before | 3 | years | AV-ES-AEN | 2026-12-22 |
| avion:us-edu | United States, same group, asked what a new hire needs: certificate after high school 50 %, high-school diploma 18 %, two-year degree 16 %; training in vocational schools, at work or for an associate degree | 50 / 18 / 16 | % of answers | AV-US-ONET | 2026-12-22 |
| avion:us-ctx2 | United States, same group: cramped or awkward positions daily 20 %; outdoors in all weather at least weekly 30 % | 20 / 30 | % of answers | AV-US-ONET | 2026-12-22 |
| avion:us-emp | United States: 19,800 employees in 2025, expected to grow by 7 % or more by 2035; 1,700 openings a year | 19800 / 7 / 1700 | employees / % / openings | AV-US-ONET | 2026-12-22 |
