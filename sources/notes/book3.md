# Book 3 notes --- Service Trades (writer's log)

## Scale library (Step 0)

Three shared ledgers hold it; cite their rows, do not search again.

- `study-hospitality-pay.md` (`hosp`): FR HCR (avenant 36, jobs grid of avenant 30) and fast food (IDCC 1501); NL Horeca-cao
  (Staatscourant 2025-10545, pay of July 2026 calculated by the agreement's own rules) and its reference jobs (`hosp:nl-jobs`,
  `hosp:nl-jobs-hotel`: every restaurant, bar, hotel, event job); ES restaurant chains and Soria hospitality; PT restaurants and
  hotels (BTE); BR collective meals and services, Rio; IN Delhi minimum wages, central canteens, **President's House rules
  (`hosp:in-rb-kitchen`, `-bakery`, `-house`: kitchen, bakery, butler and room-attendant grades on the 7th CPC matrix, for
  careers 10--12 and 18)**; SA government scale for waiters and cooks; UK NLW and trade method; US years method.
- `study-culinary-training.md` (`culi`): cooking, pastry and bakery certificates and schools, ten countries.
- `study-bakery-pay.md` (`bakp`): FR IDCC 843 and 1267, NL bakery cao, ES Balearic, PT ACIP, BR Minas Gerais.
- `study-us-bls.md` (`bls`, main session, read-only): BLS medians, tenths, jobs and usual entry for most careers of this book. Compared
  on 2026-12-22 with careers 3--5: the O*NET figures used there are the same (chefs 62,470 and 37,900; bakers 37,160 and 28,120), so no
  cell was changed. Careers 1 and 2 use finer O*NET occupations (fast-food and counter workers; restaurant cooks) than the `bls` rows.
- Matrix cells already sourced elsewhere: `mla:in-l2` (level 2), `occth:in-cells` (level 6), `cinsp:in-incr` (3 % a year).

**Kinds:** a collective agreement is A; a legal minimum or a government scale is S (France and fast food: S, the Smic applies).
**Methods:** US `hosp:us-years`; UK `hosp:uk-trade`; Indonesia = Jakarta minimum x Brazilian ratio x Dutch growth; Saudi =
government class B 3,560/4,055/4,385 then C 5,510 (class D 5,150/5,885/6,375/7,600). NL x 12 without the 8 % allowance; ES and PT x 14
(Balearic bakery x 15); BR x 13.

## Facts found for the next careers (row them when used)

- UK ASHE 2025, full time, p10/p25/median/p75: butchers 23,157/25,991/28,813/32,061 (18k full time, 23k jobs); fishmongers mean 27,100,
  no median; catering and bar managers 22,712/26,526/30,000/36,898 (29k, 39k); supervisors 26,104; restaurant managers 31,646;
  hotel managers 37,266; waiters 22,728; bar staff 23,842; coffee shop 21,626. (Source ONS-ASHE-T20 in `study-hospitality-pay`.)
- INSEE BTS 2023, median bands: 636A butchers 19--22 20--21,999, 23--26 26--27,999, 27--34 30--34,999, 35--38 28--29,999, 39+
  30--34,999; 636B charcutiers 23--26 26--27,999, 27--34 28--29,999; 468A floor supervisors 23--26 28--29,999, 27+ 30--34,999, 55
  35--39,999; 488B establishment managers 27--38 30--34,999, 39+ 35--39,999.
- CBS 2025, EUR an hour, p25/median/p75: horeca service 11.5/16.4/18.1; butchers and bakers 23k jobs, no pay; managers of horeca, retail
  and other services 21.3/27.2/40.6; retail managers 23.1/29.4/44.7; cleaners 17.3/18.8/20.7; cashiers 8.5/13.4/17.7; shop sales
  14.4/17.3/19.2; security 20.8/24.2/29.4; care 21.8/25.5/29.5; childcare 20.4/23/26.4; sports instructors 16.6/19/24.2.
- INE EES 2022 medians: 51 16,198; 52 16,596; 55 15,978; 57 10,641; 58 16,230; 59 29,700; 77 20,603; 92 13,607; 93 15,192.
- Brazil, collective meals, Rio: butcher 2,002.00, butcher's helper 1,854.60 (`hosp:br-meals`).
- Dutch meat agreement (butchers in industry): Staatscourant 2026 no. 7874, "Vleessector 2026", zoek.officielebekendmakingen.nl.
  **The Staatscourant prints every agreement declared generally binding: the first place to look for a Dutch pay table.**
- UK National Careers Service has pages for butcher, kitchen assistant, catering manager; none for cook, pastry chef, fishmonger.
- An Indian baker's row could move from the Delhi minimums to `hosp:in-rb-bakery` (levels 1 to 3) in a later pass.

## Sources refused, barred or unread

**Check robots.txt of a new host for `ClaudeBot`, `anthropic-ai` and `Content-Signal` before the first page.** All hosts cited by
careers 1--5 and the three shared ledgers were checked on 2026-12-22, after they had been read, not before.

- **Barred, not to be used:** wageindicator.org (its terms). khn.nl and itdc.co.in: robots.txt is a condition of access, has
  `ai-train=no, use=reference` for everyone and `Disallow: /` for ClaudeBot, anthropic-ai and Claude-Web. Both had been read before the
  check; every row was removed or re-sourced. The KHN copy was also out of date (end of groups I--II).
- Allowed after the check: ilo.org (`ai-input=yes`); caib.es (closes one unrelated folder to three bots, not to Claude);
  juristique.org, ccoo.app, tripalio.fr, ghr.fr, lhotellerie-restauration.fr (no AI clause in robots.txt; legal notices read for
  the first, fourth and fifth, tripalio's terms searched for AI and robots; ccoo.app has only a privacy page).
- robots.txt itself refused (403): labour.delhi.gov.in, cloud-ng.baliprov.go.id; the cited pages opened normally.
- 403 or blocked: bls.gov, dol.gov, onisep.fr, legifrance.gouv.fr, www3.mte.gov.br, umih.fr, leginfo.legislature.ca.gov,
  ROC van Twente's file store, mu.edu.sa, qiddiya.com, portal.ifpe.edu.br, findapprenticeshiptraining.apprenticeships.education.gov.uk;
  503 sp.senac.br; empty eur-lex.
- Certificate errors, not bypassed: dgert.gov.pt, sportsauthorityofindia.gov.in.
- Not reachable: nlo.gov.sa, pnu.edu.sa, iau.edu.sa, hr.qu.edu.sa, m.mu.edu.sa, zadk.edu.sa, csdindia.gov.in, davp.nic.in, nqr.gov.in,
  sbssa.ac-versailles.fr, dges.gov.pt, sportsauthorityofindia.nic.in, app of itdc (www host).
- Not opened: a third-party copy of the IDCC 843 agreement (Legifrance refuses robots), so the French bakery classification is not used.
- Opened, no usable figure: IFB (Brazil) selection results, Poltekpar NHI performance report.

## Datasets that would fill a gap (none downloaded)

- US BLS, Occupational Employment and Wage Statistics (bls.gov, public domain): wages by occupation, industry and state. Less needed
  since `study-us-bls.md`; bls.gov refused this writer's requests (403).
- Saudi National Labor Observatory, labour-market snapshot (nlo.gov.sa, licence not read): wages by occupation; site unreachable.

## Weakest estimates

India for fast food and baking (Delhi skill classes); Saudi pastry chef and baker (cooks' government scale); all Indonesian cells (Jakarta
minimum x ratios); US cells (percentiles read as experience); UK chef (spread of all chefs); NL and ES timing of the bakers' grades.

## Shared-file needs (not changed)

None.

## Stint 2 (2026-12-22)

**Method that cut the estimates.** (1) The Portuguese labour bulletin is complete and searchable: every issue of 2025 and 2026 was
fetched once (`https://bte.dgcp.mtsss.gov.pt/completos/2026/bteN_2026.pdf`) and grepped for the job title; do the same again if the
scratch copy is gone. (2) BOE-A-2025-12598 (state agreement of collective catering) prints the pay table of every province.
(3) French grids of November 2026: juristique.org, lofficieldesmetiers.fr, legisocial.fr (its PDF is scrambled, its HTML is not).
(4) Dutch agreements declared binding: zoek.officielebekendmakingen.nl. (5) Indian canteens and President's House rules give S cells
for cooks, sweet makers, attendants (level 1), managers (level 6).

**Scales found for later careers.** PT canteens 2026/2027 (`catm:pt-26`, `catm:pt-27`: bar assistant, counter assistant, cashier,
storekeeper too); ES Bizkaia and Valencia collective catering (`catm:es-tab`, `catm:es-biz`); FR collective catering (`catm:fr-1266`);
FR confectionery shops (`choc:fr-1286`, sales staff share the classes); FR butchery and fish (`foods`); UK 5436 catering and bar managers
(`catm:uk-ashe`); BR food industry of Minas Gerais (`choc:br-mg`).

**Closed or refused (not used).** Closed by robots.txt: caib.es, bop.diba.cat, seafish.org, cfn.org.br (Brazilian nutritionists' council: its
rule on the technical head of a kitchen is therefore not in the catering manager chapter). robots.txt unreachable or 403 and
page refused: onisep.fr (this stint), findapprenticeshiptraining, plumpton.ac.uk, bbpkhcinagara, trabalheconosco.rn.senac.br;
sp.senac.br answered 503 to two pages (chocolate courses). ebalady.momra.gov.sa links end in `/download`: not opened.

**Not found.** No Dutch 2026 table of contract catering (only July 2024, base pay equal to the Horeca-cao of the same date); no course for
chocolatiers or cheesemakers in India, Indonesia, Saudi Arabia; no NCS page for cheesemaker or chocolatier.

**Weakest estimates.** Fishmonger Brazil (butcher's floor); butcher and fishmonger Saudi Arabia (cooks' cells); catering manager Saudi Arabia
(class D of the wage scale) and UK entry (25th percentile); fishmonger UK (ratio of means); Indonesia everywhere (Jakarta minimum times a
ratio or growth of another country); US everywhere (percentiles read as years).

### Stint 2, second half: the floor of 2,100 words

**Method.** The last column of a food or hospitality routes table comes from `foodr` (Brazil RDC 216, India FSS licensing rules, Indonesia
PMK 17/2024) and `foodop:eu-train`, `foodop:sa-cert`, `foodop:us-train`; lengths of courses from `foodr` too. New paragraphs come from the
same agreements and certificate sheets already saved: night, Sunday, holiday and clothing clauses, the hours of each module, the
levels of the Dutch job profiles, O*NET contexts.
**Host checks.** Open: nchm.gov.in, fssai.gov.in, scml.pt, www2.ifmg.edu.br, deltion.nl, noorderpoort.nl, jdih.jakarta.go.id,
faolex.fao.org, ficsi.in (its qualification packs answered 404), inrs.fr. robots.txt answers 403 but pages served normally: dgt.gov.in.
Closed to ClaudeBot: dual.pt. Unreachable or refused, not read: vigilanciasanitaria.prefeitura.rio, fostac.fssai.gov.in,
kurikulum.kemdikbud.go.id, saude.sp.gov.br, ifpr.edu.br, dwd.wisconsin.gov, mass.gov, besmart.uny.ac.id, cstaricalcutta.gov.in,
dol.gov fact sheet 15, onisep.fr.
**Cells still empty.** Indonesia's rule for makers of packed food (baker, pastry, cheese, chocolate, fish); fishmonger Brazil and US;
length of the Portuguese level 5 course and of the Brazilian degree (chef).

**For barista, bartender, sommelier, restaurant manager.** Saved facts to reuse: Dutch reference jobs (referentiefunctieshoreca.nl: barista-ii,
barkeeper-ii, sommelier-ii, hoofd-bediening-ii, bedrijfsleider-ii, bedrijfsmanager-iii); `hosp:nl-jobs` (barista group 4, barkeeper 4, sommelier 5);
`hosp:fr-hcr-jobs` (barman II.3--III.3, sommelier II.3--V.3, restaurant director V); `hosp:es-soria` (barman and sommelier 1,364.86; head of restaurant
1,422.04); `hosp:pt-rest-jobs` (barista VI, barman 1st and sommelier VII, manager VIII); `bls:bartenders`; NCS pages barista, bar-person,
sommelier (`head-waiter` does not exist). RNCP37379 (employé barman) is inactive. The Portuguese level 4 course Restaurante/Bar
(`waiter:pt-4`) and the Brazilian technical course (`waiter:br-tec`) cover the bar too. UK tips rules: `waiter:uk-tips`, `waiter:uk-tips2`.
**Waiter, weakest cells.** Entry rows of the US are the 10th percentile with tips; UK 10 years uses the pay of all elementary workers by age; the
Indian row is a palace pantry; the Brazilian row is a services agreement. dol.gov/agencies/whd/state/minimum-wage/tipped answered 403 in stint 2 (the row
`minw:us-tip` comes from an earlier reading by another writer).

### Stint 3: careers 13 onwards

**Closed to Claude's agents (robots.txt), not read:** doe.juntaex.es (its file was fetched in the same command as the check, then deleted
unread, nothing used), sepe.es, wsetglobal.com. **Terms forbid automated use:** salario.com.br (robots open, but its terms ban
extraction by robots and redistribution without written permission): not used in Book 3; ledgers of other books cite it.
**Refused or unreachable, not read:** pmb.ox.ac.uk, robinson.cam.ac.uk, findajob.dwp.gov.uk, jobs.service.gov.uk, vacancies.soas.ac.uk,
egazette.gov.in (certificate error), documents.doptcirculars.nic.in, portal.mec.gov.br, plone.ifmg.edu.br, tvtc.gov.sa,
alcoholpolicy.niaaa.nih.gov, prevention.nd.gov, planalto.gov.br, sommellerie-de-france.com, nchm.gov.in/node/156 (403; the public admission
page of the same course opens).
**Useful pages.** France compétences RNCP40096 (bar), 37382 (sommellerie), 37889 (BTS MHR: jobs of the three options, also for hotels);
Spain RD 685/2011 (sommelier), RD 688/2010 (restaurant service management); Portuguese agreements in BTE 6/2026, night work: restaurants
from midnight, hotels from 2:00, + 50 % (25 % up to 12 employees); lines 1304--1321 and 1897 of that issue belong to the agriculture
agreement; Dutch reference jobs print the levels below and above (group, team size, schooling).
**Weakest cells.** Sommelier: US (upper half of the waiters' wages), UK (supervisors of bars and catering), Brazil and Indonesia (Dutch ratio of
two groups), Saudi Arabia (no wine work exists; an adviser on drinks without alcohol). Bartender: Saudi Arabia (the barista's
estimate), India (Delhi minimum wages). Restaurant manager: India, Indonesia, Saudi Arabia (ratios of other countries); the US row is the
catering manager's, one occupation in the statistics.

**Stint 3, second half (hotels, careers 17--20).** Closed by robots.txt, not read: cnct.mec.gov.br, goldenkeysconcierge.co.uk. Refused or down:
peraturan.bpk.go.id (403), peraturan.go.id and jdih.pom.go.id (unreachable), sppirt.pom.go.id (503, maintenance), lesclefsdor.fr,
hotels.gov.in, mt.gov.sa. So **Indonesia's rule for makers of packed food (BPOM regulation 4 of 2024, home-industry certificate) is still
unread**: try sppirt.pom.go.id and peraturan.go.id again. No page of the National Careers Service exists for hotel receptionist (receptionist
used) or concierge (hotel porter used).
**Useful pages for the next careers.** Dutch reference jobs `hoofd-frontoffice-ii` and `supervisor-frontoffice-ii` (front office manager), the
AHP hotel agreement in BTE 6/2026 (levels VI--XV: head of reception XIII 1,334, deputy XII 1,156, group A), Spanish certificates HOTG in RD 1376/2008
(travel agencies 670 h, tourist information 690 h), Puducherry's notification of September 2024 (`hrec:in-pudu`, five grades with every job named).
**Method.** `concg:ratio` (US concierge over desk clerk, 1.1106) is used where only the receptionist has a figure; `hman:pt-ratio` (Portuguese
director over receptionist) for Spain and Brazil; `hman:nl-growth` for India, Indonesia, Saudi Arabia.
**Weakest cells.** Hotel manager: Spain and Brazil (ratios), India and Indonesia (legal minimums raised), UK 10 years (the upper percentiles are not
published). Concierge: India, Indonesia, Saudi Arabia, UK (the US ratio). Receptionist UK: receptionists of all sectors.
**Trap.** O*NET prints "Projected job openings (2025-2035)" without saying whether it is a yearly figure: not used.

## Stint 4, source log (2026-12-22)

- **Order-of-check slips, to be known**: `marinews.mahkamahagung.go.id` (robots CLOSED for Claude agents) and `travel.state.gov` (robots 403) were each
  requested once in the same command as their robots check; both answered 403, nothing was read or cited. `ifpr.edu.br` (robots 202, UNKNOWN) was requested the
  same way: empty answer, not used. `poltekpar-nhi.ac.id` was requested before any robots check, and its page carries a staff list with personal data: the
  saved copy was deleted at once, nothing used. Since then the check runs alone, before the first request.
- **balmerlawrie.com, a closed path read and cited, then removed:** its front page and careers page are open to Claude agents, its `/storage/` folder
  is closed. Two advertisements under `/storage/` had been read and gave India's pay row and several sentences in travel agent and event planner. Found
  by `robots_ok.py --ledger` at the close: seven rows, all sentences and the pay cells were removed, saved copies deleted; India is now Delhi's legal
  minimum in both. Lesson: check the full URL of each document, not the host.
- **Closed to Claude agents, not used:** fdacs.gov, abav.com.br, cnct.mec.gov.br, irctc.com, itdc.co.in, ppb.ac.id, wetten.overheid.nl,
  acheconcursos.com.br, ibamsp-concursos.org.br, disbudparpora.tanjabtimkab.go.id, ualg.pt, tourismthailand.org, lavanguardia.com,
  indianmuseumkolkata.org, victoriamemorial-cal.org, nhbf.co.uk, dir.texas.gov, balmerlawrie.com/storage.
- **Refused, unreachable or empty, not used:** gea.gov.sa, web.gea.gov.sa, scega.gov.sa, mt.gov.sa, tvtc.gov.sa, gov.sa, my.gov.sa, balady.gov.sa (Saudi
  salon and barbershop rules unread), monshaat.gov.sa, prod.hrsd.gov.sa; mice.gov.in, goa.gov.in, nqr.gov.in, iccr, asi.gov.in, tourism.rajasthan,
  indiaculture.gov.in, nationalmuseumindia.gov.in, nationalcraftsmuseum, salarjungmuseum.in, nidhi.nic.in, nstiwnoida.dgt.gov.in, eparlib.sansad.in,
  cstaricalcutta.gov.in, iato.in and tourism.gov.in PDFs (404); kemenparekraf.go.id, peraturan.bpk.go.id, peraturan.go.id, komdigi.go.id,
  asitindonesia.org, static.buku.kemdikbud.go.id, poltekpar-bali, lombokmandalika.poltekpar.ac.id, tnrinjani.menlhk.go.id, smkn3magelang.sch.id,
  smk.pusatprestasinasional.kemdikbud.go.id, ftp.unpad.ac.id; srij.turismodeportugal.pt, www2.gov.pt, diariodarepublica.pt (no text), rdpc.uevora.pt,
  dges.gov.pt, snatti.pt; sindeturdf.com.br, senac.br, sp.senac.br, cbo.mte.gov.br, mediador.trabalho.gov.br (captcha: no Brazilian agreement can be
  read), planalto.gov.br, legis.senado.leg.br, in.gov.br, camarasantos, ifpr.edu.br; legifrance.gouv.fr, travail-industrie.com, parcoursup.fr; fedme.es;
  ukwfr.nl, jobs.hollandcasino.nl, werkenbijtui.nl, werkenbijsunweb.nl, napoleongames.be; grosvenorcasinos.com, nationalcasinoforum.co.uk,
  careersmart.org.uk, findajob.dwp.gov.uk, jobs.service.gov.uk, abta.com, tuijobsuk, jet2holidays.com; leg.state.nv.us, travel.state.gov,
  smartraveller.gov.au, tourismgroup.ac.th; careers.hhmhotels.com and careers.marriott.com vacancies (404).
- **Private sites read, terms looked at:** fiche-paie.fr (terms bar systematic extraction, nothing on AI), Success at School, Deltin, loreal.com (its own
  figures, attributed). dgt.gov.in: robots.txt answers 403, documents open normally (as in earlier stints).

### Stint 4: careers 21--29

- **Scales found:** `study-travel-pay.md` (`trav`: travel agencies FR, NL, ES, PT; ASHE; guides) and `study-hairbeauty-pay.md` (`hairb`: hairdressing and
  beauty FR, NL, ES, PT, Paraná). `hairb` already serves careers 30--32: beauty coefficients in France, Spanish groups III (nails) and IV (laser, massage),
  Portuguese manicurist and beauty masseur; also `foodr:id-smk-tour`, `hairdr:in-iti`; ASHE 6222 beauticians: full-time median 24,881, p60 26,232,
  p70 27,252 (to be rowed); California: esthetician 600 hours, manicurist 400. Fitness: the French sport agreement `mtg:fr-ccns`.
- **Weakest cells:** mountain guide, places in the scale chosen by this book (fr, es, pt, br, id); tour guide pt, br, in; travel agent and event planner br,
  in, id (legal minimums); holiday representative br, in, pt; casino dealer br, id, sa (no casinos, or none legal: comparison rows), pt, uk (group 6211);
  front office manager us, uk (lower half of hotel managers), br (services agreement, not hotels), in, id, sa; hairdresser and barber br (Paraná floor),
  in, id, sa; barber fr, nl, es, pt, uk are the hairdresser's rows, because one agreement or survey covers both.

## Stint 5 (2026-12-22): careers 30--41

### Look-alike pay tables

- Mountain guide / tour guide and holiday representative / tour guide were separated by better sources of their own.
- **Barber and hairdresser stay alike in nine countries, on purpose.** One published grade covers both jobs: `fr` (hairdressing agreement, one table for
  every salon), `nl` (hairdressing agreement, one scale), `es` (hairdressing and beauty agreement, one group for hairdressers and barbers), `pt` (hairdressing
  agreement, one scale), `in` (minimum-wage class of skilled work, same trade list), `uk` (ASHE 6221 counts hairdressers and barbers together). `br`, `id` and
  `sa` share an estimate, because the searches found no pay for either job: Brazilian union agreements (Mediador captcha; pontotel.com.br lists
  SP003636/2026, MG000209/2026, ES000350/2026, RJ002152/2026 without amounts), Indonesian and Saudi pay only on barred or refused job boards.
- **Animal care worker and dog groomer** share the French agreement (one published grade, coefficient 130, for attendant, pet sitter and dog walker; the
  groomer has its own grades); their other rows differ. **Funeral director and embalmer** share one published grade in Spain (Madrid region agreement:
  "contratación … tanatoestética y tanatopraxia … conducción"); PT, BR, ID, SA/UK rows differ or are estimates from the same basis (under the limit of 7).

### Pay searches with no result (so the cells are estimates)

- **Hair, Brazil/Indonesia/Saudi Arabia:** see above. **Massage:** Brazil and Kerala only on barred sites. **Fitness:** no Dutch agreement; Saudi quota pay
  only in the press; Brazil has one town notice (São Miguel do Araguaia). **Ski:** no Spanish ski-school agreement, no Dutch ski-hall scale, no UK council
  pay; Saudi Arabia and Indonesia only news. **Lifeguard:** the Kerala document was unreachable. **Dive:** no published instructor pay in the ten countries;
  the Spanish professional-diving agreement (BOE-A-2023-24391) covers commercial divers only. **Driving:** Brazil PE000085/2026 and PR002381/2026 without
  amounts; India nothing; no Dutch agreement (CNV: "in the making" since 2022). **Dog groomer:** no Portuguese agreement; no groomer grade in the Spanish
  veterinary agreement; the Bahia pet agreements exclude service jobs; the July 2026 French pay agreement was signed, its extension not seen.
- **Animal care worker:** no Dutch agreement or published scale for shelters; no Spanish agreement for shelters or pounds; no Portuguese shelter pay (the Lisbon
  notice is CLOSED); Indian municipal tenders name the posts without wages; Dundee (404) and Sheffield council posts gone or only on job boards; Pelotas (RS)
  notice only on a news site (not used). Tehama County 403.
- **Funeral director, embalmer:** no Portuguese agreement; Brazilian agreements RS002233/2026, RS002879/2026 and SRT00121/2026 exist without readable
  amounts; India: only job boards, and the Kerala notice 391--393/2025 (used); Jakarta's municipal staff notices name other posts; Saudi Arabia: a note of
  the health ministry of 2008 without wages. The Dutch agreement names no embalmer: placed in scale 3B by this book.
- The French funeral branch has a new classification (28 April 2026, ten levels) whose own table gives the old level and position of each: that is how the
  adviser (IV-2), the embalmer (IV-1) and the master of ceremony (III-2) were placed. A pay table for the ten levels is due by 1 January 2027.

### Sources not used

- **CLOSED by robots.txt:** beoe.gov.pk, datasebrae.com.br, legal500.com, sportsskills.in, snowland.com.br, newportbeachca.gov, tweedekamer.nl,
  editions-tissot.fr, recrutamento.cm-lisboa.pt. **Terms:** sabbar.com (forbids scraping).
- **Refused:** loker.id, economie.gouv.fr/dgccrf, camden.gov.uk, osha.gov, idahoworks.gov, core.ac.uk, mobile.interieur.gouv.fr, sealbeachca.gov,
  peraturan.bpk.go.id, niws.nic.in, legifrance.gouv.fr, tehama.gov; ncbi books (captcha). **Certificate error, not bypassed:** dgert.gov.pt, fitness.nl.
- **Unreachable or gone:** balady.gov.sa, hrsd.gov.sa, monshaat.gov.sa, nqr.gov.in, peraturan.go.id, sisupar, portalelegis.alesc.sc.gov.br, planalto.gov.br,
  iiserb.ac.in, jdih.kemenpora.go.id, dsya.keltron.org, sportskerala.org, www2.gov.pt, diariodarepublica.pt (empty); 404 or 410: HSE rr623 and rr627,
  certificaat-mijn.s-bb.nl, dreets ARA, amga survey, basi.org.uk courses, iismgulmarg.in, jobs.labor.cnmi.gov, jobbank.gc.ca, icmbio, kaust,
  littletonpublicschools.net, securite-routiere.gouv.fr, coventry.gov.uk, kohenavocats.fr, careers.guidedogs.org.uk, HSE funeral pages.
- **Seen only as search results, never opened or cited:** monster, ziprecruiter, nationaleberoepengids, mijnzzp, qconcursos, payscale, indeed, glints, jooble,
  salary.com. simula.pt and pontotel.com.br opened, not cited.
- **Private sites, terms read:** salerya.fr (citing allowed), salaristabel.nl (quoting with the source), ascent-hr.com, prospects.ac.uk, juristique.org
  (no reproduction, nothing on AI; facts only), coopererpourformer.fr and abhb.nl (no copying; facts only), salaris-informatie.nl (nothing on AI),
  fiche-paie.fr (see stint 4; one page used, the branch's text). No terms page found: dcpsol.com, futurexsolutions, agrobase.com.br, tripalio.fr,
  docendo.nl, fgtafo.fr, teamleaseregtech.com, fna.fr. The agrobase.com.br copy of a notice of Santos was replaced in stint 6 by the city gazette (diariooficial.santos.sp.gov.br, open). The fgtafo.fr and tripalio.fr files are
  the signed French agreements.

### Weakest cells

dive instructor (35 of 40 estimates), ski instructor (31), fitness id, sa; massage in, br, sa; lifeguard nl, in; driving instructor nl (teaching assistants) and us
(self-enrichment teachers); dog groomer nl, pt, in; animal care worker nl (pet shops) and pt (general scale of the public service); funeral director and
embalmer pt, br, in, id, sa; embalmer nl and us (only the median of embalmers is published).
Zookeeper and stable hand are careers of other books: their agreements (Madrid zoo, Dutch zoos) were left to them.

## Stint 6 (2026-12-22): careers 42--55 (the rest of Beauty and Leisure, all of Care)

**Pay plan, decided before writing.** Each career was given an employer that publishes a scale where one was found; percentiles read as years only for
spa, yoga and riding. Two shared ledgers: `study-ny-state-pay` (`nyst`: New York State CSEA grades 5--14, PEF grades 17 and 19, grade of each title) and
`study-care-pay` (`carpay`: care agreements and public grids of FR, NL, ES, PT; Santos; Karnataka's list; UK councils; Washington home care; household-work law).

**For the closing pass over careers 1--41** (not reopened now):
- `nyst` also covers cook (grade 11), kitchen porter / food service worker (5), housekeeper (7), barber and beautician (8), lifeguard (5), animal caretaker (5).
  These US cells are still percentile estimates in careers 1--41.
- City of Boulder pay plan (`childc:us-boulder`; `leis`) for fitness instructor and lifeguard.
- Portugal, CNIS agreement (`carpay:pt-scale`, `pt-levels`): cooks and kitchen helpers, barber-hairdresser, laundry.
- France: public grids on juristique.org (town and hospital posts) and amendment 33 of IDCC 2264 for hospital kitchens.
- Netherlands: hospital agreement FWG 5--45 from 1 August 2026 (FNV copy, page 139 on); nursing homes from 1 July 2026 (KNR table).
- Spain: Extremadura's health service table 2026 (SES) lists cooks, kitchen helpers, laundry staff, drivers and porters with yearly totals.

**Searches logged as empty:** Dutch and Spanish riding-school agreements; Brazilian public posts for riding or yoga; the ÉCLAT coefficient of a yoga teacher;
Saudi licence for yoga; Saudi pay of care, childcare, home-care and domestic workers (agencies and news only; nor the Indonesian or Philippine minimum on
kp2mi.go.id or dmw.gov.ph); honoraria of Mission Vatsalya (house mother, about 14,564 rupees) and IPSrC homes (only job blogs); Jakarta's PJLP pay; NJC table of
2026; domestic-work minimum of Kerala, Tamil Nadu, Rajasthan; the level of a nanny in the French household agreement; an official Portuguese page on domestic
service; the FWG group of a Dutch patient porter or care home manager; English council posts for a manager of a home for older people; Brazilian ILPI
coordinator; US city or county pay grade of a childcare director; Spanish rules for ``madres de día'' (only associations and press).

**Refused or closed:** robots CLOSED: ffe.com, mboraad.nl, kinderopvang-werkt.nl, carapicuiba.sp.gov.br, simulateur-emploisalarieduparticulieremployeur.fr,
cemea-idf.org, sjp.pr.gov.br, itu.sp.gov.br, open.overheid.nl. Refused: osc.ny.gov, maricopa, dhs.goa.gov.in, legifrance, travail-industrie.com, bls.gov,
service-public.gouv.fr F12562/F395/F12649. Certificate error, not bypassed: jharkhandhighcourt, pessoas2030.gov.pt, scw.dosje.gov.in. No answer or empty:
uknetpay.co.uk, carmarthenshire, medecinethermale.fr, zonecollege.nl, sisupar, net-particulier.fr, hrsd regulation page, laws.boe.gov.sa,
eparlib.sansad.in, mphc.gov.in, himachal.nic.in, wcd.odisha.gov.in, deogarh.odisha, socialjustice.gov.in, jobs.service.gov.uk, findajob.dwp.gov.uk, SBB PDFs for
helpende and pedagogisch werk, comunidad.madrid, mds.gov.br, opwdd vacancies, repositori.kemendikdasmen.go.id, planalto.gov.br lcp150, nsp.org.in,
rotass.cnis.pt, diariodarepublica.pt, orientation.bretagne.bzh (browser check), metiers.anfh.fr/05R30 (404), ocfs.ny.gov, licensingregulations.acf.hhs.gov
(empty text), www2.gov.pt (502). robots of dgt.gov.in answers 403 (UNKNOWN); the spa syllabus was served normally and is cited.
A NILD notice of June 2026 names an applicant: closed at once, not cited.

**Private sites, terms:** juristique.org (no reproduction; nothing on AI; facts only), seiu775.org, inepam.org.br, fbz.nl, greater.jobs, myjobscotland.gov.uk,
isgh.org.br: no clause on AI or automated reading found in what was served; facts only. The notices of Dumfries, Aberdeenshire, Portree and Dukinfield name a
contact person: no name was recorded.

**Weakest cells:** childminder (26 of 40 are yardsticks from employed work, because most are self-employed), yoga (27) and riding instructor (29); care home
manager br, id (minimum times the Spanish ratio director to carer) and sa (hotel manager); nursery manager fr (educator's scale), id (Dutch ratio), us (city lead
to national median); domestic worker and nanny sa (class A as an upper mark); all Indonesian cells (Jakarta's minimum wage, 54 of 56).
Spanish care assistant and disability technician: the agreements' base lies under the 2026 legal minimum, which is printed instead.

**Working tools of stint 6**, kept in `sources/notes/book3-research/tools/` (they expect the scratch folder named inside them): `mkch.py spec/<slug>.txt` writes ledger,
pay CSV and table, people file, image prompt and chapter from one spec and prints missing or unused rows, empty cells and the word count
(`spec-model-nursery-manager.txt` is a model); `add.sh <slug> <after>` adds the input line; `get.sh` asks `robots_ok.py` before each request; `pages.sh`
renders a chapter; `build.sh` uses the Book 3 lock `build3.lock`. For careers 45--55 a change goes into the spec if the scratch folder still exists; if
not, edit the chapter, ledger and CSV directly.

## Stint 7 (2026-12-22)

**Repair of 42--55.** The fault was invented colour outside "A working day". The same fault is likely in careers 1--41 and has to be looked for at the
closing pass: "What is hard", "What people like", "What experience changes", first lines of sections, **captions of the two figures**, the box "How this pay is
measured", glance lines, "Related careers". Ledger ids must stand in a `% ledger:` comment, never as `{{id}}` in the chapter: grep `{{` before a build.

**Pay plan, Retail (56--63)**, so that no two neighbours share a table:

| career | fr | nl | es | pt | br | in | us | uk |
|---|---|---|---|---|---|---|---|---|
| cashier | IDCC 2216 level 2 to 3 | food shops, group B | Lidl, group 3 | Porto commerce, cashier 3rd class to principal | Itajai floor + cash allowance | Delhi minimum | commissary GS-4 | ASHE cashiers |
| sales assistant | IDCC 1483 (clothing) | non-food, group C | textile chains, groups 5 and 4 | Setubal commerce, caixeiro | Itajai / Ceara floor | Karnataka, unskilled to semi-skilled | BLS percentiles | ASHE sales assistants |
| visual merchandiser | IDCC 675 (chains) | non-food, display D/E | department stores | Porto, vitrinista 1,090 | ratio | Karnataka designer | BLS | ASHE visual merchandisers |
| florist | IDCC 1978 | non-food, garden centres | florists' agreement | Porto, florista | ratio | Karnataka horticulturist | BLS floral designers | ASHE / NCS |
| car salesperson | IDCC 1090 | motor trade | -- to find | -- to find | commission rules | Karnataka sales executive | BLS vehicle dealers | ASHE vehicle sales |
| store manager | IDCC 2216 level 7 | non-food F/G | Lidl, group 2.1 | Setubal, gerente | ratio | Karnataka, highly skilled | BLS supervisors | ASHE retail managers |
| bookseller | IDCC 3013 | non-food C | -- to find | APEL--SITESE, livreiro 1--6 | ratio | Karnataka | BLS | ASHE sales |
| phone repair | IDCC 1686 | -- to find | metal trades | -- to find | ratio | Karnataka mechanic | -- | -- |

**Pay plan, Security and cleaning (64--74):** security guard IDCC 1351, cleaner IDCC 3043, both read on juristique.org; window cleaner PT 945 against cleaner 925
(facility services 2026, level VI against IX); pest control IDCC 1605 and GROQUIFAR 2026; laundry IDCC 2002; India: Karnataka counts guards, sweepers and
washermen as unskilled, security supervisors as skilled; Saudi Arabia: classes A to C of the government's wages scale.

**French legal minimum:** 1,897.35 a month from June 2026 is above many low steps of IDCC 1483, 675, 3013, 1090, 1686, 1605 and 2002: it is printed instead.

**Refused or closed in stint 7:** montgomerycountymd.gov (closed to Claude agents), prod.hrsd.gov.sa (does not resolve), legifrance; no page (404):
careers-service profiles of care assistant, retail assistant, checkout operator, car salesperson, store manager, bookseller, phone technician, shelf filler and
shopkeeper; kiesmbo.nl under the guessed names; the job sheet of a university institute at Thionville on cashiers.

**What the Retail plan became.** Visual merchandiser: FR the display line of IDCC 1483. Florist: NL the flower shops' own agreement, ES the florists' agreement
with 15 payments; the agreement of 9 July 2026 for French florists was not yet extended by decree, so the older amounts stand (`dogg:fr-pay`). Car salesperson:
ES the agreement of Seville, NL legal minimum and CBS, PT an estimate (motor-trade agreement not found). Store manager: FR managers of IDCC 1483, ES the span from
the textile chains to Lidl. Bookseller: NL the bookshops' own agreement 2025--2027 (group 5 of 9 chosen here), PT APEL--SITESE, ES department stores as an
estimate (no agreement of bookshops found). Phone repair: FR IDCC 1686 (2025), ES the Madrid metal agreement, PT the electrical goods industry, NL group D of the
non-food table, SA class C, US the computer repairers scaled by the spread of retail pay, UK SOC 5244.

**Weakest cells of Retail:** Indonesia everywhere (Jakarta minimum raised by the steps of the civil service); Saudi Arabia everywhere (quota threshold or a
government class); visual merchandiser in BR and US; car salesperson in PT; phone repair in NL, PT and US, where no source names the job; UK bookseller at the legal
minimum, since the Prospects figures (17,000 to 25,000) lie below or beside it.

**Refused or empty, second half of stint 7:** tescoplc.com and larioja.org 403; corporate.lidl.co.uk 404; jdih.kemendag.go.id closed; peraturan.go.id, nqr.gov.in,
repositori.kemendikdasmen.go.id time-out; www.sp.senac.br and beta.unipune.ac.in do not resolve; eur-lex.europa.eu answers 202 with an empty page (the
Commission's own pages on phones and on the repair directive are open); cpsc.gov 403; hrsd.gov.sa news pages 404, its PDF of decision 1592 open; the Pronatec
course guide on gov.br 404; nielit.gov.in PDF empty; asdc.org.in PDFs 404; NCS has no page for car salesperson, bookseller or phone technician; the
kwalificatieregister of s-bb.nl shows an error page. An IFMG course plan for florists lists staff by name: closed, deleted, not cited.

**Security and cleaning, figures already read (not yet in a ledger unless `cleanpay`):** UK full-time 2025 (ASHE table 14): security guards 33,829 (lowest tenth
23,710, highest quarter from 39,100); parking and civil enforcement 29,555; cleaners 24,174; window cleaners 29,137 (mean); launderers 23,506; pest control 28,317;
caretakers 28,841. NL 2025 an hour (CBS: lowest quarter / median / highest quarter): security 20.8 / 24.2 / 29.4; cleaners 17.3 / 18.8 / 20.7. France, laundries (IDCC
2002): 1-1 1,823.03 to 3-1 1,886.65, dry cleaners A1 1,823.03, B1 1,856.08, C1 1,898.37 (juristique.org/conventionnel/salaires-blanchisserie-laveries-2026).
Portugal: GROQUIFAR 2026 for pest control, levels I 1,637 to XII 948, classification to read; window cleaner is level V, 950, of the facility services. Brazil:
`hosp:br-serv` cleaner 1,730.75, watchman 1,917.71, pest controller 1,973.47. India: Karnataka counts unarmed guards, sweepers and washermen as unskilled,
security supervisors as skilled (`leis:in-kar`).


**For the next writer, layout of a spec:** `@@map` line 1 is the step *before* the job, line 2 the job itself (the dashed arrows start there), lines 3 and 4 the
next steps. `pages.sh <slug> 18`: the PDF page is the printed page plus 18. Items of `@@cond` begin with a capital letter after the colon.

## Stint 8 (2026-12-22): careers 64--74 and the closing pass

### Sources closed by robots.txt (not read, not cited)

findect.org.br (so the rise of August 2025 at Correios is not used), khn.nl, rulebook.sama.gov.sa, www.darlington.gov.uk, wetten.overheid.nl,
repository.unpar.ac.id, doe.juntaex.es. `robots_ok.py --ledger` on the eleven ledgers and `study-security-cleaning-pay`: no CLOSED; UNKNOWN for dgt.gov.in,
app.leg.wa.gov, ibfc.org.br (their robots.txt answers 403) and ses.sp.bvs.br (unreachable at the check).

### Refused, unreachable or empty (no other copy sought)

- 403: a cnfpt.fr PDF, politie.nl, www.osha.gov, findapprenticeshiptraining, royalmail.com (dogs). Captcha or bot check: www.ecfr.gov, www.anses.fr.
- Certificate error, not bypassed: www.dgert.gov.pt, webrecruitment.stoke.gov.uk. Login: caderno técnico limpeza SP on gov.br.
- Connection: planalto.gov.br decree 13.012, www2.gov.pt (ficha), emel.pt PDF, peraturan.go.id, textilescommittee.nic.in, hr.uw.edu, upload.indiacode.nic.in,
  psp.pt manual, gov.br PF manual, balady.gov.sa, jobs.service.gov.uk, findajob.dwp.gov.uk.
- 404: justis.nl producten, nqr.gov.in, moi.gov.sa, mha.gov.in PDFs, hse.gov.uk (musculoskeletal, laundry, biocides), inrs TI-TS814, comunidad.madrid renewal page,
  Indiapost PM_MG_RR.pdf.
- No text in the file: diariodarepublica.pt lei 35/2019, legifrance JORFTEXT000035085141, siakpel.kemkes.go.id PDF, two comunidad.madrid PDFs (bocm-20251210-24,
  main_21-05-2024), gestiona.comunidad.madrid decree page, utilities.cept.gov.in id=11924 (11934: OCR too poor).
- Not opened because the link is a download: OPM special-rate PDFs, the CSV files of SIA licence numbers on gov.uk.

### Documents naming private persons

- https://www.bocm.es BOCM-20250228-26.PDF turned out to list people who passed the Madrid access-control test. The local copy was deleted at once by name;
  nothing was cited. BOCM-20260512-24.PDF was fetched by mistake, not read, and deleted by name.

### Dataset that would fill a gap (not downloaded; needs the user's approval)

- Correios (Brazil), pay table, XLSX: https://www.correios.com.br/acesso-a-informacao/servidores/arquivos/tabela-salarial-atualizada-02-12.xlsx. It would replace the
  Brazilian estimates after entry in postal worker.

### A link that breaks the rule on downloads (stint 6, found at the close)

- `childc:us-boulder` cites a pay plan at https://bouldercolorado.gov/media/15414/download. It is a PDF, but the brief bars every link ending in `/download`. It feeds
  the US cells of childcare worker and childminder and is cited in nursery manager. Left in place and reported to the coordinator, who decides.

### Weakest cells

- Private investigator: 39 of 40 estimates; no pay rule for the job found in Indonesia, Saudi Arabia or Portugal.
- Close protection officer: 28 estimates; only Spain and Brazil have a line for bodyguards, Portugal pays them as guards.
- Door supervisor: India is the legal minimum of guards at every point; the United Kingdom is the whole group of guards.
- Pest control: Netherlands, India, Indonesia and Saudi Arabia are all estimates. Laundry: Brazil all estimates.
- Security guard, CCTV operator, door supervisor in India: the legal minimum at all four points.
- Cleaner and laundry worker, United Kingdom: the medians lie below the legal minimum of 2026, which is printed instead.
- Parking, Spain: the table of 2024 lies below the legal minimum of 2026, which is used.
- The scale of New York State, now used for five careers, lies above the national medians; the box "How it is measured" of cook says so.


### Tools kept in `book3-research/tools/`

`mkch.py` writes the ledger, pay file, table, people charts, image prompt and chapter of careers 45--74 from `spec/<slug>.txt`, and overwrites hand edits: change the
spec with `patch.py`. Exception: the `\cref` of domestic worker was added by hand after its last run. `gaps.py` lists pages with a gap or a short foot, `dup.py` repeated
sentences inside a chapter, `qual.py` the sentences without a number beside the ledger rows. `colour_fix.py` and `uspay.py` are done and not to be run again.

## Stint 9 (2026-12-22): closing pass

- **`tools/number_check.py 3`:** 199 blocks at the start, all looked at with their ledger rows. About 70 needed a change: some ten sentences were wrong or
  unsupported in print (butcher: what CAP leavers do; cook and pastry chef: age "15 or 16"; disability support worker: level; car salesperson: source of step 20;
  chef, sommelier, CCTV operator in India: source; nail technician and event planner: sentences cut), some twenty cells of the "Years" column were wrong or had no
  source, and the rest were values missing from a row that the saved page shows, or a missing citation. What the tool still lists is sums, differences, rounded
  values, dollar conversions from `figdata/out`, the year in rows of the US statistics, book numbers and hours turned into years.
- **Lengths of diplomas:** new row `foodr:es-two` (Royal Decree 127/2014: 2,000 hours are two school years full-time). No page read gives a length for the Dutch
  levels beyond "up to four years" (government.nl); the pages of rijksoverheid.nl and nuffic.nl tried gave 404.
- **Pay cells moved from estimate to a published scale (10):** baker in India (President's House, first bakery grade, level 1), chef in the United States (New York State,
  head cook, grade 15, title page read), lifeguard in France at 5 and 10 years (town grade opérateur territorial des APS, linked by the source to bathing supervision).
- **Scales looked at and left:** CNIS (Portugal) and Extremadura (Spain) name cooks, kitchen helpers, barbers, porters and laundry staff, whose cells were already published
  scales; Dutch hospital and nursing-home agreements publish the scales but not the group of each job, so the cells would stay E; French hospital kitchens (IDCC 2264,
  public grid) would put a cook beside the legal minimum for ten years, a worse picture than the medians by age now printed. New York State has no title for
  baker, embalmer, tour guide or driving instructor; "Senior Meat Cutter" is one post at one prison.
- **Persons, Outlook:** "he" and "she" for a generic worker replaced in twelve chapters; seven "Outlook." paragraphs and the glance line of postal worker removed.
  Growth or openings figures remain in the "How big is it?" paragraph of about 16 chapters.
- **Retail profiles** lengthened from their ledgers (2,209 to 2,294 words).

## Step 3: fixer (2026-12-22)

- **The 101 findings of `sources/notes/book3-step3-findings.md`** are marked one by one in that file. 100 fixed, 1 left (the empty foot of the cook's page 2.1).
- **Spanish certificates, hours that did not add up:** the totals were right, two modules share a unit. Sommelier (Royal Decree 685/2011, HOTR0209), 730 h: tasting 270 and
  wine lists 190 share 160 h. Receptionist (Royal Decree 1376/2008, HOTA0308), 630 h: bookings 150 and reception 180 share UF0042, 30 h. Yoga (AFDA0311), 550 h: techniques 180
  and method 150 share UF0673, 60 h. A module of a *certificado de profesionalidad* counts a shared unit in each module, so the modules add up to more than the certificate.
- **United States:** security guard (30,210 / 34,160 / 38,020 / 40,850 dollars) and parking officer (35,130 / 40,990 / 46,730 / 50,210) stand on the national statistics by the
  method `hosp:us-years`; the median at 5 years is marked (O), as in the other security chapters. The New York and Mount Vernon scales stay in the text.
- **Saudi Arabia:** bartender and sommelier have a `none` row (the job does not exist); door supervisor keeps the guard's estimate, and the box says that no venue serves alcohol.
- **Hotel manager, Spain, 10 years:** the Portuguese director's ratio gave more than France; the 5-year cell is now raised by the Dutch 5-to-10-year rise (still E).
- **Route diagrams:** two branches only for real alternatives; twelve redrawn in one line, care home manager and dog groomer redrawn with their two true ways.
- **"Years" column:** a length or "--"/"none"; the long phrases of the security and cleaning chapters ("within 12 months of hiring") moved to the column beside it.
- **Indian pay** still rests on different legal minimums in neighbouring hospitality chapters (Delhi, Puducherry, Karnataka, canteen rules); the measure boxes now say so.
