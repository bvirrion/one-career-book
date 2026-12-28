# Book 9, half A: progress --- Finance (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOKS_9-14.md`. Notes: `sources/notes/book9a.md`. Build: `tools/build_half.sh 9a`; gates: `tools/gates.sh book9a --log`.
Scaffold by the main session, 2026-12-23. This half has 30 careers. The other half (`BOOK9B_PROGRESS.md`, another writer): Operations; Accounting and audit; Insurance and valuation.

**Next:** all 30 careers are written. Left: illustrations (main session), and more sources for the estimated cells of institutional-salesperson, venture-capitalist, equity-research-analyst and investment-banker.

## Step 0: shared research

Shared ledgers of this half: `sources/ledger/study-9a-<name>.md`, prefix `fina` + letters (e.g. `finapay`).

| ledger | prefix | status | rows |
|---|---|---|---|
| `study-9a-bank-pay.md` | `finapay` | done 2026-12-23 | 42 |
| `study-9a-licences.md` | `finalic` | done 2026-12-23 | 24 |
| `study-9a-france.md` | `finafr` | done 2026-12-23 | 36 |
| `study-9a-dutch-vacancies.md` | `finanl` | done 2026-12-23 | 19 |
| `study-9a-programmes.md` | `finaprg` | done 2026-12-23 | 26 |
| `study-9a-credit.md` | `finacre` | done 2026-12-23 | 18 |
| `study-9a-crime.md` | `finacrim` | done 2026-12-23 | 26 |
| `study-9a-markets.md` | `finamkt` | done 2026-12-23 | 38 |
| `study-9a-brazil-india.md` | `finabr` | done 2026-12-23 | 24 |
| `study-9a-guides.md` | `finagui` | done 2026-12-23 | 120 |
| `study-9a-invest.md` | `finainv` | done 2026-12-23 | 97 |

## Step 1: the 30 careers (slugs and prefixes fixed here: do not change them)


**Banking** (`parts/book9/groups/banking.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | bank teller | bank-teller | banktel | done | 7 | 39 | 21: fr 4, nl 3, id 4, sa 4, us 4, uk 2 |
| 2 | personal banker | personal-banker | persban | done | 8 | 33 | 26: nl 4, es 1, br 3, in 4, id 4, sa 4, us 4, uk 2 |
| 3 | loan officer | loan-officer | loanoff | done | 8 | 22 | 20: es 1, pt 1, br 2, id 4, sa 4, us 4, uk 4 |
| 4 | mortgage adviser | mortgage-adviser | mortadv | done | 8 | 32 | 26: nl 4, es 1, pt 1, br 3, in 3, id 4, sa 4, us 4, uk 2 |
| 5 | credit analyst | credit-analyst | credana | done | 7 | 28 | 20: nl 4, pt 2, br 2, id 4, sa 4, us 4 |
| 6 | relationship manager | relationship-manager | relaman | done | 8 | 28 | 23: nl 2, pt 2, br 3, id 4, sa 4, us 4, uk 4 |
| 7 | private banker | private-banker | privban | done | 8 | 33 | 29: nl 4, es 2, pt 4, br 4, in 1, id 4, sa 4, us 4, uk 2 |
| 8 | financial planner | financial-planner | finapla | done | 8 | 34 | 28: nl 4, es 2, pt 4, br 2, in 2, id 4, sa 4, us 4, uk 2 |
| 9 | financial crime analyst | financial-crime-analyst | finaana | done | 7 | 15 | 18: nl 4, pt 4, br 2, sa 4, us 4 |
| 10 | branch manager | branch-manager | branman | done | 8 | 34 | 25: nl 4, es 1, pt 2, br 4, id 4, sa 4, us 4, uk 2 |
| 11 | trade finance specialist | trade-finance-specialist | tradspe | done | 8 | 27 | 27: nl 4, es 2, pt 4, br 1, id 4, sa 4, us 4, uk 4 |
| 12 | anti-money-laundering analyst | anti-money-laundering-analyst | antiana | done | 8 | 23 | 18: nl 4, pt 4, br 2, sa 4, us 4 |
| 13 | central banker | central-banker | centban | done | 8 | 50 | 21: fr 3, nl 1, es 4, pt 1, id 4, sa 4, us 1, uk 3 |

**Markets and investment** (`parts/book9/groups/markets-and-investment.tex`)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 14 | investment banker | investment-banker | inveban | done | 8 | 33 | 30: nl 4, es 2, pt 4, br 4, in 4, id 4, sa 4, us 4 |
| 15 | equity research analyst | equity-research-analyst | equiana | done | 8 | 34 | 31: nl 4, es 4, pt 4, br 4, in 1, id 4, sa 4, us 4, uk 2 |
| 16 | institutional salesperson | institutional-salesperson | instsal | done | 8 | 17 | 33: fr 2, nl 4, es 4, pt 4, br 3, id 4, sa 4, us 4, uk 4 |
| 17 | trader | trader | trader | done | 8 | 23 | 25: fr 2, nl 2, es 4, pt 4, br 2, id 4, sa 4, us 1, uk 2 |
| 18 | portfolio manager | portfolio-manager | portman | done | 8 | 7 | 26: nl 4, es 4, pt 4, br 4, in 2, id 3, sa 4, us 1 |
| 19 | investment analyst | investment-analyst | inveana | done | 8 | 13 | 25: nl 4, es 4, pt 4, br 4, in 1, id 3, sa 4, us 1 |
| 20 | private equity associate | private-equity-associate | privass | done | 8 | 12 | 25: fr 4, nl 1, pt 3, br 4, in 3, id 2, sa 4, us 2, uk 2 |
| 21 | venture capitalist | venture-capitalist | ventcap | done | 8 | 17 | 29: fr 4, nl 2, pt 3, br 4, in 3, id 2, sa 4, us 4, uk 3 |
| 22 | risk manager | risk-manager | riskman | done | 8 | 22 | 20: nl 4, pt 2, br 2, id 4, sa 4, us 4 |
| 23 | ESG analyst | esg-analyst | esgana | done | 8 | 27 | 29: fr 4, nl 1, es 2, pt 2, br 4, id 4, sa 4, us 4, uk 4 |
| 24 | stockbroker | stockbroker | stockb | done | 8 | 36 | 26: fr 1, nl 1, es 2, pt 2, br 4, in 1, id 4, sa 4, us 4, uk 3 |
| 25 | sales trader | sales-trader | saletra | done | 8 | 38 | 27: fr 2, nl 4, es 2, pt 2, br 2, in 1, id 4, sa 4, us 4, uk 2 |
| 26 | fixed income analyst | fixed-income-analyst | fixeana | done | 8 | 32 | 20: fr 2, nl 3, es 2, pt 2, br 2, in 1, id 3, sa 4, us 1 |
| 27 | mergers and acquisitions analyst | mergers-and-acquisitions-analyst | mergana | done | 8 | 36 | 25: fr 3, nl 2, es 2, pt 3, br 2, in 2, id 3, sa 4, us 4 |
| 28 | real estate investment analyst | real-estate-investment-analyst | realana | done | 8 | 32 | 17: fr 2, nl 1, es 2, pt 3, br 2, in 1, id 1, sa 4, uk 1 |
| 29 | credit rating analyst | credit-rating-analyst | credanal | done | 8 | 31 | 18: fr 4, es 2, pt 2, br 2, id 4, sa 4 |
| 30 | investor relations manager | investor-relations-manager | inveman | done | 8 | 29 | 19: fr 4, es 2, pt 3, br 3, in 1, id 2, sa 4 |

## Stints

- **Stint 1 (2026-12-23):** careers 1-17, stopped by a power cut without a report.
- **Stint 2 (2026-12-23):** pay of 1-17 searched again by occupation (new ledger `study-9a-guides`, E cells from about 29 to about 24 a career), Saudi
  neighbours put on one basis, measure boxes and pay paragraphs rewritten, every page of 1-17 looked at, then the new careers from 18 on (see the table).
  Helpers in `sources/notes/book9a-research/`: `glance.py <slug>` (Pay line of the box from the table), `progress.py` (this table from the files).
- Careers 18-20 done: portfolio manager, investment analyst, private equity associate (chapters made with `chap.py`, `make.sh`, `look.sh`).
- Careers 21-22 done (venture capitalist, risk manager). The Saudi guide of Michael Page (contact form before the figures) removed from the half: 19 shared rows, the cells of
  four careers, five paragraphs. National medians placed at 5 years relabelled O -> E in 42 cells (`fix3.py`, rows `<prefix>:<cc>-med`).
- Careers 23-25 done (ESG analyst, stockbroker, sales trader): the eighth and last new career of stint 2. France in trader and institutional salesperson moved from the held
  guide to the agreement of the financial markets firms (2 A cells more each). The Spanish guide of LHH is on hold like the copies of Michael Page: taken out of stockbroker,
  existing cells elsewhere stay. Careers 26-30 are left for the next stint.
- **Stint 3 (2026-12-23):** enable.green out of venture capitalist and ESG analyst (`fix6.py`), juristique.org replaced by the federations' own texts (`fix5.py`), magnet.me out of ESG analyst;
  terms of banken.nl, dealls.com, canmoney.in, ticmi.co.id read, kept (see `notes/book9a.md`). Careers 26-30 done.
- Stint 3, estimated cells lowered with new sources (`epatch.py`, patches in `book9a-research/pat/`, not to be rerun): central banker 33 -> 21, trader 33 -> 25,
  private equity associate 35 -> 25, venture capitalist 35 -> 29, institutional salesperson 37 -> 33. Measure boxes of the five rewritten.
