# Ledger --- Refinery operator (prefix `refop`), Book 2, written 2026-12-22

Pay: INSEE unit 625A (France), company agreement of Zeeland Refinery (Netherlands), refining agreement of Moeve, values of 2023 (Spain), company agreement of Petrogal 2026 (Portugal), Petrobras notice 2023 (Brazil), Bharat Petroleum notice July 2026 (India), sectoral minimum of oil refining in Balikpapan (Indonesia), Saudi class D, wage percentiles of 51-8093 (United States), ASHE 8113 with an apprentice's wage (United Kingdom). Shared rows used: `indpay`, `indrt`, `plineop`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-8093, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-8093.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| RF-NL-ZR | FNV, Zeeland Refinery, cao 1 October 2025 to 30 September 2026 | https://www.fnv.nl/getmedia/18fba138-f4e5-43c4-8fc4-a3c18e9dab7d/233-zeeland-refinery-cao-01-10-2025-tm-30-09-2026-v23072026.pdf?ext=.pdf |
| RF-ES-MOEVE | BOE-A-2026-10491, III Convenio colectivo de Refino 2023--2025, Moeve | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-10491 |
| RF-PT-BTE18 | Boletim do Trabalho e Emprego 18/2026, company agreement of Petrogal | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte18_2026.pdf |
| RF-BR-PETRO | Petrobras, notice no. 1, PSP 2023.2, technical level | https://cdn.cebraspe.org.br/concursos/petrobras_23_ntj/arquivos/ED_1_PETROBRAS_PSP_23_2_ABERTURA.PDF |
| RF-IN-BPCL | Bharat Petroleum, recruitment of non-management staff, Kochi and Mumbai refineries, July 2026 | https://www.bharatpetroleum.in/images/files/BPCL-KR-and-MR-NON-MGMT-RECT-NOTIFICATION-july-26.pdf |
| RF-FR-CIDJ | CIDJ, Opérateur / Opératrice de raffinerie | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-de-raffinerie |
| RF-ID-KALTIM | Governor of East Kalimantan, announcement of the district and sectoral minimum wages 2026, December 2025 | https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209 |
| RF-ID-KPI | Kilang Pertamina Internasional, Bisnis Kami | https://kpi.pertamina.com/id/profil-perusahaan/bisnis-kami |
| RF-US-ONET | O*NET OnLine, Petroleum Pump System Operators, Refinery Operators, and Gaugers 51-8093.00 | https://www.onetonline.org/link/details/51-8093.00 |
| RF-UK-FAA | Find an apprenticeship, Process Industry Manufacturing Technician Apprentice (Process Operator), EET Fuels, closed April 2026 | https://www.findapprenticeship.service.gov.uk/apprenticeship/VAC2000022404 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| refop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 625A Pilotes d'installation lourde des industries de transformation : agroalimentaire, chimie, plasturgie, énergie, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 30 000 à 34 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (refop:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (refop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (refop:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (refop:fr-bts), work taken to start at about 20, age group ages 31--34; the band of ages 27--30 dips below the younger one, so the next older one is taken | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| refop:us-oes | United States, wages of petroleum pump system operators, refinery operators and gaugers (SOC 51-8093), May 2025: P10 57,110, P25 77,510, median 96,710, P75 106,320, P90 115,880 | 96710 | USD a year | ONET-W | 2026-12-22 |
| refop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (refop:us-oes) | 57110 | USD a year | ONET-W | 2026-12-22 |
| refop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (refop:us-oes) | 77510 | USD a year | ONET-W | 2026-12-22 |
| refop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (refop:us-oes) | 87110 | USD a year | ONET-W | 2026-12-22 |
| refop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (refop:us-oes) | 96710 | USD a year | ONET-W | 2026-12-22 |
| refop:br-est-2-3 | Estimate, Brazil, 2--3 years: the pay on admission (refop:br-petro) times half a grade of 3 % (indpay:br-imb-step, another public body): 5,878.82 x 1.015 | 5967.00 | BRL a month | RF-BR-PETRO | 2026-12-22 |
| refop:br-est-5 | Estimate, Brazil, 5 years: the pay on admission (refop:br-petro) times one grade of 3 % (indpay:br-imb-step, another public body): 5,878.82 x 1.03 | 6055.18 | BRL a month | RF-BR-PETRO | 2026-12-22 |
| refop:br-est-10 | Estimate, Brazil, 10 years: the pay on admission (refop:br-petro) times two grades of 3 % (indpay:br-imb-step, another public body): 5,878.82 x 1.0609 | 6236.84 | BRL a month | RF-BR-PETRO | 2026-12-22 |
| refop:in-est-2-3 | Estimate, India, 2--3 years: the first step (refop:in-bpcl) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,500 x 1.03^2.5 | 28530 | INR a month | RF-IN-BPCL | 2026-12-22 |
| refop:in-est-5 | Estimate, India, 5 years: the first step (refop:in-bpcl) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,500 x 1.03^5 | 30720 | INR a month | RF-IN-BPCL | 2026-12-22 |
| refop:in-est-10 | Estimate, India, 10 years: the first step (refop:in-bpcl) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 26,500 x 1.03^10 | 35610 | INR a month | RF-IN-BPCL | 2026-12-22 |
| refop:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (refop:id-bpp, refop:id-bpp) times the seniority factor 1.0315 (indpay:id-sen) | 4151000--4151000 | IDR a month | RF-ID-KALTIM | 2026-12-22 |
| refop:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (refop:id-bpp, refop:id-bpp) times the seniority factor 1.064 (indpay:id-sen) | 4282000--4282000 | IDR a month | RF-ID-KALTIM | 2026-12-22 |
| refop:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (refop:id-bpp, refop:id-bpp) times the seniority factor 1.1677 (indpay:id-sen) | 4700000--4700000 | IDR a month | RF-ID-KALTIM | 2026-12-22 |
| refop:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8113 Chemical and related process operatives, full-time employee jobs (16.0 thousand): gross annual pay, P10 24,238, P25 29,299, median 33,902, P75 42,439 | 33902 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refop:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 2026 for a full-time year (indpay:uk-floor), just above the 10th percentile of chemical and related process operatives (refop:uk-ashe), placed higher than for the chemical plant operator because the US medians of the two groups differ (refop:us-oes, cheop:us-oes) | 24784.5 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the median of chemical and related process operatives (refop:uk-ashe), placed higher than for the chemical plant operator because the US medians of the two groups differ (refop:us-oes, cheop:us-oes) | 33902 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the median to the 75th percentile of chemical and related process operatives (refop:uk-ashe), placed higher than for the chemical plant operator because the US medians of the two groups differ (refop:us-oes, cheop:us-oes) | 38170 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refop:uk-est-10 | Estimate, United Kingdom, 10 years: the 75th percentile of chemical and related process operatives (refop:uk-ashe), placed higher than for the chemical plant operator because the US medians of the two groups differ (refop:us-oes, cheop:us-oes) | 42439 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| refop:fr-job | France: opens and closes valves, checks pressure, reads the values, makes tests and safety trials, takes samples; sends data to the control post with connected tools; supervises outside firms on the unit; sees that nothing escapes into the environment | 5 | tasks | RF-FR-CIDJ | 2026-12-22 |
| refop:fr-cond | France, same sheet: outdoors, always on the move as the console operator directs; usually three shifts, weekends and holidays; noise, gases, chemicals; protective clothing against noise and chemicals; good sight, hearing and smell needed | rule | text | RF-FR-CIDJ | 2026-12-22 |
| refop:fr-route | France, same sheet: vocational baccalaureate in processes of chemistry, water and paper, or in production for pharmacy, food and cosmetics; or a university diploma (BUT) in energy | 3 | diplomas | RF-FR-CIDJ | 2026-12-22 |
| refop:fr-next | France, same sheet: after some years outside, console operator in the control room | 1 | step | RF-FR-CIDJ | 2026-12-22 |
| refop:nl-tab | Netherlands, Zeeland Refinery, monthly pay October 2025: group VIII step 0 2,589; V step 2 2,999; IV step 7 3,408; II step 10 4,029; I steps 0 to 18 3,592 to 4,728 (step 20 4,827); S step 0 3,890 to 18 5,550 | 2589--5550 | EUR a month | RF-NL-ZR | 2026-12-22 |
| refop:nl-post | Netherlands, same agreement: learner operator VIII and VII; process operator 5 to 1 in VI to II; II A with an A2 certificate; control-room operator I; head operator S; the years are assumed by this book | 9 | groups | RF-NL-ZR | 2026-12-22 |
| refop:nl-shift | Netherlands, same agreement: 30 % on top of the basic pay for round-the-clock shifts; a learner is hired for at most two years and may move up after one | 30 / 2 | % / years | RF-NL-ZR | 2026-12-22 |
| refop:es-tab | Spain, Moeve refineries of Gibraltar-San Roque and Tenerife, yearly basic pay with values of 2023: level 5, years 1 to 5: 24,334.10; 31,874.26; 35,851.22; 41,894.94; 41,894.94; level 6 25,499.43 to 45,365.79; level 7 28,180.80 to 49,134.38; level 8 30,802.80 to 55,503.04 | 24334.10--55503.04 | EUR a year | RF-ES-MOEVE | 2026-12-22 |
| refop:es-post | Spain, same agreement: field operator at level 5: runs, watches and keeps safe pumps, compressors, towers and reactors; level 6 after certified training in several units; levels for later years assumed by this book | 5--6 | level | RF-ES-MOEVE | 2026-12-22 |
| refop:es-relief | Spain, same agreement: a person on rotating shifts may not leave the post before the one who takes over has come; 1,680 hours a year | 1680 | hours a year | RF-ES-MOEVE | 2026-12-22 |
| refop:es-permit | Spain, same agreement: tasks that lead to level 6: signing permits for cold work, circulation permits, basic analyses of the unit | 3 | tasks | RF-ES-MOEVE | 2026-12-22 |
| refop:es-exam | Spain, same agreement: internal competitions with an examination for posts up to level 7 | 7 | level | RF-ES-MOEVE | 2026-12-22 |
| refop:pt-tab | Portugal, Petrogal, monthly base 2026: level H operational, steps 1 to 8: 1,199; 1,361; 1,468; 1,606; 1,740; 1,878; 2,011; 2,106; level G 2,106; 2,148; 2,201; 2,256; level F 2,256 to 2,404 | 1199--2404 | EUR a month | RF-PT-BTE18 | 2026-12-22 |
| refop:pt-post | Portugal, same agreement: operational technician for production I in H, II in G, III in F; the years are assumed by this book | 3 | grades | RF-PT-BTE18 | 2026-12-22 |
| refop:br-petro | Brazil, Petrobras, technical level, December 2023: basic pay 3,446.23 and guaranteed lowest pay 5,878.82 | 5878.82 | BRL a month | RF-BR-PETRO | 2026-12-22 |
| refop:br-route | Brazil, same notice, operation: a technical course of secondary level in chemistry, petrochemistry, oil and gas, mechanics, automation, electricity and others; registration with the professional council | 26 | courses | RF-BR-PETRO | 2026-12-22 |
| refop:br-exam | Brazil, same notice: the test for operation opens with acids, bases, salts, oxides and redox reactions | list | subjects | RF-BR-PETRO | 2026-12-22 |
| refop:in-bpcl | India, Bharat Petroleum, July 2026: grade NG-2, first basic pay 26,500 in the scale 26,500--34,000, dearness allowance and others on top | 26500 | INR a month | RF-IN-BPCL | 2026-12-22 |
| refop:in-entry | India, same notice: diploma in chemical engineering, 60 % of marks in the general category, one year of work or apprenticeship after it, age 18 to 25; 30 places for process technicians in Mumbai and 33 for process operators in Kochi | 18--25 / 30 / 33 | years / places / places | RF-IN-BPCL | 2026-12-22 |
| refop:in-test | India, same notice: computer test of 100 questions in 120 minutes, 60 on the subject and 40 general, then a skill test and a medical examination | 100 / 120 | questions / minutes | RF-IN-BPCL | 2026-12-22 |
| refop:id-bpp | Indonesia, East Kalimantan, sectoral minimum wage 2026 of the city of Balikpapan, refining of petroleum: 4,024,614.91 (general minimum of the city 3,856,694.43) | 4024614.91 | IDR a month | RF-ID-KALTIM | 2026-12-22 |
| refop:id-kpi | Indonesia, state company: refineries (Refinery Units) at Dumai, Plaju, Cilacap, Balikpapan, Balongan and Kasim | 6 | refineries | RF-ID-KPI | 2026-12-22 |
| refop:id-out | Indonesia, same page, products sold abroad: heavy fuel oils, decant oil, green coke, light naphtha, orthoxylene | 5 | products | RF-ID-KPI | 2026-12-22 |
| refop:id-green | Indonesia, same page: project of a green refinery at Cilacap, to make diesel and aviation fuel from used cooking oil | 1 | project | RF-ID-KPI | 2026-12-22 |
| refop:us-tasks | United States: signal to others by radio to open and close valves; watch gauges and meters; start pumps and regulate the flow between tanks and lines; operate panels for temperature and pressure; report equipment for repair | 5 | tasks | RF-US-ONET | 2026-12-22 |
| refop:us-ctx | United States, same group: safety clothing daily 100 %; outdoors in all weathers daily 87 %; contaminants daily 77 %; hazardous conditions daily 76 %; heat or cold daily 76 %; noise daily 67 %; high places daily 56 %; more than 40 hours a week 62 %; an error extremely serious 51 %; standing about half the time 65 % | 100 / 87 / 77 / 76 / 76 / 67 / 56 / 62 / 51 / 65 | % of answers | RF-US-ONET | 2026-12-22 |
| refop:us-auto | United States, same group: work highly automated 50 %; time pressure daily 35 % | 50 / 35 | % of answers | RF-US-ONET | 2026-12-22 |
| refop:us-edu | United States, same group, asked of a new hire: high-school diploma 97 % | 97 | % of answers | RF-US-ONET | 2026-12-22 |
| refop:us-emp | United States, same group: 32,900 employees in 2025; employment expected to fall by 1 % or more by 2035; 2,700 openings a year | 32900 / 2700 | employees / openings | RF-US-ONET | 2026-12-22 |
| refop:uk-app | United Kingdom: a refinery company in Cheshire advertised for apprentice process operators (process industry manufacturing technician) in spring 2026 | 1 | advertisement | RF-UK-FAA | 2026-12-22 |
