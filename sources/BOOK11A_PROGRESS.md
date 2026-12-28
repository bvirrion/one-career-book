# Book 11, half A: progress --- Law (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOKS_9-14.md`. Notes: `sources/notes/book11a.md`. Build: `tools/build_half.sh 11a`; gates: `tools/gates.sh book11a --log`.
Scaffold by the main session, 2026-12-23. This half has 27 careers. The other half (`BOOK11B_PROGRESS.md`, another writer): Compliance; Public administration.

**Next:** see the last line of this file.

## Step 0: shared research

Shared ledgers of this half: `sources/ledger/study-11a-<name>.md`, prefix `lawa` + letters (e.g. `lawapay`).

| ledger | prefix | status | rows |
|---|---|---|---|
| `study-11a-pay.md` | `lawapay` | done, grows with careers | ~60 |
| `study-11a-schools.md` | `lawasch` | done, grows with careers | 24 |

## Step 1: the 27 careers (slugs and prefixes fixed here: do not change them)


**Legal support** (`parts/book11/groups/legal-support.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | legal secretary | legal-secretary | legasec | done, all pages looked at | 8 | 52 | 22 (nl4 br2 id4 sa4 us4 uk4) |
| 2 | paralegal | paralegal | parale | done, all pages looked at | 8 | 43 | 13 (pt4 br4 id1 sa4) |
| 3 | court clerk | court-clerk | courcle | done, all pages looked at | 8 | 51 | 18 (pt2 id4 sa4 us4 uk4) |
| 4 | bailiff | bailiff | bailif | done, all pages looked at | 8 | 58 | 21 (nl4 pt2 id4 sa4 us4 uk3) |
| 5 | legal executive | legal-executive | legaexe | done, all pages looked at | 8 | 37 | 20 (pt4 br4 in1 id1 sa4 us4 uk2) |
| 6 | conveyancer | conveyancer | convey | done, all pages looked at | 8 | 48 | 25 (nl4 pt2 br4 in1 id4 sa4 us4 uk2) |

**Lawyers** (`parts/book11/groups/lawyers.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 7 | business lawyer | business-lawyer | busilaw | done, all pages looked at | 8 | 31 | 13 (nl2 br1 id2 sa4 us3 uk1) |
| 8 | trial lawyer | trial-lawyer | trialaw | done, all pages looked at | 8 | 31 | 16 (fr1 nl4 es2 br1 id1 sa4 us3) |
| 9 | criminal defence lawyer | criminal-defence-lawyer | crimlaw | done, all pages looked at | 8 | 29 | 15 (fr1 nl4 in1 id1 sa4 uk4) |
| 10 | family lawyer | family-lawyer | familaw | done, all pages looked at | 8 | 29 | 23 (fr2 nl4 es4 br1 id1 sa4 us3 uk4) |
| 11 | employment lawyer | employment-lawyer | empllaw | done, all pages looked at | 8 | 30 | 13 (nl2 es2 br1 id1 sa4 us3) |
| 12 | in-house counsel | in-house-counsel | incou | done, all pages looked at | 8 | 52 | 20 (nl4 pt4 br3 id1 sa4 us4) |
| 13 | patent attorney | patent-attorney | pateatt | done, all pages looked at | 8 | 45 | 25 (nl4 pt4 br4 in4 id1 sa4 us4) |
| 14 | notary | notary | notary | done, all pages looked at | 8 | 51 | 23 (nl2 pt4 br1 id4 sa4 us4 uk4) |
| 15 | mediator | mediator | mediat | done, all pages looked at | 8 | 47 | 27 (fr3 nl4 pt4 br4 in4 id4 sa4) |
| 16 | insolvency practitioner | insolvency-practitioner | insopra | done, all pages looked at | 8 | 67 | 21 (nl4 pt4 in4 id1 sa4 us4) |
| 17 | tax lawyer | tax-lawyer | taxlaw | done, all pages looked at | 8 | 39 | 11 (nl2 id1 sa4 us3 uk1) |
| 18 | intellectual property lawyer | intellectual-property-lawyer | intelaw | done, all pages looked at | 8 | 41 | 16 (nl2 es4 br1 id1 sa4 us3 uk1) |
| 19 | competition lawyer | competition-lawyer | complaw | done, all pages looked at | 8 | 33 | 13 (nl2 es4 br1 id1 sa4 uk1) |
| 20 | real estate lawyer | real-estate-lawyer | reallaw | done, all pages looked at | 7 | 22 | 14 (nl2 es4 br1 in1 id1 sa4 uk1) |
| 21 | immigration lawyer | immigration-lawyer | immilaw | done, all pages looked at | 7 | 34 | 18 (nl4 es4 br1 id1 sa4 uk4) |
| 22 | human rights lawyer | human-rights-lawyer | humalaw | done, all pages looked at | 8 | 26 | 9 (es1 in1 id1 sa4 uk2) |
| 23 | barrister | barrister | barris | done, all pages looked at | 8 | 29 | 10 (nl2 id1 sa4 uk3) |

**Courts** (`parts/book11/groups/courts.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 24 | prosecutor | prosecutor | prosec | done, all pages looked at | 8 | 37 | 10 (nl2 id4 sa4) |
| 25 | judge | judge | judge | done, all pages looked at | 8 | 25 | 6 (nl2 sa4) |
| 26 | court registrar | court-registrar | courreg | done, all pages looked at | 8 | 29 | 14 (pt2 id4 sa4 us3 uk1) |
| 27 | arbitrator | arbitrator | arbitr | done, all pages looked at | 7 | 26 | 17 (nl2 es4 id1 us4 uk1 br1 sa4) |

## Stints
- Stint 1 (2026-12-23, cut by the power failure): Step 0, careers 1--11, text repaired after the correction of 18:00.
- Stint 2 (2026-12-23, evening): estimate rows of the eleven careers name their input rows and cite their sources
  (`sources/notes/book11a-research/fix_est.py`); Hays removed from the shared ledger, no cell rested on it any more; all pages of the
  eleven looked at again; `fix_refs.py` keeps `\cref` only to careers in the group files (run it after each new career).
- Stint 2, later: careers 12--17 written; the Saudi guide of Michael Page withdrawn (contact details asked): all Saudi cells of the lawyers
  and paralegals are now E, from ZenHR's accountants times the ratio of lawyers to accountants (`lawapay:sa-acc, sa-ratio, sa-est-law,
  sa-est-bus, sa-est-para, sa-floor`). New careers cite no Michael Page guide at all (question open with the user); LHH and Adecco may be used.
- Workflow since career 13: one spec per career (`sources/notes/book11a-research/specs/<slug>.txt`) -> `mk.py` writes tex, people, prompt,
  ledger and CSV -> `finish.sh <slug>` builds the chapter and its page pairs -> look -> `chk.sh <slug>`. Edit the SPEC, not the tex, for careers
  13 onwards. Careers 1--12 have no spec: edit the files.

- Known and left: 11B's `regulatory-affairs-lawyer.tex` names the regulatory affairs specialist as Book 8, `bookref_check` says Book 5.
- Stint 2, end: careers 18--21 written, so ten new careers (12--21) in the stint. LHH Spain is on hold too: careers 18--21 rest on no LHH and no Michael Page figure
  (Spain from `lawapay:es-25`, all E). Careers of 1--17 that still cite them are listed in the report and found with
  `grep -l 'es-lhh' ...` and `grep -lE 'fr-mp|es-mp|in-firm|in-house' ...` on ledgers, CSV files and texts.

- Stint 3 (2026-12-23), last of this half: careers 22--27 written; estimated cells lowered in paralegal (29 to 13), legal executive (28 to 20),
  notary (31 to 23) and mediator (31 to 27); `number_check` gone through for the 27 careers (311 blocks, no wrong figure found; lengths of the degrees
  now cite rows: `lawasch:nl-ma`, `lawasch:sa-kau`, `lawasch:us-len`, `scideg:es-ba`, `dev:id-s1`, `dev:fr-master`, `dev:in-ug`; two lengths in the
  mediator table that no source gave were taken out). These marks are in the .tex only: **never rerun `mk.py`** on careers 12--27, edit the .tex.
- Half built 2026-12-23: 225 pages, errors 0, undefined 0, overfull 0; `gates.sh book11a --log` green; 0 pay twins; 0 thin; 0 wrong book numbers.

**Next:** nothing left for the writer. Main session: the illustrations from `images/book11/ai/batch_*.txt`; the two guides on hold (Michael Page, LHH Spain).
