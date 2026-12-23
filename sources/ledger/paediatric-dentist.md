# Ledger --- paediatric dentist (prefix `pdnt`), Book 5, written 2026-12-19 (stint 16)

Scope: the dentist who specialises in the teeth of infants, children and adolescents, including those with special
needs. Shared dental rows: `study-dentistry.md` (`stdent`: recognition per country, specialist counts, US BLS
medians), `dentist.md` (`dent`), `oral-maxillofacial-surgeon.md` (`omfs`, Indian MDS pay rows), `orthodontist.md`
(`ortd`, the French estimate), `study-medicine.md` (`stmed`). Pay table: experience counts from the first post as a
qualified dentist.

## Sources

| key | source | URL |
|---|---|---|
| US-NCRDSCB-SPEC | National Commission on Recognition of Dental Specialties and Certifying Boards (ADA), ``Recognized Dental Specialties'' (definitions adopted 2018--2021) | https://ncrdscb.ada.org/recognized-dental-specialties |
| UK-HEIW-PAED | Health Education and Improvement Wales, ``Paediatric Dentistry'' (dental specialty training programme) | https://heiw.nhs.wales/education-training/a-z/dental/training-programmes/dental-specialty-training/paediatric-dentistry/ |
| UK-OHID-EXT2025 | Office for Health Improvement and Disparities (GOV.UK), ``Short statistical commentary for hospital tooth extractions in 0 to 19 year olds 2025'' (financial year ending 2025), 17 February 2026 | https://www.gov.uk/government/statistics/hospital-tooth-extractions-in-0-to-19-year-olds-2025/short-statistical-commentary-for-hospital-tooth-extractions-in-0-to-19-year-olds-2025 |
| US-AAPD-CINC | American Academy of Pediatric Dentistry, residency programme listing ``Cincinnati Children's Hospital Medical Center'' (2026) | https://www.aapd.org/resources/member/resident-resources/residency-programs/cincinnati-childrens-hospital-medical-center/ |
| BR-EBSERH-ED2024A | Ebserh, Concurso Público 01/2024, Edital nº 03, Área Assistencial, version of 23 December 2024 (FGV), Annex III | https://conhecimento.fgv.br/sites/default/files/concursos/edital-no-3-area-assistencial-23_12_2024-versao-final.pdf |
| US-ONET-DOTH | O*NET OnLine, 29-1029.00 Dentists, All Other Specialists (code only) | https://www.onetonline.org/link/summary/29-1029.00 |
| NL-CAO-UMC-2026 | Cao umc 2026--2027 (1 January 2026 to 31 December 2027), version of 2 June 2026, annexes A to C (copy published by the FNV union) | https://www.fnv.nl/getmedia/85697937-beb4-427b-b9ba-510cdf78ddbc/1192-universitair-medische-centra-cao-01-01-2026-tm-31-12-2027-v02062026.pdf?ext=.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| pdnt:all-codes | Codes (not printed): O*NET-SOC 29-1029.00 Dentists, All Other Specialists (no separate line for paediatric dentists); ISCO-08 2261 Dentists; PCS-ESE 311C; BRC 2014 1011 | 29-1029.00; 2261; 311C; 1011 | code | US-ONET-DOTH | 2026-12-19 |
| pdnt:us-def | United States: pediatric dentistry is an age-defined specialty that provides primary and comprehensive preventive and therapeutic oral health care for infants and children through adolescence, including those with special health care needs (definition adopted May 2018) | 2018 | year | US-NCRDSCB-SPEC | 2026-12-19 |
| pdnt:uk-heiw | United Kingdom (Wales): paediatric dentistry specialty training is a four-year programme in hospital and community settings; applicants usually have broad postgraduate experience, have completed the second year of dental core training or its equivalent, and are fully registered with the General Dental Council before starting; posts in Wales are filled by a local selection | 4; 2 | years; DCT year | UK-HEIW-PAED | 2026-12-19 |
| pdnt:uk-ext | England, financial year ending 2025: 56,143 episodes of tooth extraction in NHS hospitals for 0 to 19 year olds (+14 % on the year before), 33,976 of them with a primary diagnosis of tooth decay (+11 %); decay caused 86.5 % of the extractions in the 5 to 9 year age band; England rate 251 decay-related episodes per 100,000 people aged 0 to 19; cost 87.7 million for all extractions, 51.2 million for those due to decay; most episodes are likely under general anaesthetic | 56143; 14; 33976; 11; 86.5; 251; 87.7; 51.2 | episodes; %; episodes; %; %; per 100,000; GBP million; GBP million | UK-OHID-EXT2025 | 2026-12-19 |
| pdnt:us-cinc | United States, Cincinnati Children's Hospital Medical Center: pediatric dentistry residency of 24 months from 1 July, a hospital-based certificate, 7 new positions a year; stipends 70,768 in the first year and 73,090 in the second; applications through the national application service (PASS) by 1 September of the year before; second-year residents attend the academy's sedation course | 24; 7; 70768; 73090 | months; positions; USD a year; USD a year | US-AAPD-CINC | 2026-12-19 |
| pdnt:br-ebserh | Brazil, federal university hospitals (Ebserh), 2024 competition: dentist in paediatric dentistry (Cirurgião-Dentista -- Odontopediatria), 30 hours a week, 6,955.58 a month; requires a residency in paediatric dentistry or the specialist title; duties: see and advise children and adolescents, carry out dental procedures, diagnose, promote and coordinate prevention and community oral health, work in multidisciplinary teams | 30; 6955.58 | hours a week; BRL a month | BR-EBSERH-ED2024A | 2026-12-19 |
| pdnt:us-est-5 | United States, estimate: the fifth year after the dental degree is the third year after a two-year residency: the May 2025 median of dentists, all other specialists (224,990, stdent:us-bls) divided by the Dutch academic specialist's growth over five steps (12,676 / 10,032 = 1.2636, stmed:nl-ums) | 178060.88 | USD a year | NL-CAO-UMC-2026 | 2026-12-19 |
