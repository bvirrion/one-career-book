# Book 9, Finance: closing pass (one agent, started 2026-12-23 22:12)

Brief: "The closing brief" of `BATCH_BOOKS_9-14.md`. One line per step done. From now on `parts/`, `data/pay/` and `sources/ledger/` are the truth:
never rerun `mk.py`, `gen.py` (9B) or `chap.py`, `epatch.py` (9A). Helpers of this pass: `sources/notes/book9-closing/`.

- Step 1, joined: *Related careers* of all 65 (own book `\cref`, others "(Book N)"), one or two careers of the other half added (`related.py`).
- Step 4a, labels: 126 cells of neighbouring jobs or assumed grades S/A/G -> E in 38 careers (`relabel.py`, rows `<prefix>:<cc>-est-near`; done, do not rerun). France: bank teller
  E -> O and personal banker G -> O (INSEE 545B and 467A name the titles). Equity research/India: 5 years on an investment specialist (E), the lead's pay only at 10 (G) (`fixpay1.py`, done).
  To do: measure boxes of these careers, glance "Pay" lines of all 65 (`glance.py` of 9A), then a search for the most estimated careers.
- Brazil: pay stated in CVs by title (vagas.com.br career map) for 14 careers (`brazil.py`, done, values in `src/`); glance "Pay" lines of all 65 written by `glance.py` (one form, true lowest and highest).
- Days: hours in one form ("8.30.") in all 30 chapters of half A (`days9a.py`), invented details taken out of 9 of them (`days9a_text.py`). Measure boxes: plain title, true number of estimated cells in all 65 (`ed.py`).
- Step 3, numbers: all 267 number_check blocks read against their rows (days' hours left out): 1 wrong figure (relationship manager, average pay for large firms: 13,000 more, not 10,000), 2 rewordings ("crisis of 2008"), degree rows added to the route tables (`lengths.py`, `routetab.py`, both done), route tables of half A in the head and form of half B, "none found" cells out.
- Half B days: hours only (`days9b.py`, done).
- Step 5, text of half B: mortgage-underwriter, claims-handler, fraud-investigator, loss-adjuster, property-valuer, reinsurance-broker, insurance-underwriter rewritten (`txt/01`-`06`), days of the rest corrected (`days9b_text.py`),
  `\cref` at the first mention in the paragraph on neighbouring jobs (`crefs.py`, done), chapters under 2,300 words lengthened and shared paragraphs reworded (`txt/07`, `08`).
- Step 6: robots_ok over all ledgers: 1 CLOSED (academictransfer.com, the allowed exception), 23 UNKNOWN (bls.gov, rbi.org.in, amf-france.org ...: robots.txt itself refused or no answer). Barred rows taken out: builtin.com (3, product-controller),
  cfainstitute.org (3, financial-analyst). LEFT for a ruling: governmentjobs.com (59 rows, 13 careers of half B; 9A read its terms: robots and scraping forbidden; 35 ledgers of the series cite it).
- Coordinator's message (22:46): five hosts closed by robots.txt (sidbi.in, bndes.gov.br, latestlaws.com, vestibular.unesp.br) to replace; seven lessons of Book 11 to check (glance pay form, India guides/allowance, French ages and agreement floor, 10-year cells, lakh/crore, "The job" and single employers, school tables). IN PROGRESS. DONE:
  - Closed or barred sources replaced (fix13--fix16, all run): sidbi, bndes, latestlaws, unesp (now UDESC and UFSC), bankofbaroda (now Union Bank, Indian Overseas Bank, Punjab and Sind Bank, State Bank); news, blog and coaching sites as well. `robots_ok.py` over all addresses behind Book 9's cells and sentences: only academictransfer.com CLOSED (allowed).
  - Lesson 1: `glance.py` writes "From X a year (country) to Y (country) at the start; after ten years from ... to ..." in all 65; glance_check 0 WRONG. Lesson 2: 22 boxes name the Indian guide as a recruiter's guide for large firms (fix17). Lesson 4: heads' pay in the last column said in 5 boxes (fix18); kinds of three cells aligned.
  - Lesson 7: `schools.py --write` (RUN, do not rerun; then schools2.py): school tables of all 65 from a pool of ledger facts; the 30 chapters of half A had none; no two chapters share more than four rows; column "Places, applicants or marks".
  - Lesson 6: "The job" of four chapters led by the general statement (fix19).
  - Lesson 6, employers: 115 sentences no longer repeat an employer's name (fix20, fix21, fix23, all run). Chapter ends of three lines gone in investment-analyst, private-equity-associate, product-controller (fix22);
    measure boxes that left one line on the next page shortened (portfolio-manager, equity-research-analyst, sales-trader, mergers-and-acquisitions-analyst, chief-financial-officer: fix24).
  - Estimated cells: 1,493 (1,497 after relabelling). All contact sheets of half A and most of half B looked at.
  - fix25 (run): chapter ends and boxes of portfolio-manager, private-equity-associate, sales-trader, chief-financial-officer; joined paragraphs need a space before `% ledger` (5 places repaired).
- Every page of the book looked at on contact sheets (62 dpi), the changed pages again at 75 dpi.
- LEFT for the main session: ruling on governmentjobs.com; 30 illustrations still stubs; reading by somebody else.
