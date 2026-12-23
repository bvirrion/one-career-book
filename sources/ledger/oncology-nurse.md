# Ledger --- oncology nurse (prefix `onco`), Book 4, written 2026-12-12

Facts printed in `parts/book4/careers/oncology-nurse.tex`. Shared rows cited from `nurse.md`,
`advanced-practice-nurse.md`, `emergency-nurse.md`, `critical-care-nurse.md`, `mental-health-nurse.md`,
`paramedic.md`, `occupational-therapist.md`, `study-nursing-midwifery.md`. Pages read on 2026-12-12; PDFs read
with `pdftotext` from the fetcher's saved copy.

## Sources

| key | source | URL |
|---|---|---|
| NL-NBG | Nationale Beroepengids (career guide publisher), ``Salaris Verpleegkundige in het Ziekenhuis'', updated 5 March 2025 | https://www.nationaleberoepengids.nl/salaris/verpleegkundige-in-het-ziekenhuis |
| IN-INC-PBD | Indian Nursing Council, ``Guidelines and minimum requirements to establish Post Basic Diploma speciality programmes'' | https://www.indiannursingcouncil.org/uploads/pdf/167776027121061572796400970f403f2.pdf |
| UK-MAC-CENSUS17 | Macmillan Cancer Support, Cancer workforce in England: a census of cancer, palliative and chemotherapy speciality nurses and support workers in England in 2017'' (census day 9 October 2017; a charity's census, no official count exists) | https://macmillan.org.uk/dfsmedia/1a6f23537f7f4519bb0cf14c45b2a629/6700-10061/cancer-workforce-in-england |
| NL-VUMC-LZ27 | Amsterdam UMC (Amstel Academie), Prijslijst Verpleegkundige Vervolgopleidingen 2027, Langdurige zorg'' | https://vumc.nl/home/prijslijst_vvo_langdurige-zorg_2027.htm |
| BR-COFEN-569 | Conselho Federal de Enfermagem, Resolução Cofen n° 569/2018, annex Regulamento técnico da atuação dos profissionais de enfermagem em quimioterapia antineoplásica'' (item 2 as amended after Recurso Especial 1.755.929-RJ; file dated 12 December 2019) | https://www.cofen.gov.br/wp-content/uploads/2018/02/Resolução-569-2018-ANEXO-REGULAMENTO-ATUAÇÃO-DE-ENFERMAGEM-EM-QUIMIOTERAPIA-ANTINEOPLÁSICA-ALTERADO-NO-ITEM-2.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| onco:all-codes | Codes: ISCO-08 2221 (nursing professionals); O*NET-SOC 29-1141.00 Registered Nurses (no separate code); ROME J1506 | 2221 | code | UK-MAC-CENSUS17 | 2026-12-12 |
| onco:uk-census | England, 9 October 2017: specialist cancer nurses, whole-time equivalents working in cancer (3,088 in the 2014 census) | 4020; 3088 | WTE | UK-MAC-CENSUS17 | 2026-12-12 |
| onco:uk-age | England 2017: specialist cancer nurses aged 50 or over 37 % (33 % in 2014); by age: under 30 4 %, 30--39 22 %, 40--49 37 %, 50--59 34 %, 60 and over 4 % | 37; 33; 4; 22; 37; 34; 4 | % | UK-MAC-CENSUS17 | 2026-12-12 |
| onco:uk-bands | England: specialist cancer nurse posts on band 7: 61 % in 2017 (67 % in 2014); on bands 5 and 6: 28 % (23 %) | 61; 67; 28; 23 | % | UK-MAC-CENSUS17 | 2026-12-12 |
| onco:uk-load | England 2017: new lung cancer patients per specialist nurse (WTE) between 62 and 203 depending on the area; vacancies for specialist chemotherapy nurses as high as 15 per 100 filled posts in some areas | 62; 203; 15 | patients per nurse; patients per nurse; vacancies per 100 posts | UK-MAC-CENSUS17 | 2026-12-12 |
| onco:nl-course | Netherlands, Amsterdam UMC 2027 prices (all EPAs, e-learning excluded): oncology nurse: clinical reasoning 750; care in the palliative phase 520; in the dying phase 470; diagnostics 1,150; treatment phase 3,465 (two differentiations included); aftercare and rehabilitation 775; basic oncology course 2,450; the rest after the basic course 4,680; extra differentiations 225 each (haematology 425); haemato-oncology module 1,925 | 750; 520; 470; 1150; 3465; 775; 2450; 4680; 225; 425; 1925 | EUR | NL-VUMC-LZ27 | 2026-12-12 |
| onco:nl-course-tot | Derived: basic course + rest = 2,450 + 4,680 (= the sum of the six parts) | 7130 | EUR | NL-VUMC-LZ27 | 2026-12-12 |
| onco:nl-diff | Same list: differentiations: digestive (MDL), urogenital, thorax and lung, head and neck, gynaecology, haematology, breast | 7 | differentiations | NL-VUMC-LZ27 | 2026-12-12 |
| onco:br-569 | Brazil, Cofen 569/2018 annex item 2: exclusive to the nurse (enfermeiro) in antineoplastic chemotherapy: plan, organise, supervise, carry out and evaluate nursing care, the service being of high complexity; write nursing protocols to prevent and treat side effects; nursing consultation; administer the chemotherapy according to the drug's pharmacokinetics and the protocol; access to implanted venous ports; educate patients and families | list | text | BR-COFEN-569 | 2026-12-12 |
| onco:br-tech | Same annex item 3: the nursing technician carries out nursing actions for patients on chemotherapy under the nurse's supervision and prescription | rule | text | BR-COFEN-569 | 2026-12-12 |
| onco:in-pbd | India, INC post basic diploma in oncology nursing: the teaching hospital must be a regional cancer centre or cancer hospital of at least 100 beds with medical and surgical oncology, chemotherapy, radiotherapy, palliative care and diagnostic facilities | 100 | beds | IN-INC-PBD | 2026-12-12 |
| onco:nl-est-0 | Estimate, Netherlands entry: hospital group 55 assumed (the career guide's group for an experienced specialised bachelor nurse such as the intensive-care nurse, nurse:nl-fwg45; no source places the oncology nurse), step 0 from 1 August 2026 = param:nl-fwg55 step 0 | 3903 | EUR a month | NL-NBG | 2026-12-12 |
| onco:nl-est-2-3 | Estimate, same group, step 3 = param:nl-fwg55 | 4444 | EUR a month | NL-NBG | 2026-12-12 |
| onco:nl-est-5 | Estimate, same group, step 5 = param:nl-fwg55 | 4824 | EUR a month | NL-NBG | 2026-12-12 |
| onco:nl-est-10 | Estimate, same group, step 10 = param:nl-fwg55 | 5313 | EUR a month | NL-NBG | 2026-12-12 |
| onco:br-569-bio | Brazil, Cofen 569/2018 annex item 1.2: aims include quality of nursing care for patients on antineoplastic chemotherapy in hospital and outpatient settings, the nursing consultation, and observance of basic biosafety requirements for nursing staff working with chemotherapy | rule | text | BR-COFEN-569 | 2026-12-12 |
