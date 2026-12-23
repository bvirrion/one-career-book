# Book 7 (Maths and Computing) --- progress (writer's state file)

## SECOND RUN (2026-12-12): no studies, no finder; the 64 careers of CAREER_LIST.md (read this section first)

Brief: /tmp/claude-1000/s/776036432729/scratchpad/brief2_b7.md (copy of its rules in sources/BATCH_BOOKS_1_4_7.md,
"Second run"). One writer at a time, no subagents. Scratch: /tmp/claude-1000/s/776036432729/scratchpad/book7r/
(build.sh = lock + latexmk + gates; view.sh FIRST LAST = 130 dpi pages; step1.py = the Step 1 edits).

### Step 1 (done 2026-12-12)
- Studies 01-04 and finder.tex moved (mv, by name) to sources/removed-studies/book7/; study ledgers kept.
- book.tex: one \part per CAREER_LIST group, careers in list order; groups with no career yet are commented
  (``IT and the business''); each missing career is a `% ... (to write)` comment at its place.
- Ruling 13 in the 22 profiles: four shared country-by-country school tables (floats, figure[!htbp] +
  datedfloat), `parts/book7/schools/{computing,short-it,maths,physics}.tex`, drawn from the removed study chapters with
  their ledger ids (dev:, stmaths:, stphysics:, stcomp:, stitdip:, quant: rows); each profile's ``How selective''
  section opens with one sentence and \input's the tables of its routes; every \cref{ch:study:...} replaced by prose.
  Tables per career: short-it+computing (netadm, webdev, tester, dev, dba, cyber), short-it (itsup), computing
  (devops, gamep, embed, deng, mle), maths+computing (danal, dsci, airs), maths (stat, ora, act, quant, math),
  physics (phys, medphys). New careers reuse these files.
- Preface: fourteen books, parts = career groups, no Part I, no finder.
- Build: 202 pp, 0/0/0, gates green. Known: the school table floats to the top of the Pay page in DBA, data
  scientist, statistician (accepted for now; recheck in Step 3).

### Merges of 2026-12-12 (user, via the main session; CAREER_LIST.md updated): Book 7 = 59 careers
- Folded into IT support technician (paragraphs ``The first line: help desk analyst'' and ``The bench: computer
  repair technician'' in The job; PC support manager pay in Where it leads): help desk analyst, computer repair
  technician. Folded into DevOps and cloud engineer (paragraph ``Site reliability engineering''): SRE. Their
  profiles, people files, pay CSVs, image batches and images moved (mv, by name) to
  sources/removed-careers/book7/{careers,people,pay,images}/; their ledgers stay in sources/ledger/ as sources
  (comprep, helpdesk, sre rows cited by the hosts). Their pay tables are no longer printed.
- Dropped from the list: front-end, back-end, full-stack developer (paragraph ``Front end, back end, full stack'' in web
  developer, row webdev:pt-fs), test automation engineer (paragraph ``Test automation'' in software tester), MLOps
  engineer (paragraph ``MLOps'' in machine-learning engineer, row mle:all-mlops, source GC-MLOPS), survey
  statistician (paragraph ``Survey statisticians'' in statistician, row stat:us-census, source CENSUS-MS), IT
  consultant (dropped, nothing written). Their `(to write)` lines removed from book.tex.
- cloud-solutions-architect: the \cref to SRE removed; related careers now cref the software architect.

### Stint 4 (2026-12-12)
- \FloatBarrier added before ``Pay by experience'' in mainframe-developer, systems-software-engineer, data-scientist
  (school tables floated past the heading; detector: scratchpad/book7s4/floatcheck.py, which also flags false positives
  where the running head reads Pay but the table precedes the heading: game programmer, graphics programmer checked, fine).
  Mainframe now ends with Related careers alone on its last page (fix in Step 3).
- Accessibility specialist written (build 285 pp, 0/0/0, gates green).
- End of stint 4: accessibility specialist, IT business analyst, IT project manager, IT manager and scrum master
  written; `\part{IT and the business}` live. Last build 316 pp, 0/0/0, gates green (check_ledger 9256 rows), 5 AI stubs
  of mine. Next: chief technology officer (prefix cto), then CAREER_LIST order. Step 3 still to do (mainframe ends with
  Related careers alone on its last page; IT manager p.171 half empty before its two school tables).

### Stint 8 (2026-12-12)
- Sports analyst, astrophysicist, space scientist written: Step 2 COMPLETE (all careers of CAREER_LIST written).
  Last build: 440 PDF pages, 0/0/0, gates green (check_ledger 11032 rows), 54 careers, 17 AI stubs (3 new: sports
  analyst, astrophysicist, space scientist). Book pages: sports analyst 387-393, astrophysicist 403-409, space scientist
  418-424. Next: Step 3 (full page check at 130 dpi, one page per render; PDF to draft/).
  Layout lesson (stint 8): a school table (figure[!htbp], about half a page) that is deferred becomes a float page of its
  own, because at a page start LaTeX first tries a float page and the table passes floatpagefraction (0.5). It lands
  well only where it fits as h: right after the route diagram when the diagram sits at a page top. Step 3 could drop
  the p from [!htbp] in parts/book7/schools/*.tex (affects every career that inputs them) instead of per-chapter moves.
  Known small gaps: sports analyst p. 389 (a fifth empty before the route diagram), astrophysicist p. 407 and space
  scientist p. 422 (a fifth to a third empty above the unbreakable pay table).

### Step 3 (2026-12-12): DONE
- Full page check at 130 dpi (contact sheets of every page). School tables `[!htb]`; pay legend kept whole
  (`\interlinepenalty` in all 54 pay boxes); FloatBarrier before Pay in mobile app developer and DBA; school-table inputs
  moved after the route diagram in 8 careers; pentester diagram label fixed. Part-empty pages 34 -> 23 (details in
  sources/notes/book7.md). Final build 435 pp, 0/0/0, gates green (check_ledger 11322 rows, no AI stubs left), no table
  past Pay, no `??`. PDF copied to draft/one_career_book_7_maths-and-computing.pdf.

### Step 2: the new careers (list order; prefixes registered, checked free)

| # | career (list order) | slug | prefix | status | pages | rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | network engineer | network-engineer | neteng | done (stint 1) | 8 | 54 | 12 |
| 2 | cloud and solutions architect | cloud-solutions-architect | cloudarch | done (stint 1) | 7 | 48 | 11 |
| 3 | mobile app developer | mobile-app-developer | mobdev | done (stint 2; built, gates, pages viewed) | 8 | 55 | 26 (fr nl es br in sa: developer cell x PT mobile/back-end ratio; us 0, 10: mobile x developer growth) |
| 4 | software architect | software-architect | swarch | done (stint 2; built, gates, pages viewed) | 7 | 42 | 19 (nl es br sa, in 0/2-3, fr 10: developer cell x French architect/developer ratio) |
| 5 | systems software engineer | systems-software-engineer | syssw | done (stint 2; built, gates, pages viewed) | 7 | 33 | 24 (fr nl pt br in sa: developer cell x Spanish C/C++/Java ratio) |
| 6 | robotics software engineer | robotics-software-engineer | robosw | done (stint 3; built, gates, pages viewed incl. redrawn route diagram) | 8 | 64 | 31 (fr nl0-5 pt br in id sa: developer cell x US Salary.com robotics/developer ratio; uk 2-10 ASHE 2134 age; nl 10 CBS 0814) |
| 7 | ERP consultant | erp-consultant | erp | done (stint 3; built, gates, pages viewed) | 8 | 52 | 21 (nl0-5 br in id sa: developer cell x Spanish SAP SD/MM/Java ratio; fr 10 open band; nl 10 CBS 0813) |
| 8 | graphics programmer | graphics-programmer | gfxprog | done (stint 3; built, gates, pages viewed) | 7 | 41 | 35 (all but us, uk 0: developer cell x US Salary.com graphics/developer ratio; uk 2-10 ASHE) |
| 9 | compiler engineer | compiler-engineer | compeng | done (stint 3; built, gates, pages viewed) | 7 | 36 | 28 (fr nl pt br in id sa: developer cell x US Salary.com compiler/developer ratio) |
| 10 | mainframe developer | mainframe-developer | mainframe | done (stint 3; built, gates, pages viewed; outlook bullet removed, ruling round 6) | 7 | 48 | 36 (all but us: developer cell x 0.769, Salary.com benchmark mainframe programmer / Software Developer II, both 2-4 years) |
| 11 | accessibility specialist | accessibility-specialist | access | done (stint 4; built, gates, pages viewed) | 8 | 54 | 36 (fr nl es pt br in id sa: developer cell x US Salary.com accessibility/developer ratio at the same point; uk: US cell x WebAIM UK/US average ratio) |
| 12 | IT business analyst | it-business-analyst | itba | done (stint 4; built, gates, pages viewed; route diagram redrawn) | 7 | 53 | 29 (fr 10, es 0, nl, pt br in id sa: developer cell x French guide BA/developer ratio; nl 10 CBS 0813 x 2080; uk 2-10 ASHE 2133 x age profile) |
| 13 | IT project manager | it-project-manager | itpm | done (stint 4; built 0/0/0, gates, pages viewed) | 7 | 55 | 24 (nl br in id sa: developer cell x French application-PM/developer ratio; es 0; uk 2-10 ASHE 2131 x age profile) |
| 14 | IT manager | it-manager | itmgr | done (stint 4; built 0/0/0, gates, pages viewed) | 8 | 53 | 30 (developer cell x US Salary.com IT manager/developer ratio; es 0 and 10 Spanish guide ratio; nl 10 CBS 0533 x 2080; uk ASHE 2132 x age profile) |
| 15 | scrum master | scrum-master | scrum | done (stint 4; built 0/0/0, gates, pages viewed) | 8 | 43 | 26 (nl fr10 br in id sa: developer cell x French scrum master/developer ratio; es 0; uk ASHE 2131 x age profile) |
| 16 | chief technology officer | chief-technology-officer | cto | done (stint 5; built 0/0/0, gates, pages viewed) | 8 | 51 | 30 (nl br id sa, fr 2-3/5, es 0/10, in 0/2-3, us 2-3/5: IT manager cell x Spanish CTO/IT manager ratio; pt 0/2-3 back-end dev x PT CTO/dev ratio; uk ASHE 1137 x group 11 age profile) |
| 17 | business intelligence developer | business-intelligence-developer | bidev | done (stint 5; built 0/0/0, gates, pages viewed) | 7 | 47 | 21 (nl es id sa: developer cell x French BI developer/developer ratio; br 0/2-3/10 and in 0/2-3: own published point x US BI developer growth) |
| 18 | data architect | data-architect | darch | done (stint 5; built 0/0/0, gates, pages viewed) | 7 | 47 | 24 (nl pt br id sa, es 0, in 0/2-3: developer cell x Spanish data architect/Java ratio; fr 10 French ratio at 5--10, guide floor only) | | | |
| 19 | computer vision engineer | computer-vision-engineer | cveng | done (stint 5; built 0/0/0, gates, pages viewed) | 7 | 47 | 34 (all but US and Spain 2-3/5: machine-learning engineer cell x US computer vision/ML engineer ratio at the same point, 0.77 / 1.04 / 1.01 / 1.01; Spain 0 and 10: guide bands x US growth of the career) | | | |
| 20 | high-performance computing engineer | hpc-engineer | hpc | done (stint 6; built 0/0/0, gates, pages viewed) | 7 | 53 | 32 (all but fr, us: developer cell x US Salary.com HPC engineer/developer ratio 0.87/1.02/0.95/0.84; fr S: Inserm grid of study and research engineers) |
| 21 | computer scientist (researcher) | computer-scientist | compsci | done (stint 6; built 0/0/0, gates, pages viewed) | 7 | 4 (+ airs:/math: rows reused) | 0 (public scales reused from the AI research scientist; US Taulbee) |
| 22 | natural language processing engineer | nlp-engineer | nlpeng | done (stint 6; built 0/0/0, gates, pages viewed) | 7 | 46 | 36 (ML engineer cell x US Salary.com NLP/ML ratio) |
| 23 | penetration tester | penetration-tester | pentest | done (stint 6; built 0/0/0, gates, pages viewed) | 7 | 50 | 28 (es 0, sa 0/2-3/10, uk 2-10: own point x US growth; nl pt br in id, fr 10: developer x French pentester/developer ratio) |
| 24 | security engineer | security-engineer | seceng | done (stint 6; built 0/0/0, gates, pages viewed) | 7 | 42 | 23 (fr 10, es 0, in 0, sa 0/2-3/10, uk 0: own point x US growth or developer x French ratio; nl pt br id: developer x French cyber-engineer/developer ratio) |
| 25 | digital forensics analyst | digital-forensics-analyst | dforen | done (stint 7; built 0/0/0, gates, pages viewed) | 7 | 62 | 32 (fr nl es pt br id sa: developer cell x US Salary.com computer-forensics/developer ratio 0.95/0.95/0.97/0.86; us 0: level I x US developer growth; uk 2-10: ASHE 2135 x group 21 age profile; in S: Delhi FSL JSO cyber forensic, level 7 cells) |
| 26 | cryptographer | cryptographer | crypto | done (stint 7; built 0/0/0, gates, pages viewed; maths school table input after the route diagram so it is not a float page) | 7 | 46 | 36 (fr nl es pt br in id sa: developer cell x US Salary.com cryptologist/developer ratio 1.01/1.12/1.12/0.96; uk: ASHE 2135 x group 21 age profile; us G cryptologist hiring page) | | | |
| 27 | biostatistician | biostatistician | biostat | done (stint 7; built 0/0/0, gates, pages viewed) | 7 | 51 | 31 (nl es pt br in id sa uk: statistician cell x US Salary.com biostatistician/statistician ratio at 4-7 years, 1.018; us 0/2-3/10: own 4-7 point x US statistician growth) |
| 28 | model validation analyst | model-validation-analyst | modval | done (stint 7; built 0/0/0, gates, pages viewed; maths school table input after the qualifications table) | 7 | 40 | 32 (nl es pt br in id sa: developer x US Salary.com quantitative model validation/developer ratio 1.13/1.30/1.26/1.26, the 5-8 ratio at 10 years; uk: ASHE 2422 x group 24 age profile; fr G = MP quant row) |
| 29 | econometrician | econometrician | econom | done (stint 7; built 0/0/0, gates, pages viewed; maths school table input after the qualifications table) | 7 | 50 | 35 (fr nl es pt br in id sa: developer x US Salary.com econometrician/developer ratio 1.18/1.40/1.34/1.34; uk 2-3/5/10: ASHE 2433 x group 24 age profile; uk 0 G NCS) |
| 30 | sports analyst | sports-analyst | sportan | done (stint 8; built 0/0/0, gates, pages viewed; maths school table input inside How selective, after its first paragraph) | 7 | 55 | 34 (fr nl es pt br in id sa: data analyst cell x US Salary.com sport data analyst/data analyst ratio 0.97/1.13/1.17/1.20; uk 2-3/5: NCS starter x US sport data analyst growth) |
| 31 | astrophysicist | astrophysicist | astro | done (stint 8; built 0/0/0, gates, pages viewed; physics school table input right after the route diagram) | 7 | 21 (+ phys: rows reused) | 2 (us 5/10: Salary.com astronomer 2-4-year benchmark x US physicist growth); others S = physicist's public scales; us 0 G AIP postdocs; uk 0/10 G NCS astronomer |
| 32 | space scientist | space-scientist | spacesci | done (stint 8; built 0/0/0, gates, pages viewed; school table after the route diagram; What makes pay grow before the pay table, whose legend was split) | 7 | 11 (+ astro:/phys: rows reused) | 0 (us S: OPM GS-12 read by within-grade steps; others = astrophysicist's cells) |

Merged (stint 1 work kept as sources): computer-repair-technician (comprep), help-desk-analyst (helpdesk),
site-reliability-engineer (sre). Dropped: front-end, back-end, full-stack, test automation, MLOps, survey
statistician, IT consultant.

Stint 2 end (2026-12-12): build 238 pp, 0/0/0, gates green (check_ledger 8177 rows; 3 AI stubs: mobile app developer,
software architect, systems software engineer). Next: robotics software engineer. Book 7 now has 27 careers in the build.
Stint 3 end (2026-12-12): five careers written (robotics software engineer, ERP consultant, graphics programmer,
compiler engineer, mainframe developer); build 276 pp, 0/0/0, gates green (check_prose OK after adding `% ledger:` to
every ERP line naming SAP/Microsoft and dropping unledgered Oracle/Odoo; check_ledger 8632 rows; 5 AI stubs: the five
new careers). Unsourced superlatives removed in robotics, graphics, compiler, ERP. Book 7 now has 32 careers in the
build. Next: accessibility specialist (prefix access), then IT business analyst (uncomment `\part{IT and the business}`).
Pay recipe (stint 2): E = developer cell (data/pay/software-developer.csv) x ratio role/developer in one guide via
scratchpad/tools/est.py; French grid row of the developer for ratios: act:fr-g-dev; Spanish Java rows dev:es-g-2/5/10;
Spanish C/C++ rows embed:es-g-1/4/8. Layout: put ``What official statistics give'' and ``What makes pay grow''
between the measure box and the pay table when the table would leave a half-empty page.

## FIRST RUN (2026-12-11), history below

Entry `one_career_book_7_maths-and-computing.tex`; build `build/book7`; notes `sources/notes/book7.md`.
Run file `sources/BATCH_BOOKS_1_4_7.md`. Started 2026-12-11.

## Ledger prefixes (registered)

Studies: `stmaths` (mathematics and statistics), `stphysics` (physics), `stcomp` (computer science),
`stitdip` (short IT diplomas).
Careers: itsup, netadm, webdev, tester, dev (sample), devops, dba, cyber, danal, gamep, embed, deng, dsci, mle,
stat, act, ora, quant (sample), medphys, airs, phys, math (no collision with other books' prefixes, checked).

## Studies (Part I)

| # | file | label | status | pages | ledger rows |
|---|---|---|---|---|---|
| 1 | studies/01-mathematics-and-statistics.tex | ch:study:mathematics-and-statistics | done | 7 | 19 |
| 2 | studies/02-physics.tex | ch:study:physics | done | 6 | 21 |
| 3 | studies/03-computer-science.tex | ch:study:computer-science | done | 7 | 8 + dev: rows |
| 4 | studies/04-short-it-diplomas.tex | ch:study:short-it-diplomas | done | 5 | 13 + dev: rows |

## Careers (Part II)

| slug | prefix | status | pages | ledger rows | pay countries |
|---|---|---|---|---|---|
| it-support-technician | itsup | done (built, gates, pages viewed) | 6 | 56 | 10/10 (E: fr nl br id sa, in 0/2-3) |
| network-systems-administrator | netadm | done (built, gates, pages viewed) | 6 | 53 | 10/10 (E: nl br in id sa; fr 10 only) |
| web-developer | webdev | done (built, gates, pages viewed) | 6 | 52 | 10/10 (E: nl br id sa, in 0) |
| software-tester | tester | done (built, gates, pages viewed) | 6 | 54 | 10/10 (E: fr nl br in id sa) |
| software-developer | dev | sample reshaped (ruling 14) | | | 10/10 |
| devops-engineer | devops | done (built, gates, pages viewed) | 7 | 47 | 10/10 (E: br id, sa 10) |
| database-administrator | dba | done (built, gates, pages viewed) | 6 | 70 | 10/10 (E: es nl pt br in id sa, fr 10) |
| cybersecurity-analyst | cyber | done (built, gates, pages viewed) | 7 | 57 | 10/10 (E: nl br id, sa 10, fr 10) |
| data-analyst | danal | done (built, gates, pages viewed) | 7 | 53 | 10/10 (E: nl pt br in id sa) |
| game-programmer | gamep | done (built, gates, pages viewed) | 6 | 56 | 10/10 (E: all but us, uk 0) |
| embedded-software-developer | embed | done (built, gates, pages viewed) | 6 | 47 | 10/10 (E: all but es, us) |
| data-engineer | deng | done (built, gates, pages viewed) | 6 | 62 | 10/10 (E: br id, sa 5-10, fr 10) |
| data-scientist | dsci | done (built, gates, pages viewed) | 6 | 53 | 10/10 (E: nl br, id 0/10, sa 0-3/10, fr 10) |
| machine-learning-engineer | mle | done (built, gates, pages viewed) | 6 | 52 | 10/10 (E: nl pt br id, sa 0-3, es 10) |
| statistician | stat | done (built, gates, pages viewed) | 6 | 55 | 10/10 (fr 0 S; E: fr 2-10, nl es pt br in id sa) |
| actuary | act | done (built, gates, pages viewed) | 6 | 56 | 10/10 (E: fr 10, nl pt br id sa, in 0/2-3) |
| operations-research-analyst | ora | done (built, gates, pages viewed) | 6 | 49 | 10/10 (E: all but us, uk) |
| quant | quant | sample reshaped (ruling 14) | | | 10/10 |
| medical-physicist | medphys | done (built, gates, pages viewed) | 6 | 52 | 10/10 (uk S, us G 3 states; E: other 8) |
| ai-research-scientist | airs | done (built, gates, pages viewed) | 6 | 48 | 10/10 (G: us 2-10, es 0-5; E: rest) |
| physicist | phys | done (built, gates, pages viewed) | 6 | 53 | 10/10 (G: us, uk 0-3; E: rest) |
| mathematician | math | done (built, gates, pages viewed) | 6 | 47 | 10/10 (G: us 2-10, uk lecturers; E: rest) |

## Last build

2026-12-11 (end): whole book, 161 pp, 0 errors, 0 undefined, 0 overfull; `tools/gates.sh book7 --log` green (warning: 6 AI stubs, images for the main session); check_ledger OK (4012 rows).

## Next step

ALL 22 CAREERS DONE; Part II ordered by usual study length; section 5 of the four study chapters written; finder written (one page); preface given one sentence on estimates; full build and gates green. Whole-book page view done (three viewers on 2-up renders): fixed a missing space (software developer 12.5), a missing verb (study 1 sec. 5), tight labels in the two degree block charts, quant's unlinked related careers. Left for the main session (shared style): pay chart floats leaving half-empty pages (PDF 48, 66, 72, 91, 97, 136); reasoning-chart "100" label crossed when the group mean is 103-104 (ch. 5, 6). RUN COMPLETE; final report sent. AI prompts: never 'unrecognisable'; write 'ordinary natural faces, not any real person'; vary who/setting/angle (coordinator 2026-12-11). France now from MP-FR-TECH (scratchpad/tools/fr_mp.py; method in notes). Method per career: BLS OOH + NCS/Prospects (content), salary.com
level-I page (US experience table, one fetch), TPC role page (France; if no bands, E), MM London (UK), ES-MP-2026,
PT-LJ-2025, IN-MP-2025, Nextwo (SA), Aniday (ID); E = dev cell x ES (or UK) role/Java ratio via
scratchpad/tools/est.py (copy kept in notes). Pay-source tables: scratchpad/pay/README_paysources.md.

## Deeper pass (coordinator, 2026-12-11 afternoon; run file section "Deeper pass")

Order: (1) pay of every career, (2) profile depth (8-9 pp, 100+ ledger rows), (3) study chapters (10-15 pp).
Step 1 under way: seven research subagents, one per country group, write findings to
`scratchpad/deep/{nl,br,id,sa,in,es_pt,fr_uk_us}.md` (brief `scratchpad/deep/BRIEF.md`; scratchpad =
/tmp/claude-1000/s/776036432729/scratchpad). Depth research: six more subagents write `scratchpad/deep/depth_g1..g6.md` (brief `BRIEF_DEPTH.md`; g1 itsup netadm
webdev tester; g2 devops dba cyber gamep; g3 danal deng embed dsci; g4 mle airs ora; g5 act stat math; g6 medphys
phys). Then, per career: replace E cells with published figures, log what was
searched for each remaining E cell in `sources/notes/book7.md`, rebuild pay table, update the table below.
E cells before the pass (of 40 per career): itsup 18, netadm 21, webdev 17, tester 21, devops 9, dba 29, cyber 14,
dev 3, gamep 35, danal 24, deng 11, embed 32, ora 32, dsci 14, mle 19, act 23, stat 31, quant 26, airs 34, medphys 32,
phys 34, math 33 (total 512).

| career | pay pass | depth pass | pages | rows | E before -> after |
|---|---|---|---|---|---|
| physicist | done (public scales, 9 countries) | todo | | | 34 -> 0 |
| mathematician | done (public scales; US entry NSF SED) | todo | | | 33 -> 0 |
| ai-research-scientist | done (public research route; US entry NSF SED; ES 10 Hays) | todo | | | 34 -> 0 |
| medical-physicist | done (hospital scales and agreements) | todo | | | 32 -> 0 |
| statistician | done (official statisticians' scales, 7 countries; SA E kept) | todo | | | 31 -> 4 |
| actuary | done (FR survey at 10; BR CAGED O + E by US growth; NL R; IN body; PT/ID same-career bands E; SA E kept) | todo | | | 23 -> 17 (PT/ID E now from same-career bands) |

Build 14:50: 161 pp, 0/0/0, check_ledger OK, check_prose OK. Glance Pay lines and measure boxes rewritten for physicist,
mathematician, ai-research-scientist, medical-physicist, statistician, actuary (body prose still to revise in the depth
pass). Weekly plan 97 % at 14:33 (pause at 98 %, reset 19:00): no subagents spawned for the rest; next careers in this
order: quant, operations-research-analyst, then the IT careers by country method (NL WageIndicator R at 0/5 + CBS 86355
median at 10; UK ASHE T14; BR CAGED; ID Pranata Komputer S; SA E with searched log). Scratch tools:
/tmp/claude-1000/s/776036432729/scratchpad/tools/payput.py (PARTIAL=True mode added), glance.py; specs in scratchpad/spec.
| it-support-technician | done (NL WI R + CBS O; BR CAGED O + E; ID Pranata Komputer S) | todo | | | 18 -> 10 |
| network-systems-administrator | done (same methods) | todo | | | 21 -> 13 |
| web-developer | done (same methods) | todo | | | 17 -> 9 |
| software-tester | done (same methods) | todo | | | 21 -> 13 |
| devops-engineer | done (BR CAGED proxy; ID S) | todo | | | 9 -> 4 |
| database-administrator | done (ES Hays G; NL WI + CBS 08 E; BR; ID S) | todo | | | 29 -> 18 |
| cybersecurity-analyst | done (BR; ID S) | todo | | | 14 -> 9 |
| game-programmer | done (NL NBG R; BR CAGED proxy; UK ASHE 2134 + T20 E; ES INE 27 E) | todo | | | 35 -> 30 (UK and ES E now from official tables) |
| data-analyst | done (NL NBG R; BR CAGED) | todo | | | 24 -> 19 |
| data-engineer | done (BR CAGED) | todo | | | 11 -> 10 |
| data-scientist | done (NL NBG R; BR CAGED) | todo | | | 14 -> 9 |
| machine-learning-engineer | done (NL NBG R; ES 10 Hays G) | todo | | | 19 -> 14 |
| embedded-software-developer | done (FR metalworking A; NL WI + CBS 0814 O; BR CAGED proxy; UK ASHE E) | todo | | | 32 -> 24 (UK E now official-based) |
| operations-research-analyst | done (NL WI + CBS 071 E; BR CAGED; ES INE 24 E) | todo | | | 32 -> 29 (NL, ES E now official-based) |
| quant | searched, unchanged (sample chapter; nothing with years found; see notes) | todo | | | 26 -> 26 |
| software-developer | searched, unchanged | todo | | | 3 -> 3 |

Pay pass complete 2026-12-11 14:45. E cells: 512 -> 289 (sum of the "after" column). Glance Pay lines and measure
boxes rewritten for every career touched; body prose to revise in the depth pass.

Depth pass and study chapters started 14:50: seven forks of this writer, one per group (g1 itsup/netadm/webdev/tester;
g2 devops/dba/cyber/gamep; g3 danal/deng/embed/dsci; g4 mle/airs/ora; g5 act/stat/math; g6 medphys/phys; g7 the four
study chapters). Each writes its progress to /tmp/claude-1000/s/776036432729/scratchpad/forks/g<N>.md (merged here at
the end); builds serialized with flock on scratchpad/build.lock. software-developer and quant (sample chapters,
257 and 192 ledger rows) are not in the depth pass.

## State at the pause (sources/PAUSE created 14:54 at 98 % of the week; all forks stopped by 15:01)

Build 15:05: 184 pp, 0/0/0; check_ledger OK (5,899 rows), check_prose OK. Ten lost inter-sentence spaces (a
`.%` comment mid-paragraph) fixed in cyber, dba and devops. Pages = book page span from the toc.

| career | pay pass | depth pass | pages | ledger rows | E before -> after |
|---|---|---|---|---|---|
| it-support-technician | done | done (g1) | 8 | 121 | 18 -> 10 |
| network-systems-administrator | done | done (g1; pages 44, 46 viewed only) | 8 | 106 | 21 -> 13 |
| web-developer | done | TODO | 6 | 50 | 17 -> 9 |
| software-tester | done | TODO | 6 | 56 | 21 -> 13 |
| devops-engineer | done | done (g2; pages NOT yet viewed) | 7 | 102 | 9 -> 4 |
| database-administrator | done | done (g2; pages NOT yet viewed) | 7 | 101 | 29 -> 18 |
| cybersecurity-analyst | done | done (g2; pages NOT yet viewed) | 8 | 142 | 14 -> 9 |
| software-developer | searched | sample, not in pass | 8 | 257 | 3 -> 3 |
| game-programmer | done | TODO (glance still cites gamep:id-est-0, gamep:br-est-10: rows exist) | 6 | 46 | 35 -> 30 |
| data-analyst | done | done (g3) | 8 | 108 | 24 -> 19 |
| data-engineer | done | TODO | 6 | 41 | 11 -> 10 |
| embedded-software-developer | done | TODO | 6 | 42 | 32 -> 24 |
| operations-research-analyst | done | TODO | 6 | 47 | 32 -> 29 |
| data-scientist | done | TODO | 6 | 39 | 14 -> 9 |
| machine-learning-engineer | done | done (g4; 7 pp, short of 8-9) | 7 | 100 | 19 -> 14 |
| actuary | done | done (g5) | 8 | 116 | 23 -> 17 |
| statistician | done | TODO | 5 | 40 | 31 -> 4 |
| quant | searched | sample, not in pass | 9 | 192 | 26 -> 26 |
| ai-research-scientist | done | done (g4; 7 pp) | 7 | 102 | 34 -> 0 |
| medical-physicist | done | done (g6; final layout NOT yet viewed) | 8 | 103 | 32 -> 0 |
| physicist | done | done (g6; 7 pp; final pages NOT viewed) | 7 | 100 | 34 -> 0 |
| mathematician | done | TODO | ~5 | 30 | 33 -> 0 |

E cells: 512 -> 290 in all. Study chapters: not started (6/5/6/4 pp; research facts gathered in forks/g7.md).

To resume (after the weekly reset): (1) depth pass for web-developer, software-tester (g1 inputs), game-programmer
(g2), data-engineer, embedded, data-scientist (g3; check deng:uk-st1386-fund, dsci:fr-apec-bigdata-sect), OR analyst
(g4), statistician, mathematician (g5; drop stat:id-stis, stat:fr-att-bond, stat:uk-scot, math:fr-insed-maths);
(2) study chapters from forks/g7.md; (3) view the unviewed pages above; (4) gates; (5) final report. Fork notes and
helper tools: /tmp/claude-1000/s/776036432729/scratchpad/forks/g1-g7.md, scratchpad/g1/ledadd.py, g3/addrows.py,
tools/ledadd.py (the scratchpad may be cleared by a reboot; the research files are in scratchpad/deep/).

## Second writer (2026-12-11 evening, after the reset; no subagents, no forks)

Tools (scratch, may be cleared): /tmp/claude-1000/s/776036432729/scratchpad/book7b/addrows.py DEPTH.md SLUG IDS
(rows by id from a depth research file, `old=new` re-keys, `M|id|q|v|unit|KEY` manual rows, `S|KEY|title|URL`
sources); build.sh (lock + latexmk + gates); view.sh FIRST LAST (130 dpi, one page per file). Book page = PDF page - 9.
Depth research inputs: scratchpad/deep/depth_g1..g6.md (copied into sources/notes/book7-research/ at the end).
Flagged rows (deng:uk-st1386-fund, dsci:fr-apec-bigdata-sect, stat:id-stis, stat:fr-att-bond, stat:uk-scot,
math:fr-insed-maths, gamep:in-act, gamep:br-* Canaltech, tester:istqb-passest) are never added to a ledger.

| career | depth pass | pages (book) | ledger rows before -> after | pages viewed |
|---|---|---|---|---|
| web-developer | done | 8 (40-47) | 50 -> 108 | yes |
| software-tester | done | 7 (48-54) | 56 -> 110 | yes |
| game-programmer | done | 7 (85-91) | 46 -> 97 | yes |
| data-engineer | done | 7 (100-106) | 41 -> 89 | yes |
| embedded-software-developer | done | 7 (107-113) | 42 -> 84 | yes (re-viewed after the needspace fix) |
| data-scientist | done | 7 (120-126) | 39 -> 80 | yes |
| operations-research-analyst | done | 7 (114-120) | 47 -> 85 | yes |
| statistician | done | 7 (143-149) | 40 -> 89 | yes |
| mathematician | done | 7 (181-187) | 30 -> 95 | yes |

### Second writer, close (2026-12-11 night)

Final build: 197 pp, latexmk 0, errors 0 / undefined 0 / overfull 0, check_prose OK, check_ledger OK,
`tools/gates.sh book7 --log` green. Book pages after the last build (book page = PDF page - 9):

| career | pp (book) | ledger rows |
|---|---|---|
| web-developer | 41-48 (8) | 108 |
| software-tester | 49-55 (7) | 110 |
| game-programmer | 86-92 (7) | 97 |
| data-engineer | 101-107 (7) | 89 |
| embedded-software-developer | 108-114 (7) | 84 |
| operations-research-analyst | 115-121 (7) | 85 |
| data-scientist | 122-128 (7) | 80 |
| statistician | 144-150 (7) | 89 |
| mathematician | 182-188 (7) | 95 |

Study chapters: mathematics and statistics 3-8 (6 pp, 34 rows), physics 9-13 (5 pp, 20), computer science 14-20
(7 pp, 12), short IT diplomas 21-24 (4 pp, 13). NOT at the 10-15 pp of ruling 13: added only a "Grants and loans"
block in section 2 of chapters 1-3 (France fees and bourses, DUO, Spanish becas, IIT Bombay fee and IIT Mandi
remission, KSU stipend, College Board 2026-27, England student finance, Brazil free public tuition) and
Studiekeuze123 / NCES destination figures. Still to do: admission figures (Parcoursup, Mon Master, UCAS, FUVEST,
JEE, ITB/UGM, Qudurat), more destination figures, the short-IT chapter (grants for short diplomas not verified).

Layout: `\needspace{0.45\textheight}` before every career's Pay by experience heading (the pay table is an
unbreakable box, so the heading was stranded on several pages); `\enlargethispage` at the end of the physics study
chapter. Finder and section 5 of the study chapters checked against each other (data engineer added to maths; IT
support, operations research analyst and quant added to computer science). Part II order unchanged (finder = book.tex).

Page check: every page I changed was looked at at 130 dpi, one page per render; the rest of the book was scanned
as text, page by page (stranded last-line headings, pages under 22 lines, missing spaces after punctuation): no
defect left except deliberate end-of-chapter pages (Related careers alone on the last page of web developer and
data analyst). The five reasoning charts carry the coordinator's values (checked from the text of the pages;
medical physicist also looked at). NOT done: a one-image-per-page look at the pages not changed in this pass.

Research kept: sources/notes/book7-research/depth_g1-g6.md and country_*.md (copies of the scratchpad files).

## Finishing pass (2026-12-11, third writer)

Study chapters, pages (book) and ledger rows before -> after:
- mathematics and statistics: 6 pp (3-8), 34 rows -> 9 pp (3-11), 47 rows. Added Mon Master (national, sciences
  fondamentales), Unicamp, JAM, UGM, KSU 30/30/40, Imperial UG/PG; a master's-entry table; an applicants-per-place
  chart (log scale, derived row stmaths:ratios); Scottish/English LEO five years on with a chart; IPDoc doctors; NL
  econometrics; US SED doctorates; AQU Catalonia; ITS Surabaya; a destinations summary table; US pay chart of the
  careers (BLS rows already in the career ledgers).
- physics: 5 pp (9-13), 20 rows -> 9 pp (12-20), 25 rows. IOP accreditation framework (paragraph + table), JAM,
  KSU, Imperial; applicants-per-place chart (stphysics:ratios); master's-entry table; UK jobs chart; LEO; SED
  doctorates with a chart by field; IPDoc sector chart; NL alumni survey with a comparison table; Técnico; ITS;
  AQU; destinations summary table; US pay chart.
- computer science: 7 pp (14-20), 12 rows -> 9 pp (21-29), 21 rows. CS2023 core-hours chart, Mon Master, UGM,
  KSU, Imperial; applicants-per-place chart (stcomp:ratios); LEO; SED; Técnico; ITS (wait and pay); AQU;
  destinations summary table; US pay chart.
- short IT diplomas: 4 pp (21-24), 13 rows -> 8 pp (30-37), 29 rows. Rewritten: BTS blocks (RNCP40792) with a
  table, DAW hours chart, British HNC/HND (Pearson 2027), per-country selectivity for all ten, InserJeunes BTS,
  Spanish FP affiliation, Dutch Ad, BLS by diploma (chart), IPCB places, PNJ Jakarta tracer study with a table,
  a destinations chart and summary table, US pay chart.
Still short of 10 pp each; no national destination figures found for Brazil, India, Saudi Arabia (all three
studies), Portugal (maths, short IT), Spain (short IT is covered; university only via Catalonia's AQU).

Page check (every page viewed once at 130 dpi, one page per render; final build 206 PDF pages, 0/0/0, gates green,
ledger 7164 rows, check_prose OK; PDF copied to draft/). Fixes:
- all 22 careers: pay chart placed after the measure box (the box was split around the chart float).
- half-empty page before Pay by experience (pay table did not fit): measure box placed before the pay table in
  OR analyst, data scientist, statistician, medical physicist, physicist, mathematician (medical physicist also has
  "What makes pay grow" before the table).
- route figure moved to the end of Routes in (gap after the routes table): medical physicist, physicist, mathematician.
- sparse last pages removed: web developer, data analyst, actuary (repeats and a few side details cut, with their
  ledger ids); orphan lines removed in AI research scientist and physicist.
- split pay legends: IT support technician, software developer.
- text: percent spacing normalised (~260 places); 8am/6pm -> 8 a.m./6 p.m.; year ranges with en dash (20 places);
  "a quarter" -> "nearly a quarter" where the figure is 23-24 %; "36.0 % all of them" -> "for all of them" (two
  chapters); one unsupported clause dropped in software developer.
Accepted as is: small bottom gaps where a table or figure cannot split (data engineer, ML engineer, AI research,
DBA, mathematician 26.4) and short last pages at chapter ends.
