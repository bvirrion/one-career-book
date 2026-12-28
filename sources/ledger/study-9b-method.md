# Shared ledger --- what the pay statistics count, and pay with allowances in India (prefix `finmeth`), Book 9, half B, 2026-12-24

Written by the fixer of half 9B. Pages read one by one; no dataset downloaded. The placing of the American percentiles is ruled in `sources/notes/book9-us-placing.md`.

## Sources

| key | source | URL |
|---|---|---|
| US-ONET-LW | O*NET OnLine, national wages by occupation, percentiles, 2025 data of the Bureau of Labor Statistics (page of each occupation: /link/localwages/<code>) | https://www.onetonline.org/link/localwages/13-2011.00 |
| NL-CBS-LOON | CBS (Statistics Netherlands), overview of its figures on wages and wage costs | https://www.cbs.nl/nl-nl/longread/rapportages/2021/lonen-en-loonkosten-een-overzicht-van-de-verschillende-cbs-cijfers?onepage=true |
| ES-INE-EES | INE (Spain), Encuesta de Estructura Salarial 2022, methodology, 2024 | https://www.ine.es/metodologia/t22/meto_ees22.pdf |
| UK-ONS-GUIDE | Office for National Statistics, guide to interpreting the Annual Survey of Hours and Earnings | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/methodologies/guidetointerpretingannualsurveyofhoursandearningsasheestimates |
| FR-INSEE-SAL | INSEE, definition of the term salary | https://www.insee.fr/fr/metadonnees/definition/c1211 |
| IN-SBI-JA26 | State Bank of India, Junior Associates 2026, detailed advertisement CRPD/CR/2026-27/17 | https://sbi.bank.in/webfiles/uploads/files_2627/08/JA_2026_Detailed_Advt_Eng.pdf |
| IN-LIC-ADO | Life Insurance Corporation of India, East Central Zonal Office, employment notice, apprentice development officers 2022-23 | https://licindia.in/documents/d/guest/ecz-patna-employment-notice-notification-22-23 |
| FP-IN-CSA | IBPS, Customer Service Associates XVI, notification 2026 (shared key) | https://www.ibps.in/wp-content/uploads/Notification_CRP_CSA_XVI-Final.pdf |
| IN-GICRE | General Insurance Corporation of India, detailed advertisement, assistant managers of scale I, December 2024 (shared key) | https://www.gicre.in/images/2024/Detailed_Advertisement_for_Recruitment_of_AMs_in_GIC_Re_2024_-_v3_-_Final.pdf |
| US-ONET-FA | O*NET OnLine, details report 13-2051.00, Financial and Investment Analysts | https://www.onetonline.org/link/details/13-2051.00 |
| US-ONET-TC | O*NET OnLine, details report 11-3031.01, Treasurers and Controllers | https://www.onetonline.org/link/details/11-3031.01 |
| US-ONET-FM | O*NET OnLine, details report 11-3031.00, Financial Managers | https://www.onetonline.org/link/details/11-3031.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| finmeth:nl-cbs | Netherlands, gross hourly pay in the statistics of CBS: overtime pay and special rewards such as holiday pay, a thirteenth month, year-end payments and shares in the profit are left out | rule | text | NL-CBS-LOON | 2026-12-24 |
| finmeth:es-ine | Spain, survey of the structure of earnings 2022: yearly pay is the total gross pay, extraordinary payments and payments in kind included | rule | text | ES-INE-EES | 2026-12-24 |
| finmeth:uk-ashe | United Kingdom, survey of hours and earnings: gross pay counts incentive pay, that is profit sharing, bonus, piecework and commission payments | rule | text | UK-ONS-GUIDE | 2026-12-24 |
| finmeth:fr-insee | France, salary in the statistics of INSEE: base salary, bonuses, overtime, profit sharing and further allowances | rule | text | FR-INSEE-SAL | 2026-12-24 |
| finmeth:in-clerk | India, State Bank of India, clerks 2026: basic pay at the start 26,730 a month for graduates (24,050 and two advance increments); about 46,000 a month in all in Mumbai, with dearness and other allowances | 26730; 46000 | INR a month | IN-SBI-JA26 | 2026-12-24 |
| finmeth:in-clerk-y | Computed: the clerks' scale of the public banks (finapay:in-csa), graduates on the third step, times 46,000 / 26,730 (finmeth:in-clerk), rounded to hundreds: at the start; after two and three years; after five; after ten | 46000; 51100--54000; 60300; 78600 | INR a month | FP-IN-CSA | 2026-12-24 |
| finmeth:in-off-y | Computed: basic pay of officers of the public banks (finapay:in-po: 48,480; 52,480 and 54,480; 58,480; 69,840) times 85,000 / 50,925, the allowances that the state reinsurer prints for its own officers (finins:in-gic), rounded to hundreds: at the start; after two and three years; after five; after ten | 80900; 87600--90900; 97600; 116600 | INR a month | IN-GICRE | 2026-12-24 |
| finmeth:in-gic-y | Computed: officers of the state reinsurer, basic pay (finins:in-gic, finins:in-gicstep) times 85,000 / 50,925, rounded to hundreds: at the start; after two and three years; after five; after ten | 85000; 93300--97500; 105900; 126700 | INR a month | IN-GICRE | 2026-12-24 |
| finmeth:in-spec-y | Computed: basic pay of specialists at Union Bank of India (finabr:in-ubscale: 64,820 on scale II; 85,920 on scale III, 99,320 after five steps) times 85,000 / 50,925, rounded to hundreds | 108200; 143400; 165800 | INR a month | IN-GICRE | 2026-12-24 |
| finmeth:in-ado | India, Life Insurance Corporation, development officers, who win and lead agents, 2022-23: stipend of about 51,500 a month in the year of apprenticeship; then basic pay of 35,650, rising by 2,200 twice, by 2,595 twice, then by 2,645 to 90,205; about 56,000 a month in all in a large city at the start | 51500; 35650; 56000 | INR a month | IN-LIC-ADO | 2026-12-24 |
| finmeth:in-ado-y | Computed from finmeth:in-ado: stipend in the first year, then the steps of the scale after two and three, five and ten years times 56,000 / 35,650, rounded to hundreds | 51500; 59500--62900; 71100; 91800 | INR a month | IN-LIC-ADO | 2026-12-24 |
| finmeth:fana-t1 | United States, financial and investment analysts, tasks among 26: use financial models to assess the effect of transactions; forecast business conditions from financial information; prepare plans of action for investment; analyse companies in financial difficulties and recommend remedies; draw charts; present reports; evaluate needs for capital; purchase investments for companies | list | text | US-ONET-FA | 2026-12-24 |
| finmeth:trea-t1 | United States, treasurers and controllers, tasks 1--13 in order of importance: monitor cash flow and reserves; evaluate needs for funds and the investment of surpluses; keep relations with banks, insurers and external accountants; delegate authority for receipts, payments and custody of funds; authorise payments under the rules; advise management on financial aims; direct planning, budgeting and investment; prepare statements, forecasts and yearly budgets; develop internal controls; make deposits; analyse operations; keep up with policies and accounting standards; assess the staff and recommend promotions and dismissals | list | text | US-ONET-TC | 2026-12-24 |
| finmeth:trea-t2 | United States, treasurers and controllers, further tasks: prepare tax returns or the figures for them; supervise staff for reports, accounts, billing, collection, payroll and budgets; payroll deductions; insurance and benefits of employees; audits of the accounts; advice to other departments; depreciation rates and advice on the purchase, lease or sale of assets; training of staff; reduction of currency risks | list | text | US-ONET-TC | 2026-12-24 |
| finmeth:fmgr-t1 | United States, financial managers, tasks among 17: oversee the flow of cash; direct the staff of branches or departments; recruit; evaluate costs to plan budgets; communicate with shareholders and other investors or raise capital; prepare reports required by law or by the board; evaluate reporting systems and recommend changes; prepare reports on operations and risks | list | text | US-ONET-FM | 2026-12-24 |
