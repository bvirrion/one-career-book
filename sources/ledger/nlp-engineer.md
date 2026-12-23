# Ledger --- natural language processing engineer (prefix `nlpeng`), Book 7, written 2026-12-12

Ids of other ledgers (mle:, airs:, cveng:, dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the
estimates build on the machine-learning engineer's pay table (data/pay/machine-learning-engineer.csv).

## Sources

| key | source | URL |
|---|---|---|
| SAL-NLP | Salary.com, Nlp Engineer, United States (``as of December 01, 2026''; average, percentiles, averages by years of experience, related jobs) | https://www.salary.com/research/salary/hiring/nlp-engineer-salary |
| ESCO-LANGENG | European Commission, ESCO classification, occupation ``language engineer'' (ESCO 2152.1.4; the page marks the concept obsolete while its status reads released) | https://esco.ec.europa.eu/en/classification/occupation?uri=http%3A%2F%2Fdata.europa.eu%2Fesco%2Foccupation%2F4874fa37-0cd1-4a68-aed8-a838851f242d |
| LCT-MASTER | Erasmus Mundus European Masters Program in Language and Communication Technologies (LCT), home page (Saarland University; copyright 2026) | https://lct-master.org/ |
| EC-AIACT-NLP | European Commission, AI Act (regulatory framework for AI) policy page (last update 27 November 2026) | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| nlpeng:us-g-0 | Average salary, NLP engineers, US, less than 1 year | 77707 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:us-g-1 | Same, 1--2 years | 92973 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:us-g-2 | Same, 2--4 years | 117680 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:us-g-5 | Same, 5--8 years | 143350 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:us-g-10 | Same, more than 8 years | 172481 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:us-g-all | Average salary, NLP engineers, US, 1 December 2026 (25th--75th percentile 102,284--123,778); related: NLP scientist 125,226; NLP data scientist 154,474 | 115026 | USD a year | SAL-NLP | 2026-12-12 |
| nlpeng:eu-esco | ESCO ``language engineer'': works in computing science, in natural language processing; aims to close the gap between accurate human translation and machine translation; parses texts, compares and maps translations, and improves the linguistics of translations through programming; alternative labels include language technology engineer, machine translation engineer, computer-aided translation engineer | 2152.1.4 | ESCO code | ESCO-LANGENG | 2026-12-12 |
| nlpeng:eu-esco-skills | ESCO ``language engineer'' essential knowledge (11): algorithms, computational linguistics, engineering principles and processes, machine translation, modern languages, natural language processing, principles of artificial intelligence, project management, task algorithmisation, technical drawings; essential skills include applying statistical analysis, code review, evaluating translation technologies, following translation quality standards and scientific research | 11 | knowledge items | ESCO-LANGENG | 2026-12-12 |
| nlpeng:eu-lct | Erasmus Mundus master in Language and Communication Technologies: 2 years, taught in English, one year each at two European partner universities (coordinated from Saarland University); tuition 4,250 EUR a year for EU students and 8,500 for others; Erasmus Mundus scholarships for the intakes 2020--2023; 2024 and 2025 intakes self-funding | 2 | years | LCT-MASTER | 2026-12-12 |
| nlpeng:eu-gpai | EU AI Act: rules for general-purpose AI models applicable since 2 August 2025 (transparency, copyright; providers of models with systemic risk must assess and mitigate those risks); transparency rules (people told they are interacting with a machine; AI-generated content identifiable; AI text informing the public on matters of public interest labelled) from August 2026 | 2025-08-02 | date | EC-AIACT-NLP | 2026-12-12 |
| nlpeng:fr-est-0 | Estimate (E): mle:fr-g-0 (45000--50000 a year) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 33700--37400 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:fr-est-2-3 | Estimate (E): mle:fr-g-2 (50000--60000 a year) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 51000--61200 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:fr-est-5 | Estimate (E): mle:fr-g-5 (60000--75000 a year) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 61900--77300 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:fr-est-10 | Estimate (E): mle:fr-g-10 (75000--90000 a year) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 79300--95200 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:nl-est-0 | Estimate (E): mle:nl-nbg (3900--4620 a month) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 2920--3460 | EUR a month | SAL-NLP | 2026-12-12 |
| nlpeng:nl-est-2-3 | Estimate (E): mle:nl-nbg (4620--4620 a month) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 4710--4710 | EUR a month | SAL-NLP | 2026-12-12 |
| nlpeng:nl-est-5 | Estimate (E): mle:nl-nbg (4620--6780 a month) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 4760--6990 | EUR a month | SAL-NLP | 2026-12-12 |
| nlpeng:nl-est-10 | Estimate (E): mle:nl-nbg (6780--7500 a month) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 7170--7930 | EUR a month | SAL-NLP | 2026-12-12 |
| nlpeng:es-est-0 | Estimate (E): mle:es-g-1 (50000--60000 a year) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 37400--44900 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:es-est-2-3 | Estimate (E): mle:es-g-1 (50000--60000 a year) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 51000--61200 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:es-est-5 | Estimate (E): mle:es-g-4 (65000--90000 a year) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 67000--92800 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:es-est-10 | Estimate (E): mle:es-hays10 (70000--72500 a year) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 74000--76700 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:pt-est-0 | Estimate (E): mle:pt-est-0 (31700--31700 a year, kind E) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 23700--23700 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:pt-est-2-3 | Estimate (E): mle:pt-est-2-3 (31600--31600 a year, kind E) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 32200--32200 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:pt-est-5 | Estimate (E): mle:pt-est-5 (40000--40000 a year, kind E) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 41200--41200 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:pt-est-10 | Estimate (E): mle:pt-est-10 (58500--58500 a year, kind E) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 61900--61900 | EUR a year | SAL-NLP | 2026-12-12 |
| nlpeng:br-est-0 | Estimate (E): mle:br-est-0 (4540--4540 a month, kind E) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 3400--3400 | BRL a month | SAL-NLP | 2026-12-12 |
| nlpeng:br-est-2-3 | Estimate (E): mle:br-est-2-3 (7200--7200 a month, kind E) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 7340--7340 | BRL a month | SAL-NLP | 2026-12-12 |
| nlpeng:br-est-5 | Estimate (E): mle:br-est-5 (9500--9500 a month, kind E) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 9790--9790 | BRL a month | SAL-NLP | 2026-12-12 |
| nlpeng:br-est-10 | Estimate (E): mle:br-est-10 (12400--12400 a month, kind E) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 13100--13100 | BRL a month | SAL-NLP | 2026-12-12 |
| nlpeng:in-est-0 | Estimate (E): mle:in-g-2 (800000--1500000 a year) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 599000--1120000 | INR a year | SAL-NLP | 2026-12-12 |
| nlpeng:in-est-2-3 | Estimate (E): mle:in-g-2 (800000--1500000 a year) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 816000--1530000 | INR a year | SAL-NLP | 2026-12-12 |
| nlpeng:in-est-5 | Estimate (E): mle:in-g-5 (1500000--2400000 a year) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 1550000--2470000 | INR a year | SAL-NLP | 2026-12-12 |
| nlpeng:in-est-10 | Estimate (E): mle:in-g-10 (3500000--4800000 a year) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 3700000--5080000 | INR a year | SAL-NLP | 2026-12-12 |
| nlpeng:id-est-0 | Estimate (E): mle:id-est-0 (5160000--8260000 a month, kind E) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 3860000--6190000 | IDR a month | SAL-NLP | 2026-12-12 |
| nlpeng:id-est-2-3 | Estimate (E): mle:id-est-2-3 (5140000--8220000 a month, kind E) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 5240000--8380000 | IDR a month | SAL-NLP | 2026-12-12 |
| nlpeng:id-est-5 | Estimate (E): mle:id-est-5 (10000000--18000000 a month, kind E) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 10300000--18600000 | IDR a month | SAL-NLP | 2026-12-12 |
| nlpeng:id-est-10 | Estimate (E): mle:id-est-10 (18600000--36100000 a month, kind E) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 19700000--38200000 | IDR a month | SAL-NLP | 2026-12-12 |
| nlpeng:sa-est-0 | Estimate (E): mle:sa-est-0 (12400--18600 a month, kind E) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 9290--13900 | SAR a month | SAL-NLP | 2026-12-12 |
| nlpeng:sa-est-2-3 | Estimate (E): mle:sa-est-2-3 (12300--18500 a month, kind E) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 12500--18900 | SAR a month | SAL-NLP | 2026-12-12 |
| nlpeng:sa-est-5 | Estimate (E): mle:sa-g-5 (25000--38000 a month) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 25800--39200 | SAR a month | SAL-NLP | 2026-12-12 |
| nlpeng:sa-est-10 | Estimate (E): mle:sa-g-10 (40000--58000 a month) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 42300--61400 | SAR a month | SAL-NLP | 2026-12-12 |
| nlpeng:uk-est-0 | Estimate (E): mle:uk-pay (35000--35000 a year) $\times$ (nlpeng:us-g-0 mid 77707 / mle:us-g-0 mid 103759 = 0.7489), rounded to three significant figures | 26200--26200 | GBP a year | SAL-NLP | 2026-12-12 |
| nlpeng:uk-est-2-3 | Estimate (E): mle:uk-g-3 (65000--75000 a year) $\times$ (nlpeng:us-g-2 mid 117680 / mle:us-g-2 mid 115366 = 1.0201), rounded to three significant figures | 66300--76500 | GBP a year | SAL-NLP | 2026-12-12 |
| nlpeng:uk-est-5 | Estimate (E): mle:uk-g-5 (75000--90000 a year) $\times$ (nlpeng:us-g-5 mid 143350 / mle:us-g-5 mid 139059 = 1.0309), rounded to three significant figures | 77300--92800 | GBP a year | SAL-NLP | 2026-12-12 |
| nlpeng:uk-est-10 | Estimate (E): mle:uk-g-10 (90000--110000 a year) $\times$ (nlpeng:us-g-10 mid 172481 / mle:us-g-10 mid 163060 = 1.0578), rounded to three significant figures | 95200--116000 | GBP a year | SAL-NLP | 2026-12-12 |
