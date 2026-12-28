# Book 13, half B, notes --- Arts and Design (writer's log)

## Scale library (Step 0)

Ledgers: `study-13b-pay.md` (artbpay, 97 rows), `study-13b-schools.md` (artbsch, 37 rows). Texts of the pages: scratch only.
- FR: IDCC 3252 annex 1 (monthly minimum by level, +3 % after 3 years, +8 % after 8) is the best source for technicians of image, sound, light, make-up; film weeks in `fr-cine` (never x 52: work by the project). INSEE bands: 465B (technicians) 23 20-21,999; 27 28-29,999; 31/35/39 30-34,999; 43/47 35-39,999. 465C photographers all ages 30-34,999. 353C artistic executives 27/31/35 40-49,999; 39+ 50,000 and more. 353B programming and production heads 31 40-49,999, 35 50,000+. 354A visual artists all 40-49,999. 354B musicians all 50,000+. 354F circus/variety all 35-39,999. 354G art teachers 35 30-34,999; 39 28-29,999; 43 30-34,999; 47/51 35-39,999; all 35-39,999. 352A journalists 27 35-39,999; 31/35 40-49,999; 39+ 50,000+. 637C show workers 27 28-29,999; 31/35 30-34,999.
- NL: Omroep agreement scales; Toneel en Dans scales; Kunsteducatie 2026/27 (https://zoek.officielebekendmakingen.nl/stcrt-2026-21732.pdf, salary table near line 1684 of the text) for instrument teachers; Podia annexes (https://vscd.nl/files/Bijlagen-Cao-Nederlandse-Podia-2025-2026.pdf) for venue technicians, not read yet; orchestras: agreement text not found (stcrt-2025-6398 is only the notice). CBS 2025 hourly p25/median/p75: 021 authors and artists 24.5/31.4/39.3; 022 artistic specialists 19.8/26.2/34.4.
- ES: audiovisual technicians 2026 (artbpay:es-*); photographic industry BOE-A-2022-13219 (levels 3 aerial, 5 photographer: the line "Nivel salarial N" stands above its jobs, 2025); venues and nightclubs BOE-A-2026-10862 (tables 2026, for DJs and technicians, not read yet).
- PT: RTP levels, amounts of 2022 (later tables are unreadable pictures). Public scale scipay:pt-ts, pt-at.
- BR: federal universities' levels C, D, E 2026 (artbpay:br-tae). SINDCINE 2026/27 agreement (scan): https://www.sindcine.com.br/Store/Arquivos/cct-2026-2027.pdf; SATED/RJ 2026/27 theatre technicians (monthly 44 h): light and sound operator 5,240.76; sound/light technician 5,939.49; make-up 3,493.71; stage director (diretor de cena) and electrician 5,141.86; production director 10,797.31; contrarregra 3,493.71; https://www.satedrj.org.br/wp-content/uploads/2026/09/Convencao-Coletiva-de-Trabalho-2026-2027_Artistas-e-Tecnicos-em-Espetaculos-de-Diversoes_registrada.pdf
- IN: Doordarshan casual assignments; anchors 80,000-120,000 a month (March 2026, 8 years); PIB photographic cadre levels; pay matrix scipay:in-l*.
- ID, SA: nothing official found: civil-service scales as a stand-in.
- US: `bls:` rows. UK: ASHE 3417, 3416, 3412, 1255; ages of SOC 34.

## Hosts checked (robots.txt, terms)

lawinsider.com and travail-industrie.com: terms forbid automated use, nothing cited. gobelins.fr, the-aop.org: robots.txt closed. prospects.ac.uk, nationalcareers.service.gov.uk, onetonline.org, mynextmove.org, kvk.nl, catalogus.boekman.nl, boe.es, ens-louis-lumiere.fr, femis.fr, intercariforef.org, prasarbharati.gov.in, static.pib.gov.in, ifrs.edu.br, nfts.co.uk, cinema.usc.edu, rit.edu, kabk.nl, drh.tecnico.ulisboa.pt: open. ftii.ac.in: robots.txt missing, pages served normally.

## Searches done, sources refused, gaps

403: screenskills.com, ccs.ufpel.edu.br. Time out: dges.gov.pt, planitplus.net, ufrgs. Connection refused: pmb.isi.ac.id. Certificate errors (never -k): fuvest.br, admissions.nid.edu. 404: effatuniversity.edu.sa programme pages. ESTC result lists name individuals: closed at once, deleted from scratch.
bieb.knab.nl (a bank's pay page): not used, the terms were not read.

**Added after career 4 (all 2026-12-23).**
- Refused or closed by robots.txt: afcinema.com, icg600.com, ecam.es, bbc.co.uk, juilliard.edu, imsis-djpu.dephub.go.id. 403: writersguild.org.uk, the drone pages of
  ecologie.gouv.fr, the root of recruitment.nsd.gov.in (the notice page is served). Page empty or unreadable: scenaristes.org, candidat.francetravail.fr, resad.com, home page of nsd.gov.in.
- Certificate errors (never -k): ceesp.sp.gov.br, digitalsky.dgca.gov.in. Time out: gaca.gov.sa, iitk.ac.in, cnsad.psl.eu, www.bocm.es (the Madrid tables for actors, BOCM-20260307-2, and
  for venue staff, BOCM-20260613-5, stay unread). Reset: gov.br/anac. Does not resolve: www.actores.org.es. 404: the stage-manager page of prospects.ac.uk, the podium pages of kiesmbo.nl.
- robots.txt itself answers 403 (page served): ftii.ac.in (7 rows), legis.senado.leg.br (1 row). `robots_ok.py --ledger` on all 17 ledgers of the half: these UNKNOWN, no CLOSED.
- Terms read: wga.org, bectu.org.uk (union rates, no ban on reading or on AI); numerando.com.br (public CAGED data; harvesting in harmful volume is forbidden, no AI ban; one page a job was opened).
- New sources: Syndeac grids (subsidised theatres: actors, dancers, circus, singers, musicians, non-artistic posts), agreement of the private theatres CCNSVP annexes 1--3 (synptac-cgt; annexes 4--5
  unread), SOLT/UK Theatre/Equity/MU rate sheets, LORT and SDC minimums, notices of the National School of Drama, National Theatre vacancies, Stage Management Association. All are rows of
  `study-13b-pay.md`: grep `fr-sub fr-dra fr-cir fr-lyr fr-mus fr-prv fr-prv-act fr-prv-song fr-cab uk-eq-* uk-mu us-lort us-sdc in-nsd-*` before any search for careers 16--35.

## Repair pipeline (after the correction of 2026-12-23, 18:00)

The prose of careers 1--15 was rewritten outside the chapter files and put back by script; the tables, figures and people charts were kept. Copies:
`sources/notes/book13b-research/repair_text/<slug>.txt` (the text, one line `Head | text @ ledger ids` a paragraph) and `.../repair_scripts/`:
`apply.py` (text into the chapter), `fix.sh <slug> [group]` (apply, build, page views, colour check), `setpay.py` (one country of the pay table), `rmrow.py` (delete an unused own ledger row),
`rows.py` (print own rows and pay), `add.py` (append paragraphs), `career.py`, `tex.py` (first generator of a chapter). They hold paths of the scratch folder: change them before use.
Later small changes go straight into the `.tex`.

- `c14.py`/`c15.py` show how a new chapter is generated, but **their text is the old joking style: do not copy it**. Take the shape of `repair_text/lighting-technician.txt`.

## Plan for the next careers

- **16 stage manager.** Pay: FR `fr-prv` deputy stage manager 2,027.83 (A), stage manager 2,405.49 at 2--3 and 5; NL `nl-td` scale V 2,897; 3,075--3,164; 3,342 (A), first stage manager VII 3,877 (E);
  ES `es-venue` assistant 1,554.32 then regidor 2,020.61, x 14; PT scipay:pt-ts; BR `br-cg-stage` 2,087; 3,000; 3,812 and Rio 5,141.86; IN 35,000; 61,240; 75,000 (`in-nsd-brm`);
  US O*NET 27-2012 as a stand-in, `us-lort` in the text; UK careers service 25,000--48,000, `uk-eq-solt` in the text. Pages: nationalcareers.service.gov.uk (stage manager), stagemanagementassociation.co.uk.
- **17--35.** Own rates exist for makeup artist (`fr-prv`, `es-av`, `br-cg-mua`), actor and dancer (`fr-dra`, `uk-eq-*`, `us-lort`, `nl-td`, `in-nsd-rep`), circus (`fr-cir`), singer and opera singer
  (`fr-lyr`, `fr-prv-song`, `uk-eq-cho`), orchestral musician (`fr-mus`), musician (`uk-mu`, `br-cg-mus`), conductor (`br-cg-cond`), theatre director (`uk-eq-dir`, `us-sdc`, `nl-td`), DJ (`es-venue`),
  live sound engineer (`fr-prv-song`, `uk-live`), instrument teacher (Kunsteducatie agreement, above).

## Weakest estimates so far

- Talent agent, 38 of 40 cells: no agreement or public scale names the post in any of the ten countries. Screenwriter 34 and cinematographer 32: paid by the script or week, no yearly figure is published.
- Indonesia and Saudi Arabia: always the civil-service scale. United States and United Kingdom: percentiles of the national survey read as years of experience.
- `pay_twins`: no pair at seven countries in this half.

## Datasets that would fill a gap (never fetched)

None proposed so far.

# Stint 2 (2026-12-23, careers 16--25)

**Generator.** Careers 16--25 are written by `c16.py`--`c25.py` with `career.py` (ledger, pay CSV) and `tex.py` (chapter): copies in `book13b-research/new_scripts/` (paths of the scratch folder
inside; best models `c23.py`, `c24.py`, `c25.py`). `python3 c25.py nosh` rewrites ledger, CSV and chapter; without `nosh` the shared rows are added a second time (it stops).
At most four columns in a route figure. An apostrophe inside a quoted string: use a double-quoted Python string. `prog.py <slug> <pages> 'career NN, slug'` updates PROGRESS.

**Refused or closed in this stint.** robots CLOSED: wcu.edu, rambertschool.org.uk, cnsmd-lyon.fr, noc.esdc.gc.ca, comvest.unicamp.br, minnesotaorchestra.org, ceice.gva.es, creativescotland.com.
403: screenskills.com, theatre.fsu.edu, dance.fsu.edu, bls.gov, ucas.com, artcena.fr, masongross.rutgers.edu, opera.toulouse.fr, curitiba.pr.gov.br, ism.org, apo.org.au, jobs.service.gov.uk, sagaftra.org
(not used). Captcha: borm.es. 418: omroepmuziek.nl. No answer: balletnacional.mcu.es, portal.ifrj.edu.br, bop.diba.cat, upculture.up.nic.in, arunachalpradesh.gov.in, joinindiannavy.gov.in.
404 or expired: careerpilot.org.uk (410), gov.br/funarte notices, vacancies of ulsterorchestra.org.uk, liverpoolphil.com, halle.co.uk. Aggregators not used: emploi-collectivites.fr, jobpublic.fr,
qconcursos.com, concursosnobrasil.com.

**E-mail gates** (rule of 2026-12-23): the hosts of this half were checked by a search of the saved texts for gate wording and by opening the Bectu pages: no figure behind a form or login. The
Bectu cards are linked with an open "Download" from bectu.org.uk/ratecards and union.bectu.org.uk/resource/.

**New open hosts** (robots checked, read): juristique.org (French civil-service grids), agirhe-concours.fr (brochures of the territorial competitions), caogemeenten.nl (arts teachers, chapter 14; the
pay tables are pictures), zoek.officielebekendmakingen.nl, educacioncyl.ugt-sp.es (Spanish teachers by corps, conservatoire teachers included), cdnbbsr.s3waas.gov.in (KVS notice), icac.org.br,
palcoparana.pr.gov.br, theatromunicipal.org.br, bilbaorkestra.eus, rossevilla.es, metropolitana.pt, soimumbai.com, bsomusic.org, orsymphony.org, musiciansunion.org.uk, musicalartists.org,
teaching-vacancies.service.gov.uk, codarts.nl, koncon.nl, atd.ahk.nl, esmae.ipp.pt, music.indiana.edu, polesup93.fr, pspbb.fr, fedec.eu, cnac.fr, nieuwgeneco.nl, fondspodiumkunsten.nl, composition.org.

## Career 26, composer: research done, not written

Texts in `book13b-research/composer/`.
- **Netherlands**: fee table of Nieuw Geneco of 1 July 2026 (`gentab.txt`, https://nieuwgeneco.nl/wp-content/uploads/2026/08/honorariumtabel-Nieuw-Geneco-Per-1-juli-2026-NL.pdf; explained in
  `geneco.txt`, https://www.nieuwgeneco.nl/honorariumtabel-compositieopdracht): by length, number of parts and difficulty, e.g. orchestra 11--20 minutes, high, 17,750. The fund requires such fees
  (`fpkcomp.txt`, https://fondspodiumkunsten.nl/en/subsidies/commission-for-composition-or-libretto; 275,000 a round in 2027). Shared row `artbpay:nl-jazz` source, chapter 6: 49.07 an hour as a calculation.
- **France**: observatory of the artist-authors, data 2023 (source FR-DEPS-OBS23 of `study-13b-pay.md`; `aa23-extracts.txt`): composers, arrangers and lyricists 65,560 people (19 % of all), women 2,630 and men
  5,373 a year on average (women 51 % lower), by age 15--24 2,755; 25--34 5,214; 35--44 4,730; 45--54 5,266; 55--64 4,340; 65 and over 5,726. These are royalties and fees, not a full-time wage: text, not cells.
- **United States**: O*NET 27-2041.00 tasks (`on-mdir.txt`), wages of music directors and composers 2025: 39,880; 53,110; 73,710; 104,090; 165,760 a year (`lw-mdir.txt`), E by the ruling on percentiles.
  Berklee, composer for video games (`ber3.txt`, https://www.berklee.edu/careers/roles/composer-video-games): 500 to 2,500 dollars a minute; not yet read: https://www.berklee.edu/careers/roles/composer-film,
  https://www.berklee.edu/career-pathways/composer-television, .../orchestrator-film-and-tv. Canada, `clc26.txt`: 525 to 1,050 Canadian dollars a minute (2026).
- **India**: Prasar Bharati scale, items 27 and 28 (`pbam-27-29.txt`; source row in `study-13b-pay.md`): theme songs 1,00,000; special songs 15,000; music programmes 1,500 a composition; arranger 25,000 live, 15,000 studio.
- **Brazil**: Festival Tinta Fresca 2027 of the Filarmônica de Minas Gerais (`tinta27.txt`, https://filarmonica.art.br/wp-content/uploads/2026/08/Edital-Tinta-Fresca-2027-1.pdf): work of 10--15 minutes, up to four
  finalists, the winner gets a commission. CAGED page for the occupation (numerando.com.br/salarios/...) not yet opened.
- **Portugal**: SPA/Antena 2 prize, 1,500 euros (https://www.spautores.pt/wp-content/uploads/2025/12/Premio_ComposicaoSPAntena2_15aEdicao.pdf, seen in a search, not opened). **Spain**: SGAE young composers
  (canal.ugr.es PDF of 2025), Valencia band contest (valencia.es/documents/d/guest/202607-1), not read. **United Kingdom**: music creators' earnings report
  (assets.publishing.service.gov.uk/media/614c760fd3bf7f719095b5ad/music-creators-earnings-report.pdf), MU composer pages: not read; Prospects and the careers service have no page for the composer.
- Schools: `artbsch:es-rd631` (composition as a speciality), `nl-cod-cl`, `us-iu-mus`, `uk-gs-mus`, `br-ufrgs-m`, `pt-esmae-*`.
- Risk: no yearly pay is published for a composer in most countries; expect 28 or more E cells unless a salaried post (house composer, games studio) is found.

**For the later careers.** Conductor and musical director: `lw-mdir.txt`, `on-mdir.txt`, `br-cg-cond`, `nl-ork`. Theatre director: `uk-eq-dir`, `us-sdc`, `nl-td`. DJ: `es-venue`. Live sound: `fr-prv-song`, `uk-live`.

## Weakest estimates of stint 2

- Circus artist 28 E: only France, Spain and the United Kingdom have an agreement. Stage manager and makeup artist 22, choreographer 21, singer and musician 20.
- Singer, Netherlands: read from the orchestra scale. Orchestral musician, India: contract posts of public institutes near the job. Musician, Brazil: CAGED percentiles below a full-time wage at the start.
- Instrument teacher, Portugal: the scale of state school teachers in general; Saudi Arabia: the same scale assumed; United Kingdom: scale of unqualified teachers from its second point, because the first (23,732) is
  below the legal full-time year of the book.

## Stint 3 (careers 26--35), 2026-12-23

Scripts `c26.py`--`c35.py` and the tools of the scratch folder are in `book13b-research/new_scripts/`; texts of the reusable sources lie beside them (`npffun`, `npcao`: Dutch agreement of theatres and
concert halls; `svpfp`: French private live entertainment, September 2026; `mvtpdf`: small British venues; `emma1`: European music managers; `cnmdif`, `cnmfest`: French concerts and festivals).
To rebuild one chapter: `python3 cNN.py nosh && ./fin.sh <slug> stage-and-music` (paths of the scratch folder in `career.py` and `fin.sh` need a look first).

**Barred or refused, whole stint.** robots.txt closed to Claude's agents: vlex.pt, snepmusique.com, juilliard.edu, metopera.org, operaballet.nl, leforem.be, campus.ina.fr. Refused (403 or 418): ukmusic.org,
wp.ufpel.edu.br, emploi-collectivites.fr, chineke.org, artcena.fr, lamda.ac.uk, writersguild.org.uk, itc-arts.org, opera.toulouse.fr, omroepmuziek.nl, uc.pt, point-blank.com, ucas.com, gea.gov.sa, my.gov.sa,
bookmyshow.com. Unreachable: dges.gov.pt, findajob.dwp.gov.uk, musicmanagersforum.ca, ekhoscenes.org, rbo.org.uk (500). Read through no copy.
404 or empty: dgae.medu.pt and dramatico.inaem.gob.es PDFs, abo.org.uk, ssgopalganj.in, sskapurthala.com, nsd.gov.in diploma page, sacd.fr, sesisp.org.br, numerando.com.br DJ, comunidad.madrid and jcyl
FP PDFs, abtt.org.uk vacancies, kiesmbo.nl, cte.inaem.gob.es, inholland music management, college.berklee.edu, synptac-cgt.com permanents grid, gov.uk/entertainment-licence, kvk ondernemersplein events page;
careers service pages for theatre director and entertainment agent; Prospects pages for music manager, singer, dramaturg.

**New open hosts.** berklee.edu, fiche-paie.fr, cnm.fr, francecompetences.fr, mpg.org.uk, empregos.com.br, opera-orchestre-montpellier.fr, ntb.nl, rsno.org.uk, abcd.org.uk, rpo.org, pacificsymphony.org, rncm.ac.uk,
gamesoundcon.com, conservatoiredeparis.fr, unirio.br, ecole.tns.fr, estc.ipl.pt, uktheatre.org, dramatistsguild.com, centrenationaldulivre.fr, spautores.pt, operadeparis.fr, lesarts.com, musicalartists.org, ram.ac.uk, gsmd.ac.uk,
hsa.ie, hse.gov.uk, boe.es, todofp.es, jobs.nationaltheatre.org.uk, noorderpoort.nl, deltion.nl, ens-louis-lumiere.fr, emma.community, hermanbroodacademie.nl, uwl.ac.uk, bucks.ac.uk, bpifrance-creation.fr, vscd.nl,
salaristabel.nl, synptac-cgt.com, themmf.net, musicvenuetrust.com, apmusicales.com, entreprendre.service-public.gouv.fr, gov.uk. (themmf.net lists members by name on some pages: only the general text was used.)

**Weakest estimates.** Composer, playwright and artist manager have 40 E cells: no country publishes a yearly pay, the cells show salaried neighbours. Artist manager shares seven countries with talent agent (`pay_twins`).
DJ: sound posts in France and the Netherlands, announcers in Portugal, an evening fee times 3 to 4 evenings a week in the United Kingdom. Music producer: France (level assumed), India (arranger fee times 24 to 48).
Conductor: Netherlands and United Kingdom (three to five amateur groups assumed), Spain. Theatre director: France, Portugal. Opera singer: Netherlands, Portugal, Brazil; India from a state grant.
Live sound engineer: Portugal, Brazil, India, Indonesia, Saudi Arabia. Concert promoter: event staff of hotels in Portugal, legal minimum in India.

## Stint 4 (repair of the weakest pay), 2026-12-23

**Relabelled, on sources already in the ledgers.** Concert promoter France, three cells (posts named in the agreement; the career from post to post is our reading). Conductor Spain, three cells (Alicante, deputy director).
**Newly found.** DJ France (casino agreement) and Portugal (Madeira agreement); concert promoter Portugal (municipal theatre programmer, Marinha Grande); conductor France (scale of the conductors of army bands, entry);
opera singer Spain (group M3 of the state, posts of the national choir and the Teatro de la Zarzuela); live sound engineer Portugal (public theatre in Porto) and Brazil (federal post of sound technician).
The two opera-singer cells of the studio in Valencia (S) were replaced by the chorus post; the studio stays in the text.

**Income of the occupation, in the text only (no years of experience).** France: DEPS, authors' income 2023 (composer, playwright, stage director, choreographer; fees and royalties, never wages). United Kingdom: survey of 708 people
in music, income of 2019 (composer, music producer, opera singer); ALCS for playwrights. Europe: survey of music managers. Netherlands and Portugal: see `artbpay:oii-nlbr`, `artbpay:pt-indep`.

**Artist manager and talent agent.** Portugal now has its own basis. Six countries (es, br, in, id, sa, us) still rest on one basis, and both measure boxes say so.

**Corrected on the way.** Artist manager: 61 % are tours, not managers. Sound designer: RTP's level 23 is the sound designer (sonorizador), not the sound technician. Ledger references of several glance lines.

**Dropped.** themmf.net refuses Anthropic's crawler: its rows, sentences and the stored text were removed (it was in the list of open hosts of stint 3: do not use it).
**Refused.** Closed by robots.txt: tnsj.pt, operaballet.nl, recordoftheday.com. 403: jobs.army.mod.uk, artcena.fr, antena2.rtp.pt. No answer: jdih.menpan.go.id, peraturan.go.id, bo.sga.defense.gouv.fr. 404: Teatro Calderón Valladolid,
recruitment.nsd.gov.in/2025, Coral Lírico of São Paulo. Not usable: WZCC circular (scan without text), legisocial preview (scrambled text). French decisions on the pay of theatre directors name individuals: not used.
**New open hosts.** juristique.org, sae.fsc.ccoo.es, theatromunicipal.org.br, esmae.ipp.pt, unirio.br, boe.es.

**Weakest estimates left.** Composer, playwright, artist manager: all 40 cells. Indonesia and Saudi Arabia everywhere (civil-service scales). Conductor France and Spain after the start (steps assumed, bonuses left out), Netherlands and
United Kingdom (three to five amateur groups assumed). Opera singer Netherlands, Portugal (orchestra), Brazil (concert choir), India (state grant). Theatre director France and Portugal.
**Gaps to fill, never fetched.** Collective agreement of the Dutch National Opera chorus; pay of the chorus of the Teatro Nacional de São Carlos (OPART); official pay of the level-6 posts of the National School of Drama, Delhi.

**Texts and scripts** in `book13b-research/`: `ccoo-tab26`, `boe14911`, `chefs-musique26`, `tmsp-regente21`, `tmsp-coral22`, `esmae-som`, `unirio-d`, `unirio-e`; `new_scripts/led.py`, `sub.py`, `done.sh`, `done1.sh`, `sheet.sh`.

