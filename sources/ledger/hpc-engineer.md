# Ledger --- high-performance computing engineer (prefix `hpc`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the estimates build on the
software developer's pay table (data/pay/software-developer.csv).

## Sources

| key | source | URL |
|---|---|---|
| SAL-HPC | Salary.com, Hpc Engineer, United States (``as of December 1, 2026''; average, percentiles, averages by years of experience, degree shares, related jobs) | https://www.salary.com/research/salary/hiring/hpc-engineer-salary |
| INSERM-IT | Inserm, Département des ressources humaines, Échelonnement et traitement mensuel brut des fonctionnaires appartenant aux corps des ingénieurs et des personnels techniques de la recherche, à compter du 1er janvier 2025 (updated 14 October 2024; point value 59.0734 a year since 1 July 2023; décret 83-1260) | https://pro.inserm.fr/wp-content/uploads/2020/08/2024_01_Echelonnement-et-traitement-mensuel-brut-des-fonctionnaires-appartenant-aux-corps-des-IT_.pdf |
| REFERENS-E1E45 | Ministry of Higher Education and Research, REFERENS III job sheet E1E45 ``Expert-e en calcul scientifique'' (BAP E, ingénieur de recherche), October 2016; copy hosted by Université Savoie Mont Blanc | https://www.univ-smb.fr/wp-content/uploads/2026/02/e1e45-expert-e-en-calcul-scientifique.pdf |
| TOP500-2026-11 | TOP500, November 2026 list (68th edition), top ten systems | https://www.top500.org/lists/top500/2026/11/ |
| EUROHPC-SC | EuroHPC Joint Undertaking, Our supercomputers (page citing the November 2026 TOP500) | https://eurohpc-ju.europa.eu/supercomputers/our-supercomputers_en |
| EUMASTER4HPC | EUMaster4HPC, pan-European master's programme in HPC, home page (University of Luxembourg) | https://eumaster4hpc.uni.lu/ |
| ONET-1299.08 | O*NET OnLine, 15-1299.08 Computer Systems Engineers/Architects, details (work context) | https://www.onetonline.org/link/details/15-1299.08 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| hpc:us-g-0 | Average salary, HPC engineers, US, less than 1 year | 71348 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-g-1 | Same, 1--2 years | 84368 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-g-2 | Same, 2--4 years | 109342 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-g-5 | Same, 5--8 years | 122151 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-g-10 | Same, more than 8 years | 143086 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-g-all | Average salary, HPC engineers, US, 1 December 2026 (25th--75th percentile 97,221--116,184); related: HPC system administrator 108,551 | 107252 | USD a year | SAL-HPC | 2026-12-12 |
| hpc:us-edu | Highest degree of HPC engineers, US (salary-data firm): bachelor's 61.0 \%, master's 21.6 \%, associate's 9.2 \% | 61.0; 21.6; 9.2 | \% | SAL-HPC | 2026-12-12 |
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
| hpc:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 2930--4020 | EUR a month | SAL-HPC | 2026-12-12 |
| hpc:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 3710--5090 | EUR a month | SAL-HPC | 2026-12-12 |
| hpc:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 4320--5880 | EUR a month | SAL-HPC | 2026-12-12 |
| hpc:nl-est-10 | Estimate (E): dev:nl-g-10 (5600--6400 a month) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 4680--5350 | EUR a month | SAL-HPC | 2026-12-12 |
| hpc:es-est-0 | Estimate (E): dev:es-r-0 (20000--30000 a year) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 17500--26200 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:es-est-2-3 | Estimate (E): dev:es-g-2 (25000--40000 a year) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 25400--40700 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:es-est-5 | Estimate (E): dev:es-g-5 (40000--60000 a year) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 38000--57000 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:es-est-10 | Estimate (E): dev:es-g-10 (60000--70000 a year) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 50200--58500 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 26800--26800 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 31200--31200 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 38000--38000 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 47500--47500 | EUR a year | SAL-HPC | 2026-12-12 |
| hpc:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 3840--3840 | BRL a month | SAL-HPC | 2026-12-12 |
| hpc:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 7120--7120 | BRL a month | SAL-HPC | 2026-12-12 |
| hpc:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 9020--9020 | BRL a month | SAL-HPC | 2026-12-12 |
| hpc:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 10000--10000 | BRL a month | SAL-HPC | 2026-12-12 |
| hpc:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year, kind E) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 332000--730000 | INR a year | SAL-HPC | 2026-12-12 |
| hpc:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 509000--1120000 | INR a year | SAL-HPC | 2026-12-12 |
| hpc:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 949000--1900000 | INR a year | SAL-HPC | 2026-12-12 |
| hpc:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 2170000--2930000 | INR a year | SAL-HPC | 2026-12-12 |
| hpc:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 4370000--6990000 | IDR a month | SAL-HPC | 2026-12-12 |
| hpc:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 5090000--8140000 | IDR a month | SAL-HPC | 2026-12-12 |
| hpc:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 9490000--17100000 | IDR a month | SAL-HPC | 2026-12-12 |
| hpc:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 15000000--29300000 | IDR a month | SAL-HPC | 2026-12-12 |
| hpc:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 10500--15700 | SAR a month | SAL-HPC | 2026-12-12 |
| hpc:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 12200--18300 | SAR a month | SAL-HPC | 2026-12-12 |
| hpc:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 17100--26600 | SAR a month | SAL-HPC | 2026-12-12 |
| hpc:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month, kind E) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 20000--31100 | SAR a month | SAL-HPC | 2026-12-12 |
| hpc:uk-est-0 | Estimate (E): dev:uk-g-0 (30000--31000 a year) $\times$ (hpc:us-g-0 mid 71348 / dev:us-g-0 mid 81690 = 0.8734), rounded to three significant figures | 26200--27100 | GBP a year | SAL-HPC | 2026-12-12 |
| hpc:uk-est-2-3 | Estimate (E): dev:uk-g-3 (45000--80000 a year) $\times$ (hpc:us-g-2 mid 109342 / dev:us-g-2 mid 107490 = 1.0172), rounded to three significant figures | 45800--81400 | GBP a year | SAL-HPC | 2026-12-12 |
| hpc:uk-est-5 | Estimate (E): dev:uk-g-5 (80000--100000 a year) $\times$ (hpc:us-g-5 mid 122151 / dev:us-g-5 mid 128690 = 0.9492), rounded to three significant figures | 75900--94900 | GBP a year | SAL-HPC | 2026-12-12 |
| hpc:uk-est-10 | Estimate (E): dev:uk-g-10 (95000--140000 a year) $\times$ (hpc:us-g-10 mid 143086 / dev:us-g-10 mid 171160 = 0.8360), rounded to three significant figures | 79400--117000 | GBP a year | SAL-HPC | 2026-12-12 |
