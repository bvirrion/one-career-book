# Ledger --- Metrology technician (prefix `mtrol`), Book 2, written 2026-12-22

Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; INB (which names the technician in metrology); the Indian central pay matrix (Technician of the national research council);
the Indonesian civil service (diploma entrant); the national wages of occupation 17-3028 (United States); careers service and ASHE 3119 for the United Kingdom.
Shared rows used: `indpay`, `elec`, `minw`, `scipay` (CSIR technician), `occth` (Indonesian grade II/c), `addman` (ASHE 3119), `indrt` (Dutch engineering technician).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS479B | INSEE, PCS 2003, unit 479b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/479b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 17-3028, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/17-3028.00 |
| IP-FR-MET | Metalworking agreement, minimum pay 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-7CPC | 7th CPC pay matrix (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-BR-INB | INB, public competition of 2026, notice and pay (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| PT-AIM10-M | Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| FR-CIDJ-MET | CIDJ, Métrologue | https://www.cidj.com/s-orienter/metiers/metrologue |
| FR-RNCP38901 | France compétences, RNCP38901, CQP Contrôleur en métrologie dimensionnelle | https://www.francecompetences.fr/recherche/rncp/38901/ |
| FR-RNCP35479 | France compétences, RNCP35479, BUT Mesures physiques: Techniques d'instrumentation | https://www.francecompetences.fr/recherche/rncp/35479/ |
| IN-DGT-IM | Directorate General of Training, curriculum Instrument Mechanic, Craftsmen Training Scheme, July 2022 | https://dgt.gov.in/sites/default/files/Instrument%20Mechanic_CTS2.0_NSQF-4.pdf |
| ES-CEM-F | Centro Español de Metrología, Formación, course year 2025-2026 | https://www.cem.es/es/servicios/formacion |
| IN-NPL | CSIR-National Physical Laboratory, home page | https://www.nplindia.in/ |
| BR-INMETRO-T | Inmetro, Estão abertas 66 vagas para cursos técnicos (admission for 2027) | https://www.gov.br/inmetro/pt-br/centrais-de-conteudo/noticias/2026/inmetro-e-instituto-federal-fluminense-abrem-66-vagas-para-cursos-tecnicos |
| ID-AKMET26 | Akademi Metrologi dan Instrumentasi (Ministry of Trade), admission of new students 2026 | https://v3.akmet.ac.id/pengumuman-penerimaan-mahasiswa-baru-akmet-tahun-2026/ |
| ID-AKMET-P | Akademi Metrologi dan Instrumentasi, profile of the graduates of the D3 course | https://v3.akmet.ac.id/profil-lulusan-d3-metrologi-dan-instrumentasi/ |
| ID-BKN-PP5 | Government Regulation 5 of 2024, civil-service basic pay (as read for `scipay`) | sources/ledger/lab-pay.md |
| US-OPM-3378 | Office of Personnel Management, federal wage system standard, Precision Measurement Equipment Calibrating, 3378, June 2010 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3300/fws3378.pdf |
| US-ONET-CAL | O*NET OnLine, Calibration Technologists and Technicians 17-3028.00 | https://www.onetonline.org/link/details/17-3028.00 |
| UK-NCS-MET | National Careers Service, Metrologist | https://nationalcareers.service.gov.uk/job-profiles/metrologist |
| UK-SE-0282P | Metrology technician ST0282, end-point assessment plan AP02, November 2020 | https://skillsengland.education.gov.uk/media/4701/st0282_metrologytechnician_ap02_for_publication_27112020.pdf |
| ONS-ASHE-T14 | ONS, ASHE 2025 Table 14 (as read for `addman`) | sources/ledger/additive-manufacturing-technician.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| mtrol:fr-pcs | France, INSEE's list of trades for unit 479B (salaried experts of technician level, various technicians) names: Technicien en métrologie | 479B | unit | INSEE-PCS479B | 2026-12-23 |
| mtrol:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 479B salaried experts of technician level, various technicians, full-time jobs held all year, median band of gross annual pay by age: 19-22 22 000 à 23 999 euros; 23-26 30 000 à 34 999 euros; 27-30 35 000 à 39 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mtrol:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (mtrol:fr-bts), work taken to start at about 20, age group ages 19--22; its lower end is raised to the legal minimum of 2026 | 22768--23999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mtrol:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (mtrol:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mtrol:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (mtrol:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mtrol:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (mtrol:fr-bts), work taken to start at about 20, age group ages 27--30 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| mtrol:us-oes | United States, wages of calibration technologists and technicians (SOC 17-3028), May 2025: P10 46,680, P25 56,380, median 67,820, P75 92,080, P90 106,550 | 67820 | USD a year | ONET-W | 2026-12-23 |
| mtrol:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (mtrol:us-oes) | 46680 | USD a year | ONET-W | 2026-12-23 |
| mtrol:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (mtrol:us-oes) | 56380 | USD a year | ONET-W | 2026-12-23 |
| mtrol:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (mtrol:us-oes) | 62100 | USD a year | ONET-W | 2026-12-23 |
| mtrol:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (mtrol:us-oes) | 67820 | USD a year | ONET-W | 2026-12-23 |
| mtrol:br-est-5 | Estimate, Brazil, 5 years: the basic pay at INB (indpay:br-inb) times one grade of 3 % (indpay:br-imb-step): 3,452 x 1.03 | 3555.56 | BRL a month | IP-BR-INB | 2026-12-22 |
| mtrol:br-est-10 | Estimate, Brazil, 10 years: the basic pay at INB (indpay:br-inb) times two grades of 3 % (indpay:br-imb-step): 3,452 x 1.0609 | 3662.23 | BRL a month | IP-BR-INB | 2026-12-22 |
| mtrol:fr-place | France, national metalworking agreement: a metrology technician placed in class 4 at entry, 5 after two years, 6 after five, 7 to 8 after ten, assumed by this book | 4--8 | classes | IP-FR-MET | 2026-12-22 |
| mtrol:nl-place | Netherlands, metal and engineering agreement: a metrology technician placed in group E, from five years in E to F, after ten years on the top step of F, assumed by this book | E / F | groups | IP-NL-MT | 2026-12-22 |
| mtrol:es-place | Spain, Madrid metal agreement: group 5 at entry, 4 from two years, 4 to 3 after ten, assumed by this book | 5 / 4 / 3 | groups | IP-ES-MET | 2026-12-22 |
| mtrol:pt-place | Portugal, metalworking agreement: no post of metrology in the text; grades of the quality controller (8 and 7), then of the quality technician (6 and 5), assumed by this book | 8--5 | grades | PT-AIM10-M | 2026-12-22 |
| mtrol:br-inb | Brazil, INB, technician in metrology (Resende): technical work of inspection, tests and measurements, preventive and corrective maintenance of measuring instruments, metrological tests; technical diploma in metrology or an equivalent one and registration with the professional council | 3452 | BRL a month | IP-BR-INB | 2026-12-22 |
| mtrol:br-exam | Brazil, INB, examination programme for the technician in metrology: error and uncertainty, traceability, primary and secondary standards, calibration intervals and certificates, instruments for length, electricity, pressure, temperature, flow and mass | 6 | subjects | IP-BR-INB | 2026-12-22 |
| mtrol:es-cem | Spain, national metrology centre with the distance university UNED: certificate of introduction (10 credits), expert diploma in metrology techniques (25), own master's degree (60); for people at work in calibration and test laboratories, quality departments, public bodies; virtual courses at basic, middle and advanced level | 10 / 25 / 60 | credits | ES-CEM-F | 2026-12-22 |
| mtrol:in-npl | India, the CSIR-National Physical Laboratory is the national metrology institute; it develops measurement and calibration standards and offers calibration and testing | 1 | institute | IN-NPL | 2026-12-22 |
| mtrol:br-inmetro | Brazil, technical course in metrology of the federal institute IFF on the campus of the national metrology institute Inmetro (Xerém, Rio de Janeiro): two years, afternoons, from the second year of upper secondary or after it; admission test; 25 places for 2027 (66 in three courses) | 2 / 25 | years / places | BR-INMETRO-T | 2026-12-22 |
| mtrol:in-place | India: a technician of a national laboratory stands for the metrology technician, and the cells for 0, 2 to 3, 5 and 10 years of the same level are used, assumed by this book | 2 | level | IP-IN-7CPC | 2026-12-22 |
| mtrol:fr-job | France, metrologist: checks, calibrates, repairs and improves measuring devices (thermometer, balance, flow meter) so that their results can be trusted; analyses breakdowns, writes reports and procedures, advises and trains users; every industry | 1 | description | FR-CIDJ-MET | 2026-12-22 |
| mtrol:fr-alone | France, same page: mostly works alone, so must be independent and react fast to a breakdown; mostly under an engineer in metrology; may travel abroad, so English matters; must follow changes in the standards | 1 | description | FR-CIDJ-MET | 2026-12-22 |
| mtrol:fr-next | France, same page: sought after in aircraft and car making; often hired after an internship; with the years specialised inspector, then expert; beginner 1,600 euros gross a month (no date) | 1600 | EUR a month | FR-CIDJ-MET | 2026-12-22 |
| mtrol:fr-cqp | France, certificate of the metal industry in dimensional metrology: chooses the instrument, checks its state, confirms the method (uncertainty, repeatability), measures by hand or on a three-dimensional measuring machine, writes the report, isolates parts that do not conform, defines from the standards how common instruments are calibrated | 1 | description | FR-RNCP38901 | 2026-12-22 |
| mtrol:fr-cqp-where | France, same sheet: inspection area, laboratory, metrology room, workshop; temperature and humidity must be watched; day work or shifts | 1 | list | FR-RNCP38901 | 2026-12-22 |
| mtrol:fr-cqp-n | France, same certificate, 2022: 34 people certified; six months later 96 % at work, 70 % in this trade | 34 / 96 / 70 | people / % / % | FR-RNCP38901 | 2026-12-22 |
| mtrol:fr-but | France, BUT in physical measurements, path instrumentation techniques: chooses and sets up the measuring chain from the sensor to the data; metrology of a stock of instruments; beginner posts technician in physical measurements, in a test laboratory, metrologist; after 2 or 3 years assistant engineer | 2--3 | years | FR-RNCP35479 | 2026-12-22 |
| mtrol:in-im | India, trade certificate Instrument Mechanic: two years, 1,200 hours a year, plus 150 hours a year in industry; class 10 with science and mathematics; age 14; calibration of electrical, pressure, flow, level and temperature instruments, calibration standards | 2 / 1200 / 150 | years / hours / hours | IN-DGT-IM | 2026-12-22 |
| mtrol:id-akmet | Indonesia, academy of metrology of the Ministry of Trade, 2026: three waves of admission; any upper-secondary diploma for the regular path; scholarship paths up to age 21; tests of mathematics, physics and general subjects, psychological test, interview | 3 / 21 | waves / years of age | ID-AKMET26 | 2026-12-22 |
| mtrol:id-akmet-job | Indonesia, same academy, three-year diploma (D3) in metrology and instrumentation: graduates become calibration staff or skilled verifiers of weights and measures (penera) | 2 | jobs | ID-AKMET-P | 2026-12-22 |
| mtrol:us-def | United States, federal standard for calibrators: calibration compares an instrument with a standard of higher accuracy, documents its accuracy and adjusts it if needed; traceable through an unbroken chain of comparisons to national or international standards | 1 | rule | US-OPM-3378 | 2026-12-22 |
| mtrol:us-env | United States, same standard: temperature, humidity, vibration, power supply and radiated energy must be kept from disturbing the calibration; the effect of temperature and humidity is calculated | 5 | influences | US-OPM-3378 | 2026-12-22 |
| mtrol:us-doc | United States, same standard: labels each instrument, records deviations and the interval to the next calibration, sends out-of-tolerance notices; must be precise, thorough, exacting and meticulous | 4 | duties | US-OPM-3378 | 2026-12-22 |
| mtrol:us-items | United States, same standard, grade 11: multimeters, oscilloscopes, signal generators, torque wrenches, thermometers, gauge blocks, radiation detection instruments; sets up the work station, uses automated procedures; no deviation from a published procedure without approval; work is audited | 11 | grade | US-OPM-3378 | 2026-12-22 |
| mtrol:us-new | United States, same standard, grade 11: without the standard needed, the calibrator finds an adequate substitute; if there is none, recommends and prepares a new or changed calibration procedure for approval at a higher level | 1 | rule | US-OPM-3378 | 2026-12-22 |
| mtrol:us-math | United States, same standard: algebra, geometry, trigonometry, probability and statistics to calculate the uncertainty; scientific notation; units | 5 | subjects | US-OPM-3378 | 2026-12-22 |
| mtrol:us-grade | United States, same standard: grade 11 is the journey level; grade 12 for reference standards and unusually complex systems, with very critical tolerances | 11 / 12 | grades | US-OPM-3378 | 2026-12-22 |
| mtrol:us-phys | United States, same standard: often lifts up to 23 kg; long periods seated, frequent standing and bending; steady hands and good sight for very small parts; clean, well-lit rooms, at times clean rooms with special garments, at times at the user's site; risk of electric shock, burns, cuts | 23 | kg | US-OPM-3378 | 2026-12-22 |
| mtrol:us-tasks | United States, calibration technicians: maintain or repair measuring devices, verify dimensions, conduct calibration tests, read drawings and technical orders, look for surface defects, compare pressure, temperature or humidity readings with known standards, write reports | 7 | tasks | US-ONET-CAL | 2026-12-22 |
| mtrol:us-emp | United States, same group: 17,000 employees in 2025; growth faster than average (5 to 6 %) to 2035; 1,500 openings a year | 17000 / 1500 | employees / openings | US-ONET-CAL | 2026-12-22 |
| mtrol:uk-pay | United Kingdom, metrologist, starter to experienced | 26000--45000 | GBP a year | UK-NCS-MET | 2026-12-22 |
| mtrol:uk-hours | United Kingdom, same page: 37 to 40 hours a week, between 8 am and 6 pm | 37--40 | hours a week | UK-NCS-MET | 2026-12-22 |
| mtrol:uk-job | United Kingdom, same page: uses handheld and computerised instruments, checks and calibrates tools in line with recognised standards, solves problems, inspects products, tools and machine parts, records results; plant, laboratory or visits to sites; may be noisy | 1 | description | UK-NCS-MET | 2026-12-22 |
| mtrol:uk-route | United Kingdom, same page: apprenticeships at level 3 or level 5, about 3 years; 4 or 5 GCSEs at grades 9 to 4 with English, mathematics and science; college course, or a degree with 2 or 3 A levels including mathematics and a science | 3 | years | UK-NCS-MET | 2026-12-22 |
| mtrol:uk-next | United Kingdom, same page: team management or a specialised area of measurement; registration as engineering technician, incorporated or chartered engineer; industries from energy and aircraft to healthcare | 2 | directions | UK-NCS-MET | 2026-12-22 |
| mtrol:uk-epa | England, apprenticeship metrology technician, level 3: typically 36 months; assessed while planning and carrying out a measurement, recording the results, and in a discussion | 36 | months | UK-SE-0282P | 2026-12-22 |
| mtrol:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of science, engineering and production technicians (addman:uk-ashe) | 29388 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| mtrol:uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (addman:uk-ashe) | 36159 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
