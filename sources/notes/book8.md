# Book 8 notes --- Sciences (writer's log)

## Scale library (Step 0)

Two shared ledgers, written 2026-12-22: `sources/ledger/study-sciences-pay.md` (prefix `scipay`, 156 rows) and
`sources/ledger/study-sciences-schools.md` (prefix `scist`, 52 rows). Which row serves which careers:

| cc | technicians (1, 2, 4-6, field) | graduates without a doctorate | researchers (doctorate) | farm, forest, garden |
|---|---|---|---|---|
| fr | INSEE by age: `scipay:fr-479a` public labs, `fr-475a/b` industry, `fr-625b` lab workers | `fr-342f..h`, `fr-385a`, `fr-387f` | `phys:fr-*` (Book 7) | `fr-691a..f`, `fr-631a`, `fr-692a`, `fr-471a/b`, `fr-480a`, `fr-381b/c` |
| nl | `scipay:nl-univ` scales 7-9 | `nl-rijk` scales 9-12 | `phys:nl-*` | `nl-openteelt` (hourly), `nl-openteelt-m` |
| es | `scipay:es-quim` groups 3-5 | same, groups 5-7; `stat:es-cuerpo` | `phys:es-*` | not gathered (campo agreements) |
| pt | `scipay:pt-at` | `pt-ts` | `phys:pt-*` | `pt-ao`, `pt-vign`, `pt-gflor` |
| br | `scipay:br-fioctec`, `br-pccd` | `br-pcce`, `br-ambns`, `br-anm`, `br-affa` | `br-tecbio`, `phys:br-*` | `br-ambni`; rural wages not gathered |
| in | `scipay:in-l2..l6` | `in-l7`, `in-l10` | `phys:in-*` | `minw:in-agri` |
| id | `scipay:id-pns2c` + `id-plp` | `id-pns3` | `phys:id-*` | `minw` rows |
| sa | `scipay:sa-g1..sa-g13` (which grade a diploma enters at: no source found) | same | `phys:sa-fac` | `minw` rows |
| us | `scipay:us-*` (10 %, median, 90 %) | same | same | same |
| uk | `scipay:uk-*` (ASHE 2025 table 14) | same | `phys:uk-*` | `uk-5111..5119`, `uk-6129`, `uk-9111`, `uk-9119` |

Not gathered yet, for the farming stint: NL Glastuinbouw and Hoveniers agreements, ES provincial campo agreements, PT and FR farm
agreements, published farm and fishing incomes for the self-employed.

## Sources refused, barred or unread

- wageindicator.org: barred (its terms forbid use with AI tools; read 2026-12-22). No row may cite it.

## Datasets that would fill a gap (none downloaded)

## Shared-file needs (not changed)

### Access log, stint 1 (2026-12-22)
- **bls.gov: 403** to an automated client, with a page saying that automated retrieval programs are refused. Not read by any other
  tool, copy or mirror. US wages are taken instead from O*NET OnLine and My Next Move (US Department of Labor sponsored, which
  publish the BLS median and the 10 % points), from OPM's General Schedule, and from BLS rows already in other books' ledgers
  (cited, not re-read). For the main session: earlier books and the Book 2 brief rely on BLS Occupational Outlook pages.
- The first two or three requests of the stint (one BLS page, one O*NET page, one UK careers page) went out with a browser
  user-agent string; the script now sends curl's own.
- **Refused or unreachable, not read by any other route:** gov.wales (403), imperial.ac.uk (403), ox.ac.uk (403), opm.gov (403),
  sepg.pap.hacienda.gob.es (connection reset), recruitment-staff.ccmb.res.in (certificate error, not bypassed), pessoal.ufrj.br
  (protocol error), onisep.fr (403), leem.org (certificate error), ucl.ac.uk (403), legifrance.gouv.fr (403), recruit.ncl.res.in (401), fmipa.unpad.ac.id (403), neeri.res.in (certificate
  error), the CNCT catalogue on gov.br/mec (captcha), rcjy.edu.sa (timeout), careers.saso.gov.sa (unresolved). 404: ru.nl salary page, caorijk.nl annex, uu.nl and rug.nl vacancy pages.
- Commercial salary sites that came up in searches (Saudi, Dutch, Indian) were not opened as sources.
- **Private or job sites opened** (robots.txt read, nothing against AI reference use): academictransfer.com (its robots.txt allows
  AI assistants for reference and bars training), workplacediversity.com (no terms page found). jobs.nhs.uk is public.
- **Salary.com not used in Book 8:** a search showed its legal pages restrict extracting its data for use in AI environments
  (user ruling of 2026-12-18). Books 1 and 7 cite it; reported to the coordinator, not changed here.
- Clinical research (career 3): French recruiter's guide row (MP-FR-LS) has the ARC; UMC agreement scales for 2026--2027 are in
  the career's ledger (scale 8 steps); ICMR project scientist grades (`cra:in-icmr`) also serve biologists on project posts.
- Forensic posts: Portugal `scipay:pt-pjcient`, Brazil `scipay:br-pccd`-independent police rows (see the scale table).

## Added at the end of stint 1 (2026-12-22)

- **Refused or unreachable, not read by any other route:** police-nationale.interieur.gouv.fr (403), enseignementsup-recherche.gouv.fr
  (403), emploi-collectivites.fr (403, robots.txt included), planalto.gov.br L14875 (no connection), funed.mg.gov.br (no connection),
  recercasantpau.cat (404), fonction-publique.gouv.fr police-engineer calendar page (404). Empty or not the document asked for: IFSP page
  202, an hr.vcu.edu PDF address that served a privacy page. talentos.fundacaobutantan.org.br keeps no text once a post is filled.
- **Not opened, lists of named people:** BOE-A-2026-9225, BOE-A-2026-14251, BOE-A-2025-25085; `PAYLEVEL_NIB_EMPLOYEES.pdf` on nib.gov.in.
- **Rows other careers can use:** Brazil's federal criminal expert by class, `forsc:br-sub` (chamber of deputies' text of Lei 11.358);
  Spain's forensic scientists, `fpat:es-pay` (Book 5); India's National Institute of Biologicals, `qca:in-nib` (level 7); European
  rules for control laboratories, `qca:eu-gmp`; Portugal's pharmaceutical agreement, `indph:pt-apifarma` (Book 5).
- **Career 6, crime scene investigator, in hand:** O*NET 19-4092 counts scene and laboratory together (`forsc:us-*`; also in a vehicle
  every day 60 %, outdoors in all weathers every day 43 %, cramped places once a week or more 45 %: re-read before citing); Scotland has
  scene examination teams and asks an HND at least, preferably a science degree (career guidance PDF of `forsc:uk-spa-deg`); a Scottish
  vacancy for a senior scene examiner (myjobscotland 481347) was seen only in a search summary, so open it before citing. Gap: the
  French police technicians' pay (police site refuses, 403).
- **France, police engineers:** no readable pay table; career 4 uses the statistics office's category A grid as a stand-in (four E cells).

## Stint 2 (2026-12-22): access log, corrections, material in hand

- **New shared rows:** `scipay:fr-ie`, `fr-ir`, `fr-itcorps` (study and research engineers of the French research bodies), `es-csic24`,
  `es-a1`, `es-csic`, `es-opi`, `es-csic-posts`, `in-icmrb` (medical research council, all biomedical subjects), `in-l11`, `in-l12`, `pt-insa`;
  `scist:uk-stp`, `uk-stp26` (applicants and posts by speciality). Withdrawn: `scipay:uk-scot-ot` and `scist:br-unicamp` (hosts closed to
  Claude), the tu.edu.sa source (Saudi cells of careers 1 and 2 are now estimates).
- **Slip:** four fetches of healthcareers.nhs.uk were queued together with its robots check, which came back CLOSED. Three pages had
  been downloaded; they were deleted unread and no row cites the host. The check now runs alone, first.
- **CLOSED by robots.txt, not cited:** ualg.pt, embrapa.br, gov.scot, comvest.unicamp.br, tu.edu.sa, healthcareers.nhs.uk, bsc.es,
  nibib.nih.gov, gestionoffres.dsi.cnrs.fr, rh.inserm.fr, iitr.res.in, staffnews.in (host of `phys:in-drds`: Book 8 uses the official
  pay rules instead), sepg.pap.hacienda.gob.es (host of `fpat:es-pay`: career 4 now uses BOE texts, `forsc:es-law`, `es-posts`, `es-rise`),
  healthcareers.nhs.uk again as host of `occth:uk-b5`, `bmls:uk-route`, `algy:uk-imm` (Books 3--5 rows, no longer cited here), backend.wur.nl (host of `phys:nl-phd4`: not used in Book 8).
- **Refused or unreachable, not read by any other route:** nia.gov.in (certificate), politiebond.nl, peraturan.bpk.go.id, berkas.dpr.go.id,
  onisep.fr, usajobs.gov, cianorte.pr.gov.br, bionarede.crbio04.gov.br, quadrix.org.br, jazanu.edu.sa, iniav.pt, ucas.com, legifrance.gouv.fr
  (all 403), peraturan.go.id (timeout), djpb.kemenkeu.go.id (TLS), diariodarepublica.pt (empty page; its file server answers),
  sepg.pap.hacienda.gob.es, uppsc.up.nic.in (JavaScript only). nhsemployers.org (403). Expired or missing: CNRS and choisirleservicepublic offers, wur.nl and
  werkenvoornederland.nl vacancies, several jobs.ac.uk adverts (they turn into a search page once closed).
- **UNKNOWN in robots_ok (robots.txt refused or unreachable, pages served normally):** nii.res.in, ufmg.br, ucm.es, dgt.gov.in, crqsp.org.br,
  fsl.delhi.gov.in, kombijde.politie.nl, ens-lyon.fr.
- **(Used in stint 3) In hand for career 16, bioinformatician** (pages to open again, addresses only): INRAE competition 2026, bioinformatics study engineer,
  jobs.inrae.fr .../ie26-ga-2 (at least 2,400 a month, average at hiring 2,885); O*NET 19-1029.01; NHS training programme, clinical
  bioinformatics genomics, in `scist:uk-stp26`; US group `scipay:us-191029`; `scipay:in-icmrb` names bioinformatics and biotechnology;
  current jobs.ac.uk adverts have to be searched for afresh. **Career 17, biotechnologist:** O*NET 19-4021 (technicians) and 19-1029;
  biotechnology cut-off marks in `scist:es-mad`. **Career 18, epidemiologist:** `bls:epidemiologists`, `scipay:us-191041`.
  **Career 21, zoologist:** careers service page nationalcareers.service.gov.uk/job-profiles/zoologist, `scipay:us-191023`.
- The careers service of England has no page for neuroscientist, immunologist, epidemiologist, bioinformatician, botanist, marine
  biologist or molecular biologist (404); Prospects has several of them.
- **Datasets that would fill a gap:** none proposed.

## Stint 3 (2026-12-22): access log, new sources, material in hand

**Refused or closed (not read, not cited).** Closed by robots.txt: aripune.res.in, ibsgranada.es, healthcareers.nhs.uk (also behind the rows
`occth:uk-b5`, `uk-b6`, `uk-b7` and `NHS-HC-AFC` of other books: Book 8 uses `cra:uk-mft`, `cra:uk-b6`, `bioc:uk-hosp-pay` instead),
biologi.ub.ac.id, studyinsaudi.sa, careeronestop.org, afnoticias.com.br. 403 or challenge: nces.ed.gov, educationusa.state.gov,
studyinthestates.dhs.gov, ucdavis, eurydice UK-England page, healthjobsuk.com, nhsjobs.com, devenirpolicier.fr, onisep.fr, vision2030.gov.sa,
ncdc.mohfw.gov.in, lshtm.ac.uk, nhsemployers.org, anses.fr documents, butantan.gov.br robots.txt. Unreachable: fuvest.br, apps.hr.emory.edu,
dges.gov.pt, ipb.ac.id, rgcb.res.in, etec.gov.sa, bioscience.kaust.edu.sa, peraturan.go.id, policiajudiciaria.pt, penerimaan.polri.go.id,
isciii.es (timeout), nihfw.ac.in (timeout). Gone (404/410): wur.nl closed vacancies, INRAE ie26-ga-2, radboudumc.nl, nki.nl,
vacatures-overheid-online, RIVM vacancies on werkenvoornederland.nl, two epidemiologist offers of choisirleservicepublic.gouv.fr, the English job
pages of santepubliquefrance.fr, mohfw.gov.in senior epidemiologist, nie.icmr.org.in/careers (500). fiche-paie.fr: terms read (they forbid
systematic extraction, nothing on AI), one page used.

**New sources used:** CIDJ (scientific police engineer; biotechnology engineer; bioproduction technician), INRAE OT-31144 and candidates' guide
2026, AcademicTransfer 383199 and 363059, fnv.nl cao umc, Studiekeuze123, hsleiden.nl, iisgm.com, fundacionbiomedica.es, isabial, UPC, GIMM,
cityjobs.nyc.gov (four posts), governmentjobs.com Washington, jobs.scot.nhs.uk, jobs.nhs.uk, jobs.gla.ac.uk, Prospects (clinical scientist
genomics, biotechnologist, epidemiologist), NCS biotechnologist, bioinfo-lyon.fr, NIAB advertisement 3/2026, TU Delft LST brochure,
Castilla-La Mancha vocational title, Santé publique France DMI-CDI-2026-02, AgSUS sanitarista annexes, Perpres 54/2007, CDC EIS, ECDC fellowship,
O*NET 19-1041.

**Not obtained:** contract pay grid of the French health agencies (decree 2003-224); the annex of Perpres 54/2007 (allowance of the
epidemiolog kesehatan); the Saudi biotechnology strategy; an official notice of ICMR-NIE for epidemiology scientists.

**In hand for the next careers** (downloads in the scratchpad `book8/dl3/`, lost at a reboot: refetch from the URL):
- 19 ecologist: Prospects `/job-profiles/ecologist` (assistant 22,000--29,000; a few years 32,000--36,000; senior 30,000--46,000, some 75,000;
  night surveys for bats; surveys, GIS, impact assessment); ASHE SOC 2151 and 2152 (`scipay:uk-2151`, `uk-2152`); INSEE 387F, 477D
  (`scipay:fr-387f`, `fr-477d`); Unesp Ecologia 24 places, 1.3 (`scist:br-unesp`); IUT de Caen environment (`scist:fr-gb-caen`);
  Alcalá Ciencias Ambientales 7.106 (`scist:es-mad`); US doctorates of ecology (`scideg:us-sed-*`).
- 20 marine biologist: Prospects `/job-profiles/marine-biologist`; Unesp marine biology 32 places, 7.1; CSIC oceanography posts (`scipay:es-opi`).
- 21 zoologist: NCS zoologist page; `scipay:us-191023`; Prospects animal pages; KSU zoology, men only (`scideg:sa-ksu`).

## Stint 4 (2026-12-22): access log, new sources, material in hand

**Slips.** (1) ibamsp-concursos.org.br is CLOSED (its robots.txt names ClaudeBot, Claude-Web and anthropic-ai); a copy of its Santos call
(edital 73/2026) on agrobase.com.br had been fetched in the same batch before the refusal was seen: deleted, nothing used. (2) Four
documents turned out to list named people and were closed at the first lines, the files deleted by name, nothing used: BOE-A-2025-26055 and
BOE-A-2026-2912 (appointments of environment agents), two ISCIII lists of candidates (11-03-26 and 9e5674fc). (3) The Indian draft rules for
the Delhi zoo were read in a copy on gktoday.in (the issuer, moef.gov.in, is open); the annex of the Indonesian forestry recruitment of 2021 on
the site of Universitas Gadjah Mada; the CAO Rijk 2026 tables on fnv.nl.

**Closed by robots.txt, not cited:** backend.wur.nl, ualg.pt, ccmar.ualg.pt, web.ua.es, chooseandconnect.com, gov.scot, www.nhm.ac.uk, rmo.nl,
kew.org, unep.org, recrutamento.cm-lisboa.pt, montenegro.rs.gov.br, sepg.pap.hacienda.gob.es, healthcareers.nhs.uk, rh.inserm.fr.
**403 or challenge, not read:** legifrance.gouv.fr, nrc.gov, ncw.gov.sa (401), peraturan.bpk.go.id, ulpgc.es (PDF), mnhn.fr, ox.ac.uk, bls.gov/ooh,
opm.gov fact sheet, ecfr.gov, institutoaocp.org.br, ats.rippling.com, forten.nl, pirbright.ac.uk (its copies on vetvaccnet were not used),
training.nih.gov, nhsjobs.com, healthjobsuk.com, virologyphd.hms.harvard.edu, catalog.mayo.edu, pasteur.fr (virology course), jbrj doctoral call (401).
**No answer or bad certificate:** findajob (503), dges.gov.pt, cmfri.org.in, peraturan.go.id, ppgzool.museu-goeldi.br, chemecol.univ-tours.fr,
careers.employment.pa.gov, cbnfc-ori.org, novogama.go.gov.br, mfr-carquefou.fr, choisirmonmetier-paysdelaloire.fr, slprbassam.in,
rssb.rajasthan.gov.in, pmbsrr.sa, vikaspedia.in; choisirleservicepublic.gouv.fr (500 on two virology offers).
**Gone (404/410):** wur.nl, RIVM, Erasmus MC, NIOZ and Naturalis vacancies; several files of zsi.gov.in, uam.es, ingesa, ofb.gouv.fr (jury report),
naturalresourceswales, cabq.gov, lazoo.org, nationalzoo, zonecollege.nl, parcs-naturels-regionaux.fr, niv.icmr.org.in (MSc annexes); closed council jobs.
**Empty or scrambled:** statejobs.ny.gov, jobs.myflorida.com, legisocial.fr (scrambled text, not used), diariodarepublica.pt.
**Served by WebFetch only:** usajobs.gov, opm.gov pay tables, ceps.ufpa.br. The RIVM virologist post was read on magnet.me (archived offer).

**Not obtained:** pay of rangers, keepers, zoologists, botanists and virologists in Saudi Arabia; official pay of keepers in Brazil and Indonesia;
the current supplement of the Spanish environment agent without names (the list of June 2023 is used); IUT/zoo grids that exist only as pictures.

**In hand for the next careers** (saved in the scratchpad `book8/dl4/`, lost at a reboot: refetch from the URL):
- 27 cell biologist: Inserm engineers' scale of June 2026 (`virol:fr-scale` source, same table: research engineer under 3 years 2,898.86--2,985.82;
  3--5 3,159.76--3,254.56; 5--10 3,450.21--3,553.71; 10--15 3,834.18--3,949.21; study engineer 2,421.65--2,494.30 to 3,155.15--3,249.80); CSIC Momentum
  offer IBV (Valencia) 37,000--41,000, microscopy and cell images (ibv.csic.es, MMT24-IBV-01-01); Glasgow research assistant or associate, cell or
  structural biology, grades 6/7, 33,951--37,694 and 41,064--46,049 (jobs.gla.ac.uk ...-5832965); Fiocruz scale `virol:br-scale`; US doctorates of cell biology
  (`scideg:us-sed-*`).
- 28--29 plant scientist, entomologist: INPA and Museu Goeldi competitions (posts for insects), MNHN Hymenoptera post, ZSI project assistant 37,000,
  North Rhine-Westphalia grades, Dutch research institutes' agreement of January 2026 (scale 8 3,458--4,195; 9 3,802--4,725; 10 3,630--5,401; 11 4,885--6,627,
  ambtenarensalaris.nl/salarisschalen-onderzoekinstellingen/).
- 30 conservation biologist: Natuurmonumenten agreement (scale 4 3,133.95--3,813.57; 5 3,314.31--4,185.55; 6 3,638.19--4,782.12, 37 h), Dutch water authorities'
  scales (ambtenarensalaris.nl/salarisschalen-waterschappen/), Spanish state amounts (usal.es, basicas_ptgas_funcionario.pdf).
- BRIN (Indonesia) publishes no amount for its postdoctoral programme (manajementalenta.brin.go.id/program/88).
- **Datasets that would fill a gap:** none proposed.

## Stint 5 (2026-12-22): copies, look-alikes, access log, new sources, material in hand

**Copies replaced or labelled.** Read from the issuer now: the forestry ministry release (park ranger), the science ministry (biologist), the 1,000 zoo posts
(zookeeper), the pay decree PP 5/2024 (`ID-BKN-PP5`, no copy left in Book 8). Kept, with a label in the ledger: the Delhi zoo draft rules (gktoday.in),
the CAO Rijk text on fnv.nl (the union publishes its own agreement), the RIVM vacancy on magnet.me (gone at the issuer). **Still a copy, not mine to change:**
`phys:id-tf` (Perpres 100/2012, UGM copy, Book 7's row; used by immunologist, neuroscientist, zoologist). Books 5 and 7 still cite the UGM copy of PP 5.

**Look-alike tables.** Geneticist, molecular biologist, immunologist and epidemiologist have pay of their own employers now (`pay_twins.py 8`: 0 pairs in 34 tables).

**Saudi Arabia, searched once for the whole book:** no published scale of the wildlife, vegetation, environment, food-and-drug, research (KACST) or hospital
(KFSHRC) bodies. Usable: `scipay:sa-lect`, `phys:sa-fac` (universities), `scipay:sa-hjlist` with `medphys:sa-health` (health jobs), else the general scale.
KAUST, Aramco and SABIC print no pay. Do not search again.

**New shared rows (`scipay`):** id-pns3b, id-dikti, id-dikti-n, id-hutan, sa-lect, sa-hjlist, us-uc-postdoc, us-uc-project, us-uc-spec, us-uc-ext.
**Scales in career ledgers worth reusing:** `scom:fr-ins` and `chms:fr-ir` (Inserm contract engineers by years), `cnsb:es-fb1/fb2`, `chms:br-ufam` (federal
university, degree post), `chms:in-iict*` and `fmul:in-ipft` (Indian project posts by years), `anac:id-bpom` (food and drug authority, with allowances),
`anac:nl-gd`, `fmul:nl-ut` (postdoctoral step 4 to 12), `fmul:uk-pay` (product development).

**Closed by robots.txt, not cited:** drive.google.com, iucnredlist.org, careers.amnh.org, hindustanpetroleum.com, cosmetic-valley.com, noticias.up.pt.
**403 or challenge, not read:** iniav.pt, casn.pertanian.go.id, www-1.apply.uc.pt, entomology.ucdavis.edu, wwf.es, ncw.gov.sa (401), findajob (503),
recrutement.mnhn.fr, unistra.fr, imperial.ac.uk, defico2.univ-grenoble-alpes.fr, apec.fr, legifrance.gouv.fr, fce.cfdt.fr (chemical-industry agreement of
3 December 2025), lancashire.gov.uk, rsc.org (pay survey), documento.vunesp.com.br, larioja.org, chemistry offer 886877500 on usajobs.gov by curl.
**No answer or damaged file:** cragenomica.es, posgenmelhor.ufv.br, sigmaaldrich.com, asrb.org.in, icar.gov.in, ropeg.menlhk.go.id, menlhk.go.id,
ppiptek.brin.go.id, cyou.cap-sciences.net, careers.aramco.com, funed.mg.gov.br, ff.ulisboa.pt, cdsco.gov.in, fssai.gov.in (502); NCCS P02-2026, P04-2025, P-01-2026.
**Gone or withdrawn:** wur.nl vacancies, cruk.cam.ac.uk, casn.kehutanan.go.id, harper-adams 201007, Staatsbosbeheer 1340016, wildlifetrusts, cirad, aprecruit.berkeley.edu,
cam.ac.uk ew49762, fcsh.unl.pt, explorerdome.co.uk/jobs, careers.iciq.org PTA, careers.loreal.com internship; all mediation and chemistry offers tried on
choisirleservicepublic.gouv.fr ("Offre dépubliée") and emploi.cnrs.fr.
**Served by WebFetch only:** usajobs.gov.

**Not obtained:** pay of formulation chemists in Portugal, Brazil, Indonesia, the United States (stand-ins used); pay of Brazilian industry chemists.

**In hand for the next careers** (all pages opened or found this stint; refetch from the URL):
- 35 pharmaceutical scientist: NIPER Ahmedabad project post, December 2026 (niperahm.ac.in, Advertisement Project/2026/020, opened: medicinal chemistry, so nearer to the chemist), niper.gov.in
  no answer, ABPI case study of a biopharmaceutical scientist (abpi.org.uk, open), Prospects product development (`fmul:uk-*`), Leiden medicinal chemistry (`chms:nl-lei`), Lyon master (`fmul:fr-lyon`), IPFT scale.
- 36 materials scientist: Twente wafer bonding 361205 and microgels 362323 (4,241--5,538; both opened), resin 364636 (`fmul:nl-ut`), IMDEA Materials
  jobs.materials.imdea.org offer 38969 (opened: start September 2024, too old), ARCI Hyderabad project scientist PDF of August 2026 (opened: battery post 77,000 and house rent, master's in engineering; fuel-cell post 65,000 all in, doctorate), NIST `chms:us-nist`.
- 37 food scientist: Wageningen Research scales `scipay:nl-wr26`.
- 42 cosmetic scientist: Lyon and South Brittany courses (`fmul:fr-lyon`, `fmul:fr-ubs`); the formulation chemist's chapter covers mixtures of all trades,
  so 42 should keep to skin, safety file, claims and tests on volunteers. 41 polymer chemist: Twente resin post.
- 79 agricultural adviser: `scipay:us-uc-ext`.
- **Datasets that would fill a gap:** none proposed.

## Stint 6 (2026-12-22): access log, new sources, material in hand

**New scales and sources worth reusing:** `geolo:uk-bgs-pay` (British Geological Survey, bands C to F), `geolo:nl-uu` (doctor of earth sciences), `geolo:br-sgb`, `geolo:es-igme`,
`hydgo:nl-ws` (water authorities, vwvw.nl), `hydgo:br-spag` (São Paulo water agency), `hydgo:uk-nrw`, `geoph:in-ongc` (E1, 60,000 with 3 % a year), `geoph:uk-*`,
`mingl:us-gs9`, `mingl:us-gs13`, `mingl:br-vale`, `mingl:in-cil`, `mingl:in-smg` (level 11), `cosme:br-cct`, `flvr:es-pay`, `polyc:uk-bath`, `matsc:us-nasa`, `matsc:us-navy`, `pmsc:br-scale`, `fdsc:in-*`.
Private jobs in Indonesia without published pay: the ladder on the Jakarta minimum wage (`indpay:id-est-*`).

**Read in a copy or in an archived page (said so in the ledger):** ONGC notice 1/2025 and Coal India notice 03/2026 (copies kept by exam publishers), closed Dutch vacancies on magnet.me (served in full
with status 404 or 410), one closed Michael Page vacancy (410).

**Terms forbid automated use, not used:** jobsgopublic.com, salary.com, salario.com.br. **Not used at all:** Payscale, Jooble, Paylab, wageindicator, careers360, aglasem, adda247, press reports.
**Closed by robots.txt, not cited:** ukflavourassociation.org, nottingham.ac.uk, pharmacy.unc.edu, lipi.go.id, academicpositions.com, isipca.fr, bop.diba.cat, hattenwines.com, ucdavis.edu (majors), lneg.pt.
**403 or challenge, not read:** barrick.com, mining.com, foodscience.ucdavis.edu, wine.ucdavis.edu, plumpton.ac.uk, wine.wsu.edu, cargill.com, perfumerflavorist.com, bevnet.com, hirebase, monster.com, legifrance.gouv.fr,
careers.scconline.org, jobs.chemistryworld.com, glints.com, arts.ac.uk, usajobs.gov by curl (WebFetch works), wessexarch.co.uk, bmkg.go.id, iniav.pt, bls.gov career-outlook PDF, career.com, joinimagine.
**No answer, damaged or certificate error:** leem.org, niperhajipur, niper raebareli, isipca-school.com, planalto.gov.br, cdsco.gov.in, ff.ulisboa.pt, egazette.gov.in, cgwb.gov.in, univ-poitiers.fr decision, mailman.ucar.edu, purdue.edu, ipc.gov.in/careers (500).
**Gone:** Prospects pages on mining and exploration geologists, cidj on geophysicists, NCS winemaker and geophysicist, BGS geophysics, KNMI seismology post, IPGP and three hydrogeology offers on choisirleservicepublic.gouv.fr, jobs.ac.uk DRM270 and DQN877,
Ocean Infinity, IPMA notice, L'Oréal, Estée Lauder, Unilever, Gallo, Trinchero and Riboli adverts. The seniority lists on ibm.gov.in name persons: closed at once, not used.

**In hand for the next careers:**
- 47 meteorologist, 48 climate scientist, 49 oceanographer: `scipay:us-192021` (atmospheric scientists); KNMI posts seen in a search only (weather models KNMI-2026-1142, ocean wind KNMI-2026-8377, climate change KNMI-2026-5939,
  satellite lidar KNMI-2026-7776: open them at werkenvoornederland.nl); IPMA grants under ipma.pt/opencms/pt/recrutamento/bolsas/docs/2026/; bachelor's in the subject at USP/IAG; Universitas Indonesia rows in `scist:id-ui`.
- 53 and 54: `scipay:us-192041`, `scipay:fr-387f`, Natural Resources Wales (swyddi.cyfoethnaturiol.cymru). 57 seismologist: TNO post (`geoph:nl-tno`), Spain's corps of geographical engineers (`geoph:es-corps`).
- 60 water resources manager: `hydgo:br-spag`, `hydgo:nl-ws`. 79 agricultural adviser: `scipay:us-uc-ext`.
- **Datasets that would fill a gap:** none proposed.

## Stint 7 (2026-12-22): pay plan, access log, new sources, material in hand

**Pay plan of the part Earth and environment, careers 47--60** (which scale belongs to which career; letters are the kinds at 0, 2--3, 5, 10 years):
- 47 meteorologist: fr weather-service engineers (SEEE); nl state scale 10 (E); es forecasting analyst A2 level 20 (S); pt IPMA (SSEE); br federal technologist scale `medphys:br-tec` (S); in level 10 (S); id basic pay (S); sa grade 7 (E); us NWS GS-5 to GS-13 (S); uk Met Office (SSEE).
- 48 climate scientist: fr CNRS, Inserm (SSEE); nl scale 11 (S); es BC3 (SSEE); pt (SSEE); br `phys:br-ct` (S); in IITM (SSSE); id, sa faculty (E); us NOAA (SEEE); uk Met Office (SSSE).
- 49 oceanographer: fr Shom (SSEE); nl university scale 10 (E); es CSIC (E); pt IPMA (SSEE); br `bota:br-ct` (S); in INCOIS (S); id, sa lecturer (E); us Navy GS-11 (EESE); uk (EESS).
- 50 soil scientist: fr INRAE and engineers (SEEE); nl Twente (SEES); es agreement (AAEE); pt (E); br Embrapa (S); in SLUSI (S); id, sa grade 8 (E); us NRCS (ESSS); uk (GGSG).
- 51 GIS analyst: fr Le Grésivaudan (SSEE); nl council scale 10 (E); es agreement (AAAE); pt Barcelos (SSEE); br Dois Irmãos (SSSE); in NRSC (SSSE); id, sa grade 7 (E); us Clark County (S); uk councils (S).
- 52 cartographer: fr guide and engineers (GEEE); nl Kadaster scale 9 (E); es IGN corps (S); pt Barcelos (SSEE); br IBGE (S); in Survey of India level 6 (S); id, sa grade 8 (E); us NGA (SEEE); uk Ordnance Survey (S), Prospects (GGG).
- 53 environmental consultant: fr Syntec (AAEE); nl Antea (S), Sweco (EEE); es agreement (AAEE); pt (E); br SINAENCO (A); in NRSC, NATCOM (EESE); id, sa grade 8 (E); us O*NET (EE), Weston & Sampson (SS); uk Brownfield Solutions (S), Prospects (GGG).
- 54 environmental health officer: fr category B (E); nl scale 9 of the councils (S); es Balearic health service A1 (S); pt health technicians level 15/19 (SSEE); br Goiás (SSEE); in level 6, id, sa health scale (E); us Napa (SSEE); uk Midlothian, Glasgow, Highland (S).
- 55 waste management officer: fr territorial engineers (S); nl state scale 10 (E); es Sulo Ibérica agreement (AAEE); pt Barcelos (SSEE); br Cetesb (SSEE); in level 6 (EE), Leh posts (SS); id, sa grade 7 (E); us four counties (S); uk Prospects (G), three councils (SSS).
- 56 nature conservation officer: fr OFB (SEES); nl provinces scale 9 (E); es Fundación Biodiversidad (SSEE); pt (E); br federal environment analyst (S); in Ladakh range officer (SEEE); id grade III (S); sa grade 7 (E); us Reclamation GS-7/9/11 (SSEE); uk Prospects (G), three councils (SSS).
- 57 seismologist: fr ENS Lyon (E); nl state scale 11 (E); es A1 level 24 (E); pt IPMA (SSEE); br FAPESP grant (S), federal institute (EEE); in NCESS (SSSE); id, sa grade 9 (E); us New Mexico Tech, USGS (SESE); uk BGS (SSSE).
- 58 remote sensing scientist: fr CNRS engineers (S); nl Twente (SSEE); es Global Nature (ESEE); pt (E); br INPE grants (SSSE); in NRSC (SSSE); id, sa grade 8 (E); us NASA, USGS, EROS (ESSS); uk (EESE).
- 59 sustainability consultant: fr Syntec (AAEE); nl Sweco, Huracan (EESE); es agreements (AAEE); pt (E); br SINAENCO (AAEE); in level 7, NATCOM (EESE); id, sa grade 7 (E); us O*NET, New York, Durango (ESSE); uk Prospects (G).
- 60 water resources manager: fr regional agriculture directorate (SEES); nl water authorities scales 9 to 11 (EEES); es A1 level 24 (E); pt environment agency (SSEE); br national water agency ANA (SEEE); in level 10, id, sa grade 8 (E); us Reclamation, Oregon (SESE); uk guides (G).
Sources of each scale are in the career's own ledger. India, Indonesia, Saudi Arabia and the Netherlands carry most of the estimates; Saudi Arabia and Indonesia stay E because no grade of the named post was found.

**New scales worth reusing (farming part included):** `hydgo:nl-ws` with `watrm:nl-dommel` (water authorities, scale 11); `watrm:br-ana` (federal regulator, table 91 of the ministry); `natco:nl-cao` (provinces); `natco:in-range` (range officer, for forester);
`envc:br-sin`; `envc:fr-syntec`; `ehoff:es-ib`; `soils:nl-twente`; `carto:es-sum`; `wildb:fr-ing` (territorial engineers, for forester and gardener posts); `scipay:us-gs`.

**Terms or robots.txt closed, not cited:** ou.edu, bsc.es, ccmar.ualg.pt, hidrografico.pt files, oseanografi.fpik.undip.ac.id, cals.ncsu.edu, embrapa.br, wake.gov, cloudpointgeo.squarespace.com, sikarsa.um.ac.id, editions-tissot.fr, chooseandconnect.com, bop.diba.cat,
lemoniteur.fr, lantra.co.uk, pnsn.org, chebro.es. Private copies not used: paralegal.id, wdeftksa.com. makesense.org: pay not used, its terms could not be read. Purdue career page: pay not used (it comes from Salary.com).
academictransfer.com is closed for ClaudeBot and allows Claude-User: two offers (48, 58) read by WebFetch.
**robots.txt not readable, page served normally:** qconcursos PDFs, surveyofindia annexure-b, gov.br/inpe PDFs, nii.res.in pay rules, bgs.ac.uk without www, eost.unistra.fr poster, dgaep.gov.pt, ens-lyon.fr PDF.
**403 or challenge, not read:** bmkg.go.id (three hosts), travail-industrie.com, UPSC 05/2026, brightnetwork.co.uk, bls.gov, images.cnrs.fr, cnmoc, aoml.noaa.gov, agri-tech-e.co.uk, adas.co.uk, iniav.pt, jobsandskills.wa.gov.au, slusi.da.gov.in, bernco.gov,
dic.gov.in, madrid.es bases, azjobconnection.gov, eastcambs.gov.uk, sandiegocounty.gov, esri.com, admiralty.co.uk, iirs.gov.in, emploi-collectivites.fr, binakonstruksi.pu.go.id, dbm.maryland.gov, usgs.gov pages, cleanenergyresourceteams.org,
agirpourlatransition.ademe.fr, consilium.europa.eu, cwc.gov.in (401).
**No answer or empty:** peraturan.go.id, aia.iag.usp.br, atmsc.cusat.ac.in, awi.de, fuvest.br, fms.kau.edu.sa, nbsslup/icar/iiss (icar.gov.in), ncrpb.nic.in, doisirmaos.rs.gov.br, info.nga.mil, jdih.big.go.id, natmo.gov.in, npcindia.gov.in, cpcb.nic.in, NV5 and Geosyntec on icims.com,
egazette.gov.in, hpsc.gov.in, co.chelan.wa.us, ipgp.fr PDFs, isr.gujarat.gov.in, ngri.res.in, space.gov.au, blog.csiro.au, recrutement.ademe.fr, recrutement.cnes.fr, fra.europa.eu, scripps.ucsd.edu (502), DGES (504).
**Gone (404, 410 or withdrawn):** most closed offers on choisirleservicepublic, francetravail, emploi.cnrs.fr, magnet.me, jobs.ac.uk, werkenvoornederland KNMI, environmentjob, environmentagencycareers.co.uk, binnenlandsbestuur (waste, Limburg, Hollandse Delta), Naturalresourceswales 203818 and 203912,
Prospects pages for climate scientist, seismologist and remote sensing scientist, noorderlink, azstatejobs, moes.gov.in and nrsc.gov.in adverts. Offers are best opened the day they are found.
Documents that name candidates (Survey of India lists, French jury orders, ICNF minutes): only their totals used, or not used.

**In hand for the next careers:** 69 fisher, 86 fisheries officer: `ocea:*` (IPMA, INCOIS). 73 forester: `natco:in-range`, `natco:nl-cao`. 79 agricultural adviser: `scipay:us-uc-ext`, `soils:es-*` (agricultural agreement), `watrm:fr-draaf` (agriculture directorate). 80 agronomist: `soils:br-*` (Embrapa).
**British pay guides and the legal minimum:** the careers service's entry pay of 22,000 (waste management officer, nature conservation officer, and earlier ecologist and toxicologist) lies below the legal minimum of 2026
(12.71 x 35 x 52 = 23,132.20). The first two chapters say so in the text (`wasto:uk-min`, `natco:uk-min`); ecologist and toxicologist do not yet.
**For the farming part, seen in search results only (open, check robots.txt and terms before any use):** Wales, minimum rates for agricultural workers from 1 April 2026, gov.wales/agricultural-wages-minimum-rates-pay; Scotland, guide to agricultural wages, 30th edition, gov.scot;
France, farm production agreement IDCC 7024, amendment 10 of 20 January 2026 (twelve levels) and amendment 11, on juristique.org, mayenne.cuma.fr and fgtafo.fr (levels 1 to 3 below the SMIC since June 2026: use the SMIC); Netherlands, agreement Open Teelten 2025--2027, groups B to H,
zoek.officielebekendmakingen.nl stcrt-2026-7749 and stcrt-2026-23958, function handbook on fnv.nl; India, central minimum wages for agriculture from 1 October 2026 by skill and area (order of 30 September 2026: look for it on clc.gov.in, not on news sites);
Spain, provincial farm agreement of Ávila, diputacionavila.es BOP of 6 July 2026. UATRE figures are Argentine, not Spanish.
**Scripts:** `st7_*` in `book8-research/`, a record only: the .tex, ledger and CSV files are the masters.
**Datasets that would fill a gap:** none proposed.

## Stint 8 (2026-12-22): pay plan of the farming part, access log, new sources

Shared ledgers: `study-farming-pay.md` (`farmp`), `study-farming-schools.md` (`farmst`). Plan so that neighbours do not share a table
(FR = step of the farm agreement IDCC 7024 or INSEE band; NL = function group; ES = province; PT = agreement; US = O*NET or ASHE-like table):

| no. | career | FR | NL | ES | PT | BR | IN | US | UK |
|---|---|---|---|---|---|---|---|---|---|
| 61 | farm worker | 7024 steps 3-5 | Open Teelten C, D, E | Avila 6, 5 | Baixo Alentejo level 5, 3 | Parana farm | unskilled, semi-skilled | crop worker 45-2092 | Wales B, C, D |
| 62 | crop farmer | INSEE 691A, step 8 | Open Teelten F, G, H | Avila 5, 4, 3 | Ribatejo | employers CNA / technician | skilled | 11-9013 | ASHE 5111, 1211 |
| 63 | livestock farmer | INSEE 691B | Dierhouderij D, E, F, G | Salamanca | Baixo Alentejo 3, 2 | own search | own search | 45-2093 | Scotland |
| 64 | dairy farmer | 7024 steps 4-8 (guide) | Dierhouderij E, F, G | other province | Lacticoop 972 | own search | own search | own search | NI or adverts |
| 65 | market gardener | INSEE 691C / own | Glastuinbouw E, F, G | other province | ANEFA or cooperatives | own search | own search | own search | own search |
| 66 | viticulturist | INSEE 691D | Open Teelten fruit F, G | Cadiz vineyards | technicians, port wine | own search | own search | own search | own search |
| 67 | beekeeper | 7024 | Open Teelten B-D | Salamanca, qualified | ANEFA 5 | self-employed | own | own | own |
| 68 | fish farmer | INSEE 692A | own | aquaculture agreement | own | Parana fishing | own | own | own |

Self-employed farmers: the table shows salaried posts; farm incomes (Defra, Agreste RICA, WUR, USDA ERS) stand in the text (`farmp:*-fbi, fr-rica, nl-inc, us-ers`).
Dutch grades are the jobs' real ones (function handbooks): kind A. Saudi careers guide (Irshad, HRDF) has every farming job, ids 4110-4137, 4456-4463.
Access log stint 8: CLOSED emigrate.gov.in, gov.scot, backend.wur.nl; 403 bps.go.id, wga.com, parcoursup.gouv.fr (dossier.parcoursup.fr serves), ppid.pertanian.go.id, findapprenticeshiptraining, bls.gov/news.release, cdc.gov/niosh, dol.gov; timeouts ouat.ac.in, portal.ufrpe.br, editais.ufrr.br, vikaspedia.in, iffarroupilha; certificate errors lc.wb.gov.in, cgijeddah.gov.in; 404 daera-ni wages page, wur.nl longread. Two result lists of the farm college of Bogor name applicants: closed, copies deleted, not used.

**Pay plan 69--74 as used.** 69 fisher: ENIM lump wages (fr), WUR/adverts (nl), Portuguese company agreement (A), Alaska and O*NET (us); 70 groom: riding-centre agreement
(fr, A), Dutch livestock agreement group E (nl, A), keepers of animals in the Saudi wage earners' table (S); 71 farrier: SDLM agreement IDCC 1404 (fr, A), the rest estimates;
72 forestry worker: IDCC 7025 (fr), Dutch forestry agreement groups II--III (A), ANEFA (A), Parana regional minimum (S), Forestry England advert (S); 73 forester: state engineers' index
scale `ecolo:fr-iae` (S), Dutch forestry agreement group V (A), ANEFA graduates (A), IBAMA/ICMBio analysts (S), Forestry England (S), Indonesian state forest service (S at the start);
74 arborist: landscape firms IDCC 7018 (fr), Hoveniers groups II--III (A), State gardening agreement (es, A), ANEFA class 6 (A), Parana minimum (S).
66 viticulturist: Saudi Arabia is `none` (making alcohol is illegal, `barten:sa-ban`), as in winemaker and brewer.

**Access log, second half of stint 8.** CLOSED by robots.txt: nass.usda.gov, coad.com.br, hal.inrae.fr, extension.oregonstate.edu, seafish.org, gov.scot, naors.co.uk. 403 or refused:
osha.gov, plumpton.ac.uk, jobs.service.gov.uk, bls.gov charts, travail-industrie.com, enim.eu, jobs.aghires.com, chambre-agriculture.fr (503), gendarmerie.interieur.gouv.fr,
americanfarriers.com, digital.ucas.com. Certificate or connection errors (not bypassed): findajob.dwp.gov.uk, jobs.harper-adams.ac.uk, eparlib.sansad.in, progepe.ufrpe.br, planalto.gov.br, dda.gov.in,
ndmc.gov.in, cgit.labour.gov.in, ifs.nic.in. Gone (404/410): jobs.rothamsted.ac.uk, jobs.wisc.edu, zonecollege.nl sheet, hse.gov.uk/treework/safety-topics, juristique.org salaires-sdlm-2026.
Too big: the strategic plan of bp2sdm.kehutanan.go.id. vie-publique.fr answers with an empty body. Not opened: HSE's yearly list of fatalities (names people), results lists of
UPSC and DDA (names). Open and useful: juristique.org, fnv.nl/getmedia, boe.es, francecompetences.fr, careers.forestryengland.uk, choisirleservicepublic.gouv.fr, dossierappel.parcoursup.fr, confor.org.uk, infopublik.id,
web.lanbide.eus, s-bb.nl, kvk.nl, farrier-reg.gov.uk, thenhc.co.uk, seasonaljobs.dol.gov, statistiques.msa.fr.

**Material ready for 75--80** (saved text in the scratch folder `book8/dl8/`, lost at a reboot; URLs here).
- *Gardener, landscape gardener, greenkeeper, horticulturist.* France, landscape firms 2026, hourly: O1 12.12, O2 12.18, O3 12.30, O4 12.59, O5 12.95, O6 13.56; TAM1--4 2,242/2,352/2,535/2,756 a month; managers 38,147 a year
  (`arbor:fr-pay`). Netherlands, Hoveniers agreement, tables of 1 January 2026 (URL in `arborist.md`), a month: group I steps 1--9 2,451.10 ... 2,817.80; II steps 1--9 2,616.76, 2,665.01, 2,714.87, 2,766.33, 2,817.80, 2,870.88,
  2,923.95, 2,978.63, 3,034.93; III as `arbor:nl-pay`; IV from 2,978.63 (steps as III plus three rungs); V 3,149.12--3,720.08; VI 3,391.98--4,006.36. Functions: II assistant, III hovenier / groenvoorziener,
  IV hovenier A / greenkeeper, V all-round or foreman, VI foreman A / head greenkeeper. Spain, State gardening agreement 2026 (`arbor:es-pay`; also peon 1,184.00, jardinero 1,302.77, technical graduates 1,713.29 /
  1,840.32 / 2,106.78 a month, 15 payments). Portugal ANEFA class 6 938, Baixo Alentejo 920 (`farmp:pt-anefa`, `farmp:pt-al`). US 37-3011 and 37-1012 in `farmp:us-w3`. UK ASHE 5113 in `scipay:uk-5113` (percentiles, kind E).
  India: the gardener (mali) of the Delhi Development Authority is a level-1 post by press reports (advert 09/2025, 282 posts); its page could not be read, so level 1 is still an assumption. Saudi careers guide: nursery
  worker `irshad.hrdf.org.sa/en/careers/search-job/4461` (pruning trees among the skills listed).
- *Agricultural adviser, agronomist, plant breeder, animal scientist:* `farmst` schools (Beaune, Coimbra, Vicosa), `scist:br-unesp`, `scist:id-ugm`, pay plan still to make.
- *Farm manager, poultry farmer, organic farmer:* `farmp:us-w1`, `farmp:uk-ashe`, `mktg:es-eco`; ETARF scales also cover poultry services. *Fisheries officer:* fishing pages in `fisher.md`.

**Rules met on the way (from Book 3's page reader, 22:20):** no outlook sentences (removed from 61, 62, 63), dash instead of "no figure found" for work learnt on the job, `none` for a job that is illegal.


## Stint 9 (2026-12-22/23): careers 75--86, pay plan as used, access log, gaps

**Pay plan.** S = published for the post, A = agreement, G = guide; the rest are estimates, each with its method in the ledger.

| no. | career | what the table stands on |
|---|---|---|
| 75 | gardener | town scales: French category C (S), Edinburgh and Aberdeen (S), Wichita and New York (S), Jandira (S); State gardening agreement (es, A); Dutch municipal scale 4 (E) |
| 76 | landscape gardener | firms' agreements: IDCC 7018 (fr), Hoveniers groups III--V (nl), State gardening agreement (es), ANEFA (pt) (A) |
| 77 | greenkeeper | golf agreements of France, the Netherlands and Murcia (A), BIGGA survey (uk, G), San Diego naval base (us, S) |
| 78 | horticulturist | glasshouse agreement (nl, A), botanic garden of Cordoba (es, S), Edinburgh (uk, S), Maryland-NCPPC (us, S), National Horticulture Board (in, S) |
| 79 | agricultural adviser | Arkansas county agents (us, S), Dutch cooperative (S at 0), Emater-MG (br, S at 0), farm science centres (in, S), Scottish college (uk, S at 0) |
| 80 | agronomist | law of 1966 (br, S), Kerala Agricultural Officer (in, S at 0), Dutch potato firm (S at 0), town hall of Porto (pt, S), careers guide (uk, G) |
| 81 | plant breeder | Embrapa (br, S), ICAR-IARI projects (in, S), federal station in Oklahoma (us, S at 0), Dutch seed firm (S), INRAE (fr, S at 0), careers guide (uk, G) |
| 82 | animal scientist | feed-industry agreement (es, A), Wageningen (nl, S), federal university (br, S), farm science centres (in, S), careers guide (uk, G) |
| 83 | farm manager | Open Teelten group H (nl, A), IDCC 7024 step 8 (fr, A), Welsh agricultural grade (uk, S), farm science centre (in, S) |
| 84 | poultry farmer | Spanish poultry-farm agreement (A), Dutch livestock groups (A), Lebak sector minimum (id, S), Saudi wage earners' table (S) |
| 85 | organic farmer | ordinary farm agreements: Open Teelten group H (nl, A), Avila (es, A), Ribatejo (pt, A), Saudi wage earners' table (S); no organic pay anywhere |
| 86 | fisheries officer | Eastern IFCA (uk, S), Mississippi marine officers (us, S), DGRM inspectors (pt, S), Kerala (in, S at 0), Indonesian civil service (S) |

**Access log.** CLOSED by robots.txt: kew.org, choisirleservicepublic.gouv.fr (uploaded PDFs), carapicuiba.sp.gov.br (uploads), acheconcursos.com.br, legalnest.fr, academictransfer.com, thescottishfarmer.co.uk, federalgovernmentjobs.us, soybase.org, jobsearchplace.co.uk, chooseandconnect.com, sepg.pap.hacienda.gob.es (Claude is named; `ES-SEPG-2026`, cited in earlier stints, stands on a copy read then: recheck in the closing pass).
403 or refused: osha.gov/landscaping, jobs.service.gov.uk, werkzoeken.nl, monster.com, legifrance.gouv.fr, emploi-collectivites.fr, plumpton.ac.uk, ppid.pertanian.go.id, berkas.dpr.go.id, hlnsc.ac.uk, agencebio.org, efishmed.efca.europa.eu; verification page jobs.aghires.com; 429 agriculture.ec.europa.eu (one page); empty answers legislation.gov.uk annex, diariodarepublica.pt.
Certificate errors (not bypassed): fafsea.com, legisocial.fr. No connection: nqr.gov.in, sp.senac.br, highcourt.hp.gov.in, city-boston.icims.com, drysrhu.ap.gov.in, peraturan.go.id, confea.org.br, agri.odisha.gov.in, jobdesk.limagrain.com, pauwp.pau.edu, publicatie.aeresmbo.nl, findajob.dwp.gov.uk; 502 uuhf.ac.in.
Gone (404/410): tarn.educagri, several offers of France Travail and Apecita, randstad.nl, wur.nl vacancies, careers.ahdb.org.uk, cranswick.plc.uk, jobs.rothamsted.ac.uk, sruc.ac.uk, jobs.soilassociation.org, nw-ifca old pages, documents.dadesobertes.gencat.cat, servicio.mapa.gob.es, sianter.kkp.go.id, British careers pages for farm manager, plant breeder and poultry.
Opened and closed, not cited: two gazette lists with names of officials (BOE-A-2026-6335 and 6345); a press profile of a poultry manager.

**Gaps.** No pay read for: greenkeepers in pt, br, in, id, sa; nurseries in br, id, sa; seed firms anywhere except one Dutch advert; organic farms as such; fisheries inspectors in nl, es (post supplement), br, fr (the corps' own index table). Weakest table: agricultural adviser (32 E), then agronomist and fisheries officer (31 each).
**Datasets that would fill a gap:** none proposed. All rows of the own ledgers are used in print, so longer profiles need new sources.
Shares of facts between neighbours: the Dutch farm of 280 households belongs to 83 only; Minas Gerais, Kashmir and Arkansas to 79 (80 and 82 name one line each).
Scripts of the stint: `st9_*` in `sources/notes/book8-research/`, a record only.

## Stint 10 (2026-12-23): closing pass, sources and pay

**New source.** ES-IBSALUT-2026, pay table 2026 of the Balearic health service (robots.txt open): base pay, extra payments and level supplement of the state's group A1, for `agron:es-a1`. BOE-A-2025-24445 (Real Decreto-ley 14/2025)
raises pay by 2.5 % for 2025 and 1.5 % from 1 January 2026 and prints no amounts.
**robots.txt of every cited row** checked again (4,144 rows, 1,421 addresses): closed only academictransfer.com (allowed by the exception in `sources/BATCH_BOOKS_2_3_8.md`) and, at the time of the check, sepg.pap.hacienda.gob.es, replaced since.
**US pay.** National percentiles in `scipay:us-*` and `farmp:us-*`: 10th percentile, a quarter and half of the way, median; for farm and garden trades 10th, 25th, 50th, 75th. City and state posts kept in the tables where no national figure
names the job: zookeeper (Albuquerque; the national group is all animal caretakers), botanist (Washington State), seismologist, horticulturist, GIS analyst (the national group is all other computer occupations), waste management officer, water resources manager, science communicator, beekeeper.
**Brazil, India, Indonesia.** State or district rows stay where the law itself sets pay by state or district (regional minimum wages in Brazil, district minimums in Java).


## Stint 11 (2026-12-23): corrections after the page reader

Findings: `sources/notes/book8-step3-findings.md`, every line marked FIXED, REJECTED or LEFT.

**New ledgers.** `study-french-research-pay.md` (`frpub`): index pay and published yearly bonuses of the French public research bodies; the sums are estimates (E). `study-science-licences.md` (`scilic`): licence rules read at official sources.
`study-sciences-schools.md` got the UCLA rows `scist:us-ucla-*` (applicants and share admitted, third-year entry, fall 2025), used in place of Cal Poly and of national counts of doctorates.

**Licence check.** Brazil (federal acts read at camara.leg.br, council of Mato Grosso): geologist, meteorologist, oceanographer, engineer and agronomist, forest engineer. United States: American Geosciences Institute (list of states, 2021), California (geologist, geophysicist, hydrogeologist, forester),
Maine (forester; geologist and soil scientist). Great Britain: certificate for pesticides, hse.gov.uk. Where nothing was found the line reads "None found".

**Pay bases changed.** France: research rows of 7--16, 19--21 and others, index plus bonus. Netherlands: university and agreement scales one kind (A); farm manager on the farm agreement. United States: zoologist and chemist on national percentiles; water resources manager at ten years a section head in Oregon.
United Kingdom: no cell below GBP 24,780 (full-time year at the legal minimum); gardener at ten years on Aberdeen's scale alone. Indonesia: arborist and landscape gardener on Semarang's minimum like the gardener, forestry worker on Blora's; civil-service pay stays basic pay and the box says so.
Brazil: mining agency for geologist and mining geologist; the boxes of the farm trades say that the later cells are means of agribusiness.

**Access log.** Open: insee.fr, camara.leg.br, bpelsg.ca.gov, americangeosciences.org, onetonline.org, legislature.maine.gov, crea-mt.org.br, hse.gov.uk, admission.ucla.edu, ucla.edu, jdih.kehutanan.go.id. No connection: planalto.gov.br, confea.org.br. 403: bof.fire.ca.gov, maine.gov, borf.ms.gov. Certificate error (not bypassed): op.nysed.gov. Time-out: llr.sc.gov.

**For the shared tools.** `tools/pay_check.py` takes 23,132 (35 hours) as British floor; the book uses 24,780, a full-time year. The script was not changed.

**Whole-book sweeps at the end of the stint.** One form for shares in figures (`NN~\%`), `\nodata` for every cell without a figure (so `pattern_check.py` no longer counts them under "no-figure cell"), the highest and lowest country named again in the glance box
where it changes between the start and the tenth year (24 chapters), lower-case route cells in Part 4, no "middle grade" in the length column. Analytical chemist: the Indonesian row is total pay (`+`), its second cell an estimate (`anac:id-est-2-3`).
**Page look.** Pages with more than eight new word groups at full size, the others as contact sheets for layout.
