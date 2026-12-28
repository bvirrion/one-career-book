# Ledger --- natural language processing engineer (prefix `nlpeng`), Book 7, written 2026-12-12

Ids of other ledgers (mle:, airs:, cveng:, dev:, quant:, deng:, fx:, ppp:) are cited directly in the profile; the
estimates build on the machine-learning engineer's pay table (data/pay/machine-learning-engineer.csv).

## Sources

| key | source | URL |
|---|---|---|
| ESCO-LANGENG | European Commission, ESCO classification, occupation ``language engineer'' (ESCO 2152.1.4; the page marks the concept obsolete while its status reads released) | https://esco.ec.europa.eu/en/classification/occupation?uri=http%3A%2F%2Fdata.europa.eu%2Fesco%2Foccupation%2F4874fa37-0cd1-4a68-aed8-a838851f242d |
| LCT-MASTER | Erasmus Mundus European Masters Program in Language and Communication Technologies (LCT), home page (Saarland University; copyright 2026) | https://lct-master.org/ |
| EC-AIACT-NLP | European Commission, AI Act (regulatory framework for AI) policy page (last update 27 November 2026) | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| nlpeng:eu-esco | ESCO ``language engineer'': works in computing science, in natural language processing; aims to close the gap between accurate human translation and machine translation; parses texts, compares and maps translations, and improves the linguistics of translations through programming; alternative labels include language technology engineer, machine translation engineer, computer-aided translation engineer | 2152.1.4 | ESCO code | ESCO-LANGENG | 2026-12-12 |
| nlpeng:eu-esco-skills | ESCO ``language engineer'' essential knowledge (11): algorithms, computational linguistics, engineering principles and processes, machine translation, modern languages, natural language processing, principles of artificial intelligence, project management, task algorithmisation, technical drawings; essential skills include applying statistical analysis, code review, evaluating translation technologies, following translation quality standards and scientific research | 11 | knowledge items | ESCO-LANGENG | 2026-12-12 |
| nlpeng:eu-lct | Erasmus Mundus master in Language and Communication Technologies: 2 years, taught in English, one year each at two European partner universities (coordinated from Saarland University); tuition 4,250 EUR a year for EU students and 8,500 for others; Erasmus Mundus scholarships for the intakes 2020--2023; 2024 and 2025 intakes self-funding | 2 | years | LCT-MASTER | 2026-12-12 |
| nlpeng:eu-gpai | EU AI Act: rules for general-purpose AI models applicable since 2 August 2025 (transparency, copyright; providers of models with systemic risk must assess and mitigate those risks); transparency rules (people told they are interacting with a machine; AI-generated content identifiable; AI text informing the public on matters of public interest labelled) from August 2026 | 2025-08-02 | date | EC-AIACT-NLP | 2026-12-12 |
| nlpeng:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of data scientists (uscomp:ds) | 67240 | USD a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of data scientists (uscomp:ds) | 85660 | USD a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of data scientists (uscomp:ds) | 120230 | USD a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of data scientists (uscomp:ds) | 158880 | USD a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:fr-est-0 | Estimate (E): mle:fr-g-0 (45000--50000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 45000--50000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:fr-est-2-3 | Estimate (E): mle:fr-g-2 (50000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 50000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:fr-est-5 | Estimate (E): mle:fr-g-5 (60000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 60000--75000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:fr-est-10 | Estimate (E): mle:fr-g-10 (75000--90000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 75000--90000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:nl-est-0 | Estimate (E): mle:nl-nbg (3900--4620) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3900--4620 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:nl-est-2-3 | Estimate (E): mle:nl-nbg (4620) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4620 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:nl-est-5 | Estimate (E): mle:nl-nbg (4620--6780) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 4620--6780 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:nl-est-10 | Estimate (E): mle:nl-nbg (6780--7500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 6780--7500 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:es-est-0 | Estimate (E): mle:es-g-1 (50000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 50000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:es-est-2-3 | Estimate (E): mle:es-g-1 (50000--60000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 50000--60000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:es-est-5 | Estimate (E): mle:es-g-4 (65000--90000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 65000--90000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:es-est-10 | Estimate (E): Spain, 10 years: mle:es-est-10 (85900--119000), the machine-learning engineer's pay, unchanged | 85900--119000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:pt-est-0 | Estimate (E): mle:pt-est-0 (31700) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 31700 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:pt-est-2-3 | Estimate (E): mle:pt-est-2-3 (31600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 31600 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:pt-est-5 | Estimate (E): mle:pt-est-5 (40000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 40000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:pt-est-10 | Estimate (E): mle:pt-est-10 (58500) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 58500 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:br-est-0 | Estimate (E): mle:br-est-0 (3620--5830) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3620--5830 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:br-est-2-3 | Estimate (E): mle:br-est-2-3 (5810--14600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5810--14600 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:br-est-5 | Estimate (E): mle:br-est-5 (5650--14159) taken unchanged, as the United States counts both in one occupation (uscomp:ds); under the 2--3-year figure, which is printed for both points (nlpeng:br-est-2-3) | 5810--14600 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:br-est-10 | Estimate (E): mle:br-est-10 (14600--20000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 14600--20000 | BRL a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:in-est-0 | Estimate (E): mle:in-g-2 (800000--1500000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 800000--1500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:in-est-2-3 | Estimate (E): mle:in-g-2 (800000--1500000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 800000--1500000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:in-est-5 | Estimate (E): mle:in-g-5 (1500000--2400000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 1500000--2400000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:in-est-10 | Estimate (E): mle:in-g-10 (3500000--4800000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 3500000--4800000 | INR a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:id-est-0 | Estimate (E): mle:id-est-0 (5160000--8260000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5160000--8260000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:id-est-2-3 | Estimate (E): mle:id-est-2-3 (5140000--8220000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 5140000--8220000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:id-est-5 | Estimate (E): mle:id-est-5 (10000000--18000000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 10000000--18000000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:id-est-10 | Estimate (E): mle:id-est-10 (18600000--36100000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 18600000--36100000 | IDR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:sa-est-0 | Estimate (E): mle:sa-est-0 (12400--18600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 12400--18600 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:sa-est-2-3 | Estimate (E): mle:sa-est-2-3 (12400--18600) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 12400--18600 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:sa-est-5 | Estimate (E): mle:sa-g-5 (25000--38000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 25000--38000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:sa-est-10 | Estimate (E): mle:sa-g-10 (40000--58000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 40000--58000 | SAR a month | US-ONET-WAGES | 2026-12-27 |
| nlpeng:uk-est-0 | Estimate (E): mle:uk-pay (35000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 35000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:uk-est-2-3 | Estimate (E): mle:uk-g-3 (65000--75000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 65000--75000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:uk-est-5 | Estimate (E): mle:uk-g-5 (75000--90000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 75000--90000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
| nlpeng:uk-est-10 | Estimate (E): mle:uk-g-10 (90000--110000) taken unchanged, as the United States counts both in one occupation (uscomp:ds) | 90000--110000 | GBP a year | US-ONET-WAGES | 2026-12-27 |
