# Ledger --- clinician scientist (prefix `clsci`), Book 5, written 2026-12-18 (stint 14)

Facts printed in `parts/book5/careers/clinician-scientist.tex`. A doctor who combines patient care with research: the
pay table follows the academic doctor's usual posts (training posts, research year or research training, then the
specialist or clinical lecturer); research grants and contracts are in the text. Shared rows cited from
`study-medicine.md` (`stmed`), `medical-microbiologist.md` (`mmic`: the doctor's pay CSV pattern), `radiologist.md`
(`rad`: estimates), `general-practitioner.md` (`gp`) and `emergency-physician.md` (`em`). PDFs read with `pdftotext`
from the fetcher's saved copy; scratch copies deleted after reading. Not used: Imperial College and UCL integrated
academic training pages (403); a Groningen MD-PhD programme page (404); the NIGMS MSTP overview URL (404); press
articles on the French university part of pay (not a source); the BOE extract of the 2026 AES call (dates only).

## Sources

| key | source | URL |
|---|---|---|
| UK-BRIS-CATP | University of Bristol, Bristol Medical School, ``Clinical Academic Training Pathway'' | https://www.bristol.ac.uk/medical-school/clinical/pathway/ |
| UK-UCEA-2026 | UCEA, ``Clinical academic pay scales (England) from 1 April 2026 (updated August 2026)'' (the NHS 2016 resident doctors' and 2003 consultant pay scales; copy on the University of Sussex HR pages) | https://www.sussex.ac.uk/humanresources/documents/ucea-202026-27-20clinical-20academic-20salary-20scales-20(england)-20updated-20aug-202026-20--20final.pdf |
| FR-ARR-2023-EMOL | Arrêté du 29 juin 2023 modifiant l'arrêté du 8 juillet 2022 relatif aux émoluments, rémunérations ou indemnités des personnels médicaux, pharmaceutiques et odontologiques exerçant leurs fonctions dans les établissements publics (JORF 2 July 2023, texte 22), annexes I to XI, amounts at 1 July 2023 (copy hosted by the Fédération hospitalière de France) | https://emploi.fhf.fr/sites/default/files/2023-07/Arr%C3%AAt%C3%A9%20du%2029%20juin%202023%20modifiant%20l%27arr%C3%AAt%C3%A9%20du%208%20juillet%202022.pdf |
| NL-CAO-UMC-2026 | Cao umc 2026--2027 (1 January 2026 to 31 December 2027), version of 2 June 2026, annexes A to C (copy published by the FNV union) | https://www.fnv.nl/getmedia/85697937-beb4-427b-b9ba-510cdf78ddbc/1192-universitair-medische-centra-cao-01-01-2026-tm-31-12-2027-v02062026.pdf?ext=.pdf |
| NL-UM-AKO | Maastricht University, ``Master Arts-Klinisch Onderzoeker: toelatingseisen'', study year 2026--2027 | https://www.maastrichtuniversity.nl/file/toelatingseisenmasterarts-klinisch-onderzoeker2026-2027pdf |
| ES-MICIU-AES26 | Ministerio de Ciencia, Innovación y Universidades, ``El MICIU destina más de 45 millones de euros en ayudas y contratos para la investigación en salud'', 17 July 2026 (provisional resolutions of the 2026 Acción Estratégica en Salud) | https://www.ciencia.gob.es/Noticias/2026/julio/resoluciones-provisionales-convocatorias-Accion-Estrategica-Salud.html |
| US-NIGMS-MSTP | National Institute of General Medical Sciences, ``Institutional Dual-Degree Clinician-Scientist Training Program: MSTP'' | https://www.nigms.nih.gov/training/instpredoc/Pages/MSTP |
| US-NIGMS-LOOP22 | National Institute of General Medical Sciences, Feedback Loop, ``Increasing Diversity in NIGMS' Medical Scientist Training Program'', 11 October 2022 | https://nigms.nih.gov/loop/2022/10/increasing-diversity-in-nigms-medical-scientist-training-program |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| clsci:uk-iat | United Kingdom (Bristol, NIHR-funded clinical academic training pathway): specialised foundation programme 2 years with 20 % protected academic time; academic clinical fellowship 3 years (4 in primary care) with 25 % protected academic time; doctoral research training fellowship (PhD) funded by the Wellcome Trust, MRC, NIHR or charities; academic clinical lectureship 4 years, to completion of specialty training (CCT); intermediate or postdoctoral fellowship; senior lectureship at consultant level, the end of the training pathway | 2; 20; 3; 4; 25; 4 | years; %; years; years; %; years | UK-BRIS-CATP | 2026-12-18 |
| clsci:uk-n | United Kingdom (Bristol): about 120 resident doctors on academic clinical fellowships and clinical lectureships | 120 | doctors | UK-BRIS-CATP | 2026-12-18 |
| clsci:uk-prem | United Kingdom (England): flexible pay premium for academia, 2026, paid on top of the resident doctors' scale | 5614 | GBP a year | UK-UCEA-2026 | 2026-12-18 |
| clsci:fr-rech | France: interne in a research year (année recherche), gross emoluments a year, at 1 July 2023 | 25931.90 | EUR a year | FR-ARR-2023-EMOL | 2026-12-18 |
| clsci:fr-hu | France, hospital part only of the pay of hospital-university staff (their university salary is paid on top), a year at 1 July 2023: chef de clinique-assistant des hôpitaux 18,658.79 under 2 years, 21,728.46 from 2 years; maître de conférences-praticien hospitalier (MCU-PH) 34,689.71 to 50,451.46; professeur-praticien hospitalier (PU-PH) 40,304.21 to 60,930.45 | 18658.79; 21728.46; 34689.71-50451.46; 40304.21-60930.45 | EUR a year | FR-ARR-2023-EMOL | 2026-12-18 |
| clsci:fr-est-10 | France, estimate: no readable source gives the university part of a lecturer-hospital practitioner's pay; stand-in: the hospital practitioner's scale, step 2 (58,082.41, stmed:fr-ph) | 58082.41 | EUR a year | FR-ARR-2023-EMOL | 2026-12-18 |
| clsci:nl-hms | Netherlands university hospitals: professor-specialist scale (H/MS), a month, from 1 July 2026 12,531 to 15,393; times 12 payments: 150,372 to 184,716 a year (holiday allowance and year-end payment excluded) | 150372-184716 | EUR a year | NL-CAO-UMC-2026 | 2026-12-18 |
| clsci:nl-ako | Netherlands (Maastricht University): master Arts-Klinisch Onderzoeker (physician and clinical researcher), numerus fixus, at most 50 students a year chosen by competitive selection, 25 places reserved for students with an equivalent Maastricht bachelor's; graduates become a doctor (basisarts) and a clinical researcher | 50; 25 | places | NL-UM-AKO | 2026-12-18 |
| clsci:es-aes | Spain, 2026 health research calls (provisional resolutions, 17 July 2026): Río Hortega 76 contracts (4.9 million euros) for professionals who have finished specialist training, a research training plan while keeping clinical work in the specialty; Juan Rodés 25 contracts (6.1 million) for clinical staff with research experience in health research institutes, combining clinical work and research; Sara Borrell 38 (3.6 million) and Miguel Servet 25 (7.7 million) for researchers with an accredited record, with a consolidation aid towards a permanent post; 67 contracts (3.4 million) to cover part of the clinical work of investigators; 16 projects (13.8 million) of independent clinical research with medicines, not promoted by industry | 76; 25; 38; 25; 67 | contracts | ES-MICIU-AES26 | 2026-12-18 |
| clsci:us-mstp | United States: the Medical Scientist Training Program (NIGMS) funds institutional programmes leading to a combined clinical degree and a PhD (MD-PhD, DO-PhD), one programme per organisation; grants pay stipends, tuition and fees and training expenses including health insurance; trainees must be US citizens, non-citizen nationals or permanent residents; grants usually awarded for five years, renewable | 1; 5 | programme; years | US-NIGMS-MSTP | 2026-12-18 |
| clsci:us-mstp-n | United States: the MSTP has supported more than 14,000 clinician-scientist trainees since 1975; women rose from 36 % to 47 % of trainees between 2006 and 2020 | 14000; 36; 47 | trainees; %; % | US-NIGMS-LOOP22 | 2026-12-18 |
