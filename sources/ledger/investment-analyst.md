# Ledger --- investment analyst (prefix `inveana`), Book 9 half A, written 2026-12-23


## Sources

| key | source | URL |
|---|---|---|
| FI-NL-PGGM | FNV, collective agreement PGGM 2026 to 2027 (shared key) | https://www.fnv.nl/getmedia/8fb157b5-ac4f-4b41-bd79-37a2589e7704/814-pggm-cao-01-01-2026-tm-31-12-2027-v10112026.pdf?ext=.pdf |
| FG-ES-MP | Michael Page, Estudio de Remuneración 2026, España, banca (shared key) | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| FG-PT-AD | Adecco, Guia Salarial 2026, Portugal, pp. 7--8 (shared key) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| BR-FININST | Numerando, wages of new formal contracts (shared key) | https://numerando.com.br/salarios |
| FI-IN-NPS4 | NPS Trust, advertisement 04/2026 (shared key) | https://npstrust.org.in/sites/default/files/career-vacancies/Advertisementcontract.pdf |
| FG-IN-SBIW | State Bank of India, wealth management posts on contract, 2026 (shared key) | https://sbi.bank.in/documents/77530/57941334/03092026_1_Advt+_Wealth+MGMT_04.09.2026.pdf/d2fd7bab-0791-b62b-61d3-8f46c2cb3ec6?t=1788439145915 |
| FI-ID-NAC | Dealls, advertisement Investment Analyst (shared key) | https://dealls.com/en/loker/investment-analyst~nusantara-artha-capital-nac |
| FI-US-IO1 | State of California, exam bulletin Investment Officer I (shared key) | https://calcareers.ca.gov/CalHrPublic/Exams/ExamBulletin.aspx?ExamControlId=1766 |
| FI-US-IO3 | State of California, exam bulletin Investment Officer III (shared key) | https://calcareers.ca.gov/CalHrPublic/Exams/ExamBulletin.aspx?ExamControlId=1768 |
| FI-US-CINF | State of California, job posting JC-534361 (shared key) | https://calcareers.ca.gov/CalHrPublic/Jobs/JobPostingPrint.aspx?jcid=534361 |
| FI-UK-PRO | Prospects, Investment analyst (shared key) | https://www.prospects.ac.uk/job-profiles/investment-analyst |
| EA-US-ONET | O*NET OnLine, Financial and Investment Analysts, 13-2051.00 (shared key) | https://www.onetonline.org/link/details/13-2051.00 |
| FM-US-ONW | O*NET OnLine, national wages by occupation, 2025 data (shared key) | https://www.onetonline.org/link/localwages/13-2051.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (approved data, study-uk-ashe) (shared key) | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14 |
| FM-ES-INE | INE, Encuesta de Estructura Salarial 2022, by occupation (shared key) | data/derived/PAY_DATA.md |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| inveana:nl-est | Estimate, Netherlands, from finainv:nl-pggm: lowest value of scale 14 at entry; lowest value, middle and 100 % value of scale 15 after two to three, five and ten years | 4327; 4670; 5670.5; 6671 | EUR a month | FI-NL-PGGM | 2026-12-23 |
| inveana:es-est | Estimate, Spain, from finagui:es-pm: lowest, middle and highest value of the analyst, then the middle of the associate after ten years | 30000; 37500; 45000; 60000 | EUR a year | FG-ES-MP | 2026-12-23 |
| inveana:pt-est | Estimate, Portugal, from finagui:pt-ia (28,000 to 55,000): lowest value, a quarter of the way, middle, highest | 28000; 34750; 41500; 55000 | EUR a year | FG-PT-AD | 2026-12-23 |
| inveana:br-est | Estimate, Brazil, from finabr:fininst: lowest tenth, lowest quarter and highest quarter; the median at five years is printed | 2500; 3150; 6000 | BRL a month | BR-FININST | 2026-12-23 |
| inveana:in-est | Estimate, India: highest fixed pay of the investment specialist, for whom six years are asked (finaprg:in-wmpay, in-wmis), after ten years | 3000000 | INR a year | FG-IN-SBIW | 2026-12-23 |
| inveana:in-age | India, trust of the national pension system: analyst between 23 and 35 years, senior analyst between 25 and 40 | 23--35; 25--40 | years | FI-IN-NPS4 | 2026-12-23 |
| inveana:id-est | Estimate, Indonesia: middle and highest value of finainv:id-nac at entry and after two to three years; highest value of finainv:id-pur after ten | 7750000; 10000000; 21000000 | IDR a month | FI-ID-NAC | 2026-12-23 |
| inveana:us-est | Estimate, United States: the maximum of investment officer III (finainv:us-io3, 12,738 a month times 12) after ten years | 152856 | USD a year | FI-US-IO3 | 2026-12-23 |
| inveana:us-visa | California, pension fund of public employees: the post is not eligible for visa sponsorship | text | text | FI-US-CINF | 2026-12-23 |
| inveana:us-again | California, the exam for investment officer I can be taken again after six months | 6 | months | FI-US-IO1 | 2026-12-23 |
| inveana:uk-abroad | United Kingdom, investment analyst: London firms often recruit internationally; hybrid work can be possible | text | text | FI-UK-PRO | 2026-12-23 |
| inveana:us-where | United States, financial and investment analysts by industry: finance and insurance 43 %, professional, scientific and technical services 14 %, management of companies 11 % | 43; 14; 11 | % | EA-US-ONET | 2026-12-23 |
| inveana:br-med | Estimate, Brazil: the median of the national figures (finabr:fininst), which are not given by years of experience, placed at five years | 4000 | BRL a month | BR-FININST | 2026-12-23 |
| inveana:us-pct | Estimate, United States: national wages of May 2025, financial and investment analysts (page of occupation 13-2051.00): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten; the statistics give no years of experience, this book places them (sources/notes/book9-us-placing.md) | 63720; 79290; 102740; 133340 | USD a year | FM-US-ONW | 2026-12-24 |
| inveana:uk-pct | Estimate, United Kingdom: finance and investment analysts and advisers (SOC 2422), full-time, 2025 (finapay:uk-2422): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten | 28198.1; 36888.9; 50578.1; 71112.2 | GBP a year | ONS-ASHE-T14 | 2026-12-24 |
| inveana:es-pct | Estimate, Spain: specialists in administration, finance and marketing (finamkt:es-26), 2022, all hours: lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten | 20180.7; 27624.21; 40187.32; 55152.3 | EUR a year | FM-ES-INE | 2026-12-24 |
| inveana:in-est-b | Estimate, India: analysts of the pension trust, 100,000 a month and 150,000 with at least three years (finainv:in-ana); after five years its consultant for alternative funds, 175,000 a month (finainv:in-aif); after ten the point midway between that and the highest fixed pay of an investment specialist with six years at a public bank (3,000,000, finaprg:in-wmpay) | 1200000; 1800000; 2100000; 2550000 | INR a year | FI-IN-NPS4 | 2026-12-24 |
