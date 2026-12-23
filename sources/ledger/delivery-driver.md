# Ledger --- Delivery driver (prefix `deliv`), Book 2, written 2026-12-22

Pay: INSEE unit 643A (France); road haulage agreement 2026, scale C (Netherlands); logistics and parcels agreement of the Madrid region, 2026 (Spain); road haulage agreement 2026 (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for semi-skilled work, central sphere (India); sector minimum of the district of Tangerang (Indonesia); Saudi class B; 53-3033 (United States); ASHE 8214 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-3033, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-3033.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| RT-ID-BAN | Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| DD-UK-NCS | National Careers Service, Delivery van driver | https://nationalcareers.service.gov.uk/job-profiles/delivery-van-driver |
| DD-FR-TP | France compétences, professional title RNCP41633 Conducteur livreur sur véhicule utilitaire léger | https://www.francecompetences.fr/recherche/rncp/41633/ |
| DD-US-ONET | O*NET OnLine, Light Truck Drivers 53-3033.00 | https://www.onetonline.org/link/details/53-3033.00 |
| DD-NL-STL | STL (sector institute), reference functions of couriers, 2025 | https://stl.files.prepr.io/4gprix1mddsk/koeriersfunctie-2025.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| deliv:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 643A delivery drivers and couriers, full-time jobs held all year, median band of gross annual pay by age: 19-22 24 000 à 25 999 euros; 23-26 24 000 à 25 999 euros; 27-30 24 000 à 25 999 euros; 31-34 26 000 à 27 999 euros; all ages 26 000 à 27 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| deliv:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (deliv:fr-bts), work taken to start at about 20, age group ages 19--22 | 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| deliv:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (deliv:fr-bts), work taken to start at about 20, age group ages 23--26 | 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| deliv:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (deliv:fr-bts), work taken to start at about 20, age group ages 23--26 | 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| deliv:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (deliv:fr-bts), work taken to start at about 20, age group ages 27--30 | 24000--25999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| deliv:us-oes | United States, wages of light truck drivers (SOC 53-3033), May 2025: P10 30,800, P25 37,270, median 44,860, P75 52,310, P90 80,310 | 44860 | USD a year | ONET-W | 2026-12-22 |
| deliv:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (deliv:us-oes) | 30800 | USD a year | ONET-W | 2026-12-22 |
| deliv:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (deliv:us-oes) | 37270 | USD a year | ONET-W | 2026-12-22 |
| deliv:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (deliv:us-oes) | 41060 | USD a year | ONET-W | 2026-12-22 |
| deliv:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (deliv:us-oes) | 44860 | USD a year | ONET-W | 2026-12-22 |
| deliv:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8214 delivery drivers and couriers, full-time employee jobs (82.0 thousand): gross annual pay, P10 21,246, P25 24,358, median 27,692, P75 33,158 | 27692 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| deliv:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (deliv:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| deliv:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (deliv:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| deliv:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (deliv:uk-ashe) | 26020 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| deliv:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (deliv:uk-ashe) | 27690 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| deliv:in-est-5 | Estimate, India, 5 years: the legal minimum of semi-skilled work in area B (minw:in-constr), 794 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 20,644 x 1.0609 | 21901 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| deliv:in-est-10 | Estimate, India, 10 years: the legal minimum of semi-skilled work in area B (minw:in-constr), 794 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 20,644 x 1.2299 | 25390 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| deliv:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.0315 (indpay:id-sen) | 5418000--5418000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| deliv:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.064 (indpay:id-sen) | 5589000--5589000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| deliv:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-tan2, roadt:id-tan2) times the seniority factor 1.1677 (indpay:id-sen) | 6134000--6134000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| deliv:uk-tasks | United Kingdom, delivery van driver: collect items from a warehouse; plan routes and arrange the items in the order of delivery; contact customers and update tracking systems; deliver, issue invoices and get signatures; record mileage and fuel; bring undelivered items back | 6 | tasks | DD-UK-NCS | 2026-12-22 |
| deliv:uk-hours | United Kingdom, same page: 20 to 42 hours a week, with evenings and weekends; 20,000 pounds a year for starters, 27,000 for experienced workers | 20--42 | hours a week | DD-UK-NCS | 2026-12-22 |
| deliv:uk-route | United Kingdom, same page: intermediate apprenticeship as express delivery operative or as urban driver, around 1 year, with some GCSEs; or a direct application, for which experience of warehouses or driving is useful but not always essential | 1 | year | DD-UK-NCS | 2026-12-22 |
| deliv:uk-lic | United Kingdom, same page: the right licence for the vehicle; category C1 for a delivery lorry of 7.5 tonnes | 7.5 | tonnes | DD-UK-NCS | 2026-12-22 |
| deliv:uk-self | United Kingdom, same page: self-employed drivers tend to be paid per delivery, so that pay can vary from month to month; they need their own vehicle and must check the insurance for the vehicle and for the goods | 3 | points | DD-UK-NCS | 2026-12-22 |
| deliv:uk-next | United Kingdom, same page: delivery co-ordinator with a team of drivers; road transport manager; driver of cash and valuables, with a security licence and special training | 3 | moves | DD-UK-NCS | 2026-12-22 |
| deliv:fr-tp | France, professional title delivery driver on a light commercial vehicle, level 3 | 3 | level | DD-FR-TP | 2026-12-22 |
| deliv:fr-start | France, same title: at the start of the shift the driver checks the papers of vehicle and goods, the working order of the vehicle, its equipment and the digital devices, reads the instructions and reports what does not match | 5 | checks | DD-FR-TP | 2026-12-22 |
| deliv:fr-load | France, same title: loads, spreads, wedges and lashes the goods along the route; warns the customer of the arrival; hands over, fills in the papers and has them signed; may exchange crates and pallets, assemble or start up an appliance and take an old one back | 7 | tasks | DD-FR-TP | 2026-12-22 |
| deliv:fr-cond | France, same title: hours may be early or late; the route can cause stress; loading and delivering ask for good physical condition; the driver watches out for crime | 4 | points | DD-FR-TP | 2026-12-22 |
| deliv:fr-self | France, same title: drivers who deliver to private homes often work in very small firms or are self-employed | 2 | statuses | DD-FR-TP | 2026-12-22 |
| deliv:fr-emp | France, same title: parcel and express carriers, and industrial or trading firms with transport of their own, such as post and pharmacy supply | 4 | employers | DD-FR-TP | 2026-12-22 |
| deliv:fr-dis | France, same title: the driver takes the needs of customers with a disability into account; eco-driving is part of the work | 2 | points | DD-FR-TP | 2026-12-22 |
| deliv:nl-bike | Netherlands, reference function of the bicycle courier: delivers documents and medicines by cargo bike, electric or with a trailer; scale B | 1 | scale below the van | DD-NL-STL | 2026-12-22 |
| deliv:nl-kc | Netherlands, reference function of the direct courier in a town: 40 to 60 express items a day, 5 to 15 trips, a van with a load of up to 1,000 kg and licence B; about 55,000 km a year; plans the route, checks numbers and damage, has the right person sign; scale C | 40--60 / 1000 / 55000 | items a day / kg / km a year | DD-NL-STL | 2026-12-22 |
| deliv:nl-load | Netherlands, same function: parcels of up to 30 kg only now and then; the same posture at the wheel every day, in and out of the van all the time, stairs, and weather; a fixed time for the orders taken | 30 | kg | DD-NL-STL | 2026-12-22 |
| deliv:nl-sys | Netherlands, reference function of the courier on a fixed route: 40 to 60 stops, shops, institutions and firms all over the country, about 80,000 km a year; takes returns back; finds a way around faults and closed roads; scale C | 40--60 / 80000 | stops / km a year | DD-NL-STL | 2026-12-22 |
| deliv:nl-int | Netherlands, same document: couriers on international trips stand in scale D or E | 2 | scales | DD-NL-STL | 2026-12-22 |
| deliv:us-tasks | United States, light truck drivers: check loads against the papers; load and unload; inspect tyres, lights, brakes, oil and water; read maps; collect payments; keep logs; report delays and accidents; change tyres or bulbs on the road | 8 | tasks | DD-US-ONET | 2026-12-22 |
| deliv:us-ctx | United States, light truck drivers: in a closed vehicle daily 85 %; constant contact with others 79 %; more than 40 hours a week 72 %; outdoors in all weather daily 71 %; hands busy almost all the time 63 %; time pressure daily 56 %; protective equipment daily 52 %; contaminants daily 40 %; very hot or cold daily 35 % | 85 / 79 / 72 / 71 / 63 / 56 / 52 / 40 / 35 | % of answers | DD-US-ONET | 2026-12-22 |
| deliv:us-kg | United States, the group ends below 26,001 pounds of total weight, which is 11.8 tonnes | 11.8 | tonnes | DD-US-ONET | 2026-12-22 |
| deliv:us-emp | United States: 1,068,500 employees as light truck drivers in 2025 | 1068500 | employees | DD-US-ONET | 2026-12-22 |
| deliv:us-walk | United States, same group: customers and the public extremely important 59 %; walking or running for more than half of the time or almost all of it 50 % | 59 / 50 | % of answers | DD-US-ONET | 2026-12-22 |
