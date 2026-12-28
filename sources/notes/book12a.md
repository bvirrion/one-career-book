# Book 12, half A, notes --- Humanities (writer's log)

## State at the end of stint 1 (2026-12-23)

Careers 1--11 written, then all eleven repaired to the CORRECTION of 2026-12-23, 18:00 (plain text, no scenes, no invented remarks; `colour_check` 0--5 % weak
blocks, no unsourced quotation). Career 12 not begun on disk: only its research is ready (below). Not repaired: the number of estimates in careers 8--11 (21, 30, 35, 22).

**Way of working** (copies in `sources/notes/book12a-research/tools/`; they point to the scratch folder of stint 1, so change `S=` first): a career is written as a
compact `.src` file (see `example-instructional-designer.src`; fields separated by ` | `), `mktex.py` makes the `.tex`, `mkest.py` writes the estimate rows from the
pay CSV into the ledger, `chk.sh` runs tables, build and checks, `re.sh` makes page sheets, `rows.py <slug> <prefix> x` prints the rows a career can cite, `refs.py`
turns `%REF:slug` into `\cref` (run last; `mktex.py` overwrites the `.tex`). The `.tex` files are the truth from now on: edit them directly.

## Scale library (Step 0)

- `study-12a-teachpay.md` (`humapay`): public scales of teaching staff in ten countries, with heads' and inspectors' supplements.
- `study-12a-teachsel.md` (`humasel`): French, Spanish, Indian, Brazilian competitions 2026, Yogyakarta places and applicants, hours of teachers, English medians.
- Used from others: `teach` (teacher.md), `bls` (study-us-bls-9-14), `scipay`, `phys`, `math`, `carpay`, `minw`, `indpay`, `agadv`, `stappr`, `bizapay:es-ofi9`, `artbpay:br-tae`, `lawbpay`.
- In `data/derived/` for later careers: INSEE bands 422C, 422E, 423B, 424A, 425A, 342B, 343A, 351A, 352A, 353A, 372D; CBS hourly pay; ASHE 2025 (higher education 52,987,
  p10 32,968; librarians 38,635; library assistants 28,013; editors 42,429; journalists 43,269; authors and translators 39,331, p20 30,640; sports coaches 30,106, p20 24,124;
  leisure managers 35,095); BLS (postsecondary teachers 85,330, 49,540, 203,580; tutors 43,350, 29,430, 75,990; librarians 68,270, 43,660, 103,990; self-enrichment 46,800).

## Research ready for career 12, education researcher (`educres`)

- NFER, England (robots checked): `https://careers.nfer.ac.uk/NFER/ApplyNow/<id>`: `UEV_G5ogCSk` social research manager, April 2022, 37,000--42,000; `DLCtm4RVJ-M` researcher
  secondary mathematics, August 2026, 37,000--41,000, 35 h, 42 days off with holidays, one day a month in the office; `XPA0_Mt4nYU` senior psychometric researcher, 2021,
  35,798--48,109, core team of 250; `0F4-szJ9vKU` international research manager, 2021, 35,000--48,000; `6JGsqVjx3T4` researcher assessment, July 2024, 30,000--40,000.
- O*NET 19-3041.00 (sociologists), `https://www.onetonline.org/link/details/19-3041.00`: 65 % more than 40 hours, 80 % a lot of freedom, 32 % irregular schedule.
- Michigan State University, doctorate in education policy, `https://education.msu.edu/ed-policy-phd/`: fewer than 10 students a year, about 39 % admitted.
- Portugal, FCT doctoral grants 2026 (provisional), `https://www.fct.pt/wp-content/uploads/2026/07/2026_07_31_NI-Bolsas-Doutoramento-Resultados-Provisorios-2026.pdf`: 4,461
  applications, 1,600 grants, 36 %; social sciences 26 %.
- Brazil, UFMG education 2027, `https://www.posgrad.fae.ufmg.br/wp-content/uploads/2026/08/SEI_5468709_Edital_1939.pdf`: 68 places master's, 80 doctorate, half of them reserved.
- Brazil, INEP researcher (pesquisador-tecnologista), April 2026, with doctorate: A-I 12,601.34; A-II 13,042.39; A-III 13,498.88; B-I 15,111.05; C-I 17,641.36; top 23,200.15; without
  a further degree A-I 9,446.18 (`https://www.gov.br/servidor/pt-br/observatorio-de-pessoal-govbr/arquivos-tabelas/tabelas-remun-no-91-sub-cargos-mai26-matriz-2.pdf/`).
- Planned pay cells (13 E): fr `phys:fr-crcn`; nl `phys:nl-phd` 3,204 and 3,706--3,873 S, then E 4,241 and 5,213 (scales 10 and 11); es `phys:es-fpu`, `phys:es-jdc`, `phys:es-titular` S;
  pt `phys:pt-grant` x 12, `phys:pt-invjr` and `phys:pt-aux` x 14 S; br INEP S, S, S then E; in `math:in-jrf-pay` S then levels 10 and 11 E; id `phys:id-pns` + `phys:id-tf` S; sa `scipay:sa-lect` S;
  us sociologists in education E 53,643, 62,055, 70,467, 87,290; uk NFER 30--40k and 37--41k G, then E 43,566 and 54,763 (`scipay:uk-2119`). Check each row again before use.
- People chart planned: O 80, C 63, E 43, A 52, N 50 (middle); mathematics 115; verbal 119.
- Career 13 (university lecturer) must not become a pay twin of this one: run `tools/pay_twins.py 12`.

**Pages found for later careers** (fetched, not yet in a ledger): librarian `https://nationalcareers.service.gov.uk/job-profiles/librarian` and O*NET 25-3011.00 (17); learning mentor
`https://nationalcareers.service.gov.uk/job-profiles/learning-mentor` (16); CAPEPS 2026 `https://www.devenirenseignant.gouv.fr/les-donnees-statistiques-des-concours-du-capeps-de-la-session-2026-1731` (33);
Radboud scales January 2026 `https://www.ru.nl/sites/default/files/2025-12/overzicht-salarisschalen-per-1-jan-2026.pdf` (13).

## Hosts checked (robots.txt, terms)

- CLOSED (not read): academictransfer.com (closed to ClaudeBot; allowed since by the brief as a named exception, and read once in stint 2), mboraad.nl, poraad.nl, doe.juntaex.es.
- Refused automated reading (403, captcha) and left alone: oecd.org, peraturan.bpk.go.id, hssc.gov.in, www.ac-paris.fr, berkas.dpr.go.id, www.cde.ca.gov, michigan.gov, che.nl, educationendowmentfoundation.org.uk,
  rand.org, education.jhu.edu; education.gouv.fr pages (its PDFs are served).
- No connection, certificate error or time-out: peraturan.go.id, sssb.punjab.gov.in, nstiwtrivandrum and rdsdemaharashtra (dgt.gov.in), ed.sc.gov, progepe.ufrpe.br, hr.qu.edu.sa, ce.gov.br, ssepd.odisha.gov.in,
  www2.snuipp.fr, eafc.web.ac-grenoble.fr, iken.iisc.ac.in, ceduc.unifei.edu.br, admitgraduate.iau.edu.sa, www.ufmt.br, ncert.nic.in, saocarlos.sp.gov.br, dges.gov.pt (504).
- Not found (404): disdik.tarakankota.go.id, dgae.medu.pt, dgt.gov.in, bacp.co.uk, tea.texas.gov, bkn.go.id, jobs.wgu.edu, werkenbij.rug.nl, uu.nl jobs, one page of carrieres.cnrs.fr, han.nl.
- `robots.txt` answers 500 but the site serves normally: igec.mec.pt, dgaep.gov.pt. Eurydice answers 429 at times.

## Searches done, sources refused, gaps

- Not found: pay scale of TVTC trainers (Saudi Arabia); supplement of a Portuguese head by number of pupils; allowances of Indonesian heads and supervisors; pay of Portuguese and Saudi teaching assistants beyond the first grade.
- `sources/ledger/teacher.md` (the sample's ledger) still holds rows from hosts closed today: ceice.gva.es, find-teacher-training-courses.service.gov.uk, title2.ed.gov, www.comvest.unicamp.br; one INEP row uses a
  web.archive copy. The new chapter `teacher.tex` should cite none of them (see the check in the stint report); the rows stay for `parts/samples`.
- Weakest estimates: Dutch scales of heads and inspectors (step assumed), French heads and inspectors at entry (floor of an open INSEE band), Saudi trainers and advisers on the school scale, India flat contract pay (2, 8),
  Brazilian steps on the national floor (3, 4), Brazilian language teachers (hourly floor x 30 lessons), British assistants and counsellors (points assumed).

## Datasets that would fill a gap (never fetched)

None proposed.

## Stint 2 (2026-12-23): careers 12 to 22

Tools and sources of the chapters are in `book12a-research/{tools,src}/` (`<slug>.facts.txt` makes ledger, pay table, people and picture prompt; `<slug>.src` makes the `.tex`;
`go.sh`, `re.sh`, `sh.sh`, `close.sh`, `ed.py`). `refs.py` was run at the end of the stint: from here the `.tex` files of careers 1--22 are the truth, do not regenerate them.

- Refused or unreachable, not read elsewhere: 403 or captcha: emploi-collectivites.fr, edtech.com, aaup.org, enseignementsup-recherche.gouv.fr, education.gouv.fr, hpuniv.ac.in,
  oecd.org, suttontrust.com, mynewterm.com, jobs.service.gov.uk, glints.com, unir.net, atanet.org, uft.org, careers.nexon.com. Certificate error: ncert.nic.in, nysed.gov, jobs.derbyshire.gov.uk.
  Time-out or reset: peraturan.go.id, cesu.urssaf.fr, repositori.kemendikdasmen.go.id, pedagogie.ac-toulouse.fr, ssc.gov.in, dges.gov.pt, uok.edu.in, univ-paris8.fr, ascs.ksu.edu.sa, si.ips.pt, estsetubal.ips.pt, publicaties.nvao.net.
  Closed by robots.txt: leforem.be, sigarra.up.pt, jobs.tsu.edu, jobs.charlotte.edu. Server error or gone: independentpublishersguild.com, careers.nintendo.com, many expired vacancies (404 or a redirect to the list).
- Closed at once because they list named people, not cited: BOE-A-2026-3315, -4080, -5341, and the candidate lists of the Spanish ministry. The candidate list of the Setúbal sign-language course was seen in a search and not opened.
- No figure found: IFSE of French inspectors; scale of Dutch inspectors; pay of private tutors in PT, BR, SA, IN; of proofreaders in PT, SA; of translators and interpreters in NL, PT, SA; of sign-language interpreters in NL (employees), PT, ID, SA;
  of localisation specialists anywhere except by nearest group; places on the Portuguese courses for translation and sign language.
- Choices of ours inside published scales: starting step and pace of promotion in every S cell. Translator and interpreter in Spain: A1, level 24, without the supplement of the post (too low). Interpreter UK: band 4 of a hospital. Sign-language interpreter US: State of Washington
  (class 1, then 2); Brazil: town of Niteroi, while a federal university pays twice as much. Localisation specialist Spain: levels D1, C3, C2, C1 of the consultancies' agreement. Proofreader Spain: levels 8 and 6 of the graphic arts agreement, which does not name the job.
- Ready for the next careers: shared rows `bizapay:id-kk-cw`, `id-kk-cop`, `br-cg-red`, `us-273043`, `es-lhh-cm`, `es-pub-jobs`; `scipay:us-273042` (technical writers); `artbpay:in-copy`, `nl-omr-jobs`; `artapay:uk-3412`, `nl-021`; the French publishing grid IDCC 2121 and the Spanish graphic
  arts agreement in the ledger of the proofreader; England's NCS pages for technical author (27,000--50,000), newspaper journalist (24,000--45,000), broadcast journalist (27,000--50,000), editorial assistant (24,000--30,000).

## Stint 3 (2026-12-23): repairs of careers 12 to 22, careers 23 to 38

Tools, `.facts.txt` and `.src` of the chapters are in `book12a-research/`. `refs.py` was run at the end: the `.tex` files of all 38 careers are the truth, do not regenerate them.

**Repairs.** Careers 14 and 16--22 were filled with sourced facts to 2,277--2,410 words. Kinds of pay were checked in careers 12--22: a scale that names the job or the grade it is recruited in is S, a general scale
that we chose is E, and the measure box says so (education researcher, coordinator, private tutor, librarian, proofreader, localisation specialist gained E cells by this rule). Searches for the pay of localisation specialists
gave nothing for the job itself in FR, NL, PT, BR, ID, UK and US that may be read; the one site with Indian figures (cutshort.io) forbids automated use and was dropped.

**Choices of ours, by career** (each is in the measure box or in the method of the ledger row)
- US federal scale (technical writer): pace of promotion between grades. Portuguese broadcaster: its pay table is a picture and was read by eye.
- Speechwriter: the pay of the American Senate is not in the table (named individuals); 33 estimates, general scales of public service.
- Court interpreter: British cells are two bookings a day on 200 days; most countries pay by the hour or the hearing.
- Foreign correspondent: Spanish table of 2020; third level in Portugal chosen by us; Indian correspondents abroad are paid by the piece.
- Sports coach: Dutch scale 7 chosen by us; Indonesia is the state post of coach. PE teacher: Dutch and Spanish rows are the specialists of primary schools.
- Sports scientist: researcher scales of universities in NL, ES, PT; the Indian post is a performance analyst, level 6.
- Professional athlete: guaranteed minimums and state grants; the years are chosen by us. Brazil's and Saudi Arabia's higher figures exist only in the news.
- Sports referee: published fee of one sport per country x 40 matches or days; US and SA 200 hours. Salaries of the Brazilian football federation and Saudi fees exist only in the news. São Paulo day rate of 2024.
- Athletic trainer: only the American figures (survey of the profession, 2026) are for the job; elsewhere physiotherapists or sports therapists, so six countries equal those careers of Book 4 (the limit is seven).
- Sports development officer: France is the grade of conseiller territorial (the jury's report names the posts); the Dutch union names scale 8 or 9 for the graduate post; Spain subgroup A2 on the Catalan scale chosen by us.
  The Indian conditions (Bihar, advertisement 90/2025) come from two notice sites, because the commission's own notice was not found.

**Refused or unreachable, not read elsewhere** (besides the list of the brief)
- robots.txt closes them: ssl4.ddgi.cat (bulletin of Girona), afbraga.fpf.pt, periodicos.unb.br (two facts on Brazilian footballers had rested on it; both were removed at the end of the stint). The pay of the Olot sports post, seen on a course seller's page that quotes that bulletin, is not used.
- 403: ppid.jemberkab.go.id, jdih.kemenpora.go.id, jdih.kerincikab.go.id, jdih.pekalongankab.go.id, nata.org/salary-survey, fortworthtexas.gov.
- Time-out, certificate or connection error: rj.gov.br annex, ba.gov.br/sudesb, www2.recife.pe.gov.br, megsports.gov.in, betastate.bihar.gov.in, sede.diputacionalicante.es, cido.diba.cat, bop.diba.cat, lagarriga.cat, montornes.cat.
- Not found or empty: sgfi.org.in, aura-handball.fr, fphoquei.pt, jdih.jogjaprov.go.id, documents.dadesobertes.gencat.cat, one page of lnipe.edu.in, cig929394.fr report; borm.es answers with a check for robots.
- Lists of named people (court interpreters of French courts, lists of athletes and referees) were closed at once.

No dataset was fetched and none is proposed.
