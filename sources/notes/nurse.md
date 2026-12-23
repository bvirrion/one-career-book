# Notes --- nurse (writer's log, 2026-12-10)

Files: `parts/samples/cards/nurse.tex` (pp. 4--5 of the sample build, one spread), `parts/samples/profiles/nurse.tex`
(6 pages, pp. 7--12), `sources/ledger/nurse.md` (about 100 rows), `data/pay/nurse.csv`, `images/samples/ai/batch_nurse.txt`
(stub `nurse-bedside.jpg` in place; `tools/ai_images.py` not run). Build `build/nurse/`: 0/0/0, gates green.

## Codes (checked)

- ISCO-08 2221 Nursing professionals: confirmed in the ILO ISCO-08 volume.
- O*NET-SOC 29-1141.00 Registered Nurses: confirmed on O*NET OnLine.
- ROME J1506 Soins infirmiers généralistes: confirmed on the ROME sheet (ADEM copy).

## Pay: what was found

- US: OOH / OEWS May 2025: p10 \$68,940, median \$97,550, p90 \$137,470 a year; hospitals \$100,220, nursing and residential
  care \$84,300. The OEWS occupation page (oes291141.htm) redirected to the OES home page, so the OOH figures are used.
- UK: NHS Agenda for Change, England, from April 2026 (NHS Health Careers page): band 5 \pounds32,073 / \pounds34,592 /
  \pounds39,043 (under 2 / 2--4 / 4+ years). Bands 6, 7, 8a are in the progression ladder. This is a public pay scale, not
  ASHE earnings. NHS Employers (the pay-scale publisher) refuses automated reading (403).
- France: fonction publique hospitalière, infirmier en soins généraux, grade 1. The décret 2021-1262 (FHF copy) gives
  indices bruts 444--821 (grade 1) and 489--886 (grade 2); gross monthly amounts from the CDG31 2024 grid with the same
  indices (IM 395 \euro1,944.50, IM 518 \euro2,550.00, IM 678 \euro3,337.65; grade 2 top IM 727 \euro3,578.86). Point
  value 5,907.34 a year for IM 100 since 1 July 2023, unchanged on 1 December 2026 (Service-Public); the CSV year is 2024 to be
  safe. Ségur CTI \euro183 net a month (Assemblée nationale answer). Night, Sunday allowances not printed (no source read).
- Portugal: DL 29-A (2026 TRU) and DL 111 (enfermeiro career levels): enfermeiro positions 1/6/11 = levels 19/37/52 =
  \euro1,657.04 / \euro2,624.97 / \euro3,481.16; especialista pos. 1 level 24 \euro1,920.20; gestor pos. 1 level 38
  \euro2,679.17; 14 payments (LTFP art. 150). +2 levels from 2027 (Despacho 7090).
- Brazil: Lei 14.434/2022 floor \textrm{R}\$4,750 a month (technicians 70\,\%, auxiliaries 50\,\%); low column only, no
  middle; 13 payments.
- India: 7th CPC Level 7, \inr{44900}--\inr{142400} basic a month (Nursing Officer recruitment rules 2018, Gazette).
  Ends of the scale only, so out of the PPP chart.
- Netherlands, Spain, Indonesia, Saudi Arabia: \nodata.

## Gaps and the datasets that would fill them (no download made)

| country | dataset | host / URL | licence |
|---|---|---|---|
| Netherlands | CBS StatLine 85517NED / 86355NED, wages by occupation (BRC nursing) | https://opendata.cbs.nl / https://www.cbs.nl | CC BY 4.0 |
| Spain | INE Encuesta de Estructura Salarial, earnings by CNO-11 occupation (212 nursing) | https://www.ine.es | INE reuse terms |
| Indonesia | BPS Sakernas, wages by occupation | https://www.bps.go.id | BPS terms |
| Saudi Arabia | GASTAT Labour Force Survey, wages by occupation | https://www.stats.gov.sa | GASTAT terms |
| United Kingdom | ONS ASHE Table 14, SOC 2020 2231 Nurses (earnings, not the scale) | https://www.ons.gov.uk (occupation4digitsoc2010ashetable14) | Open Government Licence v3 |

Netherlands: the hospital CAO (FNV copy) lists FWG scales 5--80, but no official text places a nurse in an FWG group (the
FWG 45/50 claims come only from salary aggregators, not used). Indonesia: PNS pay (PP 5/2024) could not be read on an
official host; the WHO profile's entry wage (USD 389 a month) is a modelled figure and not used. Saudi Arabia: no MOH
health-practitioner pay scale reachable on an official host (only aggregator copies).

## Sources tried and refused or unreadable

- bls.gov OEWS 29-1141 page (redirect to OES home); web.archive.org (not fetchable); legifrance.gouv.fr (403);
  nhsemployers.org (403); nmc.org.uk (timeouts; gov.uk regulated-professions page used instead); eur-lex.europa.eu (empty;
  Commission's automatic-recognition page used instead); gov.br (captcha; CNE resolution read on a CREF-SC copy);
  mirror.mscbs.gob.es (DNS); peraturan.bpk.go.id (403); peraturan.go.id (timeouts); regulasi.bkpk.kemkes.go.id (DNS);
  jdih.kemkes.go.id (404); ordemenfermeiros.pt (403); diariodarepublica.pt detail pages (empty); uespi.br (timeout).
- Madeira circular PDF is a scan: LTFP art. 150 text used for the 14 payments.
- AN question 5508: the IM 722 figure is in the deputy's question, not the answer; only the CTI \euro183 from the answer is used.
- No fetched page contained instructions to the reader (no prompt injection seen).

## Copies on non-government hosts (official texts, not originals)

FHF (décret 2021-1262), CDG31 (2024 grid), FNV (hospital CAO), Madeira regional government (DL 111), a public university HR
page (DL 29-A), a public nursing school site (Estatuto da Ordem), CREF-SC (CNE resolution), thc.nic.in (INC B.Sc. syllabus),
ADEM (ROME sheet).

## Decisions

- Middle figures for France, Portugal, UK are steps of a public scale (step 6 of 11, position 6 of 11, band 5 after 2 years),
  labelled as such in the measure column and in the measure box; only the US middle is a median.
- Indonesia route printed as ``nursing degree'', 4 years (WHO): the Ners / D3 names come from UU 38/2014, which could not
  be read on an official host.
- Saudi years printed ``--\,+\,1'': the SCFHS pages state bachelor + internship year but no bachelor length.
- US associate's-degree length not printed: the OOH summary was ambiguous.
- Outlook: US only; no other official projection found.

## Open questions for the user

1. Are public pay-scale steps acceptable as the ``middle'' figure (France, Portugal, UK), or should only survey medians
   count?
2. Approve any of the datasets above (CBS, INE, BPS, GASTAT, ONS ASHE) to fill the four \nodata rows?

# Second round (2026-12-10): pay by experience, evolutions, working day

Build: card pp. 4--5 (one spread), profile pp. 7--13 (7 pages); 0/0/0, gates green; PDF copied to `draft/`.
Codes moved to a LaTeX comment; opening scene deleted; ``A working day'' and ``Where it leads'' added; CSV in the new
format (one row per country and point).

## Pay points found (kind)

| cc | entry | 2--3 | 5 | 10 | source |
|---|---|---|---|---|---|
| fr | S | S | S | S | FPH grade 1, steps 1/3/4/6 from décret 2021-1256 durations (FHF copy) + CDG31 2024 grid (same indices) |
| nl | A | A | A | A | Cao Ziekenhuizen, FWG 45 steps 0/3/5/10 (1 Aug 2026); FWG 45 placement from Nationale Beroepengids (career guide) |
| es | S | -- | -- | -- | IB-Salut (Balearics) Tablas retributivas 2026, ``total anual'' of the hospital nurse |
| pt | S | -- | -- | -- | TRU level 19 (position 1); later positions by appraisal points (LTFP art. 156), not by years |
| br | S | -- | -- | -- | legal floor, Lei 14.434/2022 |
| in | S | S | S | S | 7th CPC pay matrix level 7, cells 1/4/6/11; one increment a year (rule 10) |
| id | S | S | S | S | PP 5/2024 basic pay III/a by years in grade (BKN PDF); Ahli Pertama = III/a--III/b (Permenpan 25/2014) |
| sa | S | S | -- | -- | Health-jobs scale (1432 H), specialist level 1 steps 1 and 4; next level needs promotion |
| us | A | A | A | A | UC NX wage tables, San Diego, Jan 2025, steps labelled by years (one employer, California) |
| uk | S | S | S | S | AfC band 5 points, April 2026 (10 years = 4+ point, no move to band 6) |

## Routes tried and refused (second round)

- PayScale (HTTP 410 to automated reading), Glassdoor (403): no self-reported data could be read for any country.
- Spain: SAS (Andalucía) and SERMAS (Madrid) tables publish components only (sueldo, destino, específico, trienios);
  no total by seniority, and adding components would be my own computation. IB-Salut prints a total for entry only.
- Brazil: EBSERH PCCS (progression by appraisal within a 1 % payroll budget, not by years); no guide or
  self-reported source readable. CAGED/RAIS by CBO is a dataset (not downloaded).
- Portugal: no guide found; positions follow appraisal points.
- Saudi Arabia: MOH ``HAQOQ'' guide 404; the scale read in a public university's 2025 copy. The scale's later steps
  depend on promotion.
- US: no official pay by experience (OEWS has none); UC table used, labelled as one employer. The national median
  (\$97,550) is printed beside it. Other contracts (UW/WSNA PDF too large, Oregon proposals not settled) not used.
- France status share: DREES pages answered 503; INSEE page gives a total only. No self-employed share printed.
- Indonesia: Permenkes 4/2022 (404) and Permenpan 35/2019 (peraturan.go.id timeout) not read; the 2014 rule is used.

## Decisions

- ``2--3 years'' is read at 3 years where steps differ (France step 3 from 2.5 years, India cell 4, US step 4).
- India year 2025 (matrix confirmed by a 2025 notification) so that the PPP factor exists (2019--2025 only).
- Saudi scale year printed as 2025 (still published then); its approval year 2011 is in the note.
- NL monthly base x 12; the two 8.33 % payments are in the note, not added.

## Open questions for the user

1. The US row comes from one California public hospital's agreement (about 1.3 times the national median at entry):
   keep it, or print the US as \nodata for points?
2. The Netherlands group 45 rests on a career guide's placement (kind G) of a scale from the agreement (kind A).
3. Approve datasets for Spain (INE EES), Brazil (RAIS/CAGED), Portugal (Quadros de Pessoal) to fill later points?

## Round 3 (2026-12-10)

- Rulings 6 and 7 applied: no empty pay cell; every pay figure in the text is per year.
- Estimates (kind E), each with a `<cc>-est-<point>` ledger row:
  - Spain 2-3/5/10: entry + one/one/three trienios of the same Balearic table (method a, own scale). Carrera grades left
    out: no rule giving the years per grade was found in the fetched table.
  - Portugal 2-3/5/10: entry x France grade-1 growth (steps 3/4/6 over step 1) (method a). Own-scale route rejected:
    position changes depend on appraisal points and the appraisal cycle was not confirmed.
  - Brazil 2-3/5/10: legal floor x India level-7 growth (cells 4/6/11 over cell 1) (method a). Floor kept and labelled
    a minimum.
  - Saudi Arabia 5/10: own scale, promotion at the earliest date art. 5 allows (one year at the top step + two "very
    good" ratings): L2 step 2 at year 5 (9210/month), L3 step 3 at year 10 (11480/month). An upper path; first
    computed with India's growth (106k/124k), replaced because the own scale has closer inputs.
- US row: kept the UC San Diego agreement (A), now labelled "one employer" in the glance, the note and the measure box,
  with the national BLS p10/median/p90 (May 2025) beside it. Tried for a national by-experience figure: NCSBN 2022/2024
  National Nursing Workforce Survey (earnings by years licensed) — the journal (journalofnursingregulation.com) returns
  403; the NCSBN presentation PDFs give only the overall median ($80,000 in 2022); the ETSU copy of the supplement is
  404; a nursejournal.org page quoting the bands is 404. BLS OEWS has no experience split.
- Per-year conversions added as ledger rows: yr-nl55, yr-fr-g2, yr-pt, yr-br, yr-sa, yr-es-trienio. The California
  night differential ($/hour) was dropped from the text rather than converted (no source for night hours a year).

## Round 4 (2026-12-10)

- Card dropped (moved out of the build by the coordinator); nothing card-only was worth keeping.
- Pay in USD in the glance and the text (values from figdata/out/nurse_usd.csv; other amounts converted by script with
  data/derived/fx_official.csv 2025, cited fx:<cc>-2025). Chart caption now says "at purchasing-power parity".
- New section "How selective it is, and where to study": 34 ledger rows nurse:<cc>-sel-*, 21 new sources.
- Refused or failed: parcoursup.gouv.fr IFSI page (403); JNR (403); KSU admission guides admgen.pdf/admgar_1.pdf and the
  CACSM guide (>10 MB); dar.ksu.edu.sa/en/adm (404); tirto.id (403); DGES site redirects to a maintenance landing page
  (the 0-200 scale is taken from the DGES FAQ as quoted by the search engine); NMC approved-programmes pages timed out;
  AIIMS brochures give no seat counts; INC page gives no national seat total.
- Gaps: no published nursing cut-off for Saudi Arabia; no admission figure for Brazil's private colleges; AIIMS seat
  count; Indonesia's figures come from a news site quoting SNPMB; Brazil's SiSU cut-offs from Blog do Enem.
- Shared tool issue (not my file): in figdata/out/<slug>_pay.tex the grey "in USD" line starts with \color in a
  p-type column, so the numbers drop one line below their label; a \leavevmode or \textcolor would fix it.

## Round 5 (2026-12-10): outlook charts

- Section renamed "Outlook: jobs to come"; two charts from `data/outlook/nurse.csv`: `jobs` (path, FR 2019--30, US 2025--35,
  projections only, no recorded series) and `open` (openings per 100 jobs, FR and US, growth + replacement).
- France: Métiers 2030 press kit (Campus France copy of the France Stratégie/Dares PDF): infirmiers, sages-femmes
  113k creations, 143k departures, 256k positions, 40 % of 2019 jobs, +18 %. 2019 level derived as 113000/0.18 (both
  rounded); the chart caption says the base is derived. Group is wider than nurses (midwives). The Dares synthèse PDF
  returned a captcha page (not used).
- US: growth 194700/10 a year; replacement 180800 - 19470 (BLS openings include occupational transfers; France counts
  end-of-career departures only: said in the caption and text).
- Netherlands: ROA report No. 008 (25 Nov 2025), qualitative only; figures per occupation are in charts/annex not
  readable as text. Note the report says both "no bottlenecks for verpleegkundigen and gespecialiseerd verpleegkundigen"
  (p. 39) and "large bottlenecks for verpleegkundigen (mbo), some for gespecialiseerd" (p. 40); text cites the bachelor
  growth and the mbo shortage only.
- UK: Skills Imperative 2035 (Welsh Government summary PDF) gives sub-major group 22 for Wales only; UK occupational
  detail is in DfE workbooks (dataset, not used).
- Saudi: MOH news 13 May 2024 (235,461 nurses 2023, +23 % since 2016, HSTP). No HSTP nursing target found in a page.
- India: Lok Sabha answer (eparlib.sansad.in AU4811) timed out twice; PIB 403. Not used.
- Compare chart skipped: WHO SOWN 2025 densities only in the NHWA data portal (CSV); the WHO country profile PDFs carry the
  2030 projection only as a chart without numbers.
- Rebuild: outlook_chart OK, pay_table OK, 0/0/0, gates green; profile 10 pp; PDF copied to draft/.
- Follow-up: compare chart `density` added from the coordinator's copy of the approved WDI file
  (data/derived/wdi_health_education.csv, SH.MED.NUMW.P3 x 10, World ref 2022); CSV rows cite wdi:nurse-density:<cc> and
  nurse:cmp-density. The tex `% ledger:` comment cannot cite `wdi:nurse-density:us` (check_ledger's ID regex allows one
  colon only), so the text cites nurse:cmp-density. The chart prints 3 significant figures (134, 117); text matches.
  The World reference line passes through Indonesia's value label (32.4): tool placement.
