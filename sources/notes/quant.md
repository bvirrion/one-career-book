# Working notes --- quantitative analyst (slug `quant`), 2026-12-10

Writer: one Opus 5.5 agent. Files: `parts/samples/cards/quant.tex`, `parts/samples/profiles/quant.tex`,
`sources/ledger/quant.md`, `data/pay/quant.csv`, `images/samples/ai/batch_quant.txt` (stub `quant-desk.jpg` in place).
Build `build/quant/`: 0/0/0, gates green, card pp. 4--5 (one spread), profile 6 pages. Every page looked at, 130 dpi.

## Codes (checked)

- ISCO-08: no unit group of its own. 2413 Financial Analysts fits (``conduct quantitative analyses of information affecting
  investment programmes''), read in ISCO-08 Vol. I (ILO, 2012). 2120 Mathematicians, actuaries and statisticians is the
  other candidate; 2413 chosen because the work is investment analysis. Run-file row is right.
- O*NET-SOC 13-2099.01 Financial Quantitative Analysts: confirmed (Job Zone Five). Its wages, employment and projections
  are published only for the parent 13-2099 Financial Specialists, All Other.
- ROME: M1201 ``Analyse et ingénierie financière''. France Travail's own fiche (MétierScope) is JavaScript and could not be
  read; read the ROME v3 PDF republished by ADEM (Luxembourg public employment service, January 2022), whose access
  section is France's. ROME 4.0 (2024) may have renumbered; to check by the main session if a browser is available.
- UK SOC 2020: 2422 Finance and investment analysts and advisers is the likely proxy (not printed).

## Sources refused or unreadable

- bls.gov OEWS occupation pages (oes132099.htm, 2025 and 2024 paths) redirect scripts to the OEWS home page; the OOH page
  read fine. web.archive.org is blocked for WebFetch in this environment.
- onisep.fr (403), enseignementsup-recherche.gouv.fr (403), education.gov.in NEP PDF (403), portal.mec.gov.br (DNS),
  kemdikbud.go.id subdomains (DNS), peraturan.go.id (timeout), peraturan.bpk.go.id (403), FCA Handbook SYSC 27.8
  (JavaScript only), uis.unesco.org ISCED PDF (404).
- Not used as sources (not official): Opcodirect, l'Etudiant, Apec, Careers360, university regulations (Indonesia),
  a third-party ISCO mirror, Fortune (cited in the One Quant Book ledger). No page asked the agent to do anything.

## Reuse of One Quant Book 17 (for the user to confirm)

1. `../one-quant-book/data/industry/oews_finance.csv`, row 523000 / 13-2099 (BLS OEWS May 2025 national
   industry-specific, file oesm25in4.zip via Internet Archive): p25 76,900, median 100,190, p75 164,340, employment
   14,410. Printed: the US row of the pay table (card and profile), the glance Pay line, the measure box. Ledger
   `quant:us-pay-p25/p50/p75/emp`, source BLS-OEWS-523.
2. `../one-quant-book/data/industry/lca_soc.csv`, fy 2025, scope ``all finance'', 13-2099.01 (DOL OFLC LCA disclosure
   data): 1,294 applications, 32 employers, median offered base by wage level 112,500 / 140,000 / 175,000 / 194,392.
   Printed: profile ``Pay that names the quant code'' paragraph and the progression ladder. Ledger `quant:us-lca-*`.
   Caveat printed: visa offers, base salary only, employers selected by One Quant Book 17.
3. Quotations taken from the One Quant Book 17 ledger (chapter 14): OEWS technical-notes definition of wages (F10) and the
   DOL wage-level definitions (F3). Ledger `quant:us-oews-wages`, `quant:us-lca-levels` (accessed 2026-09-29).
The EBA high-earner figures were read directly on the EBA press release, not reused.

## Gaps (printed as \nodata or not printed) and the datasets that would fill them

- Pay, nine countries: no official statistic separates quants. Datasets that would give a proxy group:
  UK ONS ASHE Table 14 (SOC 2020 2422), ons.gov.uk, Open Government Licence v3.0; France INSEE ``Base Tous salariés''
  (by PCS occupation), insee.fr, Licence Ouverte; Spain INE Encuesta de Estructura Salarial (CNO-11, 2-digit only);
  Portugal GEP/MTSSS Quadros de Pessoal; Netherlands CBS StatLine occupation tables; Brazil RAIS (MTE, by CBO);
  India PLFS unit-level data (MoSPI); Indonesia Sakernas (BPS); Saudi GASTAT Labour Force Survey. None was downloaded.
  Even these would be proxies (financial analysts), not quants.
- US national 13-2099 percentiles (p25/p75, all industries) are in the OEWS table but the bls.gov page could not be read;
  only the O*NET median (81,100) is printed.
- Programme lengths: Brazil (only ``mestrado at least one year'' from CAPES) and Indonesia (Permendikbudristek 53/2023
  not readable) print \nodata in the Years column. The Indonesian qualification name ``Magister (S2)'' has no ledger row.
- Hours: official figures only for the US (O*NET work context); France and UK give legal rules only (forfait jours 218
  days; 48-hour opt-out).
- Licence column ``--'' for eight countries means ``no registration of the analyst role found in the regulator's rules'',
  not a full legal check (EU MiFID knowledge-and-competence rules apply to staff giving advice or information to clients).

## Decisions

- The US pay row uses 13-2099 in the securities industry (the quant code's own parent, where quants work) rather than the
  all-industry 13-2099 median (81,100, includes government) or 13-2051 financial analysts (124,370 in securities); both
  alternatives are printed in the measure box.
- Non-official subject list (``mathematics, physics, CS, financial engineering'') not printed as fact; the text says
  ``heavy in mathematics'' on O*NET knowledge scores and ROME's access text.
- Progression ladder: no source gives years between steps; DOL wage levels used as the rungs' official frame.

## Shared-file issue for the main session

- `tools/pay_table.py` writes `\nodata --- <measure>`; `\nodata` is a macro without arguments, so TeX eats the space and
  the table prints ``no official figure— statistics''. Fix: write `\nodata{} --- ` in the generator. Worked around here by
  leaving the measure cell empty for the nine \nodata rows.
- The PPP chart with one bar (US only) is required by the template; the user may prefer to drop the chart when fewer
  than three countries publish a figure.

## Round 2 (2026-12-10)

Changes: pay by experience (new CSV format), "Where it leads" (card list; profile TikZ map and text), codes moved to a
comment, opening scene removed, "A working day" section in both, "Working conditions" in the profile. Card pp. 4-5 (one
spread); profile pp. 7-13 (7 pages). Gates green; every page viewed at 130 dpi; PDF copied to draft/.

### Pay: routes tried per country
- fr: O none (no quant occupation in INSEE pages); A none for quants; **G Michael Page, Étude de rémunérations 2026**
  (PDF copy on a school's alumni site; michaelpage.fr grid page confirms method: fixed gross, Paris region, years in
  post) -- full row. Other guides found by search (Seyos 403; Travail-Industrie, ECE school pages: not recruiters).
- nl: O/A none; **G Platinum & Partners, Amsterdam page** (0-3, 3-6 years). Robert Walters/Hays NL guides: no quant row
  found; Jooble/Payscale: no years. Dutch bonus cap eased by the Eerste Kamer on 19 May 2026 (Loyens & Loeff news, not used).
- es: Michael Page Spain 2026 (third-party copy): market-risk rows junior/senior without years, no quant row; Hays 2026
  press coverage: no quant row; Barclay Simpson: London/New York only. \nodata.
- pt: Michael Page/Hays PT: no quant row found; NettoCalc gives financial analysts only. \nodata.
- br: Robert Half Guia Salarial 2027 (mercado financeiro): no quant row, levels without years. \nodata.
- in: Michael Page India 2025 PDF: no quant row; AmbitionBox and Glassdoor India refuse automated reading (403);
  Indeed India: 11 salaries, no years; Payscale returns 410 Gone. \nodata.
- id: no quant row in any guide or self-reported site found. \nodata.
- sa: no Riyadh quant row (Platinum & Partners gives Dubai only as an index 90-100 of London); Payscale/TalentUp:
  financial analysts or statisticians only. \nodata.
- us: **O DOL LCA wage level I** (One Quant Book 17 derived table, to be confirmed by the user) at entry; **G Platinum &
  Partners New York** 3-6 years at 5 years. Barclay Simpson NY: titles without years. Levels.fyi quant developer US:
  no years. PayScale 410.
- uk: **G Platinum & Partners Quant Salary Guide 2026** (0-2, 2-4, 4-8, 8+ years, base and total). Investigo 2026
  guide (perm "highly skilled"/"expert", no years) and Barclay Simpson 2026 (analyst..MD, no years) used only for
  "Where it leads". Glassdoor UK 403.

### One Quant Book reuse added in round 2 (for the user to confirm)
- NYSE core session (Markets III ch. 29 ledger F5), Eurex EURO STOXX 50 futures session (Book 17 ch. 26 F8), a
  multi-manager fund's Form ADV Part 2A on PM pay (Book 17 ch. 22 F1). Round-1 reuses unchanged (LCA levels I-IV,
  OEWS 13-2099 in NAICS 523).

### Not found anywhere
Quant start/end times, breaks, remote-work share, self-employed share, night/weekend/on-call shares, years before
CTO/head-of-technology or bank head-of-quant moves, a Sharpe-ratio threshold for the PM move.
No page asked the agent to act; no personal detail was sent anywhere.

## Round 3 (2026-12-10)

Ruling 6 (no empty cell): 22 cells estimated (E), every one with a `quant:<cc>-est-<point>` ledger row giving formula and
inputs (computed by script /tmp scratch `est.py`, three significant figures).
- es (4), br (4): software-developer pay of the country (sibling ledger rows dev:es-*, dev:br-g-*, dev:br-13th; read
  only) x the quant/developer ratio of the same Michael Page 2026 Paris study (quant:fr-g*, quant:fr-g-dev: 1.0543,
  1.0748, 1.1481, 1.1875 at the four points). Brazil uses the developer offers 0--2 years (dev:br-g-0), not the
  agreement floor, so the row is one source.
- pt, id, sa (4 each): same for entry, 5, 10; 2--3 years = entry estimate x Paris quant growth 0 -> 2--3 (1.1856).
- in (4): 2--3, 5, 10 from developer pay; entry = 2--3 estimate x Paris growth 2--3 -> 0 (0.8435).
- nl, us (1 each, 10 years): 5-year guide figure x London quant-researcher growth 5 -> 10 (1.6935).
- nl and us 2--3 years now the published 0--3 band (contains 2--3 years), not an estimate; us entry switched from the
  LCA level I (O) to the New York guide's 0--3 band so the row is one source; LCA stays in the measure box.
Ruling 7: PM payouts now with yearly totals (Platinum & Partners: emerging GBP 300k--800k, established 600k--2.5M+);
Barclay Simpson's PM shares have no yearly amount and say so.
Unsure: estimated rows describe bank/asset-manager quants (Paris ratio) while UK/NL/US are hedge-fund quants; Spain's
entry (EUR 21--32k) rests on a self-reported developer figure and may be low for bank quants.

### Round 3, recomputed after the developer writer's round 3
- pt, id, sa at 2--3 years: now the published developer band (dev:pt-r-0, dev:id-g-0, dev:sa-g-0, as the developer
  table places them) x the Paris quant/developer ratio at 2--3 years (1.0748): pt 33,000; id 64.5M--103M; sa 155k--232k.
- sa at 10 years: the developer table dropped the Lead Developer band (dev:sa-g-10); the quant estimate is now
  quant:sa-est-5 x Paris quant growth 5 -> 10 (1.2258) = SAR 304k--473k (was 542k--784k), an estimate built on an estimate.
- br entry already used dev:br-g-0; in entry kept on the published dev:in-g-2 (not dev:in-est-0); es unchanged.
- Fixed a CSV row where an unquoted comma split the nl/us 10-year method phrase.

## Round 4 (2026-12-10): profile only, USD, selectivity section

- Cards dropped (coordinator moved the card file to draft/old-cards/); nothing from the card needed moving.
- USD: the text's GBP/EUR amounts carry a USD figure (2025 rate, fx ids on the line); the At-a-glance pay is in USD from
  figdata/out/quant_usd.csv; the CSV notes carry USD conversions of the bonus amounts; chart caption says PPP.
- New section "How selective it is, and where to study": ten country paragraphs, each ending with a verdict, and a dated
  summary table at the end. 44 new source keys (PF-SU ... KFUPM-ADM) and 45 rows quant:fr-pf ... quant:uk-fee-usd.
- Sources were read by three research helpers (France; UK/US; the other seven countries). Refused automated reading:
  UCL and Columbia (not used). No page asked the helpers to do anything; none was skipped for that reason.
- Gaps: no intake for Probabilités et Finance or M2MO; no Oxford MCF class size; no USP cut-off; no admission figures for
  KFUPM; no official size of the quant industry in the seven smaller markets. The UI SIMAK page is titled 2025 while its
  columns say 2026: printed as 2025 (the SNBT year), to confirm.
- Layout: \needspace{0.6\textheight} before "Pay by experience" so the heading is not left alone at a page foot.
- Build 0/0/0, gates green, PDF 14 pages (profile pp. 1-10), copied to draft/.
- Scratch: one `rm -f r9-*.png` in the scratchpad matched no file (deleted nothing); later renders used new prefixes.

## Round 5 (2026-12-10): outlook charts

- data/outlook/quant.csv: chart `jobs` (path: US 13-2099 OEWS 2021-25 recorded + BLS 2025-35 projected ratio applied to
  OEWS 2025; France FAP Q2Z 2019-30; UK SOC2020 group 24 baseline 2020-35; Dutch class dropped from the chart because its
  line lay on the US one) and chart `open` (openings per 100 jobs: US, UK, NL, FR). No compare chart: no comparable
  indicator for quants. 17 new source keys, 23 rows (quant:us-1399-ep ... quant:open-method).
- Sources read by two research helpers (BLS; Europe). Refused automated reading: vie-publique copy of Les métiers en
  2030, the Dares synthèse PDF, House of Commons Library SN06193. No page gave instructions.
- Needs a dataset (not fetched): DfE revised projections workbooks (Nations.zip, assets.publishing.service.gov.uk, OGL
  v3); ROA AIS (roastatistics.maastrichtuniversity.nl); Cedefop Skills Forecast data tool; OEWS national XLSX
  (oesm24nat.zip, oesm25nat.zip, bls.gov, public domain); CBS StatLine.
- Tool feature wanted: path series keyed by group within one country (to compare US occupations).
- Build 0/0/0, gates green, PDF 15 pages (profile pp. 1-11), copied to draft/.
