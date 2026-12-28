# Book 13, half A, notes --- Arts and Design (writer's log)

## How the careers are made (stint 1)

`sources/notes/book13a-research/specs/cNN.py` holds the ledger rows and pay cells of career NN, `cNN.txt` the text in a compact form;
`scripts/mk.py` writes the ledger and the pay CSV, `scripts/tex.py` the profile, the people file and the image prompt (and warns when an
amount in the text is in no ledger), `scripts/go.sh NN slug` does all of it, builds the chapter and makes page montages, `scripts/prog.py slug
pages rows ecells` updates PROGRESS and the group file. Copy both folders to the scratch folder (`careers/`, `scripts/`, `dl/`, `pages/`) and
correct the paths at the top. Career 1 has no `.txt` (written by hand): edit its .tex. To change a later career, edit the spec and rerun, not the .tex.
`shared.py` rewrites the two shared ledgers. `src.sh prospects ncs onet` prints the three job pages compactly.

## Scale library (Step 0)

All in `sources/ledger/study-13a-pay.md` (artapay) and `study-13a-schools.md` (artasch). Presets in `mk.py`:
- fr: INSEE bands by age, PCS 382B (architects), 465A (graphic, fashion, decoration designers), 465B (show technicians), 353C, 354A, 351A.
- nl: architects' offices (`nl-cao-*`), museums (`nl-mus`, groups 7--11), theatre and dance (`artbpay:nl-td`, scale VI names light, sound, set designers),
  broadcasters (`artbpay:nl-omr`), CBS hourly pay by occupation (`nl-0221`, `nl-021`).
- es: engineering and technical offices `es()` levels 1 and 2 with seniority; advertising (`es-pub`); audiovisual (`artbpay:es-av`, `es-cine`).
- pt: `ptts` (public degree career), `ptav` / `ptavE` (shops and services of Aveiro, names designers, jeweller, model), charities (architect), jewellery, bookbinding.
- br: `brE` federal universities class E (names architect, scenographer, costume designer, industrial designer, visual programmer, restorer), class C
  (piano tuner, bookbinder, glass worker), SP Urbanismo.
- in: `ind(6|7|10)`, IGNCA contract for graphic designers. id: `idmin` (Jakarta minimum with seniority), `idpns` (civil service).
- sa: `saeng` (state engineering scale), `sag(7)` general scale; Bespoke Riyadh packages for the text. us: BLS / My Next Move. uk: `uk()` ASHE percentiles.

## Hosts checked (robots.txt, terms)

Used: prospects.ac.uk, nationalcareers.service.gov.uk, onetonline.org, mynextmove.org, ncarb.org, bespokecareers.com (recruiter's guide, terms read),
ensatt.fr, eup.fr, ecole-paysage.fr, chlorofil.fr, dossier.parcoursup.fr, museumvereniging.nl, cept.ac.in, coa.gov.in, iai.or.id, ipb.ac.id, berklee.edu,
finearts.tcu.edu, cld.global, sciencecentres.org.uk, pa.gov, culture.gouv.fr, boe.es, archinfo.sk (copy of the ACE study).
Closed by robots.txt: architecture.com (RIBA), nces.ed.gov, ordemdosarquitectos.org, rmo.nl, gulftalent, indeed, levels.fyi, sikarsa.um.ac.id.
Refused (403) or empty: screenskills.com, usa829.org, caubr.gov.br, saudieng.sa, peraturan.bpk.go.id, bps.go.id, ucl.ac.uk, nsd.gov.in (empty), sine.com.br, jobstreet, jooble.
Certificate error, not bypassed: fuvest.br, admissions.nid.edu, op.nysed.gov, dda.gov.in. No answer: dges.gov.pt, pnu.edu.sa, peraturan.go.id, admisi.ipb.ac.id, apere.org.
Not used, terms: payscale, wageindicator. Not used, blog: Get Into Theatre.

## Searches done, sources refused, gaps

- Portuguese entry marks (dges.gov.pt gives no answer): only the polytechnic of Castelo Branco publishes its own.
- Indonesia and Saudi Arabia: no published pay of any design job; the cells are the Jakarta minimum with seniority, or a state scale.
- NATA (India): brochure 2026 read; no number of candidates published there.
- CPWD deputy architect (UPSC advertisements): old PDFs answer 404; level 10 stays an estimate.
- Museum agreement 2026-27 publishes the scales, not the group of each post (handbook of the association, not public): group 9 for an exhibition designer is assumed.

## Datasets that would fill a gap (never fetched)

- SAKERNAS microdata or pay by occupation, BPS Indonesia (bps.go.id, 403, terms unread): pay of design occupations. Would need the user's yes.

## Stint 1, careers 8--22: additions

- New pay rows (artapay): French animation agreement from 1 October 2026 (`fr-an-*`, monthly minimums by post; `fr-an-model` is the 3D modeller, `fr-an-dir`
  the art director), Los Angeles animation union scale (`us-tag-*`, weekly; `us-tag-cgi` computer modellers), French artist-authors 2023 (`fr-aa-*`: number, age,
  share of women, share without income, mean, median, for illustrators, comic artists, painters, sculptors, ceramicists, writers...: careers 28, 35, 37--40),
  SNJV survey of 50 French game companies 2024 (`fr-snjv-3d`, `-gd`, `-ad`, `-eq`, `-edu`; medians by years of experience, kind G), Spanish game industry (`es-dev`).
- New school rows (artasch): Parcoursup 2026 of twenty-two DN MADE courses (`fr-*`: jewellery and metal, glass, furniture and book courses among them, for careers
  26--32), NIFT India (`in-nift-fd`, `in-nift-td`). `scripts/ps.py` prints the sheets that are downloaded in `dl/ps*`.
- Presets added to `mk.py`: `nlcbs`, `us2`, `ptavE`. `pdf.sh name url` checks robots, downloads and converts a PDF.
- 3D modeller (career 23): Prospects and NCS have no page. Sources at hand: SNJV `fr-snjv-3d` (p. 32: tasks, studies), `fr-an-model` (kind A, monthly),
  `us-tag-cgi`, O*NET 27-1014.00, ASHE `uk-2142`, Skills England st0902 (visual effects).
- UK entry pay of several guides lies under the legal minimum of a full-time year (24,780 GBP): the cell is then E, raised to the minimum, and the text says so.

Refused or closed since career 8: theaoi.com and gobelins.fr (robots CLOSED), screenskills.com (403), urssaf.fr (reset), careers.govt.nz (timeout),
emca.fr (no host), getintotheatre.org (page 404), Prospects pages for 3D modeller, motion graphics designer, visual effects artist (404), NCS pages for concept artist,
3D modeller, motion graphics designer (empty). bls.gov answers 403 to curl: only the shared BLS ledger of the main session is cited, no page read here.
snjv.org: robots open; the page of terms answers 404, the document itself has no reserve on automated use. dev.org.es: robots open, legal notice read, nothing on automated use.

Twins (tools/pay_twins.py 13): 24 pairs of careers are alike in 7 or more countries. The designers and screen artists share the same official groups, and Brazil,
India, Indonesia, Saudi Arabia and Portugal have one scale for all of them. Highest: fashion / textile designer 9 of 10 (only the UK differs; both are the same
official group in fr, nl, pt, us). A separate source for one of the pair would help more than any other research.

Overlaps in the list (nothing changed): game artist / 3D modeller / concept artist; motion graphics designer / animator; exhibition / set designer.

## Stint 2 (2026-12-23): repair of careers 1--11

- Pay and text of careers 1--11 redone (CORRECTION block). Specs and scripts now live in `sources/notes/book13a-research/` (`specs/`, `scripts/`); scratch only holds links to them.
  Per career: `specs/cNN.py` (sources, first rows), `specs/more/<slug>.py` (later rows), `specs/pay11.py` (pay), `specs/shared.py` (the two shared ledgers),
  `specs/nNN.txt` (the new text, written by hand), `specs/old/cNN.txt` (old text: only its tables and diagrams are reused). `scripts/one.sh NN slug` does ledger, pay, tex, build, checks, pages.
- After a power cut: `mkdir -p` the scratch folders `dl pages rec`, link `careers` to `specs` and `scripts` to `scripts`, `chmod +x scripts/*.sh`.
- Hays removed everywhere (ruling of 18:55): rows, cells and sentences. The Saudi UX and UI designer now rests on the Michael Page Saudi guide 2027, front-end developer
  (`artapay:sa-mp-fe`), times 0.8 (ratio of the two jobs in the Indonesian guide): kind E.
- New sources: numerando.com.br (wages at hiring from the Brazilian register Novo CAGED; terms read: personal, educational and professional use, no mass scraping, the
  government data are public domain, nothing on AI), kantorku.id (Indonesian pay guides by job), LHH Spain salary guide 2026, Michael Page France and Saudi Arabia (robots open),
  Portuguese BTE 23, 43 of 2026, Prasar Bharati, IGNCA, NIEPA, BECIL and CIIL notices (India), hrsd.gov.sa (wage threshold of the quota for marketing professions),
  ddat-capability-framework.service.gov.uk (interaction designer, user researcher), prospects.ac.uk and nationalcareers.service.gov.uk again.
- Refused or without answer: dda.gov.in, ncert.nic.in (certificate errors, not bypassed); bop.diba.cat, ba.gov.br, nationalmuseumindia.gov.in, irshad.hrdf.org.sa (timeout);
  seleksi.komdigi.go.id (403); binnenlandsbestuur.nl, vacancies of magnet.me, the real-estate page of Michael Page, spa.ac.in notice of January 2026, numerando pages under /cbo,
  Michael Page Saudi pages for digital and marketing (404 or 410); academictransfer.com (robots CLOSED); NCS has no page for urban designer.
- Searched without result: pay of interior designers in Indian public posts, of UX designers in India, of municipal architects in Spain; Saudi guides for graphic, exhibition, web and
  lighting designers; official Indonesian rates for designers.
- Weakest cells: Saudi Arabia (graphic designer: one official threshold raised by the British spread; web, lighting and illustration are ratios on top of it), Indonesia for lighting,
  web and illustration (ratios on one guide), Portugal for UX (state scale), France and the UK for the illustrator (pay of designers).
- Twins: 18 pairs alike in 7 or more countries (24 before), all of them among careers 12--22, which still have the pay and the text of stint 1.

## Stint 3 (2026-12-23): labels of careers 1--11, repair of careers 12--22

- **Labels.** The 77 cells of careers 1--11 marked R that were official percentiles placed on years by us are now E (CSV, method, estimate row, measure box).
- **Withdrawn sources.** SA-MP27 (michaelpage.ae, coordinator's message of 2026-12-23) asks for contact details before it shows its figures. The same gate stands on
  the French tables of the same firm (FR-MP, michaelpage.fr: "Deverrouillez l'acces complet", link sent by e-mail) and on the Spanish guide of LHH (ES-LHH: form,
  then a thank-you page with the PDF). All three were removed from this half, with everything computed from them:
  web designer FR (now INSEE group 465A by age), UX and UI designer FR (INSEE 388A by age), ES (advertising minimum, then INE means of professionals by age) and SA
  (software developers of a staffing firm, dev:sa-g-*, times 0.8), art director FR (INSEE 465A, then SNJV medians), motion graphics designer FR (INSEE 465A), ID and SA
  (British ratio 32500/32000). Other halves still cite michaelpage and LHH pages (see the report).
- **Checked for the same gate and kept:** Skillsearch reports 2025 and 2026 (public download link on its news pages; ordinary copyright clause, single figures only);
  kantorku.id (figures in the page); Bespoke Careers, Riyadh and London (tables open in the page; an e-mail is asked only for the calculator and the PDF).
- **Pay of 12--22** is in `specs/pay12.py`. Every occupation has its own basis, so `pay_twins.py 13` finds no pair: animation agreements (FR, US, ES), effects and games
  surveys (SNJV, Skillsearch), fashion and textile agreements (Parisian couture, MITT, Spanish textile industry, Portuguese clothing industry), theatre and film scales for costume,
  RTP and Indian public posts for motion graphics.
- **Weakest cells:** Saudi Arabia and Indonesia for all of 12--22 (graphic designers times a foreign ratio), Portugal for animator, effects artist, product designer and concept
  artist (level of the designers in the agreement of Aveiro), India for costume and textile designer, France 5 and 10 years for textile and motion designers (one official group for all designers).
- **robots.txt that did not answer (UNKNOWN):** ignca.gov.in (row artapay:in-ignca, careers 8 and 11) and www.ucm.es (cut-offs, rows es-ucm-dis and es-ucm-vj).
- **Refused or failed, not used:** She Drew That survey 2023 (permission by e-mail), investgame.net (robots), screenskills.com, scad.edu, ringling.edu, ntu.ac.uk, escapestudios.ac.uk,
  herts.ac.uk, arts.ac.uk (salary guide), amfi.nl, buas.nl, bedeo.cnam.fr, vestibular.fatec.sp.gov.br, bls.gov handbook pages (403); handlooms.nic.in, ipca.pt, admissions.nid.edu
  (certificate); dges.gov.pt, nationalcraftsmuseum.nic.in (timeout); nift.ac.in, dah.edu.sa, effatuniversity (404). Admission lists with names (Cnam-Enjmin) were not opened.
- **Scripts added** in `book13a-research/scripts/`: `show.sh NN slug prefix` (old rows and tables of a career), `src.sh`, `ot.sh` (reading copies of the careers pages), `rep.py NN` (exact single
  replacements in `nNN.txt`), `lab.sh` (regenerate without a build), `prog.py` (progress row). `addmore.py` OVERWRITES the rows of a career: give all rows in one call.
- **Careers 23 and 24, new sources:** cidj.com (robots open; terms: ordinary copyright and database clause, small parts may be used; own words and single figures only), todofp.es, rit.edu
  (robots.txt did not answer: UNKNOWN), francecompetences.fr, Parcoursup sheet 3717, juristique.org (minimum pay of IDCC 489; robots open, no gate), fnv.nl (agreement of the Dutch packaging
  companies, PDF), online-distance.ncsu.edu (counts of advertisements, Lightcast data: text only, no pay cell), esepac.com, fitnyc.edu. Not used: the job handbook of kartoflex.nl
  (robots closed; so the Dutch function group of a designer is our choice), its pay table (XLSX, not fetched), iip-in.com and gobelins.fr (robots closed), fiche-paie.fr for IDCC 489
  (older table and a sign-in window), reelcanada.ca, herts.ac.uk and buas.nl (403), numerando page of the packaging draughtspersons (404).
- **Pay of 23 and 24** stands in their own files `specs/c23.py` and `specs/c24.py` (new careers have no `old/cNN.txt` content: an empty file is needed there, and the route, map, tables,
  BIG5 and IMG lines are written in `nNN.txt`).

## Stint 4 (2026-12-23): careers 25 onward

- **Label of the French INSEE cells, a question.** The brief's rule (19:20) makes O the label of official figures by age; careers 1--24 carry E on the bands of groups 465A and 382B. In this stint
  I changed nine accepted careers to O by way of a shared preset and put them back the same evening (rows, E counts and labels as in PROGRESS). Accepted careers stay E until the main session decides;
  new careers take O only where the INSEE group names the job itself.
- **juristique.org stays**: robots open, legal notice and editorial charter read, an ordinary reproduction clause, nothing on AI or automated reading.
  In fact no new career uses O: all French bands of careers 25--35 are E too.
- **Pay found that really names the job (S, A, G or R):** Dutch agreement for piano tuners; Brazilian federal scale (class C tuner, bookbinder; class E restorer, `redator`); Delhi University
  binder and glass blower; Spanish agreements that name the luthier (wood industry of Madrid), handmade bookbinding and the `redactor` (graphic arts and publishing, BOE-A-2026-19751) and the
  conservator of the Prado (BOCM); Portuguese agreement of the goldsmiths; French scale of the `chefs de travaux d'art`; survey of the Institute of Conservation (United Kingdom).
- **Tattoo artist, Saudi Arabia: `none`.** Row `tattart:sa-ban`, rules of the ministry of municipalities (December 2024) for women's beauty salons: devices for tattooing and microblading are
  forbidden there. No rule for other places was found, so "the job does not exist here" rests on the salon rule alone.
- **Writer:** the pay table is for employed writers; authors' income comes from surveys and stands in the text: DEPS (France), Scam and SGDL 2025, Authors Guild 2023 (terms read, nothing on AI or
  automated reading), APE 2016 for the Letterenfonds, ACE 2019 (terms: ordinary copyright clause; single figures, own words). ALCS and Society of Authors pages: 404 and 403, not used.
- **Spanish diplomas of 2026:** RD 300/2026 (stringed instruments) and RD 1009/2026 (artistic bookbinding), both from boe.es.
- **Saudi Royal Institute of Traditional Arts:** trita.edu.sa no longer answers, its address is wrth.edu.sa.
- **robots.txt closed to us:** spmb.isi-ska.ac.id, cmog.org, furnituresociety.org, spa.gov.sa, doe.juntaex.es, writersworkshop.uiowa.edu, as.nyu.edu.
- **403:** lincolncollege.ac.uk, hellowork.com, arts.ac.uk, education.gouv.fr, ima.nl, ccp.edu, cdc.gov, bls.gov (career outlook), health.ny.gov, ucl.ac.uk, autodesk.com, writingseminars.jhu.edu,
  societyofauthors.org. Porsche Newsroom: terms not compatible, not used.
- **Certificate errors, not bypassed:** admissions.nid.edu, hauteecoledejoaillerie.com, vakschoolschoonhoven.nl, bucks.ac.uk, nmi.gov.in, ufmg.br/copeve, sahitya-akademi.gov.in.
- **Without answer or gone:** iigjdelhi.org, claycollege.org.uk, planitplus.net, handicrafts.gov.in, emesp.org.br, balady.gov.sa, peraturan.go.id, nationalmuseumindia.gov.in, lpt.moc.gov.sa,
  dges.gov.pt, ateneubarcelones.cat, pianotechnologyschool.com, belebilbao.com, dinkes.baliprov.go.id, nationalmuseuminstitute.ac.in, iihdelhi.in, eba.ufmg.br; bssg.org and the France Travail
  job explorer came back empty. hukumonline.com was read but not cited (terms not checked); pontotel.com.br asks for a company number, not used.
- **icon.org.uk** has no robots.txt and no terms page, only a privacy notice; its salary survey (four cells of the art conservator) is kept.
- **Weakest cells:** tattoo artist (36 E, pay of neighbouring beauty jobs or artists), automotive designer (38 E, product designers of the wider industry), luthier (36 E), Indonesia and Saudi Arabia
  everywhere (graphic designers times the American ratio), writer in Portugal, India and Indonesia (neighbouring jobs).
- **Scripts:** `addrow.py` (shared rows), `rd.sh` (long lines of a page), `sub.py NN` (`old => new` replacements), `specs/pay13.py` (presets of the craft and writing careers). `mk.py` wrote the
  `none` row one column short; mended. `num.sh` or `numx.py` without `</dev/null` can wait for input: always give it.
- **Links between careers:** a related career written later prints without a chapter number until the chapter is generated again (`lab.sh NN slug`). Done for careers 25--35. Still open in accepted
  careers: interior designer (furniture designer), exhibition designer (art conservator), illustrator (tattoo artist), game and effects artist (3D modeller); in 25--35 the sculptor, poet and comic
  artist, once those exist.
- **For career 36 onward:** rows ready: `artapay:us-lw-mod`, `artbpay:fr-mod-jobs`, `artapay:fr-aa-bd`, `fr-aa-sculp`, `fr-aa-peint`, `fr-aa-plast`, `artapay:nl-2651`, `artapay:br-cg-art`;
  pages read: O*NET of model, poet, fine artist; Prospects and careers-service pages of artist and gallery manager.

## Stint 5 (2026-12-23): careers 36--42, rulings, repairs, close

- **Careers 36--42** written, 7 pages each, every page looked at. All 42 are done.
- **Ruling 1 (INSEE bands by age):** `O` where the career is among the job titles INSEE lists for the occupational unit, `E` where it is not. All 42 tables, measure boxes and glance lines follow it.
- **Ruling 2 (tattoo artist, Saudi Arabia):** four `E` cells from the craft ratio of `mk.py` (`sar('craft',...)`); the text says that the rule covers women's beauty salons and that no rule for other places was found. The table has 40 `E` cells: nothing in it is a published figure for tattoo artists.
- **Ruling 3 (Scam/SGDL):** single figures with the source stay.
- **Rulings 4 and 5:** all chapters have 2,220 to 2,943 words, and weak blocks of at most 15 %. Last pages that held only the related list are gone. Plain names of careers of this half are `\cref`; the names that remain plain belong to half 13B or to other books.
- **Ruling 6 (number_check):** every flagged block of the half was read (`scripts/ncr.py`). No printed figure was wrong. Most flags were lengths of degrees in the route tables without a row that states them; `scripts/trlen.py` added the rows (new: `artasch:br-len`, `in-bdes`, `in-bfa`, `in-barch`, `pt-arch`). What is still flagged is spelled-out numbers, semesters or ECTS in the row, roundings (95.5 to 96), dates, and invented page or weight numbers of a working day. `gallman:fr-p1`, `scideg:uk-york` and `scideg:us-wisc` stand as witnesses for the usual length of a master's or bachelor's in their country, not for the subject.
- **ncsm.gov.in** (closed by robots.txt): source and rows removed, the cells that used them have other bases. `occth:br-13` (planalto.gov.br, barred) was replaced in this half by `artapay:br-13` (staff office of a federal university).

Refused or closed in this stint (do not try again):
- robots CLOSED: afm.dk, poetryfoundation.org, poetrysociety.org.uk, writersworkshop.uiowa.edu, scottishbooktrust.com, hannahberry.co.uk, letudiant.fr, zawya.com, npg.org.uk, publicart.slc.gov, royalacademy.org.uk, id.jobstreet.com, careeronestop.org, ebsco.com, ncsm.gov.in.
- 403: csi.cuny.edu, orca.cardiff.ac.uk, chicago.gov, nationalpoetrylibrary.org.uk, loc.gov, dundee.ac.uk, create.ac.uk, usmint.gov, nga.gov, pafa.org, nyaa.edu, vancouver.ca, americansforthearts.org, newswire.ca, umass.edu, brandeis.edu, ucl.ac.uk/slade, gallery.sfsu.edu, academicjobs.com, madrid.es, mysarkarinaukri.com, themuse.com, lapada.org, rics.org; 429 foam.org; captcha alumnijobs.cofc.edu.
- certificate error: schrijverscentrale.nl, etatsgenerauxbd.org, amu.ac.in; no answer: fashion.moc.gov.sa, dges.gov.pt, univ-poitiers.fr, senimurni.isi.ac.id, conhecimento.pt, bop.diba.cat, asichennai.gov.in, portal.mec.gov.br; tst.jus.br answers 202 and was not read.

Weakest estimates: comic artist in India, Indonesia and Saudi Arabia (ratio); sculptor and painter in Portugal (pottery agreement); sculptor in the Netherlands and the UK (stonemason); painter in the UK (graphic designers); gallery manager in the Netherlands (museum agreement), Portugal (shops), India, Indonesia and Saudi Arabia; art dealer in the Netherlands (managers in trade), Portugal (shops), Brazil and the US (valuers), India, Indonesia and Saudi Arabia (British ratio 1.08); tattoo artist, all 40.
