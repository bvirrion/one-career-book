# CLAUDE.md — one-career-book

The One Career Book: one reference book of careers (planned ~300, in ~25 families) for students choosing a career, in
English first. For each career: the job day to day, the routes in, pay, hours and conditions, progression, related careers,
for ten countries (France, Netherlands, Spain, Portugal, Brazil, India, Indonesia, Saudi Arabia, United States, United
Kingdom). Plan of record: the Careers row of `../future_books.md`. Size estimate, the chosen structure (13 books by study type, each opening with its studies; user 2026-12-11) and the user's decisions so far: `CAREER_PLAN.md`. Conventions: `CONTRIBUTING.md`; family style:
`../book_style.md`.

- **State (2026-12-10, before the books): samples stage.** Five careers (nurse, electrician, software developer, secondary-school teacher,
  quantitative analyst), one profile each (the two-page cards were dropped), revised over six rounds of user
  rulings (CONTRIBUTING.md rulings 1-11; round 6, 2026-12-11: no outlook section, no per-country prose in Routes in). Run file: `sources/SAMPLES_RUN.md`. Review PDFs in the gitignored `draft/`.
  Nothing is committed.
- **Books 1, 4, 7 written (2026-12-11, closed "verified, not read"):** Book 1 Building Trades 176 pp, Book 4 Nursing and
  Therapy 157 pp, Book 7 Maths and Computing 206 pp; 58 careers, 12 study chapters, 0/0/0, gates green, PDFs in
  `draft/`. One Opus 5.5 writer per book at a time (fresh writers resumed from `sources/BOOK<N>_PROGRESS.md`); run file
  `sources/BATCH_BOOKS_1_4_7.md`. Entries `one_career_book_<N>_<slug>.tex`, files `parts/book<N>/`; the four samples
  moved into their books (teacher stays in `parts/samples/`; the combined samples entry is retired); rulings 13-14 in
  CONTRIBUTING.md. Approved pay tables in `data/derived/` (`PAY_DATA.md`).
- **Second run (2026-12-12/13, CLOSED "verified, not read"):** the study chapters were dropped and the three books rewritten
  to the full `CAREER_LIST.md` (14 books, 1,000 careers; 196 marked *(written)*): Book 1 78 careers 596 pp, Book 4 63
  careers 486 pp, Book 7 54 careers 435 pp; every page looked at (Step 3), every illustration reviewed, 0/0/0, gates
  green, PDFs in `draft/`. Run log at the end of `sources/BATCH_BOOKS_1_4_7.md`; brief `sources/BRIEF_SECOND_RUN.md`.
  `check_prose.py` rejects "not searched". Open: three Book 1 merges await the user (see `CAREER_PLAN.md`).
- **Book 6, Engineering (2026-12-16)** has a 559-page English first draft in `draft/`, written with ChatGPT/Codex, not by Claude (user, 2026-12-19); it has no run file or log in `sources/`. The 78 careers follow
  the six groups in `CAREER_LIST.md`. The chapter index in `sources/BOOK6_PROGRESS.md` links to the profiles,
  ledgers and pay data. See `sources/notes/book6/README.md` for the limitations of the 2,838 estimated pay
  entries. Independent editorial review and a full page-by-page proofread are still open.
- **Book 5, Medicine (2026-12-18/19, CLOSED "verified, not read")**: 74 careers in eight parts (general and
  family medicine, medical specialties, surgery, diagnostics, medicine beyond the clinic, dentistry, pharmacy,
  veterinary science), 568 pp, 0/0/0, gates green, PDF in `draft/`; no merges (user). Written by one Opus 5.5 writer
  at a time in 20 relayed stints, then a whole-book pass and two page-by-page looks by read-only readers (all 568
  pages twice, about 85 findings fixed). Run file `sources/BATCH_BOOK_5.md`, state `sources/BOOK5_PROGRESS.md`,
  findings `sources/notes/book5-step3-findings.md`. User rulings in the run: no NRMP figure (its data may not be used
  with AI; US selection now from ACGME counts), and more generally no source whose terms forbid AI use. Weakest: many
  E pay cells (dental specialists, industry pharmacists, farm/equine/zoo vets reuse a parent career's table, said
  in print).
- **Books 2, 3 and 8 (2026-12-22/23, CLOSED "verified, not read")**: Industrial Trades 84 careers 677 pp, Service Trades 74
  careers 565 pp, Sciences 86 careers 683 pp; 0/0/0, gates green, PDFs in `draft/`, all careers of the list kept (user). One
  Opus 5.6 writer per book at a time, the three books side by side; then one read-only page reader per book (101, 153 and
  212 findings) and one fixer. Run file `sources/BATCH_BOOKS_2_3_8.md` (its brief is stricter than CONTRIBUTING.md and is the
  one to copy for the next books), state `sources/BOOK{2,3,8}_PROGRESS.md`, findings `sources/notes/book{2,3,8}-step3-findings.md`.
  Rules added in the run: a pay table prints "the job does not exist here" where a job is illegal or absent (user); national
  pay figures go before one employer's scale; neighbouring careers stand on the same kind of source; no British cell below
  24,780 pounds for a full-time year; no source closed by robots.txt. New checks: `tools/pattern_check.py`, `pay_check.py`,
  `pay_twins.py`, `number_check.py`, `bookref_check.py`, `profile_size.py`, `robots_ok.py` (book number as argument).
  Two spreadsheets still await a yes (list in the run file). The closed sources of the older books were replaced on 27 December 2026. Falling pay in Books 5, 6 and 7 and the pay lines of Books 5 and 6 were corrected the same evening (`sources/CLOSED_SOURCES_RUN.md`, last section).
- **Books 9 to 14 (2026-12-23/27, CLOSED "verified, not read")**: Finance 65 careers 536 pp, Business and Management 80, 664 pp, Law 50,
  397 pp, Humanities 79, 619 pp, Arts and Design 77, 601 pp, Academies 58, 463 pp; all 409 careers kept (user); 0/0/0, gates green,
  PDFs in `draft/`. Two Opus 5.6 writers per book, a closing pass, two page readers and fixers per book; every picture looked at. Run file
  `sources/BATCH_BOOKS_9-14.md`. **The series is complete: 14 books, 1,000 careers**; `tools/gates.sh all --log` exits 0. New checks:
  `tools/glance_check.py`, `colour_check.py`; `pay_check.py` repaired (it reads the group files). Open for the user: many estimated pay cells (marked E), the reading by fresh readers.
- **Closed sources replaced (2026-12-27, user):** every figure and fact of Books 1 to 8 that rested on a site barring robots or AI has an open
  source or is gone (about 370 careers), and nine British starting salaries were corrected; rules, barred hosts and good hosts in
  `sources/CLOSED_SOURCES_RUN.md`. **After deleting ledger rows, compare `tools/number_check.py` before and after**: sentences outlive their row.
- **User decisions (2026-12-10):** the ten countries above (personal finance's list); a reference book, no exercises;
  samples first; profiles only (cards dropped); pay in local currency + USD; schools named with their selectivity.
- **Data:** every figure in `sources/ledger/<slug>.md`; pay from any published source, each cell labelled by kind, and
  estimated (marked E, method in the ledger) where nothing is published, so that no pay cell is empty; pay printed per
  year, in local currency and US dollars (2025 market rate), the chart at PPP; no dataset download without the user's yes. PPP factors are the World Bank's
  (`data/derived/ppp_private_consumption.csv`, copied from the economics series' approved WDI download).
- **Build** with TeX Live 2026: `PATH=~/texlive/2026/bin/x86_64-linux:$PATH latexmk <entry>.tex`; gates
  `tools/gates.sh <slug> --log` or `tools/gates.sh all --log`.
- **Release:** pushing a `v*` tag runs `.github/workflows/release.yml`: one build job per book, the log gate (0 errors, 0 undefined, 0
  overfull), then a GitHub release with the fourteen PDFs. A new book or edition is added to `matrix.edition` there. The README's sibling and PDF
  tables and the erratum form are generated by `../one-course-marketing/github/readme_blocks.py one-career-book siblings|table|errata`.
- **Weekly limit:** `sources/PAUSE` stops the writers; created by `tools/usage_watch.sh` at its THRESHOLD (default 65 % for the current run; user 2026-12-13).
- **Never** commit; download a dataset without approval; name an employer as a choice; advise; print anything personal.
  Universities, schools and programmes ARE named, with their selectivity (user, 2026-12-10).
