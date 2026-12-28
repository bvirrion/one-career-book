# Book 14, half A, notes --- Academies (writer's log)

## Scale library (Step 0)
All in `sources/ledger/study-14a-pay.md` (`acaapay`). Per country:
- FR: INSEE-BTS2023 bands by age: 531A police constables, 531B municipal police, 531C prison officers, 522A / 451C customs, 452A police inspectors and officers (452B unusable, 114 jobs in the 6-8k band). Army: brochure of sengager.fr (pay after one year, gross).
- ES: state base pay + level by rank + general component (police: only the amounts of 2005 are in RD 950/2005; armed forces: amounts of end 2024). No official total found for the national police: sum of the published components = E.
- UK: police scale in force since September 2025 used (the 2026 determination was not found; PRRB recommendation in the row).
- IN: `scipay:in-l3` constable of central forces, `in-l6` sub-inspector, `in-l10` officer. SA: no official military scale could be opened; estimates from the general civil-service scale `scipay:sa-g4` (secondary school) to `sa-g8`.

## Hosts checked (robots.txt, terms)
- ambtenarensalaris.nl: open; disclaimer of 20 October 2026 read, no ban on automated reading or AI.
- CLOSED by robots.txt: sup.es, reclutamiento.defensa.gob.es, nezams.com, web.gencat.cat (Mossos pay table).
- Refused (403 or challenge): dfas.mil, militarypay.defense.gov, navy.com, politie.nl, kombijde.politie.nl, gendarmerie.interieur.gouv.fr, police-nationale.interieur.gouv.fr, devenirpolicier.fr, defense.gouv.fr (script challenge), peraturan.bpk.go.id, fab.mil.br, khaleejcalculators.com (429 and browser check).
- No answer: laws.boe.gov.sa, moi.gov.sa, peraturan.go.id, jdih.bpkp.go.id, djpb.kemenkeu.go.id.
- capsulaa.sa, wdeftksa.com, simula.pt, redopositor.com: private copies, not used.

## Searches done, sources refused, gaps (careers 1 to 12)
- Closed by robots.txt: spa.gov.sa, wetten.overheid.nl, open.overheid.nl, interior.gob.es, bsf.mha.gov.in, tniad.mil.id, ppid.tniad.mil.id, tweedekamer.nl, dre.tretas.org.
- 403, captcha or robot check: kombijde.politie.nl, politie.nl, commonslibrary.parliament.uk, researchbriefings, careers.homeoffice.gov.uk, my.gov.sa, vunesp, senado.es, police-nationale.interieur.gouv.fr, gendarmerie.interieur.gouv.fr, bphn.go.id, tribratanews (kepri, babel), college.police.uk, justica.gov.pt, cbp.gov, rectt.bsf.gov.in, mi5.gov.uk, sis.gov.uk, cni.es, sirp.pt, sis.pt, jobs.service.gov.uk, met/kent/northwales/essex.police.uk, cityofcaldwell.org, idahoworks.gov, illinoisjoblink.illinois.gov, jobsgopublic.com (robot check, not passed).
- Certificate errors (never bypassed): aima.gov.pt, imigrasi.go.id, humas.polri.go.id, slprbassam.in, bprd.nic.in, policiajudiciaria.pt, nazaha.gov.sa, jkssb.nic.in, jateng.kemenkum.go.id, korlantas.polri.go.id, dar.nauss.edu.sa, egazette.gov.in.
- No answer: findajob.dwp.gov.uk, ssc.gov.in, cbi.gov.in, psp.pt, moi.gov.sa, jobs.sa, stats.gov.sa, kfsc.edu.sa, penerimaan.polri.go.id, peraturan.go.id, svpnpa.gov.in, iscpsi.pt, dges.gov.pt, portal.prf.gov.br, sede.diputacionalicante.es, himachal.nic.in and others (named in the ledgers).
- Not used although open: documents marked RESTRICTED or TERBATAS (Indian police academy handbook, Indonesian border study); BOE and PIB pages that list named persons (BOE-A-2026-19338, BOE-A-2026-15042, PRID 2235922). Persons named in other pages are not named in the book.
- robots.txt answers 403 but the page is served normally (UNKNOWN in `robots_ok.py`): ensp.interieur.gouv.fr, fsl.delhi.gov.in, traffic.delhipolice.gov.in, homeguard.delhi.gov.in, goa.gov.in, nii.res.in, assets-hmicfrs.
- Private site read for an official vacancy: binnenlandsbestuur.nl (vacancy of the town of Tilburg; robots open); terms read 2026-12-23, 19.30 (binnenlandsbestuur.nl/algemene-voorwaarden-privacy-statement, /colofon, sijthoff.nl/algemene-voorwaarden): ordinary copyright (no copying or publishing without written permission; right to view and consult the data), nothing on robots, scraping, text and data mining or AI; robots.txt open. Rows kept: single facts of a town's vacancy, no text copied. Same finding for the rows of half 11B. governmentjobs.com: job bulletins of cities and states only.

## Searches done, sources refused, gaps (careers 13 to 23)
- Closed by robots.txt: reclutamiento.defensa.gob.es, tniad.mil.id, ppid.tniad.mil.id, rekrutmen-tni.mil.id, usna.edu, careersinthemilitary.com, congress.gov, wetten.overheid.nl.
- 403: army.mod.uk, jobs.army.mod.uk, royalnavy.mod.uk, recruitment.raf.mod.uk, committees.parliament.uk, hansard.parliament.uk, navy.com, navy.mil and its schools, army.mil, usace.army.mil, war.gov, dfas.mil, gao.gov, cbo.gov, usafa.af.mil, 176wg.ang.af.mil, bls.gov, marinha.mil.br, agencia.marinha.mil.br, concursos.marinha.mil.br, fab.mil.br, lagendarmerierecrute.fr, gendarmerie.interieur.gouv.fr, st-cyr.terre.defense.gouv.fr, emploi-collectivites.fr.
- Certificate errors (never bypassed), reset or no answer: ciopesp.eb.mil.br, copesp.eb.mil.br, sgex.eb.mil.br, bdex.eb.mil.br, ebrevistas.eb.mil.br, espcex.eb.mil.br, esa.eb.mil.br, ingressonafab.fab.mil.br, fab.gov.br, home.army.mil, saffm.hq.af.mil, myairforcebenefits.us.af.mil, todaysmilitary.com, joinindianarmy.nic.in, joinindiannavy.gov.in, agnipathvayu.cdac.in, afcat.cdac.in, nda.nic.in, rect.crpf.gov.in, ssc.gov.in, law.jk.gov.in, mod.gov.sa and its recruitment sites, etremarin.fr, recrutamento.exercito.pt, kodiklatal.tnial.mil.id, kopassus.mil.id, presidenri.go.id, penerimaan.polri.go.id, peraturan.go.id, kemenimipas.go.id, www3.al.es.gov.br, www2.werkenbijdefensie.nl.
- Page served without text: most of defense.gouv.fr, tni.mil.id. werkenbijdefensie.nl: job text read from the JobPosting data of the page itself (`tools/jp.py`).
- Special forces operator: only public recruitment, selection, training length and pay; nothing on methods or equipment. Brazil and Saudi Arabia: no page readable.
- Indonesian and Brazilian ceremony pages name officers; no person is named in the book.

## Why pay rows look alike
- France: the same INSEE band for all state police constables. Brazil: the federal police scale serves detective, border guard, immigration officer, forensic technician and cybercrime investigator. Spain: State scale by level. Indonesia: civil-service grade II/a or police ranks. Saudi Arabia: assumed civil-service grades. `pay_twins.py 14`: no pair alike in seven or more countries.

- Armed forces (careers 13 to 23): one published scale covers several careers, and the measure boxes say so. Per country:
  - Soldier, sailor, marine: ES (RD 1314/2005: same base pay, level and general component for soldier, sailor and marine infantry), ID (PP 6/2024: Prajurit Dua and Kelasi Dua have the same amounts), US (basic pay table of all services, grades E-1 to E-9), UK (one table for the other ranks of the three services), IN (Agniveer terms identical in the three services; then level 3), FR (only the distribution of all enlisted members of all forces is published), SA (same assumed grade 3). NL has its own navy scale; PT and BR publish the first pay of the marine. IN: no source found says whether a separate corps of marines exists; the text says that none was found, the row is the sailor's pay as four E cells (the tool does not accept a country with four empty cells).
  - Army, naval, air force officer and military engineer: ES (lieutenant, same table), PT (portaria: alferes and guarda-marinha share a position), BR (Lei 15.167: one table by rank), IN (level 10 with military service pay for all services), ID (Letnan Dua, one table), US (grades O-1 to O-3), UK (OF1 to OF3, one table), SA (same assumed grade 8). NL navy has its own scale. FR: distribution of all junior officers; published net pay for the air force officer and gross pay for the infrastructure officer. The engineer differs in BR (starts as first lieutenant), IN (technical allowance), FR (published pay of the job); in NL the vacancies of engineer and air force officer advertise the same 4,200 to 5,600 euros and the same scale of all officers follows.
  - Gendarme and police officer differ except where one national scale exists (BR military police, ID police ranks).

- NL entry pay from the Defence vacancies (five careers) is labelled S, as the French army's published job pay: the State's own published pay for the post; A would print "collective agreement". The upper end of a vacancy can be above the later scale steps, because the vacancy does not say what it contains.

## Weakest estimates
- Armed forces, FR: a distribution of all forces placed on years of service. SA: assumed civil-service grades 3, 4 and 8. Special forces operator: BR (sergeant assumed, no page readable), UK (rank and level of special forces pay assumed at every point). Military pilot: UK rank for the flying supplement, FR net pay converted to gross. Air force officer: FR net to gross with the ratio of the high committee's report. Prison governor: NL, FR, BR, ID, SA assumed grades. Gendarme: FR and BR later points. Officers of all services: rank after 5 and 10 years assumed in NL, PT, BR, ID, US, UK.
- Saudi Arabia, all twelve careers (assumed grade of the general scale).
- Intelligence officer (28 E): the services of FR, NL, ES, PT, SA do not publish pay. Immigration officer (25 E): NL, PT, IN, SA assumed scales. Customs officer 21 E.
- Community support officer: Spain is the legal minimum because the town prints no amount; US later steps assume 5 per cent a year in one Californian city.
- Indonesia, border guard: army ranks. NL, cybercrime: scale 8 assumed. UK, cybercrime: four fixed rates of the crime agency read as years.

## Searches done, sources refused, gaps (careers 24 to 29)
- Closed by robots.txt: usni.org, reclutamiento.defensa.gob.es, comum.rcaap.pt.
- 403: navy.com, api.army.mil, apps.dtic.mil, pacom.mil, agencia.marinha.mil.br, sccd.royalnavy.mod.uk, recruitment.raf.mod.uk, army.mod.uk, questions-statements.parliament.uk, committees.parliament.uk, alu.army.mil, af.mil, aetc.af.mil, fab.mil.br, nationalguard.com.
- Certificate errors (never bypassed): sgex, cporbh, aman, esslog and ead.33bimec (all eb.mil.br), eb.mil.br, cidium.ium.pt.
- No answer or page missing: indianarmy.nic.in, indianairforce.nic.in, eparlib.sansad.in, fab.gov.br, pusdikintel (500), pmpp-tni (404), metc.mil, jbsa.mil, psmchs.edu.sa, idsa.in (404).
- Saudi Arabia: no page on training or pay readable for any of the six. Only public recruitment, pay, training and selection facts are used; nothing on methods or weapon use.

## Why pay rows look alike (careers 24 to 29)
- Enlisted scale of all trades (military medic, combat engineer, drone operator, as soldier): ES, PT, BR, IN, ID, US, UK one table by rank; SA same assumed grade. FR and NL publish pay for the job itself (combat engineer, drone operator).
- Officers' scale (military intelligence officer, military logistics officer, as army, air force and naval officer and military engineer): ES, PT, BR, IN, ID, US, UK one table by rank; NL one scale of officers and the same advertised pay; FR distribution of junior officers; SA same assumed grade.
- Fighter pilot = military pilot in all ten countries: flying allowances are not split by type of aircraft in any source read. The measure box says so.
- Pairs of `pay_twins.py 14` on 2026-12-23: 19, all inside the armed forces and all covered by the two lists.

## Weakest estimates (careers 24 to 29 and marine)
- Marine IN (sailor's pay assumed, four cells); all SA rows; FR later points (distribution of all forces placed on years of service); ID, BR and US ranks after 5 and 10 years; fighter pilot, 20 E, as military pilot.

## Corrections of stint 3 to accepted chapters
- soldier: "infantry had the most, 806" was wrong; recounted in BOE-A-2026-436: infantry 1,780, signals 407, artillery 335 (row `acaapay:es-trop-spec`).
- number_check flags of careers 1 to 12: gone through, no wrong number; most are ages, years and dates in table cells, and row identifiers that contain a number.
- An `.aux` file of the half cut off by an interrupted build stops the next one ("File ended while scanning"): delete that one file and build again.

## Tools
- Careers 13 to 29: `spec/<slug>.py` and `tx/<slug>.txt` are still the masters (`chk.sh <slug>` rewrites the `.tex` file); `offbase.py` holds the officers' pay shared by careers 16, 18, 19, 20 and 21.
- Careers 9 to 12 were written from `book14a-research/tools/spec` and `tx`; the `.tex` file is the master since the `\cref` pass, so do not run `tw.py` on them again.
- `book14a-research/pages/`: texts of pages worth reusing (Dutch municipal agreement, Justis, PP 16/2018, Zaragoza pay amounts 2026, Lei 13.022 ...).

## Datasets that would fill a gap (never fetched)
- None proposed.
