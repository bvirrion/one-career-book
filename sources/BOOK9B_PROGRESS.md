# Book 9, half B: progress --- Finance (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOKS_9-14.md`. Notes: `sources/notes/book9b.md`. Build: `tools/build_half.sh 9b`; gates: `tools/gates.sh book9b --log`.
Scaffold by the main session, 2026-12-23. This half has 35 careers. The other half (`BOOK9A_PROGRESS.md`, another writer): Banking; Markets and investment.

**Next:** career 36 (closing checks).

## Step 0: shared research

Shared ledgers of this half: `sources/ledger/study-9b-<name>.md`, prefix `finb` + letters (e.g. `finbpay`).

| ledger | prefix | status | rows |
|---|---|---|---|
| study-9b-schools.md | finbsch | written 2026-12-23 | 21 |
| study-9b-accounting.md | finacc | written 2026-12-23 | 22 |
| study-9b-onet.md | finonet | written 2026-12-23 | 30 |
| study-9b-onet2.md | finons | written 2026-12-23 (stint 3) | 55 |
| study-9b-insurance.md | finins | written 2026-12-23 (stint 3) | 25 |
| study-9b-wa.md | finwa | written 2026-12-23 | 148 |
| study-9b-pay.md | finbpay | written 2026-12-23, Saudi guide removed the same day | 40 |

**Pay is written by a generator**: one spec a career in `sources/notes/book9b-research/specs/<slug>.py` (own rows, sources, pay by country),
then `python3 -I sources/notes/book9b-research/gen.py <slug>` writes `sources/ledger/<slug>.md` and `data/pay/<slug>.csv` (estimate rows with their
formula included) and prints the ledger list of the measure box. Change the spec, never the two outputs. The scale library is in the notes.

## Step 1: the 35 careers (slugs and prefixes fixed here: do not change them)


**Operations** (`parts/book9/groups/operations.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | fund administrator | fund-administrator | fundadm | done 2026-12-23 | 8 | 51 | nl4 pt4 br4 in3 id1 sa3 us4 (23) |
| 2 | investment operations analyst | investment-operations-analyst | inveanal | done 2026-12-23 | 8 | 51 | nl4 pt4 br4 in3 id4 sa3 us2 (24) |
| 3 | product controller | product-controller | prodcon | done 2026-12-23 | 8 | 42 | nl4 pt4 br4 in3 id1 sa4 us4 (24) |
| 4 | pension administrator | pension-administrator | pensadm | done 2026-12-23 | 8 | 47 | nl2 es4 pt4 br3 in4 id4 sa4 (25) |
| 5 | settlements analyst | settlements-analyst | settana | done 2026-12-23 | 8 | 46 | nl4 pt4 br4 in3 id1 sa4 us3 (23) |
| 6 | regulatory reporting analyst | regulatory-reporting-analyst | reguana | done 2026-12-23 | 8 | 45 | nl4 pt4 br4 in3 sa4 us4 (23) |

**Accounting and audit** (`parts/book9/groups/accounting-and-audit.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 7 | accounts clerk | accounts-clerk | accocle | done 2026-12-23 | 8 | 34 | pt4 br4 in4 id4 sa4 (20) |
| 8 | bookkeeper | bookkeeper | bookke | done 2026-12-23 | 8 | 36 | nl4 pt4 br4 in4 id2 sa4 (22) |
| 9 | payroll administrator | payroll-administrator | payradm | done 2026-12-23 | 8 | 42 | es4 pt4 br4 in4 id1 sa3 us2 (22) |
| 10 | credit controller | credit-controller | credcon | done 2026-12-23 | 8 | 39 | pt4 br4 in2 id4 sa4 (18) |
| 11 | accounting technician | accounting-technician | accotec | done 2026-12-23 | 8 | 44 | fr1 nl4 pt4 in4 id4 sa4 us2 (23) |
| 12 | management accountant | management-accountant | manaacc | done 2026-12-23 | 8 | 39 | nl4 pt4 br4 in1 id4 sa3 (20) |
| 13 | chartered accountant | chartered-accountant | characc | done 2026-12-23 | 8 | 42 | nl4 pt4 in1 id2 sa3 (14) |
| 14 | external auditor | external-auditor | exteaud | done 2026-12-23 | 8 | 48 | nl4 es4 pt4 br4 in1 id4 sa3 (24) |
| 15 | internal auditor | internal-auditor | inteaud | done 2026-12-23 | 8 | 50 | pt4 br4 in1 id1 sa3 uk1 (14) |
| 16 | IT auditor | it-auditor | itaud | done 2026-12-23 | 8 | 50 | fr3 es4 pt4 br4 in1 id1 sa4 uk2 (23) |
| 17 | forensic accountant | forensic-accountant | foreacc | done 2026-12-23 | 8 | 53 | nl3 es4 pt4 in4 id2 sa4 uk1 (22) |
| 18 | tax adviser | tax-adviser | taxadv | done 2026-12-23 | 8 | 44 | es1 pt4 in1 id1 sa4 us2 (13) |
| 19 | financial analyst | financial-analyst | finaanal | done 2026-12-23 | 8 | 48 | fr1 nl1 es4 pt4 in1 id2 sa3 us1 (17) |
| 20 | treasury analyst | treasury-analyst | treaana | done 2026-12-23 | 8 | 44 | nl1 pt4 br4 in1 id2 sa4 us1 (17) |
| 21 | financial controller | financial-controller | finacon | done 2026-12-23 | 8 | 34 | pt4 br2 sa4 (10) |
| 22 | chief financial officer | chief-financial-officer | chieoff | done 2026-12-23 | 8 | 43 | pt4 br2 sa3 (9) |
| 23 | accounts payable clerk | accounts-payable-clerk | accocler | done 2026-12-23 | 8 | 41 | pt4 br3 in2 id1 sa4 (14) |
| 24 | corporate tax manager | corporate-tax-manager | corpman | done 2026-12-23 | 8 | 35 | pt4 br2 id2 sa4 us2 (14) |
| 25 | financial planning and analysis analyst | financial-planning-and-analysis-analyst | finaanaly | done 2026-12-23 | 8 | 51 | fr1 nl1 pt4 br1 in4 id1 sa3 us1 uk2 (18) |
| 26 | cost accountant | cost-accountant | costacc | done 2026-12-23 | 8 | 52 | nl2 pt4 br1 in1 id1 sa4 uk1 (14) |

**Insurance and valuation** (`parts/book9/groups/insurance-and-valuation.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 27 | insurance agent | insurance-agent | insuage | done 2026-12-23 | 8 | 50 | nl2 es1 br2 in2 id1 sa3 us4 uk2 (17) |
| 28 | insurance broker | insurance-broker | insubro | done 2026-12-23 | 8 | 50 | nl3 es1 br1 in4 id1 sa4 us4 uk1 (19) |
| 29 | insurance underwriter | insurance-underwriter | insuund | done 2026-12-23 | 8 | 40 | nl2 es2 br1 id4 us4 uk1 (14) |
| 30 | claims handler | claims-handler | claihan | done 2026-12-23 | 7 | 50 | nl1 br4 id4 sa3 us4 uk2 (18) |
| 31 | loss adjuster | loss-adjuster | lossadj | done 2026-12-23 | 8 | 45 | nl1 es2 br4 id4 sa3 us4 uk1 (19) |
| 32 | property valuer | property-valuer | propval | done 2026-12-23 | 8 | 53 | fr2 nl1 pt4 br4 in4 sa4 uk1 (20) |
| 33 | reinsurance broker | reinsurance-broker | reinbro | done 2026-12-23 | 8 | 46 | fr1 nl4 es4 br1 id1 sa4 us4 (19) |
| 34 | mortgage underwriter | mortgage-underwriter | mortund | done 2026-12-23 | 7 | 37 | es2 br4 id4 sa4 us4 uk2 (20) |
| 35 | fraud investigator | fraud-investigator | frauinv | done 2026-12-23 | 7 | 29 | nl2 br2 id4 sa4 (12) |

## Stints

- Stint 1 (2026-12-23): careers 1-14 written, then their text repaired after the correction; stopped by a power cut.
- Stint 2 (2026-12-23): the fourteen rebuilt and every page looked at (121 pages, 0/0/0); pay of careers 1, 3, 5, 6 and 9 repaired
  (KantorKu for Indonesia, university scale for payroll in the Netherlands), no career above 25 E cells; then careers 15-24.
- Stint 2 closed (2026-12-23): 24 careers, 203 pages, 0/0/0, gates green, weak blocks 0-12 %, no pay twins, 0 wrong book numbers. Coordinator's rulings applied: Saudi guide of
  Michael Page removed (48 shared rows, eight careers re-based on ZenHR, helper `sa_ref`); no new cell on the PDF copies of the Michael Page guides (France, Spain, India), which await
  the user: all 24 careers cite at least one, list by career in the notes. If they fall, change the specs, not the outputs. **Next stint: career 25; do not use `es_mp3`, `in_mp` or key MP-FR.**
- Stint 3 closed (2026-12-23): careers 25-35 written, all 35 done; half build 291 PDF pages, 0/0/0, gates green (`gates.sh book9b --log` exit 0), weak blocks 0-13 %, no pay twins, 0 wrong book numbers. The eleven new careers: 85 pages, 503 own rows,
  440 pay cells (O 31, S 51, A 47, G 102, R 19, E 190 = 17.3 a career, at most 20). No Michael Page PDF copy and no LHH guide in them. Repaired at the close: access dates of career 26, three phrases found by the prose gate, links between the careers
  of the half. Open for the main session: illustrations of 25-35, the ruling on the copies in careers 1-24, the gated michaelpage.fr grids (keys FR-MP27-*). See "Stint 3" in the notes.
