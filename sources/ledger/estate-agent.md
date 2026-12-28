# Ledger: Estate agent (Book 10, half A)

Shared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.

## Sources

| key | source | URL |
|---|---|---|
| UK-NCS-EA | National Careers Service (England), Estate agent | https://nationalcareers.service.gov.uk/job-profiles/estate-agent |
| US-ONET-419022 | O*NET OnLine, 41-9022.00 Real Estate Sales Agents (updated 2026) | https://www.onetonline.org/link/details/41-9022.00 |
| FR-SP-IMMO2 | Service Public Entreprendre, Devenir agent immobilier (F32244) | https://entreprendre.service-public.gouv.fr/vosdroits/F32244 |
| ES-INMO24-Q | VIII Convenio colectivo estatal para las empresas de gestión y mediación inmobiliaria, BOE-A-2024-19363 | https://boe.es/boe/dias/2024/09/26/pdfs/BOE-A-2024-19363.pdf |
| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |
| NL-MAG-ROC | Magnet.me, vacancy, verkoopmakelaar, Rochdale, Diemen, 18 July 2026 (closed) | https://magnet.me/nl-NL/vacature/1059788/verkoopmakelaar |
| NL-MAG-UPF | Magnet.me, vacancy, vastgoed acquisiteur, Upfront, Rotterdam, 1 September 2026 (closed) | https://magnet.me/nl-NL/vacature/1078082/vastgoed-acquisiteur |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| estaage:uk-what | England, estate agent, tasks: values properties and advises on rents; arranges viewings and shows people round; negotiates between buyers and sellers; works with surveyors and solicitors; organises repairs and cleaning; sees that sale and letting follow the law; at an office, at a client's home, partly outdoors | text | text | UK-NCS-EA | 2026-12-23 |
| estaage:uk-route | England, the same, ways in: degree or higher diploma in surveying, business, estate management; apprenticeships of level 2 or 3, of 12 to 18 months; work as a trainee negotiator or assistant; courses of professional bodies; driving licence | 2; 3; 12--18 | level; level; months | UK-NCS-EA | 2026-12-23 |
| estaage:uk-hours | England, the same: hours a week; weekends in turn; pay a year of beginners; of the experienced; often a basic salary and a share of the price of each sale or letting | 35--40; 23000; 40000 | hours; GBP; GBP | UK-NCS-EA | 2026-12-23 |
| estaage:uk-skill | England, the same, asked: persuading and negotiating, exactness, determination, calm under criticism and pressure; later senior negotiator, branch manager or lettings manager; commercial property, holiday homes or homes for students; partner in a firm or own agency | text | text | UK-NCS-EA | 2026-12-23 |
| estaage:us-what | United States, real estate sales agents, tasks: purchase offers brought to the seller; comparison with similar properties sold lately to find the price; talks with lenders and home inspectors before the closing date; advice on mortgages, prices and law; lists of homes that suit a buyer; open houses; advice to sellers on making a home more attractive; contact with owners to win new properties; contracts, deeds and leases | text | text | US-ONET-419022 | 2026-12-23 |
| estaage:us-new | United States, the same: reviews plans for new construction with clients, lists and recommends options and features; inspects premises, arranges maintenance; evaluates mortgage options | text | text | US-ONET-419022 | 2026-12-23 |
| estaage:us-week | United States, the same: more than 40 hours a week; 40 hours; less | 52; 26; 22 | % of workers | US-ONET-419022 | 2026-12-23 |
| estaage:us-ctx | United States, the same: a lot of freedom to decide and to set tasks; telephone every day; in a vehicle every day; field extremely competitive; outdoors every day; every week | 91; 86; 64; 74; 13; 39 | % of workers | US-ONET-419022 | 2026-12-23 |
| estaage:us-ctx2 | United States, the same: exactness extremely important; very important; time pressure every day; every week; conflicts every day; every week | 32; 50; 26; 43; 13; 17 | % of workers | US-ONET-419022 | 2026-12-23 |
| estaage:us-edu | United States, the same, education asked of a new hire: secondary school; less; a certificate after school | 52; 22; 13 | % of answers | US-ONET-419022 | 2026-12-23 |
| estaage:fr-what | France, estate agent: intermediary between seller and buyer or owner and tenant; may work who has an agency, as an independent commercial agent for an agency or network, paid only by commission, or as an employee; sale, letting, management of buildings; a notary gives the sale its safety | 3 | ways of working | FR-SP-IMMO2 | 2026-12-23 |
| estaage:fr-sal | France, agreement for property firms (bizapay:fr-immo-neg): least pay of a negotiator who travels, 1,540 euros a month for thirteen months, the same after any number of years | 20020 | EUR a year | B10-SHARED | 2026-12-23 |
| estaage:es-sal | Spain, agreement for property firms (bizapay:es-inmo; bizapay:es-inmo-tri), sales agent, least pay without commission: legal minimum of 2026; table pay with one extra for three years of service; with three | 17094; 17268.50; 18103.46 | EUR a year | B10-SHARED | 2026-12-23 |
| estaage:es-qual | Spain, the agreement for property firms: vocational qualification in property sales, Gestión comercial inmobiliaria, level 3, recommended for the management of an agency | 3 | level | ES-INMO24-Q | 2026-12-23 |
| estaage:nl-est | Estimate, Netherlands: at entry the least pay of a person who finds premises for shops, after two to three years the whole range (estaage:nl-upf); after ten years the upper end for an agent with three to eight years (estaage:nl-roc) | 3000; 3000--4200; 5704 | EUR a month | B10-SHARED | 2026-12-23 |
| estaage:pt-est | Estimate, Portugal, guide without years for estate agents (bizapay:pt-ad-rea): least in Porto; first third; two thirds; most in Lisbon | 20000; 27000; 34000; 41000 | EUR a year | B10-SHARED | 2026-12-23 |
| estaage:in-est | Estimate, India: legal minimum for sales staff in shops and offices in Tamil Nadu (bizapay:in-tn-man), twelve months; legal minimum for graduates in Delhi (bizapay:in-dl); basic pay in a public company for the letting of land and shops (markexe:in-kmrl); marketing post in a public institute (markexe:in-iiml) | 168528; 292272; 360000; 480000 | INR a year | B10-SHARED | 2026-12-23 |
| estaage:id-est | Estimate, Indonesia, guide for marketing staff (bizapay:id-kk-ms): fresh graduate; 1 to 3 years; 3 to 5; over 5 | 3700000--4500000; 4500000--6500000; 6500000--10000000; 10000000--15000000 | IDR a month | B10-SHARED | 2026-12-23 |
| estaage:sa-est | Estimate, Saudi Arabia, guide for sales representatives (bizapay:sa-zen-sal): least; between least and median; median; most | 6000; 7500; 9000; 15000 | SAR a month | B10-SHARED | 2026-12-23 |
| estaage:us-est | Estimate, United States: percentiles of real estate sales agents, placed by bizapay:place (bizapay:us-419022) | 32970; 40040; 52830; 82020 | USD a year | B10-SHARED | 2026-12-23 |
| estaage:uk-est | Estimate, United Kingdom: at entry the legal minimum for a full year (the lowest tenth, 23,678 in 2025, lies below it); lowest quarter, median and highest quarter of estate agents and auctioneers, placed by bizapay:place (bizapay:uk-3555) | 24780; 26132.10; 30921.90; 38242.70 | GBP a year | B10-SHARED | 2026-12-23 |
| estaage:nl-roc | Netherlands, housing association near Amsterdam, estate agent for the sale of its homes, July 2026: 3 to 8 years of experience; pay a month, scale H or I of the agreement for housing associations | 3978--5704; 3; 8 | EUR a month; years; years | NL-MAG-ROC | 2026-12-23 |
| estaage:nl-upf | Netherlands, food firm in Rotterdam, person who finds premises for new shops, September 2026: 0 to 2 years of experience; calls owners and tenants before a place is offered; pay a month | 3000--4200; 0; 2 | EUR a month; years; years | NL-MAG-UPF | 2026-12-23 |
