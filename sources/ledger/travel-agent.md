# Ledger --- travel agent (Book 3, prefix `trava`), written 2026-12-22

Codes: ISCO-08 4221 Travel consultants and clerks; O*NET-SOC 41-3041.00 Travel Agents. Scales of the travel trade: study-travel-pay.md (`trav`).
Every page was opened on 2026-12-22 with a named user agent, after its robots.txt.

## Sources

| key | source | URL |
|---|---|---|
| NL-REIS-CAO | Cao Reisbranche, 1 July 2026 to 30 June 2027, job description 10.04 | https://www.fnv.nl/getmedia/cb9d139f-e886-4780-b510-de3524792f85/522-reisbranche-cao-01-07-2026-tm-30-06-2027-v26112026.pdf?ext=.pdf |
| NL-NOORD-TOUR | Noorderpoort, Zelfstandig medewerker tourism, level 3 | https://noorderpoort.nl/voor-studenten/opleidingen/zelfstandig-medewerker-travel-hospitality-bol |
| FR-RNCP-37890 | France compétences, BTS Tourisme, RNCP37890 | https://www.francecompetences.fr/recherche/rncp/37890/ |
| FR-ATOUT-REG | Atout France, register of travel operators | https://registre-operateurs-de-voyages.atout-france.fr/ |
| ES-RD1254 | Real Decreto 1254/2009, título de Técnico Superior en Agencias de Viajes y Gestión de Eventos | https://www.boe.es/buscar/act.php?id=BOE-A-2009-14260 |
| PT-BTE17-APAVT | Boletim do Trabalho e Emprego 17, 2025, travel agencies, consolidated text | https://bte.dgcp.mtsss.gov.pt/completos/2025/bte17_2025.pdf |
| BR-CBO-3548 | VRi Consulting, page reprinting the Brazilian classification of occupations, 3548-15 | https://www.vriconsulting.com.br/trabalhista/ocupacao.php?cbo=354815 |
| IP-BR-PR | Governo do Estado do Paraná, piso salarial regional 2026 | https://www.parana.pr.gov.br/aen/Noticia/Parana-renova-piso-salarial-para-ate-R-24-mil-e-deve-manter-maior-valor-do-Brasil-em |
| IN-IITTM-BBA | Indian Institute of Tourism and Travel Management, admission bulletin BBA 2026--29 | https://iittm.ac.in/images/pdf/latest_iittm/2026/Bulletin%20BBA%202026-29.pdf |
| ID-MKS-UPW | Politeknik Pariwisata Makassar, Diploma IV in Tour and Travel Business | https://poltekparmakassar.ac.id/en/prodi-d4-tour-and-travel-business-upw/ |
| US-ONET-3041 | O*NET OnLine, 41-3041.00 Travel Agents | https://www.onetonline.org/link/details/41-3041.00 |
| US-CA-SOT | California Department of Justice, Seller of Travel Program, questions and answers | https://oag.ca.gov/travel/faqs |
| UK-NCS-TA | National Careers Service, Travel agent | https://nationalcareers.service.gov.uk/job-profiles/travel-agent |
| UK-CAA-ATOL | UK Civil Aviation Authority, About ATOL | https://www.caa.co.uk/atol-protection/consumers/about-atol/ |
| IATA-TRAIN | International Air Transport Association, travel and tourism training | https://www.iata.org/en/training/pages/travel-tourism/ |
| B3-SHARED | Rows of the shared ledgers of Book 3 | sources/ledger/study-hospitality-pay.md |
| IN-DELHI-MW25 | Government of NCT of Delhi, Labour Department, order F. No. (142)/02/MW/VII of 15 April 2025, minimum wages from 1 April 2025 | https://labour.delhi.gov.in/sites/default/files/Labour/generic_multiple_files/da15april2025.pdf |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| trava:nl-job | Netherlands, seller in a shop: customers with an appointment or walking in, by phone and online; asks what the customer wants, advises, searches alternatives, calculates the price, books, changes and cancels, checks travel documents and payments, follows the trip, takes first complaints, keeps customer profiles, keeps knowledge up to date, opens and closes the shop; Dutch and one foreign language; mobile sellers work from home, in several shops or at the customer's; wish of the customer often vague; added value against the internet and direct sellers to be shown by personal contact; experts called for difficult questions; strain on eyes and back from screen and counter work | list | text | NL-REIS-CAO | 2026-12-22 |
| trava:nl-biz | Netherlands, business travel: main customer is the firm, beside the traveller and the person who books; work decides the trip | text | text | NL-REIS-CAO | 2026-12-22 |
| trava:nl-school | Netherlands, tourism worker, level 3: three years, two internships of four months in the Netherlands or abroad; school costs 925 euros in the first year, 340 in the second | 3; 4; 925; 340 | years; months; EUR | NL-NOORD-TOUR | 2026-12-22 |
| trava:fr-bts | France, BTS Tourisme, level 5: customers, building of trips, tourist information; internships; leads to travel adviser, package builder, ticketing adviser, transfer agent, escort; then team, branch or product manager; evenings, Saturdays, Sundays and holidays in the high season | 5 | level | FR-RNCP-37890 | 2026-12-22 |
| trava:fr-reg | France: registration compulsory for a travel operator, with a financial guarantee and professional liability insurance | rule | text | FR-ATOUT-REG | 2026-12-22 |
| trava:es-fp | Spain, higher technician in travel agencies and event management: 2,000 hours; jobs: head of a travel agency office, travel agent, travel consultant, event organiser, booking clerk | 2000 | hours | ES-RD1254 | 2026-12-22 |
| trava:pt-job | Portugal, tourism technician: sells and organises trips, prices groups, books, prepares travel documents, passports included | list | text | PT-BTE17-APAVT | 2026-12-22 |
| trava:br-job | Brazil, classification: travel agent (3548-15) in major group 3, technicians of secondary level; hires guides, hotels, transport and artists, builds price lists, takes familiarisation trips, advises on travel documents | 3548 | code | BR-CBO-3548 | 2026-12-22 |
| trava:br-est | Estimate, Brazil: the regional minimum of Paraná for technicians of secondary level (indpay:br-pr-4, 2,407.90), group of the travel agent in the classification (trava:br-job), then one grade of 3 % after each five years as in the plan of a public company (indpay:br-imb-step): 2,480.14; 2,554.54 | 2407.90; 2480.14; 2554.54 | BRL a month | IP-BR-PR | 2026-12-22 |
| trava:in-bba | India, bachelor in tourism and travel of the national institute: 375 places in Gwalior, Bhubaneswar, Noida, Nellore and Goa; class 12 and a national or own entrance test (100 questions); six semesters; indicative fees 306,500 rupees in all | 375; 306500 | places; INR | IN-IITTM-BBA | 2026-12-22 |
| trava:id-d4 | Indonesia, Makassar, applied bachelor in tour and travel business: 8 semesters; domestic and foreign ticket reservations, tour packages, sales, guiding, arrivals and departures at airports; two practice buses and airline booking systems | 8 | semesters | ID-MKS-UPW | 2026-12-22 |
| trava:us-onet | United States, answers of workers: contact with others constant 59 %; exactness extremely important 78 %; sitting is the rule: 98 % never walk or run at work; angry people once a month or more 46 %; result of an error very or extremely serious 51 % | 59; 78; 46; 51 | % | US-ONET-3041 | 2026-12-22 |
| trava:us-edu | United States, education needed by a new hire: two-year degree 37; high school 31; bachelor's degree 14 | 37; 31; 14 | % | US-ONET-3041 | 2026-12-22 |
| trava:us-tasks | United States, tasks: collect payment; plan and sell tours; find out destination, dates, budget; compute cost; keep client records; book; issue tickets; give information on customs and regulations | list | text | US-ONET-3041 | 2026-12-22 |
| trava:us-proj | United States: employment to 2035 little or no change; 5,900 openings a year | 5900 | openings a year | US-ONET-3041 | 2026-12-22 |
| trava:us-ca | United States, California: every seller of travel registers with the Attorney General before selling, renews each year, shows the number in advertising; money of one passenger may not pay another's trip, rent or wages before delivery | 1 | year | US-CA-SOT | 2026-12-22 |
| trava:us-est | Estimate, United States (bls:travel-agents, hosp:us-years): 34,610 + 0.5056 x (50,160 - 34,610) = 42,470; 50,160; 50,160 x 1.0745 = 53,900 | 34610; 42470; 50160; 53900 | USD a year | US-ONET-3041 | 2026-12-22 |
| trava:uk-ncs | United Kingdom: college course, level 3 apprenticeship of about a year (5 GCSEs at grades 9 to 4 usual), or trainee without set requirements; 37 to 40 hours, evenings, weekends and bank holidays on a rota; shop or contact centre; sales targets; 22,000 for a starter to 34,000; then branch or call-centre manager, regional director, tour operating, self-employment | 22000--34000 | GBP a year | UK-NCS-TA | 2026-12-22 |
| trava:uk-tasks | United Kingdom: advise on passports, insurance, visas, vaccinations; tell customers of cancelled flights; arrange refunds, handle complaints | list | text | UK-NCS-TA | 2026-12-22 |
| trava:uk-atol | United Kingdom: a package with a flight must be protected by ATOL, a scheme of 1973 run by the Civil Aviation Authority; if the company fails, the traveller can finish the trip or is refunded | 1973 | year | UK-CAA-ATOL | 2026-12-22 |
| trava:uk-est | Estimate, United Kingdom, travel agents (trav:uk-ashe, hosp:uk-trade): 5 years 29,279 x 0.9783 = 28,640; 10 years 29,279 x 1.0393 = 30,430; 2--3 years halfway from 24,784.50: 26,710 | 26710; 28640; 30430 | GBP a year | B3-SHARED | 2026-12-22 |
| trava:iata | International Air Transport Association: courses from entry level (foundation) to consultant and manager, in authorised centres or alone; fares, travel formalities, booking systems | list | text | IATA-TRAIN | 2026-12-22 |
| trava:fr-est | Estimate, France, placement in the scale (trav:fr-advise, trav:fr-scale, trav:fr-sen): experienced adviser at 5 years in group C with 5 %, 1,936.25 x 1.05 = 2,033.06; at 10 years in D with 10 %, 1,998.21 x 1.10 = 2,198.03 | 2033.06; 2198.03 | EUR a month | B3-SHARED | 2026-12-22 |
| trava:nl-est | Estimate, Netherlands, shop seller, group 3 (trav:nl-jobs, trav:nl-scale): 2,636.68 x 1.01^3 = 2,716.57; x 1.01^8 = 2,855.15 | 2716.57; 2855.15 | EUR a month | NL-REIS-CAO | 2026-12-22 |
| trava:es-path | Spain, levels by years (trav:es-entry, trav:es-steps, trav:es-scale): basic training: level 1 on arrival, below the legal minimum over the year (1,025.88 x 16 = 16,414 against 17,094, minw:es-smi), 2 at 2--3 and 5 years, 4 at 10; higher diploma: level 3 on arrival (1,218.84 x 16 = 19,501.44), 3 at 2--3 years, 4 at 5, 6 at 10 | 1--6 | levels | B3-SHARED | 2026-12-22 |
| trava:in-est | Estimate, India: Delhi's legal minimum a month from 1 April 2025 (hosp:in-delhi), skilled at entry and 2--3 years, then clerical and supervisory staff with a degree at 5 and 10 years; no published pay of travel agents or event planners could be read | 22411; 24356 | INR a month | IN-DELHI-MW25 | 2026-12-22 |
