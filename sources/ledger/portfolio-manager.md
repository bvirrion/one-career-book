# Ledger --- portfolio manager (prefix `portman`), Book 9 half A, written 2026-12-23


## Sources

| key | source | URL |
|---|---|---|
| FI-NL-PGGM | FNV, collective agreement PGGM 2026 to 2027 (shared key) | https://www.fnv.nl/getmedia/8fb157b5-ac4f-4b41-bd79-37a2589e7704/814-pggm-cao-01-01-2026-tm-31-12-2027-v10112026.pdf?ext=.pdf |
| FG-ES-MP | Michael Page, Estudio de Remuneración 2026, España, banca (shared key) | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| FG-PT-AD | Adecco, Guia Salarial 2026, Portugal, pp. 7--8 (shared key) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| FM-BR-CAGED | Numerando, wages of new formal contracts (shared key) | https://numerando.com.br/salarios |
| FI-IN-NPS2 | NPS Trust, advertisement 02/2026 (shared key) | https://npstrust.org.in/sites/default/files/news_document/Detailed-advt-022026.pdf |
| FI-ID-PUR | Dealls, advertisement Investment (Research) Manager (shared key) | https://dealls.com/en/loker/investment-research-manager~pt-purwanto-asset-management |
| FI-IN-NPS4 | NPS Trust, advertisement 04/2026, contract staff | https://npstrust.org.in/sites/default/files/career-vacancies/Advertisementcontract.pdf |
| FM-US-ONW | O*NET OnLine, national wages by occupation, 2025 data (shared key) | https://www.onetonline.org/link/localwages/13-2051.00 |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| portman:nl-est | Estimate, Netherlands, from finainv:nl-pggm: lowest value of scale 14 at entry, lowest of scale 16 after two to three years, 100 % of scale 15 after five, 100 % of scale 17 after ten | 4327; 5117; 6671; 8705 | EUR a month | FI-NL-PGGM | 2026-12-23 |
| portman:es-est | Estimate, Spain, from finagui:es-pm: lowest value of the analyst at entry, highest of the analyst after two to three years, middle of the associate after five, middle of the vice-president after ten | 30000; 45000; 60000; 80000 | EUR a year | FG-ES-MP | 2026-12-23 |
| portman:pt-est | Estimate, Portugal: lowest value of the asset management analyst (finagui:pt-ama), then lowest, middle and highest value of the portfolio manager (finagui:pt-pm) | 23000; 30800; 50400; 70000 | EUR a year | FG-PT-AD | 2026-12-23 |
| portman:br-est | Estimate, Brazil, from finamkt:br-fund: lowest tenth at entry, lowest quarter after two to three years, highest quarter after ten; the median at five years is printed | 3357; 5370; 8000 | BRL a month | FM-BR-CAGED | 2026-12-23 |
| portman:in-est | Estimate, India: after five years the consultant for alternative funds of the pension trust (finainv:in-aif, 175,000 a month times 12), after ten the highest fixed pay of a lead of the research team of a public bank (finaprg:in-wmres) | 2100000; 5700000 | INR a year | FI-IN-NPS2 | 2026-12-23 |
| portman:id-est | Estimate, Indonesia, from finainv:id-pur: the lowest value after two to three years, the highest after ten | 13000000; 21000000 | IDR a month | FI-ID-PUR | 2026-12-23 |
| portman:br-med | Estimate, Brazil: the median of the national figures (finamkt:br-fund), which are not given by years of experience, placed at five years | 6683 | BRL a month | FM-BR-CAGED | 2026-12-23 |
| portman:in-est-near | Estimate, India (start, 2 to 3): pay of analysts at a pension trust, the step before this post (from finainv:in-ana) | 100000; 150000 | INR a month | FI-IN-NPS4 | 2026-12-23 |
| portman:us-pct | Estimate, United States: national wages of May 2025, financial managers of all industries, branch and portfolio managers among them (page of occupation 11-3031.00): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten; the statistics give no years of experience, this book places them (sources/notes/book9-us-placing.md) | 94310; 125490; 166570; 219980 | USD a year | FM-US-ONW | 2026-12-24 |
| portman:in-est-b | Estimate, India: analysts of the pension trust, 100,000 a month and 150,000 with at least three years (finainv:in-ana); after five years its consultant for alternative funds, 175,000 a month (finainv:in-aif); after ten the highest fixed pay of an investment specialist with six years at a public bank (finaprg:in-wmpay) | 1200000; 1800000; 2100000; 3000000 | INR a year | FI-IN-NPS4 | 2026-12-24 |
