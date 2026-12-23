# Ledger --- industrial pharmacist (prefix `indph`), Book 5, written 2026-12-19 (stint 18)

Scope: the pharmacist who works in the making of medicines (manufacturing, quality control and assurance, the release
of batches, development), employed by a manufacturer. Route, schools and the figures shared by all pharmacy careers:
`study-pharmacy.md` (`stpharm`); public stand-ins shared with the community and hospital pharmacists:
`community-pharmacist.md` (`cphar`), `hospital-pharmacist.md` (`hphar`). Pay table: experience counts from the first
post as a qualified pharmacist. Industry pay is published only as agreement minima (Spain, Portugal); elsewhere the
cells are stand-ins, said in print. Refused or unread: leem.org (bad certificate: the French industry agreement's
2026 minima); the OEWS industry page for pharmaceutical manufacturing (served without figures); the UK Qualified
Person guidance of the professional bodies (rsb.org.uk, rsc.org, ucl.ac.uk: 403). Research log:
`sources/notes/book5-research/PHARMACY-2.md`.

## Sources

| key | source | URL |
|---|---|---|
| ES-BOE-QUIM25 | Resolución de 6 de febrero de 2025, de la Dirección General de Trabajo, por la que se registra y publica el XXI Convenio colectivo general de la industria química (BOE 41, 17 February 2025, BOE-A-2025-3083) | https://www.boe.es/boe/dias/2025/02/17/pdfs/BOE-A-2025-3083.pdf |
| ES-BOE-QUIM26 | Resolución de 6 de febrero de 2026, de la Dirección General de Trabajo, por la que se registra y publica el Acuerdo de revisión salarial del XXI Convenio colectivo general de la industria química (BOE 44, 19 February 2026, BOE-A-2026-3870) | https://www.boe.es/boe/dias/2026/02/19/pdfs/BOE-A-2026-3870.pdf |
| ES-RD824-2010 | Real Decreto 824/2010, de 25 de junio, por el que se regulan los laboratorios farmacéuticos, los fabricantes de principios activos de uso farmacéutico y el comercio exterior de medicamentos y medicamentos en investigación (consolidated text, last updated 13 April 2019) | https://www.boe.es/buscar/act.php?id=BOE-A-2010-10827 |
| PT-BTE43-2024 | Boletim do Trabalho e Emprego n.º 43, 22 November 2024: Contrato coletivo entre a Associação Portuguesa da Indústria Farmacêutica (APIFARMA) e o SITESE e outros, revisão global | https://bte.dgcp.mtsss.gov.pt/completos/2024/bte43_2024.pdf |
| FR-ONP-DEMO25 | Ordre national des pharmaciens, ``Démographie des pharmaciens, panorama 2025'' (leaflet) | https://www.ordre.pharmacien.fr/mediatheque/fichiers/demographie-2025-depliant-fr |
| CBS-86355 | CBS StatLine 86355, hourly pay by occupation (BRC 2014), 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |
| US-BLS-OOH-PHARM | U.S. Bureau of Labor Statistics, Occupational Outlook Handbook, ``Pharmacists'' (pay May 2025, employment 2025, projections 2025--35) | https://www.bls.gov/ooh/healthcare/pharmacists.htm |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| indph:all-codes | Codes (not printed): O*NET-SOC 29-1051.00 Pharmacists; ISCO-08 2262 Pharmacists; SOC 2020 2251; PCS-ESE 344D pharmaciens salariés; BRC 2014 1011 | 29-1051.00; 2262; 2251; 344D; 1011 | codes | US-BLS-OOH-PHARM | 2026-12-19 |
| indph:es-scope | Spain: the state agreement of the chemical industry covers the manufacture of pharmaceutical and veterinary products (subsector of pharmaceutical, animal-health and plant-protection industries); occupational groups 0 to 8 | 0-8 | groups | ES-BOE-QUIM25 | 2026-12-19 |
| indph:es-groups | Spain, same agreement: group 6 asks for a middle-level university degree with practice or experience (research collaboration, quality control, process control); group 7 a higher degree (licenciado or engineer) with long experience (technical responsibility for a laboratory, supervision of a manufacturing process in a medium-sized firm); group 8 a postgraduate degree, a doctorate or long experience, with high autonomy | 6; 7; 8 | groups | ES-BOE-QUIM25 | 2026-12-19 |
| indph:es-hours | Spain, same agreement: maximum working time 1,752 hours a year in 2024 and 2025, 1,744 hours from 1 January 2026 | 1752; 1744 | hours a year | ES-BOE-QUIM25 | 2026-12-19 |
| indph:es-smg | Spain, same agreement, guaranteed minimum annual pay from 1 January 2026: group 6 34,935.76; group 7 42,450.95; group 8 53,825.35; under shift systems group 6 39,648.00, group 7 47,163.22, group 8 58,537.63; 3 % on the wage bill in 2026 | 34935.76; 42450.95; 53825.35; 39648.00; 47163.22; 58537.63 | EUR a year | ES-BOE-QUIM26 | 2026-12-19 |
| indph:es-est-10 | Estimate, Spain 10 years: the group 7 minimum (indph:es-smg), a move from group 6 to group 7 after long experience (indph:es-groups) assumed | 42450.95 | EUR a year | ES-BOE-QUIM26; ES-BOE-QUIM25 | 2026-12-19 |
| indph:es-dt | Spain: every medicines manufacturer has a technical director with a university degree of at least four years in pharmacy, medicine, veterinary medicine, chemistry, pharmaceutical chemistry and technology or biology, and at least two years' practice in firms with a manufacturing authorisation (one year less after a five-year degree, a year and a half less after a six-year one); the technical director certifies that each batch meets the requirements; a deputy with the same qualifications is required | 4; 2; 1; 1.5 | years | ES-RD824-2010 | 2026-12-19 |
| indph:pt-apifarma | Portugal, pharmaceutical-industry agreement (APIFARMA), minimum monthly base pay 2024: director 2,376.00; head of department (chefe de serviços) 1,889.00; level IV (specialist technician, clinical-trial monitor, product manager) 1,402.00; level V (trainee specialist technician, chemical analyst technician, medical information representative) 1,120.00; seniority payments abolished from 1 January 2024; normal week at most 40 hours; about 280 firms and 5,000 workers covered | 2376; 1889; 1402; 1120; 40; 280; 5000 | EUR a month; hours; firms; workers | PT-BTE43-2024 | 2026-12-19 |
| indph:pt-tec | Portugal, same agreement: the specialist technician (técnico especialista) does technical work that needs a higher academic education suited to the post | rule | text | PT-BTE43-2024 | 2026-12-19 |
| indph:pt-est-2-3 | Estimate, Portugal 2--3 years: the specialist technician's minimum (indph:pt-apifarma, level IV) after the trainee level, 14 payments (elec:pt-14): 1,402.00 x 14 | 19628 | EUR a year | PT-BTE43-2024 | 2026-12-19 |
| indph:pt-est-5 | Estimate, Portugal 5 years: as indph:pt-est-2-3 (no seniority step in the agreement) | 19628 | EUR a year | PT-BTE43-2024 | 2026-12-19 |
| indph:pt-est-10 | Estimate, Portugal 10 years: the head of department's minimum (indph:pt-apifarma), a promotion assumed: 1,889.00 x 14 | 26446 | EUR a year | PT-BTE43-2024 | 2026-12-19 |
| indph:fr-b | France, 2025: section B (industry) of the Ordre des pharmaciens, metropolitan France: 4,126 pharmacists, 66.2 % women; +1 % in one year and +15.1 % in ten; the youngest section, average age 42; functions: 452 responsible pharmacists, 850 interim responsible pharmacists, 306 delegated pharmacists, 3,253 assistant pharmacists (adjoints) | 4126; 66.2; 15.1; 42; 452; 850; 306; 3253 | pharmacists; %; %; years; pharmacists | FR-ONP-DEMO25 | 2026-12-19 |
| indph:nl-est-0 | Estimate, Netherlands entry: no industry scale; the CBS 25th percentile of the group of salaried doctors, dentists, vets and pharmacists (dent:nl-cbs, dent:nl-brc) | 33.1 | EUR an hour | CBS-86355 | 2026-12-19 |
| indph:nl-est-2-3 | Estimate, Netherlands 2--3 years: (25th percentile + median) / 2 of the same group (dent:nl-cbs) | 37.65 | EUR an hour | CBS-86355 | 2026-12-19 |
| indph:nl-est-5 | Estimate, Netherlands 5 years: the median of the same group (dent:nl-cbs) | 42.2 | EUR an hour | CBS-86355 | 2026-12-19 |
| indph:nl-est-10 | Estimate, Netherlands 10 years: (median + 75th percentile) / 2 of the same group (dent:nl-cbs) | 52.65 | EUR an hour | CBS-86355 | 2026-12-19 |
| indph:us-est-2-3 | Estimate, US 2--3 years: linear between entry (cphar:us-est-0, 99,290) and the 10-year cell (indph:us-est-10, 140,910) at 2.5 years | 109700 | USD a year | US-BLS-OOH-PHARM | 2026-12-19 |
| indph:us-est-5 | Estimate, US 5 years: linear between entry and the 10-year cell at 5 years | 120100 | USD a year | US-BLS-OOH-PHARM | 2026-12-19 |
| indph:us-est-10 | Estimate, US 10 years: the median of all pharmacists, May 2025 (stpharm:us-bls); the BLS gives no median for pharmacists in manufacturing | 140910 | USD a year | US-BLS-OOH-PHARM | 2026-12-19 |
| indph:pt-time | Portugal, same agreement: normal week at most 40 hours; a time bank may add up to 2 hours a day, to at most 50 hours a week and 200 hours a year; shift work needs the worker's agreement, rotating shifts of 5 to 8 hours a day; night work (20:00 to 7:00) paid 25 % more; on-call duty (regime de prevenção) means reaching the plant within one hour, with a monthly allowance of 50.00 (600.00 a year: 50.00 x 12) | 40; 50; 200; 25; 1; 50; 600 | hours a week; hours a week; hours a year; %; hour; EUR a month; EUR a year | PT-BTE43-2024 | 2026-12-19 |
