# Ledger --- road transport and logistics, shared rows (prefix `roadt`), Book 2, written 2026-12-22

Shared rows of Book 2's writer (stint 9) for the part "Road transport and logistics": licences, driving hours, pay scales and
courses that more than one career of the part uses. All pages read on 2026-12-22. How a pay cell is computed is in
`sources/notes/book2.md`, "Stint 9".

## Sources

| key | source | URL |
|---|---|---|
| RT-EU-CPC | European Union, Directive (EU) 2022/2561 on the initial qualification and periodic training of drivers | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022L2561 |
| RT-UK-HRS | GOV.UK, Drivers' hours: EU rules | https://www.gov.uk/drivers-hours/eu-rules |
| RT-UK-LB | GOV.UK, Become a qualified lorry or bus driver | https://www.gov.uk/become-lorry-bus-driver |
| RT-US-91 | US Code of Federal Regulations, 49 CFR 383.91, commercial motor vehicle groups | https://www.law.cornell.edu/cfr/text/49/383.91 |
| RT-US-93 | US Code of Federal Regulations, 49 CFR 383.93, endorsements | https://www.law.cornell.edu/cfr/text/49/383.93 |
| RT-US-ELD | US Code of Federal Regulations, 49 CFR 380.609, entry-level driver training | https://www.law.cornell.edu/cfr/text/49/380.609 |
| RT-US-HRS | US Code of Federal Regulations, 49 CFR 395.3, maximum driving time | https://www.law.cornell.edu/cfr/text/49/395.3 |
| RT-BR-CTB | Câmara dos Deputados, Brazil, Lei 9.503 (Código de Trânsito Brasileiro), updated text | https://www2.camara.leg.br/legin/fed/lei/1997/lei-9503-23-setembro-1997-372348-normaatualizada-pl.html |
| RT-IN-MVA | India, Motor Vehicles Act 1988, copy of the High Court of Tripura (older text: only the articles named) | https://www.thc.nic.in/Central%20Governmental%20Acts/Motor%20Vehicles%20Act,%201988..pdf |
| RT-ID-SIMB | Indonesia Baik (government), conditions for the lorry and bus licences SIM B I and B II | https://indonesiabaik.id/infografis/mau-bikin-sim-b-cek-dulu-syaratnya |
| RT-ID-SIM | Indonesia Baik (government), minimum ages for driving licences | https://indonesiabaik.id/infografis/batas-usia-bikin-sim-terbaru |
| RT-SA-LAW | Ministry of Investment, Saudi Arabia, Road Transport Law, English text | https://misa.gov.sa/app/uploads/2025/07/Road-Transport-Law.pdf |
| RT-NL-GOED | FNV, cao Beroepsgoederenvervoer over de weg en verhuur van mobiele kranen 2026 | https://www.fnv.nl/getmedia/8722c0b0-ecb3-4b77-afa1-561a9b5bae1c/498-beroepsgoederenvervoer-over-de-weg-en-verhuur-van-mobiele-kranen-cao-01-01-2026-tm-31-12-2026-v10022026.pdf?ext=.pdf |
| RT-NL-CHF | STL (sector institute), reference functions of drivers | https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf |
| RT-NL-C95 | CBR, Netherlands, code 95 | https://www.cbr.nl/nl/beroepsexamens/code-95.htm |
| RT-PT-ANT | Boletim do Trabalho e Emprego no. 9 of 8 March 2026, road haulage agreement (ANTRAM), pay table and annexes III and IV | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf |
| RT-BR-GUA | SETCESP, floors of the road haulage agreement for Guarulhos and Arujá, May 2026 | https://setcesp.org.br/noticias/setcesp-assina-convencao-coletiva-com-o-sindicargas-guarulhos-e-aruja/ |
| RT-ES-MLOG | CCOO, agreement of logistics, parcels and activities attached to goods transport, Madrid region, tables of 2026 | https://ccoo.app/wp-content/uploads/ccoo-covenants/convenio-colectivo-logistica-paqueteria-y-actividades-anexas-al-transporte-de-mercancias-de-c-autonoma-de-madrid.pdf |
| RT-ES-REP | Ministry of Education, Spain, national list of professional certificates | https://educacionfpydeportes.gob.es/dam/jcr:b0e8645b-f9f0-43b6-b581-83a868422047/repertoriocertificadosprofesionales.pdf |
| RT-IN-NMP | New Mangalore Port Authority, pay structure of the departments | https://newmangaloreport.gov.in/sites/default/files/2024-09/Pay%20Structure.pdf |
| RT-ID-BAN | Governor of Banten, decree on the sectoral minimum wages of the districts 2026 | https://ppid.bantenprov.go.id/informasi-publik/download/kepgub-banten-upah-minimum-sektoral-kabupaten-dan-kota-tahun-2026-202512241555.pdf |
| RT-ID-KAL | Governor of East Kalimantan, district and sectoral minimum wages 2026 | https://disnakertrans.kaltimprov.go.id/download/upah-minimum-kabupaten-kota-dan-upah-minimum-sektoral-kabupaten-kota-tahun-2026/?wpdmdl=1209 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| roadt:eu-cpc | European Union, professional lorry and bus drivers: initial qualification of 280 hours with at least 20 hours at the wheel, or an accelerated one of 140 hours | 280 / 140 | hours | RT-EU-CPC | 2026-12-22 |
| roadt:eu-per | European Union, same directive: 35 hours of further training every five years | 35 | hours in 5 years | RT-EU-CPC | 2026-12-22 |
| roadt:eu-agec | European Union, same directive: lorries above 7.5 tonnes from 18 with the full qualification, from 21 with the accelerated one | 18 / 21 | years | RT-EU-CPC | 2026-12-22 |
| roadt:eu-aged | European Union, same directive: buses from 21 with the full qualification and from 23 with the accelerated one; states may allow younger drivers, from 20 or 18, under conditions | 21 / 23 | years | RT-EU-CPC | 2026-12-22 |
| roadt:eu-scope | European Union, same directive: it covers drivers of vehicles that need a licence of the categories C1, C, D1 or D, with or without a trailer | 4 | categories | RT-EU-CPC | 2026-12-22 |
| roadt:uk-hrs | United Kingdom, drivers' hours under the EU rules: at most 9 hours of driving a day, 10 hours twice a week; 56 hours in a week, 90 in two weeks; a break of 45 minutes after 4 and a half hours | 9 / 10 / 56 / 90 / 45 | hours / hours / hours / hours / minutes | RT-UK-HRS | 2026-12-22 |
| roadt:uk-rest | United Kingdom, same rules: 11 hours of rest a day, which may be cut to 9 hours three times between two weekly rests; 45 hours of weekly rest, 24 hours every other week; most vehicles record the hours on a tachograph | 11 / 9 / 45 / 24 | hours | RT-UK-HRS | 2026-12-22 |
| roadt:uk-cpc | United Kingdom, lorry and bus drivers: full car licence, over 18 with some exceptions, professional licence and the Driver CPC with its 4 tests; 35 hours of training every 5 years to keep it | 18 / 4 / 35 | years / tests / hours | RT-UK-LB | 2026-12-22 |
| roadt:us-grp | United States, commercial licence groups: A for combinations of 26,001 pounds or more with a trailer over 10,000 pounds; B for a single heavy vehicle; C for 16 people or more or for hazardous materials | 3 | groups | RT-US-91 | 2026-12-22 |
| roadt:us-end | United States, endorsements with tests of their own: double and triple trailers, passengers, tank vehicles, hazardous materials, school buses | 5 | endorsements | RT-US-93 | 2026-12-22 |
| roadt:us-eld | United States: a first class A or B licence, or the endorsement for passengers, school buses or hazardous materials, asks for theory and practice with a training provider listed in a federal registry | 1 | registry | RT-US-ELD | 2026-12-22 |
| roadt:us-hrs | United States, drivers of goods: 10 hours off duty before a shift; at most 11 hours of driving inside a window of 14 hours; a break of 30 minutes after 8 hours of driving; at most 60 hours in 7 days or 70 in 8 | 10 / 11 / 14 / 30 / 60 / 70 | hours, minutes | RT-US-HRS | 2026-12-22 |
| roadt:br-cat | Brazil, licence categories: B up to 3.5 tonnes and 8 seats; C goods vehicles above 3.5 tonnes; D more than 8 passengers; E combinations with a trailer of 6 tonnes or more; C asks for one year with B | 4 | categories | RT-BR-CTB | 2026-12-22 |
| roadt:br-spec | Brazil: over 21 for D and E, for passengers and for dangerous goods, with a special course; D after two years with B or one with C; E after one year with C | 21 | years | RT-BR-CTB | 2026-12-22 |
| roadt:br-paid | Brazil: paid driving is noted on the licence; categories C, D and E ask for a negative drug test | 3 | categories | RT-BR-CTB | 2026-12-22 |
| roadt:br-rest | Brazil, goods drivers: 30 minutes of rest in every 6 hours, no more than 5 and a half hours at the wheel without a stop; passenger drivers 30 minutes in every 4 hours; 11 hours of rest in 24 | 30 / 5.5 / 11 | minutes / hours / hours | RT-BR-CTB | 2026-12-22 |
| roadt:in-age | India, transport vehicle: from 20 years, after at least one year with a licence for a light motor vehicle | 20 / 1 | years | RT-IN-MVA | 2026-12-22 |
| roadt:id-simb | Indonesia, lorry and bus licences: B I from 20 years, B I for public transport from 22, B II from 21, B II for public transport from 23; the licence below must have been held for at least 12 months | 20 / 22 / 21 / 23 | years | RT-ID-SIMB | 2026-12-22 |
| roadt:id-sima | Indonesia, car licence A from 17 years; licence A for public transport from 20 | 17 / 20 | years | RT-ID-SIM | 2026-12-22 |
| roadt:sa-drv | Saudi Arabia, Road Transport Law: drivers in road transport need the licence of the transport authority, which also approves the providers of professional driver training | 1 | licence | RT-SA-LAW | 2026-12-22 |
| roadt:nl-c95 | Netherlands: drivers of lorries and buses pass the examinations for code 95, which is written on the licence, is valid for 5 years and is renewed by further training; fire crews and police are among the exempt | 5 | years | RT-NL-C95 | 2026-12-22 |
| roadt:nl-c | Netherlands, road haulage agreement, monthly pay from 1 January 2026, scale C, steps 1, 2, 3, 4, 5, 6: 2,717.80; 2,826.50; 2,939.55; 3,057.12; 3,179.39; 3,306.57 | 2717.80--3306.57 | EUR a month | RT-NL-GOED | 2026-12-22 |
| roadt:nl-ab | Netherlands, same agreement, steps 1, 3, 4, 5, 6: scale A 2,559.54; 2,676.41; 2,783.46; 2,894.81; 3,010.60; scale B 2,604.97; 2,817.50; 2,930.20; 3,047.43; 3,169.34 | 2559.54--3169.34 | EUR a month | RT-NL-GOED | 2026-12-22 |
| roadt:nl-d | Netherlands, same agreement, scale D, steps 1, 2, 3, 4, 5, 6: 2,893.55; 3,009.29; 3,129.65; 3,254.83; 3,385.00; 3,520.40 | 2893.55--3520.40 | EUR a month | RT-NL-GOED | 2026-12-22 |
| roadt:nl-e | Netherlands, same agreement, scale E, steps 1, 2, 3, 4, 5, 6, 7: 3,034.77; 3,156.17; 3,282.44; 3,413.75; 3,550.32; 3,692.32; 3,840.02 | 3034.77--3840.02 | EUR a month | RT-NL-GOED | 2026-12-22 |
| roadt:nl-chf | Netherlands, reference functions of drivers: helper on a delivery lorry B; regional palletised goods C; international containers and general cargo D; international refrigerated goods and tank containers with dangerous goods E | 4 | classes | RT-NL-CHF | 2026-12-22 |
| roadt:pt-tab | Portugal, road haulage agreement, monthly pay from January 2026 (14 payments): driver of heavy vehicles 1,014.02; operator in warehouse, sorting and forklifts 965.63; driver of light vehicles 941.60; driver's helper 937; goods checker 935; unskilled worker 930 | 930--1014.02 | EUR a month | RT-PT-ANT | 2026-12-22 |
| roadt:pt-diu | Portugal, same agreement: seniority of 24.63 euros a month for every three years in the firm, five times at most | 24.63 / 3 / 5 | EUR / years / times | RT-PT-ANT | 2026-12-22 |
| roadt:br-gua | Brazil, road haulage in Guarulhos and Arujá, floors of May 2026, a month: driver of combinations with 7 axles or more 3,732.81; articulated lorry (licence E) 3,245.96; driver with C or D 2,956.92; driver with B 2,660.40; forklift operator 2,956.92; checker 2,625.59; stower 2,490.34; helper 2,108.03; dispatch assistant 2,013.64; stockroom assistant 1,870.20 | 1870.20--3732.81 | BRL a month | RT-BR-GUA | 2026-12-22 |
| roadt:es-mlog | Spain, logistics and parcels in the Madrid region, tables of 2026, base pay a day: driver-mechanic 45.53; driver 45.27; driver of vans 44.96; specialised hand 44.96; ordinary hand 44.43; plus 271.03 a month; three extra payments of 30 days with the plus and seniority | 44.43--45.53 | EUR a day | RT-ES-MLOG | 2026-12-22 |
| roadt:es-mlos | Spain, same agreement, seniority: 43.79 euros a month after two years, twice that after four, and two more units after nine | 43.79 | EUR a month | RT-ES-MLOG | 2026-12-22 |
| roadt:es-mvan | Spain, derived from the same table (roadt:es-mlog, roadt:es-mlos), van driver, a year: 44.96 x 365 + 271.03 x 12 + 3 x (44.96 x 30 + 271.03) = 24,522; with seniority over 15 payments after two years 25,179, four years 25,836, nine years 27,150 | 24522--27150 | EUR a year | RT-ES-MLOG | 2026-12-22 |
| roadt:es-mdrv | Spain, derived the same way, driver-mechanic, a year: 45.53 x 365 + 271.03 x 12 + 3 x (45.53 x 30 + 271.03) = 24,782; after two years 25,438, four years 26,095, nine years 27,409 | 24782--27409 | EUR a year | RT-ES-MLOG | 2026-12-23 |
| roadt:es-mspe | Spain, same agreement, specialised hand: the same daily rate as the driver of vans (44.96), so the same year: 24,522; after two years 25,179, four years 25,836, nine years 27,150 | 24522--27150 | EUR a year | RT-ES-MLOG | 2026-12-23 |
| roadt:es-mhan | Spain, derived the same way, ordinary hand, a year: 44.43 x 365 + 271.03 x 12 + 3 x (44.43 x 30 + 271.03) = 24,281; after two years 24,938, four years 25,595, nine years 26,909 | 24281--26909 | EUR a year | RT-ES-MLOG | 2026-12-22 |
| roadt:es-cert | Spain, professional certificates: home delivery and collection 210 h; auxiliary warehouse work 210 h, 50 of them on forklifts; buses 370 h; heavy lorries 390 h; cars and vans in urban transport 280 h | 210 / 210 / 370 / 390 / 280 | hours | RT-ES-REP | 2026-12-22 |
| roadt:es-cerw | Spain, same list: urban and industrial waste 390 h; cleaning of open spaces 210 h; port operations of loading, stowing, unloading and transfer 530 h | 390 / 210 / 530 | hours | RT-ES-REP | 2026-12-22 |
| roadt:in-nmp | India, New Mangalore Port Authority, pay scales a month: lascar and labourer 22,300 to 51,000; winch operator 23,100 to 54,600, then 24,200 to 58,600; staff car driver grade II 27,400 to 70,500, grade I 29,600 to 81,100; fire engine driver 29,600 to 81,100 | 22300--81100 | INR a month | RT-IN-NMP | 2026-12-22 |
| roadt:id-cil1 | Indonesia, city of Cilegon, sectoral minimum wage 2026, sector 1, with goods transport by road, general and special (codes 49431, 49432) | 5606670.54 | IDR a month | RT-ID-BAN | 2026-12-22 |
| roadt:id-cil2 | Indonesia, city of Cilegon, sectoral minimum wage 2026, sector 2, with warehouses (52101), port services (52221) and cargo handling (52240) | 5566663.21 | IDR a month | RT-ID-BAN | 2026-12-22 |
| roadt:id-tan2 | Indonesia, district of Tangerang, sectoral minimum wage 2026, sector 2, with freight forwarding and dispatch services (5229) and recovery of materials (38301) | 5252909 | IDR a month | RT-ID-BAN | 2026-12-22 |
| roadt:id-sam | Indonesia, East Kalimantan, city of Samarinda, sectoral minimum wage 2026 for sea transport | 4043640 | IDR a month | RT-ID-KAL | 2026-12-22 |
