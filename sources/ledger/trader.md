# Ledger --- trader (prefix `trader`), Book 9 half A, written 2026-12-23


## Sources

| key | source | URL |
|---|---|---|
| FP-PT-2025 | Governo Regional da Madeira, text of the Acordo coletivo entre várias instituições de crédito e o Mais Sindicato e outros, alteração salarial (30 January 2026) (shared key) | https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/comercio%20bancario%20III.pdf |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (approved data, study-uk-ashe) (shared key) | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14 |
| FG-IN-SBI31 | State Bank of India, pay of officers' scales, 2026 (shared key) | https://sbi.bank.in/documents/77530/57941334/20112026_Final_ADV_CRPD_SCO_2026-27_31.pdf/30ed8874-9669-c1eb-17bd-e8e4dfe534bb?t=1795161793708 |
| FM-FR-APEC4 | Apec, Référentiel des métiers cadres du secteur de la banque (2012), sheet 4 (shared key) | https://www.observatoire-metiers-banque.fr/wp-content/uploads/2022/11/Referentieldesmetierscadresdanslabanque_apec.pdf |
| TR-US-S57 | FINRA, Series 57, Securities Trader Representative Exam | https://www.finra.org/registration-exams-ce/qualification-exams/series57 |
| TR-EU-ALGO | European Securities and Markets Authority, MiFID II, article 17, Algorithmic trading | https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifid-ii/article-17-algorithmic-trading |
| FM-NL-TRAD | Banken.nl, vacancy 47778, ABN AMRO, Senior Rates Derivatives Trader (shared key) | https://www.banken.nl/vacatures/47778/abn-amro/senior-rates-derivatives-trader-amsterdam |
| FM-US-ONW | O*NET OnLine, national wages by occupation, 2025 data (shared key) | https://www.onetonline.org/link/localwages/13-2051.00 |
| FM-ES-INE | INE, Encuesta de Estructura Salarial 2022, by occupation (shared key) | data/derived/PAY_DATA.md |
| FM-BR-CAGED | Numerando, wages of new formal contracts (shared key) | https://numerando.com.br/salarios |
| FG-PT-AD | Adecco, Guia Salarial 2026, Portugal, pp. 7--8, Banking and Financial Services (shared key) | https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf |
| FG-UK-TRA | Prospects, Financial trader (shared key) | https://www.prospects.ac.uk/job-profiles/financial-trader |
| SB-FR-MIN | AMAFI (federation of the financial markets firms), L'info sociale no. 5, June 2026, p. 2: minimum pay of the branch (IDCC 2931) (shared key) | https://www.amafi.fr/pdf-viewer?id=22658 |
| SB-FR-CCNM | AMAFI, Convention collective nationale des activités de marchés financiers, articles 47 to 51 (shared key) | https://amafi.fr/wp-content/uploads/2024/10/ccnm.pdf |
| TR-NL-RABJ | Banken.nl, vacancy 39157, Rabobank, Junior Dealer Treasury Liquidity Management (July 2024) | https://www.banken.nl/vacatures/39157/rabobank/junior-dealer-treasury-liquidity-management |
| TR-BR-VAG | VAGAS.com.br, Mapa VAGAS de Carreiras, Trader | https://www.vagas.com.br/mapa-de-carreiras/cargos/trader |
| TR-US-DVA | DV Trading, vacancy 2027 Quantitative Trader Graduate, New York | https://job-boards.greenhouse.io/dvtrading/jobs/4719106005 |
| TR-US-DVB | DV Trading, vacancy Junior Trader, Fixed Income, Chicago | https://job-boards.greenhouse.io/dvtrading/jobs/4708586005 |
| TR-US-MIO | MIO Partners, vacancy Execution Trader | https://job-boards.greenhouse.io/miopartners/jobs/5019655008 |
| TR-US-MER | Mercer Advisors, vacancy Senior Trader | https://job-boards.greenhouse.io/merceradvisors/jobs/5501649008 |
| FP-IN-PO | IBPS, Common Recruitment Process for Probationary Officers and Management Trainees XVI, detailed notification, 30 June 2026 | https://www.ibps.in/wp-content/uploads/Detailed-Notification_CRP-PO-XVI_Final_V1_30.06.2026.pdf |
| BT-IN-SBIJA | State Bank of India, Junior Associates 2024 (Ladakh), detailed advertisement, 7 December 2024 (shared key) | https://sbi.co.in/documents/77530/0/07122024-JA+2024-Ladakh-Detailed+Advt.pdf/29ec9d4e-606b-59f9-b36d-56f32853005b |
| SB-ID-KISI | Dealls, Korea Investment and Sekuritas Indonesia, vacancy Settlement Senior Associate (shared key) | https://dealls.com/loker/settlement-senior-associate~korea-investment-and-sekuritas-indonesia-pt |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023 (approved data, shared key) | https://www.insee.fr/fr/statistiques/8730395 |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| trader:fr-risk | France, a trader in structured products covers for the bank the risk of products sold to private banks: splits it into risks of interest rate, dividend, volatility, correlation and share prices, and passes them on in the market | text | text | FM-FR-APEC4 | 2026-12-23 |
| trader:fr-path | France, one example of the handbook: an engineer took the option of mathematics applied to finance and was hired after the final internship in the bank's quantitative research | text | text | FM-FR-APEC4 | 2026-12-23 |
| trader:us-s57 | United States, Series 57 exam for securities traders: 50 questions, 1 h 45 min, pass mark 70, 105 dollars; the SIE exam is needed as well; sponsored by a member firm | 50; 70; 105 | questions; points; USD | TR-US-S57 | 2026-12-23 |
| trader:eu-algo | European Union: firms that trade by algorithm need systems with thresholds and limits that prevent erroneous orders, tests, plans for failures, notice to the authorities; high-frequency firms keep time-ordered records of all orders, cancelled ones too | text | text | TR-EU-ALGO | 2026-12-23 |
| trader:eu-mm | European Union: a firm whose algorithms make a market must offer prices during a fixed part of the trading hours, by written agreement with the exchange, except in exceptional circumstances | text | text | TR-EU-ALGO | 2026-12-23 |
| trader:eu-stop | European Union: the authority may ask for a description of the strategies, their limits and the controls | text | text | TR-EU-ALGO | 2026-12-23 |
| trader:nl-chal | Netherlands, the trader's notice: challenges existing processes and looks for ways to make them better | text | text | FM-NL-TRAD | 2026-12-23 |
| trader:nl-est | Estimate, Netherlands, bank agreement (finapay:nl-cao) for 40 hours, that is 40/36 of the printed values: scale 10 at the start and after two to three years, scale 11 after five, scale 12 after ten years of experience at its first step (finamkt:nl-trad-pay) and scale 12 after ten years in it | 53085.98; 56919.69--58703.49; 71396.22; 70495.78--95320.53 | EUR a year | FM-NL-TRAD | 2026-12-23 |
| trader:es-est | Estimate, Spain, specialists in administration, finance and marketing (finamkt:es-26): lowest quarter, median, highest quarter, highest tenth | 27624.21; 40187.32; 55152.30; 71646.22 | EUR a year | FM-ES-INE | 2026-12-23 |
| trader:pt-calc | Estimate, Portugal, from finapay:pt-lev: levels 8, 11, 13 and 15 | 1273.71; 1709.13; 2021.06; 2433.92 | EUR a month | FP-PT-2025 | 2026-12-23 |
| trader:in-est | Estimate, India: officer of a public bank in scale I at the start and after two to three years, in scale II after five and in scale III after ten (finapay:in-po, finaprg:in-sbi) | 48480; 52480--54480; 67160; 85920 | INR a month | FG-IN-SBI31 | 2026-12-23 |
| trader:us-est | Estimate, United States, sales agents for securities and financial services (finamkt:us-sec): lowest quarter at the start, median after two to three years, middle of median and highest quarter after five, highest quarter after ten | 56540; 78660; 104305; 129950 | USD a year | FM-US-ONW | 2026-12-23 |
| trader:uk-est | United Kingdom 2025, brokers (SOC 3531), full-time (finapay:uk-3531), the official group that holds traders: lowest tenth 30,729.60, lowest quarter 43,594.00, median 58,458.80 | 30729.60; 43594.00; 58458.80 | GBP a year | ONS-ASHE-T14 | 2026-12-23 |
| trader:pt-gui | Estimate, Portugal: debt capital markets (finagui:pt-dcm, 25,000 to 42,000), lowest value at entry and middle after two to three years; manager for capital markets (finagui:pt-cap, 40,000 to 65,000), middle after five years, highest after ten; the guide has no row for the job itself | 25000; 33500; 52500; 65000 | EUR a year | FG-PT-AD | 2026-12-23 |
| trader:uk-gui | Estimate, United Kingdom: band for a few years of experience (finagui:uk-tra) kept after five years; its highest value after ten, below the 250,000 named for senior traders | 60000--120000; 120000 | GBP a year | FG-UK-TRA | 2026-12-23 |
| trader:fr-min5 | Estimate, France, from stockb:fr-min and stockb:fr-class: grade III.B (long professional experience and real expertise) after five years, grade III.C, the highest, after ten | 42900; 52668 | EUR a year | SB-FR-MIN | 2026-12-23 |
| trader:nl-jun | Netherlands, Rabobank, junior dealer for the bank's own cash, 2024: up to 3,292.21 to 5,437.98 a month, scale 8 or 9 by relevant experience | 3292.21--5437.98 | EUR a month | TR-NL-RABJ | 2026-12-23 |
| trader:br-vag | Brazil, career map of a job portal, trader: 2,800 for those who begin, in small towns or firms; median 5,100; 8,400 for experienced people in large cities or firms | 2800; 5100; 8400 | BRL a month | TR-BR-VAG | 2026-12-23 |
| trader:br-est | Estimate, Brazil: midway between 2,800 and 5,100 after two to three years; the median at five | 3950; 5100 | BRL a month | TR-BR-VAG | 2026-12-23 |
| trader:us-dva | United States, one trading firm, New York, graduate quantitative trader for 2027, degree in a quantitative field: 80,000 to 100,000 a year of base pay | 80000--100000 | USD a year | TR-US-DVA | 2026-12-23 |
| trader:us-dvb | United States, the same firm, near Chicago, junior trader for fixed income: 80,000 to 120,000 a year of base pay; at least six months on a relative-value trading desk | 80000--120000; 6 | USD a year; months | TR-US-DVB | 2026-12-23 |
| trader:us-mio | United States, investment firm for the staff of a consultancy, execution trader: 160,000 a year of base pay; four to six years of experience | 160000; 4--6 | USD a year; years | TR-US-MIO | 2026-12-23 |
| trader:us-mer | United States, adviser for families, senior trader on the trading desk: 76,500 to 90,000 a year; five to seven years of experience | 76500--90000; 5--7 | USD a year; years | TR-US-MER | 2026-12-23 |
| trader:in-est-near | Estimate, India (start, 2 to 3, 5, 10 years): officer scale I of the public banks, assumed for their dealers (from finapay:in-po, finaprg:in-sbi, finaprg:in-pogrow) | 48480; 52480--54480; 58480; 69840 | INR a month | FP-IN-PO | 2026-12-23 |
| trader:us-pct | Estimate, United States: national wages of May 2025, sales agents for securities, commodities and financial services, traders and brokers among them (page of occupation 41-3031.00): lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten; the statistics give no years of experience, this book places them (sources/notes/book9-us-placing.md) | 48040; 56540; 78660; 129950 | USD a year | FM-US-ONW | 2026-12-24 |
| trader:es-pct | Estimate, Spain: specialists in administration, finance and marketing (finamkt:es-26), 2022, all hours: lowest tenth at the start, lowest quarter after two to three years, median after five, highest quarter after ten | 20180.7; 27624.21; 40187.32; 55152.3 | EUR a year | FM-ES-INE | 2026-12-24 |
| trader:in-whole | Estimate, India: officer of a public bank in scale I, II after five and III after ten years (trader:in-est): basic pay times 1.72, the whole pay over the basic pay that State Bank of India states for new clerks (banktel:in-tot) | 83390; 90270--93710; 115520; 147780 | INR a month | BT-IN-SBIJA | 2026-12-24 |
| trader:fr-376est | Estimate, France: managers of the financial markets (finapay:fr-376a; the group names this work, instsal:fr-376a): the median is 50,000 or more in every age band from 23 on, an open band; its foot stands at the start and after two to three years, then it rises like the minimum pay of the agreement (stockb:fr-min: III.B over III.A 42,900 / 36,852 = 1.164; III.C over III.A 52,668 / 36,852 = 1.429) | 50000; 50000; 58200; 71500 | EUR a year | INSEE-BTS2023 | 2026-12-24 |
