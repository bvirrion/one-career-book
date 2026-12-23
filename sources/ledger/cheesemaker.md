# Ledger --- cheesemaker (prefix `chee`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/cheesemaker.tex`. Shared rows: `food-production-operative.md` (`foodop`, the dairy
agreements of Spain and Portugal), `study-industrial-pay.md` (`indpay`), `study-hospitality-pay.md` (`hosp`),
`study-minimum-wage.md` (`minw`). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit group 7513 Dairy products makers | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| US-ONET-3092 | O*NET OnLine, 51-3092.00 Food Batchmakers, a group that includes cheesemakers (BLS wages 2025) | https://www.onetonline.org/link/details/51-3092.00 |
| US-ONET-3092-LW | O*NET OnLine, local wages of 51-3092.00, United States row, 2025 | https://www.onetonline.org/link/localwages/51-3092.00 |
| US-CDR-LIC | University of Wisconsin, Center for Dairy Research, ``How to get a Wisconsin cheesemaker license'' (after chapter ATCP 69) | https://cdr.wisc.edu/assets/pipeline-pdfs/Final-Cheesemaker-License-Infographic_2.pdf |
| US-CDR-MASTER | University of Wisconsin, Center for Dairy Research, Wisconsin Master Cheesemaker Program | https://cdr.wisc.edu/master-cheesemakers |
| US-BABCOCK | University of Wisconsin, Babcock Hall Dairy Plant, cheese apprenticeships | https://babcockhalldairyplant.wisc.edu/students/apprenticeships |
| UK-SKE-393 | Skills England, apprenticeship ST0393 Advanced dairy technologist, version 1.0 (its description; version 1.1 is open) | https://skillsengland.education.gov.uk/apprenticeships/st0393-v1-0 |
| FR-RNCP-39666 | France Compétences, RNCP39666, CS Technicien spécialisé en transformation laitière (level 4) | https://www.francecompetences.fr/recherche/rncp/39666 |
| FR-RS-7946 | France Compétences, RS7946, farm and craft dairy and cheese processing | https://www.francecompetences.fr/recherche/rs/7946 |
| FR-112-57 | Avenant n° 57 of 22 January 2026 to annex I of the agreement of the dairy industry (IDCC 112), monthly minimums from 1 February 2026 | https://www.juristique.org/wp-content/uploads/2026/05/avenant-du-22-janvier-2026-salaires-industrie-laitiere.pdf |
| FR-INRS-FROM | INRS, technical day on multiple exposures, 12 October 2023: C. Brugnot et al., case of a cheese dairy | https://www.inrs.fr/dms/inrs/PDF/Actes-et-comptes-rendus/2023-10-12-JT%20Polyexpositions/12_BRUGNOT.pdf/12_BRUGNOT.pdf |
| FR-INRS-TF215 | INRS, TF 215, moulds and cheese ripeners (page of the article) | https://www.inrs.fr/media.html?refINRS=TF+215 |
| NL-STCRT-ZUIVEL | Staatscourant 2026 n° 759, 12 January 2026: cao Zuivelindustrie declared generally binding, scales of 1 August 2025 | https://zoek.officielebekendmakingen.nl/stcrt-2026-759.pdf |
| ES-INAE0109 | Lanbide (Basque employment service), sheet of the professional certificate INAE0109 Quesería (RD 646/2011) | https://web.lanbide.eus/descargas/egailancas/certificados/ficha/INAE0109_FIR.pdf |
| BR-IFCE | Instituto Federal do Ceará, campus Crateús, course plan Produtor de derivados do leite (2025) | https://portal.ifce.edu.br/documents/19108/ppc-produtor_de_derivados-de-leite-crateus-2025.pdf |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| B3-SHARED | shared scales and method rows named in the text of the row | sources/ledger/study-hospitality-pay.md |
| IN-DGT-DAIRY | India, Directorate General of Training, curriculum of the ITI trade Dairying, version 2.0 (2023) | https://www.dgt.gov.in/sites/default/files/Dairying_CTS2.0_NSQF-3.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| chee:all-isco | ISCO-08 unit group 7513 Dairy products makers; O*NET-SOC 51-3092.00, which names cheese makers | 7513; 51-3092.00 | code | ILO-ISCO, US-ONET-3092 | 2026-12-22 |
| chee:fr-steps | France, farm and craft cheese: prepare the workplace; measure the milk (pH, acidity) and check that it can make cheese; make lactic, uncooked pressed, soft and blue cheeses, yoghurts; measure temperature and acidity at each step; look after the ripening, with the right care and the right air; solve the accidents of making and ripening; plan a dairy that meets the rules | text | text | FR-RS-7946 | 2026-12-22 |
| chee:fr-tech | France, technician of a dairy workshop: prepares the line, conducts it, adjusts to the raw material, first-level maintenance, measures times, temperatures, flows, weights, records, alerts, cleans and disinfects, hands over between shifts; an error has economic, technical and health consequences | text | text | FR-RNCP-39666 | 2026-12-22 |
| chee:fr-jobs | France, jobs open to the holder: cheesemaker, dairy technician, production, machine or line operator; the dairy industry is largely automated, its lines mostly run without a break | text | text | FR-RNCP-39666 | 2026-12-22 |
| chee:fr-lvl | France, level of the CS Technicien spécialisé en transformation laitière | 4 | level | FR-RNCP-39666 | 2026-12-22 |
| chee:fr-112 | France, dairy industry, monthly minimums from 1 February 2026: workers from 1,833.26 (level 1) to 1,943.71 (level 5 step 3); technicians and supervisors from 1,943.71 (level 6) to 2,628.25 (level 8 step 3) | 1833.26--2628.25 | EUR a month | FR-112-57 | 2026-12-22 |
| chee:fr-112y | Derived, France, a year: 1,943.71 x 12; 2,628.25 x 12 | 23325; 31539 | EUR a year | FR-112-57 | 2026-12-22 |
| chee:fr-insee | France, profession 625G, other qualified production workers not on machines, food industry without meat, full time all year 2023, band of the median gross pay: ages 23--26; 27--30; 31--34; all ages | 26000--27999; 28000--29999; 30000--34999; 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chee:fr-625f | France, profession 625F, operators of food-industry machines without meat: ages 23--26; 27--30; all ages | 28000--29999; 30000--34999; 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chee:fr-est | Estimate, France: a start at about 20; 2--3 and 5 years = the band of ages 23--26, 10 years = ages 27--30 (chee:fr-insee) | 26000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| chee:fr-mould | France, ripening cellars: damp and warmth good for moulds, some of them allergens; workers who wash, rub and brush the cheeses can develop breathing symptoms, which can lead to asthma years later | text | text | FR-INRS-TF215 | 2026-12-22 |
| chee:fr-case | France, a soft-cheese dairy of 200 employees: cheeses turned, washed and brushed in ripening rooms with strictly controlled temperature and humidity; breathing symptoms at the manual brushing post, one experienced worker found unfit | 200 | people | FR-INRS-FROM | 2026-12-22 |
| chee:nl-scale | Netherlands, dairy industry, monthly pay from 1 August 2025, group V by years in the job 0 / 2 / 5 / 10 / 16: 3,012.52 / 3,105.78 / 3,251.31 / 3,508.90 / 3,845.13; group IV 2,906.55 at 0; group VIII 3,898.65 at 0, 4,662.61 at 18 | 2906.55--4662.61 | EUR a month | NL-STCRT-ZUIVEL | 2026-12-22 |
| chee:nl-place | Netherlands, the same, reference jobs: cheese warehouse operator and butter maker IV, all-round operator of the cheese dairy V, team leader of the cheese factory VIII; one step each year on 1 January; a beginner may be placed one group lower for up to two years | IV; V; VIII | group | NL-STCRT-ZUIVEL | 2026-12-22 |
| chee:nl-year | Derived, Netherlands, a year (chee:nl-scale x 12): group V at 0 36,150, at 10 42,107; group VIII 46,784 to 55,951 | 36150--55951 | EUR a year | NL-STCRT-ZUIVEL | 2026-12-22 |
| chee:es-cert | Spain, professional certificate INAE0109 in cheesemaking, level 2: hours in all; reception and treatment of the milk 150; making of the cheeses 160, of which ripening and packing 70; the rest in a firm | 390; 150; 160; 80 | hours | ES-INAE0109 | 2026-12-22 |
| chee:br-ifce | Brazil, Instituto Federal do Ceará, course for producers of milk products: length; entry with completed lower secondary school; places kept for women in difficulty | 160; 30 | hours; places | BR-IFCE | 2026-12-22 |
| chee:uk-app | United Kingdom, advanced dairy technologist apprenticeship: typical length; typical entry GCSE English and maths at grade C or above and an A level, an equivalent or experience in dairy; milk, cheese, ice cream, powders; also roles in the craft sector | 36 | months | UK-SKE-393 | 2026-12-22 |
| chee:us-lic | United States, Wisconsin, licence to make cheese, ways to the written examination: 18 months as a cheesemaker's assistant and a short course or a degree; 12 months; 6 months with a four-year degree in food science; or 240 hours of training under a licensed cheesemaker within five years and approved courses in five subjects | 18; 12; 6; 240 | months; hours | US-CDR-LIC | 2026-12-22 |
| chee:us-master | United States, Wisconsin Master Cheesemaker: licence held for at least 10 years, the cheese made for at least 5; then the programme | 10; 5; 32 | years; months | US-CDR-MASTER | 2026-12-22 |
| chee:us-babcock | United States, University of Wisconsin dairy plant: one apprentice at a time, for about two months, for the 240 hours of the licence, from the reception of the milk to the evaluation of the cheese | 2; 240 | months; hours | US-BABCOCK | 2026-12-22 |
| chee:us-pay | Annual wages 2025, food batchmakers: 10th, 25th percentile, median, 75th, 90th; employees | 31990; 36350; 42290; 49670; 58940; 176800 | USD a year; people | US-ONET-3092-LW, US-ONET-3092 | 2026-12-22 |
| chee:us-est | Estimate, United States (hosp:us-years): 31,990; 31,990 + 0.5056 x 10,300 = 37,200; 42,290; 42,290 x 1.0745 = 45,440 | 31990; 37200; 42290; 45440 | USD a year | US-ONET-3092-LW | 2026-12-22 |
| chee:us-work | Food batchmakers: protective equipment every day 87; time pressure every day 67; repetitive motions continually 35; contaminants every day 40; hazardous equipment every day 43; more than 40 hours a week 39, 40 hours 47; regular schedule 89 | 87; 67; 35; 40; 43; 39; 47; 89 | % | US-ONET-3092 | 2026-12-22 |
| chee:us-exact | Food batchmakers: being exact extremely important 47, very important 32 | 47; 32 | % | US-ONET-3092 | 2026-12-22 |
| chee:uk-est | Estimate, United Kingdom (foodop:uk-ashe, hosp:uk-trade): 5 years 28,442 x 0.9783 = 27,820; 10 years 28,442 x 1.0393 = 29,560; 2--3 years halfway from 24,784.50: 26,300 | 26300; 27820; 29560 | GBP a year | B3-SHARED | 2026-12-22 |
| chee:nl-week | Netherlands, dairy industry: average working week of a full-time post | 36 | hours | NL-STCRT-ZUIVEL | 2026-12-22 |
| chee:fr-case2 | France, the same dairy, other risks to take into account: musculoskeletal disorders, falls, a cold and damp environment; repeated movements of brushing and turning; the highest exposures (Penicillium) at manual brushing | text | text | FR-INRS-FROM | 2026-12-22 |
| chee:fr-room | France, the same soft-cheese dairy: ripening rooms at 10 to 14 degrees with more than 95 % humidity; carbon dioxide given off by the cheeses above the limit of 5,000 ppm on average for some workers, up to 12,000 ppm at moments; general ventilation against the gas, capture at the source against the moulds | 10--14; 95; 5000; 12000 | degrees; %; ppm | FR-INRS-FROM | 2026-12-22 |
| chee:fr-team | France, technician of a dairy workshop: works under the head of production, in a team; hands over instructions at each change of shift; in contact with the quality department, forklift drivers and maintenance; takes machines apart to clean them; keeps the account of milk, additives and packaging; can work in several workshops and technologies | text | text | FR-RNCP-39666 | 2026-12-22 |
| chee:nl-shift | Netherlands, dairy industry: a post in five shifts round the clock has 33.6 hours a week on average, at most six shifts in a row, about 28.7 % more pay; a public holiday worked 150 % more; 144 + 56 hours of holiday a year from 18 to 60 | 33.6; 6; 28.7; 150; 200 | hours; shifts; %; %; hours | NL-STCRT-ZUIVEL | 2026-12-22 |
| chee:in-iti | India, Industrial Training Institutes, trade Dairying: one year, 1,200 hours and 150 hours on the job; entry after class 10, from the age of 14; 24 trainees; tests of milk, pasteurisation, butter, ghee and other products; the occupations named include the cheese maker | 1; 1200; 150; 24 | year; hours; hours; trainees | IN-DGT-DAIRY | 2026-12-22 |
| chee:in-job | India, the cheese maker in the national list of occupations: heats the milk, adds measured rennet, cuts the curd, stretches a sample with the fingers and cooks longer until the texture is right, drains, moulds and presses, salts in brine or with dry salt, pierces or smears cheeses to develop moulds, turns the blocks on the shelves | text | text | IN-DGT-DAIRY | 2026-12-22 |
| chee:us-mprog | United States, Wisconsin Master Cheesemaker: one intake a year (applications by 15 May); an advanced course and another course before applying; an interview; the certificate holds for given cheeses only | 15 May | date | US-CDR-MASTER | 2026-12-22 |
| chee:us-more | United States, food batchmakers: noise every day 64, never 34; some freedom to decide 31, limited 21 | 64; 34; 31; 21 | % | US-ONET-3092 | 2026-12-22 |
