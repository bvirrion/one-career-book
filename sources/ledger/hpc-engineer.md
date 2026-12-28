# Ledger --- high-performance computing engineer (prefix `hpc`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the estimates build on the
software developer's pay table (data/pay/software-developer.csv).

## Sources

| key | source | URL |
|---|---|---|
| INSERM-IT | Inserm, Département des ressources humaines, Échelonnement et traitement mensuel brut des fonctionnaires appartenant aux corps des ingénieurs et des personnels techniques de la recherche, à compter du 1er janvier 2025 (updated 14 October 2024; point value 59.0734 a year since 1 July 2023; décret 83-1260) | https://pro.inserm.fr/wp-content/uploads/2020/08/2024_01_Echelonnement-et-traitement-mensuel-brut-des-fonctionnaires-appartenant-aux-corps-des-IT_.pdf |
| REFERENS-E1E45 | Ministry of Higher Education and Research, REFERENS III job sheet E1E45 ``Expert-e en calcul scientifique'' (BAP E, ingénieur de recherche), October 2016; copy hosted by Université Savoie Mont Blanc | https://www.univ-smb.fr/wp-content/uploads/2026/02/e1e45-expert-e-en-calcul-scientifique.pdf |
| TOP500-2026-11 | TOP500, November 2026 list (68th edition), top ten systems | https://www.top500.org/lists/top500/2026/11/ |
| EUROHPC-SC | EuroHPC Joint Undertaking, Our supercomputers (page citing the November 2026 TOP500) | https://eurohpc-ju.europa.eu/supercomputers/our-supercomputers_en |
| EUMASTER4HPC | EUMaster4HPC, pan-European master's programme in HPC, home page (University of Luxembourg) | https://eumaster4hpc.uni.lu/ |
| ONET-1299.08 | O*NET OnLine, 15-1299.08 Computer Systems Engineers/Architects, details (work context) | https://www.onetonline.org/link/details/15-1299.08 |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| hpc:fr-ie | Ingénieurs d'études de classe normale (public research bodies), monthly gross base pay from 1 January 2025: step 1 1,944.49 (start); step 2 2,047.87 (at 1 year); step 3 2,106.95 (at 2 years 6 months); step 4 2,200.48 (at 4 years); step 8 2,648.45 (at 10 years); step 14 3,337.64 (at 23 years, last) | 1944.49; 2047.87; 2200.48; 2648.45 | EUR a month | INSERM-IT | 2026-12-12 |
| hpc:fr-ir | Ingénieurs de recherche de classe normale, monthly gross base pay from 1 January 2025: step 1 2,289.09 (start); step 2 2,417.08 (at 1 year); step 3 2,550.00 (at 2 years 6 months); step 4 2,682.91 (at 4 years); step 7 3,372.10 (at 10 years); step 10 4,110.52 (at 18 years, last) | 2289.09; 2550.00; 2682.91; 3372.10 | EUR a month | INSERM-IT | 2026-12-12 |
| hpc:fr-irhc | Ingénieurs de recherche hors classe, monthly gross base pay from 1 January 2025: step 1 3,017.66 to the special step HE-B3 5,277.22 | 3017.66--5277.22 | EUR a month | INSERM-IT | 2026-12-12 |
| hpc:fr-referens | REFERENS III E1E45 mission: use mathematical and computing methods to solve a problem of simulating a model, optimise its programming on a target machine and propose suited tools; family ``calcul scientifique'', corps ingénieur de recherche | E1E45 | job sheet | REFERENS-E1E45 | 2026-12-12 |
| hpc:fr-referens-act | E1E45 main activities (selection): lead technical projects; supervise the engineers and technicians who support users of scientific computing tools; advise researchers on methods and tools for the target machines' architecture; evaluate the quality of codes and results; manage the life cycle of computing data; train; take part in choosing, buying and running high-performance computers; watch the evolution of hardware architectures; possible travel; English B2 to C1 | 10 | activities listed | REFERENS-E1E45 | 2026-12-12 |
| hpc:fr-referens-dip | E1E45 required diploma: doctorate or engineering degree; fields wanted: mathematics, scientific computing, modelling, numerical simulation, high-performance computing | 8 | ISCED level | REFERENS-E1E45 | 2026-12-12 |
| hpc:all-top1 | TOP500 November 2026, rank 1: LineShine, National Supercomputing Centre in Shenzhen, China, 2,198.40 PFlop/s, 13,789,440 cores, 42,220 kW; the fifth exascale system | 2198.40 | PFlop/s | TOP500-2026-11 | 2026-12-12 |
| hpc:all-top-us | TOP500 November 2026, ranks 2--4 (US Department of Energy laboratories): El Capitan (LLNL) 1,809.00 PFlop/s, 11,340,000 cores, 29,685 kW; Frontier (Oak Ridge) 1,353.00, 24,607 kW; Aurora (Argonne) 1,012.00, 38,698 kW | 1809.00 | PFlop/s | TOP500-2026-11 | 2026-12-12 |
| hpc:all-top-eu | TOP500 November 2026: rank 5 JUPITER Booster (EuroHPC/FZJ, Germany) 1,000.00 PFlop/s, 15,794 kW; ranks 6 and 8 HPC7 and HPC6 of Eni S.p.A. (Italy, an energy company) 571.50 (8,735 kW) and 477.90; rank 7 Eagle (Microsoft Azure, US) 561.20 (power not given); rank 9 Fugaku (RIKEN, Japan) 442.01; rank 10 Alps (CSCS, Switzerland) 434.90 | 1000.00 | PFlop/s | TOP500-2026-11 | 2026-12-12 |
| hpc:eu-eurohpc | EuroHPC Joint Undertaking: twelve supercomputers procured so far, among them MareNostrum 5 (Barcelona Supercomputing Center, Spain), Deucalion (Guimarães, Portugal) and Alice Recoque (CEA TGCC, Bruyères-le-Châtel, France, under construction) | 12 | supercomputers | EUROHPC-SC | 2026-12-12 |
| hpc:eu-master | EUMaster4HPC, master's programme funded by the EuroHPC Joint Undertaking (about 10 million EUR), run by 11 universities, among them Sorbonne Université (France) and Universitat Politècnica de Catalunya (Spain); first cohort 50 students (September 2022), second 100 (September 2023); phase 2 aims at 400 students | 11 | universities | EUMASTER4HPC | 2026-12-12 |
| hpc:us-week | Computer systems engineers/architects (closest US group), duration of typical work week: 40 hours 59 \%, more than 40 hours 41 \% | 41 | \% more than 40 hours | ONET-1299.08 | 2026-12-12 |
| hpc:us-press | Same group, strict deadlines: once a week or more but not every day 59 \%, every day 14 \% | 59; 14 | \% | ONET-1299.08 | 2026-12-12 |
| hpc:us-sit | Same group, sitting continually or almost continually 41 \%, more than half the time 32 \% | 41; 32 | \% | ONET-1299.08 | 2026-12-12 |
| hpc:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of software developers (uscomp:sd) | 82460 | USD a year | US-ONET-WAGES | 2026-12-27 |
| hpc:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of software developers (uscomp:sd) | 105210 | USD a year | US-ONET-WAGES | 2026-12-27 |
| hpc:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of software developers (uscomp:sd) | 135980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| hpc:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of software developers (uscomp:sd) | 171980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| hpc:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3350--4600 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3650--5000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 4550--6200 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5600--6400 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 20000--30000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:es-est-2-3 | Estimate (E): dev:es-g-2 (25000--40000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 25000--40000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:es-est-5 | Estimate (E): dev:es-g-5 (40000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 40000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:es-est-10 | Estimate (E): dev:es-g-10 (60000--70000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 60000--70000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:pt-est-0 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30714 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:pt-est-5 | Estimate (E): dev:pt-r-5 (40035) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 40035 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:pt-est-10 | Estimate (E): dev:pt-r-10 (56771) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 56771 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:br-est-0 | Estimate (E): dev:br-est-0 (3501--5650) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3501--5650 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| hpc:br-est-2-3 | Estimate (E): dev:br-est-2-3 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| hpc:br-est-5 | Estimate (E): dev:br-est-5 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5650--14159 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| hpc:br-est-10 | Estimate (E): dev:br-est-10 (14159--19438) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 14159--19438 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| hpc:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 500000--1100000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 1000000--2000000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 2600000--3500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 5000000--8000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 10000000--18000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000000--35000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 12000--18000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 18000--28000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| hpc:uk-est-0 | Estimate (E): dev:uk-g-0 (30000--31000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 30000--31000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| hpc:uk-est-2-3 | Estimate (E): dev:uk-g-3 (45000--80000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 45000--80000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| hpc:uk-est-5 | Estimate (E): dev:uk-g-5 (80000--100000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 80000--100000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| hpc:uk-est-10 | Estimate (E): dev:uk-g-10 (95000--140000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 95000--140000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| hpc:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 392000--862000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| hpc:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 22800--35400 | SAR a month | US-ONET-WAGES | 2026-12-27 |
