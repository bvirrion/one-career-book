# Ledger --- institutional salesperson (prefix `instsal`), Book 9 half A, written 2026-12-23


## Sources

| key | source | URL |
|---|---|---|
| FP-NL-CAO | CAO Banken, 1 January 2025 to 31 December 2026 (FNV text of 16 April 2025) (shared key) | https://www.fnv.nl/getmedia/560414b5-516d-4124-aed3-b4c96341e6cb/866-banken-cao-01-01-2025-tm-31-12-2026-v16042025.pdf?ext=.pdf |
| FP-PT-2025 | Governo Regional da Madeira, text of the Acordo coletivo entre várias instituições de crédito e o Mais Sindicato e outros, alteração salarial (30 January 2026) (shared key) | https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/comercio%20bancario%20III.pdf |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (approved data, study-uk-ashe) (shared key) | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14 |
| FM-FR-APEC4 | Apec and Observatoire des métiers de la banque, Référentiel des métiers cadres du secteur de la banque (2012), sheet 4 (shared key) | https://www.observatoire-metiers-banque.fr/wp-content/uploads/2022/11/Referentieldesmetierscadresdanslabanque_apec.pdf |
| FM-US-ONW | O*NET OnLine, national wages by occupation, 2025 data (shared key) | https://www.onetonline.org/link/localwages/13-2051.00 |
| FM-US-S7 | FINRA, Series 7, General Securities Representative Exam (shared key) | https://www.finra.org/registration-exams-ce/qualification-exams/series7 |
| FM-ES-INE | INE, Encuesta de Estructura Salarial 2022, by occupation (shared key) | data/derived/PAY_DATA.md |
| FM-BR-CAGED | Numerando, wages of new formal contracts (shared key) | https://numerando.com.br/salarios |
| FP-SA-TAD | Saudi Tadawul Group, graduate programme 2025 (shared key) | https://alumnigate.ksu.edu.sa/user/jobs/details/7164 |
| FG-IN-SBIW | State Bank of India, wealth management contracts, 2026 (shared key) | https://sbi.bank.in/documents/77530/57941334/03092026_1_Advt+_Wealth+MGMT_04.09.2026.pdf/d2fd7bab-0791-b62b-61d3-8f46c2cb3ec6?t=1788439145915 |
| FM-US-S79 | FINRA, Series 79, Investment Banking Representative Exam (shared key) | https://www.finra.org/registration-exams-ce/qualification-exams/series79 |
| IS-US-2111 | FINRA, Rule 2111, Suitability | https://www.finra.org/rules-guidance/rulebooks/finra-rules/2111 |
| IS-US-3220 | FINRA, Rule 3220, Influencing or Rewarding Employees of Others | https://www.finra.org/rules-guidance/rulebooks/finra-rules/3220 |
| FG-PT-AD | Adecco, Guia Salarial 2026, Portugal, pp. 7--8, Banking and Financial Services (shared key) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| FG-ES-LHH | LHH, Guía Salarial 2026, Spain, Banca, pp. 22--23 (multinational firms, base pay, by minimum years of experience) (shared key) | https://www.lhh.com/es-es/guia-salarial/-/jssmedia/project/lhh/lhhes/pdfs/guia-salarial-2026-lhh.pdf |
| SB-FR-MIN | AMAFI (federation of the financial markets firms), L'info sociale no. 5, June 2026, p. 2: minimum pay of the branch (IDCC 2931) (shared key) | https://www.amafi.fr/pdf-viewer?id=22658 |
| SB-FR-CCNM | AMAFI, Convention collective nationale des activités de marchés financiers, articles 47 to 51 (shared key) | https://amafi.fr/wp-content/uploads/2024/10/ccnm.pdf |
| FP-IN-PO | IBPS, Common Recruitment Process for Probationary Officers and Management Trainees XVI, detailed notification, 30 June 2026 | https://www.ibps.in/wp-content/uploads/Detailed-Notification_CRP-PO-XVI_Final_V1_30.06.2026.pdf |
| IS-FR-376A | INSEE, PCS 2003, profession 376a, Cadres des marchés financiers | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/376a |
| BT-IN-SBIJA | State Bank of India, Junior Associates 2024 (Ladakh), detailed advertisement, 7 December 2024 (shared key) | https://sbi.co.in/documents/77530/0/07122024-JA+2024-Ladakh-Detailed+Advt.pdf/29ec9d4e-606b-59f9-b36d-56f32853005b |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023 (approved data, shared key) | https://www.insee.fr/fr/statistiques/8730395 |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| instsal:us-inst | United States: advice to an institutional account may do without the test for the single customer if the firm has reason to believe that the institution can judge the risks and the institution declares that it uses its own judgement | text | text | IS-US-2111 | 2026-12-23 |
| instsal:us-road | United States: whoever markets an offer to investors, for instance on a road show, must be registered as a general securities representative (SIE and Series 7) or for private offerings | text | text | FM-US-S79 | 2026-12-23 |
| instsal:us-gift | United States: gifts in relation to the business may not exceed 300 dollars a person and year; pens and other small items excepted | 300 | USD | IS-US-3220 | 2026-12-23 |
| instsal:us-est | Estimate, United States: the middle between the lowest quarter (56,540) and the median (78,660) of sales agents for securities (finamkt:us-sec) after two to three years | 67600 | USD a year | FM-US-ONW | 2026-12-23 |
| instsal:br-sp | Brazil, August 2026, managers who raise money for funds, new contracts in the state of São Paulo: median 14,839 a month | 14839 | BRL a month | FM-BR-CAGED | 2026-12-23 |
| instsal:nl-est | Estimate, Netherlands, from finapay:nl-cao: scale 9 at the start and after two to three years, scale 10 after five, scale 11 after ten | 41738.83; 44677.29--46148.26; 56204.14; 73864.31 | EUR a year | FP-NL-CAO | 2026-12-23 |
| instsal:es-est | Estimate, Spain, specialists in administration, finance and marketing (finamkt:es-26): lowest quarter, median, middle between median and highest quarter, highest quarter | 27624.21; 40187.32; 47669.81; 55152.30 | EUR a year | FM-ES-INE | 2026-12-23 |
| instsal:pt-calc | Estimate, Portugal, from finapay:pt-lev: levels 7, 9, 11 and 14 | 1178.71; 1406; 1709.13; 2226.86 | EUR a month | FP-PT-2025 | 2026-12-23 |
| instsal:br-est | Estimate, Brazil, managers who raise money for funds from institutions (finamkt:br-capt): lowest quarter, median, highest quarter of new contracts after two to three, five and ten years; at entry the office floor of the banks (finapay:br-floor) | 6892; 9839; 16309 | BRL a month | FM-BR-CAGED | 2026-12-23 |
| instsal:sa-est | Estimate, Saudi Arabia: graduate programme of the stock exchange group (finapay:sa-tad), then average pay of staff who take risks at one bank with the steps of the civil service (finapay:sa-risk) | 12350--14000; 20650--21580; 23440; 28100 | SAR a month | FP-SA-TAD | 2026-12-23 |
| instsal:uk-est | United Kingdom 2025, brokers (SOC 3531), full-time (finapay:uk-3531): lowest tenth 30,729.60, lowest quarter 43,594.00, median 58,458.80. Estimate for ten years: 82,192, the median times 71,112.2 / 50,578.1, the step from median to highest quarter among finance and investment analysts (finapay:uk-2422) | 30729.60; 43594.00; 58458.80; 82192 | GBP a year | ONS-ASHE-T14 | 2026-12-23 |
| instsal:pt-gui | Estimate, Portugal: debt capital markets (finagui:pt-dcm, 25,000 to 42,000), lowest value at entry and middle after two to three years; manager for capital markets (finagui:pt-cap, 40,000 to 65,000), middle after five years, highest after ten; the guide has no row for the job itself | 25000; 33500; 52500; 65000 | EUR a year | FG-PT-AD | 2026-12-23 |
| instsal:br-med | Estimate, Brazil: the median of the national figures (finamkt:br-capt), which are not given by years of experience, placed at five years | 9839 | BRL a month | FM-BR-CAGED | 2026-12-23 |
| instsal:us-med | Estimate, United States: the median of the national figures (finamkt:us-sec), which are not given by years of experience, placed at five years | 78660 | USD a year | FM-US-ONW | 2026-12-23 |
| instsal:uk-med | Estimate, United Kingdom: the median of the national figures (finapay:uk-3531), which are not given by years of experience, placed at five years | 58458.8 | GBP a year | ONS-ASHE-T14 | 2026-12-23 |
| instsal:es-lh | Estimate, Spain, from finagui:es-lhib (the guide starts at more than three years: its first value stands for two to three years, less a fifth for entry; the values for more than five and eight years are those of associates and vice-presidents of investment banks) | 32000; 40000; 70000; 90000 | EUR a year | FG-ES-LHH | 2026-12-23 |
| instsal:fr-min5 | Estimate, France, from stockb:fr-min and stockb:fr-class: grade III.B (long professional experience and real expertise) after five years, grade III.C, the highest, after ten | 42900; 52668 | EUR a year | SB-FR-MIN | 2026-12-23 |
| instsal:in-est-near | Estimate, India (start): officer scale I of the public banks, assumed for this work (from finapay:in-po) | 581760 | INR a year | FP-IN-PO | 2026-12-23 |
| instsal:in-est-nearb | Estimate, India (2 to 3, 5, 10 years): highest fixed pay in posts for sales to wealthy private clients, a neighbouring job (from finaprg:in-wmpay, finaprg:in-wmjob) | 2000000; 3000000; 3500000 | INR a year | FG-IN-SBIW | 2026-12-23 |
| instsal:fr-376a | France, INSEE group 376a, managers of the financial markets: names among others the trader, the seller on the exchange (sales), the stockbroker (salaried), the financial analyst, the portfolio manager and the risk manager of a bank | text | text | IS-FR-376A | 2026-12-24 |
| instsal:us-pct | Estimate, United States: national wages of May 2025, sales agents for securities, commodities and financial services, traders and brokers among them (page of occupation 41-3031.00): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten; the statistics give no years of experience, this book places them (sources/notes/book9-us-placing.md) | 48040; 56540; 78660; 129950 | USD a year | FM-US-ONW | 2026-12-24 |
| instsal:in-est-b | Estimate, India: officer scale of the public banks (finapay:in-po) times 1.72 for the allowances (banktel:in-tot) at the start and after two to three years; junior managers of the largest private bank after five years, the point midway between junior and middle managers, rounded, after ten (medians of finaprg:in-hdfc: junior 1,582,952 and 1,643,000, mean 1,612,976; middle 4,023,640 and 4,119,134) | 1000630; 1083190--1124470; 1612976; 2840000 | INR a year | BT-IN-SBIJA | 2026-12-24 |
| instsal:fr-376est | Estimate, France: managers of the financial markets (finapay:fr-376a; the group names this work, instsal:fr-376a): the median is 50,000 or more in every age band from 23 on, an open band; its foot stands at the start and after two to three years, then it rises like the minimum pay of the agreement (stockb:fr-min: III.B over III.A 42,900 / 36,852 = 1.164; III.C over III.A 52,668 / 36,852 = 1.429) | 50000; 50000; 58200; 71500 | EUR a year | INSEE-BTS2023 | 2026-12-24 |
