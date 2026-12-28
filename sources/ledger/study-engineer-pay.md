# Ledger --- pay of engineers in Portugal, India, Indonesia and Saudi Arabia (prefix `engpay`), written 2026-12-27

Shared rows, first for Book 6. They replace the figures of a self-report site whose robots.txt closes it to Claude (wageindicator.org).
Official sources only; every host is open to robots (`tools/robots_ok.py`, 2026-12-27).

## Sources

| key | source | URL |
|---|---|---|
| EP-PT-ANI | Governo Regional da Madeira, CCT ANIMEE, setor elétrico e eletrónico, pay table from 1 April 2026 (correction) | https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/CCT-SETOR%20EL%C3%89TRICO-RETIFICA%C3%87%C3%83O.pdf |
| EP-PT-ANIC | Governo Regional da Madeira, CCT ANIMEE, setor elétrico e eletrónico, 2024 text with the careers and their definitions | https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/CCT%20-%20material%20eletrico%20e%20eletr%C3%B3nico-%202024.pdf |
| EP-PT-APCOR | Boletim do Trabalho e Emprego 30 of 15 August 2025, collective agreement of the cork industry (APCOR and SINDEQ), consolidated text, pay from 1 June 2025 | https://bte.dgcp.mtsss.gov.pt/completos/2025/bte30_2025.pdf |
| EP-IN-PG | Power Grid Corporation of India, advertisement CC/04/2025, engineer trainees 2026 through GATE 2026 | https://www.powergrid.in/sites/default/files/job_opportunities_document/ET2026throughGATe2026.pdf |
| EP-ID-PU33 | Indonesia, Ministry of Public Works, decree 33/KPTS/M/2025 of 14 January 2025, least remuneration of construction experts in consulting services | https://binakonstruksi.pu.go.id/storage/kepmen-pu-33-2025.pdf |
| EP-SA-ENG | Saudi Ministry of Human Resources and Social Development, Engineering Jobs Regulation (Arabic) with its pay scale, in force since 31 December 2024 | https://www.hrsd.gov.sa/sites/default/files/2025-01/%D9%84%D8%A7%D8%A6%D8%AD%D8%A9%20%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81%20%D8%A7%D9%84%D9%87%D9%86%D8%AF%D8%B3%D9%8A%D8%A9-%20%D8%AC%D9%85%D8%A7%D8%AF%20%D8%AB%D8%A7%D9%86%D9%8A%201446%D9%87%D9%80.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| engpay:pt-ani | Portugal, electrical and electronic goods agreement from April 2026, least pay of engineers by grade: IA 1,373; IB 1,455; II 1,560; III 1,764; IV 2,261; V 2,795; VI 3,320 | 1373--3320 | EUR a month | EP-PT-ANI | 2026-12-27 |
| engpay:pt-ani-y | Portugal, same agreement: grades IA and IB are training grades, at most one year in IA and two years in IB | 1; 2 | years | EP-PT-ANIC | 2026-12-27 |
| engpay:pt-cork | Portugal, cork industry agreement from June 2025, least pay of engineers by grade: 1A 1,395.22; 1B 1,557.03; 2 1,739.33; 3 1,890.58; 4 2,138.33; 5 2,441.31; 6 2,780.02 | 1395.22--2780.02 | EUR a month | EP-PT-APCOR | 2026-12-27 |
| engpay:pt-cork-y | Portugal, same agreement: holders of a licenciatura may not be hired in grade 1A; at most one year in 1A, one year in 1B and two years in grade 2 | 1; 1; 2 | years | EP-PT-APCOR | 2026-12-27 |
| engpay:pt | Portugal, least pay of engineers in the two agreements (engpay:pt-ani, engpay:pt-cork), lower and higher figure by years: 0 years IA and 1B, 1,373--1,557; 2--3 years IB and 2, 1,455--1,739; 5 years II and 3, 1,560--1,891; 10 years III and IV, 1,764--2,261; the grades at 5 and 10 years are assumed, since neither agreement gives years beyond them | 1373--2261 | EUR a month | EP-PT-ANI; EP-PT-APCOR | 2026-12-27 |
| engpay:pt-m | Portugal, managers of engineers, least pay of grades V and VI in the electrical agreement and 5 and 6 in the cork agreement: 2,441--2,795 at the start and after two to three years, 2,780--3,320 after five and ten years as a manager, the years assumed | 2441--3320 | EUR a month | EP-PT-ANI; EP-PT-APCOR | 2026-12-27 |
| engpay:in-pg | India, Power Grid (state company), engineer trainees 2026, fields electrical, electronics, civil, computer science: scale 40,000--140,000 with 3 % a year in the training year; then engineer, grade E2, scale 50,000--160,000 with 3 % a year; allowances on top | 40000; 50000 | INR a month | EP-IN-PG | 2026-12-27 |
| engpay:in-pg-ctc | India, same notice: yearly cost to the company, with all benefits, about 1,100,000 in training and 2,250,000 after it | 1100000; 2250000 | INR a year | EP-IN-PG | 2026-12-27 |
| engpay:in | India, derived: basic pay (engpay:in-pg) x (1 + 59.1 % dearness allowance, indpay:in-ida) x 12, housing allowance and other benefits not counted: training year 40,000 = 763,680; after one or two rises of 3 % on 50,000 = 983,240 to 1,012,740; after four = 1,074,410; after nine = 1,245,540; no promotion | 763680--1245540 | INR a year | EP-IN-PG | 2026-12-27 |
| engpay:in-m | India, derived, managers of engineers: grade E4 of a state company, basic pay 70,000, for managers with twelve years of experience (bizapay:in-rcf) x (1 + 59.1 % dearness allowance, indpay:in-ida) x 12 = 1,336,440, then 3 % a year: 1,417,830 to 1,460,360 after two and three years, 1,549,300 after five, 1,796,060 after ten; no promotion | 1336440--1796060 | INR a year | EP-IN-PG | 2026-12-27 |
| engpay:id-pu | Indonesia, construction consulting, Jakarta: least remuneration a consultancy charges for an expert with a bachelor's degree, by years of experience: 1 year 21,800,000; 2 years 23,600,000; 3 years 25,400,000; 5 years 29,000,000; 10 years 38,100,000; 12 years 41,700,000; 13 years 43,500,000; 15 years 47,100,000; 20 years 56,200,000 | 21800000--56200000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| engpay:id-share | Indonesia, same decree: the firm pays a permanent expert a basic wage of at least 30 % of that amount, a non-permanent one at least 55 % | 30; 55 | % | EP-ID-PU33 | 2026-12-27 |
| engpay:id | Indonesia, derived: 30 % of engpay:id-pu, the least basic wage of a permanent construction expert in Jakarta: 6,540,000 in the first year; 7,080,000 to 7,620,000 after two and three years; 8,700,000 after five; 11,430,000 after ten | 6540000--11430000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| engpay:id-m | Indonesia, derived, managers of engineers: the same 30 %, counted from ten years of experience: 11,430,000 at the start; 12,510,000 to 13,050,000 after two and three years as a manager; 14,130,000 after five; 16,860,000 after ten | 11430000--16860000 | IDR a month | EP-ID-PU33 | 2026-12-27 |
| engpay:sa-eng | Saudi Arabia, state scale of engineering jobs, category engineer, basic pay a month after 0; 2; 3; 5; 10 years, one step a year: level 1 steps 1, 3, 4; level 2 step 2; level 3 step 3 (the same scale as artapay:sa-eng-1) | 8650; 9450; 9850; 10750; 13150 | SAR a month | EP-SA-ENG | 2026-12-27 |
| engpay:sa-eng-rule | Saudi Arabia, same regulation: for Saudis with a bachelor's degree in any field of engineering in state jobs; a newcomer starts at step 1 of level 1; four steps a level; the next level after at least a year at the top step with a very good appraisal; the category associate engineer asks for six years of experience and the council's rank; four categories in all (associate, professional and consultant above it) | 4; 6; 4 | steps; years; categories | EP-SA-ENG | 2026-12-27 |
