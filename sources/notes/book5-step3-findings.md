# Book 5, Step 3: page readers' findings (frozen PDF of 2026-12-19 05:3x, 568 pp; book page = PDF page - 20 in the
# middle of the book)

Main-session notes on how to read these findings:
- **Experience convention** (the brief): years count from the first paid post after the qualifying degree, so the
  entry point is residency year 1, "2-3" is years 3-4, and "5 years" means five years COMPLETED. With a residency of
  N years, the 5-year point is already a specialist post when N <= 5, and still a trainee post when N > 5.
  Reader r2's items 10-12 assume the opposite. Check each flagged chapter against its training length in its ledger:
  - fix the cell only where it breaks that rule;
  - where the cell is right but the prose ("keeps the trainee on the resident's scale until the fifth year") reads
    as if it contradicts it, reword the prose ("until the end of the fifth year");
  - ch. 32-33 use docteur junior at 5 years in France while 17, 18, 20, 30 and 31 use the hospital assistant: check
    the DES length of each (surgical DES are 6 years) and keep whichever the rule gives.

## Reader r2, PDF 143-284 (all 142 pages looked at)
1. p.150 ch16 allergist: page ~30 % blank after 16.8; the career-moves diagram floated to p.151.
2. p.153 ch17 infectious disease: ~27 % blank after the Big Five chart; the reasoning chart moved to p.154.
3. p.158 ch17: ~30 % blank after 17.8; the diagram moved to p.159.
4. p.177 ch20 radiation oncologist: ~27 % blank after the Big Five chart.
5. p.279 ch33 orthopaedic surgeon: ~27 % blank after the Big Five chart.
6. p.213 ch24 neonatologist: the pay table and PPP chart of 24.6 float into the middle of the 24.7 list (running
   head "24.7" above the pay table; last bullet "Fine procedures" stranded after the chart; 24.8 on a new page).
   Keep the floats inside 24.6 (\FloatBarrier before 24.7).
7. pp.243-244 ch28 addiction psychiatrist: the pay table prints before its measure box (box on the next page).
8. pp.250-251 ch29 forensic psychiatrist: same reversed order.
9. p.280 ch33: in the Verbal reasoning panel the grey "all adults 100" label sits high, far from its curve.
10. p.173 ch19 medical oncologist: prose "keep the trainee on the resident's scale until the fifth year" vs the
    Spain 5-year cell = specialist scale (see the note above).
11. pp.227, 235, 244, 251, 266, 274, 282 (ch26-29, 31-33): the box says "Spain resident years 1 and 3, then
    hospital specialist (the residency lasts five years)" (see the note above: probably right).
12. pp.157, 165, 180 (also 238, 246): ch17/18/20 say "The five-year French diploma keeps the trainee on the interne
    scale until the fifth year" while the cell is the hospital assistant; ch32/33 use docteur junior at 5 (see note).
13. p.206 ch23 paediatrician: "up to four or five shifts a month" contradicts p.202 and At a glance ("at most four
    shifts a month"): make it "up to four".

## Reader r3, PDF 285-426 (all 142 pages looked at)
1. PDF 286/287 ch34 neurosurgeon: At a glance "a neurosurgical unit, 30 in the UK" vs 34.1 "30 neurological
   units": make it "neurosurgical units".
2. PDF 317 ch37 plastic surgeon, Across: "...share the face and its injuries, and on call at Bellvitge" is not a
   sentence: reword. (Main session: a named hospital in prose must have a ledger source, as a fact; if it has none,
   drop the name.)
3. PDF 322 ch38 paediatric surgeon: "the 5-year point is still a training post everywhere" is wrong for Spain
   (5-year cell = specialist): "everywhere but Spain", after checking against the rule above.
4. PDF 336 ch40 ENT surgeon: "entered straight after the degree in every country" vs UK entry at ST3 after core
   surgical training in the same paragraph: "in every country but the UK".
5. PDF 372 ch45 and 7 more places: "Chap-ter" hyphenated across a line. Fix once for the whole book in Book 5's own
   entry file (`\hyphenation{Chapter Chapters}` in one_career_book_5_medicine.tex), never in onecareer.sty.
6. PDF 380 ch46 radiologist: "radiographers (Book 4) and sonographers (Book 4)": write "radiographers and
   sonographers (Book 4)".
7. PDF 415 ch50 forensic pathologist: "Forensic psychologist (another book)", and "University lecturer (another
   book)" elsewhere: give the book number from CAREER_LIST.md, or drop the reference.
8. PDF 416 ch51 medical microbiologist At a glance: "In Spain, the UK and the US" omits France, which the Licence
   row, 51.4 and the route caption give: add France.
9. PDF 419 vs 426: ch51 says English consultant clinical scientists "sit at bands 8c to 9", ch52 says "bands 8a to
   8d": check the ledger source and use one range in both.
10. PDF 333, 340, 355, 362 (ch39, 40, 42, 43): "(Chapter 19, Chapter 20)" and once "(Chapter 20, Chapter 19)",
    while PDF 301 has "(Chapters 36 and 44)": use the multi-label form \cref{a,b} everywhere ("Chapters 19 and 20").
11. PDF 300, 335, 343, 391: 21-24 % blank at the foot (below the quarter threshold; optional).

## Reader r4, PDF 427-568 (all 142 pages looked at)
1. PDF 432 ch53 clinician scientist: route-diagram box "Specialty training with re- search time" hyphenates inside
   the box: widen the box or break the line by hand.
2. PDF 445 ch55 medical director: table cells "allowance of 200 or 400 a month" (France) and "3,000 or 5,000 a
   month" (Saudi Arabia) lack a currency: add EUR / SAR as the book writes them.
3. PDF 446 ch55: Brazil 2-3 years = 149k BRL (S), but the box says entry and 2-3 are training posts (resident's
   grant, 49.3k BRL elsewhere): check the ledger and the pay CSV; fix the cell and the chart.
4. PDF 452, 467, 499, 506, 514 (ch56, 58, 63, 64, 65) and PDF 280 (ch33, reader r2): in the verbal-reasoning panel
   the grey "all adults 100" label sits under the panel title, far from its curve; ch69-74 are fine. Find what in
   these chapters' \omReasoningChart arguments differs from 69-74 and fix it there; if only the shared macro can fix
   it, report it and leave the macro alone.
5. PDF 470 ch58 oral surgeon: edge label "up to 2 years" runs into the "Consultant (UK)" box border.
6. PDF 477, 483, 489, 495 (ch59-62): the rotated edge label "3 years (India)" overlaps the dashed arrow to "A
   second dental specialty": place it above/below the line.
7. PDF 508 ch64 hospital pharmacist and PDF 528 ch67 clinical pharmacist: the Brazil row is split in the wrong
   place ("...specialisation in oncology pharmacy" | "or three years' work in oncology" in the places cell).
8. PDF 510 ch64: "health and social-care establishments employ 10.3 % of all pharmacists" reuses the 10.3 % that
   pp. 503-504 give as the ten-year rise in salaried community pharmacists: check the ledger.
9. PDF 567-568 ch74 zoo and wildlife vet: the pay table floated to p.547 between 74.3 and 74.4; keep it inside
   74.6 (\FloatBarrier before 74.6, or before 74.7).

## Reader r1, PDF 1-142 (all 142 pages looked at)
1. TOC, ch8 sports medicine and ch12 pulmonologist: x.2 "A working day" and x.3 "Who does this job" are swapped
   (stint 22 moved the people section to close page gaps); "About this book" promises the same section order for
   every career. **Restore the template order** and close those gaps another way (float, image width, a paragraph
   moved within a section).
2. TOC ch71 equine vet: no "How selective it is" section. The fixed order applies: add a short one (selection is
   the vet degree's, ch69 and stvet; any equine internship or residency places if a ledger row has them;
   otherwise say no separate selection figure is published).
3. p26 ch1 GP: "1,23,700 MBBS seats" in Indian grouping: write 123,700 (grep the book for other Indian groupings).
4. p34 ch2 emergency physician: label "title by experience" touches the box corner, away from its arrow.
5. p46/48/49 ch4 geriatrician: the country lists for "after internal (or family) medicine" disagree between At a
   glance, 4.4 and the p49 caption (NL, SA, US): make them agree with the ledger.
6. p49 ch4 table NL: "5 years (3)" unexplained: "5 years (elderly care physician 3)" or a note.
7. p53 ch4 map: edge label "3-6 months" runs into the "Area of interest" box.
8. p62-63 ch6 occupational physician: the At a glance box splits over two pages (Status row on p63).
9. p65 ch6 Spain: "at least 70 % of the four years (31 months)" does not compute (70 % of 48 = 33.6): check the
   source; fix the percentage or the months.
10. p64 vs p68 ch6: 29 % never work outdoors in bad weather vs 59 % at least once a year: reconcile (two different
    O*NET items? say so) or fix.
11. p68 ch6: "EUR 79 000." stranded alone on a line after the pay chart: move the float or reword. Also check the
    number format (the book writes 79,000 or 79k EUR).
12. p73/74 vs p50: Spain 126 MIR places for both preventive medicine and geriatrics: check both against the ledger.
13. p75-76 ch7 public health UK: prose "pays at least GBP 49,909" vs the 2-3 cell (ST1) 55.4k: make them agree.
14. p83 ch8 sports medicine UK: ST3 GBP 67,325 here vs ST4 GBP 67,998 at the 5-year point elsewhere: check the scale
    points.
15-18. p116 ch12, p125 ch13, p133 ch14, p141 ch15: broken sentence "the trainee's pay lasts: a Dutch trainee..."
    (ch11 p108 has "lasts six years"): complete each with the duration; add the missing comma in ch15.
19. p122 vs p126 ch13 nephrologist: "four to six on-call shifts a month advised, at most four required" vs "up to four
    on-call shifts a month": make them agree.
20. p130/131 ch14 endocrinologist: "runs an own outpatient clinic", "its fourth in an own outpatient clinic": fix
    the English.
21. p132 ch14: ~27 % blank below "What the figures mean" (14.6 and its measure box pushed to p133).
22. p142 ch15: ~27 % blank after 15.8's first paragraph (diagram moved to p143) (= r2's region).
23. p140 ch15: "4.71 applications a post at ST4 in 2025, against 199 for 33 places in 2020" compares a ratio with
    counts: "against 6.03 (199 for 33 places) in 2020".
24. p135 ch14: "(Book" / "4)." split over lines: Book~4 (fix book-wide: grep "Book [0-9]" in parts/book5).
- Style: ch2 "(Book 4)" vs ch1 "(in the book on nursing and therapy)": use "(Book 4)" form throughout.
- To check: printed p380 near-empty before ch49; gap 51.8 -> 51.9 in the TOC (p399 -> p401); ch70 and ch71 have no
  separate opener page (check the chapter-opening rule of the other chapters and the other books).

## Stint 23 (fixer, 2026-12-19): status of every finding

Reader r2
1. FIXED: ch16 map of moves placed after the "Senior posts" and "The branches" paragraphs of 16.8 (gap gone).
2. FIXED: ch17 Big Five page: opener image 0.72 -> 0.60 linewidth; the reasoning chart now follows on the same page.
3. FIXED: ch17 map placed after the first two paragraphs of 17.8.
4. FIXED: ch20 opener image 0.72 -> 0.60 (gap gone).
5. FIXED: ch33 opener image 0.72 -> 0.60 (gap gone).
6. FIXED: ch24 `\FloatBarrier` before 24.7; the pay table and chart now sit in 24.6, 24.7 starts after them.
7-8. FIXED: in ch25-34 (clinical geneticist, the four psychiatry chapters, anaesthetist, intensive care, general
   and orthopaedic surgeon, neurosurgeon) the pay-table float stood before the measure box in the source: moved after
   it. A check over the book's text (every "How it is measured" box precedes its pay table): 74 of 74.
9. LEFT: the grey "all adults 100" label sits high by design of the shared macro `\omReasoningChart` in
   `styles/onecareer.sty`: when the career's mean is within 12 points of 100 (verbal means 109-111 in ch33, 56, 58,
   63, 64, 65) the label is lifted above the career's label so the two do not collide. Nothing in the chapters'
   arguments differs from 69-74 except the mean (112-113 there). Only the shared macro can change it; not touched.
10. FIXED (prose): ch19 "until the end of the fifth year"; the Spain 5-year cell (specialist after a five-year
    residency) is right under the convention.
11. NOT A DEFECT: Spain 5-year cell = specialist after a five-year residency (five years completed); psychiatry,
    child psychiatry (psy:es-prog, cap:es-prog), ICM, general and orthopaedic surgery are five-year residencies.
12. FIXED (prose): ch17, 18, 20 "until the end of the fifth year". Cells right: French DES lengths checked in the
    ledgers: ID, haematology, oncology (ten semesters), anaesthesia, ICM five years -> hospital assistant at 5;
    psychiatry eight semesters -> assistant; visceral and orthopaedic surgery six years -> docteur junior in the sixth
    year (gsur:fr-des, orth:fr-des). Kept as they are.
13. FIXED: ch23 "up to four shifts a month under the rules (five on average where they choose more)", as
    paed:es-guard gives both figures.

Reader r3
1. FIXED: ch34 "30 neurosurgical units" in 34.1.
2. FIXED: ch37 Across reworded ("Bellvitge's plastic surgery residents cover maxillofacial emergencies on call");
   Bellvitge is sourced (psur:es-prog, psur:es-guard).
3. FIXED: ch38 "everywhere but in Spain, where the five-year residency is complete" (es 5-year cell = FEA).
4. FIXED: ch40 "in every country but the UK".
5. FIXED: `\hyphenation{Chapter Chapters}` in one_career_book_5_medicine.tex, with `\emergencystretch` 1.5em in the
   same file (five lines of Related careers lists overflowed once "Chapter" could not break). No "Chap-" in the PDF.
6. FIXED: ch46 "radiographers and sonographers (Book~4)".
7. FIXED: forensic psychologist and university lecturer -> "(Book~12)" (CAREER_LIST.md, Humanities).
8. NOT A DEFECT: the ch51 glance already reads "In Spain, France, the UK and the US" (also in the frozen PDF).
9. FIXED: the two ranges come from different fields: cbio:uk-sci (NHS Health Careers, clinical biochemistry,
   8a-8d) and medphys:uk-ccs (IPEM, medical physics, 8c-9). Ch52 keeps 8a-8d; ch51 now says "8a to 8d in clinical
   biochemistry and 8c to 9 in medical physics (no figure for microbiology is given here)".
10. FIXED: the four paired references are `\cref{a,b}` ("Chapters 19 and 20").
11. LEFT (optional, below the threshold): 21-24 % blank feet.

Reader r4
1. FIXED: ch53 box text broken by hand ("Specialty training / with research / time").
2. FIXED: ch55 "\eur{200} or \eur{400}" and "\sar{3000} or \sar{5000}".
3. FIXED: ch55 Brazil 2-3 cell was the Ebserh specialist (149k BRL) while every other country's 2-3 point is a
   training post: now the resident's grant (stmed:br-bolsa, 4,106.09 x 12), CSV and table/chart regenerated. The
   measure box's E list corrected ("Brazil's 10-year point and the US 5-year point").
4. LEFT: = r2.9 (shared macro).
5. FIXED: ch58 middle column moved right (5.2 -> 5.6 cm), label set on two lines below the arrow; the "medical
   degree" label taken off its dashed line too.
6. FIXED: ch59-62 "3 years (India)" set horizontally to the left of the dashed arrow (`left=3pt`).
7. FIXED: ch64, ch67 Brazil row: the whole requirement in the training cell, `\nodata` for places.
8. NOT A DEFECT: stpharm:fr-demo (Ordre des pharmaciens 2025) gives both: health and social-care establishments
   10.3 % of pharmacists, and salaried community pharmacists +10.3 % in ten years (the shares sum to 100.1 %).
9. FIXED: ch74 pay table moved from 74.3 into 74.6, after the measure box; opener image 0.72 -> 0.58 so that the
   table fits on the 74.6 page.

Reader r1
1. FIXED: ch8 and ch12 back to the template order (people section between The job and A working day). Ch12 shows
   no gap; ch8's gap (34 %) closed by tightening the wording of three paragraphs of 8.1 (no fact removed).
2. FIXED: ch71 has "How selective it is, and where to train" (degree selection from stvet:fr-alfort and
   stvet:us-purdue; "No separate selection figure is published for equine work"; US equine residencies from
   vsspec:us-csu and the European college from vsspec:all-ebvs-col); the Routes-in sentence no longer repeats it.
3. FIXED: 123,700 (no other Indian grouping in the book).
4. FIXED: ch2 dashed arrow rerouted under the boxes with the label "title by experience" on it.
5. FIXED: ch4 lists agree: after internal medicine (or family medicine, US) in the Netherlands, Brazil, Saudi
   Arabia, the UK and the US (glance, 4.4 and caption); 4.4 also names the Dutch elderly care physician (geri:nl-so).
6. FIXED: NL route cell "... or \loc{specialist ouderengeneeskunde} (3 years)", training "5 years".
7. FIXED: ch4 label moved to pos 0.42.
8. FIXED: ch6 opener image 0.72 -> 0.62; the glance stays on the opener page.
9. FIXED (wording): occp:es-prog gives "at least 70 % of the time (31 months)"; the source's base is not 48
   months (31/0.7 = 44 months, likely the four years less holidays), so the text now says "at least 70 % of the
   training time (31 months)" and no longer "of the four years".
10. FIXED: one O*NET item, two categories (never 29 %, once a year or more 59 % in the ledger row): the bullet now
    gives 71 % at least once a year (29 % never), which follows from the "never" share.
11. FIXED: the Dutch spread paragraph shortened to two lines (no stranded line). Number format: the book prints
    five-digit amounts with a thin space (`\num`, group-minimum-digits 5), as €79 000 everywhere: kept.
12. NOT A DEFECT: geri:es-places and pubh:es-places both 126, from the same CSIF list (notes, "Spain MIR 2026
    places by specialty": Geriatría 126; Preventiva y Salud Pública 126).
13. FIXED: ch7 now "paid on the resident doctors' scale in England, from £55,355 at ST1 in 2026" (stmed:uk-fy),
    as the 2-3 cell; the careers site's "at least £49,909" (an older scale) dropped.
14. FIXED: under the convention the 5-year point is year 6: after FY1-2 and two core years, ST4 (£67,998). Ch8's
    cell, CSV, measure box and prose now ST4; the same was wrong in ch22 dermatologist (ST3 -> ST4), ch23
    paediatrician and ch24 neonatologist (specialty training years 1, 4 and 8): fixed the same way. Ch53 clinician
    scientist keeps ST3 (an academic route with a doctorate out of programme; left as written).
15-18. FIXED: ch12-14 "lasts six years" (pulm:nl-train; im:nl-years); ch15 "lasts longer" (the Dutch rheumatology
    length is \nodata in the ledger) with the comma; ch16 the same sentence also completed ("six years").
19. FIXED: ch13 bullet "four to six shifts a month advised, at most four required by law" (neph:es-guard).
20. FIXED: "runs an outpatient clinic of the resident's own", "in the resident's own outpatient clinic".
21. FIXED (already gone in the first build of this stint): no gap on the ch14 page.
22. FIXED: = r2 region; ch15 map placed after two paragraphs of 15.8.
23. FIXED: "against 6.03 in 2020 (199 applications for 33 places)" (rheu:uk-hc).
24. FIXED: every "Book N" outside comments is "Book~N" (82 places, parts/book5).
- Style: FIXED: the GP's related careers use "(Book~4)".
- To check: printed p380 is the last page of ch48 (exempt); the 51.8 -> 51.9 TOC gap is the length of 51.8 (map
  and two paragraphs), no blank page; ch70 and 71 start 70.1/71.1 on the opener page because their glance boxes are
  short: no chapter-opening rule in CONTRIBUTING requires a separate page (ch17, 20, 33 now do the same after the
  narrower images). Not defects.

## Second look (final PDF of 06:2x), reader q3, PDF 285-426 (all 142 pages)
1. PDF 297 ch35 cardiothoracic surgeon: broken sentence "...and the last two 18 months of adult heart surgery and
   six of electives": "...and the last two years: 18 months of adult heart surgery and six of electives".
2. PDF 300 ch35: ~30 % blank below 35.8 "Subspecialties" (map moved to p.301 with the rest of 35.8).
3. PDF 352-353 ch42 obstetrician: "entry." alone at the top of p.353; the 42.5 table under the heading leaves a gap.
4. PDF 351 ch42 (minor): in 42.4 "Moving between countries" precedes the route diagram and table (moved by stint 22
   to fill a page): optional.
5. PDF 391 ch47 interventional radiologist (borderline): 23-25 % blank below 47.8 "Across." (map moved).

## Second look, reader q1, PDF 1-142 (all 142 pages)
1. PDF 53 ch4 geriatrician map: the "title" arrow still crosses the "3" of the "3-6 months" label: move the label
   along its arrow (pos=0.6, above).
2. PDF 95 ch10 cardiologist: caption "lying on her left side in a darkened outpatient room" vs the image (half-
   reclined on her back, bright room): reword the caption to match the image.
- Section-5 heading wording differs ("..., and where to train" in 64, 67-74 vs the template's wording): unify to the
  template heading.
- PDF 139 ch15 routes table NL: "3 + no figure found" reads oddly: write e.g. "3 years, then no figure found".
- Low priority: several "How it is measured" boxes split across a page break (PDF 50, 58, 62, 74, 79, 87, 90, 124,
  140): leave unless a split strands one line.

## Second look, reader q2, PDF 143-284 (all 142 pages)
1. PDF 222 ch25 clinical geneticist, 25.9: "Biomedical scientist (Book 8)": CAREER_LIST.md puts it in Book 4 (and
   ch16-18 say Book 4): fix the book number.
2. PDF 224 vs 230 ch26 psychiatrist: 26.1 counts liaison among England's seven specialties, 26.8 calls it a special
   interest of general psychiatry: check the ledger and use one status in both places.
- PDF 252 ch29 forensic psychiatrist 29.9: "forensic psychologist" without its book number: add (Book~12).
- Also check every "(Book N)" in Book 5 against CAREER_LIST.md with a script (career name -> book number).

## Second look, reader q4, PDF 427-568 (all 142 pages)
1. p469-470 ch58 oral surgeon: 58.7 heading + one-line intro at the page foot, chart tops p470 before the bullets.
2. p487-488 ch61 endodontist: pay table and chart split the 61.7 bullet list.
3. p529-530 ch67 clinical pharmacist: pay chart splits the 67.7 list.
4. p536-537 ch68 veterinary nurse: floats split the 68.6 "Agreements." sentence ("...plus an 8 %" | floats |
   "holiday allowance...").
5. p516 ch65 industrial pharmacist: the 65.5 training/selection table landed in 65.6.
6-8. p446 ch55, p454 ch56, p501 ch63: "given in the text after/below the chart" but the paragraph prints before the
   chart: reword so no position is claimed ("given in the text").
9. p512-513 ch65: France industry breakdown sums to 4,861 vs At a glance 4,126 pharmacists in industry: check the
   ledger (different measures? then say so; else fix).
10. (borderline) pp. 437, 451, 492, 555: 22-24 % blank.
11. Section-5 heading wording mixed (see q1): unify to "How selective it is, and where to study".
12. Captions ending on a lone word (p472 "them.", p484 "dam.", p502 "parity."); p448 "organisa-/tion."; ch55
    related careers "the coordinator's posts" leans on an earlier reference: make it self-standing.
13. p563 ch73: box says the Dutch specialised-vet scale was read "at 5 and 10 years" but only the 5-year cell is A
    (10-year is E): make the box say how the 10-year cell was estimated.

## Stint 24 (fixer, 2026-12-19): status of every second-look finding

Reader q3
1. FIXED: ch35 "...and the last two years: 18 months of adult heart surgery and six of electives".
2. FIXED: ch35 map of moves placed after "Senior posts" (before "Subspecialties"): it now fills the foot of 35.8's
   first page (PDF 300 no longer in the blank sweep).
3. FIXED: ch42 "The medical degree" shortened by a few characters ("In the US"): the paragraph fits in two lines on
   the 42.5 page, no "entry." left at the top of PDF 353.
4. LEFT (optional, as the reader marks it): ch42 "Moving between countries" before the route diagram is stint 22's
   page fill; moving it back reopens the gap.
5. LEFT (borderline, optional): ch47 PDF 391, 23-25 % below 47.8 "Across."; the map does not fit there, and moving it
   before "Across." risks a larger gap. No trivial fix.

Reader q1
1. FIXED: ch4 map label set on two lines ("3--6 / months") at pos 0.6 above its arrow: clear of the "title" arrow and
   of the box.
2. FIXED: ch10 caption "A cardiologist records an echocardiogram of a patient half-reclined on the couch, in a bright
   echo room." (image not changed).
- FIXED: section 5 heading "How selective it is, and where to study" in all 74 chapters (nine had "where to train":
  63-64 hospital pharmacist, 67, 68-74); TOC checked.
- FIXED: ch15 NL route cell "3 years, then no figure found" (as the Saudi row).
- NOT A DEFECT (low priority, by the reader's own rule): the measure boxes split across pages at PDF 50, 58, 62, 74,
  79, 87, 90, 124, 140 strand no single line (each piece two lines or more; checked in the PDF text).

Reader q2
1. FIXED: ch25 "Biomedical scientist (Book~4)".
2. FIXED: ch26 liaison: the ledger has both (psy:uk-hc lists liaison among England's seven psychiatry specialties;
   psy:uk-gen lists liaison, rehabilitation and substance misuse as special interests of general psychiatry). One
   status kept, the specialty: 26.8 now reads "England lists seven specialties of psychiatry, liaison psychiatry among
   them, with rehabilitation and substance misuse as special interests of general psychiatry"; 26.1 unchanged.
- FIXED: ch29 "forensic psychologist (Book~12)"; the same done for "clinical psychologist (Book~12)" in ch26 and ch28
  (CAREER_LIST.md, Book 12 Humanities).
- FIXED (check): scratchpad script book5/s24/bookcheck.py takes the career(s) named just before each "(Book~N)" in
  parts/book5 (the bold names of the same list item, else the words before) and looks them up in CAREER_LIST.md:
  85 mentions (120 career names checked), 0 mismatches after the fix (the only one was ch25's Book 8). Skipped as generic, not list entries:
  ch63 "Pharmacy technicians and assistants (Book~4)" (pharmacy technician is Book 4), ch65 "Chemists and laboratory
  scientists (Book~8)", ch66 "Laboratory and research scientists (Book~8)".

Reader q4
1. FIXED: ch58 `\FloatBarrier` before "Working conditions": the chart now ends 58.6 at the top of its page, 58.7
   follows it (PDF 469 about 17 % blank at the foot).
2. FIXED: ch61 the same: table and chart close 61.6 on one page, 61.7 starts below them with its whole list.
3. FIXED: ch67 the same: 67.7's list is no longer split by the chart.
4. FIXED: ch68 the pay table and chart moved after the "Agreements." paragraph, with `\FloatBarrier` before
   "Working conditions": the sentence runs on unbroken by floats; the measure box still precedes the table.
5. FIXED: ch65 the selection table placed right after the 65.5 heading, `\FloatBarrier` before 65.6: it now sits in
   65.5.
6-8. FIXED: "given in the text" (no position claimed) in ch55 measure box, ch56 dentist and ch63 community
   pharmacist (the three places that said "below the chart" or "in the text after the chart").
9. FIXED (different measures, now said): indph:fr-b gives 4,126 pharmacists in section B and four counts by
   function held (452 + 850 + 306 + 3,253 = 4,861). The ledger does not say why the functions exceed the head-count,
   so no reason is given: 65.1 now gives the 4,126 pharmacists, then "Counted by the function held, the section
   lists ...: these function counts add up to more than the number of pharmacists."
10. LEFT (borderline, optional): PDF 437, 451, 492, 555 at 22-24 %; no trivial fix.
11. FIXED: = q1 (heading unified).
12. FIXED: captions: ch59 "...while a parent stands behind the child, a hand on her shoulder." (matches the image);
    ch61 "...works on a molar under a rubber dam." (one line); ch63 chart caption "..., in thousands of international
    dollars a year, converted at purchasing-power parity." (last line two words); ch55 related careers "the health of
    a whole population." (no "organisa-tion") and the GP item "the primary care route to the posts that coordinate
    primary care teams" (self-standing).
13. FIXED: ch73 measure box: "the practices' specialised vet, group 13: its minimum at 5 years, and at 10 years the
    middle of its open scale, an estimate" (vsspec:nl-13, vsspec:nl-est-10).
