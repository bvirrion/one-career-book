# Book 14, half B, notes --- Academies (writer's log)

## Scale library (Step 0)

- Fire services: `sources/ledger/study-14b-pay.md` (`acabpay:`): UK NJC 2026, NL safety regions 2026 (scales 6 to 11), ES Córdoba consortium 2026 plus state amounts, PT statute (levels, supplement) plus pay table 2026, BR Paraná 2024, IN ISRO and NDMC levels. FR: INSEE BTS2023, PCS 533A by age (the public grid starts below the minimum wage and leaves the bonuses out). ID: civil-service II/a (`scipay:id-pns2a`). SA: general civil-service scale (`scipay:sa-g*`), kind E. US: BLS.

## Hosts checked (robots.txt, terms)

- Closed by robots.txt: recrutamento.cm-lisboa.pt, bombeiros.mt.gov.br, sis.cbm.rr.gov.br, spa.gov.sa, ctt.pt.
- Refused (403 or 418): interieur.gouv.fr, madrid.es, cdg35.fr, my.gov.sa. No answer: laws.boe.gov.sa, moi.gov.sa, 998.gov.sa, peraturan.go.id, smartcity.jakarta.go.id, sainikwelfare.meghalaya.gov.in, nfc.gov.in, cbm.sc.gov.br. comunidad.madrid: 404 to curl. diariodarepublica.pt: pages without text (copies of the acts on madeira.gov.pt are readable).
- bls.gov: curl refused, WebFetch served.

- Stint 2, closed by robots.txt: nav.pt, npas.police.uk, vacatureplaats.nl, aerocontact.com, helijobs.net, jobs.localjobnetwork.com, sitava.pt, nusi.org.in, www.shipindia.com.
- Stint 2, refused (403, 410 or robots check): lvnl.nl, payscale, emploi-collectivites.fr, bls.gov, scilly.gov.uk, arjoblink.arkansas.gov, pif.gov.sa, pilotsglobal, werkzoeken.nl, flightdeckfriend, cdc.gov, skyborne careers, studentjob.es, wayman.edu, careercenter.aiaa.org, careerbuilder.com, charityjob.co.uk, affairesjuridiques.aphp.fr, flydenver.com, totaljobs, tsa.gov, careers.edinburghairport.com, jobs.service.gov.uk, schiphol.nl, msc.usff.navy.mil, usmma.edu, dco.uscg.mil, marinha.mil.br, stipjakarta.ac.id, nma.edu.sa, pennarbed.breizhgo.bzh.
- Stint 2, no answer, empty page or server error: gaca.gov.sa, peraturan.go.id, eparlib.sansad.in, sans.com.sa, EUR-Lex, transpetro.com.br (502), cranfield (502), careers-airmethods.icims.com, tuiflycareers, careers.klm.com, lameridionale.fr, hubla.dephub.go.id, pipsemarang.ac.id, inem.pt and enac.fr old pages, aai.aero listings, regulatorylibrary.caa.co.uk (needs a browser), catalogo.anqep.gov.pt (needs a browser). Certificate errors, not read: dgert.gov.pt, aviationjobs.me, ustranscom.mil, shipindia.com (without www).
- Stint 2, read but not used: aggregators fiche-paie.fr, legisocial, infonet, erieri, salaryexpert, naukrigulf; pontotel.com.br (titles of agreements only, asks for an e-mail); nationaleberoepengids.nl (disclaimer); pilotjobsinternational.com.
- Pages that name persons (vacancies of Seattle, San Francisco and Shetland, packs of air ambulance charities, the staff directory at the foot of dgma.gov.in, signatures of agreements): no name recorded. One result list of candidates (Politeknik Penerbangan Indonesia Curug) was closed and deleted at once.

## How careers 11 on are generated

`sources/notes/book14b-research/tools/` holds the scripts and `spec_<slug>.py` beside it the content of each career (rows, sources, pay, text). `gg` fetches pages (name and URL on standard input, robots.txt first), `mk.py` writes ledger, pay file, people file, chapter and image prompt from the spec, `bld <slug> 3` runs it with the pay table, build, checks and page sheets, `prog.py <slug>` updates PROGRESS and the group file. Paths inside the scripts point to the scratch folder of stint 2: change `S` at the top. `common.py` has the shared estimates for Saudi Arabia and Indonesia.

Traps: never a bare per cent sign in ROUTE, PLACES or BODY; pay years before 2019 have no purchasing-power factor; keep the route figure in one row of four boxes; after a new chapter, rebuild the older ones that name it so that their reference appears.

## For careers 21, 22, 26 and 27 (texts in book14b-research, files `sea_*`)

- Netherlands: full wage table with groups for engineers and captains (`sea_nl_gagetabel_2026.txt`). France: officers' minima 2025 with engineers, captains and electro-technical officers; ferry captains 2026. Spain: Nosa Terra tables with engineers and captains. Portugal: Porto Santo Line (in the ledger of the deck officer). International: ITF scale 2026 for all ranks. India: pay by deck rank from the shipping authority. United States: O*NET 53-5021 and 53-5031. INSEE: PCS 389C and 480B.

## Searches done, sources refused, gaps

- Firefighter: no official page with the pay of the Saudi civil defence (three private pages found and not used); no link between the Dutch pay scales and the post of manschap published, scale 7 assumed; Paraná's pay tables of 2025 and 2026 are named in the law, amounts not found.

## Datasets that would fill a gap (never fetched)

- None requested. Sea: no published pay for Brazilian, Indonesian and Saudi crews could be read; the international minimum for the rank is used. A second try of the Transpetro agreements (transpetro.com.br, error 502 on 2026-12-23) is worth it before career 21.


## Stint 3 (careers 21 to 29)

- Labels: percentiles of a national group placed on years by us are E (ruling of 19:20). `mk.py` sets E by itself for such American, British and Dutch rows; the spec may still say O.
- India, pilots: `helipil:in-lev` gives the levels of the state helicopter company by flight hours (500 to 5,000). At 250 hours a year a pilot reaches the third level after ten years, about 4.65 million rupees; the rows of airline, cargo and air ambulance pilot follow from it.
- Shared source lists: `tools/sea.py`, `tools/rail.py` (dict `RS`); `tools/onet.py` prints tasks and survey of an O*NET page.
- Adif 2021: the right address is https://www.boe.es/boe/dias/2021/09/09/pdfs/BOE-A-2021-14744.pdf. The bands of the traffic supervisors are in its table 17.
- Rail pay read: see `book14b-research/rail_pay.txt`.
- Pay searched once more for the weak pilots and the dispatcher. Found: union comparison of two American dispatcher agreements (twu.org), helicopter pilot of the Californian fire service (calcareers.ca.gov, calhr.ca.gov). Not found: Spanish freight pilots (the third Swiftair agreement of 2026 covers ground staff and cabin crew only), Dutch helicopter agreement (only a copy on a barred site), French state flying instructors (the scale is on a barred site; the job pages of choisirleservicepublic.gouv.fr come without text), British instructors (Skyborne vacancies closed, 410), Indian first officers (Alliance Air: pay by company policy).
- Refused or without answer: transpetro.com.br (502, again), jnport.gov.in (certificate), mumbaiport.gov.in, deendayalport.gov.in, peraturan.go.id, batamport.bpbatam.go.id, all sites of the Indian recruitment boards and *.indianrailways.gov.in (time out), delhimetrorail.com, chennaimetrorail.org, mmrcl, sar.com.sa, irshad.hrdf.org.sa, karier.kai.id, groupe-sncf.com, sncf-voyageurs.com, sncf-reseau.com, ter.sncf.com, transilien.com, ratp.fr, ufcm-unsa.fr, utpf-mobilites.fr (agreement of 2026 behind a login), careers.networkrail.co.uk (certificate expired), tfgm.com (empty), bart.gov (403), up.jobs and jobs.nscorp.com (filled, no text), diariodarepublica.pt, dgert.gov.pt, eur-lex, wetten.overheid.nl, vanoord.avature.net and nautilusint.org (robots).

## Dataset that would help (not fetched, not opened)

- "Rémunération annuelle brute des agents SNCF par métier", SNCF open data, https://www.data.gouv.fr/datasets/remuneration-annuelle-brute-des-agents-sncf-par-metier . Yearly gross pay by job; licence to check. It would replace the French branch minima of the railway careers.
