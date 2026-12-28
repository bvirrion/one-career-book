# Ledger --- neonatal nurse (prefix `neon`), Book 4, written 2026-12-12

Facts printed in `parts/book4/careers/neonatal-nurse.tex`. Shared rows cited from `nurse.md`, `childrens-nurse.md`,
`critical-care-nurse.md`, `mental-health-nurse.md`, `physiotherapist.md`, `slt` / `occupational-therapist.md`,
`paramedic.md`, `study-nursing-midwifery.md`. Pages read on 2026-12-12; PDFs read with `pdftotext` from the
fetcher's saved copy.

## Sources

| key | source | URL |
|---|---|---|
| UK-SALFORD-NEO | University of Salford, single module ``Level 6 Emergency and Intensive Care of the Newborn'' (20 credits), entries February and September 2027 | https://www.salford.ac.uk/courses/single-module/emergency-and-intensive-care-of-the-newborn-level-6-20-credits |
| FR-CSP-NEO | Code de la santé publique, articles D6124-35 to D6124-63 (obstetrics, neonatology, neonatal resuscitation), extract published by the Ordre des sages-femmes, 29 October 2015 (copy hosted by the Ordre; Légifrance refuses automated reading) | https://www.ordre-sages-femmes.fr/wp-content/uploads/2015/11/organisation-et-fonctionnement-etablissement-sante-public.pdf |
| NL-VUMC-MK27 | Amsterdam UMC (Amstel Academie), ``Prijslijst Verpleegkundige Vervolgopleidingen 2027, Moeder \& kind'' | https://vumc.nl/home/prijslijst_vvo_moeder-kind_2027.htm |
| US-NCC-NIC | National Certification Corporation (NCC), ``Neonatal Intensive Care Nursing (RNC-NIC)'' exam detail page | https://www.nccwebsite.org/certification-exams/details/5/neonatal-intensive-care-nursing |
| UK-NCS-P-CHILDRENS-NURS | National Careers Service (UK Department for Education), job profile ``Childrens nurse'' | https://nationalcareers.service.gov.uk/job-profiles/childrens-nurse |
| ONET-29-1141 | O*NET OnLine, 29-1141.00 Registered Nurses | https://www.onetonline.org/link/summary/29-1141.00 |
| UK-NCS-P-MIDWIFE | National Careers Service (UK Department for Education), job profile ``Midwife'' | https://nationalcareers.service.gov.uk/job-profiles/midwife |
| UK-NJP-NURSING | NHS Employers, National job profiles: nursing (posts with their Agenda for Change bands) | https://www.nhsemployers.org/system/files/2026-07/national-profiles-nursing.pdf |
| UK-NHS-TCH | NHS Employers, NHS Terms and Conditions of Service Handbook (hours section 10, leave section 13, unsocial hours section 2) | https://www.nhsemployers.org/publications/tchandbook |
| UK-BAPM-STD22 | British Association of Perinatal Medicine, Service and Quality Standards for Provision of Neonatal Care in the UK (2022) | https://www.bapm.org/resources/service-and-quality-standards-for-provision-of-neonatal-care-in-the-uk |
| UK-BLISS-STATS | Bliss, Statistics about neonatal care | https://www.bliss.org.uk/research-campaigns/neonatal-care-statistics/statistics-about-neonatal-care |
| UK-BLISS-UNITS | Bliss, How does neonatal care work? | https://www.bliss.org.uk/parents/in-hospital/about-neonatal-care/how-does-neonatal-care-work |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| neon:all-codes | Codes: ISCO-08 2221 (nursing professionals); O*NET-SOC 29-1141.00 Registered Nurses (no separate code); ROME J1507 (puériculture) | 2221 | code | ONET-29-1141 | 2026-12-27 |
| neon:uk-tasks | England: neonatal units care for babies born premature or sick: intensive, high dependency, special and transitional care; nurses give drugs, set up drips, monitor and record, and support parents | list | text | UK-BAPM-STD22; UK-NCS-P-CHILDRENS-NURS | 2026-12-27 |
| neon:uk-where | UK: three levels of neonatal unit in hospitals; outreach nurses who support parents at home after discharge | 3 | levels | UK-BAPM-STD22; UK-BLISS-UNITS | 2026-12-27 |
| neon:uk-entry | UK: neonatal nursing is a specialism of registered nurses, children's nurses among them, and of midwives (intensive neonatal care) | rule | text | UK-NCS-P-CHILDRENS-NURS; UK-NCS-P-MIDWIFE | 2026-12-27 |
| neon:uk-train | UK: post-registration neonatal modules for registered nurses and midwives working on a neonatal unit, run by universities (example: Salford) | rule | text | UK-SALFORD-NEO | 2026-12-27 |
| neon:uk-band | UK: registered nurse band 5; standard NHS working week 37.5 hours, meal breaks excluded; higher rates for nights, evenings, weekends and public holidays where services run round the clock; 27 days of leave plus 8 public holidays on appointment | 5; 37.5; 27 | band; hours a week; days | UK-NJP-NURSING; UK-NHS-TCH | 2026-12-27 |
| neon:uk-moves | UK: ward manager, matron, advanced nurse practitioner, clinical nurse specialist or nurse consultant; teaching and research | list | text | UK-NCS-P-CHILDRENS-NURS | 2026-12-27 |
| neon:uk-births | UK: over 90,000 babies a year are cared for in neonatal units, around 1 in 7 babies born | 90000; 7 | babies; babies born per admission | UK-BLISS-STATS | 2026-12-27 |
| neon:uk-ratio | UK, nurse staffing for direct care: intensive care 1 nurse qualified in specialty to 1 baby, high dependency 1 to 2, special care at least 1 to 4, transitional care at least 1 to 4; in addition a shift coordinator on every shift | 1; 2; 4; 1 | babies per nurse; babies per nurse; babies per nurse; coordinator per shift | UK-BAPM-STD22 | 2026-12-27 |
| neon:uk-qis | UK: intensive care babies are nursed by nurses qualified in specialty (QIS); more stable high-dependency babies and special care babies may be cared for by other staff under the supervision of a nurse QIS; the number of nurses is worked out with the Neonatal Nursing Workforce Tool | rule | text | UK-BAPM-STD22 | 2026-12-27 |
| neon:uk-units | UK, three levels of unit: neonatal intensive care units (at least 100 very-low-birth-weight babies and 2,000 intensive care days a year); local neonatal units (at least 25 such babies and 500 intensive and high-dependency days a year); special care units (fewer) | 100; 2000; 25; 500; 1500 | babies a year; days a year; babies a year; days a year; g | UK-BAPM-STD22; UK-BLISS-UNITS | 2026-12-27 |
| neon:uk-salford | UK, University of Salford: level 6 module ``Emergency and Intensive Care of the Newborn'', 20 credits, one semester part time, entries February and September 2027; for NMC-registered nurses and midwives working on a neonatal intensive care unit, preferably with 12 months' post-registration experience; fee being updated | 6; 20; 1; 12 | level; credits; semester; months | UK-SALFORD-NEO | 2026-12-12 |
| neon:fr-csp | France (CSP D6124-56): in a neonatology unit without intensive care, at least one nurse specialised in puériculture or experienced in neonatology continuously present for six newborns; with neonatal intensive care, one for three, and a paediatrician present 24 hours a day; these nurses are assigned to the unit only | 6; 3 | newborns per nurse | FR-CSP-NEO | 2026-12-12 |
| neon:fr-rea | France (CSP D6124-61): in a neonatal resuscitation unit, every day of the year, 24 hours a day, at least one such nurse for two newborns in resuscitation and for three in intensive care | 2; 3 | newborns per nurse | FR-CSP-NEO | 2026-12-12 |
| neon:fr-beds | France (CSP D6124-50, -58): a neonatology unit has at least six beds (twelve to hold intensive-care beds); a resuscitation unit at least six resuscitation beds, in a hospital with at least nine neonatology beds of which three intensive | 6; 12; 6; 9; 3 | beds | FR-CSP-NEO | 2026-12-12 |
| neon:fr-parents | France (CSP D6124-54, -56): neonatal care and monitoring may be given in the mother's room to avoid separating mother and child; the unit organises the reception, information and support of parents, with a psychologist or psychiatrist if needed | rule | text | FR-CSP-NEO | 2026-12-12 |
| neon:nl-hc | Netherlands, Amsterdam UMC 2027 prices (all EPAs, CZO certificate included, e-learning excluded): high-care neonatology nurse: clinical reasoning 950; EPAs 1,225 + 525 + 1,280 + 700 | 950; 1225; 525; 1280; 700 | EUR | NL-VUMC-MK27 | 2026-12-12 |
| neon:nl-hc-tot | Derived: 950 + 1,225 + 525 + 1,280 + 700 | 4680 | EUR | NL-VUMC-MK27 | 2026-12-12 |
| neon:nl-ic | Same list, intensive-care neonatology nurse: clinical reasoning 950; EPAs 1,225 + 740 + 740 + 1,075 + 825 + 1,280 + 700 + 725 (the last: a newborn or child in the palliative or dying phase) | 950; 1225; 740; 740; 1075; 825; 1280; 700; 725 | EUR | NL-VUMC-MK27 | 2026-12-12 |
| neon:nl-ic-tot | Derived: sum of the intensive-care neonatology nurse's prices | 8260 | EUR | NL-VUMC-MK27 | 2026-12-12 |
| neon:nl-epa | Same list: EPAs include care of the vitally threatened newborn whose functions are observed, monitored and briefly supported; care when functions must be taken over; complex and highly complex care on the NICU; care of and assistance at the reception of the (vitally threatened) newborn from 24 weeks of pregnancy | 24 | weeks of pregnancy | NL-VUMC-MK27 | 2026-12-12 |
| neon:us-nic | US: RNC-NIC certification: active, unencumbered RN licence (US or Canada); 24 months of specialty experience with at least 2,000 hours (patient care, education, administration or research); employed in the specialty in the last 24 months; fee 325 (50 application + 275 testing); 3-hour exam of 175 items, 150 scored | 24; 2000; 325; 50; 275; 3; 175; 150 | months; hours; USD; USD; USD; hours; items; items | US-NCC-NIC | 2026-12-12 |
| neon:fr-transfer | France (CSP D6124-52, -53): the neonatology unit has a room for parents, a monitoring and care sector, a feeding sector, and a zone to prepare a newborn for transfer to a specialised unit, equipped with at least one neonatal ventilator | 1 | ventilator | FR-CSP-NEO | 2026-12-12 |
