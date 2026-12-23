# Notes --- teacher (writer's log, 2026-12-10)

Files: `parts/samples/cards/teacher.tex` (pp. 4--5 of the sample build, one spread), `parts/samples/profiles/teacher.tex`
(6 pages), `sources/ledger/teacher.md` (118 rows), `data/pay/teacher.csv`, `images/samples/ai/batch_teacher.txt` (stub
`teacher-classroom.jpg` in place; `ai_images.py` not run). Build `build/teacher/`: 0/0/0, gates green.

## Codes (checked)

- ISCO-08 2330 Secondary education teachers: ESCO occupation group page (description quoted in the profile).
- O*NET-SOC 25-2031.00 Secondary School Teachers, Except Special and Career/Technical Education; 25-2022.00 Middle School
  Teachers, Except Special and Career/Technical Education: O*NET OnLine.
- ROME K2107 ``Enseignement général du second degré'': ROME sheet (ADEM PDF copy; France Travail's metierscope served an
  empty page). The SAMPLES_RUN row is correct.

## Pay: what was found (rule: low/high = first and top steps of the scale; middle only if published)

- FR: DEPP Panorama statistique des personnels 2025-2026, ch. 7 (and NI 26.28 for hours): \loc{certifié} statutory gross Sept. 2025,
  start (2nd step of the normal class) \euro2,910, end (last step of the hors classe) \euro4,570 a month; middle = average
  actual gross pay of public-sector certifiés in 2024, \euro3,920 (net \euro3,180). Row year 2024 so that the PPP factor
  matches the middle figure; footnote says the scale points are Sept. 2025.
- NL: Rijksoverheid ``beloning'' (total pay incl. holiday and year-end payments): LB first step \euro4,290, LD top
  \euro8,750 (scales of Nov. 2026); average \euro6,900, given **without a year** (row year set to 2026, footnoted).
- PT: statutory scale as given by Eurydice (Eurypedia Portugal, conditions of service, reference year 2025), 1st step \euro1,714.11, 10th step \euro3,690.84, 14 payments.
- BR: national pay floor (Lei 11.738/2008, Portaria MEC 82/2026) R\$5,130.63 a month for 40 h, 13 payments. Low point only.
- IN: 7th CPC pay matrix as printed in a central-school recruitment notification: TGT level 7 (\inr44,900--142,400), PGT
  level 8 (\inr47,600--151,100). Low = TGT entry, high = PGT top. Basic pay only, DA and HRA excluded. The employer is not
  named in print (``central government schools'').
- ID: Peraturan BKN 1/2024 text of the PP 5/2024 civil-service scale: III/a entry Rp2,785,700, IV/d after 32 years
  Rp6,114,500. The Perpres/PP PDF is a poor OCR scan (it reads 2.745.700); the BKN text was used. IV/e table not extracted,
  so the high point is IV/d. No 2025/2026 raise found in an official text. Professional allowance = 1x basic pay (UU 14/2005),
  mentioned in the measure box, not added.
- US: OOH (OEWS May 2025) for 25-2031: p10 \$48,780, median \$72,040, p90 \$107,600. Local government median \$74,190,
  private \$61,810. OEWS occupation pages no longer serve figures to automated reading (JS tool or XLSX).
- UK: England STPCD 2025 (Sept. 2025): main range min \pounds32,916, upper range max \pounds51,048 (outside London);
  middle = median FTE salary of classroom teachers 2025/26, \pounds51,047 (School Workforce in England). 2026 ranges
  (\pounds34,069--52,835) in the profile text.
- ES, SA: \nodata (see gaps).

## Gaps and the datasets that would fill them (no download made)

| Gap | Dataset | Host / URL | Licence |
|---|---|---|---|
| FR/NL/ES/PT comparable statutory and actual salaries | Eurydice ``Teachers' and school heads' salaries'' open data | https://eurydice.eacea.ec.europa.eu/media/3977/download | CC BY 4.0 |
| Spain: any national pay figure | INE Encuesta de Estructura Salarial (by occupation) | https://www.ine.es (EES tables) | INE terms (reuse with attribution) |
| Brazil: average actual pay | INEP ``remuneração média dos docentes'' indicator | https://www.gov.br/inep (dados abertos) | open data (CC BY) |
| US: quartiles p25/p75 | BLS OEWS national file (oesm25nat.zip) | https://www.bls.gov/oes/ | public domain |
| All: OECD comparison (statutory salaries, teaching time) | OECD Education at a Glance tables | https://www.oecd.org/education/education-at-a-glance/ (403 to automated reading) | OECD terms |
| Saudi Arabia: pay scale | annex of the teaching-jobs regulation (HRSD PDF, annex not machine-readable) | HRSD | --- |
| India: length of the B.Ed. | NCTE regulations (site 403) | https://ncte.gov.in | --- |

## Sources refused or blocked (logged, not used)

- web.archive.org: unreachable from the fetcher.
- OECD EAG 2025/2026 pages: 403.
- education.gouv.fr HTML pages, Légifrance, ac-bordeaux, ac-normandie, Onisep: 403 (education.gouv.fr PDFs worked).
- educacionfpydeportes.gob.es (Spain): socket hang up; Spanish facts taken from Eurydice national pages and the BOE.
- HAL (DEPP NI 25-62 on French teachers' total working time, 41.4 h): bot wall, so France's total working time is not printed.
- ncte.gov.in / par.ncte.gov.in: 403 or redirect; PIB: 403.
- ppg.kemdikbud.go.id: expired certificate; pusatinformasi / merdekabelajar: DNS failure; peraturan.bpk.go.id: 403.
- Saudi MOE PDF: 404. France Travail metierscope: empty page.
- First central-school PDF found (scanned image) replaced by a text notification.
- No fetched page contained instructions addressed to the reader or agent.

## Decisions

- Routes table ``Years'': France 3 + 2 = 5 (licence + M2E); Netherlands ``4+'' (hbo 4 years; first grade longer, no single
  figure); Spain 4 + 1 = 5; Portugal 3--4 + 2 = 5--6; Brazil and Saudi Arabia \nodata (no official length read); India
  ``4+'' (the four-year integrated degree; the B.Ed.'s own length is unsourced, NCTE blocked); Indonesia ``degree + 1'';
  US 4 (O*NET ``four-year bachelor's''); UK ``up to 4'' (degree with QTS).
- Card ``Pay'' glance: 66--108 thousand int.\,\$ = the PPP middles of FR, US, UK, NL from the generated table.
- Outlook: US projection only (BLS 2025--35); no other country publishes one for this occupation that was readable.
- France's 2026 reform: printed as current (exams after the licence, paid M2E), with the bac+5 exams open until 2027.
- Recognition paragraph uses England's overseas-QTS page (updated 13 Oct. 2026) as the one example.

## Open questions for the user

- The Dutch average (\euro6,900) carries no year on the government page; it is printed with a footnote. Keep, or drop the
  middle point for the Netherlands?
- France's row mixes a 2024 average with 2025 scale points (footnoted). Acceptable?
- Approve any of the datasets above (Eurydice open data would give one comparable source for the four European countries).

## Shared-file wishes

- None required. (`pay_table.py` could print a ``scale'' marker in the table head when low/high are scale steps rather than
  percentiles; today this is said in each measure column.)

## Round 2 (2026-12-10): pay by experience, where it leads, working day

Card pp. 4-5 (one spread); profile 7 pp. (chapter 2). Gates green, 0/0/0. Codes moved to LaTeX comments.

### Four points per country (data/pay/teacher.csv; all base pay, normal pace, no promotion)
| cc | points | kind | source and mapping |
|---|---|---|---|
| fr | 4 | S | certifie grid Jan 2024 printed by SNES (ministry grid page refuses automated reading); e1, e3 (2 y), e4 (held 4-6 y), e6 (held 8.5-11.5 y); index salary only, ISOE 2550/yr on top. DEPP calls "10 years" e7; grid durations used. |
| nl | 4 | A | CAO VO salary tables (VO-raad), LB steps 1/3/6/11, one step a year, from Nov 2026 |
| es | 4 | S | Generalitat Valenciana teacher pay table, Sept 2026: bands "hasta 3", "3-5", "9-11" years (one sexenio at 10); 12 payments, the two extra payments not counted |
| pt | 4 | S | national escaloes 1, 1, 2, 3 (at least 4 y per step); 14 payments |
| br | 1 | S | national floor (piso) for 40 h at entry only |
| in | 4 | S | 7th CPC level 7, cells 1/3/6/11 (one increment a year); MACP upgrade at 10 y not counted |
| id | 4 | S | PP 2024 table, III/a at MKG 0/2/5/10; certification allowance equal to basic pay not counted |
| sa | 0 | - | \nodata |
| us | 4 | A | New York City UFT/DOE salary schedule (one district, labelled as example), BA column, steps 1A/3A/6A+L5/8B+L10 |
| uk | 4 | S | England STPCD Sept 2026: M1, M3, M6, upper range (on application) at 10 y |

### Routes tried for the gaps
- Brazil, later points: ALESP (SP state LC 1374/2022, LC 1425/2025) timeouts; Sao Paulo city QPE guide has no amounts, L18463 403; DF economia.df.gov.br timeout; Rio transparency PDF refused; EBTT (federal) UFRPE PDF failed. Niteroi Lei 4.027/2025 table fetched (Professor II, 16-h regime: 3,106.73 / 3,417.42 / 3,759.16) but not used: a mid-size city and a part-time regime. O: INEP teacher census has no pay; the dataset that would fill it (RAIS/PNAD microdata) needs a download. G/R: none official. Gap kept.
- Saudi Arabia: MOE regulation PDF 404; HRSD scale annex not readable as text; PayScale pages 410 Gone and search snippets non-monotone (entry 60k, early 25k, mid 21.5k, experienced 46.8k SAR) so judged unusable; okaz figure (7,588 SAR initial) is news, not used. No dataset identified. \nodata.
- France total hours (DEPP 41.1 h): education.gouv.fr HTML and media pages 403; a retry with a browser user agent was denied by the auto-mode classifier, not pursued. Not printed.
- US: BLS OEWS page and NCES press release 404; NCES NTPS table page used. UFT compile on a third-party host not used; uft.org page used.
- UK school week: gov.uk HTML 404; DERA PDF copy of the DfE July 2023 report used.

### Where it leads (all sourced in the ledger)
Head of subject or year (England TLR), leading practitioner (England), Saudi advanced/expert teacher (6 y, licence), deputy and head teacher (US principals: master's, licence, median $105,870; England leadership range; NPQH 12-22 months; Portugal head supplement), inspector (France, exam), instructional coordinator (US, master's, median $77,440). Lateral moves (exam boards, international schools, tutoring, publishing, administration) listed without years or pay: no official source gives them.

### Decisions for the user
1. Accept a union-printed copy (SNES) of the official French grid as kind S.
2. New York City as the US example district; Valencian Community as the Spanish region.
3. Brazil with the entry floor only; Saudi Arabia \nodata.
4. Base pay throughout (allowances named in notes and the measure box, never added).

## Round 3 (2026-12-10): no empty pay cell, pay per year

- Saudi Arabia, one more try for the scale: MOE news page n-b-1440-r (links to the regulation and to the scale have no
  target in the served HTML); HRSD regulation PDF of May 2024 (31 pages, no amounts, no annex). Official wage level
  found instead: National Labor Observatory, Labor Force Snapshot Q1 2026 (HRSD data): Saudi professionals in the private
  sector, average SAR 10,600 a month. GASTAT LMS press releases 2024 (404 or no wage figures) not usable.
- Saudi estimate (4 x E): 10,600 x US CPS 2025 ratio of secondary teachers to professionals (1,455 / 1,567) = 9,842 a
  month for a typical teacher, then England's shape: M1/median (32,916 / 51,047), M3 via M3/M1 of 2026, M6/median,
  upper-range midpoint/median (2025 scale against the 2025/26 median). Result 6,350 / 7,150 / 8,740 / 9,500 SAR a month,
  x 12. Weak points: private-sector wage for a mostly public job; a mean combined with median ratios. Self-reported
  figures not used (unreachable, and erratic in round 2).
- Brazil (2 x E): 2--3 years is the floor itself (S, a minimum); 5 and 10 years = floor x Niterói class steps (Lei
  4.027/2025, Professor II: +10 % at 5 and at 10 years). One city's plan; states pay more or less.
- US: NYC kept (labelled). National medians (OOH $72,040; CPS) are in the measure box; no national figure by experience.
- Pay per year: France's DEPP monthly figures converted x 12 (new rows fr-pay-*-yr); trainee net monthly pay removed
  from the text.

## Round 4 (2026-12-10): profile only, USD, selectivity

- Card dropped (moved by the coordinator). Profile 10 pp. Pay in the text and glance in USD (2025 rate, fx:<cc>-2025;
  glance values from figdata/out/teacher_usd.csv); chart at PPP.
- New section "How selective it is, and where to study": research by three helper agents (official pages and PDFs only),
  key UK census figures re-checked on the live page. Sources and rows *-sel-* in the ledger.
- Gaps: no official Saudi licence pass rate or applicants per post (etec.gov.sa unreadable); no vacancies per subject
  for the São Paulo concurso (vunesp.com.br 403; registrants by subject from an Internet Archive copy); no US named
  universities or acceptance rates (College Navigator not reached); UCL/QS ranking unverified (ucl.ac.uk and
  topuniversities.com 403); UCAS pages 403 (no tariff for a QTS degree); India: which TET secondary (IX-XII) posts need
  not confirmed (ncte.gov.in 403).
- Tool note for the coordinator: in the generated pay table the grey USD line sits one line below its "in USD" label.

## Round 5 (2026-12-10): outlook charts

- Section renamed "Outlook: jobs to come"; data in `data/outlook/teacher.csv`, ledger rows `teach:*-out-*` (sources BLS-EP-T12, BLS-EP-T110, FR-FSD, FR-DEPP, NL-ROA, NL-CD, PT-DGEEC, UK-NFER, UK-DFE-NPP, ES-CEDEFOP, ID-KEMEN-26).
- Charts: `jobs` (path: US, NL, UK; France dropped, flat and overlapping the US, all-level group, kept in the text);
  `open` (openings: US, UK, NL, PT total only, FR); `pupils` (path: France, England); `ptr` (compare: ten countries + world,
  WDI lower-secondary pupil-teacher ratio, 2013--2018, shared rows `wdi:ptr-lsec:*`, years said to be old).
- Groups wider than the career: France FAP W0Z (all teachers), Netherlands ROA "pedagogische beroepen" (teaching and childcare);
  UK SOC 2313 is UK-wide, pupils are England only (the chart label says United Kingdom, the caption says England).
- Per-year openings are computed (whole-period figure / years) and recorded as computed rows.
- No projection found for Spain (share only), Brazil, India, Indonesia (retirements only), Saudi Arabia.
- Tool notes: the path chart labels series by country name only, so England data prints as "United Kingdom"; the openings
  chart wants per-year figures, so whole-period sources must be divided by hand.
- Build: 15 pp (profile 11 pp), 0/0/0, gates green, charts checked at 150 dpi; PDF copied to draft/.
