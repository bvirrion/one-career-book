# Notes --- Book 1, Building Trades (writer's log, from 2026-12-11)

## Decisions

- 2026-12-11: solar installer scope = photovoltaic only (solar water heating belongs to heating/plumbing). No
  merge or split so far.

- 2026-12-11: order of work. Chapter 1 (apprenticeship systems) written first. Chapters 2--4 (the trade and technician
  course families) are written after the careers of their family, because the course names, lengths and rules per
  country are the same facts each career's Routes-in table needs: one research pass instead of two. Section 5 of every
  study chapter at the end, as the run file says.
- Shared figures of several careers (collective agreements covering many building trades, the Saudi estimate inputs,
  WageIndicator conversion rules) are cited by id from the ledger where they first appear (electrician or an earlier
  career), never copied.

## Shared pay sources (cited from several careers; rows live in the study ledgers)

- NL: Cao TI 2026 minima (study-electrical-energy, stelen:nl-ti-*), groups D/F/G; family 36 (plumbing/heating) and
  54 (refrigeration) of the grading handbook. Dutch-scale estimate ratios per group: stelen:nl-d-share 0.507,
  stelen:nl-d-r 1.0298 (group D); electrician's elec:nl-share/elec:nl-r105 for group E.
- Indonesia gross-up: 15 % bracket row stappr:id-pph15 (DJPB-PAJAK25) for take-home above about Rp 9.5 million.
- PT: Madeira construction CCTV ASSICOM--SICOMA, 2026 table (JORAM III Série n.º 2, 30 January 2026,
  https://joram.madeira.gov.pt/joram/3serie/Ano%20de%202026/IIISerie-002-2026-01-30.pdf), with a draft extension
  order to all Madeira employers in the same issue: 1.º oficial 1,046.08, 2.º oficial 996.35, praticante 980.00,
  ladrilhador/estucador 1,046.08, montador de andaimes 996.35, condutor manobrador / grua de torre 1,009.01,
  encarregado geral 1,346.19, topógrafo 1,265.00, desenhador e medidor 1,168.44, desenhador projetista 1,467.00.
  To use for tiler, plasterer, scaffolder, crane, plant, site manager, land surveyor, draughtsperson (regional; say so).
  Canalizador not named in the groups read, so the plumber uses WageIndicator.
- BR: Açailândia (MA) construction CCT 2024/25 (BR-CCT-MA in electrician.md): Oficial includes bombeiro hidráulico,
  carpinteiro, pedreiro, pintor, armador; Montador de andaime 2,602.60; Qualificado I includes operador de grua,
  soldador, mecânico de refrigeração, operador de retroescavadeira; Qualificado II includes operador de guindaste,
  soldador mig/tig, operador de escavadeira; Meio oficial 1,749.00.
- UK: Home Office Appendix Skilled Occupations. Use Table 1a only (going rate = median ASHE, floor £33,400; codes
  for applicants granted before 22 July 2025): 5315 £38,100; 5225 £41,100 (£21.08); 5241 £38,800; 5311 £35,000;
  5321 £34,200; 5213 £34,900; 5330 £41,800; 3120 CAD/drawing/architectural technicians £33,800; 5312, 5313, 5314,
  5316, 5317, 5319, 5322, 5323, 3114 at the £33,400 floor; 8221/8222/8229/3122 not in Table 1a. Table 2/2aa
  (25th percentile, lower) not used. Table 2: 2453 QS £38,500, 2454 chartered surveyors £36,000, 2455 £36,600
  (25th-percentile based; Table 1 median values for these RQF6 codes: 2453 £48,600, 2454 £43,800, 2455 £44,300).
- WageIndicator: several trades show identical ranges in some countries (FR, US, ID: plumber = AC mechanic), so its
  bands are coarse; quoted as published.

## Gaps and datasets that would fill them (no download made)

- Solar installer: no published pay outside NL (Cao TI family 38) and the US (BLS percentiles only); cells outside NL
  are E, equal to the electrician's cells (US scaled by the median ratio). A dataset that would fill it: none public
  by experience; national LFS microdata by occupation (not requested).

| country | dataset | host / URL | licence | would fill |
|---|---|---|---|---|

## Sources refused / not used; pages with instructions

- Refused automated reading (HTTP 403 or reset), 2026-12-11: bps.go.id (press releases, EN and ID), apprenticeship.gov
  (data page and construction fact sheet), pib.gov.in, eduscol.education.gouv.fr HTML pages (its PDFs load), onisep.fr,
  todofp.es (connection reset), ecfr.gov (redirect to an unblock page; 29 CFR 29.5 read on Cornell LII instead),
  kurikulum.kemdikbud.go.id (does not resolve), rdsdewestbengal.dgt.gov.in (certificate error).
- web.archive.org: refused by the session's permission classifier (not used).
- compagnons-du-devoir.com: key-figures block shows placeholder zeros; not used.
- jib-pmes.org (plumbing agreement rates are members-only); SNIJIB and BESNA rates not found on a public page.
- PayScale (HTTP 410); Salary.com plumber levels give no years (not used). skillsengland URL with
  apprenticeship-standards/... 404 (the apprenticeships/st0303-v1-2 page works). firjan.com.br PDFs 403.
  cstaricalcutta.gov.in with www: certificate error (the DGT copy was read).

## Shared-file needs (not changed)
- `styles/`: the shared `dated` box is breakable (tcolorbox), so a dated table inside a float stretched the page's
  skips; Book 1 defines a local unbreakable `datedfloat` in `parts/book1/book.tex`. Other books may want a shared
  variant.
- The electrician chapter is also built by `one_career_book_sample_electrician.tex` and `one_career_book_samples.tex`,
  so its Related careers section carries no `\cref` to other Book 1 chapters (they would be undefined in the samples).

## WageIndicator slugs for the structural and technician careers (read 2026-12-11; base https://wageindicator.org)

Country listing pages: es-es/trabajo-en-espana/funcion-y-sueldo/, pt-br/trabalho-em-brasil/trabalho-e-salario/,
id-id/bekerja-di-indonesia/pekerjaan-dan-gaji/, en-in/work-in-india/role-and-pay/, fr-fr/travail-en-france/emplois-et-salaires/,
pt-pt/trabalho-em-portugal/emprego-e-salario/. UK en-gb/work-in-uk/role-and-pay/<english-slug>/ and US
en-us/work-in-usa/job-description-and-salary/<english-slug> (e.g. painters-and-related-workers). Welders are past offset
100000 of each listing (not read yet).

| occ | fr (france-...) | es | pt | br (brasil-...) | in (india-...) | id (indonesia-...) |
|---|---|---|---|---|---|---|
| painter | peintres-en-batiment-et-poseurs-de-papiers-peints | pintores-y-afines | pintores-e-trabalhadores-relacionados | pintores-de-obras-e-revestidores-de-interiores | painters-and-related-workers | tukang-cat |
| tiler | poseurs-de-revetements-de-sol-et-carreleurs | colocadores-de-pisos-y-baldosas | instaladores-de-chaos-e-azulejos | ladrilheiros | floor-layers-and-tile-setters | pemasang-lapisan-lantai-dan-ubin |
| plasterer | platriers | yeseros | estucadores | estucadores | plasterers | tukang-plester |
| bricklayer | macons | albaniles-y-trabajadores-de-la-construccion | trolhas-e-trabalhadores-relacionados | pedreiros-e-similares | bricklayers-and-related-workers | buruh-pemasang-batu |
| roofer | couvreurs-et-zingueurs | techadores | telhadores | telhadores | roofers | pembuat-atap |
| carpenter | charpentiers-en-bois-et-menuisiers-du-batiment | carpinteros-y-ebanistas | carpinteiros-e-marceneiros | carpinteiros-e-marceneiros | carpenters-and-joiners | tukang-kayu-dan-pembuat-mebel |
| struct. metal (scaffolder proxy?) | charpentiers-metalliers-et-monteurs-de-charpentes-metalliques | constructores-de-estructuras-metalicas | preparadores-e-montadores-de-metal-estrutural | montadores-de-estruturas-metalicas | structural-metal-preparers-and-erectors | pembuat-dan-pendiri-struktur-logam |
| crane | conducteurs-de-grues-d2019engins-de-levage-divers-et-de-materiels-similaires | operadores-de-gruas-y-montacargas | operadores-de-gruas-monta-cargas-e-plantas-relacionadas | operadores-de-equipamentos-de-movimentacao-de-cargas | crane-hoist-and-related-plant-operators | operator-peralatan-yang-berkaitan-dengan-alat-alat-pengangkat-dan-mesin-derek |
| plant | conducteurs-d2019engins-de-terrassement-et-de-materiels-similaires | operadores-de-plantas-de-movimiento-de-tierra-y-relacionados | operadores-de-maquinaria-de-terraplanagem-e-outra-relacionada | operadores-de-equipamentos-de-terraplanagem-e-similares | earthmoving-and-related-plant-operators | operator-peralatan-traktor |
| civil eng. tech | techniciens-du-genie-civil | tecnicos-en-ingenieria-civil | tecnicos-de-engenharia-civil | tecnicos-de-engenharia-civil | civil-engineering-technicians | ahli-ahli-teknik-sipil |
| draughtsperson | dessinateurs-industriels | dibujantes | autores-de-projectos | projetista | draughtspersons | pembuat-sketsa |
| surveyor | cartographes-et-geometres | cartografos-y-agrimensores-o-topografos | cartografos-e-agrimensores | cartografos-e-agrimensores | cartographers-and-surveyors | pembuat-peta-dan-juru-ukur-tanah |
| constr. supervisor | superviseurs-batiment | supervisores-de-construccion | supervisores-de-construcao | supervisores-de-construcao | construction-supervisors | pengawas-konstruksi |
| welder | (not yet) | (not yet) | (not yet) | (not yet) | (not yet) | tukang-las-dan-alat-pemotong-api |

## Dutch agreements for the structural family (read 2026-12-11)

- Painters: cao SAVG (Schilders-, Afwerkings-, Vastgoedonderhoud- en Glaszetbedrijf), FNV page
  https://www.fnv.nl/cao-sector/bouwen-wonen/schilders/salarisschalen-cao-schilders : hourly x 162.5 = month, from 1 July
  2026; LG2 Schilder 1, LG4 Schilder 2 (t1 3299, t2 3403, t3 3515, t4 3627, t5 3749, t6 3837, t7 3933, t8 4024, t9 4123),
  LG5 Allround schilder (t1 3478 ... t9 4340), LG6 voorman, LG7 uitvoerder. One trede a year (week 25); above trede 5 by
  assessment.
- Afbouw (plasterers; scope includes tiling firms, but no tiler reference function): cao Afbouw 2026-2027, FNV PDF
  loontabellen https://www.fnv.nl/getmedia/5ab08dde-a8ee-4998-a47c-a676cfd556c4/493-loontabellen-cao-afbouw-2026-2027-v17022026.pdf
  hourly from 1 Jan 2026, 21+: group 4b (Stukadoor 4.1.2): 0y 19.21, 1y 20.84, 2y 21.64, 3y 22.48, 4y+ 23.31; group 6b
  (meewerkend voorman) 4y 27.41; group 3b 4y 22.59. Full cao text (37.5 h week, art. on arbeidsduur line ~1079; function
  table bijlage) https://www.fnv.nl/getmedia/8125d076-e8d8-4394-b60e-593ceb18b4a5/493-afbouw-cao-01-01-2026-tm-31-12-2027-v02062026.pdf
- Tiler: WageIndicator's FR, BR, IN, ID and US pages for floor layers and tile setters give exactly the plumbers' figures
  (coarse bands). NL and BR tiler pay are E (no tiler grade in cao Afbouw or the Açailândia CCT).
- pay_table.py prints INR above 999k as ``1050k'' instead of ``1.05M'' (shared tool; see the tiler table): a need for
  the main session.
- Dutch site trades: cao Bouw & Infra (CAO-BI text 17 Nov 2026, CAO-BIT tables), one hourly guarantee per group A-E, no
  steps by years, 40 h a week (2,080 h a year), 8 % holiday allowance not included. Group map in ststfi:nl-bi-* rows.
  Pay recipe: entry = the II grade (A), later points the I grade (E, an assumption of when the I grade is reached).
- UK going rates (HO-ASO Table 1a, read 2026-12-11): 5312 stonemasons 33,400; 5313 bricklayers 33,400; 5314 roofers,
  roof tilers and slaters 33,400; 5316 carpenters and joiners 33,400; 5319 trades n.e.c. 33,400; 5213 welding 34,900;
  5311 steel erectors 35,000; 5330 supervisors 41,800; 3114 building and civil engineering technicians 33,400; 3120 CAD
  33,800. Table 1: 2452 chartered architectural technologists 35,800; 2454 chartered surveyors 43,800; 2455
  construction project managers 44,300. NOT listed: 8149 scaffolders, 8221 crane drivers, 8229 plant operators.
- Coordinator rule (2026-12-11): AI prompts never say ``unrecognisable'' or ``blurred faces''; write ``an ordinary natural
  face, not any real person''; vary who is shown (women and men, ages) for the remaining trades. Roofer prompt redone.
- Scaffolder: weakest pay of the structural family. WageIndicator has ISCO 7119 (building frame trades n.e.c., incl.
  scaffolders) only for US (building-frame-and-related-trades-workers-all) and India (india-building-frame-and-related-
  trades-workers, figures identical to bricklayers); FR/ES/PT/BR/ID/UK use the bricklayers' pages (E, scaf:wi-proxy).
  No BLS/O*NET scaffolder occupation (counted in 47-2061 construction laborers); no UK going rate (SOC 8149 not listed).
  Brazil CCT has Montador de andaime (A).
- Welder, crane, plant (2026-12-11): WageIndicator prints IDENTICAL figures for crane/hoist operators and earthmoving
  plant operators in FR, BR, IN and UK (said in the plant chapter's measure box, row plant:wi-same). WI US y5 < start for
  crane and plant (survey quirk; kept as published). BLS medians printed in the measure boxes (crane 68,080, plant 59,600,
  welder 53,750). Brazil CCT Qualificado I/II lists stored once in study-structural-finishing (ststfi:br-cct-q1-list,
  q2, q2-list). Saudi: GOSI Basic OSH Standards (crane operators need a valid licence); SASO operator-licence e-service
  page 404 (not used). Routes in for plant operators in ES, PT, BR, IN, ID, SA: \nodata.
- Technician family pay (2026-12-11): NL staff (uta) salaries of cao Bouw & Infra table 4.9 (levels 1-6, min-max an hour
  from 1-1-2026; 104/110/116 % of the level minimum after 2/4/6 years, 4.9.2), rows stctec:nl-uta-*. Ladders: 1
  Uitvoering 3-6, 5 tekenkamer 3-6, 25 maatvoering 4. BR technicians: no CCT grade; entry = CCT meio/oficial floors x
  WI ratio (occupation / building electrician take-home at start), kind E. India above 12 lakh take-home: scratch
  paygen now grosses up with the new-regime slabs + 4 % cess (incometax.gov.in, AY 2026-27), standard deduction ignored.
- UK going rate 5330 supervisors 41,800 = USD 55,038. US: O*NET 47-1011 median 79,920 (913,300 jobs); BLS construction
  managers 114,990 (bachelor's typical).

## Pay searches (deeper pass, 2026-12-11)

Country-wide sources searched before keeping E cells:
- India: central-sphere minimum wages for construction (CLC, clc.gov.in min-wages page and VDA order PDFs
  mygov_17751372721.pdf, mygov_17592265211.pdf): site not answering (timeouts, 3 tries); labour.gov.in table PDF 403;
  WageIndicator's copy (en-in/.../13857-constructionmaintenance-of-roads-or-in-building-operations/) hides the figures
  behind an e-mail and phone form: NOT used (personal details). AmbitionBox profile pages: 403. India cells stay E
  (WageIndicator take-home, equal to gross below 12 lakh, or grossed up above).
- Saudi Arabia: GASTAT labour-market releases (stats.gov.sa news 146, LFS pages) give no wage by occupation on the
  pages; occupation tables are spreadsheets (dataset, not downloaded). Proposed dataset: GASTAT Labour Force Survey
  tables, average monthly wage by main occupation and nationality (stats.gov.sa, LFS publication tables; licence: GASTAT
  open data terms). Saudi cells stay E.
- France: Île-de-France agreement of 5 November 2025 on the minimum wages of building workers (IDCC 1597, effect
  6 February 2026, extended by arrêté of 27 January 2026), read through fiche-paie.fr's copy of the Légifrance text
  (Légifrance 403 to automated reading): N1P1 150 1,843; N1P2 170 1,855; N2 185 1,899; N3P1 210 2,038; N3P2 230 2,164;
  N4P1 250 2,292; N4P2 270 2,510 EUR a month for 35 h. FFB grid tool is members only.
- United Kingdom: CIJC Working Rule Agreement rates from 20 July 2026 (NASC news page): general operative 13.18, skill
  rates 4-1 13.30 / 14.07 / 15.04 / 15.61, craft 16.40 GBP an hour, 39-hour week; apprentices 8.29-16.40. WRA 2013
  text (HBF PDF) for the scaffolder (CISRS trainee and BASE skill 4; scaffolder and advanced: craft rate) and plant
  (mobile cranes <=5 t skill 4, 5-10 t skill 3, >10 t craft; tower cranes <=2 t 4, 2-10 t 3, 10-20 t 2, >20 t craft;
  dozers and dumpers 4-1 by size).
- Indonesia: BPS Keadaan Pekerja (Aug 2025, Feb 2026) gives net wage by main occupation group only in its tables
  (spreadsheet, dataset) and over all experience; BPS statistics-table pages and jakarta.bps.go.id (DKI ``Tarif Upah
  Tukang Bukan Mandor per Orang per Hari'') return 403; the national daily wage of building craftsmen (tukang bukan
  mandor) is found only for December 2020 (Rp 90,816 a day; too old). Proposed dataset: BPS table ``Rata-rata
  Upah/Gaji Bersih Sebulan ... Menurut Provinsi dan Jenis Pekerjaan Utama'' (bps.go.id statistics-table/2/NTgzIzI=).
  Indonesian cells stay E (WageIndicator take-home grossed up).
- Spain: the Madrid construction agreement (BOCM 31-12-2025, rows elec:es-madrid-*) now also gives the scaffolder's
  Spanish entry (A). Portugal: no construction-sector CCT table read (AECOPS/FEPICOP agreement not searched yet).
- Solar installer: no WageIndicator page in FR/ES/UK (search 2026-12-11); BLS solar PV installers used for the US;
  other countries keep the electrician's agreements as the closest inputs (E).
- Lift technician: French metalworking agreement (IDCC 3248) 2026 SMH amendment of 20 February 2026 (UIMM PDF) sets only
  the group F (managers) beginners' table; the class C-D minimums were not found on an official page (aggregators
  disagree). Lift cells stay E from the electrician's inputs; US from BLS elevator installers.
- Technicians (building/land surveyor, BIM): Brazil's construction agreement has no technician grade; MEC national
  catalogue of technical courses behind a captcha; BR stays E. US from BLS percentiles (E by experience point).
- Energy auditor: only England's National Careers Service figure (G); elsewhere the building surveyor's pay (E).
- Energy auditor sources read 2026-12-11 (not datasets): French DPE press kit (PDF, ecologie.gouv.fr), RVO label counts
  (web page), MHCLG EPC statistical release Q4 2025, BOE RD 390/2021 consolidated text, Academia ADENE PQ I page, BEE
  eligibility PDF, Permen ESDM 3/2025 (BPK PDF), RESNET rater page. Not found: number of EP-advisers, HERS raters,
  Portuguese PQ count, Indian CEA count (BEE "qualified list" PDFs not read), French diagnostician pay on France
  Travail (page is script-rendered, empty to the fetcher).
- Layout: a dated box (routes table, pay table) cannot break, so a page before it is often half empty (energy auditor
  p. 120, crane p. 26). Shared-style need: a breakable dated box (tcolorbox breakable) for tables.

## Deeper pass, second writer (2026-12-11 afternoon)

- Family sources added (see BOOK1_PROGRESS.md "Step 2, second writer"): FT-ES79, BLS-CFOI24, HSE-CON26, MITES-EAT25,
  FFB-ATMP24, BR-FIC13, IN-DGT-NSQF24, SA-LABOR, MHRSD-HEAT26; per career NCS-*, ONET-*-D, CISRS-TRAINEE, BOE-RD2177.
  Scratch helpers in /tmp/claude-1000/s/776036432729/scratchpad/book1b/ (src.tsv, reg.tsv, addrows.py, tmpl.py,
  facts.md with the figures read); if the scratchpad is lost, the rows are in each career's ledger.
- Portugal routes: catalogo.snq.gov.pt (ex catalogo.anqep.gov.pt) is script-rendered (empty to the fetcher); IEFP
  referenciais page shows 9 of 848 items without a filter; ciccopn.pt certificate error. PT trade courses stay \nodata.
- Indonesia: SK Dirjen Bina Konstruksi 33/KPTS/Dk/2023 (jabatan kerja list) over 10 MB, not read; samarindakota copy of
  26/KPTS/Dk/2022 aborted. Indonesian routes stay \nodata.
- India: BOCW working hours (central rules) not found on an official page.
- France: INSEE PCS 632A definition pages 404; the tiler keeps the first writer's mapping (masons' code counts tilers);
  for the plasterer the drywall side is cited with joiners and fitting-out workers (FAP B4Z42) instead.
- PAUSE found 2026-12-11 after the scaffolder (file sources/PAUSE, 98 % of the week): stopped as the rule says.

## Deeper pass, third writer (2026-12-11 evening)

- New family sources: NCS-PLUMB, NCS-HVE (no NCS refrigeration/air-conditioning profile: 404), NCS-SOLAR; O*NET
  details for 47-2152, 49-9021.01, 47-2231; IRENA-JOBS25 (IRENA/ILO Renewable Energy and Jobs, Annual Review 2025,
  PDF on ilo.org; irena.org press page 403) for solar job counts by country.
- India Suryamitra (MNRE/NISE 600-hour solar course): nise.res.in/suryamitra 404, mnre.gov.in page empty to the
  fetcher, hrd.mnre.gov.in PDF timed out: not used.
- 2026-12-11 (third writer): NCS profiles 404: refrigeration-and-air-conditioning-engineer, crane-operator,
  plant-operator, site-manager, building-control-surveyor, surveying-technician, retrofit-coordinator (the live slugs
  used: heating-and-ventilation-engineer, crane-driver, construction-plant-operator, construction-site-supervisor,
  construction-manager, building-control-officer, building-surveyor, land-surveyor, cad-technician, lift-engineer,
  welder, solar-panel-installer, plumber). GOV.UK EPC statistical release page for Q4 2025 now 404 (EPC band shares not
  read). EUR-Lex (EPBD recast 2024/1275) returns an empty page to the fetcher: not used. Fédération des Ascenseurs site
  refused connection (French lift staff counts only in news articles: not used). HSE press release on building
  inspector registrations 404.
- Energy auditor stays thin (56 rows): no official count of auditors or employers in any country; pay from the
  building surveyor (E) except England's guide figure.

### Study chapters (third writer, 2026-12-11 night)
- Parcoursup fiche pages: the success rates ("taux de passage", "taux de réussite en 2 ou 3 ans") are NATIONAL ("Ces
  statistiques nationales"), identical on every lycée's page of the same BTS; the InserJeunes/InserSup destinations are
  "Pour l'établissement"; the median pay is "Sur toute la France" and differs by route (apprenticeship pages give the
  apprenticeship route's median: BTS TP 1,990 vs 1,750 at school; BTS Électrotechnique 1,950 vs 1,810).
- Refused or failed: India MSDE PDF and PIB (403; a curl retry was denied by the session's permission classifier, not
  retried), NITI Aayog ITI report (403), Lok Sabha library (timeout); BPS Indonesia press release (403); apprenticeship.gov
  data (403) and DOL FY2025 statistics page (404); Polines SNBT PDF (403); CNCT (Brazil technical-course catalogue)
  download failed twice; Skills England ST0152 v1.1/1.2 pages give no duration (v1.0 retired page used: 42 months).
- Not used: press articles (tirto, katadata, CNN Indonesia, FE Week, Bloomberg Law) seen in search results.
- Educaweb (private portal, already a ledger source) used for Andalusian cut-offs of three more courses.
- No fetched page asked the agent to act.

### Final page look (third writer, 2026-12-11 night)
- Every page looked at once at 130 dpi. Fixes: float-page parameters in book.tex (float-only pages start at the top);
  plumber, HVAC and electrician "The job" trimmed so the reasoning chart stays with the Big Five chart; plumber's and
  electrician's "Where it leads" figures moved earlier in the section to fill a 15-40 % gap; site manager's stress
  sentence folded into the GB list item. Roofer, tiler and plasterer share the same WageIndicator band for the US
  (documented in roofer.tex comments): not a defect.
- Final: 176 pp, 0/0/0, gates book1 --log green, check_ledger 7,130 rows OK.

## Second run (2026-12-12): new careers

### Floor layer
- Searched: BLS OOH flooring page (floor layers 47-2042 median, group p10/p90), O*NET 47-2042 details (some work-context
  items print no figures), ROME F1609 (ADEM PDF), NCS carpet-fitter-and-floor-layer, Skills England ST0504 (v1.2 and
  v1.4 pages show no duration; the retired v1.0 page gives 30 months), France compétences RNCP36259 and 38758, SBB
  woningstoffeerder supplement (crebo 25039, 2015), Castilla-La Mancha EOCJ0211 sheet. findapprenticeshiptraining 403;
  kwalificatie-mijn.s-bb.nl leaflet 404. Not found: a floor-laying course in PT, BR (FIC catalogue), IN, ID, SA.
- Pay: INSEE has no age band under 31 for PCS 632H (sample < 30): France uses the 632A age bands (same all-ages band).
  CBS 0733 has no 2025 figures: BRC 073 used. UK SOC 5322 = tiler's code (identical UK cells). WageIndicator's ISCO
  7122 page is "floor layers and tile setters": PT/IN/ID cells copied from the tiler (same survey). BR/SA: tiler cells
  x 1.0138 (US floor layers / tile setters median). Country-wide searches for IN, ID, SA: see "Pay searches" above.

### Glazier
- Read: BLS OOH glaziers, O*NET 47-2121 details, ROME F1607 (ADEM PDF; F1607 also covers blinds, shutters,
  locksmiths: reuse for those careers), NCS glazier, FNV SAVG function table (glaszetter groups 1/3/4/5), SBB
  Glaszetter supplement (crebo 25006), France compétences RNCP37893 (via search result; page not opened).
- Pay: NL A (SAVG group 4, painter's rows); PT/BR/IN/ID/SA = carpenter cells x US glaziers/carpenters median (E); no
  WageIndicator glazier page searched (ISCO 7125 pages would give R for PT/IN/ID: a later pass could add them).
- Not found: a glazing course in ES, PT, BR (FIC list), IN, ID, SA.

### Insulation installer
- Read: BLS OOH insulation workers (building and mechanical), O*NET 47-2131 details, ROME F1613 (insulation joined
  to waterproofing: reuse for the waterproofing technician), NCS cavity insulation installer (NCS has no
  "insulation-installer" page: 404; also a thermal insulation engineer page, not read), Skills England OCC1480B
  (SOC 8159), SBB Isolatiemonteur crebo 95689 (2014 supplement; technical insulation; duration not given).
- Pay: UK SOC 8159 Construction operatives n.e.c. (counts insulation engineers 8159/08); FR 632J; ES 72; NL BRC 073;
  PT/BR/IN/ID/SA = plasterer cells x US building insulators / drywall installers 0.8335 (all 40 cells E).
- Not found: an insulation course in ES, PT, BR, IN, ID, SA; the French CAP title (directory names "CAP/BEP en
  isolation, étanchéité" only).

### Suspended-ceiling and partition installer
- Read: ROME F1604 Montage d'agencements (also kitchens, stands: reuse for kitchen fitter and shopfitter), NCS
  ceiling fixer, SBB Plafond- en wandmonteur crebo 25027 (2015 supplement, 2 years, level 2). US data: the plasterer
  chapter's BLS/O*NET 47-2081 rows (ceiling tile installers counted with drywall installers), cited as plas:.
- UK SOC 5319 is an assumption (ONS coding index not read; it is a dataset download). Logged in the profile header.
- Overlap: in the US the trade is one occupation with drywall installers (plasterer chapter): a merge candidate.

### Kitchen and bathroom fitter
- Read: NCS kitchen-and-bathroom-fitter; Skills England OCC0980 (SOC 2020 5316, sub-unit 5316/01 Kitchen and bedroom
  fitters) and ST0980 page (no duration shown); France compétences RNCP41447 (with certification and employment
  figures); SBB 26017 Keukenmonteur and 26022 Allround keukenmonteur supplements; BOE RD 880/2011 (Técnico en
  Instalación y Amueblamiento); BOCM 1 Aug 2026 Madrid wood-sector agreement (2026 table p. 127; scope includes kitchen
  and bathroom furniture firms; seniority frozen; 1,752 h); BTE 32/2024 AIMMP-SETACCOP furniture CCT (annex I furniture
  table, group IX 860; annex III montador/aplicador, works also at the client's place; 40 h).
- Pay searches without result: NL keukenmonteur in a cao (cao Woonbranche FNV page 404; cao Interieurbouw en
  Meubelindustrie scale page 404, news page has no table; aggregator sites nationaleberoepengids/mijnzzp not used);
  O*NET quick search ``kitchen cabinet installer'' returns only cabinetmakers 51-7011 (production), so the US counts
  installers with carpenters; Brazil: FIEPR/SINDIMADMOV furniture CCT 2025 PDF 403 (fiepr.org.br refuses);
  ESCO page not opened (a third-party crosswalk gives ISCO 7115 for ``kitchen unit installer''; not cited).
- Not found: a kitchen-fitting course in PT, BR, IN, ID, SA. ROME F1604 rows cited from the susp: ledger.
- The AIMMP minimum (860, 2024) is below Portugal's 2026 minimum wage: the cell is printed as 2024.
- Found after the first build: the Dutch cao Interieurbouw en Meubelindustrie (FNV PDF, 1 July 2026) explicitly covers placing kitchens; NL cells switched from CBS 0732 (E) to group D Monteur (A).

### Shopfitter
- Read: NCS shopfitter (42-50 h, SICCS card, level-2 apprenticeships about 2 years); France compétences RNCP41867 Bac pro
  Technicien menuisier agenceur (no statistics); SBB supplements 25924 / 25926 / 25928 (meubelmaker/(scheeps)
  interieurbouwer levels 2/3/4); the Dutch cao Interieurbouw en Meubelindustrie (kbf: rows).
- UK SOC: ONS SOC 2020 volume 1 page has no job-title index (download only); Skills England maps have no shopfitter
  occupation: 5316 assumed (logged in the ledger, shopf:uk-soc).
- Pay cells are identical to the kitchen fitter's (no source separates the trades): reported to the main session.

## Fold of 2026-12-12 and screed and terrazzo layer
- Fold: suspended-ceiling and partition installer folded into the plasterer (subsection 3.1.1, susp: rows cited; ledger
  kept); files moved by name to sources/removed-careers/book1/ (profile, people file as *-people.tex, CSV, batch, jpg).
  Floor sander dropped: paragraph in floor layer from O*NET 47-2043 summary (ONET-SAND; floorl:us-sand-def/-edu).
- Screed: searches: NCS job-profiles/screeder (404); web search for a screeder apprenticeship standard (none: only a NOCN
  unit ``Laying screed floors'' and a CITB short standard, not read); BLS OEWS 47-2053 page is an index only (O*NET
  details used for wage and context); SBB certificate supplements 25003 (EN, read from the saved PDF) and 25004 (NL);
  France compétences RNCP42139 TP Carreleur-chapiste (stats 2023/2024); cao Afbouw full text (FNV PDF, function list
  art. 2/annex) for the trade names in groups 3b/4b/6b. No Spanish/Portuguese screed course looked up beyond that.

## Wallpaper and decorative finisher
- Searches: O*NET 47-2142 summary and details (wages 2025, context); France compétences search for peinture décoration
  (RNCP41753 read; RNCP40390 Peintre en décor techniques anciennes L5 and RNCP40837 Peintre décorateur en bâtiment L4
  seen in results, not read); SBB supplements search (25036 read; gezel schilder 25029/25588 seen); BOE ELI RD 1689/2011
  read; Skills England ST1358 Craft painter and decorator page did not render its content (not used); NCS
  decorative-plasterer page 404; no NCS wallpaper or decorative finisher profile found.

## Sign installer
- Read: CAO voor Signbedrijven 2026-2027 (cao 2165, VSBN/LBV; PDF via BCS help centre, pdftotext): scope art. 1, 40 h,
  overtime as time off, night 25 %, 8 % holiday pay, annex 2 scales (columns = function groups 1-9, rows = steps
  11-46; FG4 steps 14-42, FG3 18-41, FG5 12-43), annex 4/5 profiles (junior monteur buitendienst FG3, monteur FG4,
  senior/hoofd montage buitendienst). SBB supplements 25214/25213/25215 (EN, curl + pdftotext). France compétences
  RNCP39703 (CAP Métiers de l'enseigne et de la signalétique; ROME F1602, NSF 255; no statistics). NCS signmaker;
  Skills England ST0824 and OCC0824 (SOC 5449; sub-units 5449/08 and 8159/10). TDLR journeyman sign page, FAQ, exam
  stats FY2025 (journeyman sign 14/55, master sign 23/54). O*NET quick searches (no own occupation).
- Not found: NCS job-profiles/sign-installer (404); INSEE PCS for enseigniste (637B excludes building sign painters,
  637D list has none: 633A used, as the CAP is filed under building electricity); a Spanish sign course or certificate
  (only regional specialities VICF01, VICI0001); a Brazilian comunicação visual agreement with an installer piso (one
  search); Portugal not searched beyond the minimum wage. DGERT minimum-wage page: TLS certificate error (Garrigues
  note on DL 139/2025 used). US: O*NET 47-4099 (all other, median 49,910) not used: no source places sign installers
  there.

## Solar shading and blinds installer
- Read: cao Metaalbewerkingsbedrijf 2026-2028 (FNV PDF v20112026; art. 77.7 scope incl. zonwering; art. 18 38 h;
  art. 33a monthly table from 1 March 2026; art. 59 holiday 8 %; art. 10 FC-Handboek, not public); CQP 113 Installateur
  de stores et volets (CPNE BTP identity sheet, via WebFetch saved PDF; N III P1 CCN ouvriers du bâtiment; not in
  RNCP); O*NET quick search ``window blind installer'' (49-9099 first) and 49-9099 summary (median 49,230).
- Not found / refused: OOM zonwering report (404); SBB keuzedeel K0086 document (kwalificatie-mijn and certificaat-mijn
  downloads 404 or HTML): K0086 facts taken from Savantis's exam plan instead (read); the snippet's claim that an
  electrical certificate is an asset was NOT used (unverified); NCS has no
  blind-fitter or window-fitter page (404); Spanish/Portuguese/Brazilian courses not searched (no time; candidates:
  Spanish metal agreements for ``toldos'', the French TP Menuisier installateur RNCP for sun-protection elements);
  WageIndicator pages for the trade not searched.
- Reused: glaz: ROME F1607 rows, glaz:uk-ncs-* (window and glazing trades), scaf:fr-idf-grid, sign:pt-rmmg.

## Stonemason
- Read: cao Afbouw 2026-2027 full text (FNV v02062026: natuursteen 37 h; function list groups 3a-6a; profile
  Steenhouwer 5.5.1 incl. burdens and MBO 3) and wage tables (FNV loontabellen v17022026, art. 10 natuursteen from
  1 Feb 2026); O*NET 47-2022 details (two reads, offset 100000 for wages); NCS stonemason; France compétences
  RNCP38310 CAP Tailleur de pierre (ROME F1612; no statistics).
- Not searched (context): Spanish stone-sector agreements (convenio de la piedra y el mármol), Portuguese CCT of the
  stone industry (ASSIMAGRA), Brazilian marmorista CCTs, SBB natuursteen qualifications (none in the cao text; the
  routes table says \nodata for NL years), Skills England ST stonemason standard page, BP Tailleur de pierre and the
  Compagnons du Devoir. A later pass could add them.

## Formwork carpenter
- Read: NCS formworker; Skills England ST0461; France compétences RNCP40335 (CAP Constructeur d'ouvrages en béton
  armé, successor of RNCP835/34742/39510). SOC 8159/99 for formworkers comes from the search result of the
  occupational map OCC0461 (page not opened). No O*NET formwork occupation: counted in carpenters 47-2031.
- Pay: NL carpenter cells reused because the cao Bouw & Infra names formwork in Timmerman II (B) and I (D) itself,
  so these are the trade's own agreement lines; the CBS 0732 10-year cell is the carpenters' median (no formwork
  code). Not searched: ES/PT agreements' encofrador job classes, Brazilian carpinteiro de formas CCT rows (a later
  pass could replace the carpenter-ratio cells for BR).

## Steel fixer
- Read: NCS steel fixer; Skills England occupational map OCC0271 (SOC 5319/06); O*NET 47-2171 (two reads). BLS OOH
  structural and reinforcing iron workers page: HTTP 403 by WebFetch and by curl, so no US p10 (estimated).
- NL: cao Bouw & Infra text in scratch (dl/bouw/cao.txt): IJzervlechter II group B (line ~4909), I group D (~5225),
  hulp(ijzer)vlechter in the group A list.
- pay2.py note: passing nl {brc} together with rows.nl makes pay2 overwrite <p>:nl-est with its CBS-quartile text;
  the hand-written nl-est row was restored afterwards (same for concrete finisher).

## Concrete finisher
- Read: O*NET 47-2051 (two reads); CITB Go Construct concrete finisher (no NCS profile: /job-profiles/concrete-finisher
  is a 404); NCS construction labourer (lays concrete; 40-44 h). NL Betonwerker II (B) / I (C) from the cao text.
- Not found: any course of the trade's own (FR, ES, UK). UK SOC 8159 is an assumption (ledger conc:uk-soc).

## Steel erector
- Read: NCS steel erector; O*NET 47-2221 (two reads; its outdoor answer ``Never'' 27 % as most frequent looked odd and
  was not printed). NL: cao Metaal en Techniek text already in scratch (dl_shade/mb.txt), art. 77.1a scope and the
  art. 33a table (groups A/2-J/11). Steel erector's FC group not public: D-F assumed (ledger sterc:nl-groups).
- pay2.py prints ``( thousand jobs)'' when ASHE T14 has no job count (5311, 5312): fixed by hand in the ledger rows
  (stonemason, steel erector). The generator itself is not changed.
- Not searched: Skills England ST standard for erector rigger (engineering construction), French titre professionnel
  monteur de charpente métallique, Spanish montador de estructuras metálicas certificate. A later pass could add them.


## Cladding installer
- pay2.py fixed (main session's request): with rows.nl the CBS row is still written but <p>:nl-est is never
  generated or overwritten; an empty ASHE T14 job count prints ``(job count not published)''.
- Read: Skills England OCC0270A (SOC 5314/02 sheeters and cladders) and ST0270 v1.1 (18-24 months; options incl.
  Roof Sheeter and Cladder); SQA SVQ Cladding Occupations SCQF 5 (GW2L 22); France compétences RNCP40387 and RNCP36220
  Étancheur-bardeur (SOPREMA; ROME F1613; stats 2019-2023: reuse for the waterproofing technician); SBB supplement
  25543 Monteur metalen daken en gevels (curl + pdftotext); cao Bouw & Infra function list (Stelleur-aluminiumgevels A,
  Gevelbekleder lasser B); legislation.gov.uk SI 2010/2214 reg. 7; GOV.UK ban guidance page.
- Not found / refused: NCS job-profiles/cladder (404; no NCS cladding profile); gov.uk building-regulations-combustible-
  materials-ban (404); CITB cladding occupations page (no content); O*NET has no cladding occupation (quick searches
  logged); metiers-btp.fr CQP list (no CQP bardeur found in the part read). Job-board pages in search results not used.
- Not searched: Spanish/Portuguese/Brazilian facade courses, WageIndicator pages for the trade.

## Waterproofing technician
- Read: Skills England OCC0270C (waterproof membranes installer; SOC 5314/01, 5113/03, 5314/02) and OCC0270B (option
  texts); France compétences RNCP37892 CAP Étancheur du BTP (no statistics); Castilla-La Mancha sheet EOCJ0111 (saved
  PDF via WebFetch, pdftotext); O*NET quick search ``waterproofer'' and 47-4099 summary; Madeira CCTV 2026 (JORAM III
  Série n.º 2, from the scratch copy ptcon.txt: Impermeabilizador 996.35, praticante 980); Guia FIC (scratch copy).
- Refused / not found: NCS job-profiles/damp-proofer (404; no waterproofing profile); Onisep CAP page (403); INCUAL
  EOC582_2 qualification PDF (socket hang up; its ``jefe de equipo de instaladores de membranas'' outlet, seen only in
  a search snippet, was NOT used). No Dutch waterproofing function other than roofing and the kitter.
- Not searched: Property Care Association (UK structural waterproofing), BP Étanchéité, Spanish waterproofing
  agreements, WageIndicator pages.

## Rope access technician
- Read: Skills England OCC1342 Steeplejack (SOC 5319/04 industrial climbers) and ST1342 page (only status and start
  date shown); IRATA technician step-by-step guide (L1 30 h / 4 days + assessment, age 18, 1,000 h per level, 3 years);
  irata.org/page/technicians (nothing usable); France compétences RS6610, RS6611, RNCP34370 (CQP Cordiste, stats
  2017-2018); O*NET quick search ``rope access'' (no occupation).
- Not found / refused: NCS job-profiles/rope-access-technician (404); a Spanish certificado for trabajos verticales
  (search only); Dutch course or agreement line for touwtoegang (not searched beyond that); SPRAT (US) not read.
- Not used: the CQPs to organise (RS6550) and supervise (RS6551) rope work, seen only in a search summary; the
  two-rope rule (not on a page read). A later pass could read IRATA's ICOP or BS 7985 summary, and HSE pages.

## Demolition operative
- Read: NCS demolition-operative; Skills England OCC0615 (8159/06, 5330/02) and ST0615 v1.3; France compétences
  RNCP36357 CQP Préparateur en déconstruction; cao Bouw & Infra text (sloopwerken in scope, VERAS signatory, Sloper
  II/I, Springmeester II/I); O*NET quick search ``demolition''.
- Seen in search summaries, not used: CQP préparateur en démolition (Certif'Info 58249, archived); Onisep démolisseur
  page; TP opérateur de chantier de traitement de l'amiante RNCP32249 and CQP opérateur en désamiantage RNCP32087
  (to read for the asbestos removal worker).
- INSEE 681A: the 19-22 band (10-12k) counts apprentices and short contracts, so France starts at 23 (hand rows).

## Asbestos removal worker
- Read: Skills England OCC0819 and ST0819 (retired); France compétences RNCP38099 (and RNCP32249, the old one);
  business.gov.nl asbestos removers; BOE Real Decreto 847/2026 (PDF via pdftotext: arts. 4, 11-14, 17-18, annex III);
  BLS OOH hazardous materials removal workers; O*NET 47-4041; cao Bouw & Infra (scope, medical checks).
- Refused / missing: NCS job-profiles/asbestos-removal-worker (404); BOE act.php ids guessed wrong twice (use the ELI
  link). HSE appointed-doctor guidance (MS31: medicals every two years for licensed work) seen only in a search
  summary, not used. Portugal (Decreto-Lei 266/2007), Brazil (NR-15 annex 12) not read.
- Note: RD 396/2006 is repealed by RD 847/2026 (23 Oct 2026); other books citing RD 396/2006 may need the new one.

## Heritage conservation craftsperson
- Scope: the building craftsperson on old and protected buildings (masonry, lime, carpentry, roofing); conservator-restorers
  of objects are not covered; England's level-5 heritage construction specialist (OCC1105) is a move.
- Read: Skills England OCC1105; CITB SAP page (heritage SAPs and centres); HES learn-a-skill page; SBB supplements
  1100600/1100601 (crebo 25505/25506, curl + pdftotext); France compétences RNCP39178, RNCP41014, RNCP38745; Spanish
  ministry draft memo on the dry-stone certificate (2025); NPS TTAP and HPTC join-our-team.
- Refused / missing: historicengland.org.uk (403 on every page: training and qualifications, skills needs analysis
  2024); CITB heritage NVQ structure PDF (404); NPS hpt TTAP page (404; the orgs/1098 page works). No heritage pay
  anywhere (no WageIndicator page, no NCS profile); no cao Bouw & Infra function line for restoration.
- Not found: PT (ANQEP catalogue not reached), BR (Guia FIC has only Pintor Restaurador, an art course), IN, ID, SA.

## Thatcher
- Read: Skills England OCC0821 (individual employers named on the page are NOT printed); ST0821 page (content loaded by
  script: only the version log); GOV.UK priority-occupations list (25 June 2026); cao Hellende Daken: FNV PDF (Dec 2022
  text) and the November 2025 consolidated text (copy on zendesk.bcs.nl, payroll firm; tables 2026 and 2027 rises);
  Vakfederatie Rietdekkers Vakdiploma form 2025 (riet.com).
- Not found / refused: NCS thatcher profile (404); findapprenticeshiptraining (403), so no UK duration or funding
  (search snippets said 24 months and GBP 21,000: NOT used); France compétences has no chaumier certification (a CQP
  couvreur chaumier only on a third-party listing, not used); no route in ES, PT, BR, IN, ID, SA, US. WageIndicator
  not searched for the trade.
- Reusable: the cao Hellende Daken (tile, slate and thatch roofers; 40 h; groups 1A-5; 2026 table) could give the
  roofer chapter an A line for pitched roofs.

## Construction labourer
- Read: NCS construction-labourer (pay 23k-35k, 40-44 h, routes, CSCS, progression); BLS OOH laborers and helpers
  (jobs 2025, helpers by trade, projections 2025-35, median split); cao Bouw & Infra annex 1.1 group A Bouwvakhelper
  (scratch dl/bouw/cao.txt lines ~4604-4645: the list of former functions merged into it); Madrid agreement BOCM
  2025-12-31 (scratch book1r/dl_lab/bocm.txt: levels X-XII lines ~2773-2881, annex VIII total annual 2026 line ~2862);
  Açailândia CCT (dl_lab/brcct.txt: Ajudante 1,562 / 7.10 an hour, definition, minimum wage + 3 % rule); Madeira
  CCTV 2026 (trabalhador indiferenciado 980).
- Reusable for the Groundworks part: Madrid levels and amounts; cao group A list (grondwerker, wegenbouwhelper,
  spoorwerker, hulpriool- en drainagewerker, buisleidingenlegger III in group A, kabelwerker); BR ajudante floor.
- Not searched: WageIndicator for building construction labourers (ISCO 9313) in IN/ID/SA.

## Stint 6 (2026-12-12): thatcher fix, groundworker, pipelayer
- Thatcher: the at-a-glance highest pay now names the US cells (roofer x 1, E: 35,040--65,640 at entry, 38,880--79,680
  at 10 years), which top the Dutch agreement minimum. Glance extremes computed by
  /tmp/claude-1000/s/776036432729/scratchpad/book1r/glance.py <slug> (lowest = smallest low bound, highest = largest
  high bound, USD at the 2025 rate).
- Groundworker. Read: Skills England OCC0513, ST0513, occupational map (SOC 9121, median 38,642, progression links);
  CITB Go Construct (24k new / up to 60k); My World of Work (Scotland); cao Bouw & Infra annex (A grondwerker merged
  into bouwvakhelper; B 27 Grondwerker wegenbouw, 2 y road-building experience; C 84 Vakman GWW); Staatscourant
  2021/44727 (file GWW crebo 23303 from 1 Aug 2022: Vakman gww 25756 L2, Allround 25750 L3, Opperman bestratingen
  25754 L2, Straatmaker 25755 L3, Asfaltafwerker 25752 L2, Balkman 25753 L3, Waterbouwer 25757/25751: REUSE for road
  and paving); SBB supplements crebo 25097/25091 (2 y / 3 y); RNCP38080 TP Maçon en voirie et réseaux divers (602
  certified 2021; jobs include paveur, poseur de bordures, ouvrier routier: REUSE for road and paving); EOCB0209 (CLM
  sheet, 340 h incl. 120 h printed concrete and block paving, kerbs 50 h: REUSE for paving); OSHA trenching page and
  29 CFR 1926.652 via Cornell. NCS has no groundworker profile (404). Not found: BR, IN, ID, SA routes.
- Madeira CCTV 2026 (scratch ptcon.txt), trades for later chapters: Calceteiro 1,023 (paving), Espalhador de
  Betuminosos 996.35 (road), Entivador 1,046.08 (used for groundworker), Mineiro 1,046.08 (tunnel), Sondador 1,046.08
  (drillers), Marteleiro 1,046.08; each with Praticante 980. Quarry section: Cabouqueiro 1,308, Carregador de fogo
  1,293 (shotfirer).
- Pipelayer. Read: O*NET 47-2151 summary (BLS OEWS pages redirect to the OEWS home; not used); NCS water network
  operative; Skills England OCC0898A map and ST0898 page; cao Bouw & Infra Buisleidingenlegger III/II/I; SBB 25272
  supplement; RNCP40484 (no stats), RNCP39512 (no stats), RNCP38078 (stats 2021); RD 1381/2008 BOE PDF (ENAT0108).
  Not found: PT (Madeira names no pipelayer), BR, IN, ID, SA routes.
- Road construction worker. Read: NCS road-worker (23k-36k, 45-47 h, SWQR, ganger); Skills England OCC0693 map
  (SOC 8152/00, median 37,696, gangs of 8-14) and ST0693 v1.1 (15 months, GBP 14,000); O*NET 47-2071 (median 53,340,
  42,300 jobs); cao Bouw & Infra Asfaltafwerker (B, 3 y), Balkman (D), Wegmarkeerder III/II/I; RNCP40485 CAP
  Constructeur de routes et d'aménagements urbains (from Sept 2025; no stats); Madeira Espalhador de Betuminosos.
  Searched without result: a Spanish certificate for bituminous paving (only EOC641_3 supervision-level module).
- Paving and kerb layer. Read: O*NET 47-4091 Segmental Pavers (wages are those of 47-4099, said in the measure box);
  cao Bouw & Infra Opperman bestratingen (B), Straatmaker II (B) / I (D), art. 5.5 tool allowance 0.96 net a day;
  EOCB0211 CLM sheet (490 h, L2, RD 615/2013); Madeira Calceteiro 1,023. No UK occupation or NCS profile of its own
  (SOC 9121 assumed). Lisbon's municipal school for calceteiros appears only in press articles (not used: not an
  official page).
- Fencing installer. Read: O*NET 47-4031 Fence Erectors (own median 47,980, 30,600 jobs); Skills England OCC0366 (SOC
  5319/03, median 33,613) and ST0366 v1.2 (+ 2018 assessment plan, 18 months); NCS fence installer (23k-35k, 40-44 h,
  FISS/CSCS). No fencing function in cao Bouw & Infra or the Madeira agreement; no NL/ES/PT course; FR only the
  inactive RNCP390 (installateur de portails et clôtures). ASHE T14 'all' and 'full-time' rows differ: pay2 writes the
  full-time median, so ratios must use full-time (5319 FT 35,178 / 9121 FT 38,030 = 0.9250).
- Tunnel worker. Read: Skills England OCC0375 Tunnelling operative (SOC 8139, median 27,172; progression groundworker,
  piling attendant) and ST0375 v1.0 (12-18 months, GBP 12,000, NVQ L2 Tunnelling Operations, starts paused); Go
  Construct (27k-36.5k); CLM sheet IEXM0310 (TBM, L3, 590 h, mining-safety requirements). No NCS profile (404), no US
  occupation (O*NET search), no FR certification found, no tunnel function in the Dutch cao. Spain also has IEXM0210
  (small-section directed excavation, 470 h per a search snippet only, not used).
- Railway track worker. Read: O*NET 47-4061 (median 70,070, 17,400 jobs); Skills England OCC0317E (SOC 8153, median
  39,406) and ST0317 (v2.0 from 27 July 2026); NCS rail track maintenance worker (28k-43k, 42-47 h, medical, drug and
  alcohol checks); FR CQP Poseur de voies ferrées RNCP36722 (L3, 28 certified 2018); NL cao Bouw & Infra Spoorwerker
  (A), Spoorlegger-wisselbouwer II (B) / I (C), but rail infrastructure firms fall under the separate cao
  Railinfrastructuur (excluded in art. 10.3; NOT read: a better NL source for a later pass); ES only FUNDAE SEAD0123
  (C.20 track safety course, 20 h). ASHE has no FT median for 8153: pay2.py now takes "median"/"median_id"/"median_src"
  in the uk spec (the map's median used with the group-81 age profile).
- Water well driller / site investigation driller / piling. Dutch cao Bouw & Infra function lists are rich here:
  Boorassistent (B), Boormeester II (C), I (D), Hoofdboormeester diepboringen (E); Sondeerassistent II (A), I (B),
  Sondeermeester II (C), I (D); Leerling machinist hei-installatie (A), Heier II (A), Heier I (B), Machinist kleine
  hei-installatie (C), Machinist mobiele hei-installatie (D), Machinist met diploma (E, SOMA/SBW/Bouwradius); art.
  on young workers (no piling rigs under 18 without an instructor) and GPO medical every two years for piling-rig
  operators. Madeira: Sondador (D) 1,046.08. ES: IEXM0209 Sondeos (L2, 690 h, linked to Técnico en Excavaciones y
  Sondeos). FR: CQP 147-2023 Assistant-foreur en géothermie de surface et forage d'eau (CPNE BTP, not on RNCP);
  Sondeur en géotechnique RNCP41767 (L4, GIP FCIP Toulouse). UK: ST0268 Piling attendant (L2, 18-24 months, GBP
  15,000); OCC0268's SOC codes (8215 driving instructors etc.) are evidently wrong, SOC 8229 used for pay; Go
  Construct land drilling operative (24k-41k); no UK profile for water well drillers (SOC 8132 assumed). US: O*NET
  47-5023 Earth Drillers (shared by the two driller chapters), 47-2072 Pile Driver Operators (median 73,300, 2,300 jobs).

## Stint 7 (2026-12-12): gas engineer
- Read: Skills England OCC0155 (SOC 5315/00, median 38,101; progression to gas network craftsperson roles and OCC0041)
  and ST0155 v1.1 (18 months, GBP 22,000, 4 appliances on Gas Safe, EngTech) / v1.3 (from 08/12/2025); NCS gas service
  technician (25k-45k, 40-45 h); Regulated Professions Register (Registered Gas Engineer, GSIUR 1998); 248 CMR 11.02 via
  Cornell LII; O*NET 47-2152 summary (no gas fitter title); RNCP39874 (CQP UIMM gas heating maintenance, 71 certified
  2023) and RNCP40437 (bac pro gas networks); service-public F20760 (yearly boiler service 4-400 kW); RVO CO page;
  Evaluatie CO-stelsel 2024 (Eerste Kamer PDF; scratch dl_co/co.txt); NL handbook family 36 (36-09 Service Technicus,
  group 9); Junta de Andalucía ITC-ICG 09 title list; CLM sheet ENAS0110; Madrid metal agreement 2024-26 (BOCM
  18 Jan 2025) and 2026 table (BOCM 11 Mar 2026); IV CEM (BOE 12 Jan 2022, scope: plumbing, heating, air conditioning,
  industrial refrigeration, security systems anti-theft and fire); Lei 15/2015 (PT, copy hosted by REN Portgás).
- Refused / failed: gassaferegister.co.uk (bot check, so no register count); mass.gov (403); service-public.fr F19698
  (404 after redirect); comunidad.madrid gas note (404); nqr.gov.in LPG Mechanic file (timeout); diariodarepublica.pt
  consolidated page (empty to the fetcher). India/Indonesia/Saudi gas routes not found.
- Madrid metal agreement quinquenio: the table gives 31.91 for group 5 but not its unit (monthly or per payment);
  quinquenios not added to cells.
- Overlap (one line for the report): refrigeration technician vs heating and air-conditioning installer (the hvac
  chapter already uses SOC 5225, O*NET 49-9021, NL family 54, ROME I1306).

## Stint 7 (2026-12-12): refrigeration technician, and notes for the ventilation ductwork installer

- Refrigeration technician: scope set to commercial, industrial and transport refrigeration (cold rooms, supermarket
  packs, ammonia/CO2 plants, refrigerated vehicles), the hvac-installer chapter keeping building comfort. Pay: NL cao TI
  family 54 group D then E (placing assumed, refrig:nl-place); ES Madrid metal agreement rows cited from gaseng:; FR E
  632F (no refrigeration unit in the PCS pages read; 216c lists frigoriste among artisans only); UK E SOC 5225 (ASHE FT
  median 41,188); PT/BR/IN/ID/SA/US = the hvac installer's cells (refrig:all-ratio).
- Read: Skills England OCC0322 map and standard, NCS refrigeration and air-conditioning installer, EPA Section 608,
  O*NET 49-9021 (49-9021.02 retired), France compétences RNCP35846/42119, Spanish ministry frigorista note, IMAR0108
  sheet (Castilla-La Mancha), SBB certificate supplement crebo 25561 (empty with curl; WebFetch saved the PDF, read with
  pdftotext). The ventilation ductwork installer search found: NCS has no ductwork profile (404), the closest is
  heating-and-ventilation-engineer (already NCS-HVE in hvac-installer.md); Skills England ST0060 ductwork installer
  (level 2) and ST0064 ductwork craftsperson (level 3, 48 months, funding GBP 27,000) both retired, latest start
  26/07/2023, no replacement stated; the occupational map page OCC0060 returned no data. US: O*NET 47-2211 sheet metal
  workers (median 61,800 in 2025, 29.71 an hour; 131,100 jobs; job zone 1-2; new hires 49 % high school, 44 %
  post-secondary certificate; contaminants every day 73 %, hazardous equipment 50 %); BLS OOH sheet metal workers
  (p10 38,630, p90 105,650; specialty trade contractors 56 %, manufacturing 23 %, self-employed 8 %; apprenticeships of
  4 or 5 years, age 18 and a high school diploma; hazards cuts, burns, falls; last modified October 29, 2026). Dutch
  handbook: no ductwork family found (only Luchtbehandelingsspecialist, p. 247). Sources look thin: a 6-page profile
  with \nodata is likely.

## Stint 8 (2026-12-12): ventilation ductwork installer
- Read: Skills England ST0060 (L2, 24 months, GBP 15,000) and ST0064 (L3, 48 months, GBP 27,000), both retired
  26/07/2023, no replacement named, no SOC on the pages; O*NET 47-2211 summary (duct installers included); BLS OOH sheet
  metal workers (Oct 29, 2026); France compétences RNCP41303 Monteur en ventilation (MFR Champ Molliaz, L3, 2025-2028,
  no statistics) and RNCP39358 CQP ventilation installers (UMGCCP, adults only); IMAR0208 sheet (Castilla-La Mancha,
  500 h); DGT ITI Sheet Metal Worker curriculum (Jan 2025 file: one year, 1,200 h + 150 h OJT, entry class 8,
  outcome ``make ducts, cabins and panels''); cao TI art. 77.1a(q) scope (scratch caoti.txt line ~4934).
- Refused: ukstandards.org.uk NOS BSEHV05 (403). Not found: NL MBO ductwork qualification, PT/BR/ID/SA routes.
- Pipefitter leads (stint 8): Dutch handbook family 37A Constructie-/Plaat-/Pijpwerk (op locatie), groups 4-7,
  example function Pijpfitter (p. 259; family 22A p. 180 is the workshop side); UK ASHE T14 has SOC 5214 Pipe fitters
  (median 43,136, jobs blank); INSEE PCS 623B Tuyauteurs industriels qualifiés (own unit); NCS pipe-fitter profile
  read (25k/45k, 42-48 h, CCNSG passport, L3 Engineering Construction Pipe Fitter).
- Ruling 11 applied in stint 8: per-country paragraphs of the three new profiles moved from "Routes in" to "How
  selective it is, and where to study" (older profiles such as refrigeration technician still carry some in Routes in;
  not changed).
- Pipefitter read: Skills England ST0162 v1.4; NCS pipe-fitter; BLS OOH plumbers page (pipefitter text, licence,
  industry medians); France compétences RNCP40471 (stats 2021: 245, 89/81/46 %) and RNCP34612; Lanbide FMEC0108
  sheet (530 h); SBB supplement crebo 25350 (s-bb.nl/doc/pdf/992443). Pijpenbewerker crebo 25292 only on commercial
  sites (not used).
- Sprinkler fitter read: BOE RD 513/2017 (scratch dl_spr/ripci.txt; annex III lines ~2905-2960); MHCLG ADB circular
  2020; O*NET quick search. Not found: England standard, NCS profile (404), French RNCP/RS, NL function.
- Wind turbine technician research (stint 8, not yet written): BLS OOH (Aug 27, 2026): 11,800 jobs 2025; wind electric
  power generation 42 %, self-employed 15 %, line construction 15 %, machinery repair 12 %; towers over 200 ft, nacelle
  confined space, harness, rappel; on call evenings/weekends; offshore away days or weeks; postsecondary nondegree award
  typical; long-term OJT; p10 49,230, median 64,120 (30.83/h), p90 92,460; medians by industry 70,670 / 65,000 /
  63,080 (outlook not printed, ruling 11). UK: Skills England map OCC0154G (SOC 3113, sub-unit 3113/02 Wind turbine
  technicians; map median 42,588; progression OCC0841 L4, OCC0023 L6); ST0154 v1.4 (L3, 36 months, GBP 26,000,
  options incl. Wind Turbine Technician; entry 3 GCSEs C incl. maths, English, science; current v1.6); ASHE T14 3113
  full-time median 44,890 (80k jobs), group 31. FR: TP Technicien supérieur de maintenance d'éoliennes RNCP41534
  (level 5, arrêté 30 Sept 2025, 15/11/2025-14/11/2028; apprenticeship/continuing/pro contract/VAE, not school;
  habilitations HT/BT electrical, height, manual handling, fire, first aid, sea survival offshore; 2023: 23 certified,
  87 % in work at 6 months); old RNCP35178 (L5, 2020-2025, work in pairs, ROME I1304/I1302); BTS MS option C éolien
  RNCP35338 (not read). ES: ENAE0408 Gestión del montaje y mantenimiento de parques eólicos (L3; 620 or 570 h, sheet
  at empleoyformacion.castillalamancha.es '04Gestión...' not read). Still to do: NL, PT, BR, IN (SCGJ), ID, SA, GWO.
- Wind turbine technician written (stint 8, end): ledger wind (27 own rows + 29 pay rows). Read 2026-12-12: BLS OOH wind
  page (duties, 200 ft, harness, 50 lb, on call, offshore, pay), Skills England ST0154 v1.4 (RETIRED) and v1.6 (current,
  title "Maintenance and operations engineering technician", 36 months, GBP 26,000, seven options incl. Wind Turbine
  Technician), ST1455 v1.0 (in development, no funding band), Lanbide ENAE0408 sheet (620 h incl. 160 h placement,
  jobs), DGT Wind Plant Technician CTS (Hindi edition: 2 years, 2400 h + 300 h OJT, class 10 with science and maths,
  min age 14, unit 20, NSQF 4, March 2023). Refusals: SBB keuzedeel download 26005 (HTTP 500, not used); Portuguese
  municipal course plan of 2009 (too old, not used). Pay: NL A cao TI D/E (family 38, solar:nl-fc-38), FR E PCS 477B
  (assumed), ES E EES 75 (assumed), UK E SOC 3113, US E own p10/median, PT/BR/IN/ID/SA electrician x 1.0147.
## Stint 9 (2026-12-12): electric vehicle charger installer
- Read: Skills England AU0006 (EV charging unit, L3, 35 h, GBP 950, for employed qualified electricians 19+); GOV.UK OZEV
  authorised installer page (CPS/ECA membership; reps GBP 2m insurance); France compétences RS6612/6613/6614 (FIEEC,
  2024-2027, continuing training only, B2V, P1 prerequisite for 2 and 3; no statistics); CAPEB Côte-d'Or (>3.7 kW rule,
  three levels); impots.gouv tax credit (75 %, EUR 500, 2021-2025); BOE RD 1053/2014 consolidated (scratch
  dl_ev/rd1053.txt: ITC-BT-04 table, 1 station per 40 places, ITC-BT-52 schemes); 23 CFR 680.106(j) via Cornell LII;
  PSSCIVE curriculum SGJ/Q4001 (400 h, grades IX-X; scratch dl_ev/jt.txt). NCS smart-meter-installer read for the next
  career (24k-38k, 42-44 h incl. weekend rota, L2 Dual Fuel Smart Meter Installer apprenticeship >= 14 months, driving
  licence, background checks; progression team leader, trainer, gas/electrical engineering, EV/solar).
- Refused / not found: Légifrance (403: decree 2017-26, order of 27 Oct 2021); ecologie.gouv.fr leaflet (404); NYSERDA
  (403); eCFR (bot check); nqr.gov.in (timeout); certifpro old RS sheet (2019, binary); no SENAI course page; Portugal
  DL 93/2025 only via law firms (not used); no NL/ID/SA charger course looked up beyond one search each.
## Stint 9: smart meter installer, fire and security systems installer
- Smart meter: read NCS smart-meter-installer; Skills England OCC0158 map (SOC 5241/04, 5315/00, median 38,616,
  progression OCC0152); ST0158 v1.2/v1.4 pages (content not rendered; only dates and the employers who wrote it);
  DESNZ smart meter statistics Sept 2026 bulletin; Cour des comptes Linky report 2024 (copy on Connaissance des
  Énergies; scratch dl_smtr/cc.txt lines ~428-445); O*NET 49-9012 (meter installers inside control and valve
  installers); PSSCIVE Consumer Energy Meter Technician (PSS/Q0107, 2018). Refused/failed: findapprenticeshiptraining
  (403), nqr.gov.in (no answer), PIB (403), powermin RS reply (HTML). India's Jr. Technician (Smart Energy Meter)
  qualification exists (search result) but its file was not read.
- Fire and security: read NCS security-systems-installer (24k-45k, 40-43 h rota, vetting, driving licence); Skills
  England OCC0189 map (SOC 5245, median 36,180) and occupational standard v1.2 (12 duties); O*NET 49-2098 (median
  60,070, 86,300 jobs); France compétences RNCP37489 Bac pro CIEL (replaces RNCP25354 SN option A SSIHT); cao TI art.
  77.1a(b) (scratch caoti.txt line ~4846). BLS OEWS 49-2098 page not reached (p10 estimated). ASHE T14 has SOC 5245
  (FT median 38,171, 8k jobs). Not searched: Spanish Ley 5/2014 private security rules for installers, APSAD (FR),
  NL/PT/BR/IN/ID/SA routes.
- Network cabling installer (stint 9): read Skills England OCC0485 map (SOC 5242/00, 8159/04, median 36,689, progression
  network engineer L4) and standard (12 duties, inside/outside plant), ST0485 v1.2 page (in revision; no duration or
  funding shown); O*NET quick search and 49-2022 summary (median 63,890, 143,100 jobs); France compétences RNCP37443
  (fibre installer, 2021 stats); Spanish ministry list of qualifications for the telecom installers' register (May
  2026; scratch dl_net/lt.txt). ASHE T14 has SOC 5242 (FT median 40,218, 24k jobs). No NCS profile of the trade.
  Overlap (for the report): the French fibre title and O*NET's first hit (49-9052) sit with the telecom line technician.

## Stint 10 (2026-12-12): telecom line technician, overhead line worker, cable jointer, building maintenance technician
- EV charger installer routes page re-rendered (pp. 369-370 of the 480-page build): clean, no fix needed.
- Read: O*NET 49-9052 and 49-9051 summaries; BLS OOH line installers (Nov 30 2026: telecom line work moved to the
  telecommunications technicians page) and general maintenance and repair workers (Oct 29 2026); BLS CFOI 2024 chart of
  selected occupations; Skills England maps OCC0832 (telecoms field operative, mapped to SOC 7213: not used for pay),
  OCC1330A, OCC1332, OCC0171; ST0832 v1.1 page (15 months, GBP 7,000); NCS telecoms-engineer and
  electricity-distribution-worker; DGT Fiber to Home Technician (Hindi edition, digits garbled in the text layer: entry
  and age not used; scratch dl_tel/ftth.txt) and ATS Lineman (dl_ohl/lm.txt); Arcep copper closure page (26 Jan 2026);
  France compétences RNCP42768, RNCP35828, RNCP35510; AFPA EV3 sheet; BOE RD 223/2008 ITC-LAT 03 (dl_ohl/lat.txt);
  SBB supplement crebo 27007 (dl_ohl/sbb1.txt); Madrid EOCB01 sheet (search result only).
- cao Bouw & Infra (scratch ../dl/bouw/cao.txt): scope counts laying and upkeep of underground and overhead cables and
  electrotechnical joints of cable networks; functions Kabelwerker (A), Kabellasser II (B), Kabellasser I (C, high and
  low voltage, telephone), Elektromonteur II (C) / I (D, VEV diploma). Rows tline:nl-scope, tline:nl-func.
- Refused / failed: Skills England apprenticeship and occupation pages (HTTP 500 for ST1330, ST0156, OCC1330, OCC0171,
  and the instituteforapprenticeships mirror), NCS overhead-linesworker / cable-jointer / maintenance-technician (404),
  BLS OEWS 49-9052 (index only), BLS high-fatal-rates chart (404), TodoFP (connection reset).
- Overlaps for the report: building maintenance technician vs caretaker/facilities roles (Book 10?) and the trades it
  spans; cable jointer and overhead line worker share pay sources (SOC 5249, US 49-9051).

## Stint 11 (2026-12-12): locksmith
- Read: O*NET 49-9094 summary (median 51,320, 18,700 jobs, education, context); NCS locksmith (23k-30k, 42-44 h,
  trainee/private courses, MLA, driving licence, background checks); France compétences RNCP42210 (FMSD, L4, continuing
  training only, 2022-24 stats); California BSIS locksmith fact sheet (Rev. July 2020; scratch dl_lock/ca.txt).
- Refused / not found: BLS OEWS 49-9094 (index only); BSIS how-to page (404); ONS SOC 2020 vol. 1 page (no locksmith;
  coding index is a download); no Skills England occupation; Dutch slotenmaker MBO course (one search, none official).
- Not searched: ES/PT/BR/IN/ID/SA courses or pay; WageIndicator ISCO 7222; other US states (NJ, TX rules seen only in
  search snippets, not cited).
## Stint 11: chimney sweep
- Read: France compétences RNCP41734 (Ramoneur fumiste, COSTIC) and RNCP42343 (CTM Fumiste, CMA France); service-public
  F32437 (EN, verified 13 May 2026: sweep 1-2/yr, certificate, fine 450) and entreprendre F39046 (EN, verified 20 Feb
  2026: reserved activity, CAP/BP or 3 y, insurance, fine 7,500); O*NET 37-2011 (chimney task, apprenticeship title),
  37-2019 (all other building cleaning, median 44,040, not used: BLS direct-match file says chimney sweep is there per a
  search snippet, but the PDF came back as HTML); O*NET licence page 50-chimsweep (Vermont).
- Refused: NCS chimney-sweep (404 twice), CITB chimney-occupations (empty) and its PDFs (404), ukstandards NOS (403),
  apprenticeship.gov bulletin 2014_09 (403: NCSG standards 4,000 h OJT + 288 h, from a snippet only), service-public F1983 (404).
- Pay choice: proxy plumber x 1 for PT/BR/IN/ID/SA (FR files the trade with plumbers); UK 9229 and US janitors are lower:
  the measure box and "What the figures say" say so.
## Stint 11: concrete pump operator
- Read: O*NET quick search (no own occupation), 53-7072 summary (boom pump operator title; median 61,770; context),
  OSHA 1926.702, NOCN CPCS categories March 2026 PDF (scratch dl_cpump/cat.txt: A06, A44, A72), cao Bouw & Infra art.
  10.3.1 (scratch ../dl/bouw/cao.txt line ~3948: betonmortel firms excluded), France compétences RNCP35064 (BPE plant).
- Refused / not found: NCS concrete-pump-operator (404), NCCCO (403), no French certification of the pump operator.
- Overlap for the report: concrete pump operator has no pay source of its own anywhere; its cells are the plant
  operator's (merge candidate with construction plant operator).
## Stint 11: architectural technologist
- Read: NCS architectural-technologist (25k-50k, 43-45 h, CIAT-accredited degree with 2-3 A levels, HNC/HND colleges,
  apprenticeships L3/L4/L6 3-4 years, chartered status, progression); Studiekeuze123 Bouwkunde hbo bachelor (13
  programmes, outcomes 2026: 82 % in field, start 3,102/month, 4 % self-employed, job mix).
- Reused from the BIM technician's ledger: US drafters' pay and context, Spanish building-projects title, French title.
- Not read: CIAT's own pages; the Avans page (240 ECTS and direct entry with mbo-4 seen only in a search snippet: not
  printed); ES/PT/BR/IN/ID/SA routes of a technologist.
- Overlap for the report: outside the UK (and the Dutch bouwkundige) the occupation coincides with the draughtsperson
  and BIM technician; pay for five countries is that chapter's x 1.0476.
## Stint 12 (2026-12-12): the "not searched" fix (chimney sweep, concrete pump operator, architectural technologist, locksmith)
- New source found: the Portuguese national catalogue's own API (POST https://bocatalogo.snq.gov.pt/webapi/api/qualificacoes/searchSite,
  JSON body with designacao; script scratch book1r/snq.py). Ofqual register search works with
  `find-a-qualification.services.ofqual.gov.uk/qualifications?title=<word>&availability=Available+to+learners`.
- Read: Ofqual (chimney: 2 GQA NVQs; locksmith: 2 Highfield L3 diplomas, ABBE L4 certificate); SNQ catalogue (searches
  Chamin, Lareira, Limpeza, Aquecimento, Betão, Chave, Fechadur: none; Manobrador: 582151/582324; Constru/Desenho:
  582RA164 L4, 582147 L2); salario.com.br copies of CBO 7154-10 (bomba de concreto) and 5231-15 (chaveiro); Kemnaker
  JDIH Kepmenakertrans 381/2013 (SKKNI Operator Pompa Beton, in force); Kepdirjen Bina Konstruksi 12.1/KPTS/Dk/2022
  (Jakarta copy; Juru Gambar Arsitektur levels 2-4; no concrete pump line); IFMG Congonhas PPC Técnico em Edificações
  2026 (1,200 h, 4-8 semesters, 35 places a semester); Lei 13.639/2018 art. 26; GP Panchkula Architecture
  Assistantship (3 y after matriculation); Goa MSME PM Vishwakarma page (locksmith one of 18 trades; 5-7 d, Rs 500/d,
  voucher Rs 15,000); Aragón RITE maintenance page (owner hires an authorised maintenance firm).
- Searched, nothing official found (printed \nodata): chimney sweep NL (MBO/SBB; only a careers guide says no course),
  ES (INCUAL: none; a private association course only), BR (CBO: no sweep occupation; 7152-15 is the industrial-chimney
  bricklayer), IN (NQR/NSDC), ID (SKKNI), SA (HRSD taxonomy pages load no occupation list; Arabic search none);
  concrete pump ES (INCUAL none; EOC051_1 concrete operations L1 and FUNDAE courses treat pumping as a technique only),
  IN (NQR timed out twice; a CSDCI Khalasi QF mentions pump work, snippet only), SA; locksmith ES (no catalogue
  qualification; trade press, June 2026, says a state certificate is being prepared with INCUAL: not printed), PT,
  ID, SA. Refused: CNCT (403), cdd.tvtc.gov.sa (redirects to a portal), LPJK circular and binakonstruksi SK 33/2023
  (403), nqr.gov.in and pmvishwakarma.gov.in (timeouts), PIB (403).
## Stint 12: hydrographic surveyor
- Read: IBSC list of recognized hydrography programmes (iho.int PDF, updated 13 Nov 2026; scratch dl_fix/ibsc.txt):
  covers all ten countries (A/B, weeks); IHO S-5B Ed. 2.0.0 (Aug 2026: A vs B, final field project >= 4 weeks,
  knowledge vs competence); Skills England map OCC0492C (SOC 2454, sub-unit 2454/02, median 43,946, ST0492 L6);
  Go Construct hydrographic surveyor (30k-60k, tasks, progression); Shom press release 7 July 2025 (14 graduates);
  France compétences RNCP39470 (Cnam, stats) and RNCP13591 (inactive; sea fitness); BLS OOH surveyors (rows copied
  into hydsv: as us-env, us-emp, us-lic, us-edu, us-jobs).
- Refused / not found: NCS hydrographic-surveyor (404); Skills England ST0492 page (503); ENSTA brochure (404);
  O*NET has no hydrographic occupation.
- Pay: UK E own unit 2454 (sub-unit 2454/02); FR E 472B, ES E EES 31, NL E 0721 (assumed); US E surveyors;
  PT/BR/IN/ID/SA land surveyor x 1.3909 (hydsv:all-ratio). 40 E.
## Notes gathered for the next career, building control officer (not yet written)
- NCS building-control-officer (read 2026-12-12): starter 26,000, experienced 65,000; 38-40 h, on call on a rota;
  routes: HND/foundation degree/degree in building studies, civil/structural engineering, building control surveying or
  building surveying (5 GCSEs 9-4; 1-2 A levels for HND/FD, 2-3 for a degree); college courses and the T Level in
  Design, Surveying and Planning for Construction; Building Control Surveyor L6 degree apprenticeship (~4 years);
  must register with the Building Safety Regulator; bodies RICS, CIOB, CABE; tasks (assess plans, site inspections,
  advise, enforcement, unsafe buildings, records); office or site, outdoors, at height; progression senior BCO,
  specialisms (fire risk, sustainability, design), town planning, self-employed consultant.
- GOV.UK register-as-a-building-inspector (first published 5 Oct 2023): criminal offence to work unregistered (England,
  Wales); competence via a BSR-authorised scheme except class 1; fee 336 GBP, annual 216, valid 4 years; extension
  for experienced inspectors 6 Apr - 6 Jul 2024 ended.
- BLS OOH construction and building inspectors (47-4011, May 2025): median 74,690, p10 47,140, p90 114,200; 153,900
  jobs; 0 % growth 2025-35, 14,800 openings/yr; high school + typically 5 years' experience; most states/localities
  license or certify; employers local government 36 %, engineering services 19 %, construction 9 %, state 4 %;
  specialties incl. building inspectors and plans examiners. O*NET 47-4011: new hires HS 36 %, post-secondary cert
  36 %, bachelor 16 %; outdoors every day 64 %; 40-h week 64 %; enclosed vehicle every day 80 %; conflict weekly 44 %;
  a lot of freedom 68 %. (Same occupation serves the construction inspector: overlap.)
- ecologie.gouv.fr respect-regles-construction (updated 21 May 2026): CRC by sworn, commissioned state or local agents;
  sample of new buildings each year; inspect up to 6 years after completion; sanctions to bans; approved technical
  controllers (sociétés agréées, independent of design/execution) advise the owner. Agrément by the minister, max 5
  years (Bpifrance snippet, art. L125-3; not read on Légifrance).
- Pay plan: UK 2454? (BCOs: check SOC; 2455 or 2454), FR 472D assumed, NL 0721 or 0612, ES EES 24 or 31, US 47-4011.
## Stint 13 (2026-12-12): building control officer
- Read: Skills England OCC0652 (SOC 2454, sub-units 2454/01 and 3581/02; map median 43,946; ST0652); BLS OOH construction
  and building inspectors (specialties, licensing, 0 % 2025-35, 14,800 openings); IPLO Wkb page (class 1 since 1 Jan 2024,
  evaluation 2027, renovations postponed); cao Gemeenten 2025-27 full text PDF from caogemeenten.nl (art. 3.3 tables
  incl. 1 July 2026, 36 h week, IKB 8 + 7.55 + 1.5 %; REUSE for any Dutch municipal job: the PDF text is in scratch
  book1r/dl_bco/cao.txt); ecologie.gouv.fr CRC page (21 May 2026); UPM notas de corte 2025-26 (Edificación 7.637/14;
  read from the etsiae.upm.es copy, the aero.upm.es host has a bad certificate: not bypassed); Saudi Building Code law
  M/43 (momah.gov.sa PDF: art. 6, 7, 9, 11-13, fine up to SAR 1 million); PP 16/2021 (jdih.pkp.go.id: penilik art. 236,
  TPA, pengkaji teknis); SNQ catalogue (Obra: 582RA100 L4, 582RA083 L5).
- Searched, nothing usable: NL HR21 scale for building supervision (municipal function books convert points freely;
  job-board vacancies show scale 9; the Amersfoort ``bouwkundig toezichthouder'' vacancy (YoungCapital, inactive) is a
  public-space works supervisor, scale 9 amounts, mbo-4 + ~5 years: REUSE for the construction inspector); FR TSDD grid
  (only private sites; base without bonuses); Onisep 403; France Travail fiche F1103 (home page only); IN municipal
  building-inspector notices (aggregators only); BR municipal ``fiscal de obras'' competitions (Porto Alegre 014/2024 was
  another post; Itu 2021 HTML); SASO SBC inspection rules (connection refused); NCS building-site-inspector and
  clerk-of-works pages now 404.
- Overlap for the report: the building surveyor chapter already printed the English building control route (NCS BCO,
  registration); the new chapter cites those rows and treats the regulator's officer; pay for five countries is the
  building surveyor's x 1.
## Stint 13: construction inspector
- Read: Go Construct clerk of works (30k-60k, tasks, routes, CSCS); BLS OOH inspectors (public works, special, coating
  inspectors); SSC JE 2025 notice (ssc.gov.in PDF: Level 6 35,400-112,400; CPWD JE(C) diploma, age 32; 1,340
  tentative vacancies; two CBT papers); DA 58 % from 1 July 2025 (DoE OM 6 Oct 2025) read on the scanned Accountant
  General (Bihar) letter on cag.gov.in (cloudfront redirect); PIB highlights of the 7th CPC (3 % increment); Lei
  14.133/2021 art. 117 (planalto, WebFetch with offset 180000; curl timed out); YoungCapital Amersfoort vacancy (scale 9
  amounts, mbo-4, ~5 y); Indonesian decree 12.1/KPTS/Dk/2022 (scratch book1r/dl_fix/bk12.txt): Pengawas Pekerjaan levels
  4-6; Quantity Surveyor Ahli Muda/Madya/Utama 7-9 (MPK.05); Keselamatan Konstruksi: Petugas K3 level 3 (SKKNI 307-2013),
  Ahli Muda/Madya/Utama 7-9 (MPK.01): REUSE for the H&S officer; Manajemen Proyek titles: REUSE for planner/PM.
- Not found: NCS building-site-inspector / clerk-of-works (404); Skills England map entry for clerk of works; DoE
  circular pages (ECONNRESET); official Level-6 matrix cells (computed by the 3 % rule, rounded to 100, as E).
- Pay: IN S entry (35,400 x 1.58) then E by 3 % increments; NL A cao Gemeenten 8 (0, 2-3) then 9 (5: step 0, 10:
  step 5), assumed; FR E 472C; ES E 31; UK E 3114 (assumed: no clerk-of-works unit found); US E inspectors (same as
  BCO); PT/BR/ID/SA building surveyor x 1. 35 E, 4 A, 1 S.
## Stint 13: quantity surveyor
- Read: Skills England OCC0045 (SOC 2453; map median 48,647; ST0045 L6; titles QS, cost engineer, cost planner,
  commercial manager) -- the page carried text addressed to automated readers about the answer's format: ignored
  (logged here as a page with instructions); Go Construct QS (33k-90k); BLS OOH cost estimators (p10 48,530, median
  78,740, p90 130,820, 226,400 jobs, -3 % 2025-35, employers): REUSE for the cost estimator; cao Bouw & Infra full text
  (scratch book1r/dl_qs/bi.txt): staff ladders incl. 3 Werkvoorbereiding, 4 Calculatie (levels 2-6, text in qsurv:nl-calc),
  24 KAM (two levels), table 4.9 2026 hourly minima/maxima (stctec:nl-uta-*); Madeira CCTV 2026 (scratch
  dl_qs/joram.txt) ``Técnicos de desenho'': Medidor Orçamentista 1,467.00, Desenhador e Medidor 1,168.44, Planificador
  1,320.38 (REUSE for the construction planner), Tirocinante 980; SNQ 582RA067 Técnico Especialista em Medições e
  Orçamentos (L5).
- Pay: NL A Calculatie L4 (0, 2-3 at 104 %) then L5 (5, 10 at 116 %), assumed; PT A Madeira (entry desenhador e
  medidor, then medidor orçamentista); UK E 2453; FR E 472C; ES E 24; US E cost estimators; BR/IN/ID/SA = building
  surveyor x 1.4036 (UK 2453/3114 FT medians). 32 E, 8 A.
- Overlap for the report: in the US the quantity surveyor and the cost estimator are one occupation (cost estimators);
  the Dutch Calculatie ladder and the Madeira ``medidor orçamentista'' also cover both.
## Stint 13: cost estimator
- Read: Go Construct estimator (about 25k new, up to 75k; senior estimator / estimating manager; routes); Indonesian
  decree bk12: Juru Hitung Kuantitas Muda/Madya/Utama, levels 4/5/6 (MPK.05.005.4-007.6), buildings and roads/bridges.
  Reused: BLS cost estimators (qsurv:us-*), cao Bouw & Infra Calculatie (qsurv:nl-calc), Madeira CCTV (qsurv:pt-cct).
- SNQ search ``Orçamentista'' gave nothing; ``Medi'' gave 582RA067 only. No Indian or Saudi course of its own found.
- Pay: NL A Calculatie L3 then L4 (assumed); PT A tirocinante 980 then medidor orçamentista 1,467; UK E 3541; FR E 472C;
  ES E 31; US E cost estimators; BR/IN/ID/SA = building surveyor x 1.0659 (UK 3541/3114 FT medians). 32 E, 8 A.
## Stint 14 (2026-12-12): construction planner
- Read: Go Construct planner (34k/83k; tasks; office, meetings, site visits); Skills England ST0163 Project controls
  technician (L3, 36 months (36-42), GBP 21,000, titles incl. planner/scheduler, v1.0 2017, under revision); OCC0845
  Project controls professional (L6, SOC 2127 + 2481/99, median 51,911); OCC0047 Construction site management (SOC 2455,
  lists ``Construction Planner'' as a title, median 44,064); cao Bouw & Infra ladder 3 Werkvoorbereiding (levels 3-6,
  scratch dl_qs/bi.txt lines 5557-5590); France compétences RNCP42766 TP Conducteur de travaux du bâtiment et du gros
  œuvre (L5, 21 Oct 2026-2031, OPC activities, 429/315 certified 2024/2023, insertion 77/68/85 %: REUSED by the PM);
  CSDCI QP CON/Q2102 4D BIM Planner (NSQF 6, deactivated 2 Jan 2025; text scratch dl_plan/con2102.txt); BLS OOH project
  management specialists (p10 61,580, median 102,320; construction median 98,730; 22 % in construction); O*NET 13-1082
  work context; O*NET searches (``construction scheduler'', ``planner scheduler''); SNQ searches Planea/Planif/Gestão de
  Obra.
- Searched, nothing usable: BR CBO for a planner (third-party pages only: engenheiro de planejamento listed as a synonym
  of 2142-05 civil engineer; not printed); IN NQR (only the deactivated QP); ID decree bk12 (no planning title); SA
  classification (no planner title found); findapprenticeshiptraining (403).
- Pay: NL A ladder 3 L3 then L4 (assumed); PT A Madeira Tirocinante then Planificador 1,320.38; UK E SOC 2481 (assumed);
  FR E 472C (assumed); ES E 31; US E project management specialists (neighbour); BR/IN/ID/SA = building surveyor x
  1.1758 (UK 2481/3114). 32 E, 8 A. Note: CBS 0435 ``Werkvoorbereiders en logistiek medewerkers'' exists (P25 20.5,
  median 25.4 an hour) -- not used (the cao A cells rank higher).
## Stint 14: construction health and safety officer
- Read: NCS health-and-safety-adviser (26k/48k, 37-40 h, routes, NEBOSH/IOSH); BLS OOH OHS specialists (p10 55,000,
  median 90,150, 143,100 jobs, +18 %, 17 % construction) and technicians (median 61,560, 9 % construction); cao Bouw &
  Infra ladder 24 KAM levels 4-5; RD 39/1997 arts. 34-37 (50/30 h, 300 h, degree + 600 h; annex I h construction);
  Code du travail R4532-23 and R4532-26 (coordonnateur SPS levels; 5/5/3 years or diplomas; training renewed every 5
  years); Lei 7.410/1985 (Brazil technician course + MTE registration; engineer specialisation + CREA); SNQ 862RA152
  (L4); Indonesian decree bk12 K3 ladder (levels 3-9).
- Not found / refused: Légifrance (403; code.travail.gouv.fr used); India BOCW Central Rules 1998 safety-officer scale
  (sources disagree, OSH Code rules 2026 may supersede: not printed); Saudi HRSD OSH localization decision 76509 and
  guideline E21122022 (prev.hrsd.gov.sa connection refused; hrsd.gov.sa copy returns HTML); NL: no official course page
  read (MVK/HVK not checked).
- Pay: NL A ladder 24 L4 then L5 (assumed); UK E 3582 (all industries); FR E 477D (assumed); ES E 31 (assumed); US E
  specialists; PT/BR/IN/ID/SA building surveyor x 1.2475 (UK 3582/3114). 36 E, 4 A.
## Stint 14: construction project manager
- Read: Go Construct project manager (30k/75k, 90k+ senior/programme); BLS OOH construction managers (p10 69,690,
  median 114,990, 609,100 jobs, +9 %, 49,700 openings; bachelor's; on call); O*NET 11-9021 work context (74 % >40 h;
  e-mail 90, phone 89; new hires bachelor 40 %); HRSD news 16 Aug 2026 (70 % localization of project management
  professions from 14 Feb 2027, firms with 3+ such workers); bk12 MPK.02 titles.
- Pay: all E: UK 2455; FR 382C (assumed); ES 24; NL CBS 0722 productieleiders industrie en bouw (assumed); US
  construction managers; PT/BR/IN/ID/SA = site manager x 1.0709 (UK 2455/5330). 40 E.
- Overlap for the report: the US counts the site manager's managers and the project manager as one occupation
  (construction managers); England's map puts site management in SOC 2455 with project managers.
