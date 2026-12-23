# Notes --- software developer (writer's log, 2026-12-10)

Files: `parts/samples/cards/software-developer.tex` (card, pp. 4--5 of the build, one spread),
`parts/samples/profiles/software-developer.tex` (profile, 6 pages), `sources/ledger/software-developer.md`,
`data/pay/software-developer.csv`, `images/samples/ai/batch_software-developer.txt` (stub in place).
Build `build/software-developer/`: 0 errors / 0 undefined / 0 overfull; gates green; every page looked at at 130 dpi.

## Codes checked

- ISCO-08 2512 Software Developers and 2514 Applications Programmers: confirmed in the ILO ISCO-08 Volume I PDF (also
  2511, 2513, 2519, 2521--2523 for related careers). Testers sit in 2519, as the run table says.
- O*NET 15-1252.00 Software Developers: confirmed. ROME M1805 Études et développement informatique: confirmed (ROME sheet
  republished by ADEM; the active RNCP40792 sheet of 2025 also cites M1805).
- UK SOC 2020 2134 Programmers and software development professionals: confirmed (Home Office table).

## Pay, per country

- **US**: O*NET national wages page, ``Bureau of Labor Statistics 2025 wage data'' (OEWS May 2025): p25 105,210,
  median 135,980, p75 171,980. The BLS OEWS occupation page (`/oes/current/oes151252.htm`) returned the index, so the
  O*NET page was used; the median matches the OOH.
- **UK**: no ONS page publishes the SOC 2134 percentiles (ASHE Table 14 is an XLSX dataset). Used the Home Office
  Appendix Skilled Occupations going rates, which are ASHE percentiles: Table 1 median 54,700, Table 2 25th percentile
  40,000, 37.5-hour week, rounded to GBP 100. ASHE year 2024 from the HC 997 explanatory memorandum (rates updated
  22 July 2025, unchanged on the page of 9 Dec 2026). Labelled in the measure column and a note. **User decision:** accept
  the going rates as the UK figure, or replace them with ASHE 2025 Table 14 (dataset below).
- **NL**: CBS 86355NED default page view shows only BRC group 08 ``ICT beroepen'': median gross hourly wage EUR 33.50
  (2024), 34.90 (2025); printed in the measure box as context, the table row is \nodata (hourly only; no official
  annual hours to annualise, and a broader group). The detailed BRC rows would need a StatLine query (dataset).
- **FR**: INSEE Références 2025 gives only ``métiers du numérique'' as a whole (median net monthly EUR 2,735, year not
  stated); printed as context only, row \nodata.
- **ES, PT, BR, IN, ID, SA**: \nodata; no official page publishes this occupation.

## Datasets that would fill the gaps (not downloaded)

- UK: ONS ASHE 2025 (revised) Table 14, SOC 2020 four-digit, XLSX zip,
  https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14
  (dataset page for occupation by four-digit SOC), Open Government Licence v3.0.
- NL: CBS StatLine 86355NED at BRC 2014 occupation level (``Software- en applicatieontwikkelaars''), via a StatLine query
  or OData, https://www.cbs.nl/nl-nl/cijfers/detail/86355NED, CC BY 4.0. Hourly only.
- FR: INSEE, Base Tous salariés (fichier détail, salaires par PCS 388a/478a), https://www.insee.fr (dataset), Licence
  Ouverte; or DARES ``Portraits statistiques des métiers'' FAP M2Z (DARES site served a human-verification page).
- ES: INE, Encuesta de Estructura Salarial (microdata, CNO-11 2-digit at best), https://www.ine.es, INE terms.
- PT: GEP/MTSSS Quadros de Pessoal (CPP 2512), https://www.gep.mtsss.gov.pt, public statistics terms.
- BR: RAIS (CBO 2124), PDET microdata, https://pdet.mte.gov.br, public.
- IN, ID, SA: PLFS unit data (MoSPI), Sakernas (BPS), GASTAT LFS --- none publishes a 4-digit occupation wage page.

## Sources tried and refused / unreachable

- France Travail métierscope and marché-du-travail pages: JavaScript only, no content. Onisep: HTTP 403;
  web.archive.org cannot be fetched by this tool. DARES PDF: human-verification page.
- France Stratégie/DARES ``Les métiers en 2030'' (projection for computing engineers): vie-publique PDF empty, DARES
  verification page, strategie-plan PDF 404. No French projection printed. **Open:** the user may want it added if a
  readable copy is found.
- gov.br/mec PDFs (CNCST, CNE pareceres): human-verification page. The Brazilian texts were read in copies hosted by
  ABMES (an association of higher-education providers): Resolução CNE/CES 5/2016 and Portaria MEC 413/2016. The
  documents are the official texts; the host is not official. **User decision:** accept, or drop the Brazil hours.
- Indonesian ministry hosts (kemdikbud.go.id subdomains) do not resolve; peraturan.bpk.go.id 403. Permendikbudristek
  53/2023 was read in the official SALINAN annexed to a state university circular. The SMK route (``Pengembangan
  Perangkat Lunak dan Gim'', concentration ``Rekayasa Perangkat Lunak'', Kepmen 244/M/2024) could not be verified, so it
  is not printed.
- India: AICTE PDFs 403; the UGC 2025 regulations were read on the Tripura High Court host; the B.Tech's four years are
  covered by UGC's ``3 or 4 years'' rule only (no page naming the B.Tech duration was readable).
- Saudi NQF-KSA (ETEC) read in a copy on a state university host. Saudi Council of Engineers site: connection reset.
  **Open question:** whether a post titled ``software engineer'' in Saudi Arabia needs SCE professional accreditation
  could not be confirmed; the licence line is worded as ``the official sources read name no licence''.
- UK: Eurydice England pages 403; degree length from Discover Uni (OfS). US bachelor's length from the Vermont
  Department of Labor copy of the federal education definitions (BLS definitions page not reachable).
- No fetched page asked for any action; none was skipped for that reason.

## Decisions

- Card and profile print the same table of routes and the same pay table; figures identical (22.3 % telework both).
- Remote-work and hours figures for France are for all digital occupations (INSEE), and for the US the CPS telework
  share is for computer and mathematical occupations: both labelled as such.
- Time pressure: the two published shares (13 % daily, 40 % weekly) are printed, not their sum.
- ISCED of Brazil's tecnólogo left as ``--'' (no official mapping read). UK apprenticeship ISCED left ``--'' (only
  the English RQF level 4 was read).

## Shared-file issues for the main session

1. `tools/pay_table.py`: the header ``thousands of local currency a year'' spans Low, Middle, High and is wider than
   the three columns, so ``Middle'' and ``High'' sit off their numbers (visible in every pay table).
2. `\pppchart` (styles/onecareer.sty): with only two bars, the lower bar sits on the x axis and its value label (80)
   is struck through by the axis line. `enlarge y limits` needs a larger absolute value (e.g. `{abs=0.6}`) for short
   charts.

## Second round (2026-12-10)

Brief 2 applied: pay by experience in the new CSV format, "Where it leads" (card list, profile map + text), codes moved
to a comment, opening scene deleted, "A working day" its own section, "Working conditions" in the profile. Card: one
spread (pp. 4--5). Profile: 7 pages. Two helper agents read the FR/NL/ES/PT and BR/IN/ID/SA sources (pages and PDFs
only, pdftotext on the copies WebFetch saved; nothing downloaded; no form filled).

### Pay by experience: what each country prints, and what was tried

| cc | points | kinds | source used | tried and not used |
|---|---|---|---|---|
| fr | 4 | A | Syntec minima (positions 1.1; 2.1 from 2 years; 2.1--2.2 at 5; 2.3 from 6) | TPC survey (R, used in text), Licorne (G, ledger only), AFUP PHP barometer (R), WageIndicator (basis not stated), Apec (age, chart labels not assignable in text layer), Michael Page grids locked, Légifrance 403 |
| nl | 4 | G | WR recruiter, own vacancies (0--1, 2, 5--7, 8+ years), monthly x12, holiday pay excluded | WageIndicator, Nationale Beroepengids, Brys (weaker); no ICT CAO; PayScale 410; Robert Walters 403 |
| es | 4 | R, G | Manfred (<2 years, R); Michael Page 2026 Java developer (1--3, 4--7, 8+ years in the post, G) | Convenio de consultoría y TI (A): groups do not map to years except E2 -> E1 after 3 years, and the group a graduate developer enters is not stated, so not mapped; minima quoted in the text |
| pt | 3 | R | Landing.Jobs 2025 survey, back-end developers (<3, 3--6, >6 years) | no IT collective agreement (ANIMEE electrical-sector agreement not used); WageIndicator; Landing.Jobs 2026 behind a form |
| br | 4 | A, G | RS CCT floor for Programador de Computador (entry, A); GeekHunter 2024 offers, all tech vacancies, CLT, 2--4 / 4--6 / 6+ years (G); 13 payments (Lei 4.090) | Código Fonte survey (levels only); a blog's interpolated medians (rejected: estimates, blog); SINDPD-SP CCT has no programmer floor; Michael Page BR 403 |
| in | 3 | G | Michael Page India 2025, contract application developers, corporate IT centres (1--3, 3--5, 7+ years) | AmbitionBox, Glassdoor, Naukri 403; TeamLease primer behind a form; TeamLease figures only in a news article (rejected) |
| id | 3 | G | Aniday (recruitment platform) 2026 benchmarks, 0--2 / 3--5 / 6--10 years, no data source stated | KantorKu (HR-software blog, rejected); PayScale 410; Michael Page and Robert Walters ID guides old |
| sa | 3 | G | Nextwo (tech staffing firm) 2025, 0--2 / 3--5 / 8+ years | ZenHR (3--7 years only); Hays KSA PDF over the fetch limit; Bayt 403 |
| us | 4 | G | Salary.com medians of base pay, Software Developer I/II/III/V (0--2, 2--4, 4--7, 7--10 years) | BLS OEWS has no experience split (median kept in text, O); Built In (R) and Levels.fyi (R, total pay) in ledger; PayScale 410; Glassdoor 403; Dice article unsourced |
| uk | 4 | G | Prospects graduate pay (entry, UK-wide); Morgan McKinley London bands for a Java developer (0--3, 3--5, 5+) | ASHE has no experience split (Home Office going rates kept in text); PayScale 410; Robert Walters 403; Reed guide gives no years |

Mapping rule used everywhere: a band is used once; "3--5 years" (or the band that contains 5) stands for 5 years, a
band that contains 10 for 10 years; the 2--3 point is left empty when the only band containing it was already used for
entry or 5 years (pt, id, sa) or when no band starts before 3 (in has no entry band). Base or total: every cell is
marked base; several guides do not say (WR, Nextwo, Aniday, Prospects, Morgan McKinley, Landing.Jobs) and were taken as
salary, i.e. base. Months: 12 payments unless the law sets 13 (Brazil); the Indonesian religious-holiday allowance is
not added.

For the user to decide: Indonesia and Saudi Arabia rest on recruiters' blog pages that state no method (Aniday) or
their own placements (Nextwo); the Saudi 10-year figure becomes 298,000 int.$ at PPP. France's row is agreement minima
(A preferred to the higher market figures of recruiters' surveys, R/G, quoted in the note and text); Brazil mixes an
agreement floor (entry) with recruiters' offers. A dataset would do better: Brazil's RAIS microdata (CBO 2124) or ONS
ASHE by age, not fetched (no dataset downloads).

### Other second-round facts
Working time: Syntec working-time agreement (35 h; 219 / 218 days), Spain's convenio (1,800 h a year, August intensive
days), FNV ICT survey (40.1 h), Brazil EC 141/2026 (42 h, then 40 h), Indonesia PP 35/2021 (40 h), Saudi Labor Law
art. 98 (48 h; 36 h in Ramadan), UK 48-hour average and 20-minute break, US FLSA computer-employee exemption.
Self-employed: US 1.5 % (BLS matrix), NL 14 % of ICT occupations (CBS zzp longread), FR 11 % (INSEE), PT 9 % (survey).
Evolutions: Prospects (3 years; senior 5+ years; GBP 84,000 senior/management), BLS OOH (managers 5+ years, USD 175,140;
security analysts USD 129,180; data scientists USD 120,230; project management specialists USD 102,320), ROME M1805
mobility list, Morgan McKinley lead/manager and contract day rates. No source gave years for tech lead, architect or
staff engineer, nor pay for architect; Levels.fyi staff page has no data.
Pages that addressed automated readers: Levels.fyi (suggests installing its MCP server) --- ignored.

## Third round (2026-12-10)

No empty pay cell. Filled: Portugal, Indonesia, Saudi Arabia 2--3 years with the published band that contains 2
years (the same band as entry: under 3, 0--2, 0--2; a flat step, said in the note). Estimates (E), each with a
`-est-` ledger row giving the formula: France 10 years (Licorne 5-year range x TPC survey's Paris growth 3--5 -> 10+,
1.26); India entry (Michael Page 1--3-year range x US Salary.com entry / 2--4-year ratio, 0.760); Saudi Arabia 10
years (Nextwo 3--5-year range x US Salary.com 5 -> 10 growth, 1.330), replacing the source's 8+ band, which is the
Lead Developer role (298k int.$ before, 196k now; Saudi figures stay the highest at PPP, the private-consumption
PPP factor being low). France's row is now the recruiter's market figures (G, Paris region); the Syntec minima are in
the note as legal minimums, yearly. Brazil's entry is now the recruiter's 0--2-year offer (G), the agreement floor in
the note as a minimum. Pay in the text is yearly: US overtime threshold (USD 684 a week x 52; USD 27.63 x 40 h x 52),
Brazil's offers (x13 employees, x12 contractors), London day rates x 232 days (260 weekdays less the 28 statutory days
of leave of a full-time employee; an assumption stated in the text, no source gives billed days).

## Fourth round (2026-12-10)

- Card dropped (moved by the coordinator to `draft/old-cards/`, not touched). Profile only: pp. 5--14 of the sample PDF
  (10 pages), 0/0/0, gates green.
- Pay in USD: glance and text quote USD from `figdata/out/software-developer_usd.csv`; other local amounts in the text
  converted with the 2025 rate, citing `fx:<cc>-2025`. Chart caption already says "at purchasing-power parity".
- Routes in: the routes table now comes before the TikZ diagram (it left a third of a page blank the other way).
- New section "How selective it is, and where to study": one dated summary table (figure + verdict per country), then
  one paragraph per country. 58 ledger sources and 61 rows added (`dev:<cc>-sel-*`). Research by two helper agents,
  official pages and PDFs only, nothing downloaded as data; no fetched page tried to give instructions.
- Left out because only secondary or search-snippet sources were found (not printed):
  - UK: HESA "computing has the highest graduate unemployment, 11 % (2023/24)" (hesa.ac.uk refused, 403); Imperial
    "13 applications per place"; ISE Digital/IT 205 applications per vacancy (2024).
  - US: New York Fed unemployment by major (interactive widget only; press figures CS 6.1--7.0 %); UIUC CS-only rate;
    CMU School of Computer Science (latest official figure is from 2015).
  - India: IIT seat totals and JoSAA closing ranks (official pages answer only through a form; Careers360 says IIT
    Bombay CSE closed at rank 66 in 2025); NASSCOM hiring figures (PDF refused, 406).
  - Indonesia: Universitas Indonesia Ilmu Komputer seats and applicants (Tirto, Ruangguru only); ITB, UGM figures (SNPMB
    search form); SNBT 2026 totals (press only, kemdiktisaintek.go.id 403).
  - Brazil: USP/Fuvest Computação 13.1 per place (fuvest.br TLS error); ADS enrolments.
  - Saudi Arabia: KSU weighting 30/30/40 (admission guide PDF over 10 MB); any admission rate; Tuwaiq later totals.
  - France: 42 selection rate; SCEI national MPI statistics; an informatique-specific insertion rate.
  - Spain: Fundación CYD 89.4 % affiliation (report over 10 MB); the access route to FP DAW/DAM (todofp.es refused).
  - Portugal: CTeSP access conditions (snippet only); no graduate employment figure; no explanation for the sharp
    drop of last-admitted grades in 2025 (Minho 170.6 to 135.5), so none is given.
- Sites that refused: hesa.ac.uk, imperial.ac.uk, ox.ac.uk course page, larioja.org, todofp.es, fuvest.br,
  nirfindia.org, pib.gov.in, jeemain.nta.nic.in (NTA release read from a full reproduction on organiser.org),
  kemdiktisaintek.go.id, tuwaiq.edu.sa, topuniversities.com, nasscom.in PDF.

## Fifth round (2026-12-10): chart-led outlook

- Section renamed "Outlook: jobs to come"; three charts from `data/outlook/software-developer.csv` (tools/outlook_chart.py):
  - jobs (path): US 15-1252 (2023 recorded from the 2023--33 projections, 2025--35 projected), UK SOC 2134 (Working
    Futures baseline 2021--35), France FAP M2Z (Métiers 2030, 2019--30; wider: IT project managers, telecom engineers),
    Netherlands ICT occupations (ROA 2024--30; 2019 derived from the published 2.5 % a year).
  - open (openings per 100 jobs): same four. US growth part = openings 95.3 less separations 77.9 thousand, so the bar
    total equals the published openings. Replacement definitions differ (US includes occupational transfers).
  - ict (compare): Eurostat 2025 ICT specialists share, NL/PT/FR/ES with the EU average 5.0 (values from the figure
    data printed in the Statistics Explained page). No figure on the same definition for the other six.
- Axis titles must not contain a bare `%` (the tool does not escape it; "% of total employment" broke the build).
- Not used: BLS OOH 2025--35 Job Outlook wording about "Super Intelligence (SI)" (helper flagged it as unusual; not
  verified in raw HTML); OEWS employment 2019--2023 (wage and salary only, and 2019--20 use the wider code 15-1256);
  the UK revised 2035 level for 2134 (only in workbooks); Cedefop ISCO 25 figures (only in the tool/dataset).
- Needs a dataset (not downloaded): Cedefop Skills Forecast 2025, ISCO 25 by country
  (https://www.cedefop.europa.eu/en/tools/skills-forecast; licence not seen); DfE Working Futures workbooks (Nations.zip on
  assets.publishing.service.gov.uk, OGL v3 presumed); ROA AIS tot 2030 (roastatistics.shinyapps.io/AIStot2030);
  Eurostat isoc_sks_itspt (CC BY 4.0 reuse policy); ILOSTAT employment by ISCO-08 2-digit for BR/IN/ID/SA/US.
