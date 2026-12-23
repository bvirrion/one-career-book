# Ledger --- Nuclear reactor operator (prefix `nucop`), Book 2, written 2026-12-22

Pay: grid of the French electricity and gas industry (France), sector agreement of the energy producers (Netherlands), agreement of the Almaraz and Trillo plants 2021 (Spain), notice of the nuclear energy commission CNEN 2025 (Brazil), central pay matrix level 3 (India), civil-service grade II/c (Indonesia, research reactors), Saudi class D (research reactor), wage percentiles of 51-8011 (United States), career service range (United Kingdom). Portugal has no reactor in use. Shared rows used: `ppop`, `indpay`, `occth`, `chemt`, `plineop`, `elec`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS485A | INSEE, PCS 2003, unit 485a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/485a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 51-8011, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/51-8011.00 |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| PP-FR-IEG | FNME-CGT, copy of the final text of May 2026 on the pay grid of the electricity and gas industry (IEG), article 4 and annex 1 | https://fnme-cgt.fr/wp-content/uploads/2026/05/projet-final-accord-de-branche-relatif-a-la-modernisation-de-la-grille-de-remuneration-des-ieg.pdf |
| NU-FR-CIDJ | CIDJ, Opérateur / Opératrice exploitation nucléaire | https://www.cidj.com/s-orienter/metiers/operateur-operatrice-exploitation-nucleaire |
| PP-NL-PLB | FNV, Cao Energie Productie- en Leveringsbedrijven 2025--2026 | https://www.fnv.nl/getmedia/5cb79e43-9c88-44a1-9039-f2603d3d736a/1380-productie-en-leveringsbedrijven-plb-cao-01-01-2025-tm-31-12-2026-v-20052025.pdf?ext=.pdf |
| NU-NL-CNV | CNV, Nieuwe bedrijfs-cao EPZ, 3 October 2025 | https://www.cnv.nl/publieke-diensten/energie/nieuws/nieuwe-bedrijfs-cao-epz-breng-je-stem-uit-2025-10-03/ |
| NU-EU-NL | European Nuclear Safety Regulators Group, Netherlands | https://nuclear-safety-regulators.ec.europa.eu/ensreg/overview/nuclear-eu/netherlands_en |
| NU-EU-PT | European Nuclear Safety Regulators Group, Portugal | https://nuclear-safety-regulators.ec.europa.eu/ensreg/overview/nuclear-eu/portugal_en |
| NU-ES-CNAT | BOE-A-2021-2019, V Convenio colectivo de Centrales Nucleares Almaraz-Trillo | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-2019 |
| NU-BR-CNEN | Comissão Nacional de Energia Nuclear, notice no. 1/2025, as corrected on 25 February 2025 | https://www.gov.br/cnen/pt-br/acesso-a-informacao/servidores-e-colaboradores/provimento/4-25-02-2025-edital-normativo-no-1-2025-retificado-conforme-dou-de-25-02-2025.pdf |
| NU-ID-R7 | Nuclear regulator BAPETEN, regulation 7/2019 on work permits | https://peraturan.bpk.go.id/Download/324566/Peraturan%20Bapeten%20Nomor%207%20Tahun%202019.pdf |
| NU-ID-BRIN | National research agency BRIN, policy paper on the staff of reactor operators | https://karya.brin.go.id/5441/1/Paper%20Kebijakan%20Pengelolaan%20SDM%20Operator.pdf |
| NU-SA-SPD | Saudipedia (Ministry of Media), What is the Low Power Research Reactor Project? | https://saudipedia.com/en/what-is-the-low-power-research-reactor-project |
| NU-US-CFR | Code of Federal Regulations, title 10, part 55, Operators' licenses, edition of 1 January 2024 | https://www.govinfo.gov/content/pkg/CFR-2024-title10-vol2/pdf/CFR-2024-title10-vol2-part55.pdf |
| NU-US-ONET | O*NET OnLine, Nuclear Power Reactor Operators 51-8011.00 | https://www.onetonline.org/link/details/51-8011.00 |
| NU-UK-NCS | National Careers Service, Nuclear technician | https://nationalcareers.service.gov.uk/job-profiles/nuclear-technician |
| UK-SE-0380 | Skills England, apprenticeship standard Nuclear technician (version for delivery in December 2026) | https://skillsengland.education.gov.uk/apprenticeships/st0380-v1-1 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| nucop:fr-pcs | France, INSEE's list of trades for unit 485A (supervisors and technicians in the production and distribution of energy, water and heating) names: Techniciens (production et distribution d'eau et d'énergie); Agent de maîtrise EDF (en centrale, exploitation) | 485A | unit | INSEE-PCS485A | 2026-12-23 |
| nucop:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 485A supervisors and technicians in the production and distribution of energy, water and heating, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 40 000 à 49 999 euros; 27-30 40 000 à 49 999 euros; 31-34 40 000 à 49 999 euros; all ages 40 000 à 49 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| nucop:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (nucop:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| nucop:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (nucop:fr-bts), work taken to start at about 20, age group ages 23--26 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| nucop:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (nucop:fr-bts), work taken to start at about 20, age group ages 23--26 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| nucop:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (nucop:fr-bts), work taken to start at about 20, age group ages 27--30 | 40000--49999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| nucop:us-oes | United States, wages of nuclear power reactor operators (SOC 51-8011), May 2025: P10 98,640, P25 109,440, median 122,890, P75 130,490, P90 149,310 | 122890 | USD a year | ONET-W | 2026-12-22 |
| nucop:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (nucop:us-oes) | 98640 | USD a year | ONET-W | 2026-12-22 |
| nucop:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (nucop:us-oes) | 109440 | USD a year | ONET-W | 2026-12-22 |
| nucop:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (nucop:us-oes) | 116160 | USD a year | ONET-W | 2026-12-22 |
| nucop:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (nucop:us-oes) | 122890 | USD a year | ONET-W | 2026-12-22 |
| nucop:br-est-2-3 | Estimate, Brazil, 2--3 years: the pay on admission (nucop:br-cnen) times half a grade of 3 % (indpay:br-imb-step, another public body): 8,082.63 x 1.015 | 8203.87 | BRL a month | NU-BR-CNEN | 2026-12-22 |
| nucop:br-est-5 | Estimate, Brazil, 5 years: the pay on admission (nucop:br-cnen) times one grade of 3 % (indpay:br-imb-step, another public body): 8,082.63 x 1.03 | 8325.11 | BRL a month | NU-BR-CNEN | 2026-12-22 |
| nucop:br-est-10 | Estimate, Brazil, 10 years: the pay on admission (nucop:br-cnen) times two grades of 3 % (indpay:br-imb-step, another public body): 8,082.63 x 1.0609 | 8574.86 | BRL a month | NU-BR-CNEN | 2026-12-22 |
| nucop:uk-est-0 | Estimate, United Kingdom, 0 years: the legal minimum of 2026 for a full-time year (indpay:uk-floor), above the starter's figure of the career service for nuclear technicians, 24,000 to 43,000 (nucop:uk-ncs) | 24784.5 | GBP a year | NU-UK-NCS | 2026-12-22 |
| nucop:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: a quarter of the way to the experienced figure of the career service for nuclear technicians, 24,000 to 43,000 (nucop:uk-ncs) | 29340 | GBP a year | NU-UK-NCS | 2026-12-22 |
| nucop:uk-est-5 | Estimate, United Kingdom, 5 years: half-way to the experienced figure of the career service for nuclear technicians, 24,000 to 43,000 (nucop:uk-ncs) | 33890 | GBP a year | NU-UK-NCS | 2026-12-22 |
| nucop:uk-est-10 | Estimate, United Kingdom, 10 years: the experienced figure of the career service for nuclear technicians, 24,000 to 43,000 (nucop:uk-ncs) | 43000 | GBP a year | NU-UK-NCS | 2026-12-22 |
| nucop:fr-coef | France, same grid: hiring coefficient 346.84 with a professional title at three years of study and 452.44 at five; floors of groups 11 and 13 400.92 and 485.73; derived with 543.18 euros and 24 %: 2,336.13; 3,047.40, x 1.02 = 3,108.35, x 1.037 = 3,160.15; 400.92 x 1.02 = 2,754.40; 485.73 x 1.037 = 3,392.67; the coefficients after the first are assumed by this book | 346.84--485.73 | coefficient | PP-FR-IEG | 2026-12-22 |
| nucop:fr-job | France, nuclear operator: runs one unit from the control room, reactor and electricity system, in normal and in accident operation; planned manoeuvres (lower power, speeding up the reaction, stopping the unit); organises the technicians in the field; writes reports, checks requests for work; tests | 5 | tasks | NU-FR-CIDJ | 2026-12-22 |
| nucop:fr-relay | France, same sheet: a relay meeting at the start and the end of every shift: state of the units, events of the last shift, plan of the next | 2 | meetings a shift | NU-FR-CIDJ | 2026-12-22 |
| nucop:fr-route | France, same sheet: at least three years after the baccalauréat with experience, or five years (engineer, master's); most often an engineer; then about two years of training inside EDF before full duty | 2 | years | NU-FR-CIDJ | 2026-12-22 |
| nucop:fr-where | France, same sheet: teams in three shifts round the clock; needs a healthy way of life; calm under stress | rule | text | NU-FR-CIDJ | 2026-12-22 |
| nucop:fr-pay | France, same sheet, citing EDF: 35,000 to 45,000 euros a year in all by diploma and experience | 35000--45000 | EUR a year | NU-FR-CIDJ | 2026-12-22 |
| nucop:nl-scale | Netherlands, energy producers, lowest pay by scale, January 2026: 7 2,765; 8 3,092; 9 3,332; 10 3,613; 11 3,953; 12 4,351 | 2765--4351 | EUR a month | PP-NL-PLB | 2026-12-22 |
| nucop:nl-place | Netherlands, same agreement: scales 7 to 8 on entry, 8 to 9 from two years, 10 at five, 11 to 12 at ten, assumed by this book | 7--12 | scales | PP-NL-PLB | 2026-12-22 |
| nucop:nl-epz | Netherlands, the owner of the Borssele plant has a company agreement from 1 November 2025 to 31 December 2026, on top of the sector agreement | 2 | agreements | NU-NL-CNV | 2026-12-22 |
| nucop:nl-plants | Netherlands: one nuclear power plant in operation (Borssele, since 1973), research reactors at Petten (isotopes for medicine) and Delft | 1 / 2 | plants / research reactors | NU-EU-NL | 2026-12-22 |
| nucop:es-tab | Spain, Almaraz and Trillo, yearly pay 2021: level 12 46,952.39; 13 44,792.55; 14 42,732.11; 15 40,766.41; 16 38,891.19; 17 37,102.20 | 37102.20--46952.39 | EUR a year | NU-ES-CNAT | 2026-12-22 |
| nucop:es-lic | Spain, same agreement: yearly licence supplement: supervisor 21,815.66, reactor operator 17,620.36, turbine operator 14,264.06; a quarter in the first year of the licence, half in the second, three quarters in the third, all from the fourth | 14264.06--21815.66 | EUR a year | NU-ES-CNAT | 2026-12-22 |
| nucop:es-place | Spain, derived: 38,891.19 + 4,405.09 = 43,296.28; 40,766.41 + 8,810.18 = 49,576.59; 40,766.41 + 13,215.27 = 53,981.68; 42,732.11 + 17,620.36 = 60,352.47; 44,792.55 and 46,952.39 + 17,620.36 = 62,412.91 and 64,572.75; the levels are assumed by this book | 12--17 | levels | NU-ES-CNAT | 2026-12-22 |
| nucop:es-shift | Spain, same agreement: at least seven teams in rotating closed shifts of about 8.25 hours; a year has 106 shifts on working days, 50 on other days and 52 nights; posts in the control room: supervisor, reactor operator, turbine operator | 106 / 50 / 52 | shifts a year | NU-ES-CNAT | 2026-12-22 |
| nucop:es-keep | Spain, same agreement: the licence is granted by the nuclear safety council and renewed periodically; half of the supplement stays for good after ten years with the licence, all after twenty | 10 / 20 | years | NU-ES-CNAT | 2026-12-22 |
| nucop:es-health | Spain, same agreement: holders of a licence who lose it for physical or mental reasons beyond their will are covered by a special article of the agreement | rule | text | NU-ES-CNAT | 2026-12-22 |
| nucop:es-off | Spain, same agreement: licence holders may work for a time outside the shifts: command and advisory posts, technical help to others, studies, training | 4 | kinds of work | NU-ES-CNAT | 2026-12-22 |
| nucop:uk-other | United Kingdom, same page: the skills can also be used in other engineering or power industries | rule | text | NU-UK-NCS | 2026-12-22 |
| nucop:pt-none | Portugal: one research reactor, without fuel since early 2019, in transition to decommissioning; no nuclear energy activities planned in the near future | 0 | reactors in use | NU-EU-PT | 2026-12-22 |
| nucop:br-cnen | Brazil, nuclear energy commission, 2025, Tecnologista class A, degree level: 8,082.63 without a further title, 40 hours; one place at the nuclear engineering institute in Rio de Janeiro for work at the research reactor (code 420) | 8082.63 / 1 | BRL a month / place | NU-BR-CNEN | 2026-12-22 |
| nucop:br-test | Brazil, same notice, that post: objective test, written essay, titles and experience; subjects: atomic physics, chain reaction, neutrons, protection from radiation, instruments | 3 | stages | NU-BR-CNEN | 2026-12-22 |
| nucop:in-place | India: a technician of the atomic energy service placed in level 3 of the central pay matrix, assumed by this book | 3 | level | IP-IN-7CPC | 2026-12-22 |
| nucop:id-job | Indonesia, three research reactors (Serpong, Bandung, Yogyakarta); 164 people needed in all and 44 missing; every operator and supervisor needs a work permit of the regulator | 3 / 164 / 44 | reactors / people | NU-ID-BRIN | 2026-12-22 |
| nucop:id-lic | Indonesia, regulation 7/2019: an operator needs at least a three-year diploma in engineering, physics or chemistry and one year of work under a supervisor, two years for a research reactor of more than 2 megawatts | 3 / 1--2 | years | NU-ID-R7 | 2026-12-22 |
| nucop:id-term | Indonesia, same regulation: the permit of an operator is valid for three years | 3 | years | NU-ID-R7 | 2026-12-22 |
| nucop:sa-reactor | Saudi Arabia: the Low Power Research Reactor, begun in 2018, 100 kilowatts, is the first research reactor of the country | 1 / 100 | reactor / kilowatts | NU-SA-SPD | 2026-12-22 |
| nucop:us-lic | United States, part 55: an operator needs a licence of the federal commission: written examination and operating test, medical examination; valid for one plant only; expires after six years | 6 | years | NU-US-CFR | 2026-12-22 |
| nucop:us-keep | United States, same part: at least seven 8-hour or five 12-hour shifts each quarter of the year to stay active; a requalification programme of at most 24 months, with a written examination and an operating test every year; training on a simulator of the plant | 7 / 5 / 24 | shifts / shifts / months | NU-US-CFR | 2026-12-22 |
| nucop:us-tasks | United States, nuclear reactor operators: position the rods and steer neutron flux, coolant temperature and power by the procedures; lock out equipment for repair; answer to anything abnormal; watch all systems | 4 | tasks | NU-US-ONET | 2026-12-22 |
| nucop:us-ctx | United States, same group: indoors in a controlled climate every day 99 %; exactness extremely important 91 %; an error extremely serious 82 %; more than 40 hours a week 70 %; time pressure every day 61 %; radiation every day 38 %; sitting more than half the time 65 %; very high responsibility for the safety of others 66 % | 99 / 91 / 82 / 70 / 61 / 38 / 65 / 66 | % of answers | NU-US-ONET | 2026-12-22 |
| nucop:us-edu | United States, same group, asked of a new hire: high-school diploma 50 % | 50 | % of answers | NU-US-ONET | 2026-12-22 |
| nucop:us-emp | United States, same group: 5,200 employees in 2025; employment expected to fall by 1 % or more by 2035; 400 openings a year | 5200 / 400 | employees / openings | NU-US-ONET | 2026-12-22 |
| nucop:uk-ncs | United Kingdom, nuclear technician: 24,000 pounds for a starter and 43,000 with experience; safety and daily running of nuclear power stations; days, nights and weekends; level 5 higher apprenticeship or a level 3 apprenticeship in maintenance and operations with training on the job; 4 or 5 GCSEs with English, mathematics and a science | 24000--43000 | GBP a year | NU-UK-NCS | 2026-12-22 |
| nucop:uk-next | United Kingdom, same page, next posts: maintenance shift supervisor, radiation safety adviser, nuclear engineer | 3 | posts | NU-UK-NCS | 2026-12-22 |
| nucop:uk-std | England, apprenticeship standard Nuclear technician, level 5: typical duration, without the assessment | 36 | months | UK-SE-0380 | 2026-12-22 |
