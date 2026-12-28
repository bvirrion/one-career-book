# Ledger: data entry clerk (Book 10, half A)

Shared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.

## Sources

| key | source | URL |
|---|---|---|
| UK-SOC2020 | Office for National Statistics, Standard Occupational Classification 2020, volume 1: descriptions of unit groups (PDF, 27 August 2026) | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups/soc2020volume1structureanddescriptionofunitgroups20260827.pdf |
| US-ONET-9021 | O*NET OnLine, 43-9021.00 Data Entry Keyers (updated 2026) | https://www.onetonline.org/link/details/43-9021.00 |
| ES-INCUAL-306 | INCUAL (Spain), qualification ADG306_1 Operaciones de grabación y tratamiento de datos y documentos | https://incual.educacion.gob.es/documents/20195/94271/ADG306_1+-+Q_Documento+publicado/2035658f-74fa-4ed4-97d9-f9427c791c6a |
| ES-CAN-0508 | Government of the Canary Islands, employment service, course ADGG0508 | https://www3.gobiernodecanarias.org/empleo/buscur/detail/2-FPADGG0508 |
| BR-NR17 | Brazil, Ministry of Labour, Norma Regulamentadora 17 (Ergonomia), text updated 2023 | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-17-atualizada-2023.pdf |
| UK-HSE-DSE | Health and Safety Executive (Great Britain), Work routine and breaks, display screen equipment | https://www.hse.gov.uk/msd/dse/work-routine.htm |
| FR-INSEE-542B | INSEE, PCS 2003, profession 542b Dactylos, sténodactylos, opérateurs de traitement de texte | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/542B |
| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| datacle:uk-job | United Kingdom, SOC 4152: data entry administrators enter information into databases with software and help colleagues to retrieve it; customers' details, paper records transferred, sales or patient records updated, product descriptions on websites, trends analysed; database inputter among the titles | text | text | UK-SOC2020 | 2026-12-23 |
| datacle:uk-entry | United Kingdom, SOC 4152: no minimum academic requirements, GCSEs may be useful; relevant experience expected, some employers require a minimum typing speed; training on the job; NVQs in administration and apprenticeships exist | text | text | UK-SOC2020 | 2026-12-23 |
| datacle:us-tasks | United States, data entry keyers: tasks: compile, sort and check data before entry; read source documents and enter the data in fields; compare with the source or type again to find errors; correct errors or report them; keep logs of the work; store the documents | text | text | US-ONET-9021 | 2026-12-23 |
| datacle:us-titles | United States, reported job titles: data capture specialist, data entry operator, data transcriber, records clerk, underwriting support specialist | text | text | US-ONET-9021 | 2026-12-23 |
| datacle:us-exact | United States: being exact is extremely important 88; very important 11 | 88; 11 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-sit | United States: sitting almost all the time 93; repetitive motions almost all the time 85 | 93; 85 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-time | United States: time pressure every day 56, once a week or more 23 | 56; 23 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-week | United States: working week of 40 hours 57; more 18; less 26 | 57; 18; 26 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-auto | United States: job highly automated 21, moderately 51, slightly 15 | 21; 51; 15 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-public | United States: dealing with the public extremely important 30, not important at all 61; telephone never 11; e-mail every day 69; talks face to face every day 78 | 30; 61; 11; 69; 78 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-angry | United States: unpleasant or angry people every day 32 | 32 | % of workers | US-ONET-9021 | 2026-12-23 |
| datacle:us-edu | United States: some jobs require a high school diploma, others some college without a degree or a two-year degree; job zone 1 to 2; training from a few days to one year at work | text; 1 | text; year | US-ONET-9021 | 2026-12-23 |
| datacle:us-n | United States, data entry keyers employed in 2025 | 131800 | jobs | US-ONET-9021 | 2026-12-23 |
| datacle:es-qual | Spain, qualification ADG306_1, level 1: record, transcribe, reproduce and file data; works in offices of any sector, private or public; jobs: office helper, filing helper, recorder and checker of data, document operator, digitisation helper | 1 | level | ES-INCUAL-306 | 2026-12-23 |
| datacle:es-speed | Spain, same qualification: 300 to 325 keystrokes a minute with at most 5 % of errors, or the levels set by the organisation; reads while typing | 300; 325; 5 | keystrokes a minute; keystrokes a minute; % | ES-INCUAL-306 | 2026-12-23 |
| datacle:es-check | Spain, same qualification: the entry is compared character by character with the original; machine faults reported; screen and paper placed without glare; paper to the left or right of the screen; confidentiality | text | text | ES-INCUAL-306 | 2026-12-23 |
| datacle:es-hours | Spain, same qualification: modules of 120 (texts and documents), 90 (data entry) and 120 (copying and filing) hours, 330 in all | 120; 90; 120; 330 | hours | ES-INCUAL-306 | 2026-12-23 |
| datacle:es-can | Spain, Canary Islands, course ADGG0508: 440 hours; no school level required | 440 | hours | ES-CAN-0508 | 2026-12-23 |
| datacle:br-nr17 | Brazil, NR-17: measures against overload include breaks that count as working time and a change of tasks; breaks may not be paid for by a faster pace and are taken away from the workstation; workers may always leave it for physical needs; systems that measure performance for pay must take health into account | text | text | BR-NR17 | 2026-12-23 |
| datacle:uk-breaks | Great Britain: the law obliges employers to plan breaks or changes of activity for users of screens; no legal length; 5 to 10 minutes every hour is better than 20 minutes every 2 hours | 5; 10; 20; 2 | minutes; minutes; minutes; hours | UK-HSE-DSE | 2026-12-23 |
| datacle:fr-pcs | France, PCS 542b covers typists, word-processing operators and data entry operators without secretarial work | text | text | FR-INSEE-542B | 2026-12-23 |
| datacle:fr-est | Estimate, France: legal minimum at entry (minw:fr-smic), because the published band of ages 19 to 22 lies below it; then the bands of unqualified administrative employees (bizapay:fr-543h) at ages 23--26, 27--30 and 31--34; the group of typists and data entry operators (bizapay:fr-542b) has no figure at two of these ages | 22768.20; 24000--25999; 28000--29999; 28000--29999 | EUR a year | B10-SHARED | 2026-12-23 |
| datacle:pt-est | Portugal, word-processing operator (writes from documents and corrects) under bizapay:pt-l10, pt-l9, pt-prom, pt-sen: second class 934; first class after three years 941; at ten years two supplements of 28.80 | 934; 941; 998.60 | EUR a month | B10-SHARED | 2026-12-23 |
| datacle:es-est | Spain, Madrid agreement, data recorder at level 8 (bizapay:es-ofi8), which leads to level 6 after three years (bizapay:es-ofi-up, es-ofi6) | 17201.10; 17697.40 | EUR a year | B10-SHARED | 2026-12-23 |
| datacle:id-est | Estimate, Indonesia: the guide of bizapay:id-kk-adm, placed by years or level, nothing below the minimum wage of Jakarta (minw:id-ump, 5,729,876) | 5729876; 5729876--6000000; 5729876--8000000; 7000000--10000000 | IDR a month | B10-SHARED | 2026-12-23 |
| datacle:sa-est | Estimate, Saudi Arabia: 4,000 a month, the pay at which a Saudi counts fully in the quota (minw:sa-nitaqat), plus 165 a year, the yearly step of grade 2 of the civil service (scipay:sa-g2) | 4000; 4410; 4825; 5650 | SAR a month | B10-SHARED | 2026-12-23 |
| datacle:uk-est | Estimate, United Kingdom: pay of data entry administrators by share of workers (bizapay:uk-4152; no lowest tenth is given), placed by bizapay:place: lowest quarter; halfway to the median; median; highest quarter | 25001.8; 26667.75; 28333.7; 32931.3 | GBP a year | B10-SHARED | 2026-12-24 |
| datacle:nl-est | Estimate, Netherlands: lower half of the pay of all administrative staff (bizapay:nl-431-y), because the central government pays its data entry staff one scale below its administrative employees (bizapay:nl-rijk-4, bizapay:nl-rijk-5): lowest quarter at entry and at 2--3 years; halfway to the median; median | 36951; 36951; 41496; 46041 | EUR a year | B10-SHARED | 2026-12-24 |
