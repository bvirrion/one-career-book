# Ledger --- computer vision engineer (prefix `cveng`), Book 7, written 2026-12-12

Ids of other ledgers (mle:, airs:, dev:, quant:, fx:, ppp:) are cited directly in the profile; the estimates build on
the machine-learning engineer's pay table (data/pay/machine-learning-engineer.csv).

## Sources

| key | source | URL |
|---|---|---|
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Data \& IA (bands 1--3, 4--7, 8+ years in the position); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| IN-MP-2025 | Michael Page India, Salary Guide 2025, Technology, Digital and Analytics (base salary, INR lakh a year) | https://www.michaelpage.co.in/salary-guide |
| ESCO-CVENG | European Commission, ESCO classification, occupation ``computer vision engineer'' (ESCO 2511.2, ISCO 2511) | https://esco.ec.europa.eu/en/classification/occupation?uri=http%3A%2F%2Fdata.europa.eu%2Fesco%2Foccupation%2F1c5a45b9-440e-4726-b565-16a952abd341 |
| EC-AIACT | European Commission, AI Act (regulatory framework for AI) policy page (last update 27 November 2026) | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| cveng:es-g-1 | Computer vision specialist, Spain, 1--3 years in the position, 2026 | 30000--40000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:es-g-4 | Same, 4--7 years (no figure for 8 years or more) | 40000--70000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:es-g-other | Spain, same table, 1--3 / 4--7 / 8+ years (thousand EUR): deep learning specialist 42--65 / 65--90 / 90--130; machine learning specialist 50--60 / 65--90 / n.a.; AI researcher 45--55 / 55--70 / n.a.; AI engineer 40--60 / 60--75 / n.a. (bonus 15 \%) | 30000--130000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:in-g-ai | India, early-stage start-ups, product, internet and fintech firms, ``new age'' machine learning and artificial intelligence, base (2025): 3--6 years 35--50 lakh; 6--10 years 50--80; 10--15 years 80--150; 15+ 150--250 | 3500000--25000000 | INR a year | IN-MP-2025 | 2026-12-12 |
| cveng:eu-aiact | EU AI Act: in force 1 August 2024; prohibited practices applied from 2 February 2025, among them untargeted scraping of the internet or CCTV footage to build facial recognition databases, emotion recognition in workplaces and education, biometric categorisation to deduce protected characteristics, and real-time remote biometric identification for law enforcement in publicly accessible spaces; remote biometric identification, emotion recognition and biometric categorisation otherwise high-risk, with strict obligations from 2 December 2027 | 4 | risk levels | EC-AIACT | 2026-12-12 |
| cveng:eu-esco | ESCO description: computer vision engineers research, design, develop and train AI algorithms and machine-learning primitives that understand the content of digital images from large amounts of data, applied to security, autonomous driving, robotic manufacturing, image classification and medical imaging; alternative labels: computer vision specialist, computer vision expert, computer vision applied scientist; under ISCO 2511 systems analysts | 2511 | ISCO code | ESCO-CVENG | 2026-12-12 |
| cveng:eu-esco-skills | ESCO essential skills and knowledge (selection): handle data samples; perform data cleansing; normalise data; perform dimensionality reduction; develop computer vision system; develop software prototype; use software libraries; report analysis results; conduct literature research; digital image processing; image recognition; machine learning; statistics; Python; computer simulation | 19 | essential skills listed | ESCO-CVENG | 2026-12-12 |
| cveng:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of data scientists (uscomp:ds) | 67240 | USD a year | US-ONET-WAGES | 2026-12-27 |
| cveng:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of data scientists (uscomp:ds) | 85660 | USD a year | US-ONET-WAGES | 2026-12-27 |
| cveng:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of data scientists (uscomp:ds) | 120230 | USD a year | US-ONET-WAGES | 2026-12-27 |
| cveng:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of data scientists (uscomp:ds) | 158880 | USD a year | US-ONET-WAGES | 2026-12-27 |
| cveng:es-est-0 | Estimate (E): cveng:es-g-1 (30000--40000) $\times$ the step from the lowest quarter to the lowest tenth of the national wages in the United States (uscomp:ds 67240 / 85660 = 0.7850), rounded to three significant figures | 23500--31400 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:es-est-10 | Estimate (E): cveng:es-g-4 (40000--70000) $\times$ the step from the median to the highest quarter of the national wages in the United States (uscomp:ds 158880 / 120230 = 1.3215), rounded to three significant figures | 52900--92500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:fr-est-0 | Estimate (E): mle:fr-g-0 (45000--50000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 45000--50000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:fr-est-2-3 | Estimate (E): mle:fr-g-2 (50000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 50000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:fr-est-5 | Estimate (E): mle:fr-g-5 (60000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 60000--75000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:fr-est-10 | Estimate (E): mle:fr-g-10 (75000--90000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 75000--90000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:nl-est-0 | Estimate (E): mle:nl-nbg (3900--4620) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3900--4620 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:nl-est-2-3 | Estimate (E): mle:nl-nbg (4620) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4620 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:nl-est-5 | Estimate (E): mle:nl-nbg (4620--6780) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4620--6780 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:nl-est-10 | Estimate (E): mle:nl-nbg (6780--7500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 6780--7500 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:pt-est-0 | Estimate (E): mle:pt-est-0 (31700) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 31700 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:pt-est-2-3 | Estimate (E): mle:pt-est-2-3 (31600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 31600 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:pt-est-5 | Estimate (E): mle:pt-est-5 (40000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 40000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:pt-est-10 | Estimate (E): mle:pt-est-10 (58500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 58500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:in-est-0 | Estimate (E): mle:in-g-2 (800000--1500000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 800000--1500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:in-est-2-3 | Estimate (E): mle:in-g-2 (800000--1500000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 800000--1500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:in-est-5 | Estimate (E): mle:in-g-5 (1500000--2400000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 1500000--2400000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:in-est-10 | Estimate (E): mle:in-g-10 (3500000--4800000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3500000--4800000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| cveng:id-est-0 | Estimate (E): mle:id-est-0 (5160000--8260000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5160000--8260000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:id-est-2-3 | Estimate (E): mle:id-est-2-3 (5140000--8220000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5140000--8220000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:id-est-5 | Estimate (E): mle:id-est-5 (10000000--18000000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 10000000--18000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:id-est-10 | Estimate (E): mle:id-est-10 (18600000--36100000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 18600000--36100000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:sa-est-0 | Estimate (E): mle:sa-est-0 (12400--18600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 12400--18600 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:sa-est-2-3 | Estimate (E): mle:sa-est-2-3 (12400--18600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 12400--18600 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:sa-est-5 | Estimate (E): mle:sa-g-5 (25000--38000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 25000--38000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:sa-est-10 | Estimate (E): mle:sa-g-10 (40000--58000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 40000--58000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| cveng:uk-est-0 | Estimate (E): mle:uk-pay (35000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 35000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| cveng:uk-est-2-3 | Estimate (E): mle:uk-g-3 (65000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 65000--75000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| cveng:uk-est-5 | Estimate (E): mle:uk-g-5 (75000--90000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 75000--90000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| cveng:uk-est-10 | Estimate (E): mle:uk-g-10 (90000--110000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 90000--110000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| cveng:br-est-0 | Estimate (E): mle:br-est-0 (3620--5830) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3620--5830 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| cveng:br-est-2-3 | Estimate (E): mle:br-est-2-3 (5810--14600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5810--14600 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| cveng:br-est-5 | Estimate (E): mle:br-est-5 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:ds); under the 2--3-year figure, which is printed for both points (cveng:br-est-2-3) | 5810--14600 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| cveng:br-est-10 | Estimate (E): mle:br-est-10 (14600--20000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 14600--20000 | BRL a month | US-ONET-WAGES | 2026-12-27 |
