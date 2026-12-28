# Ledger --- product controller (prefix `prodcon`), Book 9, half B, no. 3, written 2026-12-23

Pay counts from the first post after the studies. Shared rows: study-9b-schools.md (`finbsch`), study-science-degrees.md (`scideg`), software developer (`dev`), bank pay (`finapay`), French bank observatory (`finafr`), US wages (`bls`).
Codes (not printed): O*NET-SOC 13-2011.00, 13-2051.00; ISCO-08 2411; SOC 2020 2422; ROME M1204; CBO 2522.
Not read or not used: Greenhouse pages of Rothesay, Schonfeld, BitGo and Soros (closed, no text), Vitol (expired), ING, Citi and CIBC (404), Societe Generale and one BNP Paribas page (410), Maersk (error page), efinancialcareers (captcha). The French vacancies on wizbii.com are some years old (they name 2015 and 2017) and serve for tasks only.

## Sources

| key | source | URL |
|---|---|---|
| MP-FR | Michael Page (PageGroup France), Étude de rémunérations 2026 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| CBS-86355 | CBS StatLine 86355, employees' hourly pay by occupation (BRC 2014), 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| ES-MP-2026 | Michael Page Spain, Estudio de Remuneración 2026 (PDF copy hosted by a graduate school) | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| PT-ADECCO | Adecco Portugal, Guia Salarial 2026 (PDF) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| BR-CATHO | Catho, Guia de Profissões, average pay by job title (one page per title) | https://www.catho.com.br/profissoes/ |
| IN-MP-2025 | Michael Page India, Salary Guide 2025 (PDF copy hosted by a university's careers service) | https://static.ie.edu/CMC/Career%20Education/Career%20Website/MARKET%20OVERVIEW/India%20Salary%20guide%202025%20(Michael%20Page).pdf |
| ID-KK | KantorKu HRIS, pay guides by job for Indonesia, 2026 (page of each job: /blog/gaji-<job>/) | https://kantorku.id/blog/ |
| FP-SA-RAJ | Al Rajhi Bank, Annual Report 2025, notes to the consolidated financial statements, salaries and employees' related benefits | https://www.alrajhibank.com.sa/ir25/financial_statements/notes_to_the_consolidated_financial_statements.html |
| BLS-FINANCIAL-ANALYSTS | U.S. Bureau of Labor Statistics, Occupational Outlook Handbook, ``financial analysts'' (pay May 2025, jobs 2025) | https://www.bls.gov/ooh/business-and-financial/financial-analysts.htm |
| MM-UK-ACC | Morgan McKinley (recruiter), 2026 UK permanent salaries, accounting finance, London | https://www.morganmckinley.com/uk/salary-guide/accounting-finance/permanent-salaries |
| BNP-LIS | BNP Paribas CIB, vacancy, profit and loss controller, Global Markets Product Control, Lisbon | https://careers.cib.bnpparibas/jobs/profit-and-loss-controller-2/ |
| CACIB | Crédit Agricole CIB, vacancy, product controller marchés, accounts of the repo desks, France (some years old, on wizbii.com) | https://www.wizbii.com/company/credit-agricole/job/product-controller-marchs-suivi-comptable-p-l-repos-h-f-1 |
| BNP-ALT | BNP Paribas CIB, work-study post in product control, Paris, 2017 (on wizbii.com) | https://www.wizbii.com/company/bnp-paribas/job/alternance-product-control-p-l-production-and-explain-almt-sp-pnl-h-f |
| BSIMP | Barclay Simpson (recruiter), vacancy, product control analyst, physical energy trading, London | https://www.barclaysimpson.com/job/jl-44674/product-control-analyst-physical-energy-trading/ |
| LINIUM | Linium Resources (recruiter), vacancy, product controller at an investment bank, New York | https://jobs.smartrecruiters.com/LiniumResources/87654183-product-controller |
| BCBS-FV | Basel Committee on Banking Supervision, Supervisory guidance for assessing banks' financial instrument fair value practices, April 2009 (PDF) | https://www.bis.org/publications/200904-guidelines-supervisory-guidance-assessing-banks-financial-instrument-fair-value-practices.pdf |
| US-ONET-LW | O*NET OnLine, national wages by occupation, wage data of 2025 (pages of 11-9013, 45-2091, 45-1011, 45-3031, 45-4022, 45-4021, 45-4011, 37-3011, 37-3013, 37-1012, 19-1032, 19-1013, 19-1011, 19-4012, 39-2021, 39-2011, 53-5021) (shared key) | https://www.onetonline.org/link/localwages/11-9013.00 |
| IN-GICRE | General Insurance Corporation of India, advertisement of December 2024 (shared key) | sources/ledger/study-9b-insurance.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| prodcon:pt-bnp | Portugal, Lisbon, a large French bank: the teams serve trading desks in Paris, London, New York and Singapore; produce and validate the official economic P&L of each day and its explanation (market move, new deals and others); investigate differences with the prediction of the front office; compare with the P&L that follows from the risk figures until the gap is understood and documented; submit the P&L to the traders for sign-off; improve processes; degree in economics, finance or accounting, up to 2 years of experience, Excel and Access | 2 | years, at most | BNP-LIS | 2026-12-23 |
| prodcon:fr-cacib | France, a team of six: compares the result shown by the front office with the result in the accounts for the repo desks; collects the data, analyses and corrects differences to stay within thresholds, writes the justifications; four years after the baccalauréat, 3 to 5 years of experience, bank accounting and derivatives | 6; 4; 3--5 | people; years; years | CACIB | 2026-12-23 |
| prodcon:fr-alt | France, Paris, work-study post of 12 to 24 months for students in the fourth or fifth year at a business or engineering school: checks each day that the change since the day before is the one expected, corrects bookings with trade support, tests bookings of structured products, helps with new transactions and systems; adjustments and reports at the end of the month; English, Excel and VBA, financial mathematics | 12--24 | months | BNP-ALT | 2026-12-23 |
| prodcon:uk-oil | London, an energy trader: daily report of positions and of the market risk; daily P&L with comments that make commercial sense; prices and valuation methods checked; reconciliation with the monthly accounts; confidence to challenge; 70,000 to 80,000 a year | 70000--80000 | GBP a year | BSIMP | 2026-12-23 |
| prodcon:us-lin | United States, New York, an investment bank: daily P&L reports, questions of the front office, journals and reconciliations at the end of the month, price verification at the end of and during the month; bachelor's in finance or accounting, at least 3 years | 3 | years | LINIUM | 2026-12-23 |
| prodcon:bcbs | Basel Committee, 2009: the final approval of valuations should not belong to the units that take the risk; the front office gives the first estimate, a separate unit verifies the price (independent price verification, IPV) and takes its prices from sources independent of the desk; verified inputs decide the profit and loss; new products are approved with everybody who measures, controls and reports; more work where a market is not active | rule | text | BCBS-FV | 2026-12-23 |
| prodcon:fr-remote | France, recruiter's guide 2026, banks: two days of remote work a week remain customary, with fixed or forbidden days | 2 | days a week | MP-FR | 2026-12-23 |
| prodcon:uk-steps | United Kingdom, London, recruiter's guide 2026, product control in banks, 0--3 / 3--5 / 5+ years in the grade: assistant vice-president 65,000--75,000 / 75,000--85,000 / 85,000--90,000; vice-president 80,000--90,000 / 90,000--100,000 / 100,000--110,000; director 120,000--128,000 / 128,000--135,000 / 135,000--140,000; head of product control 90,000--120,000 / 120,000--140,000 / 140,000 and more | 65000--140000 | GBP a year | MM-UK-ACC | 2026-12-23 |
| prodcon:fr-guide | France, Paris region, recruiter's guide 2026, financial controller in a bank (contrôleur financier), fixed gross pay a year after 0--2 / 2--5 / 5--10 / 10--15 years: 45000--55000 / 55000--65000 / 60000--80000 / 80000--90000; other regions up to 20 % less | 45000--90000 | EUR a year | MP-FR | 2026-12-23 |
| prodcon:nl-cbs | Netherlands, 0411 Accountants, employees, 2025, gross hourly pay: lower quartile / median / upper quartile | 29.3; 38.0; 47.4 | EUR an hour | CBS-86355 | 2026-12-23 |
| prodcon:nl-est-0 | Estimate, Netherlands, 0 years: lower quartile, times 2,080 hours (prodcon:nl-cbs) | 60944 | EUR a year | CBS-86355 | 2026-12-23 |
| prodcon:nl-est-2-3 | Estimate, Netherlands, 2 to 3 years: half way from the lower quartile to the median, times 2,080 hours (prodcon:nl-cbs) | 69992 | EUR a year | CBS-86355 | 2026-12-23 |
| prodcon:nl-est-5 | Estimate, Netherlands, 5 years: median, times 2,080 hours (prodcon:nl-cbs) | 79040 | EUR a year | CBS-86355 | 2026-12-23 |
| prodcon:nl-est-10 | Estimate, Netherlands, 10 years: half way from the median to the upper quartile, times 2,080 hours (prodcon:nl-cbs) | 88816 | EUR a year | CBS-86355 | 2026-12-23 |
| prodcon:es-guide | Spain, recruiter's guide 2026, banks, control areas, market risk: junior 30,000--45,000 a year, senior 45,000--70,000, bonus 10--20 %; internal audit analyst 25,000--36,000 | 30000--70000 | EUR a year | ES-MP-2026 | 2026-12-23 |
| prodcon:pt-guide | Portugal, recruiter's guide 2026, financial controller, base pay a year, lowest to highest: Lisbon 28000--55000, Porto 26000--48000 | 26000--55000 | EUR a year | PT-ADECCO | 2026-12-23 |
| prodcon:pt-est-0 | Estimate, Portugal, 0 years: lower end of the band (prodcon:pt-guide) | 26000--28000 | EUR a year | PT-ADECCO | 2026-12-23 |
| prodcon:pt-est-2-3 | Estimate, Portugal, 2 to 3 years: a quarter of the way up the band (prodcon:pt-guide) | 31500--34750 | EUR a year | PT-ADECCO | 2026-12-23 |
| prodcon:pt-est-5 | Estimate, Portugal, 5 years: middle of the band (prodcon:pt-guide) | 37000--41500 | EUR a year | PT-ADECCO | 2026-12-23 |
| prodcon:pt-est-10 | Estimate, Portugal, 10 years: upper end of the band (prodcon:pt-guide) | 48000--55000 | EUR a year | PT-ADECCO | 2026-12-23 |
| prodcon:br-catho | Brazil, job board, average pay a month by job title: analista financeiro 3496.37; analista contábil 4024.13; analista de controladoria 4649.67; controller 6164.21 | 3496.37; 4024.13; 4649.67; 6164.21 | BRL a month | BR-CATHO | 2026-12-23 |
| prodcon:br-est-0 | Estimate, Brazil, 0 years: average of the job title analista financeiro (prodcon:br-catho) | 3496.37 | BRL a month | BR-CATHO | 2026-12-23 |
| prodcon:br-est-2-3 | Estimate, Brazil, 2 to 3 years: average of the job title analista contábil (prodcon:br-catho) | 4024.13 | BRL a month | BR-CATHO | 2026-12-23 |
| prodcon:br-est-5 | Estimate, Brazil, 5 years: average of the job title analista de controladoria (prodcon:br-catho) | 4649.67 | BRL a month | BR-CATHO | 2026-12-23 |
| prodcon:br-est-10 | Estimate, Brazil, 10 years: average of the job title controller (prodcon:br-catho) | 6164.21 | BRL a month | BR-CATHO | 2026-12-23 |
| prodcon:in-guide | India, recruiter's guide 2025, product control (money market, equities, commodities and derivatives), base pay a year, assistant vice-president / vice-president / director: multinational banks and their centres 25--35 / 35--60 / 60--80 lakh (2,500,000--3,500,000 / 3,500,000--6,000,000 / 6,000,000--8,000,000); domestic and third-party firms 18--28 / 28--40 / 45--65 lakh | 1800000--8000000 | INR a year | IN-MP-2025 | 2026-12-23 |
| prodcon:in-est-0 | Estimate, India, 0 years: officer of a public bank at the start, with allowances, twelve months (finmeth:in-off-y finapay:in-po finins:in-gic) | 970800 | INR a year | IN-GICRE | 2026-12-24 |
| prodcon:in-est-2-3 | Estimate, India, 2 to 3 years: a quarter of the way from the start to the ten-year figure (prodcon:in-guide finmeth:in-off-y finapay:in-po finins:in-gic) | 1178000 | INR a year | IN-GICRE | 2026-12-24 |
| prodcon:in-est-5 | Estimate, India, 5 years: half way from the start to the ten-year figure (prodcon:in-guide finmeth:in-off-y finapay:in-po finins:in-gic) | 1385000 | INR a year | IN-GICRE | 2026-12-24 |
| prodcon:id-est-0 | Estimate, Indonesia, 0 years: band of the guide raised to the legal minimum of Jakarta (finbpay:id-kk-akt minw:id-ump) | 5729876--6500000 | IDR a month | ID-KK | 2026-12-23 |
| prodcon:sa-est-0 | Estimate, Saudi Arabia, 0 years: civil-service steps applied to the average of control staff: start (finapay:sa-ctrl) | 14100 | SAR a month | FP-SA-RAJ | 2026-12-23 |
| prodcon:sa-est-2-3 | Estimate, Saudi Arabia, 2 to 3 years: the same, two to three years (finapay:sa-ctrl) | 15560--16290 | SAR a month | FP-SA-RAJ | 2026-12-23 |
| prodcon:sa-est-5 | Estimate, Saudi Arabia, 5 years: the same, five years (finapay:sa-ctrl) | 17740 | SAR a month | FP-SA-RAJ | 2026-12-23 |
| prodcon:sa-est-10 | Estimate, Saudi Arabia, 10 years: average pay of staff in control functions of one bank (finapay:sa-ctrl) | 21400 | SAR a month | FP-SA-RAJ | 2026-12-23 |
| prodcon:us-est-0 | Estimate, United States, 0 years: lowest tenth of the national wages, placed on the years by this book (prodcon:us-onet) | 63720 | USD a year | US-ONET-LW | 2026-12-24 |
| prodcon:us-est-2-3 | Estimate, United States, 2 to 3 years: lowest quarter of the national wages, placed on the years by this book (prodcon:us-onet) | 79290 | USD a year | US-ONET-LW | 2026-12-24 |
| prodcon:us-est-5 | Estimate, United States, 5 years: median of the national wages, placed on the years by this book (prodcon:us-onet) | 102740 | USD a year | US-ONET-LW | 2026-12-24 |
| prodcon:us-est-10 | Estimate, United States, 10 years: point where the highest quarter begins of the national wages, placed on the years by this book (prodcon:us-onet) | 133340 | USD a year | US-ONET-LW | 2026-12-24 |
| prodcon:uk-mm | United Kingdom, London, recruiter guide 2026, product control analyst in banking: 0--3, 3--5 and 5+ years | 50000--55000; 55000--65000; 65000--70000 | GBP a year | MM-UK-ACC | 2026-12-23 |
| prodcon:es-est-near | Estimate, Spain (start, 2 to 3, 5, 10 years): pay of market risk control staff, the nearest control job in the guide (from prodcon:es-guide) | 30000--45000; 30000--45000; 45000--70000; 45000--70000 | EUR a year | ES-MP-2026 | 2026-12-23 |
| prodcon:id-est-near | Estimate, Indonesia (2 to 3, 5, 10 years): pay of accountants, the nearest job in the guide (from finbpay:id-kk-akt) | 7000000--12000000; 7000000--12000000; 13000000--25000000 | IDR a month | ID-KK | 2026-12-23 |
| prodcon:us-onet | United States 2025, financial and investment analysts (O*NET page 13-2051.00), yearly wages: lowest tenth; lowest quarter; median; highest quarter | 63720; 79290; 102740; 133340 | USD a year | US-ONET-LW | 2026-12-24 |
| prodcon:in-est-10 | Estimate, India, 10 years: lowest pay of the grade of assistant vice-president, placed at ten years by this book (prodcon:in-guide) | 1800000 | INR a year | IN-MP-2025 | 2026-12-24 |
