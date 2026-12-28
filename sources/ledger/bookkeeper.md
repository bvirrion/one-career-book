# Ledger --- bookkeeper (prefix `bookke`), Book 9, half B, no. 8, written 2026-12-23

Pay counts from the first post as a bookkeeper; employees only, the self-employed set their own fees. Shared rows: study-9b-accounting.md (`finacc`), study-9b-schools.md (`finbsch`), study-science-degrees.md (`scideg`), software developer (`dev`), central pay matrix (`humbpay`), dearness allowance (`lawbpay`), US wages (`bls`).
Codes (not printed): O*NET-SOC 43-3031.00; ISCO-08 3313; SOC 2020 4122; ROME M1203; CBO 3511-05.
Not read or not used: charityjob.co.uk (403), roberthalf.com (barred by its terms), aat.org.uk/membership/bookkeeping (404), cfc.org.br (403), jooble.org (barred).

## Sources

| key | source | URL |
|---|---|---|
| MP-FR | Michael Page (PageGroup France), Étude de rémunérations 2026 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| CBS-86355 | CBS StatLine 86355, employees' hourly pay by occupation (BRC 2014), 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-MP-2026 | Michael Page Spain, Estudio de Remuneración 2026 (PDF copy hosted by a graduate school) | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| PT-ADECCO | Adecco Portugal, Guia Salarial 2026 (PDF) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| BR-CATHO | Catho, Guia de Profissões, average pay by job title (one page per title) | https://www.catho.com.br/profissoes/ |
| IN-7CPC-NII | Central Civil Services (Revised Pay) Rules, 2016, and the pay matrix, compilation of the National Institute of Immunology | https://www.nii.res.in/sites/default/files/2023-10/7TH_CPC_INFORMATION_%26_GOVERNMENT_ORDERS.pdf |
| ID-ANIDAY | Aniday, Indonesia salary benchmarks 2026 | https://aniday.com/en/blog/indonesia-salary-benchmarks-3366 |
| SA-ZENHR | ZenHR, Salary Guide KSA 2024--2025 | https://www.zenhr.com/en/salary-guide-ksa |
| MM-UK-ACC | Morgan McKinley (recruiter), 2026 UK permanent salaries, accounting finance, London | https://www.morganmckinley.com/uk/salary-guide/accounting-finance/permanent-salaries |
| UK-IAB | International Association of Bookkeepers, home page with questions on membership and anti-money-laundering supervision | https://www.iab.org.uk/ |
| BR-CRCCE | Conselho Regional de Contabilidade do Ceará, perguntas frequentes, registro (PDF) | https://www.crc-ce.org.br/crcnovo/files/Perguntas_Frequentes_registro.pdf |
| ID-BOGOR | Vacancy, staff accounting, PT Amanah Media Pro, Bogor (on kitalulus.com, closed) | https://kitalulus.com/lowongan/detail/staff-accounting-kza1 |
| US-ONET-LW | O*NET OnLine, national wages by occupation, wage data of 2025 (pages of 11-9013, 45-2091, 45-1011, 45-3031, 45-4022, 45-4021, 45-4011, 37-3011, 37-3013, 37-1012, 19-1032, 19-1013, 19-1011, 19-4012, 39-2021, 39-2011, 53-5021) (shared key) | https://www.onetonline.org/link/localwages/11-9013.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| bookke:uk-iab | United Kingdom: whoever offers bookkeeping, payroll or tax services to the public as a business must be supervised against money laundering before starting, by the tax office or an approved professional body; three grades of professional membership | rule | text | UK-IAB | 2026-12-23 |
| bookke:br-crc | Brazil: accounting technicians could ask for registration with the regional council until 1 June 2015; since then only holders of a bachelor in accounting are registered; technicians registered by then keep their right to practise | 2015 | year | BR-CRCCE | 2026-12-23 |
| bookke:fr-chef | France, recruiter's guide 2026, Paris region, chief accountant (chef comptable), fixed pay with 0--2 years in the post: 45,000 to 55,000 | 45000--55000 | EUR a year | MP-FR | 2026-12-23 |
| bookke:id-bogor | Indonesia, Bogor, media company: financial statements, invoices and notes, transactions in the general ledger, files, closing of the month and of the year; vocational school (SMK) in accounting at least; one year of experience, but beginners may apply; knowledge of taxes; Excel | list | text | ID-BOGOR | 2026-12-23 |
| bookke:fr-guide | France, Paris region, recruiter's guide 2026, sole accountant of a firm (comptable unique), fixed gross pay a year after 0--2 / 2--5 / 5--10 / 10--15 years: 32000--35000 / 35000--40000 / 40000--50000 / 50000--60000; other regions up to 20 % less | 32000--60000 | EUR a year | MP-FR | 2026-12-23 |
| bookke:nl-cbs | Netherlands, 0421 Boekhouders, employees, 2025, gross hourly pay: lower quartile / median / upper quartile | 22.6; 28.6; 36.4 | EUR an hour | CBS-86355 | 2026-12-23 |
| bookke:nl-est-0 | Estimate, Netherlands, 0 years: lower quartile, times 2,080 hours (bookke:nl-cbs) | 47008 | EUR a year | CBS-86355 | 2026-12-23 |
| bookke:nl-est-2-3 | Estimate, Netherlands, 2 to 3 years: half way from the lower quartile to the median, times 2,080 hours (bookke:nl-cbs) | 53248 | EUR a year | CBS-86355 | 2026-12-23 |
| bookke:nl-est-5 | Estimate, Netherlands, 5 years: median, times 2,080 hours (bookke:nl-cbs) | 59488 | EUR a year | CBS-86355 | 2026-12-23 |
| bookke:nl-est-10 | Estimate, Netherlands, 10 years: half way from the median to the upper quartile, times 2,080 hours (bookke:nl-cbs) | 67600 | EUR a year | CBS-86355 | 2026-12-23 |
| bookke:es-guide | Spain, recruiter's guide 2026, accountant (contable), gross pay a year with up to 5 / 6--10 / 11 and more years in the post: small and medium firms 25000--35000 / 35000--42000 / 42000--48000; large firms 35000--42000 / 42000--45000 / 45000--55000 | 25000--55000 | EUR a year | ES-MP-2026 | 2026-12-23 |
| bookke:pt-guide | Portugal, recruiter's guide 2026, accountant, base pay a year, lowest to highest: Lisbon 25200--40000, Porto 21000--35000 | 21000--40000 | EUR a year | PT-ADECCO | 2026-12-23 |
| bookke:pt-est-0 | Estimate, Portugal, 0 years: lower end of the band (bookke:pt-guide) | 21000--25200 | EUR a year | PT-ADECCO | 2026-12-23 |
| bookke:pt-est-2-3 | Estimate, Portugal, 2 to 3 years: a quarter of the way up the band (bookke:pt-guide) | 24500--28900 | EUR a year | PT-ADECCO | 2026-12-23 |
| bookke:pt-est-5 | Estimate, Portugal, 5 years: middle of the band (bookke:pt-guide) | 28000--32600 | EUR a year | PT-ADECCO | 2026-12-23 |
| bookke:pt-est-10 | Estimate, Portugal, 10 years: upper end of the band (bookke:pt-guide) | 35000--40000 | EUR a year | PT-ADECCO | 2026-12-23 |
| bookke:br-catho | Brazil, job board, average pay a month by job title: técnico contábil 2231.52; assistente contábil 2712.02; contador 3356.02; analista contábil 4024.13 | 2231.52; 2712.02; 3356.02; 4024.13 | BRL a month | BR-CATHO | 2026-12-23 |
| bookke:br-est-0 | Estimate, Brazil, 0 years: average of the job title técnico contábil (bookke:br-catho) | 2231.52 | BRL a month | BR-CATHO | 2026-12-23 |
| bookke:br-est-2-3 | Estimate, Brazil, 2 to 3 years: average of the job title assistente contábil (bookke:br-catho) | 2712.02 | BRL a month | BR-CATHO | 2026-12-23 |
| bookke:br-est-5 | Estimate, Brazil, 5 years: average of the job title contador (bookke:br-catho) | 3356.02 | BRL a month | BR-CATHO | 2026-12-23 |
| bookke:br-est-10 | Estimate, Brazil, 10 years: average of the job title analista contábil (bookke:br-catho) | 4024.13 | BRL a month | BR-CATHO | 2026-12-23 |
| bookke:in-est-0 | Estimate, India, 0 years: first cell of level 5 with the dearness allowance of 63 % (humbpay:in-l5 lawbpay:in-da) | 47596 | INR a month | IN-7CPC-NII | 2026-12-23 |
| bookke:in-est-2-3 | Estimate, India, 2 to 3 years: third and fourth cell (humbpay:in-l5 lawbpay:in-da) | 50530--51997 | INR a month | IN-7CPC-NII | 2026-12-23 |
| bookke:in-est-5 | Estimate, India, 5 years: sixth cell (humbpay:in-l5 lawbpay:in-da) | 55257 | INR a month | IN-7CPC-NII | 2026-12-23 |
| bookke:in-est-10 | Estimate, India, 10 years: eleventh cell (humbpay:in-l5 lawbpay:in-da) | 63895 | INR a month | IN-7CPC-NII | 2026-12-23 |
| bookke:id-guide | Indonesia, salary guide 2026, pay a month: accountant with 2 to 5 years 6 to 10 million; professional services, middle level, 9 to 16 million | 6000000--16000000 | IDR a month | ID-ANIDAY | 2026-12-23 |
| bookke:id-est-0 | Estimate, Indonesia, 0 years: legal minimum of Jakarta, assumed for a beginner (bookke:id-guide minw:id-ump) | 5729876 | IDR a month | ID-ANIDAY | 2026-12-23 |
| bookke:id-est-10 | Estimate, Indonesia, 10 years: upper half of the middle band of professional services (bookke:id-guide minw:id-ump) | 12500000--16000000 | IDR a month | ID-ANIDAY | 2026-12-23 |
| bookke:sa-guide | Saudi Arabia, salary guide 2024--2025, accountant, middle level (3 to 7 years), gross pay a month: lowest 7,000, median 10,000, highest 16,000 | 7000; 10000; 16000 | SAR a month | SA-ZENHR | 2026-12-23 |
| bookke:sa-est-0 | Estimate, Saudi Arabia, 0 years: legal minimum for accounting posts with a bachelor's degree (finacc:sa-hrsd bookke:sa-guide) | 6000 | SAR a month | SA-ZENHR | 2026-12-23 |
| bookke:sa-est-2-3 | Estimate, Saudi Arabia, 2 to 3 years: lowest pay of an accountant with 3 to 7 years (finacc:sa-hrsd bookke:sa-guide) | 7000 | SAR a month | SA-ZENHR | 2026-12-23 |
| bookke:sa-est-5 | Estimate, Saudi Arabia, 5 years: half way from that lowest pay to the median (finacc:sa-hrsd bookke:sa-guide) | 8500 | SAR a month | SA-ZENHR | 2026-12-23 |
| bookke:sa-est-10 | Estimate, Saudi Arabia, 10 years: median of an accountant with 3 to 7 years (finacc:sa-hrsd bookke:sa-guide) | 10000 | SAR a month | SA-ZENHR | 2026-12-23 |
| bookke:uk-mm | United Kingdom, London, recruiter guide 2026, bookkeeper in smaller firms: 0--3, 3--5 and 5+ years | 28000--32000; 32000--35000; 35000--40000 | GBP a year | MM-UK-ACC | 2026-12-23 |
| bookke:id-est-near | Estimate, Indonesia (2 to 3, 5): pay of accountants, the nearest job in the guide (from bookke:id-guide, minw:id-ump) | 6000000--10000000; 6000000--10000000 | IDR a month | ID-ANIDAY | 2026-12-23 |
| bookke:us-onet | United States 2025, bookkeeping, accounting and auditing clerks (O*NET page 43-3031.00), yearly wages: lowest tenth; lowest quarter; median; highest quarter | 36000; 43520; 50670; 61470 | USD a year | US-ONET-LW | 2026-12-24 |
| bookke:us-est-0 | Estimate, United States, 0 years: lowest tenth of the national wages, placed on the years by this book (bookke:us-onet) | 36000 | USD a year | US-ONET-LW | 2026-12-24 |
| bookke:us-est-2-3 | Estimate, United States, 2 to 3 years: lowest quarter of the national wages, placed on the years by this book (bookke:us-onet) | 43520 | USD a year | US-ONET-LW | 2026-12-24 |
| bookke:us-est-5 | Estimate, United States, 5 years: median of the national wages, placed on the years by this book (bookke:us-onet) | 50670 | USD a year | US-ONET-LW | 2026-12-24 |
| bookke:us-est-10 | Estimate, United States, 10 years: point where the highest quarter begins of the national wages, placed on the years by this book (bookke:us-onet) | 61470 | USD a year | US-ONET-LW | 2026-12-24 |
