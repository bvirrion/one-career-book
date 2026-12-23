# Book 5 progress --- Medicine (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOK_5.md`. Notes: `sources/notes/book5.md` (your log: sources refused, scale library, gaps,
datasets that would fill them, decisions). Entry `one_career_book_5_medicine.tex`; build `build/book5`.
Scaffold (main session, 2026-12-18): entry file, `parts/book5/book.tex` (no part yet), `frontmatter/book5-preface.tex`,
`images/book5/ai/PROMPTS.md`; the skeleton built 0/0/0, gates green.

## Step 0: shared study ledgers (partly done, stint 1)

Specialty selection data: UK competition ratios 2025, MIR places by specialty 2026, NRMP 2026 headline figures
are in `sources/notes/book5.md` ("Specialty selection data"); each specialty profile copies its own rows into its
ledger. Still to gather: France (CNG choice ranks), India (NEET-PG), Netherlands (Capaciteitsorgaan), Portugal by
specialty, NRMP per-specialty national table; school-level selectivity of medical schools (cut-offs) for stmed.

| ledger | prefix | status | rows |
|---|---|---|---|
| `sources/ledger/study-medicine.md` | stmed | done (pay scales of the ten countries, training posts to consultant; routes; places; named schools with selectivity, stint 2) | 77 |
| `sources/ledger/study-dentistry.md` | stdent | done (stint 15: routes, places and named schools with selectivity in the ten countries; UK dental pay scales, trainee scale and HMRC incomes; FR DREES self-employed income; US BLS medians of the six dental occupations; IN MDS seats per specialty) | 25 |
| `sources/ledger/study-pharmacy.md` | stpharm | done (stint 17: routes, places and named schools with selectivity in the ten countries; FR Ordre demography 2025 and the 2026 sixth-year DES; US BLS pharmacists (medians by industry, jobs by setting); UK MPharm, foundation year, NHS bands; SA SPLE; EU automatic recognition) | 22 |
| `sources/ledger/study-veterinary.md` | stvet | done (stint 19: routes, places and named schools with selectivity in the ten countries (ENV Alfort/Oniris, Utrecht, UCM, FMV-ULisboa, Unesp, VCI quota, UGM, KFU, Purdue/Texas A&M, Glasgow); NAVLE; BR law 5.517 and UFF residencies; US BLS veterinarians; ES and NL practice agreements with the vets' and assistants' pay) | 25 |

## Step 1: the 74 careers (slugs fixed here; prefixes registered when chosen)

**First contact and general medicine** (`\part` added with career 1)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | general practitioner | general-practitioner | gp | done (stint 2: named schools; search-copy rows replaced) | 9 | 43 | 6 (fr 5, es 10, pt 10, br 10, us 5, uk 10) |
| 2 | emergency physician | emergency-physician | em | done | 8 | 26 | 4 (es 10, in 10, br 10, us 5) |
| 3 | internal medicine physician | internal-medicine-physician | im | done | 7 | 23 | 4 (es 10, in 10, br 10, us 5) |
| 4 | geriatrician | geriatrician | geri | done (stint 3) | 8 | 25 | 4 (es 10, in 10, br 10, us 5) |
| 5 | palliative care physician | palliative-care-physician | palm | done (stint 3) | 8 | 19 | 4 (es 10, in 10, br 10, us 5) |
| 6 | occupational physician | occupational-physician | occp | done (stint 3) | 8 | 21 | 3 (es 10, br 10, us 5) |
| 7 | public health physician | public-health-physician | pubh | done (stint 3) | 8 | 15 | 3 (es 10, br 10, us 5) |
| 8 | sports medicine physician | sports-medicine-physician | spm | done (stint 4) | 9 | 23 | 4 (es 10, in 10, br 10, us 5) |
| 9 | rehabilitation physician | rehabilitation-physician | prm | done (stint 4) | 8 | 22 | 4 (es 10, in 10, br 10, us 5) |

**Medical specialties** (`\part` added with career 10)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 10 | cardiologist | cardiologist | card | done (stint 4; \part Medical specialties added) | 8 | 22 | 3 (es 10, in 10, br 10) |
| 11 | gastroenterologist | gastroenterologist | gast | done (stint 4) | 8 | 20 | 3 (es 10, in 10, br 10) |
| 12 | pulmonologist | pulmonologist | pulm | done (stint 5) | 9 | 23 | 3 (es 10, in 10, br 10) |
| 13 | nephrologist | nephrologist | neph | done (stint 5) | 8 | 19 | 4 (es 10, in 10, br 10, us 5) |
| 14 | endocrinologist | endocrinologist | endo | done (stint 5) | 8 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 15 | rheumatologist | rheumatologist | rheu | done (stint 5) | 8 | 20 | 4 (es 10, in 10, br 10, us 5) |
| 16 | allergist and immunologist | allergist-immunologist | algy | done (stint 6) | 8 | 15 | 4 (es 10, in 10, br 10, us 5) |
| 17 | infectious disease specialist | infectious-disease-specialist | idis | done (stint 6) | 8 | 13 | 4 (es 10, in 10, br 10, us 5) |
| 18 | haematologist | haematologist | haem | done (stint 6) | 9 | 15 | 3 (es 10, in 10, br 10) |
| 19 | medical oncologist | medical-oncologist | monc | done (stint 6) | 9 | 14 | 3 (es 10, in 10, br 10) |
| 20 | radiation oncologist | radiation-oncologist | ronc | done (stint 6) | 8 | 14 | 4 (es 10, in 10, br 10, us 5) |
| 21 | neurologist | neurologist | neur | done (stint 7) | 9 | 20 | 4 (es 10, in 10, br 10, us 5) |
| 22 | dermatologist | dermatologist | derm | done (stint 7) | 8 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 23 | paediatrician | paediatrician | paed | done (stint 7) | 8 | 19 | 4 (es 10, in 10, br 10, us 5) |
| 24 | neonatologist | neonatologist | neonat | done (stint 7) | 7 | 13 | 4 (es 10, in 10, br 10, us 10) |
| 25 | clinical geneticist | clinical-geneticist | cgen | done (stint 8; first chapter with the floated pay table) | 8 | 14 | 5 (es 10, in 10, br 10, us 5, us 10) |
| 26 | psychiatrist | psychiatrist | psy | done (stint 8; its ledger holds the psychiatry trunk for 27-29) | 8 | 21 | 4 (es 10, in 10, br 10, us 5) |
| 27 | child and adolescent psychiatrist | child-and-adolescent-psychiatrist | cap | done (stint 8) | 8 | 10 | 5 (es 10, in 10, br 10, us 5, us 10) |
| 28 | addiction psychiatrist | addiction-psychiatrist | adpsy | done (stint 8) | 7 | 9 | 5 (es 10, in 10, br 10, us 5, us 10) |
| 29 | forensic psychiatrist | forensic-psychiatrist | fpsy | done (stint 8) | 7 | 7 | 5 (es 10, in 10, br 10, us 5, us 10) |

**Surgery and acute care**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 30 | anaesthetist | anaesthetist | anae | done (stint 9; \part Surgery and acute care added) | 8 | 25 | 4 (es 10, in 10, br 10, us 5) |
| 31 | intensive care physician | intensive-care-physician | icm | done (stint 9) | 8 | 15 | 3 (es 10, in 10, br 10) |
| 32 | general surgeon | general-surgeon | gsur | done (stint 9; its ledger holds the surgical rows: US surgeons all other, UK core surgical ratio, FR self-employed surgeons, AIIMS MCh, US duty hours, NIOSH sharps) | 8 | 26 | 4 (es 10, in 10, br 10, us 5) |
| 33 | orthopaedic surgeon | orthopaedic-surgeon | orth | done (stint 9) | 8 | 19 | 4 (es 10, in 10, br 10, us 5) |
| 34 | neurosurgeon | neurosurgeon | nsur | done (stint 10) | 8 | 17 | 3 (es 10, in 10, br 10) |
| 35 | cardiothoracic surgeon | cardiothoracic-surgeon | ctsur | done (stint 10) | 8 | 17 | 3 (es 10, in 10, br 10) |
| 36 | vascular surgeon | vascular-surgeon | vsur | done (stint 10) | 8 | 14 | 4 (es 10, in 10, br 10, us 5) |
| 37 | plastic surgeon | plastic-surgeon | psur | done (stint 10) | 8 | 16 | 3 (es 10, in 10, br 10) |
| 38 | paediatric surgeon | paediatric-surgeon | pedsur | done (stint 11) | 8 | 18 | 3 (es 10, in 10, br 10) |
| 39 | urologist | urologist | uro | done (stint 11; US 10 = physicians, all other, where O*NET files urologists) | 8 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 40 | ear, nose and throat surgeon | ent-surgeon | ent | done (stint 11; US 10 = surgeons, all other, no own occupation) | 8 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 41 | ophthalmologist | ophthalmologist | ophth | done (stint 11) | 7 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 42 | obstetrician and gynaecologist | obstetrician-gynaecologist | obg | done (stint 11) | 8 | 17 | 4 (es 10, in 10, br 10, us 5) |
| 43 | oral and maxillofacial surgeon | oral-maxillofacial-surgeon | omfs | done (stint 12; three routes: medical, dental, both) | 8 | 27 | 6 (es 10, in 0, in 2-3, in 10, br 10, us 5) |
| 44 | transplant surgeon | transplant-surgeon | txs | done (stint 12; field after general surgery, urology or cardiothoracic surgery) | 7 | 10 | 3 (es 10, in 10, br 10, via gsur rows) |
| 45 | trauma surgeon | trauma-surgeon | trsur | done (stint 12; general surgery + differentiation, US surgical critical care, India MS, Brazil 1-year programme) | 7 | 5 | 3 (es 10, in 10, br 10, via gsur rows) |

**Diagnostics**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 46 | radiologist | radiologist | rad | done (stint 12; opens the Diagnostics part) | 7 | 23 | 4 (es 10, in 10, br 10, us 5) |
| 47 | interventional radiologist | interventional-radiologist | ir | done (stint 12; radiology sub-specialty, US residency) | 7 | 4 | 3 (es 10, in 10, br 10, via rad rows) |
| 48 | nuclear medicine physician | nuclear-medicine-physician | nucm | done (stint 13; own specialty in FR/ES/BR/IN/US, part of radiology in UK/NL/SA; US 10 = radiologists, O*NET filing) | 8 | 12 | 4 (es 10, in 10, br 10, us 5) |
| 49 | pathologist | pathologist | path | done (stint 13; US 10 = pathologists' BLS median 312,400) | 7 | 20 | 4 (es 10, in 10, br 10, us 5) |
| 50 | forensic pathologist | forensic-pathologist | fpat | done (stint 13, 7 pp after a bullet cut; three routes: pathology + fellowship (US, UK), legal medicine specialty (FR, ES, PT, IN, ID), public examination (BR, Piauí police); US 10 = pathologists' median) | 7 | 15 | 6 (es 10, in 10, br 2-3, br 5, br 10, us 5) |
| 51 | medical microbiologist | medical-microbiologist | mmic | done (stint 13; doctor's route in the pay table, the pathologist's figures; scientist's route in text: Spain residency open to pharmacy/biology/chemistry, France DES via the pharmacy internship, UK STP + AfC bands (medphys rows), US CPEP + BLS microbiologists 87,990) | 7 | 12 | 4 (es 10, in 10, br 10, us 5) |
| 52 | clinical biochemist | clinical-biochemist | cbio | done (stint 14; doctor's pay table except NL, where the four cells are E: the university hospitals' clinical-scientist scales 10M/13 (medphys:nl-umc) as stand-in, no clinical-chemist scale found; scientists in text: Spain FIR/BIR/QIR, UK STP + AfC, US ComACC/ABCC + BLS biochemists 127,410; Spain merged Análisis Clínicos + Bioquímica Clínica into Laboratorio Clínico, RD 101/2025, draft programme Nov 2026) | 7 | 22 | 8 (nl 0, nl 2-3, nl 5, nl 10, es 10, in 10, br 10, us 5) |

**Medicine beyond the clinic**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 53 | clinician scientist | clinician-scientist | clsci | done (stint 14; \part Medicine beyond the clinic added; academic doctor's posts: FR année recherche, NL AIOS/UMS, UK FY1/ACF/ST3/ST7, US PGY 1/3/5 then all-physicians median (O); research contracts in text: ES AES 2026 (Río Hortega 76, Juan Rodés 25...), US MSTP, Maastricht A-KO 50; 6 pp: sources thin, not padded) | 6 | 11 | 4 (fr 10, es 10, in 10, br 10) |
| 54 | pharmaceutical physician | pharmaceutical-physician | pharmp | done (stint 14; doctor's first posts, then at 5 and 10 years the US FDA Title 21 physician bands C and D = GS-14/GS-15 step 1, DC locality, base (S); elsewhere the public hospital doctor's pay as a stand-in (E); UK PMST 4 years, FPM Diploma, Federation >1,200 UK; ES Farmacología Clínica 24 places; UK clinical pharmacology ST4 16/8; no employer named) | 7 | 25 | 18 (5 and 10 in every country but the US) |
| 55 | medical director | medical-director | mdir | done (stint 15; pay table = the doctor's route (internal medicine's cells, US 10 = all physicians' median O); management posts in the text: ES jefe de sección 61,048 / servicio 69,236, FR chef de service 200 and chef de pôle 400 a month + 4,800, IN CHS levels 10-14 (SAG 144,200-218,200), SA supervision allowance 3,000/5,000, UK trust medical directors mean basic 153,892 (DHSC evidence to the SSRB), US BLS medical and health services managers 123,860; no NL, PT, BR, ID post scale found) | 7 | 12 | 4 (es 10, br 10, in 10, us 5) |

**Dentistry**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 56 | dentist | dentist | dent | done (stint 15; \part{Dentistry} added before it; pay = salaried posts (UK DFT + band A, ES Balearic primary-care dentist, BR Ebserh, IN Delhi dental JR level 10, ID III/b, SA resident, US VA then BLS general dentists O), FR INSEE floor then DREES self-employed income (O, total), NL CBS group 1011 E, PT Spain x PT/ES ratio E; self-employed incomes (UK HMRC owners/associates, FR DREES, US p10-p90) in the text) | 8 | 43 | 25 (fr 0/2-3/5, nl all, es 5/10, pt all, br 5/10, in 2-3/5/10, sa 5/10, us 2-3/5, uk 2-3/5/10) |
| 57 | orthodontist | orthodontist | ortd | done (stint 16; FR DES ODF interne years, E at 5, DREES all-dentist income (O) at 10; NL 4-year programme (ACTA, UMCG, Radboudumc); UK HEIW 3+2 years; SA SBO 3 years; US UCSF salary then BLS orthodontists 289,140; 12 shared stdent rows written with it) | 7 | 14 | 17 (fr 5, nl all, es 5/10, pt all, br 5/10, in 0/2-3/10, us 5) |
| 58 | oral surgeon | oral-surgeon | orsg | done (stint 16; GDC curriculum scope; UK 3-4 years, national recruitment 2027; FR DES chirurgie orale; BR/IN/SA/US the omfs cells; US BLS oral and maxillofacial surgeons) | 7 | 6 | 16 (fr 5, nl all, es 5/10, pt all, br 10, in 0/2-3/10, us 5) |
| 59 | paediatric dentist | paediatric-dentist | pdnt | done (stint 16; no specialty in FR, NL, ES; UK HEIW 4 years; US Cincinnati Children's 24 months 70,768/73,090 then BLS all other specialists 224,990; England child extractions FY2025) | 6 | 7 | 19 (fr 0/2-3/5, nl all, es 5/10, pt all, br 5/10, in 0/2-3/10, us 5) |
| 60 | periodontist | periodontist | perio | done (stint 16; GDC curriculum 3 years; UK consultants via restorative dentistry (HEIW, 5 years); US UCSF 36 months, Ohio State stipend 17,382; BLS all other specialists) | 6 | 9 | 19 (fr 0/2-3/5, nl all, es 5/10, pt all, br 5/10, in 0/2-3/10, us 5) |
| 61 | endodontist | endodontist | endd | done (stint 16; GDC curriculum 3 years; US UCSF 24 months, 3 residents; SA endo trained during a master's; BLS all other specialists) | 6 | 7 | 19 (fr 0/2-3/5, nl all, es 5/10, pt all, br 5/10, in 0/2-3/10, us 5) |
| 62 | prosthodontist | prosthodontist | prsd | done (stint 16; O*NET 29-1024 work context; GDC curriculum 3 years, 20 % of UK adults with a non-functional dentition; US UCSF 36 months then BLS prosthodontists 311,180; no SA scarcity allowance) | 6 | 8 | 19 (fr 0/2-3/5, nl all, es 5/10, pt all, br 5/10, in 0/2-3/10, us 5) |

**Pharmacy**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 63 | community pharmacist | community-pharmacist | cphar | done (stint 17; NL cao Apothekers in Dienstverband 2025-27 scale (A); ES XXV convenio oficinas de farmacia 2026 tables, no seniority step; PT ANF-SNF agreement minima by category (Madeira copies of the BTE text); FR INSEE BTS 344D bands + INSEE Première 2036 owners' income in text; US BLS p10 -> pharmacies median; UK ASHE 2251 percentiles; BR/IN/ID/SA public stand-ins (Ebserh, AIIMS level 5, III/b, health jobs pharmacist column); BR pay-floor bill in text) | 8 | 41 | 24 (fr all, es 2-3/5/10, pt 5/10, br 2-3/5/10, in 2-3/5/10, sa 5/10, us 0/2-3/5, uk all) |
| 64 | hospital pharmacist | hospital-pharmacist | hphar | done (stint 17; FR interne then the PH grid (covers pharmacists, FR-ARR-2023-EMOL), DES 2+1-2+1 years (Paris-Saclay page); ES IB-Salut resident table covers pharmacists, then FEA; FIR 377 places 2027 (BOE-A-2026-17429), 4 years and 3-5 guards a month (Alicante guide, deleted after reading: names tutors); NL cao Ziekenhuizen table 4 covers hospital pharmacists in training (image, amounts unread: UMC 11a stands in), then CBS group 1011 (E, likely high); PT Spain x 0.9105; UK AfC band 6 then band 7; US BLS hospitals median 157,290; BR/IN/ID/SA public scales (IN senior pharmacist level 6)) | 7 | 27 | 23 (fr 5/10, nl all, es 10, pt all, br 2-3/5/10, in 2-3/5/10, sa 5/10, us 0/2-3/5, uk 10) |
| 65 | industrial pharmacist | industrial-pharmacist | indph | done (stint 18; ES state chemical-industry agreement 2026 (covers pharmaceutical firms; group 6 graduate minimum, group 7 at 10 assumed), PT APIFARMA minima x 14 (trainee specialist technician, specialist technician, head of department at 10 assumed); FR, NL, UK, US all-pharmacist or scientist statistics as stand-ins; BR/IN/ID/SA public pharmacist scales; ES technical director rules (RD 824/2010), FR industry track of the sixth year; no employer named) | 7 | 21 | 28 (fr all, nl all, es 10, pt 2-3/5/10, br 2-3/5/10, in 2-3/5/10, sa 5/10, us all, uk all) |
| 66 | regulatory affairs specialist | regulatory-affairs-specialist | regaf | done (stint 18; regulators' scales: BR regulatory agencies' subsídio from April 2026 (S), ID BPOM civil-service III/b (S), US FDA GS ladder in the DC locality (E, one grade a year assumed); ES/PT industry minima as for 65; UK ASHE 2482 and NL CBS 0711 percentiles; FR/IN/SA pharmacist stand-ins; routes for non-pharmacists shown (OPM 0696, Lei 10.871, BPOM 2024 qualifications); Paris-Saclay M2 ARIS 18 places, Nirma M.Pharm RA 15 of 60 seats, ES Farmacéuticos Titulares 85 places) | 6 | 29 | 25 (fr all, nl all, es 10, pt 2-3/5/10, in 2-3/5/10, sa 5/10, us all, uk all) |
| 67 | clinical pharmacist | clinical-pharmacist | clph | done (stint 18; a role within hospital pharmacy in the countries read, said in print; pay = the hospital pharmacist's cells except the US entry (VA Ann Arbor PGY-1 stipend 54,263, S) and UK 5/10 (band 7, band 8a assumed, E); BCPS via O*NET; CFF Res. 585/2013 clinical duties for BR; no Indian Pharm.D source readable) | 7 | 7 | 23 (fr 5/10, nl all, es 10, pt all, br 2-3/5/10, in 2-3/5/10, sa 5/10, us 2-3/5, uk 5/10) |

**Veterinary science**

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 68 | veterinary nurse | veterinary-nurse | vnur | done (stint 19) | 6 + part page | 40 | 23 (fr 4, nl 3, pt 4, id 4, sa 4, us 3, uk 1) |
| 69 | small-animal veterinarian | small-animal-veterinarian | savet | done (stint 19) | 6 | 35 | 24 (fr 4, nl 3, pt 4, br 4, sa 4, us 3, uk 2) |
| 70 | farm-animal veterinarian | farm-animal-veterinarian | favet | done (stint 19; pay inputs = savet's, no farm-vet source) | 6 | 5 | 24 (as 69) |
| 71 | equine veterinarian | equine-veterinarian | eqvet | done (stint 19, short chapter; pay inputs = savet's) | 4 | 2 | 24 (as 69) |
| 72 | veterinary public health officer | veterinary-public-health-officer | vphoff | done (stint 20) | 6 | 29 | 21 (nl 4, es 4, pt 4, br 3, sa 4, uk 2) |
| 73 | veterinary surgeon specialist | veterinary-surgeon-specialist | vsspec | done (stint 20; pay = savet's inputs except BR entry and NL 5/10, said in print) | 5 | 7 | 22 (fr 4, nl 2, pt 4, br 3, sa 4, us 3, uk 2) |
| 74 | zoo and wildlife veterinarian | zoo-and-wildlife-veterinarian | zwvet | done (stint 20, short chapter; pay = savet's inputs, said in print) | 4 | 3 | 24 (as 69) |

## Step 2: the whole book

### Step 2 done (stint 21, 2026-12-19)

1. **NRMP removed (user ruling 2026-12-18).** 15 `*:us-match` rows and their `US-NRMP-*` source rows deleted from the
   ledgers of careers 1-4, 10-13, 15, 17, 18, 23, 24, 26, 28; every sentence and table cell using them rewritten in 18
   chapters (those 15 plus medical oncologist, intensive care physician and forensic psychiatrist, which cited
   haem/pulm/psy rows). Replacement: ACGME Data Resource Book 2024-2025 (Tables A.4 and C.6: programmes and residents
   or fellows in training by specialty), source `US-ACGME-DRB2425` and 16 rows `stmed:us-gme-*` in
   `study-medicine.md`. Counts of programmes and trainees, not fill rates: the text says so where it compared
   competition. NRMP figures also struck from `sources/notes/book5.md`. "the Match" stays in route tables as a plain
   mention, no figure. `grep -rni "nrmp\|national resident matching" sources/ledger parts/book5 figdata data`: empty.
2. **Pay tables floated in chapters 1-24** (measure box, then `figure[!htb]` + `datedfloat`; every `\Needspace`
   before "Pay by experience" removed).
3. **Ch. 51 medical microbiologist:** the France (`mmic:fr-des`) and Indonesia (`mmic:id-ppds`) rows restored to the
   selectivity table, which now floats (`figure[!htb]` + `datedfloat`).
4. **Page look after the floats** (130 dpi): the pay-table page and the page before it in each of chapters 1-24, the
   ch. 51 pages, and the pages of the NRMP-edited chapters. No stranded heading. Gaps of 5-8 lines left where a heading
   plus measure box could not fit. Three part-empty pages fixed: the selectivity tables of ch. 19 (medical oncologist),
   21 (neurologist) and 24 (neonatologist) are now `figure[!htb]` + `datedfloat` placed right after the "How selective"
   heading, with `\FloatBarrier` before "Pay by experience"; ch. 51 the same (its table had left the lower third of
   PDF p. 422 empty).

### Step 2 done (stint 22, 2026-12-19)

1. **Cross-references.** A script (scratchpad `book5/s22/crefs.py`) matched the 74 titles (plurals, variants such as
   internist, intensivist, ENT surgeon, obstetrician, maxillofacial surgeon) in every chapter, outside tables, TikZ,
   captions, headings and comments, and added `(\cref{ch:<slug>})` after the first mention of each other Book 5 career
   in each section where none was there: 197 added (565 -> 682 `\cref{ch:` in the chapters). Mentions left in prose on
   purpose: statistics and pay proxies about an occupation group (``92 % of neurologists'', ``the median of all
   pathologists'', ``CBS group of doctors, dentists...'', ``general internists'', the dental specialists' BLS medians,
   counts of dentists on UK lists), the career itself under a shorter name (``the psychiatrist'' in 27-29), the Royal
   College of Radiologists, and the veterinary radiologists, internists and anaesthetists of ch. 73. Hand fixes: grouped
   items ``Vascular and transplant surgeons'' (ch. 35) and ``Vascular, transplant and trauma surgeons'' (ch. 32) cite
   all their chapters; geriatrician ``psychiatrist (old-age psychiatry, \cref)''; GP's ``Pharmacist (in this book)''
   became ``Community pharmacist (\cref)''; the now redundant ``(in this book)'' / ``in the Dentistry part of this
   book'' dropped where the item carries crefs. Other books' careers stay in prose. Build 572 pp, 0 undefined.
2. **Preface** checked against the book: says 74 careers and the eight parts in the book's order and names; adds the
   medical conventions (experience counted from the first paid post after the qualifying degree, so early points are
   training posts; self-employed incomes in the text beside the salaried table, as the measure box says; a specialty
   not recognised in a country takes its parent career's pay, said in the profile; the medical degree described once,
   with the general practitioner). check_prose OK.
3. **Page gaps, one sweep.** Scratchpad `book5/s22/scan.sh` (pdftoppm at 24 dpi, blank tail of the body per page,
   chapter last pages and part pages skipped). Before: 10 pages 26-49 % blank (PDF 52, 79, 109, 112, 114, 163, 172,
   189, 355, 531). Fixed in Book 5's own files only: route tables floated (`figure[!htb]` + `datedfloat`,
   `\FloatBarrier` before ``How selective'') in 12, 18, 19, 21, 67 (in 18, 19, 21 the table stands before the route
   diagram; in 67 diagram, table, then ``Moving between countries''); ``Who does this job'' moved after ``A working
   day'' in 8 and 12; the map of moves placed after the first two paragraphs of ``Where it leads'' in 4 and 11; ch. 42
   selectivity table floated right after its heading and ``Moving between countries'' moved above the route diagram.
   At-a-glance boxes that split onto page 2 with one or two lines (5, 8, 12, 13): opener image 0.72 -> 0.66
   linewidth (0.62 in 12). The Big Five pages flagged by stints 14-18 now show no gap. After: no page other than a
   chapter's last page or a part page is more than about 25 % blank (22 pages at 20-25 %, mostly chapter openers'
   second page; left). No data row cut; onecareer.sty untouched. Pages looked at, 130 dpi: PDF 52-53, 78-80, 109-114,
   163-164, 170-172, 187-188, 352-354, 528-529. One doubled parenthesis fixed (trauma surgeon, ``emergency physicians
   (after a preparatory year of surgery, \cref)'').

### Step 2 done (stint 23, 2026-12-19): Step 3 findings fixed

All 57 findings of `sources/notes/book5-step3-findings.md` handled; the status of each is at the end of that file
(section ``Stint 23''). In short:
- **Data:** ch55 Brazil 2-3 cell (Ebserh specialist -> resident's grant, as every other country's 2-3 point; E list of
  the measure box corrected); UK 5-year point = ST4 (\gbp{67998}, year 6 under the convention) in ch8, and the same
  fix in ch22, 23, 24 (were ST3); ch7 UK training pay now the 2026 ST1 figure (stmed:uk-fy); ch51 consultant
  scientist bands given per field (8a-8d clinical biochemistry, cbio:uk-sci; 8c-9 medical physics,
  medphys:uk-ccs); ch6 Spain "70 % of the training time (31 months)" (the source's base is not 48 months) and the
  O*NET outdoor item read as 71 % at least once a year (29 % never); ch15 ratio 6.03 (199/33); ch4 country lists made
  to agree (NL, BR, SA, UK, US after internal medicine). Not defects: 10.3 % twice (stpharm:fr-demo has both), MIR
  126 places twice (CSIF list), the ch51 glance (already names France), Spain/France 5-year cells under the
  convention (prose reworded "until the end of the fifth year" in ch17-20).
- **Structure:** ch8 and ch12 back to the template order; ch8's page gap closed by tighter wording of 8.1, ch12 has
  none. Ch71 gains ``How selective it is, and where to train''.
- **Floats:** pay table after its measure box in all 74 chapters (10 chapters, 25-34, had it before); ch24, ch71
  `\FloatBarrier` before ``Working conditions''; ch74's pay table moved from 74.3 into 74.6. Maps of moves after two
  paragraphs of ``Where it leads'' in ch15, 16, 17. Opener images narrower in ch6 (0.62), 17, 20, 33 (0.60), 71
  (0.62), 74 (0.58).
- **Labels and text:** `\hyphenation{Chapter Chapters}` and `\emergencystretch` 1.5em in the entry file; 82
  ``Book~N''; four `\cref{a,b}` pairs; ``(Book~12)'' for the forensic psychologist and university lecturer; diagram
  labels in ch2, 4, 53, 58, 59-62; Brazil rows of ch64/67; currencies in ch55; broken ``pay lasts'' sentences in
  ch12-16; 123,700 in ch1.
- **Left:** the grey ``all adults 100'' label of `\omReasoningChart` (shared macro, by design for means within 12
  points of 100; ch33, 56, 58, 63-65); four pages 21-24 % blank (optional, r3.11). Pay charts that sit at the top of
  the page after the ``Working conditions'' heading (ch44, 46, 47, 50-52, 54, 57, 58, 61, 67, 70, 73: ordinary float
  placement, not flagged by the readers) are left.

### Step 2 done (stint 24, 2026-12-19): second-look findings fixed

All second-look findings of readers q1-q4 handled; the status of each is at the end of
`sources/notes/book5-step3-findings.md` (section ``Stint 24''). In short:
- **Floats:** `\FloatBarrier` before ``Working conditions'' in ch58, 61, 67 (pay chart no longer splits 58.7, 61.7,
  67.7); ch68 pay table and chart moved after the ``Agreements.'' paragraph, then `\FloatBarrier`; ch65 selection
  table right after the 65.5 heading, `\FloatBarrier` before 65.6; ch35 map placed after ``Senior posts'' (PDF 300 gap
  gone); ch42 ``The medical degree'' fits in two lines (no stranded ``entry.'').
- **Heading:** ``How selective it is, and where to study'' in all 74 chapters (nine had ``where to train'').
- **Text:** ch35 sentence (``the last two years: 18 months ...''); ch26 liaison kept as one of England's seven
  specialties in both places (psy:uk-hc; psy:uk-gen); ch65 France: 4,126 pharmacists, the four function counts
  (sum 4,861) said to be counted by function and to add up to more than the head-count (indph:fr-b gives no reason,
  none printed); ch73 measure box says the Dutch 10-year cell is the middle of the open group-13 scale, an estimate;
  ``given in the text'' in ch55, 56, 63; ch15 NL cell ``3 years, then no figure found''.
- **Book numbers:** biomedical scientist (Book~4) in ch25; forensic psychologist (Book~12) in ch29; clinical
  psychologist (Book~12) in ch26 and ch28. Check script (scratchpad `book5/s24/bookcheck.py`): 85 mentions, 0
  mismatches; three generic groups skipped (ch63, 65, 66).
- **Captions and labels:** ch10 caption matches the image; ch59, 61, 63 captions and ch55 related careers reworded
  (no lone last word, no ``organisa-tion''); ch4 ``3--6 months'' label on two lines at pos 0.6, clear of the arrows.
- **Left (optional):** ch42 ``Moving between countries'' order (stint 22 page fill); borderline 21-24 % pages (391,
  437, 451, 492, 555): no trivial fix; the shared-macro ``all adults 100'' label (stint 23).

### Step 2 still to do

Nothing: Step 3 (four page readers), its fixes (stint 23) and the second-look fixes (stint 24) are done; PDF copied to draft/. Close by the main session.

## Last build
2026-12-19 stint 24 (second-look findings fixed): 568 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,913 rows), 74 careers; scan.sh: no page other than a chapter's last page or a part page 25 % blank or more (17 pages at 18-22 %; PDF 300 and 513 gone from the list); no "??" or "Chap-" in the PDF text; PDF copied to draft/. Pages looked at, 130 dpi, one by one: PDF 16-21, 53-54, 95-96, 139-140, 222-223, 230-231, 245-246, 252-253, 297-298, 300-302, 352-356, 446-449, 454-455, 469-473, 484-485, 487-490, 501-503, 508-509, 513-517, 528-532, 536-539, 542-543, 547-548, 552-553, 557-558, 562-564, 567-568.
2026-12-19 stint 23 (Step 3 findings fixed): 568 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,913 rows), 74 careers; every "How it is measured" box precedes its pay table (74/74); scan.sh: no page other than a chapter's last page or a part page 25 % blank or more (19 pages at 19-24 %); no "??", "Chap-" or "(another book)" in the PDF text; PDF copied to draft/. Pages looked at (75 dpi pairs, 110-130 dpi crops for diagrams): ch2 route diagram, ch4 pp. 48-49 and map, ch6 pp. 62-63 and 67-68, ch8 pp. 78-81, ch12 pp. 112-113, ch15-17 maps, ch17/20/33/71/74 openers, ch24 pp. 212-213, the pay pages of ch25-34, ch53 route, ch55 pay, ch58 and 59/62 maps, ch71 pp. 552-553, ch74 pp. 567-568.
2026-12-19 stint 22 (Step 2: 197 crefs, preface, page-gap sweep): 568 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,913 rows), 74 careers; no page other than a chapter's last page or a part page more than about 25 % blank (scan.sh); pages looked at 130 dpi: PDF 52-53, 78-80, 109-114, 163-164, 170-172, 187-188, 352-354, 528-529.
2026-12-19 stint 21 (Step 2: NRMP removed, pay tables of 1-24 floated, ch. 51 rows restored, selectivity tables of 19, 21, 24, 51 floated): 572 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,913 rows), 74 careers; pages looked at: pay-table pages and the page before in ch. 1-24 (PDF 26-28, 35-36, 43-44, 50-52, 58-59, 67, 74-75, 83, 89-91, 99-100, 107-109, 116-117, 124-125, 132-133, 140-142, 148-150, 156-158, 165-166, 172-175, 182-183, 189-192, 199-200, 207-208, 214-216), ch. 51 pp. 421-423; fill checked by pdftotext on 229-230, 245-246, 252-253, 268-269 (0.82-0.91).
2026-12-19 stint 20, after career 74: 572 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,912 rows), 74 careers (Step 1 complete), AI stubs 3 (veterinary-public-health-officer-plant-inspection, veterinary-surgeon-specialist-referral-theatre, zoo-and-wildlife-veterinarian-cheetah-check); ch. 72 PDF pp 558-563 (printed 538-543), ch. 73 pp 564-568 (544-548), ch. 74 pp 569-572 (549-552); every page of 72-74 looked at, pay-table pages included (ch. 72 route diagram moved above the route table and the map tightened to close gaps; ch. 74 pay table floated earlier and two lines shortened so the chapter ends on 4 pages); pages of 69-71 touched by the new crefs re-checked. Prefixes vphoff, vsspec, zwvet registered.
2026-12-19 stint 19, after career 71: 556 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,873 rows), 71 careers, AI stubs 4 (veterinary-nurse-recovery-ward, small-animal-veterinarian-consultation, farm-animal-veterinarian-dairy-herd, equine-veterinarian-stable-yard); Veterinary science part at PDF p. 535; ch. 68 pp 536-541, ch. 69 pp 542-547, ch. 70 pp 548-552, ch. 71 pp 553-556; every page looked at, pay-table pages included. Prefixes savet, favet, eqvet registered.
2026-12-19 stint 19, after career 68: 541 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,831 rows), 68 careers, AI stub 1 (veterinary-nurse-recovery-ward); \part{Veterinary science} at PDF p. 535, chapter 68 at PDF pp 536-541 (printed 517-522); every page looked at, pay-table page included ("Moving between countries" and the route table moved above the route diagram to fill a half-empty page; the lower fifth of p. 521 and the lower quarter of p. 522 blank). Prefixes stvet, vnur registered.
2026-12-19 stint 18, after career 67: 533 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,766 rows), 67 careers, AI stubs 3 (industrial-pharmacist-tablet-line, regulatory-affairs-specialist-dossier-review, clinical-pharmacist-ward-round); chapter 65 at PDF pp 514-520 (printed 496-502), 66 at pp 521-526 (503-508), 67 at pp 527-533 (509-515); every page looked at, pay-table pages included (route diagram moved before the route table in 65; the selectivity tables of 65 and 67 floated (figure + datedfloat) to fill two part-empty pages; the lower third of the Big Five page stays blank in 65 and 67, the shared-macro case). Pages with the new \cref looked at: 443, 506, 512, 513. Prefixes indph, regaf, clph registered.
2026-12-19 stint 17, after career 64: 513 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,709 rows), 64 careers, AI stubs +2 (community-pharmacist-counter, hospital-pharmacist-aseptic-unit); \part{Pharmacy} at PDF p. 498, chapter 63 at PDF pp 499-506 (printed 481-488), chapter 64 at pp 507-513 (printed 489-495); every page looked at, pay-table pages included (route-diagram labels that overlapped boxes removed in both; in 64 the route table moved above its diagram and the Specialisation and Across paragraphs above the map to close blank half pages; the lower third of 63's Big Five page is blank, shared macro; p. 494 about a fifth blank before the map; last pages of 63 and 64 one sixth to one half full).
2026-12-19 stint 16, after career 62: 496 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,619 rows), 62 careers, AI stubs 6 (orthodontist-model-planning, oral-surgeon-sedation-clinic, paediatric-dentist-school-screening, periodontist-gum-assessment, endodontist-microscope, prosthodontist-shade-matching); chapters 57-62 at PDF pp 459-496 (printed 442-479), every page looked at, pay-table pages included (route-diagram labels moved off the lower boxes; the periodontist's route diagram made shorter to fill p. 464; the lower third of each Big Five page is blank only in 57 and 58, shared macro; last pages of 58-62 one third to one half full). A killed build left a truncated .aux and .out: both moved to the scratchpad (not deleted) and latexmk rerun with -g.
2026-12-19 stint 15, after career 56: 457 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,554 rows), 56 careers, AI stubs 2 (medical-director-ward-walkround, dentist-practice-morning); \part{Dentistry} at PDF p. 449, chapter 56 at PDF pp 450-457, every page looked at (``Moving between countries'' moved above the route diagram and the map after the Ownership paragraph to fill half-empty pages; the lower third of the Big Five page is blank, shared macro; about a quarter of p. 453 blank before the school table).
2026-12-18 stint 15, after career 55: 448 pp, 0/0/0, gates green, 55 careers (AI stub: medical-director-ward-walkround); chapter 55 at PDF pp 442-448, every page looked at (about a sixth of p. 444 blank).
2026-12-18 stint 14, after career 54: 441 pp, 0/0/0, gates green (check_prose OK, check_ledger 23,474 rows), 54 careers, AI stubs 3 (+ pharmaceutical-physician-safety-review); chapter 54 at PDF pp 435-441, every page looked at.
2026-12-18 stint 14, after career 53: 434 pp, 0/0/0, gates green (check_ledger 23,449 rows), 53 careers (AI stubs: 2, + clinician-scientist-lab-meeting); \part{Medicine beyond the clinic} at PDF p. 428, chapter 53 at pp 429-434, every page looked at (route and selectivity tables tightened to close two blank half pages). Prefix clsci registered. Step 2: the clinician scientist names the pharmaceutical physician in prose (not written yet).
2026-12-18 stint 14, after career 52: 427 pp, 0/0/0, gates green (check_ledger 23,438 rows), 52 careers (AI stub: clinical-biochemist-analyser-line); chapter 52 at PDF pp 421-427, every page looked at (the "Moving between countries" paragraph moved above the route diagram to fill a third of a page; a smaller gap remains under the selectivity paragraphs on p. 424). Prefix cbio registered.
2026-12-18 stint 13, after career 51: 420 pp, 0/0/0, gates green (check_ledger 23,416 rows), 51 careers (AI stubs: 4, all stint 13: nuclear-medicine-physician-pet-ct, pathologist-grossing-station, forensic-pathologist-court-evidence (a courtroom, no body), medical-microbiologist-biosafety-cabinet); book pages: ch. 48 nuclear medicine physician 377-384, ch. 49 pathologist 385-391, ch. 50 forensic pathologist 392-398, ch. 51 medical microbiologist 399-405 (PDF +14); every page looked at, pay-table pages included (route diagram moved before the table in 48; one bullet cut in 50 to pull back a stranded line; two rows cut from the selectivity table in 51 to fill a third of a page). Last pages of 48 (5 lines of Related careers) and short tails on some pages left as they are. Prefixes nucm, path, fpat, mmic registered.
2026-12-18 stint 12, after career 47: 390 pp, 0/0/0, gates green (check_ledger 23,357 rows), 47 careers, \part{Diagnostics} added before the radiologist (AI stubs: 5: oral-maxillofacial-surgeon-jaw-planning, transplant-surgeon-retrieval-flight, trauma-surgeon-trauma-bay, radiologist-reading-room, interventional-radiologist-angio-suite); PDF pages: ch. 44 pp 362-368, ch. 45 pp 369-375, part page 376, ch. 46 pp 377-383, ch. 47 pp 384-390; every page looked at (route tables moved before the route diagrams in 46 and 47 to fill half-empty pages; two trauma bullets dropped to pull back a one-line last page). Prefixes txs, trsur, rad, ir registered. Next: career 48 nuclear medicine physician (O*NET files it under radiologists: US 10 = 420,860, O; NL: a 24-month differentiation of radiology since 2015, rad:nl-prog; France DES 4 years, rad:fr-des; DREES self-employed nuclear physicians 376, 283,300, rad:fr-lib; ES places 62, PT 7, rad:es-places, rad:pt-places). Step 2 crefs now possible: radiologist / interventional radiologist are named in prose in cardiologist, gastroenterologist, medical-oncologist, neurologist, neurosurgeon, pulmonologist, radiation-oncologist, rheumatologist, vascular-surgeon; the radiologist names the nuclear medicine physician in prose (not written).
2026-12-18 stint 12, after career 43: 360 pp, 0/0/0, gates green, 43 careers (AI stub: oral-maxillofacial-surgeon-jaw-planning); chapter 43 at PDF pp 353-360, every page looked at (map moved after the paragraphs to fill a half-empty page). Prefix omfs registered. Step 2: OMFS names the orthodontist, oral surgeon and dentist in prose (Dentistry part, not written).
2026-12-18 stint 11, after career 42: 352 pp, 0/0/0, gates green (check_ledger 23,290 rows), 42 careers (AI stubs: 5: + paediatric-surgeon-ward-round, urologist-robotic-console, ent-surgeon-nasendoscopy, ophthalmologist-cataract-microscope, obstetrician-labour-ward); PDF pages (offset 13): ch. 38 pp 314-321, 39 pp 322-329, 40 pp 330-337, 41 pp 338-344, 42 pp 345-352; every page of 38-42 looked at. Step 2 crefs done: paediatric surgeon -> urologist (2), urologist -> obstetrician-gynaecologist (2). Step 2 still open: prose mentions of the obstetrician and gynaecologist in clinical-geneticist (l. 268), endocrinologist (275, 284), neonatologist (37, 236), paediatrician (271, 282); of the ENT surgeon in allergist-immunologist (66) and endocrinologist (275); ENT and urologist name the oral and maxillofacial surgeon in prose. Next: career 43, oral and maxillofacial surgeon (dental and medical routes; Spain 39 places, UK OMFS ST1 77/22 = 3.50; see SURGICAL-PLACES-2026.md).
2026-12-18 stint 11, after career 38: 320 pp, 0/0/0, gates green, 38 careers (AI stub: paediatric-surgeon-ward-round); chapter 38 at PDF pp 313-320, every page looked at (route box shortened after the look; re-checked with career 39's build).
2026-12-18 stint 10, after career 37: 312 pp, 0/0/0, gates green, 37 careers (AI stubs: 4: neurosurgeon-imaging-planning, cardiothoracic-surgeon-bypass-theatre, vascular-surgeon-hybrid-theatre, plastic-surgeon-microsurgery); chapter 37 at PDF pp 305-312, every page looked at. Next: career 38, paediatric surgeon (BLS has its own median, 559,030; UK ST3 109/16 = 6.81, Spain 20, Portugal 5, NL not listed: see sources/notes/book5-research/SURGICAL-PLACES-2026.md).
2026-12-18 stint 10, after career 36: 304 pp, 0/0/0, gates green, 36 careers (AI stubs: 3, + vascular-surgeon-hybrid-theatre); chapter 36 at PDF pp 297-304, every page looked at.
2026-12-18 stint 10, after career 35: 295 pp, 0/0/0, gates green, 35 careers (AI stubs: 2, + cardiothoracic-surgeon-bypass-theatre); chapter 35 at PDF pp 288-295, every page looked at (measure box placed before the floated pay table to avoid a split box and a stranded heading).
2026-12-18 stint 10, after career 34: 287 pp, 0/0/0, gates green, 34 careers (AI stub: neurosurgeon-imaging-planning); chapter 34 at PDF pp 280-287, every page looked at.

2026-12-18 skeleton: 0 careers, 0/0/0, gates green.
2026-12-18 stint 1, after career 1: 13 pp (chapter 8 pp), 0/0/0, gates green (1 AI stub: general-practitioner-consultation).
2026-12-18 stint 2: stmed named schools (77 rows), five GP search-copy rows replaced (GP chapter 9 pp); career 2 done:
22 pp, 0/0/0, gates green (1 AI stub: emergency-physician-resus).
2026-12-18 stint 2, after career 3: 29 pp, 0/0/0, gates green (2 AI stubs: emergency-physician-resus,
internal-medicine-physician-ward). Stint 2 stopped here (context).
2026-12-18 stint 3, after career 4: 38 pp, 0/0/0, gates green (AI stub: geriatrician-falls-clinic).
2026-12-18 stint 3, after career 5: 46 pp, 0/0/0, gates green (AI stubs: geriatrician-falls-clinic,
palliative-care-physician-home-visit).
2026-12-18 stint 3, after career 6: 54 pp, 0/0/0, gates green (AI stubs: 3, + occupational-physician-workshop).
2026-12-18 stint 3, after career 7: 62 pp, 0/0/0, gates green (AI stubs: 4, + public-health-physician-outbreak-meeting).
2026-12-18 stint 4, after career 8: 70 pp, 0/0/0, gates green (AI stub: sports-medicine-physician-pitchside).
2026-12-18 stint 4, after career 9: 79 pp, 0/0/0, gates green (AI stubs: 2, + rehabilitation-physician-gait). Sports medicine now 9 pp.
2026-12-18 stint 4, after career 10: 88 pp, 0/0/0, gates green (AI stubs: 3, + cardiologist-echo).
2026-12-18 stint 4, after career 11: 96 pp, 0/0/0, gates green, 11 careers (AI stubs: 4, + gastroenterologist-endoscopy). Cardiologist FR 5-year cell corrected to hospital assistant (was docteur junior).
2026-12-18 stint 5, after careers 12-13: 114 pp, 0/0/0, gates green, 13 careers (AI stubs: 2, pulmonologist-lung-function, nephrologist-dialysis-round).
2026-12-18 stint 5, after career 14: 122 pp, 0/0/0, gates green, 14 careers (AI stubs: 3, + endocrinologist-thyroid-exam). Nephrologist now \cref's the endocrinologist.
2026-12-18 stint 5, after career 15: 130 pp, 0/0/0, gates green, 15 careers (AI stubs: 4, + rheumatologist-joint-ultrasound). Endocrinologist's on-call wording narrowed to Spanish trainees.
2026-12-18 stint 6, after career 16: 138 pp, 0/0/0, gates green, 16 careers (AI stub: allergist-immunologist-skin-prick).
2026-12-18 stint 6, after careers 17-20: 173 pp, 0/0/0, gates green, 20 careers (AI stubs: 5, + infectious-disease-specialist-consult, haematologist-microscope, medical-oncologist-day-unit, radiation-oncologist-planning). Haematologist and medical oncologist route tables moved after the training paragraphs (blank half pages); every page of careers 16-20 looked at.
2026-12-18 stint 7, after careers 21-22: 191 pp, 0/0/0, gates green, 22 careers (AI stubs: 2, neurologist-examination, dermatologist-dermoscopy).
2026-12-18 stint 7, after career 23: 199 pp, 0/0/0, gates green, 23 careers (AI stubs: 3, + paediatrician-clinic); pages 192-199 looked at.
2026-12-18 stint 9, after career 33: 279 pp, 0/0/0, gates green, 33 careers (AI stubs: 4, + orthopaedic-surgeon-knee-clinic); chapter 33 at PDF pp 272-279, every page looked at. Stint 9 stopped here (four careers, context).
2026-12-18 stint 9, after career 32: 271 pp, 0/0/0, gates green, 32 careers (AI stubs: 3, anaesthetist-induction, intensive-care-physician-ward-round, general-surgeon-laparoscopy); chapters 30-32 at PDF pp 248, 256, 264; every page of the three looked at. \part{Surgery and acute care} added before career 30.
2026-12-18 stint 8, after career 29: 245 pp, 0/0/0, gates green, 29 careers (AI stubs: 5, + psychiatrist-outpatient, child-and-adolescent-psychiatrist-play-room, addiction-psychiatrist-clinic, forensic-psychiatrist-team-meeting); pages 208-245 looked at after the last changes (chapters 25-29 at pp 208, 216, 224, 232, 239). Stint 8 stopped here (five careers).
2026-12-18 stint 8, after career 26: 222 pp, 0/0/0, gates green, 26 careers (AI stubs: 2, + psychiatrist-outpatient); pages 215-222 looked at.
2026-12-18 stint 8, after career 25: 214 pp, 0/0/0, gates green, 25 careers (AI stub: clinical-geneticist-family-tree); pages 207-214 looked at.
2026-12-18 stint 7, after career 24: 206 pp, 0/0/0, gates green, 24 careers (AI stubs: 4, + neonatologist-incubator); pages 200-206 looked at (route-diagram label fixed and re-viewed). Stint 7 stopped here (context).

## Next step

Stint 20: careers 72 veterinary public health officer (vphoff), 73 veterinary surgeon specialist (vsspec) and 74 zoo and wildlife veterinarian (zwvet) done; the Veterinary science part and Step 1 are complete; the crefs inside the Veterinary part added. Next: Step 2 (the whole book), starting with the NRMP removal in careers 1-29. Notes section ``Stint 20'' lists the weakest estimates and the refused hosts; research log book5-research/VET.md section ``Stint 20''. No NRMP source used; no RCVS page used.

Stint 19: study-veterinary.md (stvet, 25 rows) and careers 68 veterinary nurse (vnur), 69 small-animal veterinarian (savet), 70 farm-animal veterinarian (favet) and 71 equine veterinarian (eqvet) done. Next: career 72 veterinary public health officer (prefix suggested vphoff; facts already read in notes book5-research/VET.md, last section: Brazil IDAF-ES edital, France ISPV places; India level 10 and Indonesia medik veteriner rows reusable: savet:in-post, savet:id-mv; US: fsis.usda.gov and usda.gov refuse, use stvet:us-bls government median 115,210 and the GS rows regaf:us-gs only with a source tying vets to a grade), then 73 veterinary surgeon specialist (vsspec; vsur is taken) and 74 zoo and wildlife veterinarian (zwvet). Step 2 crefs to do when 72-73 exist: farm vet and small-animal vet name the veterinary public health officer and the veterinary surgeon specialist in prose. Notes section ``Stint 19'' lists refused hosts, the scale library, the weakest estimates and the RCVS image flag. No NRMP source used.

Stint 18: careers 65 industrial pharmacist (indph), 66 regulatory affairs specialist (regaf) and 67 clinical pharmacist (clph) done; the Pharmacy part is complete. Next: \part{Veterinary science} before career 68, the shared ledger study-veterinary.md (prefix stvet, modelled on study-pharmacy.md), then career 68 veterinary nurse (facts already read: notes book5-research/PHARMACY-2.md, section ``For career 68''), then 69-74. Notes section ``Stint 18'' lists refused hosts, the scale library and the weakest estimates. Step 2 crefs done this stint: community pharmacist, hospital pharmacist and pharmaceutical physician now \cref 65-67. AI stubs: three new (industrial-pharmacist-tablet-line, regulatory-affairs-specialist-dossier-review, clinical-pharmacist-ward-round). No NRMP source used; no source with an AI-use ban met.

Stint 17: the shared ledger study-pharmacy.md (stpharm, 22 rows) and careers 63 community pharmacist (cphar) and 64 hospital pharmacist (hphar) done; \part{Pharmacy} added before 63. Next: career 65 industrial pharmacist, then 66 regulatory affairs specialist and 67 clinical pharmacist. Research log with every fact read: sources/notes/book5-research/PHARMACY.md; reusable rows and refused hosts in the notes, section ``Stint 17, Pharmacy''. Industrial pay: little published; public stand-ins where a regulator employs pharmacists (as pharmp did with FDA Title 21 / GS), said so in print. Step 2 crefs now possible: the hospital pharmacist is named in prose in allergist, infectious disease specialist, nuclear medicine physician and medical microbiologist; 63 and 64 name the clinical and industrial pharmacists in prose. Prose-only Book 4 mention: pharmacy technician. AI stubs: two new (community-pharmacist-counter, hospital-pharmacist-aseptic-unit). No NRMP source used; no source with an AI-use ban met.

Stint 16: careers 57 orthodontist (ortd), 58 oral surgeon (orsg), 59 paediatric dentist (pdnt), 60 periodontist (perio), 61 endodontist (endd) and 62 prosthodontist (prsd) done; the Dentistry part is complete. 14 shared rows (12 sources) added to study-dentistry.md (stdent:uk-lists, uk-dst, nl-rts, nl-foreign, es-none, es-nov, pt-spec, pt-title, br-cfo, in-mds, id-ppdgs, sa-board, us-spec, us-jobs); notes section ``Stint 16, dental specialists''. Next: the Pharmacy part from career 63 community pharmacist (add its \part). Step 2 crefs now possible: the dentist (56) and oral-maxillofacial surgeon (43) name the orthodontist and oral surgeon (and the dental specialties) in prose. Prose-only mentions of Book 4 careers: orthodontic therapist, dental nurse, dental therapist, dental hygienist, dental technician. AI stubs: six new (orthodontist-model-planning, oral-surgeon-sedation-clinic, paediatric-dentist-school-screening, periodontist-gum-assessment, endodontist-microscope, prosthodontist-shade-matching). No NRMP source used; no source with an AI-use ban met; london.hee.nhs.uk refused (bot page).

Stint 15: career 55 medical director (mdir), the shared ledger study-dentistry.md (stdent, 25 rows) and career 56 dentist (dent) done; \part{Dentistry} added before 56. Next: career 57 orthodontist, then 58 oral surgeon, 59 paediatric dentist, 60 periodontist, 61 endodontist, 62 prosthodontist. Reusable for them (notes, section ``Stint 15, Dentistry''): stdent:us-bls (BLS medians: orthodontists 289,140, prosthodontists 311,180, all other specialists 224,990), stdent:uk-dct (UK dental trainee scale), stdent:in-mgpgi (MDS seats per specialty), omfs:sa-scarcity (15 / 20 % for the dental specialties), dent:us-va (VA pay table 1 covers endodontics, periodontics, prosthodontics; oral surgery pay table 2), the Ebserh 2024 edital (all 12 dental specialty posts at 6,955.58 for 30 hours), dent:sa-res (resident levels 1-3), FR DES ODF / médecine bucco-dentaire / chirurgie orale in stdent:fr-route. Step 2 crefs now possible: the dentist (and the Dentistry part) is named in prose in oral-maxillofacial-surgeon (job, Across, Related careers) and the medical director names nothing dental; pharmaceutical physician can \cref the medical director. No NRMP source used; no source with an AI-use ban met.

Stint 14: careers 52 clinical biochemist (cbio), 53 clinician scientist (clsci) and 54 pharmaceutical physician (pharmp) done; \part{Medicine beyond the clinic} added before 53. Next: career 55 medical director (research started, see notes ``Career 55 medical director''; government medical officer scales where they exist; never name an employer as a choice), then Dentistry from 56 (add its \part). Step 2 crefs now possible: the clinical biochemist is named in prose in pathologist, medical microbiologist and endocrinologist; the clinician scientist in clinical geneticist; the pharmaceutical physician in medical oncologist and clinician scientist (Related careers and the map). New prose mentions (chapters not yet written): medical director (54), regulatory affairs specialist and industrial pharmacist (54, other books). Pharmaceutical physician pay: 18 E cells (no pay published outside the US regulator): weakest estimates of the book's ``beyond the clinic'' part. Layout note: in 53 and 54 the reasoning chart of ``Who does this job'' falls to the next page and leaves the lower third of the Big Five page blank (shared people macro; not changed). No NRMP source used; no source with an AI-use ban met.

Stint 13: careers 48 nuclear medicine physician (nucm), 49 pathologist (path), 50 forensic pathologist (fpat) and 51 medical microbiologist (mmic) done. Next: career 52 clinical biochemist (closes Diagnostics; doctor and scientist routes, reusable facts listed in the notes, section ``Careers 50-51''), then add \part{Medicine beyond the clinic} before career 53 clinician scientist. Step 2 crefs now possible: the nuclear medicine physician and pathologist are named in prose in radiologist, endocrinologist, radiation oncologist, haematologist, medical oncologist, dermatologist, nephrologist, gastroenterologist and clinical geneticist; the forensic pathologist in forensic psychiatrist and public health physician; the medical microbiologist in infectious disease specialist. New prose mentions (chapters not yet written): hospital pharmacist (48, 51), clinical biochemist (49, 51). No NRMP source used; no source with an AI-use ban met.

Stint 9: careers 30 anaesthetist (anae), 31 intensive care physician (icm), 32 general surgeon (gsur) and 33 orthopaedic surgeon (orth) done. Next: career 34 neurosurgeon, then 35 cardiothoracic surgeon, 36 vascular surgeon... Orthopaedic surgeon names the neurosurgeon and trauma surgeon in prose (Step 2 crefs). Reuse from gsur: US surgeons all other (gsur:us-pay), UK CST ratio, FR self-employed surgeons (gsur:fr-lib), AIIMS MCh rules (gsur:in-mch), US duty hours (gsur:us-hours), NIOSH sharps (gsur:us-sharps); all French surgical DES last 6 years (FR-UCA-DUREES); NL intakes per specialty in the notes (career 30 section). Step 2 crefs: general surgeon names the vascular, transplant and trauma surgeons in prose (Related careers and the map). Anaesthetist now \cref's the intensive care physician and the general surgeon.

Stint 8: careers 25 clinical geneticist (cgen), 26 psychiatrist (psy, holds the psychiatry trunk), 27 child and adolescent psychiatrist (cap), 28 addiction psychiatrist (adpsy) and 29 forensic psychiatrist (fpsy) done, each with the floated pay table (figure [!htb] + datedfloat; no Needspace). Next: open the Surgery and acute care part (add \part{Surgery and acute care} before career 30) with career 30 anaesthetist, then 31 intensive care physician, 32 general surgeon. Prefix register adds: cgen, psy, cap, adpsy, fpsy. Step 2 cref to add (stint 8): clinical geneticist names obstetrician and gynaecologist, pathologist, clinician scientist (prose); psychiatrist and the three branches name the clinical psychologist and forensic psychologist (other book, prose); forensic psychiatrist names forensic pathologist (prose); paediatrician, neonatologist and neurologist name the clinical geneticist, psychiatrist and child and adolescent psychiatrist in prose, which now exist (Step 2: turn into \cref). The branches' pay CSVs are the psychiatrist's with notes changed; their US 10-year point is an E (the psychiatrists' BLS median), US 5 = median / (12,676 / 10,032). Reusable: NRMP 2026 Medicine and Pediatric Specialties Match highlights (addiction medicine and psychiatry fill rates); ACGME 2026 PDFs read by WebFetch save + pdftotext (names: 130_medicalgeneticsgenomics, 400 psychiatry, 401_addictionpsychiatry, 405_childadolescentpsychiatry, 406_forensicpsychiatry).

Stint 7: careers 21 neurologist (9 pp) and 22 dermatologist (8 pp) done; 191 pp, 0/0/0, gates green (AI stubs: neurologist-examination, dermatologist-dermoscopy). Career 23 paediatrician (8 pp) done, 199 pp. Career 24 neonatologist (7 pp) done, 206 pp. Stint 7 stopped (context). Next: career 25 clinical geneticist (prefix cgen; NL intake 9 in neur:nl-places; UK ST3 84/15/5.60 per notes). Step 2 cref to add: neonatologist names obstetrician and gynaecologist, paediatric surgeon, clinical geneticist, paediatric cardiologist (prose); half-empty page before its "How selective" table. US 10 for the neonatologist is an E cell (physicians, all other, 265,930): no BLS/O*NET line for neonatologists. Step 2 cref to add: paediatrician names neonatologist, paediatric surgeon, child and adolescent psychiatrist, clinical geneticist, obstetrician and gynaecologist (prose); half-empty page before its pay section too. Step 2 cref to add: dermatologist names plastic surgeon, pathologist, paediatrician (prose); half-empty pages before the pay section in both (Needspace pushes the pay table). Step 2 cref to add (stint 7): neurologist names interventional radiologist, intensive care physician, psychiatrist, neurosurgeon, radiologist, paediatrician (prose). Reusable: NL funded intake 2026 dermatology 29, paediatrics 65, clinical genetics 9, psychiatry 179 (neur:nl-places).


Career 21 (neurologist; AIIMS DM neurology text at sources/notes/book5-research/IN-AIIMS-DMSYL.txt line ~3012). Step 2 cref to add (stint 6): infectious disease specialist names medical microbiologist, intensive care physician, haematologist (now \cref-able), hospital pharmacist; haematologist names medical oncologist and radiation oncologist (now \cref-able), pathologist, paediatrician, anaesthetist, intensive care physician; medical oncologist names radiation oncologist (now \cref-able), general surgeon, radiologist, pathologist, clinical geneticist, pharmaceutical physician; radiation oncologist names radiologist, nuclear medicine physician. Spain's 2026 specialty list has no infectious diseases (idis:es-none). Step 2 cref to add: allergist names dermatologist, paediatrician, infectious disease specialist, ENT surgeon, hospital pharmacist (prose). Prefix register: stmed, gp, em, im, geri, palm, occp, pubh, spm, prm, card, gast, pulm, neph, endo, rheu, algy, idis, haem, monc, ronc. Step 2 cref to add: rheumatologist names orthopaedic surgeon, dermatologist, allergist and immunologist, radiologist (prose). Reusable: NL funded intake per specialty 2026 (rheu:nl-places, Staatscourant 2025, 44257); NL differentiation hospitals (endo:nl-diff: allergy 5); Brazil allergy and immunology Unicamp 2/2; US allergy has its own ACGME specialty page (not an IM subspecialty PDF); knmg.nl documents are all /download paths (never fetched). Step 2 cref to add: endocrinologist names paediatrician, obstetrician and gynaecologist, nuclear medicine physician, clinical biochemist, ENT surgeon (prose). NL differentiation hospital counts for every IM subspecialty: endo:nl-diff (NIV list Dec 2025: endo 7, neph 7, haem 7, ID 7, med onc 8, allergy 5). AIIMS DM/MCh syllabus (IN-AIIMS-DMSYL) has DM sections for endocrinology, haematology, nephrology, neurology, cardiology and others. Step 2 cref to add: pulmonologist names intensive care physician, cardiothoracic surgeon, medical oncologist, infectious disease specialist, radiologist (prose); nephrologist names intensive care physician, clinical geneticist, endocrinologist, transplant surgeon, urologist, pathologist (prose). Two-year US fellowships (nephrology, endocrinology, rheumatology, ID, allergy): the US 5-year point is post-training: E = US median / 1.2636 (neph:us-est-5). Rehabilitation physician now \cref'd from geriatrician, occupational and sports medicine physician. Step 2 cref to add: sports medicine names orthopaedic surgeon (cardiologist now \cref'd); rehabilitation names neurologist, orthopaedic surgeon; cardiologist names cardiothoracic and vascular surgeon, intensive care physician, radiologist; gastroenterologist names medical oncologist, general surgeon, radiologist, pathologist (prose). Internal medicine now \cref's geriatrician and cardiologist. Occupational physician now \cref's the public health physician. Step 2 cref to add: occupational physician names the rehabilitation physician in prose; public health physician names the infectious disease specialist and forensic pathologist in prose. Reusable for later careers: Unicamp remaining-places ratios (sources/notes/book5-research/BR-UNICAMP-CV2026.txt: pathology/laboratory medicine 14 for 2, radiotherapy 3 for 1, nutrology 1 for 1); PT Portaria 141/2014 text.
medicine names the geriatrician in prose (chapter now exists). Note for Step 2: related-career mentions inside Book 5
are prose only until the chapters exist; turn them into \cref at Step 2 (emergency physician names intensive care
physician, anaesthetist, paediatrician; internal medicine names geriatrician, cardiologist, nephrologist, intensive
care physician; general practitioner names emergency physician (now \cref-able), paediatrician, geriatrician and
others). E method for specialists: the Dutch academic specialist's growth over five UMS steps (12,676 / 10,032 =
1.2636), used for Brazil 10 and US 5 in careers 2-3. Reusable keys: IN-AIIMSD-JR2026 (junior resident level 10),
IN-NMC-PGMER23 (MD 3 years, NEET-PG, DRP), BR-SESGO-RM2026 (Goiás residency list with durations and places of every
direct-access and prerequisite specialty), PT-AV24519 (places per specialty, in the notes), US-BLS-OOH-PHYS medians
(in the notes), UK-NHSE-CR2025 ratios (in the notes). Portugal training lengths per specialty: no readable source yet
(diariodarepublica.pt detail pages return empty; the 2010 portarias may be superseded).
