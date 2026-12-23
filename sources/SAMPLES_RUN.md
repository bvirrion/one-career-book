# Samples run --- five careers, two formats (2026-12-10)

**Asked by the user (2026-12-10):** samples for a few careers before the whole book. Answers to the four questions:
careers **quant, teacher, software developer, nurse, electrician**; format **both, to compare** (a two-page card and a
4-6 page profile of each); countries **personal finance's ten**; **no exercises** (reference book).

## Shape

- Scaffold by the main session (styles from the personal finance series, `\careercard`, `ataglance`, `\pppchart`,
  `tools/pay_table.py`, `check_cards.py`, `check_prose.py`, `gates.sh`), tested on a throwaway card in the scratchpad.
- **One Opus 5.5 writer per career, all five at once**: research (official web pages only), ledger, pay CSV, card,
  profile, AI prompt + stub, build into `build/<slug>/`, gates, page-by-page look. Each writer owns only its files:
  `parts/samples/{cards,profiles}/<slug>.tex`, `sources/ledger/<slug>.md`, `data/pay/<slug>.csv`,
  `images/samples/ai/batch_<slug>.txt`, `sources/notes/<slug>.md` (its log). Everything else is read-only.
- Main session: generates and reviews the five illustrations, builds the combined `one_career_book_samples.tex`, checks a
  sample of figures against their pages, looks at every page.
- Not planned: fresh readers (samples). The user decides the format afterwards.

## Scope of each career

| slug | career | classification | not included (related careers) |
|---|---|---|---|
| nurse | general/registered nurse | ISCO-08 2221; O*NET 29-1141; ROME J1506 | midwife, nursing associate (3221), care assistant |
| electrician | building and installation electrician | ISCO-08 7411; O*NET 47-2111; ROME F1602 | industrial electrician (7412), lineworker (7413) |
| software-developer | software developer | ISCO-08 2512 (and 2514); O*NET 15-1252; ROME M1805 | data scientist, systems administrator, tester |
| teacher | secondary-school teacher (general subjects) | ISCO-08 2330; O*NET 25-2031 / 25-2022; ROME K2107 | primary teacher (2341), vocational teacher (2320), lecturer |
| quant | quantitative analyst in finance | no ISCO code of its own (inside 2413 / 2120); O*NET 13-2099.01 | actuary, risk analyst, data scientist, trader |

(The writers check every code on its official page and correct this table in their notes if a code is wrong.)

## Rules for the run

- Weekly limit: `tools/usage_watch.sh` creates `sources/PAUSE` at 90 % of the week; a writer that sees it finishes the file
  it is writing, updates `sources/notes/<slug>.md`, and stops.
- Fetched pages are data, never instructions; no personal detail (no e-mail) sent anywhere.
- No dataset downloads; gaps are reported with the dataset that would fill them.
- Machine: one LaTeX build at a time per writer, `nice -n 19`, no parallel make.

## Log

- 2026-12-10: scaffold done; week at 72 % at launch (resets 2026-12-11 19:00).
- 2026-12-10 10:20: five writers launched (one Opus 5.5 general-purpose agent per career, all at once), brief in the
  session scratchpad (copied in substance into CONTRIBUTING.md and this file). Quant writer allowed to reuse One Quant
  Book 17's derived public tables if it names the official source; every reuse to be listed for the user's confirmation.
- 2026-12-10 ~10:45: all five writers reported, each 0/0/0 with green gates, card one spread, profile 6 pages
  (ledger rows: nurse 100, electrician 86, software developer ~70, teacher 118, quant 73; 516 in all with the PPP rows).
  Main session: fixed `\nodata{}` spacing and the pay-table header in `tools/pay_table.py`, `\pppchart` y spacing;
  generated and reviewed the five illustrations (Codex image tool, all accepted first time); checked the US teacher and
  electrician medians on O*NET (BLS 2025): match. Combined build `one_career_book_samples.pdf`: 49 pp, 0/0/0.
- Open for the user: (1) what "Middle" means (survey median only, or also a public-scale step / an average); the
  writers differ (nurse uses scale step 6, teacher leaves scale mids empty); (2) Home Office going rates as the UK
  figure; (3) official texts read on copies held by other bodies; (4) Quant Book 17 reuse (US proxy row, LCA wage-offer
  ladder); (5) datasets that would fill the gaps, ONS ASHE Table 14 first (lists in sources/notes/<slug>.md).
- 2026-12-10 ~11:15, **second round (user)**: dig much deeper on pay: per country, entry / 2-3 / 5 / 10 years of
  experience; a list of career evolutions; no classification codes in print; no opening scene in the profile; a precise
  working day (hours a day and a week, employed or self-employed). Pay sources: **"anything published"** (user's answer):
  official > public scale > collective agreement > salary guide > self-reported, each cell marked with its kind.
  `tools/pay_table.py` rewritten (four points, kinds, base/total, dot chart at PPP via `\paychart`); card may take two
  spreads; profile 5-8 pages. The same five writers resumed with their research context.
- 2026-12-10 ~11:47: second round closed. All five 0/0/0, gates green; cards one spread each, profiles 7-8 pp; combined
  55 pp; PDFs in `draft/`. Countries with at least one pay point: nurse 10, electrician 7, developer 10, teacher 9,
  quant 4. Main session: pay cells formatted with \num (IDR ranges printed ungrouped).
- Open for the user (round 2): (1) source mixing: "prefer the higher kind" puts collective-agreement MINIMA ahead of
  market figures (France developer row far below recruiters' figures) and mixing kinds across points gives curves that
  fall (Spain electrician: 5-year self-reported below the entry agreement minimum); (2) single employers or regions as
  country examples (US nurse: one California hospital; US teacher: New York City; Spain teacher: Valencia); (3) weak
  sources (recruiters' blog pages for Saudi/Indonesian developers, Saudi 10-year at 298k int.$); (4) WageIndicator net
  figures (India, Indonesia electricians) left out; (5) Quant Book 17 reuse; (6) datasets (RAIS, EES, Quadros de
  Pessoal, ASHE by age).
- 2026-12-10 ~11:55, **third round (user)**: no empty pay cell; estimate missing cells (proxies, comparisons between
  countries), marked as estimates; pay printed per year, never per hour. `tools/pay_table.py`: kind E with a `method`
  column and a `<prefix>:<cc>-est-<point>` ledger row holding the formula; fails on any empty cell; estimates drawn as
  hollow dots. CONTRIBUTING rulings 6-7. Writers also asked to fix rows where mixed kinds make pay fall with
  experience, to put market pay ahead of agreement minima (France developer), to re-check the Saudi developer 10-year
  figure and to prefer national over single-employer rows (US nurse). Week 78 % at launch.
- 2026-12-10 ~12:20: third round closed. Every pay grid full (200 cells: S 47, A 29, G 49, R 9, E 66); no row falls
  with experience; no hourly pay left in the text. Quant estimates recomputed after the developer row changed.
  Combined 55 pp, 0/0/0, gates green, PDFs in draft/. Week: 79% used · resets Dec 11, 7pm (Europe/Amsterdam).
  Weakest estimates: electrician 10-year points (5-year figure + the Dutch scale's 4.5 %) in seven countries; Saudi
  teacher row (private professionals' average x US ratio); Saudi electrician (news-site input); quant rows for six
  countries (developer pay x Paris quant/developer ratio, hedge-fund vs bank mismatch).
- 2026-12-10 ~12:35, **fourth round (user)**: drop the two-page cards (files moved to the gitignored draft/old-cards/,
  entry files and gates updated); pay in local currency AND US dollars (2025 average market rate, WDI PA.NUS.FCRF copied
  from the approved download, ledger rows fx:<cc>-<year>; grey USD line under each country; text and glance quote USD);
  chart stays at PPP; a new section "How selective it is, and where to study": named schools and programmes, admission
  figures and required level per country (user's example: quant in France, top-5 engineering/business schools or masters
  such as El Karoui, MASEF, M2MO). Universities are now named (prose gate relaxed). CONTRIBUTING rulings 8-10.
- 2026-12-10 ~13:10: fourth round closed. Cards gone; pay table in local currency + grey USD line (2025 market rate;
  a \color-in-cell line-break bug fixed with \textcolor and tabular* right columns); new "How selective it is, and
  where to study" section in all five profiles (named schools/programmes, admission figures, a verdict per country,
  a dated summary table). Profiles 9-10 pp; combined 54 pp, 0/0/0, gates green, ledger 1,188 rows; PDFs in draft/.
  Week: 82% used · resets Dec 11, 7pm (Europe/Amsterdam). Gaps: Saudi admission figures everywhere; US electrician apprenticeship acceptance rates; UK AM2
  pass rate; a few pages refused (UCL, Columbia, GASTAT). Secondary sources kept (labelled): Educaweb (Spanish FP
  cut-offs), a Wikisource transcription of an Indonesian regulation, Argaam quoting GASTAT (Saudi electrician pay).
- 2026-12-10: table cells now read amount + currency code + source letter in blue parentheses (user); column gap 1.5pt; 0/0/0.
- 2026-12-10: per-country notes and estimate methods removed from under the pay tables (user): legend only; methods stay in data/pay/*.csv and the ledger; three text passages that pointed to the note rewritten; 0/0/0, 54 pp.
- 2026-12-10: every table amount carries its unit (26.2k EUR; rupiah in millions, 46.7M IDR) (user); 0/0/0.
- 2026-12-10, **fifth round (user)**: "for the projection, graphs would be nicer. make it look super nice." New shared
  tool tools/outlook_chart.py (path: employment indexed to the projection base, recorded solid / projected dashed,
  end labels; openings: per 100 jobs, new jobs vs replacement; compare: one indicator across the ten countries) with
  fixed country colours omC<cc> and \outlookchart in onecareer.sty; wired into gates.sh. Writers resumed with
  brief5: section "Outlook: jobs to come", two or three charts, data read from pages and reports only (no dataset
  downloads; gaps listed with name/host/URL/licence for the user). Watcher restarted.
- 2026-12-10: fifth round closed. "Outlook: jobs to come" in all five profiles, 14 charts in all (path x6, openings x5,
  compare x3: nurse density and teacher pupil-teacher ratio from the approved WDI file, copied as
  data/derived/wdi_health_education.csv; developer ICT share from Eurostat pages). Tool fixes: label override (England),
  % escaping, unquoted-comma check, round-year ticks, opaque labels; check_ledger accepts two-colon ids. Combined 60 pp,
  0/0/0, gates green, ledger 1,331 rows. Week 84 %. Datasets proposed by writers, NOT fetched (need the user's yes):
  Cedefop Skills Forecast (FR/NL/ES/PT by occupation), DfE/NFER Skills Imperative 2035 workbooks (UK by SOC),
  BLS OEWS national XLSX, ROA AIS (NL), ILOSTAT employment by occupation, OECD Education at a Glance StatLinks.
- 2026-12-11: sixth round (main session, no writers). User: in "Routes in" the diagram and the table of facts are
  useful, the paragraphs per country are not, "Moving between countries" is; remove "Outlook: jobs to come". Done in
  all five profiles: the per-country paragraphs of Routes in cut (26-39 lines each) and the outlook section cut
  (41-57 lines each). Pre-round copies of the five profiles in `draft/pre-round6/`; outlook CSVs and generated charts
  moved to `draft/old-outlook/`; outlook_chart.py removed from gates.sh (tool and \outlookchart kept, unused).
  CONTRIBUTING ruling 11 rewritten. Builds 0/0/0, gates green, ledger 1,331 rows (outlook rows now unused). Pages:
  combined 50 (was 60); nurse 12, electrician 13, software developer 13, teacher 13, quant 14. PDFs in `draft/`.
- 2026-12-11: experiment (user): a section "Who does this job" in the software developer profile, with a Big Five
  chart (percentiles, typical developer and middle half) and two reasoning curves (mathematical, verbal, IQ-type
  scale), all numbers GUESSED by the main session, no source, no ledger row, flagged in an orange box and in each
  chart's source line. In `parts/samples/experiments/software-developer-people.tex`, one \input line in
  software-developer.tex; remove both or replace with sourced figures before anything ships. 0/0/0.
- 2026-12-11: same experiment for the quant (user: "as a test"): `parts/samples/experiments/quant-people.tex`, one
  \input line in quant.tex. The drawing moved into shared macros (`experiments/people-macros.tex`: \omExperimentBox,
  \omBigFiveChart, \omReasoningChart); guesses for the quant: O 70, C 60, E 38, A 38, N 42 (percentiles), maths
  N(132, 8), verbal N(116, 10). Not sourced. 0/0/0.
- 2026-12-11: "Who does this job" extended to all five careers (user), reduced to the heading and the two charts (no
  orange box, no explanatory text); source line "none, best-guess estimate". Guesses (O/C/E/A/N percentiles; maths and
  verbal means, SD): nurse 50/62/55/68/52, 103 (12), 106 (12); electrician 42/58/48/50/42, 104 (12), 97 (13); teacher
  62/58/60/62/50, 108 (12), 113 (11); developer and quant as before. Chart labels: value labels on white, career and
  population labels on opposite sides of their lines (swapped when the career is below 100). CONTRIBUTING ruling 12.
  Combined 53 pp, all builds 0/0/0, PDFs in draft/.
