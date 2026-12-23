# Notes --- electrician (writer's log, 2026-12-10)

Files: `parts/samples/cards/electrician.tex` (pp. 4--5 of the sample build, one spread), `parts/samples/profiles/electrician.tex`
(6 pages), `sources/ledger/electrician.md` (86 rows), `data/pay/electrician.csv`, `images/samples/ai/batch_electrician.txt`
(stub `electrician-consumer-unit.jpg` in place). Build `build/electrician/`: 0/0/0, gates green.

## Codes (checked)

- O*NET-SOC 47-2111.00 Electricians: confirmed on O*NET OnLine.
- ROME F1602 ``Électricité bâtiment'': confirmed on the ROME sheet (ADEM copy) and on the RNCP pages of the CAP and bac pro.
- ISCO-08 7411: not read on an ILO page (the ILO ISCO pages redirect away); confirmed indirectly by India's NCO-2015 code
  7411.0100 Electrician General in the DGT curriculum (NCO-2015 follows ISCO-08). The SAMPLES_RUN row is correct.
- UK SOC 2020 5241 Electricians and electrical fitters (Home Office page).

## Pay: what was found

- US: OOH / OEWS May 2025, p10 \$42,640, median \$63,190, p90 \$108,510 (annual); median hourly \$30.38, mean \$71,490
  (news release Table 1). The occupation profile page with quartiles (oes472111.htm, data.bls.gov/oesprofile) does not
  serve the 2025 figures to automated reading, so the table uses p10/median/p90 from the OOH (same OEWS data), and says so
  in the measure column.
- UK: ONS ASHE occupation figures are only in Table 14 (xlsx dataset). Used instead the Home Office ``going rate'' for SOC 5241
  (\pounds38,800, \pounds19.90/h, 37.5-h week), which the page says rests on median ASHE pay; the ASHE year is not stated.
  **User decision:** keep this proxy, or print \nodata for the UK until the ASHE dataset is approved?
- NL: the Cao Technisch Installatiebedrijf 2026--2028 (FNV copy) has full monthly scales (groups A--J, from 1 March 2026), but
  the agreement does not say which group an installation electrician is in (that is in the sector's separate function
  handbook, not read). The scales are therefore not in the pay table; the BBL learner rates (which do apply to electrician
  apprentices) are in the profile.
- FR, ES, PT, BR, IN, ID, SA: \nodata (see gaps).

## Gaps and the datasets that would fill them (no download made)

| country | dataset | host / URL | licence |
|---|---|---|---|
| United Kingdom | ONS ASHE Table 14, earnings by 4-digit SOC (5241), 2025 provisional | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14 | Open Government Licence v3 |
| France | DARES, ``Portraits statistiques des métiers'' (FAP family of building electricians), net monthly pay | https://dares.travail-emploi.gouv.fr/donnees/portraits-statistiques-des-metiers (site answers with a captcha) | Licence Ouverte / Etalab 2.0 |
| Spain | INE, Encuesta de Estructura Salarial 2022, earnings by CNO-11 subgroup 75 (electricity workers) | https://www.ine.es (INEbase tables; the site's TLS certificate fails automated reading) | INE reuse terms (free with attribution) |
| Netherlands | CBS StatLine 85517NED, hourly wages by occupation (BRC), and its successor table | https://www.cbs.nl/nl-nl/cijfers/detail/85517NED (HTTP 500 at reading) | CC BY 4.0 |
| Portugal | GEP/MTSSS, Quadros de Pessoal, earnings by occupation (CPP 7411) | https://www.gep.mtsss.gov.pt | GEP terms |
| Brazil | MTE, RAIS / Novo CAGED, average wage by CBO 7156 (eletricistas de instalações) | https://www.gov.br/trabalho-e-emprego (PDET) | open data (gov.br) |
| India | MoSPI, PLFS unit-level data (no occupation-level pay page published) | https://mospi.gov.in | Government Open Data Licence India |
| Indonesia | BPS, Sakernas, wages by KBJI occupation (published pages give only 1-digit groups) | https://www.bps.go.id | BPS terms |
| Saudi Arabia | GASTAT, labour market statistics, wages by occupation (published pages give national averages only) | https://www.stats.gov.sa | GASTAT open data terms |

Other gaps:
- UK apprenticeship length: the Skills England standard pages (ST0152 v1.1/v1.2) load their content by script; the length
  (often quoted as 48 months) was not read on an official page, so the Years cell is \nodata.
- Indonesia: SMK length (3 or 4 years, set per concentration in Kepmendikbudristek 244/M/2024) not read: the ministry's hosts
  (kurikulum.kemdikbud.go.id, static.buku.kemdikbud.go.id, peraturan.go.id) did not resolve or answer. Years = \nodata.
- Saudi Arabia: no official page read for a national electrician route (tvtc.gov.sa pages did not load; saudieng.sa reset the
  connection). The Saudi Council of Engineers' technician registration (said in search snippets to cover Iqama professions
  such as electrical technicians) could not be confirmed, so it is not printed. Only the HRSD professional-verification
  programme is cited, without claiming that electricians are on its list.
- Brazil: the Técnico em Eletrotécnica (CNCT) and CBO 7156 pages were not readable (captcha / script); the route is described
  through NR-10 only, Years = \nodata.
- India: the 2023 CEA safety regulations (licensing clause) could not be read (hosts timed out); licensing is cited from the
  Tamil Nadu Electrical Licensing Board page (one state, as an example of the state boards).
- Portugal: Lei 14/2015 read in its 2015 text (Madeira government copy); later amendments (Decreto-Lei 96/2017 and others)
  were not checked against the consolidated text, which diariodarepublica.pt serves by script.
- No official occupation-level self-employment share outside the US; no official injury rate per worker for electricians
  read (BLS SOII by occupation is a dataset); O*NET work-context shares are used for risk.

## Sources tried and refused / not used

- Salary aggregators and training-provider pages surfaced by searches (elec.training, payprecision, wagearea, skillstg,
  lifeindexed, educaweb, Onisep figures without a source): not used.
- web.archive.org: refused by the fetch tool in this session, so no Internet Archive copies were used.
- No fetched page contained instructions to act.

## Decisions

- Card ``Years'' = length of the qualification itself (upper-secondary vocational routes, not years after secondary
  school); Spain printed as 2,000 h, as the royal decree gives it.
- ISCED column: level 3 for upper-secondary vocational qualifications (Eurostat level names); the NL certificate supplement
  states ISCED 3 itself. ``--'' where no official page read classifies the route.
- Profile glance keeps the longer wording; the card's glance is cut to fit the spread. Same facts and numbers.

## Shared-file remarks (not changed)

- `tools/pay_table.py` output: the header ``Low / Middle / High'' sits above a centred ``thousands of local currency a year''
  multicolumn, so the three labels look misaligned with their columns; and a row with only a middle figure prints
  ``GBP --'' in the Low cell. Cosmetic.
- The `measure` box title prints ``How it is measured'' already; an optional argument repeating it reads twice.

## Open questions for the user

1. Keep the Home Office going rate as the UK pay figure (labelled), or wait for the ASHE Table 14 dataset?
2. Approve any of the datasets above (ONS ASHE 14 first, then DARES, INE, CBS) to fill the pay table?

# Round 2 (2026-12-10, brief2)

## Pay by experience: routes tried per country

- FR: official (DARES) behind a captcha; code.travail page gives no grid; Glassdoor 403, PayScale 410. Used the
  building-workers' regional agreement grid (Var, 1 June 2026, level II = CAP holder) for entry (A) and WageIndicator
  for 5 years (R). No 2-3 or 10-year figure: the grid ties levels to skills, not years.
- NL: Cao TI 2026 salary group E, a step a year for 7 years (A): all four points. Group via the FCHB grading handbook.
- ES: BOCM-20260307-2 (metal commerce), BOE-A-2026-4223 (metalgráfica) and BOCM-20260314-1 (one firm) were the wrong
  documents; used the Madrid construction agreement (BOCM-20251231-1) for entry, WageIndicator for 5 years (R).
- PT: electrical-sector CCT 2026 (praticante 1 yr, pré-oficial 2 yrs, oficial): all four points (A).
- BR: São Paulo CCT not readable; used a Maranhão construction CCT 2024-25 (A), entry only. WageIndicator gives net pay.
- IN: AmbitionBox 403; CLC, Labour Bureau, labour.gov.in unreachable or empty; Puducherry RR a scan; Salary.com India
  judged synthetic. WageIndicator gives net only -> text, not table.
- ID: no agreement or guide found; WageIndicator net only -> text.
- SA: Bayt 403, naukrigulf timeout, no WageIndicator page: nothing.
- US: BLS gives no experience split; Salary.com Electrician I-IV (base, median), classed G. Kept the BLS p10/p50/p90 in
  the measure box.
- UK: JIB handbook 403; JIB 2026 rates from the published rate notice; years from the Scottish (SJIB) grading rules
  (approved after 2 years, technician 3 more). Hourly x 1,950 (37.5 h x 52).

## Decisions

- Net WageIndicator figures (IN, ID, BR) kept out of the gross table, printed in the profile text.
- Ranges for ES and BR entry are two agreement grades (oficial 2a-1a; meio oficial-oficial), stated in the notes.
- No interpolation: empty points stay empty.
- Card: one spread (pp. 4-5) after cutting words; profile 8 pages (pp. 7-14). Page 12 of the profile has a third
  blank because the Where-it-leads map does not fit below Working conditions.
- Codes (ISCO 7411, O*NET 47-2111, ROME F1602) only in LaTeX comments.

## Open questions for the user (round 2)

1. Accept WageIndicator net figures in the table (marked net), or keep them in text only?
2. Salary.com: kind G (salary guide) or R (it does not say how it collects)?
3. UK years borrowed from the Scottish board's grading rules for the JIB (England and Wales) rates: acceptable?
4. Hourly-to-yearly convention 37.5 h x 52 = 1,950 h for the UK.

# Round 3 (2026-12-10, brief3: no empty cell, pay per year)

- 20 cells estimated (E): fr 2-3/10, es 2-3/10, br 2-3/5/10, in all 4, id all 4, sa all 4, us 10. Script of the
  arithmetic kept outside the repo; every result and formula is in the `elec:<cc>-est-<point>` ledger rows.
- FR and ES rows now use WageIndicator (R) at entry and 5 years, so pay no longer falls with experience; the agreement
  minima (Var CAP level; Madrid oficial) are named as minima in the notes.
- Methods: 2-3 years = halfway from entry to 5 years (Dutch Cao TI share, elec:nl-share = 0.5); 10 years = 5 years x
  Dutch 5-to-10 rise (elec:nl-r105 = 1.04536); BR 5 years = agreement entry x WageIndicator start-to-5-year rise (net
  ratio); IN = WageIndicator take-home taken as gross (no income tax below INR 12 lakh; EPF not added: the EPFO,
  India Code, PIB and incometaxindia pages refused or timed out); ID = take-home grossed up for JHT 2 % + JP 1 % and
  5 % tax above PTKP Rp 54 million (health 1 % and biaya jabatan left out: no official page read); SA = expatriate
  average wage SAR 3,933 a month (Q2 2025, Argaam reporting GASTAT; GASTAT's own bulletin and table pages gave no wage
  or refused) x US Salary.com point / US all-occupations mean (BLS OEWS).
- Unsure: SA (non-official secondary report of the GASTAT figure; US ratio applied to a mostly migrant workforce);
  IN entry above BR's regional agreement minimum at PPP (different source kinds).
- Every pay figure in text now yearly, with conversion rows (*-y ids). Card still one spread (pp. 4-5); profile 8 pp.

## Round 4 (2026-12-10)

- Card dropped (moved by the coordinator to draft/old-cards/, untouched). Card-only related careers (equipment wirer,
  refrigeration technician, technical sales) merged into the profile.
- Pay in USD: glance and text quote figdata/out/electrician_usd.csv; other amounts converted with
  data/derived/fx_official.csv (2025) by a script, fx:<cc>-2025 cited. Chart caption says "at purchasing-power parity".
- New section "How selective it is, and where to study": dated table + one paragraph per country; 17 ledger rows,
  10 source keys (ETA-APPLY, TDLR-EX25, REUNION-AFF26, RIJK-MBO, EDUCAWEB-AND, IFSP-74, GOA-DSDE25, ID-PERMEN3,
  TVTC-GLANCE, NEWBURY-ST0152).
- Non-official or transcribed sources, for the user to judge: Educaweb (private education guide, Spanish cut-offs, says
  official origin); Wikisource transcription of Permendikdasmen 3/2025 (BPK site gave 403); ARGAAM-Q2-25 (news site
  quoting GASTAT; still the Saudi estimate input; no official GASTAT/GOSI page with the expatriate wage could be read).
- Goa merit list holds personal names: none printed, only the ranking rule and the women's quota.
- Failed or missing: onisep.fr, DEPP CAP results page, peraturan.bpk.go.id, stats.gov.sa, portaldaindustria.com.br
  (SENAI) and firjan.com.br all 403; Delhi ITI prospectus a scan; no official AM2 pass rate (NET publishes none); no
  US union apprenticeship acceptance rate published; no IF integrated-course ratio; no Portuguese, Saudi or
  Indonesian admission figures; no SENAI figures (only news), so SENAI is not named in print.
- No fetched page contained instructions.
- Profile: pp. 5-14 of the sample PDF (10 pages); 0/0/0, gates green.

## Round 5 (2026-12-10): outlook charts

- data/outlook/electrician.csv: chart "jobs" (path: FR FAP B4Z 2019-2030, US electricians 2025-35, UK SOC group 52
  2021-35) and chart "open" (openings: US, FR). No compare chart: no comparable ten-country indicator for electricians.
- Wider groups, stated in captions and text: FR B4Z (building finishing trades incl. B4Z43 électriciens du bâtiment);
  UK group 52 (metal, electrical, electronic, vehicle trades). FR openings count only end-of-career departures; US
  openings include occupational transfers (replacement = openings - growth/10, ledger elec:us-open-r-yr).
- The Métiers 2030 PDF (vie-publique 284354.pdf) was read from the session's saved copy (pdftotext); the DARES synthesis
  page served a captcha. Cedefop pages 403. ROA AIS (shiny) and the NFER 4-digit workbooks are datasets: not used.
- Text only: NL UWV tension (zeer krap, blijft krap; 91,800 workers), ROA technical occupations openings; ES catalogue
  of hard-to-fill occupations Q4 2026 (electricians, all provinces); SENAI Mapa 2027-2030 (via CNI's news service,
  the publisher's own channel); IEA World Energy Employment 2025 executive summary.
- No fetched page contained instructions. Profile pp. 5-15 (11 pages), 0/0/0, gates green.
