# Book 10, half A, notes --- Business and Management (writer's log)

## Scale library (Step 0): what to use for each country

All in `sources/ledger/study-10a-pay.md` (prefix `bizapay`) unless another prefix is given.

| country | first choice | rows |
|---|---|---|
| France | INSEE bands by age (E); Apec 2026 for managers (first tenth, median, last tenth) | `fr-<pcs>`, `fr-ap-<job>`, placing: `place-insee`, `place-fr` |
| Netherlands | CBS hourly pay as a year of 1,976 hours, by quartile (E); central government scales | `nl-<code>-y`, `scipay:nl-rijk` |
| Spain | offices agreement of Madrid 2026 (A); LHH guide 2026, over 3, 5 and 10 years (G) | `es-ofi1..9`, `es-ofi-up`, `es-lhh-<job>` |
| Portugal | order on administrative workers 2026 (A); a recruiter's guide, Lisbon and Porto (G) | `pt-l1..l10`, `pt-sen`, `pt-ad-<job>` |
| Brazil | agreement of Rio (A); register of new contracts, October 2026 (shares, so E) | `br-<job>`, `br-cg-<job>`, `num-place` |
| India | legal minimums (S); Michael Page guide 2025, large and small firms (G) | `in-tn-*`, `in-dl`, `in-mp-<job>` |
| Indonesia | minimum wage of Jakarta; KantorKu guide 2026 by years (G; raised to the minimum: E) | `minw:id-ump`, `id-kk-<job>` |
| Saudi Arabia | guide of a payroll firm where it has the job (`sa-zen-<job>`); else civil-service grade (E) | `scipay:sa-g7..g9` |
| United States | O*NET national percentiles 2025 (E by placing) | `us-<soc>`, rule `place` |
| United Kingdom | ASHE 2025 percentiles (E by placing); a national scale where there is one | `uk-<soc>`, rule `place` |

Rules of placing: entry = lowest tenth (or legal minimum), 2--3 years = lowest quarter, 5 years = median, 10 years = highest quarter.

## Hosts checked (robots.txt, terms)

- Open and used: nationalcareers.service.gov.uk, onetonline.org, francecompetences.fr, candidat.francetravail.fr, todofp.es, s-bb.nl, kwalificatie-mijn.s-bb.nl, kiesmbo.nl, catalogo.anqep.gov.pt,
  gov.br/trabalho-e-emprego, boe.es, corporate.apec.fr, skillsengland.education.gov.uk, skkni.kemnaker.go.id, hrsd.gov.sa, tvtc.gov.sa, bharatskills.gov.in, dopt.gov.in, mospi.gov.in, ons.gov.uk, hse.gov.uk, cag.gov.in,
  psscive.ac.in, uwv.nl, zoek.officielebekendmakingen.nl, www2.camara.leg.br, kantorku.id, numerando.com.br, static.ie.edu, archives.org.uk, nationalarchives.gov.uk, icrm.org, eerstekamer.nl, thc.nic.in, arsip.ugm.ac.id.
  Terms of kantorku.id and numerando.com.br read: no ban on AI or on automated reading beyond a load that harms the site.
- Closed by robots.txt (not read): sepe.es and sede.sepe.gob.es, anri.go.id and jdih.anri.go.id, onisep.fr, legifrance.gouv.fr, planalto.gov.br, gulftalent.com, worldsalaries.com, teamlease, naukri, cnct.mec.gov.br, spa.gov.sa, zawya.com, prca.global.
  One PDF of sede.sepe.gob.es was fetched in the same command as the robots check that then said CLOSED: deleted unread.
- Unknown robots, refused or timed out: bps.go.id (403), parcoursup.fr (403), delhiarchives.delhi.gov.in (403), services.delhi.gov.in (403), nationalarchives.nic.in, peraturan.go.id, nqr.gov.in (time-out), kwalificatiestructuur-mijn.s-bb.nl downloads (500), larioja.org (403).
- Served normally with unknown robots: ucm.es, ambitionbox.com (not used), irp.cdn-website.com (agreement of Piaui).

## Searches done, sources refused, gaps

- No usable result: official pay by occupation for Indonesia; clerical floors of Sao Paulo 2026; Parcoursup admission rates; a Saudi secretarial diploma; an Indian course for medical records; Indian archivist recruitment rules (site down); a Spanish guide for executive assistants.
- Weakest estimates: Saudi Arabia (civil-service grades for private jobs), Netherlands (quartiles read as years), records manager outside Brazil (public scales assumed).
- Saudi decision 132249 (5 April 2026) reserves the hotel reception clerk for Saudis: Book 3's hotel receptionist chapter does not say so.

## Datasets that would fill a gap (never fetched)

- BPS (Indonesia), net wages by province and main occupation; MoSPI (India), PLFS wages by occupation; Parcoursup open data (France), admission rates by course.

## Repair of 2026-12-23 and later hosts

- Also open and used: nhsemployers.org, functiegebouwrijksoverheid.nl, fnv.nl (text of the Cao Rijk result), ondernemersplein.overheid.nl, gov.uk, admissions.tiss.ac.in, prsindia.org, studiekeuze123.nl, iefp.pt, boe.es (Spanish DOUE copy of the EU directive), jdih.kemnaker.go.id, ufms.br, ppm-manajemen.ac.id, uc3m.es.
- Also closed or refused, not used: studielink.nl, equalityhumanrights.com, apec.fr/tous-nos-metiers (403), eur-lex.europa.eu (challenge page), us.es, cipd.org qualifications (403), isced.pt and certificados.educacion.gob.es (unreachable). dgt.gov.in answers robots.txt with 403 and is UNKNOWN: one curriculum read there (COPA), no further page.
- Kind S for the UK and the Netherlands now means the scale of a named post: NHS national job profiles (`bizapay:uk-nhs-sec`, `uk-nhs-hr`, `uk-nhs-rec`, pay `uk-afc`) and the job groups of the Dutch central government (`bizapay:nl-fgr`, `nl-fgr-hr`, `nl-fgr-div`, pay `nl-rijk-4, 5, 8, 9, 10, 12`).
- The scale chosen inside a Dutch job group is a judgement (e.g. trainer 9 in a group of 7--12, operational manager 9 in 7--11). The measure boxes name the job group; the pay-table notes name the scale.
- Placing: NHS band 3 with band 4 above it from five years on (medical secretary, HR assistant) assumes a move to the higher level; the measure boxes say so.

## Public pay scales for the later careers

- Dutch central government: communication employee 5--8, facility employee 4--8, adviser on operations 8--11 (personnel, communication and facilities among its fields: check the text), senior adviser 11--13, manager 12--15. Texts in `book10a-research/rijk/` with the table of scales (`rijk.txt`, lines 131--175).
- NHS profiles: HR adviser 5, specialist 6, team manager 7, assistant director 8a--8b, head of service 8b--8d (HR business partner, employee relations, chief people officer); business and administrative manager 5--6. Communication, estates and facilities have profiles of their own on the same index page (nhsemployers.org, not yet read).

## Stint 2, 2026-12-23: hosts, method, gaps

- Open and used: empregos.com.br, vagas.com.br, app.ohr.psu.edu, missouristate.edu, jobs.nhs.uk, doas.ga.gov, wmich.edu, my.redbridge.gov.uk, bassetlaw.gov.uk, governmentjobs.com, acas.org.uk, static.pib.gov.in, jdih.kemenkeu.go.id, uam.es, ilr.cornell.edu, ai-act-service-desk.ec.europa.eu, digital-strategy.ec.europa.eu, opm.gov, force-ouvriere.fr (copy of the Apec study), nitttrc.ac.in, ui1.es, iitrpr.ac.in, sdm.poltekkesjogja.ac.id, oregon.gov, multco.us, assets.publishing.service.gov.uk, steel.gov.in, spencerstuart.com, heidrick.com, kochimetro.org, iiml.ac.in, dic.gov.in, meity.gov.in, becil.com, support.google.com, cnil.fr, jobdescriptions.unm.edu, teams-titles.hr.ufl.edu, careers.unilever.com, mrs.org.uk, hr.uw.edu, spo.state.nm.us, iima.ac.in, cipr.co.uk, prsa.org, ipa.co.uk, occupational-maps.skillsengland.education.gov.uk, abmes.org.br (copy of a resolution of the Brazilian public relations council), pec.ac.in, nii.res.in (UNKNOWN robots, served normally), bep.gov.pt.
- Read, not cited: mazagondock.in, iitjammu.ac.in, jobs.lse.ac.uk, bellisario.psu.edu, boards of greenhouse.io.
- Closed by robots.txt, not read: academictransfer.com, uoc.edu brochure, pasal.id, diccdnmedia.digitalindiacorporation.in, ukjobs.uky.edu, ncaer.org.
- Refused, empty, gone or unreachable, not used: careers.umass.edu, jobs.wichita.edu, careers.umich.edu, azstatejobs.gov, jobs.wisc.edu, acm.nl, palliaweb.nl (404), admin.sc.gov, jobicy.com, jobs.service.gov.uk, chro.org, iimb.ac.in, ico.org.uk, euipo.europa.eu, lezenenschrijven.nl, tn.gov (403), diariodarepublica.pt (page needs a script, no text), archive.nfdcindia.com (host unknown), pesb.gov.in, peraturan.go.id (time-out), bel-india.in, nhsproviders.org, counties.org (certificate), healthjobsuk.com (captcha), emerce.nl (browser check), verka.coop (robots 403), nationaleberoepengids.nl (reuse forbidden), payscale.com (terms), talentup.io (login).
- michaelpage.ae: values of the Saudi HR guide stand behind a form for contact details, not used. unilever.com: legal pages refuse (403), so its terms could not be read; only the open careers page was used.
- peraturan.bpk.go.id: links with `/Download/` not opened.
- Portugal: posts of cities for communication are paid on the scale of the técnico superior (S), proved by two notices of bep.gov.pt; usable for career 32.
- Placing: India, guide of Michael Page with its first band of 3--5 years set at the point 2--3. Marked G where the guide has the title, E where a neighbouring title is used.
- Spain: the agreement for advertising firms (`es-pub`) is signed by the association of communication consultancies too; used for the public relations officer.
- PAUSE checked before every career: absent.

## Ready for career 26, media planner

- `bizapay:es-lhh-mp` (G) or `es-pub` level 5 (A), `br-*` if the guide has mídia, `uk-3554`, ST0644 media branch and occupational map OCC0644B, IPA role pages (ipa.co.uk, "the right role for you"), RNCP41540 (media planner named at entry), India: BECIL notice for a "Media Planner cum Liaison officer", Rs 70,000 a month, diploma in mass communications and 3--5 years (https://becil.com/uploads/topics/17194907787113.pdf, 2024).
- `bizart:sa-adm-second` reserves the internal communication specialist for Saudis (career 32).


## Stint 3, 2026-12-23: repairs, hosts, gaps

- Repairs: brand manager without unilever.com; India on a specialist's pay in employee relations, recruiter, training, compensation; chapter titles in sentence case, labels in lower case; the pay line of "At a glance" corrected in seven careers (chief people officer, content marketer, CRM manager, digital marketing specialist, internal communications manager, marketing executive, SEO specialist): the line was wrong, the table right.
- On hold by ruling: the copies of the Michael Page PDF guides and the LHH Spain guide 2026 (both stand behind an e-mail form). No cell or sentence of careers 26--39 rests on them.
  Careers of 10A that cite the Michael Page India copy (`bizapay:in-mp-*`): executive assistant, office manager, HR manager, HR business partner, talent acquisition manager, employee relations specialist, chief people officer, marketing executive, digital marketing specialist, social media manager, brand manager, market research analyst, public relations officer, advertising account executive.
  Careers of 10A that cite the LHH Spain guide (`bizapay:es-lhh-*`): recruiter, HR manager, training and development officer, compensation and benefits analyst, HR business partner, talent acquisition manager, employee relations specialist, learning experience designer, chief people officer, marketing executive, digital marketing specialist, social media manager, brand manager.
- India stays far to the right in the pay chart, with matching titles: HR business partner, talent acquisition manager, chief people officer, brand manager; at 5 and 10 years marketing executive, digital marketing specialist, social media manager, public relations officer. All of these rest on the Michael Page copy.
- Extra pay searches for brand manager, market research analyst and advertising account executive found nothing better than the present cells.
- Open and used, last careers: magnet.me, youngcapital.nl, recruiting.paylocity.com, myjobscotland.gov.uk, governmentjobs.com, brea.ca.gov, ibbi.gov.in, jdih.kemenkeu.go.id, normasbrasil.com.br, cidj.com, nlmc.dpe.gov.in, careers.coventry.gov.uk, jobsearch.hertfordshire.gov.uk, job-boards.greenhouse.io, selectleaders.com, gov.uk, service-public.gouv.fr.
- Closed by robots.txt, not read: hr.breathehr.com, web.gencat.cat, jdih.kemendag.go.id, cnmc.es, nbccindia.in.
- Refused, empty, gone or unreachable, not used: taqeem.gov.sa (blocks automated reading: the Saudi rules for valuers are missing), werkzoeken.nl, horsham.gov.uk, apec.fr/tous-nos-metiers, idahoworks.gov (403), nhai.gov.in, talcb.texas.gov, trec.texas.gov, careers-slco.icims.com, careers-virginiahousing.icims.com, careers-haart.icims.com, findajob.dwp.gov.uk, jobs.service.gov.uk, jobdescriptions.bernco.gov, lgjobs.com, rlda.indianrailways.gov.in, the property authorities of most Indian states, indiacode.nic.in, mohua.gov.in, jdihn.go.id, peraturan.go.id, peraturan.bpk.go.id, navimumbai.icai.org (TLS), vbo.nl (expired certificate), nvm.nl, cci.fr, loker.id, naukrigulf.com, paylab.com, glints.com, gpa.gov.uk (post closed), appraiser.ne.gov (404), candidat.francetravail.fr (two offers gone), jobs.manchester.gov.uk, opportunities.hackney.gov.uk, myrecruitment.southandvale.gov.uk, jobs.haringey.gov.uk, jobs.buckinghamshire.gov.uk (all gone).
- Not opened: the "Result" files of nlmc.dpe.gov.in (they name candidates).
- Search snippets that name figures of aggregators (jooble, indeed, ziprecruiter, payscale, travail-industrie, jobicy) were not used.
- Placing: advertisements that state a number of years are set at that point and marked E (asset manager NL, IN, US; valuer NL). The same INE trio for Spain in CRM, product marketing and internal communications.
- Gaps: no official text on a certificate for Indonesian brokers; no pay by years for product marketing managers and property developers (40 estimated cells each); Portugal and Saudi Arabia rest on guides without years or of neighbouring posts; American developers stand on the wages of construction managers.
- For half 10B: WR.nl has an open salary guide by years (account manager, a month: 0--1 year 3,400--4,500; 2 years 3,650--4,800; 3--4 years 4,100--5,400; 5--7 years 4,650--6,150; 8 and more 5,400--6,850). Check its robots.txt and terms first.

## Stint 4, 2026-12-23: repair of the weakest pay

- Netherlands: dated private notices that print a pay range and a number of years (magnet.me, single vacancy pages; academictransfer.com, by the exception of the run file) are G at the point of their years; without years they are E.
- France: official pay by class of occupation and age (INSEE, BTS 2023, `bizapay:fr-37*`), ages 23--26, 27--30, 31--34 and 35--38 for the four points. An open last band is given at its lower end, marked O, and the measure box says that it has no upper end.
- Brazil: in the BR-EMPREGOS guide the point of 5 years is the band "pleno", as in the shared rule of Book 10 (18 tables changed).
- India, "the right rank". The chart is in purchasing-power dollars, about 20 rupees each, so a guide's class for 15 years and more stands far to the right. Decisions:
  - marketing executive, social media manager, public relations officer: the guide is out of the table; contracts of public institutes and E on them.
  - digital marketing specialist, market research analyst, advertising account executive: the guide's classes of 3--5 and 5--10 years only; later classes may hold managers.
  - brand manager: the class of 5--10 years stands for all later points.
  - HR business partner, talent acquisition manager: E on the survey of the pay of HR staff (`bizapay:in-keka`); the guide stays in the pay paragraph only.
  - chief people officer: guide kept. It is for heads of HR in large firms, the same rank as elsewhere, and the survey's median of 12.5 million rupees supports it. India stays far to the right there.
- No new cell or sentence rests on the Michael Page or LHH Spain guides; cells were moved between classes already in the ledger or taken out.
- magnet.me: its robots.txt closes `/nl-NL/*query=*`. `tools/robots_ok.py` answered OPEN for such an address, because it does not read wildcards. One listing page was fetched that way by mistake, deleted, and nothing of it used. For the coordinator: let the tool read `*` and `$` in rules.
- Not reachable: alimco.in, vacancies.lboro.ac.uk (time-out).
- Helpers of this stint: `scripts/ladd.py` (ledger rows), `payc.py` (cells of one country), `fix4.py` (paragraphs), `numrows.py` (number_check blocks beside their ledger rows), `look.sh` (page pictures).
