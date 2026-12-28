# Book 10, half B, notes --- Business and Management (writer's log)

## Scale library (Step 0)

Shared pay ledger `study-10b-pay.md` (`bizbpay`, 418 rows). Order of use: guide with years on the job's own title, agreement with the job in its grid, official median of the occupation, then placed percentiles.

| country | rows | what | kind |
|---|---|---|---|
| France | `fr-<PCS>` | INSEE medians by age of the occupation | O at the four points |
| France | `fr-mp-*` | Michael Page guide 2026, Paris, steps 0--2, 2--5, 5--10, 10--15 years (three-step shops: last step at 5 and at 10) | G |
| France | `fr-ap-*` | Apec survey, graduates, with bonus; medians by age at 5 and 10 | G; tenths E |
| Netherlands | `nl-<BRC>` | CBS hourly pay, median at 5 years | O; other percentiles E |
| Netherlands | `nl-tg-*` | cao technical wholesale (seller, buyer, head of warehouse V/VI, assistant buyer IV) | A |
| Spain | `es-mp-*`, `es-lhh-*` | guides 2026 by years (0--5, 6--10, 11+; 3, 5, 10) | G |
| Portugal | `pt-ave-*`, `pt-groq-del` | trade agreement of Aveiro 2026; wholesale of chemicals and medicines | A (far below the market: name the guide in the text) |
| Portugal | `pt-ad-*` | Adecco guide 2026, range without years | E |
| Brazil | `br-cg-*` | CAGED wages at hiring, median at 5 years when the title is the job's own | O; others E |
| India | `in-mp-*` | Michael Page guide 2025, 3--5, 5--10, 10--15 years | G at 5 and 10 |
| Indonesia | `id-kk-*` | KantorKu guide 2026 by years, Jakarta | G; raised to the minimum wage = E |
| Saudi Arabia | `sa-zen-*` | ZenHR 2025, 3--7 years | G at 5, others E |
| Saudi Arabia | `sa-mp-*`, rule `place-samp` | Michael Page Saudi guide 2027, own titles, low/medium/high without years | E |
| US, UK | `us-onw-*`, `uk-ashe-*` | medians at 5 years of the own occupation | O; other percentiles E |

The percentile rule (tenth or quarter at entry, highest quarter at 10 years) probably overstates 5 and 10 years: it mixes age with post.
The pages of the Saudi guide of Michael Page say "yearly", but 7,000 for a sales associate and 80,000 for a general manager can only be monthly; read as monthly, said so in the row `place-samp`. It is a recruiter's client market, well above ZenHR.
Rows ready for later careers: `sa-mp-{plan,logm,wh,scm,scs,fleet,procm,dpm,buy}`; `fr-mp-{transp,log,logg,appr,ord,dp,prev,scm,scd,expz,expd,expl,buyi,buyx,procs,procl,procd,cat,catm,po,prod}`; `es-mp-{expi,expc,tra,log,wh,pp,dp,dm,buy,proc,apr,scm,logd,pm,pjd,cat}`; `pt-ave-{sto,buy,dir}`; `nl-tg-*`; `uk-ashe-*`, `us-onw-*`, `br-cg-*` of the whole half.
Franchise owner: the table shows salaried shop managers. The Dutch and Spanish cells are the agreement grades of Book 3's store manager (same published grade, so a pair for `pay_twins` in these two countries only).

## Hosts checked (robots.txt, terms)

OPEN and read: insee.fr, corporate.apec.fr, cidj.com, akto.fr, entreprendre.service-public.gouv.fr, cbs.nl, kvk.nl, ondernemersplein.overheid.nl, fnv.nl, salaristabel.nl, kiesmbo.nl, ine.es, boe.es, lhh.com, bte.dgcp.mtsss.gov.pt, adecco.com, madeira.gov.pt, numerando.com.br, camara.leg.br, kantorku.id, zenhr.com, michaelpage.ae, onetonline.org, trade.gov, sba.gov, ftc.gov, misa.gov.sa, khaitanco.com, nationalcareers.service.gov.uk, prospects.ac.uk, enterpriseresearch.ac.uk, sfia-online.org, munich-business-school.de, VTC Hong Kong.
Terms read, no word on AI, robots or data mining: michaelpage.co.in, .fr, .es, .ae and .com.br, adecco, zenhr, kantorku, numerando, lhh, apec, cidj, em-lyon, munich-business-school, khaitanco.
`michaelpage.com.br/guia-salarial` (2027): the tables open only after a form with contact details; left (stint 2).
**SFIA**: removed on 23 December (stint 2), passages rebuilt from an Iowa state class specification, O*NET and vacancies.
**Barred on 23 Dec, all rows removed from franchise-owner:** franchise.org (terms forbid robots and data mining), franchisebusinessreview.com (terms forbid any use without consent; the site also has a page "AI Bot Instructions", not opened).

## Searches done, sources refused, gaps

- Closed by robots.txt: jdih.kemendag.go.id (text deleted, nothing used), code.dccouncil.gov. 403: apec.fr pages, cncst.mec.gov.br, peraturan.bpk.go.id, loc.gov, twobirds.com, myfuture.edu.au. robots 403, not fetched: stj.jus.br, ofcom, ico, vunesp, cbp.gov, dgt.gov.in.
- Timeouts or unreachable: dges.gov.pt (504), pharma-dept.gov.in (code of 2024), legislacao.presidencia.gov.br, peraturan.go.id, laws.boe.gov.sa, textilescommittee.nic.in, nqr.gov.in, mboinformatie.nl, rasci.in, cbic.gov.in, careers.govt.nz, fuvest. Certificate errors, not forced: mc.gov.sa, eacpm.gov.in, anqep.
- 404: Prospects, NCS and CIDJ pages for several titles (medical sales, category manager), abpi examination page, KantorKu pages for account manager and buyer.
- No pay by experience found on the own title: fashion merchandiser outside the UK, pre-sales outside France, Spain, the US and the UK, key account manager in the US, Brazil and Indonesia. Brazilian agreements on pontotel show only clause titles; KAPL (India) pay only on aggregators.
- The Brazilian rule on call centres (NR-17, annex II) is cited in its text of 2021; a possible change of November 2026 was not confirmed.
- Income of franchise owners: only Insee's self-employed shopkeepers remain after the two American sources were barred.

## Stint 2: searches for lower estimates (23 December)

- New sources: Michael Page Netherlands 2026 (medior/senior without years, so E in the table, printed in the text), Dutch agreements of textile wholesale (grade V) and ICT (ICK), Spanish ARTE agreement (flat minima, text only), Catho (Brazil, one average per title, text only; many titles have no page).
- No guide with years found for Brazil, Indonesia, Saudi Arabia or Portugal for the titles of this half. KantorKu: about 50 page names tried, only `gaji-project-manager` new. AmbitionBox: robots unreachable. Payscale, Jobstreet, Paylab: not used.
- Vagas.com.br (Mapa VAGAS de Carreiras): pay by own title in three levels (starting out, median, experienced), also for category, export, fleet, supply chain, product manager; robots open, no word against AI, but the terms forbid reproducing the content in whole or part without consent: **not used**, for the main session to decide.
- Hosts OPEN and read: static.ie.edu (no robots.txt), fnv.nl, das.iowa.gov, catho.com.br, gov.br, jobs.picnic.app, magnet.me, jobs.coop.co.uk, bibliotecas.sebrae.com.br, autoritedelaconcurrence.fr, em-lyon.com.

## Text rules applied on 23 December

No opening scene, plain working days without remarks in quotation marks, no question or aphorism as heading; `tools/colour_check.py` 0 to 15 % on the twelve careers.

## Research ready for career 13, category manager (`cateman`)

- French competition authority, Opinion 10-A-25 on category management (autoritedelaconcurrence.fr, OPEN): a category = products that are similar, complementary or substitutes for one use; advice on range, shelf plan (planogram), promotions, seldom prices; suppliers as "category captains", mostly informal; data from panels (IRI, Nielsen), shopper surveys, loyalty cards; risks for competition.
- UK Groceries Code Adjudicator, report on Tesco of 26 January 2016: payments of suppliers for category captaincy and range reviews, some of hundreds of thousands of pounds.
- em-lyon page on the job (OPEN, legal notice read): reports to the marketing or commercial director; five years of study usual; 30--45, 45--60, 60--90 thousand euros; next posts.
- Pay rows: `fr-mp-cat`, `fr-mp-catm`, `es-mp-cat`, `es-lhh-cat`, `in-mp-catr`. CIDJ and VTC have no page for the title. Neighbour: retail buyer.
- Also saved for 14: Apec, "commerce international" (2,680 offers; export sales 410, export director 270); for 17: customs broker rules of India (Mumbai Customs notice 24/2025-26, CBLR 2018 at thc.nic.in) and the US (19 CFR 111 at govinfo.gov); for 32 and 34: Insee incomes of the self-employed.

## Datasets that would fill a gap (never fetched)

None proposed.

**Pay labels (ruling of 23 December, 19:20).** National medians placed at 5 years (O*NET, ASHE, CBS, CAGED) were printed O in careers 1--12; 26 cells are now E with a row `<prefix>:<cc>-est-5` (script `book10b-research/scripts/o2e.py`). O stays only for the French medians by age.
**Agreements for the supply chain careers (new shared rows in `study-10b-pay.md`):** Dutch transport agreement 2026 (scales C to H) with the grades of the STL job descriptions (import clerk D, declarant D, export clerk E, forwarder F, planners C to H, warehouse A to H); Portuguese agreement of the freight forwarders 2026; agreement of the freight forwarders of Madrid 2025. These replace estimates in careers 15 to 21.
**Refused or closed in this stint:** cbp.gov (403), concorindia.co.in (certificate fails), cewacor.nic.in (empty page at first; served normally later, advertisement of 17 October 2026 used), bppk/klc2.kemenkeu.go.id (503), planitplus.net (time-out), nqr.gov.in (no connection). ambitionbox.com, naukrigulf.com, loker.id, glints and jobstreet were seen only in search results and are not used.
- LHH Spain salary guide 2026: e-mail form on its landing page (coordinator, 23 December 2026, evening). On hold like the Michael Page copies: existing cells stay, nothing new rests on it.

## Stint 2, second part: careers 16--23 (23 December, evening)

- **Withdrawn:** Michael Page guides for Saudi Arabia and Brazil (contact form before the figures): every row, cell and sentence of this half removed. Saudi cells now rest on ZenHR (own title or a neighbour, with the ratio rows `sa-mid`, `sa-ratio-*`). SFIA removed from pre-sales consultant.
- **On hold (user decides):** Michael Page copies (FR-MP26, ES-MP26, IN-MP25, NL-MP26) and LHH Spain (ES-LHH26). Careers 22 and 23 use neither; warehouse manager cites LHH in its pay file, no Michael Page.
- **India:** Michael Page India covers the job from clerk to head of department, so only the least of each step is shown (inside sales, retail buyer, logistics coordinator, purchasing officer).
- **Used and new:** Dutch dairy agreement (Staatscourant 2026 nr. 759, names the production planner, group VIII), Spanish glass and ceramics agreement (BOE-A-2026-9578, names the planner), Portuguese chemical agreement (programador de fabrico), Parcoursup sheets of three IUT, O*NET 43-5061 and 11-3071.04, TodoFP, INCUAL, Studiekeuze123, hva.nl, tue.nl, nbu.edu.sa, grse.in (notice of posts, no names of candidates).
- **Closed, refused or not reached:** leforem.be (robots close ClaudeBot), export.org.uk 403, buas.nl 403, economie.gouv.fr (one circular 403), apec.fr job pages 403, imt-ip.pt and diariodarepublica.pt script only, cdo.pt and ual.es certificate fails (not forced), nacin.gov.in, mumbaicustomszone1.gov.in, peraturan.go.id, nqr.gov.in, alimco.in, saude.sp.gov.br time out, iimm.org and several iimmumbai.ac.in pages 404. eicta.iitk.ac.in repeats Glassdoor, AmbitionBox and PayScale: not used. loker.id has pay of PPIC staff: barred, not opened.
- `stl.files.prepr.io` (Dutch job descriptions): robots.txt answers 403, the documents are served normally: UNKNOWN, used.
- vagas.com.br: its terms forbid reproduction; half 10A cites it (main session to decide).
- dgt.gov.in: robots.txt 403, PDFs served normally: used.

## Stint 3: careers 24--33 (23 December, night)

- **Where the cells came from:** a job board's guide of 2026 with levels for Brazil (rows `br-em-*`, method `place-em`), Dutch municipal and central scales tied to a vacancy that names the scale, NHS bands, Prospects and CIDJ guides, INE pay by age (`es-prof-age`, `es-tec-age`), the Spanish consultancy agreement (`es-cons4`), INSEE by age, the Indian state warehousing company, NITI Aayog and the Indian Economic Service, KantorKu for Indonesia, ZenHR for Saudi Arabia. E cells: 15 to 21 a career.
- **New helpers in `scripts/mk.py`:** `em` (Brazil), `esdir`, `esage`, `ukage`, `gem` (Dutch municipal scale), `afc` (NHS band), `inse`, `cwc`/`cwce` (India), `idn`, `cons` (Spanish consultancy groups); ZenHR keys `fa`, `da`, `itpm`, `pro`, `ops`, `scm`.
- **No page:** National Careers Service for operations, fleet, project and product manager; CIDJ for project manager and consultant; Skills England for demand planner; empregos.com.br for "analista-de-negocios" and "consultor-de-gestao"; several KantorKu titles.
- **Closed, 403 or refused, not used:** dfccil.com, fleetnews.co.uk (robots); apec.fr job pages, wmjobs.co.uk, kampen.nl, coolblue.nl, intropersoneel.nl, gov.scot, civil-service-careers.gov.uk (403); hr.sao.texas.gov; UCL; npcindia.gov.in (time-outs); the Yvelines vacancy site (login).
- **Certificate errors, not forced:** ndrf.gov.in, bel-india.in, kantorku.id at the end of the stint, www.ies.gov.in (ies.gov.in works), wantannas.go.id, casn.bps.go.id, fuvest.br.
- **Closed because they list named people:** two India Post orders (utilities.cept.gov.in), and the result lists of the Indian Economic Service examination (upsc.gov.in, static.pib.gov.in), deleted unread.
- **Not used:** salary blogs, payscale, levels.fyi, jobicy, jooble; ONS answer on assistant economists (holds no figure); jobsgopublic.com (empty without a script).
- **Vacancies that have expired:** magnet.me, noorderlink and jobs24 answer 410 or 404 but still show the whole text; used, with the date of the vacancy in the ledger.
- NITI Aayog's guideline of 7 July 2023 is a scan: read as a picture (page 7).
- **Datasets:** none proposed.

## Stint 4: careers 34--41 and the closing of the half (23 December, night)

- **Heads of organisations** (general manager, chief operating officer, chief executive officer): figures by rank of small and middle-sized organisations, public bodies and official statistics; no listed group, no named person. Years count from the first post in the career itself, and the measure boxes say so.
- **Entrepreneur keeps 24 estimated cells:** official income of owners by age exists only for France, the Netherlands, Spain and the United Kingdom; for the other six countries no open figure for owners by years was found.
- **Dutch guide by years (WR.nl):** robots.txt open, no form, and the page itself allows use, also by AI programs, with the source named (CC BY 4.0). Only its web pages were read, not its interface or its other formats. Used for account manager, pre-sales consultant (sales engineer) and purchasing officer (16 vacancies only). It has no page for key account, export, category or supply chain managers. Rows `bizbpay:nl-wr-*`, method `place-wr`.
- **Brazilian job board (empregos.com.br):** sixteen careers of 1--23 moved from wages at hiring (E) to the guide by level (G), rows `br-em-*`, method `place-em` (junior entry, pleno 2--3 and 5, senior 10). No page ("Profissão não encontrada") for key account manager, category manager, merchandiser, freight agent (`agente-de-carga`), transport planner and supply chain manager (there the supply manager, `gerente-de-suprimentos`, is used).
- **Federal scale (OPM):** production planner on grade 7 (GS-1152, lowest grade of specialised production controllers), warehouse manager on grade 9 (GS-2030, posts below grade 9 belong to another group). Not used for the supply chain manager: the lowest grade of GS-2003 would stand far below the national median of that group.
- **Script of these changes:** `book10b-research/scripts/swap.py` and `swaptext.py` (run once).
- **Where it leads:** the dashed side moves of nineteen careers of 1--23 now start from the box of the career itself; in the others it is the first box.
- **number_check read against the ledger rows:** the 66 prose blocks and the 8 table rows with an open number (the years column of the route tables and the clock times of the working day were set aside); one correction (franchise owner, 17.7 % printed as about 17).
- **Expired vacancies whose text is still shown, used and dated:** magnet.me, jobs of the state of Arkansas, French and Dutch associations.
- **Closed by robots.txt:** gfoa.org, academictransfer.com, idec.org.br, mcw.sa, datasebrae.com.br, diccdnmedia.digitalindiacorporation.in. **403:** ibge.gov.br, agenciadenoticias.ibge.gov.br, advocacy.sba.gov, jobs.cwea.org, charityjob.co.uk. **No page, empty or no connection:** gov.pt, pesb.gov.in, dot.gov.in, acwa.com, icma.org, acaoeducativa.org.br, candidat.francetravail.fr, findajob.dwp.gov.uk, francetravail metierscope, the NHS and gov.uk pages on very senior managers, several pages of binnenlandsbestuur.nl, ziezon.nl, askoria, DREETS. **Read, not used:** psuconnect.in (news portal), the advertisement for the head of SAIL (large listed company), YoungCapital's guide pages for supply chain and export managers (no figures).
- **Searches:** about 30. **Datasets:** none proposed.
