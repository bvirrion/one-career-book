# Ledger --- computer vision engineer (prefix `cveng`), Book 7, written 2026-12-12

Ids of other ledgers (mle:, airs:, dev:, quant:, fx:, ppp:) are cited directly in the profile; the estimates build on
the machine-learning engineer's pay table (data/pay/machine-learning-engineer.csv).

## Sources

| key | source | URL |
|---|---|---|
| SAL-CVENG | Salary.com, Computer Vision Engineer, United States (``December 01, 2026''; average, percentiles, averages by years of experience, related jobs) | https://www.salary.com/research/salary/recruiting/computer-vision-engineer-salary |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Data \& IA (bands 1--3, 4--7, 8+ years in the position); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| IN-MP-2025 | Michael Page India, Salary Guide 2025, Technology, Digital and Analytics (base salary, INR lakh a year) | https://www.michaelpage.co.in/salary-guide |
| ESCO-CVENG | European Commission, ESCO classification, occupation ``computer vision engineer'' (ESCO 2511.2, ISCO 2511) | https://esco.ec.europa.eu/en/classification/occupation?uri=http%3A%2F%2Fdata.europa.eu%2Fesco%2Foccupation%2F1c5a45b9-440e-4726-b565-16a952abd341 |
| EC-AIACT | European Commission, AI Act (regulatory framework for AI) policy page (last update 27 November 2026) | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| cveng:us-g-0 | Average salary, computer vision engineers, US, less than 1 year | 79956 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:us-g-1 | Same, 1--2 years | 96919 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:us-g-2 | Same, 2--4 years | 119987 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:us-g-5 | Same, 5--8 years | 140060 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:us-g-10 | Same, more than 8 years | 164841 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:us-g-all | Average salary, computer vision engineers, US, December 2026 (25th--75th percentile 112,721--130,166); related: computer vision researcher 124,969; vision engineer 110,288; machine vision engineer 94,553 | 120684 | USD a year | SAL-CVENG | 2026-12-12 |
| cveng:es-g-1 | Computer vision specialist, Spain, 1--3 years in the position, 2026 | 30000--40000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:es-g-4 | Same, 4--7 years (no figure for 8 years or more) | 40000--70000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:es-g-other | Spain, same table, 1--3 / 4--7 / 8+ years (thousand EUR): deep learning specialist 42--65 / 65--90 / 90--130; machine learning specialist 50--60 / 65--90 / n.a.; AI researcher 45--55 / 55--70 / n.a.; AI engineer 40--60 / 60--75 / n.a. (bonus 15 \%) | 30000--130000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| cveng:in-g-ai | India, early-stage start-ups, product, internet and fintech firms, ``new age'' machine learning and artificial intelligence, base (2025): 3--6 years 35--50 lakh; 6--10 years 50--80; 10--15 years 80--150; 15+ 150--250 | 3500000--25000000 | INR a year | IN-MP-2025 | 2026-12-12 |
| cveng:es-est-0 | Estimate (E): cveng:es-g-1 (30000--40000, standing for 2--3 years) $\times$ US growth of the career from 2--4 years to entry (cveng:us-g-0 79956 / cveng:us-g-2 119987 = 0.6664), rounded to three significant figures | 20000--26700 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:es-est-10 | Estimate (E): cveng:es-g-4 (40000--70000, standing for 5 years; the guide gives no figure after 8) $\times$ US growth of the career from 5--8 years to over 8 (cveng:us-g-10 164841 / cveng:us-g-5 140060 = 1.1769), rounded to three significant figures | 47100--82400 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:eu-aiact | EU AI Act: in force 1 August 2024; prohibited practices applied from 2 February 2025, among them untargeted scraping of the internet or CCTV footage to build facial recognition databases, emotion recognition in workplaces and education, biometric categorisation to deduce protected characteristics, and real-time remote biometric identification for law enforcement in publicly accessible spaces; remote biometric identification, emotion recognition and biometric categorisation otherwise high-risk, with strict obligations from 2 December 2027 | 4 | risk levels | EC-AIACT | 2026-12-12 |
| cveng:fr-est-0 | Estimate (E): mle:fr-g-0 (45000--50000 a year) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 34700--38500 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:fr-est-2-3 | Estimate (E): mle:fr-g-2 (50000--60000 a year) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 52000--62400 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:fr-est-5 | Estimate (E): mle:fr-g-5 (60000--75000 a year) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 60400--75500 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:fr-est-10 | Estimate (E): mle:fr-g-10 (75000--90000 a year) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 75800--91000 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:nl-est-0 | Estimate (E): mle:nl-nbg (3900--4620 a month) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 3010--3560 | EUR a month | SAL-CVENG | 2026-12-12 |
| cveng:nl-est-2-3 | Estimate (E): mle:nl-nbg (4620--4620 a month) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 4810--4810 | EUR a month | SAL-CVENG | 2026-12-12 |
| cveng:nl-est-5 | Estimate (E): mle:nl-nbg (4620--6780 a month) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 4650--6830 | EUR a month | SAL-CVENG | 2026-12-12 |
| cveng:nl-est-10 | Estimate (E): mle:nl-nbg (6780--7500 a month) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 6850--7580 | EUR a month | SAL-CVENG | 2026-12-12 |
| cveng:pt-est-0 | Estimate (E): mle:pt-est-0 (31700--31700 a year, kind E) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 24400--24400 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:pt-est-2-3 | Estimate (E): mle:pt-est-2-3 (31600--31600 a year, kind E) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 32900--32900 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:pt-est-5 | Estimate (E): mle:pt-est-5 (40000--40000 a year, kind E) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 40300--40300 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:pt-est-10 | Estimate (E): mle:pt-est-10 (58500--58500 a year, kind E) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 59100--59100 | EUR a year | SAL-CVENG | 2026-12-12 |
| cveng:br-est-0 | Estimate (E): mle:br-est-0 (4540--4540 a month, kind E) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 3500--3500 | BRL a month | SAL-CVENG | 2026-12-12 |
| cveng:br-est-2-3 | Estimate (E): mle:br-est-2-3 (7200--7200 a month, kind E) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 7490--7490 | BRL a month | SAL-CVENG | 2026-12-12 |
| cveng:br-est-5 | Estimate (E): mle:br-est-5 (9500--9500 a month, kind E) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 9570--9570 | BRL a month | SAL-CVENG | 2026-12-12 |
| cveng:br-est-10 | Estimate (E): mle:br-est-10 (12400--12400 a month, kind E) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 12500--12500 | BRL a month | SAL-CVENG | 2026-12-12 |
| cveng:in-est-0 | Estimate (E): mle:in-g-2 (800000--1500000 a year) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 616000--1160000 | INR a year | SAL-CVENG | 2026-12-12 |
| cveng:in-est-2-3 | Estimate (E): mle:in-g-2 (800000--1500000 a year) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 832000--1560000 | INR a year | SAL-CVENG | 2026-12-12 |
| cveng:in-est-5 | Estimate (E): mle:in-g-5 (1500000--2400000 a year) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 1510000--2420000 | INR a year | SAL-CVENG | 2026-12-12 |
| cveng:in-est-10 | Estimate (E): mle:in-g-10 (3500000--4800000 a year) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 3540000--4850000 | INR a year | SAL-CVENG | 2026-12-12 |
| cveng:id-est-0 | Estimate (E): mle:id-est-0 (5160000--8260000 a month, kind E) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 3980000--6370000 | IDR a month | SAL-CVENG | 2026-12-12 |
| cveng:id-est-2-3 | Estimate (E): mle:id-est-2-3 (5140000--8220000 a month, kind E) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 5350000--8550000 | IDR a month | SAL-CVENG | 2026-12-12 |
| cveng:id-est-5 | Estimate (E): mle:id-est-5 (10000000--18000000 a month, kind E) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 10100000--18100000 | IDR a month | SAL-CVENG | 2026-12-12 |
| cveng:id-est-10 | Estimate (E): mle:id-est-10 (18600000--36100000 a month, kind E) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 18800000--36500000 | IDR a month | SAL-CVENG | 2026-12-12 |
| cveng:sa-est-0 | Estimate (E): mle:sa-est-0 (12400--18600 a month, kind E) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 9560--14300 | SAR a month | SAL-CVENG | 2026-12-12 |
| cveng:sa-est-2-3 | Estimate (E): mle:sa-est-2-3 (12300--18500 a month, kind E) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 12800--19200 | SAR a month | SAL-CVENG | 2026-12-12 |
| cveng:sa-est-5 | Estimate (E): mle:sa-g-5 (25000--38000 a month) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 25200--38300 | SAR a month | SAL-CVENG | 2026-12-12 |
| cveng:sa-est-10 | Estimate (E): mle:sa-g-10 (40000--58000 a month) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 40400--58600 | SAR a month | SAL-CVENG | 2026-12-12 |
| cveng:uk-est-0 | Estimate (E): mle:uk-pay (35000--35000 a year) $\times$ (cveng:us-g-0 mid 79956 / mle:us-g-0 mid 103759 = 0.7706), rounded to three significant figures | 27000--27000 | GBP a year | SAL-CVENG | 2026-12-12 |
| cveng:uk-est-2-3 | Estimate (E): mle:uk-g-3 (65000--75000 a year) $\times$ (cveng:us-g-2 mid 119987 / mle:us-g-2 mid 115366 = 1.0401), rounded to three significant figures | 67600--78000 | GBP a year | SAL-CVENG | 2026-12-12 |
| cveng:uk-est-5 | Estimate (E): mle:uk-g-5 (75000--90000 a year) $\times$ (cveng:us-g-5 mid 140060 / mle:us-g-5 mid 139059 = 1.0072), rounded to three significant figures | 75500--90600 | GBP a year | SAL-CVENG | 2026-12-12 |
| cveng:uk-est-10 | Estimate (E): mle:uk-g-10 (90000--110000 a year) $\times$ (cveng:us-g-10 mid 164841 / mle:us-g-10 mid 163060 = 1.0109), rounded to three significant figures | 91000--111000 | GBP a year | SAL-CVENG | 2026-12-12 |
| cveng:eu-esco | ESCO description: computer vision engineers research, design, develop and train AI algorithms and machine-learning primitives that understand the content of digital images from large amounts of data, applied to security, autonomous driving, robotic manufacturing, image classification and medical imaging; alternative labels: computer vision specialist, computer vision expert, computer vision applied scientist; under ISCO 2511 systems analysts | 2511 | ISCO code | ESCO-CVENG | 2026-12-12 |
| cveng:eu-esco-skills | ESCO essential skills and knowledge (selection): handle data samples; perform data cleansing; normalise data; perform dimensionality reduction; develop computer vision system; develop software prototype; use software libraries; report analysis results; conduct literature research; digital image processing; image recognition; machine learning; statistics; Python; computer simulation | 19 | essential skills listed | ESCO-CVENG | 2026-12-12 |
