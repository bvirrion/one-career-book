# Ledger --- pastry chef (prefix `past`), Book 3, written 2026-12-22

Facts printed in `parts/book3/careers/pastry-chef.tex`. Shared scales: `study-hospitality-pay.md` (`hosp`),
`study-bakery-pay.md` (`bakp`); training: `study-culinary-training.md` (`culi`); UK chefs' statistics: `cook.md`. O*NET has
no occupation of its own for pastry cooks: they are counted with the bakers (reported title ``Pastry Cook''), the head of
a pastry kitchen with the chefs (``Executive Pastry Chef''). Pages read on 2026-12-22.

## Sources

| key | source | URL |
|---|---|---|
| ILO-ISCO | International Labour Office, ISCO-08 Volume I (2012): unit group 7512 Bakers, pastry-cooks and confectionery makers | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@dcomm/@publ/documents/publication/wcms_172572.pdf |
| ONET-BAKER-D | O*NET OnLine, 51-3011.00 Bakers, details page | https://www.onetonline.org/link/details/51-3011.00 |
| ONET-BAKER-W | O*NET OnLine, national wages of 51-3011.00, 2025 | https://www.onetonline.org/link/localwages/51-3011.00 |
| ONET-CHEF-D | O*NET OnLine, 35-1011.00 Chefs and Head Cooks, details page | https://www.onetonline.org/link/details/35-1011.00 |
| PT-ACIP-25 | Boletim do Trabalho e Emprego n° 2, 15 January 2025: agreement ACIP--FESAHT for bakery and pastry | https://bte.dgcp.mtsss.gov.pt/completos/2025/bte2_2025.pdf |
| UK-SE-PASTRY | Skills England, ST0929 Pastry chef, Level 3, end-point assessment plan | https://skillsengland.education.gov.uk/media/1cehlj5m/st0929-pastry-chef-l3-epa-plan.pdf |
| UK-NCS-BAKER | National Careers Service, job profile Baker | https://nationalcareers.service.gov.uk/job-profiles/baker |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| B3-HOSP | shared scales of Book 3, `sources/ledger/study-hospitality-pay.md` and `study-bakery-pay.md` | sources/ledger/study-hospitality-pay.md |
| FR-INRS-BOUL | INRS, Boulangerie, pâtisserie, chocolaterie, glacerie: the risks of the trade | https://www.inrs.fr/metiers/commerce-service/boulangerie-patisserie.html |
| FR-RNCP-38765 | France Compétences, RNCP38765, CAP Pâtissier | https://www.francecompetences.fr/recherche/rncp/38765/ |
| NL-SBB-PAT | SBB, certificate supplement, Patissier (qualification file Patisserie) | https://s-bb.nl/doc/pdf/947939/nl-NL |
| BR-IFMG-CONF | Brazil, Instituto Federal de Minas Gerais, project of the Técnico em Confeitaria course | https://www2.ifmg.edu.br/portal/extensao/pronatec/cursos/cursos-tecnicos/projeto-pedagogico-de-curso-tecnico-em-confeitaria/@@download/file/PPC%20T%C3%A9cnico%20em%20Confeitaria.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| past:all-isco | ISCO-08 unit group 7512 Bakers, pastry-cooks and confectionery makers | 7512 | code | ILO-ISCO | 2026-12-22 |
| past:all-onet | O*NET: reported titles ``Pastry Cook'' under 51-3011.00 Bakers, ``Executive Pastry Chef'' under 35-1011.00 | 51-3011.00; 35-1011.00 | code | ONET-BAKER-D, ONET-CHEF-D | 2026-12-22 |
| past:us-tasks | Bakers, core tasks by importance: measure and weigh ingredients (91); set ovens and bake (87); check products for quality (87); check and clean equipment (87); adapt quantities (86); watch the colour and adjust the oven (84); mix (84); check raw materials (84); roll, knead, cut, shape doughs for pie crusts, tarts, cookies (83); order supplies (82); decorate cakes and pastries (75); glazes, icings, toppings (73) | 73--91 | importance | ONET-BAKER-D | 2026-12-22 |
| past:us-edu | Bakers, education needed by a new hire: high school diploma; some college, no degree | 57; 17 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-stand | Bakers: standing continually; never sitting | 100; 95 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-walk | Bakers: walking or running continually | 68 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-exact | Bakers: being exact or accurate extremely important; important | 69; 18 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-repeat | Bakers: repetitive motions continually; about half the time | 72; 20 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-press | Bakers: time pressure every day; never | 62; 25 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-heat | Bakers: very hot or cold temperatures every day; once a week or more | 46; 39 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-team | Bakers: teamwork extremely important; important | 68; 21 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-freedom | Bakers: freedom to make decisions: a lot; limited | 56; 29 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-sched | Bakers: regular schedule; irregular | 77; 23 | % | ONET-BAKER-D | 2026-12-22 |
| past:us-jobs | Bakers, pastry cooks included, employees 2025 | 262400 | people | ONET-BAKER-D | 2026-12-22 |
| past:us-pay | Bakers, annual wages 2025: 10th, 25th percentile, median, 75th, 90th | 28120; 32660; 37160; 44360; 49020 | USD a year | ONET-BAKER-W | 2026-12-22 |
| past:us-est | Estimate, United States (hosp:us-years): 28,120; 28,120 + 0.5056 x 9,040 = 32,690; 37,160; 37,160 x 1.0745 = 39,930 | 28120; 32690; 37160; 39930 | USD a year | ONET-BAKER-W | 2026-12-22 |
| past:pt-jobs | Portugal: the 3rd-class pastry cook runs mixers, sheeters and machines and helps; the 2nd class runs the oven; the 1st class prepares doughs, batters and creams, watches temperatures and baking, decorates, replaces the master; the master plans and directs the production, orders the raw materials and keeps the stock | text | text | PT-ACIP-25 | 2026-12-22 |
| past:uk-epa | United Kingdom, pastry chef apprentice, test products: doughs, batters, confectionery and chocolate (six moulded bonbons or caramels), tarts, millefeuille, Saint-Honoré, sponge, sugar work and small display pieces, a plated dessert; portfolio, simulated practical, knowledge test | text | text | UK-SE-PASTRY | 2026-12-22 |
| past:uk-ncs | United Kingdom, baker: 40 to 45 hours a week, early mornings, shifts; dusty, physically demanding, noisy; can specialise in patisserie | 40--45 | hours | UK-NCS-BAKER | 2026-12-22 |
| past:fr-insee | France, profession 636C, bakers and pastry cooks (outside industry), full time all year 2023, band of the median gross pay: ages 19--22; 23--26; 27--46; 47--58 | 22000--23999; 26000--27999; 28000--29999; 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| past:fr-est | Estimate, France: 2--3 years = band of ages 23--26; 5 years = 27--30; 10 years = 31--34 (past:fr-insee) | 26000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| past:nl-est | Estimate, Netherlands (bakp:nl-uur): 2--3 years scale 4 step 3; 5 years scale 4 step 6; 10 years end of scale 5 | 18.56; 19.77; 22.34 | EUR an hour | B3-HOSP | 2026-12-22 |
| past:es-sen | Spain, Soria: 1,364.86 x 1.03 = 1,405.81 at 5 years; x 1.16 = 1,583.24 at 10 years (hosp:es-soria, hosp:es-soria-sen) | 1405.81; 1583.24 | EUR a month | B3-HOSP | 2026-12-22 |
| past:id-est | Estimate, Indonesia: 5,729,876 x 1.0990 = 6,300,000; x 18.56/17.35 = 6,740,000; x 19.77/17.35 = 7,180,000; x 22.34/17.35 = 8,110,000 (minw:id-ump, hosp:br-ratio, bakp:nl-uur) | 6300000; 6740000; 7180000; 8110000 | IDR a month | B3-HOSP | 2026-12-22 |
| past:sa-est | Estimate, Saudi Arabia: the pastry cook is not named in the scale; the cooks' cells are used (hosp:sa-cells, cook:sa-est) | 3560; 4055; 4385; 5510 | SAR a month | B3-HOSP | 2026-12-22 |
| past:uk-dev | United Kingdom, a baker with experience can become a bakery supervisor or production manager, a technical adviser or development baker for a baked goods or equipment company, specialise in patisserie, or set up a business | text | text | UK-NCS-BAKER | 2026-12-22 |
| past:fr-cap2 | France, CAP Pâtissier: first examination, dry and soft petits fours, travel cakes, products made from doughs and meringues; second, desserts (entremets) and small cakes: garnish, base, assembly, glazing, decoration; stock received and followed; the cost of the products measured; products shown to the sales staff; rules against waste | text | text | FR-RNCP-38765 | 2026-12-22 |
| past:fr-inrs | France, INRS on bakeries and pastry shops: back pain, falls, burns, allergies; flour and icing sugar in the air during weighing, mixing and shaping | text | text | FR-INRS-BOUL | 2026-12-22 |
| past:nl-pat | Netherlands, patissier, level 4 of the national framework, about one year (1,600 hours) after a level 3 diploma of a related trade: plans, makes and decorates, stores, advises customers, designs new products and their display; exclusive pastry shops, hotels, restaurants, events | 4; 1600 | level; hours | NL-SBB-PAT | 2026-12-22 |
| past:br-conf | Brazil, federal institute, technical course in confectionery, 800 hours, after secondary school: biscuits, sweets, cakes, tarts, desserts, ice cream, craft or industrial; quality, stock and costs, labelling | 800 | hours | BR-IFMG-CONF | 2026-12-22 |
| past:pt-more | Portugal, bakery and pastry: the night hours of those who mostly make pastry are paid 50 % more, against 25 % for the others; overtime paid double | 50; 25; 100 | % | PT-ACIP-25 | 2026-12-22 |
| past:fr-cust | France, CAP Pâtissier: helps to show the finished products to the sales staff; may have contact with customers | text | text | FR-RNCP-38765 | 2026-12-22 |
