# Book 12, half B, notes --- Humanities (writer's log)

## Scale library (Step 0)

Shared ledgers: `study-12b-pay.md` (`humbpay`: NL cao sociaal werk scales 5--12 and cao ggz 50--70, ES acción e intervención social 2026,
IB-Salut psychologists and social worker, PT IPSS levels, IN Delhi level 7, ID allowances, SA list, UK AfC 2026/27, FR psychologue hospitalier) and
`study-12b-schools.md` (`humbsch`: Parcoursup, Madrid cut-offs, U. Lisboa, Unesp, UI, UGM, Edinburgh, Cambridge for psychology AND sociology,
anthropology, archaeology, history, geography, politics, philosophy, linguistics, library, social work).
Already elsewhere: `scipay` (civil-service scales; `scipay:br-pcce` = class E of the federal universities = psychologist, social worker, librarian, archivist,
museologist...), `frpub`, `medphys:sa-health` (SA health scale; psychologist and hospital social worker are on it, `humbpay:sa-list`), `bls` rows for US.
Official tables to use first: FR INSEE PCS 311D psychologists, 343A guidance psychologists, 351A librarians/archivists/curators, 425A, 434A managers, 434B social
workers, 434C, 434D, 434E, 435A/B sociocultural, 342F/H; NL CBS 1021, 1022, 1041; ES INE CNO 28, 37; UK ASHE 2115, 2224--2229, 2461--2464, 2469, 3221--3224,
3229, 3572, 1232, 4135.
Helper scripts (scratch, may be lost): get.sh name url (robots check, curl with own name, text); multi.sh; ps.py for Parcoursup sheets.

## Hosts checked (robots.txt, terms)

CLOSED to Claude: bps.org.uk, sociaalwerk-werkt.nl, fcb.nl, careeronestop.org. 403 to a named reader: site.cfp.org.br, cfess.org.br, socialworkengland.org.uk (robots
refused), infocop.es by curl (served to WebFetch). peraturan.bpk.go.id/Details 403, /Download/ works. No answer: rehabcouncil.nic.in (its s3waas files work),
jdih.kemsos.go.id, peraturan.go.id, fuvest.br. OPEN: prospects, NCS, infocop (WebFetch), nip.nl, denederlandseggz.nl, onetonline, clearing-house.org.uk, hcpc-uk.org,
ordemdospsicologos.pt, rome.adem.etat.lu, francecompetences.fr, dossier.parcoursup.fr, ulisboa.pt/curso, simak.ui.ac.id.

## Searches done, sources refused, gaps

**Pay by experience, searched and not found (careers 1 to 12).** No official table by years of experience for self-employed psychologists,
psychotherapists or counsellors in any of the ten countries; the measure boxes say that private fees are not included. No Indonesian, Indian or
Saudi pay table for one speciality of psychology. American wages exist only for groups (see below).

**Seen only in a search summary, so not used.** France: 88 posts in the 2026 competition for justice psychologists. Portugal: DGRSP notice of 2024 with 90
posts. India: Sports Authority of India, psychologist at 105,000 INR (2022). US: 400 mentored hours for the CMPC. Brazil: pay of court psychologists of the
states (TJSP and others), found only on competition sites; the federal analyst scale (Lei 11.416 on www2.camara.leg.br) is used instead.

**Refused, closed or unreachable (nothing cited from them).**
- Closed by robots.txt: bps.org.uk, sociaalwerk-werkt.nl, fcb.nl, careeronestop.org, chooseandconnect.com, cnmc.es, konselingmahasiswa.undip.ac.id,
  rinogroep.nl, relate.org.uk, interior.gob.es.
- 403 or other refusal: site.cfp.org.br, cla.umn.edu, eps.edu.miami.edu, neu.org.uk, education.gouv.fr (HTML), local.gov.uk, peraturan.bpk.go.id, ucl.ac.uk,
  emploi-collectivites.fr, healthjobsuk.com, tse.jus.br, meuvademecumonline.com.br, jobs.ctbar.org, dspace.uii.ac.id, insep.fr (418), eurydice.eacea (429).
- Unreachable: rac.gov.in, drdo.gov.in, sma.kemdikbud.go.id, peraturan.go.id, educagob.educacionfpydeportes.gob.es, economia.df.gov.br (PDF),
  socialjustice.gov.in (PDF, 503), trf2.jus.br, trf3.jus.br, jfsp.jus.br, fuvest.br, medicalsciences.uohyd.ac.in, sportsauthorityofindia.gov.in.
- Served without text: diariodarepublica.pt; expired vacancies on jobs.justice.gov.uk, uksport.gov.uk and choisirleservicepublic.gouv.fr.
- ucm.es answered when read, and was unreachable at the ledger check of 2026-12-23. Four Indian government hosts (nii.res.in, dsssb.delhi.gov.in, fsl.delhi.gov.in, health.delhi.gov.in) refuse robots.txt itself (UNKNOWN)
  but serve the documents normally.
- academictransfer.com (campus psychologist, career 2) is the exception named in the brief.

- Second search (correction of 18:00): sportscotland.org.uk CLOSED; copmadrid.org gave only the site frame; insep.fr 418; isep.ipp.pt unreachable; expired or
  gone: randstad.nl (410), vacatures.ntvg.nl, the recruitee pages of mumc and ggzcentraal, bkn.go.id (PDF 404); werkenbij.kentalis.nl empty; uksport.gov.uk
  shows only its list of jobs.

**Equal pay rows, by country (computed from the pay files, careers by number).**
- France: 1, 2, 6 and 5, 9, 10, 11 share the public grade of psychologist (hospital and justice tables for the second group); 7, 8 the grade of assistant
  socio-educatif.
- Netherlands: 4, 10 share one public scale; 5, 6 function group 70 of the mental health and hospital grading (FWG). Spain: 1, 6, 7, 8, 11, 12 are group 1 of the
  social-intervention agreement, whose scope names counselling and addiction services; 5, 9 the clinical psychologist of the Balearic service.
- Portugal: 1, 6; 2, 4, 8, 10, 12 are tecnico superior (the general degree post); 5, 9, 11 tecnico superior de saude (hospital).
- Brazil: 1, 2, 3, 6, 7, 8, 12 are degree posts of the federal universities; 4, 5, 9, 11 the federal hospital group; 10 the courts of the Union.
- India: 1, 6, 9, 11; 2, 3; 4, 5 share a level of the central pay matrix. Indonesia: 1, 2, 10, 12 basic pay of a graduate; 5, 6, 9, 11 the clinical
  psychologist with allowance; 4 the personnel assessor with allowance.
- Saudi Arabia: 1, 2, 5, 6, 8, 9, 11 are the health specialists' scale; 4, 10, 12 the general scale.
- US: one BLS figure each for clinical and counseling (2, 9, 11), other psychologists (5, 10, 12) and mental health and addiction counselors (7, 8).
- UK: no equal rows.
- **One pair is alike in seven countries: clinical (9) and health psychologist (11), fr pt br in id sa us.** Published grades cover both: the French hospital
  psychologist, the Portuguese tecnico superior de saude, the Brazilian federal hospital group, the Indonesian and Saudi health posts have one grade for every
  psychologist of the service, and BLS counts clinical and counseling psychologists in one figure (health psychologists have none of their own).
  In India the level of the Delhi hospital psychologists is assumed for career 11 (E). es, nl and uk differ.

**Weakest estimates.** Sports psychologist (36 cells E: agreement for sport in France and the Netherlands with a group chosen by estimate, the social
agreement in Spain, state degree posts in pt, br, id, sa); occupational psychologist (24: state degree posts in nl, pt, in, sa); forensic psychologist (21: es, id, sa).
Indian rows of careers 7, 8 and 12 rest on one advertisement each. The four US cells of every career are percentiles.

**For later careers (research kept in `sources/notes/book12b-research/later.md`).**

## Datasets that would fill a gap (never fetched)

None proposed. The gaps above are of the kind that no known free dataset fills.

## Stint 2 (2026-12-23)
- **Sports psychologist, pay searched again**: no post with pay found for France (CREPS, INSEP, federations), the Netherlands (NOC*NSF, KNVB, Defence), Portugal,
  Indonesia (sports ministry decree 87/2024 lists psychologists, but jdih.kemenpora.go.id answers 403; regulation 13/2023 prints no amounts) and Saudi Arabia.
  Found: Brazil (SEME), India (BFI, SDAT), Catalonia (civil-service table), Portugal (Ordem). The CAR of Sant Cugat advertised one psychologist in November 2026,
  but the notice cannot be read (documents.dadesobertes.gencat.cat 404, cido.diba.cat times out).
- **Refused**: nationaleberoepengids.nl (its disclaimer forbids taking over any information); jobs.service.gov.uk (403); sportsauthorityofindia.gov.in, rj.gov.br (no answer);
  menpan.go.id (no answer); ejournal.kemensos.go.id and berkas.dpr.go.id (403); larioja.org (403); vilhena.ro.gov.br (403).
- `humbpay:es-cat-*`: Catalan civil servants 2026, a scale for any public post in Spain.

### Careers 13 to 22: hosts refused, silent or closed (not read, not cited)

- **France**: emploi-collectivites.fr, gendarmerie.interieur.gouv.fr, apec.fr (403); lajusticerecrute.fr and ville-levallois PDFs redirect; centre-inffo.fr no answer; offers of France Travail, Choisir le service public
  and the housing associations' exchange disappear when they expire (`les-hlm-recrutent.talent-soft.com` stays longer).
- **Netherlands**: magnet.me (404, 410), werkenbij.reclassering.nl, legerdesheils.nl, uwv.nl vacancy pages, binnenlandsbestuur, hogeschoolrotterdam PDF (404); werkenbijcoa.nl no answer; werkzoeken.nl (403); academictransfer.com CLOSED.
- **Spain**: ajuntament.barcelona.cat, sede.gva.es, juntaex.es CLOSED; comunidad.madrid PDFs, zaragozavivienda.es, uam.es, one ministry table (404); institucionpenitenciaria.es no answer; BOCM 20260303-77 not fetched.
- **Portugal**: seg-social.pt, pessoas2030.gov.pt, aima.gov.pt no answer; diariodarepublica.pt needs JavaScript (decree 187/2026 not read); dgrsp.justica.gov.pt error 517; iefp.pt and dge.mec.pt pages 404; no readable page of the OAS.
- **Brazil**: sap.sc.gov.br, sigmarh.com.br CLOSED; main.institutounifil.com.br, vilhena.ro.gov.br (403); dgp.seap.pa.gov.br, www.ba.gov.br, rj.gov.br no answer; trabalho.pr.gov.br, prefeitura.sp.gov.br PDFs, sicos.sc.gov.br no page;
  the CEMMIL notice (Mogi Guacu) exists only on mirrors.
- **India**: yas.gov.in, ncert.nic.in (certificate problem); mphc.gov.in, scps.assam.gov.in, dda.gov.in, dge.gov.in, dshm.delhi.gov.in, wcd.gujarat.gov.in, eparlib.sansad.in, socialwelfare.tripura.gov.in, edcilindia.co.in no answer;
  labour.gov.in and icsi.edu PDFs 404. Notices reprinted only on news or job sites were not used (Tele MANAS).
- **Indonesia**: peraturan.bpk.go.id, berkas.dpr.go.id, dpupkp.slemankab.go.id (403); jdih.malangkota.go.id, jdih.serangkota.go.id, jdih.kemenpppa.go.id, karier.untidar.ac.id CLOSED; peraturan.go.id, jdih.kemendesa.go.id,
  sitalakbajakun.tebingtinggikota no answer. The Jakarta recruitment of 2026 for victims' companions is only on an aggregator; the pay rule comes from Pergub 42/2018 and 7/2021.
- **Saudi Arabia**: hrdf.org.sa, my.gov.sa (403), irshad.hrdf.org.sa, goodstanding.scfhs.org.sa no answer.
- **United States**: bls.gov/ooh, edtech.com (403); statejobs.ny.gov, jobsgopublic, icims.com, jobs.sjsu.edu empty; worcesterma.gov, bostonhousing.org, uscourts.gov career pages, fresno, omh.ny.gov PDF, careers.universityhealth.com and several universities 404.
- **United Kingdom**: socialworkengland.org.uk, pcs.org.uk, jobs.service.gov.uk, brightnetwork, charityjob.co.uk (403); findajob.dwp.gov.uk empty; myscotlandjobs CLOSED; council offers expire (404, 410); gmb.org.uk PDF, thecdi.net 404.
- **International**: unhcr.org (captcha), untalent.org (403), unvacancies.org CLOSED, un.org salary pages 404.

### Points a reader should know

- **Glance lines corrected on the last day**: housing officer, employment adviser, careers adviser, social worker, family support worker and youth worker named the wrong lowest country at the start, and forensic psychologist
  (accepted in stint 1) named Brazil as the highest where the table has Britain and the United States. `glance.py` now compares both.
- **Employment adviser, France**: the point value of 5.01 EUR of the youth services comes from a legal commentary page (2023) beside the agreement of January 2024; no official page prints it.
- **Portuguese probation**: the table `humbpay:pt-dgrsp` is replaced by a new career of September 2026 whose decree could not be read, so the row is E.
- **Victim support, Britain**: the two posts in Glasgow pay far more than charities (24,570 to 25,077 GBP in Edinburgh); the text says so.
- **Weakest estimates**: the Saudi rows on grade 7 of the general scale (careers 13 to 15, 17 to 20, 22); Brazilian and Indian rows where the same fixed pay is kept for ten years (13, 20, 22); Indonesian graduate grades without
  allowances (14, 16, 18, 20); Spanish civil-service levels assumed for housing, employment and careers advisers.
- **Datasets**: none proposed, none fetched.

### Careers 23 to 33 (stint 3): hosts refused, silent or closed (not read, not cited)

- Careers 23 to 28: CLOSED bebee.com, scottishrefugeecouncil.org.uk, acheconcursos.com.br, resende.rj.gov.br, ncaer.org, dre.tretas.org; 403 or captcha impactpool.org, unhcr.org, jobleads.com, drimble.nl, civil-service-careers.gov.uk, careers.homeoffice.gov.uk, emploi-collectivites.fr, agenciadenoticias.ibge.gov.br, jobs.service.gov.uk, jobs.mitalent.org, bls.gov/ooh, state.gov; infojobs.net 405; no answer catalao.go.gov.br, ppid.kalteng.go.id, aima.gov.pt; findajob.dwp.gov.uk error page; terms against automated reading: uiuxjobsboard.com.
- centralstatejobs.in: terms forbid automated scripts: read twice, not used (careers 27, 28).
- archaeologyfieldwork.com: domain now serves casino advertising; not used.
- upsc.gov.in Advt-01-2026 PDF: gone (404); ansi.gov.in vacancy page 429.
- dre.tretas.org CLOSED; careercenter.asanet.org, sncs.fr, appliedanthro.org, tarta.ai, lensa.com 403; americananthro.org empty (202); sede.madrid.es 403; dduniversity.ac.in, tribal.gov.in no answer.
- ftp.ibge.gov.br Edital 03/2026 ENCE 1a retificacao: names of candidates, opened by a search, not used, text deleted; iipsindia notices signed by staff: names not taken
- career 30: legacy.rru.ac.in, nauss.edu.sa, dar.nauss.edu.sa, criminology.fisip.ui.ac.id no answer; rru.ac.in 429; sigarra.up.pt CLOSED; gendarmerie.interieur.gouv.fr 403; jobs.service.gov.uk 403; jobs.justice.gov.uk pages 404; documents.dadesobertes.gencat.cat 404; kcl.ac.uk 404; simula.pt (private list of contests) not opened. career 29: stats.gov.sa rejected, careers.stats.gov.sa no answer, gulftalent and jobs.undp.org CLOSED, formations.unistra.fr CLOSED, ined.fr 503, kkbdrive.bkkbn.go.id no answer
- Career 31: hi-eswild/ih.csic.es and cchs.csic.es no answer; bls.gov/ooh 403; historians.org 403; choisirleservicepublic DEF_25-*, 2026-2456874, 2026-2309567 gone; jobs.ac.uk DSV911 DSB645 DRO508 DRL783 DTD047 DSO571 gone; kcl.ac.uk 136727 404; univ-cotedazur 410; contractuels.civils.defense.gouv.fr two offers 404; savebritainsheritage.org.uk CLOSED; ichr.ac.in 404; qconcursos and concursosnobrasil (news) read, not used
- Career 32: inrap.fr/recrutement CLOSED (ClaudeBot); workincharities.co.uk CLOSED; federalgovernmentjobs.us CLOSED; wessexarch.co.uk 403; brightnetwork.co.uk browser check; ucl.ac.uk 403; cam.ac.uk JD51317 404; findajob.dwp.gov.uk error; recrutamento2.patrimoniocultural.gov.pt no answer; choisirleservicepublic 2026-2451502, 2026-2466654, 2026-2453927, Lyon, Val-de-Marne (2) gone; comunidad.madrid node 404; UPSC final-scrutiny lists (names) not opened
- Career 33: jdih.anri.go.id CLOSED; nationalarchives.nic.in no answer (the national archives of India are therefore absent; Delhi Archives used); enseignementsup-recherche.gouv.fr page of the bulletin 403 (its PDF served normally); borm.es captcha; congreso.es, bne.es, bls.gov/ooh 403; hautes-alpes.fr 418; jobs.islington.gov.uk, tss.ox.ac.uk 410; offers of Choisir le service public and jobs.ac.uk gone; francearchives.gouv.fr empty; statejobs.ny.gov empty; an Alabama PDF without text.

### Points a reader should know (careers 23 to 33)

- **Refugee caseworker**: 25 E cells, above the limit of 20 (nl3 pt4 br4 in4 id4 us4 uk2): notices for this work in Portugal, Brazil, India and Indonesia name no pay; Saudi Arabia is a "none" row (no asylum framework).
- **Archivist**: the British row is a recommendation of the professional association (minimum pay by level), not pay observed; Spain is a Catalan group A1 post at level 22, assumed.
- **Archaeologist**: the British row is a survey of adverts 2024--25 with technician, supervisor, project officer and project manager as the four steps; Brazil is one flat rate of temporary posts of 2024.
- **Weakest estimates**: the Saudi rows (grades of the general scale); Brazilian, Indian and Indonesian rows of the refugee caseworker, one amount kept for ten years.
- **Datasets**: none proposed, none fetched.

### Careers 34 to 41 and closing tasks (stint 4): hosts refused, silent or closed (not read, not cited)

- CLOSED to Claude: freejobalert.com, univ-avignon.fr, ivdnt.org, ciil.gov.in, pasal.id, indeed.com, linguistlist.org, spa.gov.sa.
- 403 or captcha: fdr.com.br, le.ac.uk, ecomare.nl, mpi.nl, upf.edu, illinoisjoblink, joinrise, careernavigator (Harvard), qconcursos.com/cursos, museumpendidikannasional.upi.edu, museodelprado.es, ncph.org, kemperartmuseum.wustl.edu, careerbuilder.com, borm.es; peraturan.bpk.go.id answered once and then 403; gov.br/ibict 401.
- No answer: sanskrit.nic.in, dlis1.du.ac.in, dges.gov.pt, peraturan.go.id, museum.kemdikbud.go.id, kebudayaan.kemdikbud.go.id, badanbahasa.kemdikbud.go.id, psu.edu.sa, censusindia.gov.in, egazette.gov.in, indiaculture.gov.in, himachal.nic.in, nationalmuseumindia.gov.in, fuvest.br, seu.edu.sa, nationalmuseum.org.sa, irshad.hrdf.org.sa, heritage.moc.gov.sa, city-boston.icims.com, tn.gov.in (handbook on rehabilitation).
- Gone (404, 410, 504): prospects.ac.uk librarian and geographer pages, eur.nl, uu.nl, wur.nl, werkenbij.rug.nl, werkenbij.uva.nl, kcl.ac.uk, sciencespo-lille.eu, stats.gov.sa, sabbar.com, museusemonumentos.pt, comunidad.madrid, jobs.wisc.edu, msichicago.jazz.co, planning.org adverts, randstad.nl, huntingdonshire.gov.uk, pml.org, nps.gov, jobs.islington.gov.uk; njla.org is for members only.
- The Indonesian table of functional allowances (Perpres 71/2013) could not be read: amounts not used.

### Points a reader should know (careers 34 to 41, and refugee caseworker)

- **Weakest estimates**: museum educator, United States (offers of five museums placed on the years), Brazil (a federal post with a degree assumed) and Saudi Arabia (grade assumed); philosopher, Saudi Arabia (no post found, lecturer scale assumed); heritage officer, Saudi Arabia (grade 8 assumed) and United States (percentiles of urban planners); political scientist and geographer, Britain (percentiles of all social and humanities scientists).
- **Equal pay between neighbours**: historian, sociologist, political scientist, linguist, philosopher and geographer share the French, Portuguese, Brazilian or Indian university scales, because one published scale covers all subjects. No pair reaches 7 countries.
- **Linguist**: only one E cell, because every row is a public scale or a guide (Britain).
- **Refugee caseworker, Saudi Arabia**: UNHCR (rimap.unhcr.org/node/158, read again 2026-12-23) says that there is no national asylum framework and that people fall under the general immigration law, without clear referral or procedural safeguards. It does not say that no caseworker exists, and it counts 3,921 asylum seekers and 365 refugees. The row stays "none"; the text says that no reception service and no notice was found. The table and the chart print "the job does not exist" (wording of `tools/pay_table.py`), which is stronger than the source: for the main session to decide.
- **Refugee caseworker, dated notices**: six more searches for Portugal, Brazil and India (Casa Pia, AIMA, CPR, JRS; Cáritas, SJMR, six calls of the city of São Paulo, notices 277 and 323/2026 of the ministry of justice; UNHCR partners in Delhi, camps in Tamil Nadu): no notice for this work names its pay. 25 E cells remain.
- **number_check**: every block of careers 23 and 27 to 41 read against its rows. One row was incomplete: `anthro:sa-rcu` now holds the 200 archaeologists that the page gives and the archaeologist chapter prints.
- **Datasets**: none proposed, none fetched.
