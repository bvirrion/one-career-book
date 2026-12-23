# Ledger --- Watchmaker (prefix `wtchm`), Book 2, written 2026-12-22

Pay: jewellery and watch agreement BJOH (France); gold and silver trade agreement, taken as the nearest (Netherlands); Madrid metal agreement, which names watches (Spain); traders' agreement of Porto, watch repairers (Portugal); jewellery and watch convention of Minas Gerais (Brazil);
one employer's notice (India); Jakarta minimum wage; Saudi class B (assumed); BLS percentiles 49-9064 (United States); ASHE 5224 (United Kingdom).
Shared rows used: `indpay`, `elec`, `minw`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634D | INSEE, PCS 2003, unit 634d, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634d |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-9064, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-9064.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| WT-SA-WAGE | HRSD, regulation of the government wage earners' item (basic pay scale, classes A to D), file of November 2025 | https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf |
| WT-FR-CIDJ | CIDJ, Horloger / Horlogère | https://www.cidj.com/s-orienter/metiers/horloger-horlogere |
| WT-FR-BJOH | BJOH branch, agreement of 9 June 2026 on minimum pay | https://cfdt-fgmm.fr/wp-content/uploads/BJO-Accord-Salaire-090626.pdf |
| WT-FR-CAP | Éducation nationale, reference document of the CAP Horlogerie | https://referentiels-professionnels.eduscol.education.fr/b232/b232c3.pdf |
| WT-FR-AFPA | Afpa, Horloger | https://www.afpa.fr/formation-qualifiante/horloger |
| WT-FR-RNCP | France compétences, RNCP 39179, Titre professionnel Horloger | https://www.francecompetences.fr/recherche/rncp/39179/ |
| WT-NL-SBB | SBB, Arbeidsmarktverkenning ten behoeve van de Uurwerktechniek, 2022 | https://www.s-bb.nl/media/o3vf2vcx/arbeidsmarktrapport-uurwerktechniek-2022.pdf |
| WT-NL-ZAD | Zadkine, Vakschool Schoonhoven, Uurwerktechnisch restauratiespecialist, mbo level 4 | https://www.zadkine.nl/opleidingen/vakschool-schoonhoven/uurwerktechnisch-restauratiespecialist-bol |
| WT-NL-GZ | FNV, Cao Goud- en zilvernijverheid, 1 February 2026 to 31 January 2028 | https://www.fnv.nl/getmedia/2f6f7339-1617-4d99-a040-d54b771d0c52/527-metaal-en-techniek-goud-en-zilvernijverheid-cao-01-02-2026-tm-31-01-2028-v20112026.pdf?ext=.pdf |
| WT-ES-CERT | Real Decreto 985/2013, certificates of the crafts family, Annex II (ARTB0112) | https://www.boe.es/boe/dias/2014/02/14/pdfs/BOE-A-2014-1583.pdf |
| WT-ES-MAD | Metal agreement of the Madrid region 2024--2026, text (CCOO) | https://industriamadrid.ccoo.es/b34c5d01f7fa698f10d310fa1d4b04fa000060.pdf |
| WT-PT-CPL | Casa Pia de Lisboa, notice of 2025/2026, teachers of technical subjects | https://casapia.pt/wp-content/uploads/2025/07/AvisoAbertura_Con_FDC_2025_2026.pdf |
| WT-PT-BTE27 | Boletim do Trabalho e Emprego 27/2026, agreement between the Porto traders' association and others and CESP | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte27_2026.pdf |
| WT-BR-MG | Sindijoias MG and SINTRAJÓIAS MG, Convenção Coletiva de Trabalho 2026/2027 | https://sindijoiasajomig.com.br/wp-content/uploads/2026/03/CCT-2026-2027-devidamente-assinada.pdf |
| WT-IN-NSDC | NSDC JobX (National Skill Development Corporation), job 76394, technician, May 2026 | https://nsdcjobx.com/homejob_view?id=76394 |
| WT-IN-CTS | Directorate General of Training, list of the trades of the Craftsmen Training Scheme | https://www.dgt.gov.in/en/cts-details |
| WT-US-ONET | O*NET OnLine, Watch and Clock Repairers 49-9064.00 | https://www.onetonline.org/link/details/49-9064.00 |
| ONET-W-WT | O*NET OnLine, local wages 49-9064, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-9064.00 |
| WT-US-NSC | North Seattle College, Watch Technology Institute | https://www.northseattle.edu/programs/watch-technology-institute |
| WT-US-CB | Career Bridge, Washington State, Watch Technology certificate | https://careerbridge.wa.gov/learn/program/1585 |
| WT-UK-SE | Skills England, apprenticeship standard ST0395 Watchmaker | https://skillsengland.education.gov.uk/apprenticeships/st0395-v1-2 |
| WT-UK-NCS | National Careers Service, Watch or clock repairer | https://nationalcareers.service.gov.uk/job-profiles/watch-or-clock-repairer |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| wtchm:fr-pcs | France, INSEE's list of trades for unit 634D (skilled mechanics who maintain and repair equipment outside industry) names: Horloger réparateur; Micromécanicien | 634D | unit | INSEE-PCS634D | 2026-12-23 |
| wtchm:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634D skilled mechanics who maintain and repair equipment outside industry, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wtchm:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (wtchm:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wtchm:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (wtchm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wtchm:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (wtchm:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wtchm:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (wtchm:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wtchm:us-oes | United States, wages of Watch and Clock Repairers (SOC 49-9064), May 2025: P10 34,240, P25 47,650, median 67,230, P75 91,490, P90 109,990 | 67230 | USD a year | ONET-W | 2026-12-22 |
| wtchm:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (wtchm:us-oes) | 34240 | USD a year | ONET-W | 2026-12-22 |
| wtchm:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (wtchm:us-oes) | 47650 | USD a year | ONET-W | 2026-12-22 |
| wtchm:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (wtchm:us-oes) | 57440 | USD a year | ONET-W | 2026-12-22 |
| wtchm:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (wtchm:us-oes) | 67230 | USD a year | ONET-W | 2026-12-22 |
| wtchm:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5224 precision instrument makers and repairers, full-time employee jobs (9.0 thousand): gross annual pay, P20 28,432, P25 30,756, median 38,226 | 38226 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wtchm:uk-est-0 | Estimate, United Kingdom, 0 years: the 20th percentile of the full-time pay of the occupation (wtchm:uk-ashe) | 28430 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wtchm:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (wtchm:uk-ashe) | 30760 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wtchm:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (wtchm:uk-ashe) | 34490 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wtchm:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (wtchm:uk-ashe) | 38230 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wtchm:br-est-5 | Estimate, Brazil, 5 years: the floor of the convention (wtchm:br-mg) raised by one grade of 3 % for every five years, as in a federal company (indpay:br-imb-step): 1,783 x 1.03 | 1836.49 | BRL a month | WT-BR-MG | 2026-12-22 |
| wtchm:br-est-10 | Estimate, Brazil, 10 years: the floor of the convention (wtchm:br-mg) raised by one grade of 3 % for every five years, as in a federal company (indpay:br-imb-step): 1,783 x 1.0609 | 1891.58 | BRL a month | WT-BR-MG | 2026-12-22 |
| wtchm:in-est-10 | Estimate, India, 10 years: the top of the range of the notice (wtchm:in-titan) raised by 3 % a year for five years (indpay:in-bhel): 22,000 x 1.03^5 | 25504 | INR a month | WT-IN-NSDC | 2026-12-22 |
| wtchm:fr-bjoh | France, jewellery and watch branch, minimum pay for 151.67 hours a month from 1 July 2026: level 2, 2,030 / 2,071 / 2,111 / 2,174; level 3, 2,205 / 2,269 / 2,402 / 2,575; level 4, 2,632 to 3,060 | 2030--2575 | EUR a month | WT-FR-BJOH | 2026-12-22 |
| wtchm:fr-place | France, BJOH agreement: the watchmaker placed at level 2 on entry, level 3 from five years, assumed by this book | 2--3 | levels | WT-FR-BJOH | 2026-12-22 |
| wtchm:fr-job | France, watchmaker: finds and explains faults, cleans, replaces or solders parts, changes circuits, tests water resistance; strong magnifiers, very fine tweezers; mostly alone, seated at the bench, in a room as free of dust as possible, artificial light; regular hours with busy seasons; travels for public clocks and clocks in houses; own business, jeweller, or quick-repair shop in a shopping centre | 1 | statement | WT-FR-CIDJ | 2026-12-22 |
| wtchm:fr-next | France, same page: with experience watch technician, head of a workshop or of after-sales service; old and collectors' models; own shop | 4 | moves | WT-FR-CIDJ | 2026-12-22 |
| wtchm:fr-cap | France, CAP Horlogerie: skilled worker for watches and common clocks, not complicated watches; brand workshops, technical service stations, watch and jewellery shops; repairs, casing, machining of parts, receives customers and explains the bill; works on the tasks alone under a technical head | 1 | certificate | WT-FR-CAP | 2026-12-22 |
| wtchm:fr-afpa | France, professional title Horloger at Afpa: about seven months, 945 hours, and four weeks in a firm; 14 weeks on simple mechanical and quartz watches, 7 on complicated ones; 13,283 euros, can be funded; entry with the level of the last school years, a watch or mechanics certificate, or experience | 945 / 13283 | hours / EUR | WT-FR-AFPA | 2026-12-22 |
| wtchm:fr-rncp | France, the title: watches of low price, mostly quartz, and of high price; estimate, diagnosis, repair; shop workshop with customers, after-sales centre of a brand, where the watchmaker may do only a part of the watch, or assembly of new watches in a manufacture; brands authorise watchmakers for their own models | 3 | places | WT-FR-RNCP | 2026-12-22 |
| wtchm:nl-sbb | Netherlands, survey of 2022: 314 firms, 328 ten years earlier; 2.28 people a firm, the owner included; 580 full-time posts in all, 427 in 2012; 62 % of the owners are 55 or older; 49 % of the employees are women; 48 % work part time | 314 / 580 / 62 / 49 / 48 | firms / posts / % | WT-NL-SBB | 2026-12-22 |
| wtchm:nl-parts | Netherlands, same survey: brands refuse to deliver parts to independent repairers; a small problem for 36 % and a great one for 29 % of the firms, and 50 % expect a great one; 46 % are ready to train for a certificate of a brand | 36 / 29 / 50 / 46 | % of firms | WT-NL-SBB | 2026-12-22 |
| wtchm:nl-jobs | Netherlands, same survey: 64 % call the chance of work after the course good or very good; vacancies often take one to three months, or up to six, to fill; 54 % never hire people straight from school; the usual first post is that of a beginning repairer | 64 / 54 | % of firms | WT-NL-SBB | 2026-12-22 |
| wtchm:nl-advice | Netherlands, same survey, experts: the job is much repairing, with targets and quality goals; for large clocks employed posts are rare and most start their own firm soon; parts are ever harder to find, and some have to be made | 3 | statements | WT-NL-SBB | 2026-12-22 |
| wtchm:nl-zad | Netherlands, watch technology and restoration at Zadkine in Schoonhoven, mbo level 4: four years at school with placements in the third and fourth years; after two years a choice: luxury watches, restoration, or design; turning, milling, filing; quotations and customers; certificates of brands; visits to a brand in Geneva or a museum in Neuchâtel; entry with vmbo or a pass to the fourth year of havo or vwo; the only school for the trade in the country in 2022 | 4 | years | WT-NL-ZAD | 2026-12-22 |
| wtchm:nl-gz | Netherlands, gold and silver trade agreement, table of 1 March 2026, a month: D 2,914 at year 0, 2,973 at 2, 2,996 at 3; E 3,263 at 5; F 3,651 at 7 | 2914--3651 | EUR a month | WT-NL-GZ | 2026-12-22 |
| wtchm:nl-place | Netherlands: the watchmaker placed in the gold and silver trade agreement, group D, then E from five and F at ten years, assumed by this book; the text does not name watch repair | D--F | groups | WT-NL-GZ | 2026-12-22 |
| wtchm:es-cert | Spain, certificate Reposición, montaje y mantenimiento de elementos de relojería fina, level 2: 550 hours; quartz, electronic and hybrid watches; works in shops and workshops under a head or on one's own account | 550 | hours | WT-ES-CERT | 2026-12-22 |
| wtchm:es-scope | Spain, Madrid metal agreement: covers jewellery and watches | 1 | scope | WT-ES-MAD | 2026-12-22 |
| wtchm:es-place | Spain, Madrid metal agreement: group 6 on entry, 5 from two years, 4 at ten, assumed by this book | 6--4 | groups | IP-ES-MET | 2026-12-22 |
| wtchm:pt-cpl | Portugal, Casa Pia de Lisboa: vocational course for watch technicians in the school year 2025/2026 | 1 | course | WT-PT-CPL | 2026-12-22 |
| wtchm:pt-porto | Portugal, traders' agreement of Porto, 2026, watch repairers: specialised (level III) 1,090; first class 1,060; second class 1,010; third class 990; before that 960 | 960--1090 | EUR a month | WT-PT-BTE27 | 2026-12-22 |
| wtchm:pt-porto2 | Portugal, same agreement: adjusts, repairs and regulates the parts of a watch, makes some of them, such as balance staffs, cleans and oils; a watchmaker may ask at any time for an examination to rise a class, and then stays in it for at least twelve months | 12 | months | WT-PT-BTE27 | 2026-12-22 |
| wtchm:br-mg | Brazil, Minas Gerais, convention of the makers of jewellery and watches and their workers, from March 2026: floor 1,783 reais a month, not for beginners with less than a year in the firm | 1783 | BRL a month | WT-BR-MG | 2026-12-22 |
| wtchm:in-titan | India, notice of the watch company Titan for a technician near Delhi (Sonipat), 2026: 18,000 to 22,000 rupees a month, cost to the employer; zero to six years of experience; industrial training certificate in any trade; day work; mechanical and quartz watches, batteries, straps, crowns, glass, water resistance test, records | 18000--22000 | INR a month | WT-IN-NSDC | 2026-12-22 |
| wtchm:in-cts | India: no trade for watches in the present list of the national scheme for industrial training institutes | 0 | trades | WT-IN-CTS | 2026-12-22 |
| wtchm:sa-place | Saudi Arabia: class B of the public wage scale taken for the watchmaker, assumed by this book; no pay or course for the trade was found in the searches made | B | class | WT-SA-WAGE | 2026-12-22 |
| wtchm:us-ctx | United States, watch and clock repairers: hands in use all the time 100 %; heated or cooled rooms 100 %; exactness extremely important 86 %; seated almost all the time 69 %; time pressure every day 22 %; regular schedule 87 %; more than 40 hours a week 47 %, 40 hours 40 %; not automated at all 95 %; dust or fumes every week 60 % | 100 / 86 / 69 / 22 / 87 / 47 / 95 | % of answers | WT-US-ONET | 2026-12-22 |
| wtchm:us-tasks | United States, same group: take watches apart and look for worn, bent or rusty parts under a loupe; clean them in ultrasonic machines; adjust the timing with a rate recorder; demagnetise; batteries; records; order supplies; make parts on a small lathe | 8 | tasks | WT-US-ONET | 2026-12-22 |
| wtchm:us-emp | United States, same group: 1,400 employees in 2025; little or no change to 2035; 100 openings a year | 1400 / 100 | employees / openings | WT-US-ONET | 2026-12-22 |
| wtchm:us-nsc | United States, North Seattle College: two years full time, 3,000 hours, with the support of Rolex; certificate or associate degree; one new class every autumn, more applications than places, a personal statement; micromechanics, lathe, escapements, hairsprings, precision timing; the college sees a shortage of watchmakers; service centres are mostly in large cities | 3000 | hours | WT-US-NSC | 2026-12-22 |
| wtchm:us-cb | United States, same programme: tuition 20,925 dollars, books and supplies 6,500; no school diploma named as a condition; programmes of this type: 93 % employed, median 57,000 dollars a year | 20925 / 6500 / 57000 | USD | WT-US-CB | 2026-12-22 |
| wtchm:uk-se | England, apprenticeship Watchmaker, level 3, 24 months before the assessment: quartz and mechanical watches, worn parts, casing, test of water resistance; with a jeweller, a service company or a brand; later chronographs, restoration, making watches | 24 | months | WT-UK-SE | 2026-12-22 |
| wtchm:uk-ncs | United Kingdom, watch or clock repairer: 21,000 pounds for a starter, 30,000 with experience; 42 to 44 hours a week; courses of training bodies, a foundation degree in clocks, 5 GCSEs useful for the apprenticeship; on the day of reading no apprenticeship was offered in England | 21000--30000 | GBP a year | WT-UK-NCS | 2026-12-22 |
| wtchm:uk-ncs2 | United Kingdom, same page, next steps: manage a workshop or a shop, own business, luxury brands, museums, valuer for an auction house | 5 | moves | WT-UK-NCS | 2026-12-22 |
