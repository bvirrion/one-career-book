# Book 2 notes --- Industrial Trades (writer's log)

## Scale library (Step 0)

Rows in `indpay` (pay) and `indrt` (routes, accidents). Config helper: `sources/notes/book2-research/mkpay.py` with one
config per career in `cfg/` and shared cells in `cfg/common.py` (Dutch metal groups, Indonesia, India survey mean, Saudi
classes, Brazilian ranges, source keys). Edit the config, re-run, never edit the ledger or the CSV of a career by hand.

| country | what is used | convention of this book |
|---|---|---|
| fr | INSEE BTS 2023, median band of the PCS unit by age (E) | work from about 20: entry = ages 19--22, 2--3 y and 5 y = 23--26, 10 y = 27--30. Minimum tables `fr-met`, `fr-biad`, `fr-chim`, `fr-plas`, `fr-tex` are floors, for the text |
| nl | metal agreement groups B to H (A), a step a year; confectionery agreement for food (`foodop:nl-zoet`), meat products agreement for meat | placing of the group is assumed and has its own row; line operator B, machine operator C, skilled trades D--F |
| es | chemical agreement groups 1--6, Madrid metal groups 7 and 5 (`gaseng:es-met-map`), dairy agreement (`foodop:es-lac`) (A) | group placing assumed, own row |
| pt | electrical goods agreement (`pt-ani-*`), chemical, dairy, metal (Madeira) (A), 14 payments | steps are automatic in the electrical agreement |
| br | IMBEL first pay steps, Paraná regional floor, national minimum (S); 5 and 10 y = + 3 % a grade each five years (E) | 13 payments |
| in | mean wage per factory worker 2024--25 taken as the pay at five years, 3 % a year (E); BEML and BHEL scales as the upper end for trades with an ITI certificate | upper end = basic pay x dearness allowance |
| id | Jakarta minimum wage 2026 x civil-service seniority (E) | no wage by occupation is published in a readable form |
| sa | government wage earners, classes A--D (S), Saudi nationals only | C for factory workers, B for craftsmen, D for certified technicians |
| us | percentiles of the SOC occupation (E): P10, P25, half-way, median | O*NET local wage pages (BLS 2025) |
| uk | ASHE 2025 Table 14, full-time (E), same percentiles | floor `indpay:uk-floor` when a percentile is under the National Living Wage of 2026 |

Private and informal pay is not covered in Saudi Arabia, India and Indonesia: each measure box says so.

## Searches and leads for later careers

- Dutch meat products agreement (vleeswaren), 1 March 2026--28 February 2027, FNV PDF: monthly tables by function-years,
  definitions of groups B to K. Used by career 4 (group D).
- Dutch confectionery agreement (zoetwaren): the pay tables have NO column for group 1 ("vervallen"): the first value of a
  row is group 2. Career 3 was first written one column too far and corrected on 2026-12-22 (group 4 = 2,413 to 3,040;
  group 5 = 2,458 to 3,196). Reference posts: packer A 2, packer B 3, production worker B 4, packing operator B 5,
  production operator B 6.
- Portuguese agreements: poultry slaughter (ANCAVE, BTE 9/2026, group VI 930) used by career 4; meat shops (ACCP, BTE
  23/2026: first officer 1,150, second 1,030, trainee 940) is a butcher's scale, useful to Book 3.
- Spanish meat industries: tables of 2025 definitive (BOE-A-2026-3593); no table of 2026 found on 2026-12-22.
- UK percentiles: SOC 8139 has no P10 and no P20, so entry and 2--3 years both use P25 (career 5).
- SBB certificate supplements: 995193 Procesoperator A, 995201 B, 995209 Mechanisch operator B; Operator C file 1100740.
- Educaweb pages of Andalusian cut-off marks exist for each middle-grade cycle (mecanizado read; confección y moda exists).
- BEML notice 2026: posts by trade (127 fitters, 93 turners, 44 welders, 40 machinists, 58 electricians).
- Goa ITI pages give the yearly intake by trade (Farmagudi read).

- Leads for the next careers. US medians 2025: supervisors 74,450, industrial machinery mechanics 64,520, machinists 58,750.
  Spain EES 2022 subgroup medians: 73 25,209; 74 25,368; 76 20,524; 77 20,603; 78 18,227 (P10 12,877, P25 15,346);
  81 25,846; 82 26,219. ASHE full-time (P25, median): 8112 textile 24,532 / 27,919; 8114 plastics 24,560 / 31,678;
  8131 paper and wood 25,593 / 29,951; 8135 printing assistants 25,199 / 29,187; 8146 sewing 22,577 / 24,781.
  French textile minimums `indpay:fr-tex`; Spanish RD 208/2025 has certificates.
- Working scripts of stint 1, copied to `sources/notes/book2-research/scr/` (they use the scratch folder of the session
  2026-12-22: change the path before use): show.sh (fetch a page as text, grep), onet.sh (O*NET tasks, context, wages), build.sh
  (locked build), pg.sh (page images), pay.py (derived tables), rep.py (exact replacements), prog.py (PROGRESS row).

## Sources refused, barred or unread

- wageindicator.org: barred (its terms forbid use with AI tools; read 2026-12-22). No row may cite it.
- Refused or unreachable, not read through any copy: legifrance.gouv.fr (403), jabarprov.go.id (403), mu.edu.sa (403),
  eur-lex.europa.eu (empty answer), moe.gov.sa (404), balady.gov.sa (timeout; the ministry's own page momah.gov.sa read),
  foodregulatory.fssai.gov.in (host not found), nqr.gov.in, inserjeunes.education.gouv.fr, pnu.edu.sa, iau.edu.sa
  (timeouts), naukrigulf (connection error), candidat.francetravail.fr metierscope (empty body), hse.gov.uk
  manufacturing.pdf (404, the index page was read).
- Career 4: ncvet.gov.in (403), food.gov.uk certificate page (404; the GOV.UK pages were read), sepe.es occupation sheet of
  2024 (404), nationalcareers has no profile for meat or abattoir workers (404).
- Career 5: iip-in.com, Indian Institute of Packaging prospectus (403), northwoodtech.edu (403), careeronestop.org (403),
  bls.gov/ooh/production/home.htm (403), hse palletisers page (404). None was read through a copy.
- fssai.gov.in/business/fostac opens without text: the Indian rule on food-safety supervisors is not printed.
- Private pay sites found in searches and not used: juristique.org, travail-industrie.com, salerya, payfit,
  salaristabel.nl, lifeindexed, jooble, almaal.org.

## Datasets that would fill a gap (none downloaded)

- India: PLFS 2025 unit data (earnings by occupation), microdata.gov.in.
- Indonesia: Sakernas wage tables by occupation, bps.go.id.
- Brazil: RAIS or Novo CAGED pay by CBO occupation (RAIS was already refused by the fetcher: binary part).
- Saudi Arabia: GASTAT Register-based Labour Market Statistics, wages by occupation group.

## Shared-file needs (not changed)

- `data/derived/` has no Portuguese pay by occupation; the agreements are minimums only.

## Stint 2 (2026-12-22): scales, leads, dead ends

- **Scales read, with rows in `indpay` or a career ledger:** Central Java sector and district minimums 2026 (printing, textile, shoes,
  leather, plastics, furniture, ship repair); Grafimedia, MITT (textile), Interieurbouw/meubel and HISWA (NL); artes gráficas,
  textile, La Rioja and Murcia wood (ES); INCM, FESETE, Aveiro trade (BTE 23), construction/wood (BTE 37), REBONAVE (PT);
  SINTEX, Chapecó, Paraná SIMOV, Fortaleza, federal universities (BR); SPMCIL, VITM, 7th CPC with 63 % DA, Cochin Shipyard W6 (IN).
- **Not yet used, for later careers:** `indpay:pt-ave` has shoemaker, saddler and tanner; BTE 23/2026 has glass posts; Central Java has rows
  `id-jt-leather`, `id-jt-plast`, `id-jt-shoe`; INSEE 627C; ASHE 8114 (P20 23,827, P25 24,560, median 31,679), 5441 (28,938),
  5412 (25,341); standards st0094-v1-1, st0202-v1-2, st0460-v1-0; `indrt:in-cts-foot`, `-leather`, `-plastic`, `-amt`; TVTC
  institute for plastics fabrication (Riyadh); FIC courses of 160 h (plastics moulding) and 200 h (Curtidor); O*NET 51-2051
  and HSE PPIS14 (styrene) were used for boat-builder and also fit composites-technician; Cochin Shipyard's January 2026 notices
  list welders, fitters, machinist, crane operator, painter and electricians with the same W6 pay (Metal, Maintenance).
- **Closed to robots or barred, not used:** ugt-fica.org, staffnews.in, sepe.es, dogv.gva.es, wageindicator.org.
- **Refused, dead or empty:** epc.pb.gov.br, ufpel.edu.br, Mediador (403), cedefop.europa.eu (403), larioja.org and cfpimm.pt
  (robots 403), ppid.kepriprov.go.id (404), handlooms.nic.in (bad certificate), joinindiannavy.gov.in, rrbthiruvananthapuram.gov.in and
  spkep-spsi.org (unreachable), findapprenticeshiptraining (403), catalogo.anqep.gov.pt (JavaScript only), insee.fr PCS page of 632C (404),
  kiesmbo.nl allround-jachtbouwer (404), hse.gov.uk composites (404). Aggregators seen, not used: pontotel, salario.com.br,
  convenioscolectivos.org, educaweb.
- **Searches without a result:** BPIF--Unite and APIGRAF 2026, West Java sector minimums, Tamil Nadu tailoring minimum, Madrid bespoke
  tailoring, AIMMP 2026, an Indian upholsterer's post, Portuguese shipbuilding agreement 2026, shipyard floors of
  Itajaí--Navegantes (convention SC001066/2026 exists), Spanish cut-off marks for the boat titles.
- **Weak cells:** boat-builder UK (ASHE prints only the median; steps from the legal minimum are ours), Brazil (furniture floors stand in for
  shipyard floors), Portugal (one tug company); tailor UK at ten years (range of the careers service); wood machinist UK (8131
  includes paper machines); India's mean factory wage in 7, 8, 10, 12 and at entry in 13; flat French bands.
- **Other books' ledgers with closed or barred hosts (not mine, not changed):** staffnews.in in ai-research-scientist, mathematician,
  physicist; sepe.es in software-developer; WageIndicator rows in Book 1 `carpenter.md` and `electrician.md`.

## Stint 3 (2026-12-22)

- **onisep.fr is barred** (it refuses named readers; the earlier downloads had a browser-like identity and do not count as read).
  92 rows of careers 1 and 3--13 rested on it: 63 rewritten from pages opened with the named identity, 29 removed with their sentences.
  Edits are scripted in `book2-research/scr/patch.py`, `p1.py`--`p4.py`. Two rows of `plineop` were used by packaging-technician too.
- **French sources that serve a named reader (robots OPEN):** France compétences RNCP sheets (`/recherche/rncp/<n>/`; its search page answers 404,
  find the number with a web search); cidj.com job and diploma sheets (terms read: ordinary copyright, short extracts allowed, nothing on AI;
  every job sheet gives the beginner's pay as "smic"); institut-savoirfaire.fr job sheets and training search (`?keywords=...&training_type=initial`;
  terms: ordinary copyright); savoirpourfaire.fr (fashion and luxury industry); metiers-foret-bois.org (length, number of schools); INSEE Première 2122
  (printing); Agreste sawmills 2023; parcoursup sheets (`dossier.parcoursup.fr`, places and applicants); schools: lycee-ampere41.com, lycee-renaudeau.fr,
  campus-yvetot.fr, lyceevaclavhavel.fr, sepr.edu, lycee-lafayette-clermont.fr, lamartinierediderot.fr; CMA Formation Bretagne; Observatoire des métiers de l'alimentation.
- **CIDJ sheets for later careers** (`/s-orienter/metiers/`): operateur-operatrice-extrusion-plasturgie, -de-forge, -en-fonderie, -consoliste-de-raffinerie, -de-raffinerie,
  technicien-technicienne-de-controle-non-destructif, -ceramiste, -de-bioproduction, peintre-en-carrosserie, peintre-en-construction-navale, carrossier-carrossiere,
  cariste, magasinier-magasiniere, verrier-verriere, operateur-operatrice-exploitation-nucleaire.
- **Closed or refused:** letudiant.fr, alimetiers.com (robots); education.gouv.fr, eduscol.education.gouv.fr (403), ideo.bretagne.bzh (robots 403);
  futurpro.inserjeunes.beta.gouv.fr, pia.ac-paris.fr, apprentissage.gouv.fr, alternance.emploi.gouv.fr, lesmetiersdugout.fr, observatoire-metiers.fr,
  lycee-pro-poitiers.isaac-etoile.fr (unreachable).
- `mkpay.py`: the O*NET local-wage address now ends in `.00` in all ledgers.
- **Other books' ledgers that still cite Onisep (not mine, not changed):** podiatrist, prosthetist-orthotist, radiographer, study-nursing-midwifery,
  building-control-officer, waterproofing-technician.
- **Closed to robots (careers 14--19), not used:** bpf.co.uk, ukstandards.org.uk, semiconductors.org, observatoire-metallurgie.fr, fiergs.org.br.
  Two requests went out before their robots check was read: one to observatoire-metallurgie.fr (403, nothing received) and one PDF from
  fiergs.org.br, which is not cited (the wage-floor law is cited from legisweb.com.br). The check now runs inside `scr/o.sh`, before each fetch.
- **Refused, dead or unreachable (14--19):** osha.gov and cdc.gov/niosh (403), larioja.org, cftiagra.org.in, recruitment.crpf.gov.in (403; a 2026 notice
  lists a cobbler trade), itbpolice.nic.in, atk.ac.id, careers.bhel.in, indiancoastguard.gov.in, ceesp.sp.gov.br, peraturan.go.id, ips.pt, rcjy.edu.sa,
  dges.gov.pt, Senac SP (unreachable), maricopa.edu, cgc.edu (empty), slcc.edu, stats.gov.sa job page, an SBB document and iloencyclopaedia.org (404).
  A candidate list of ISRO names people: not opened. The boe.gob.es PDF is empty; www.boe.es serves the text.
- **Sources opened, by career:** 14 KRLI plastics agreement (CNV PDF), CIPET, PTDI; 15 HAL Nashik notice, INRS ED 144, RNCP41288, 36168, 42846, HIPF; 16 CTI Renato
  Archer, University of Jeddah; 17 NXP agreement 2026--2027 (the FNV link is titled 2022--2023 but serves the new one), SCL Mohali, DGT Semiconductor
  Technician, Lei RS 16.514, Batam sector decree, Polibatam, Mesa and Portland community colleges, US NOF bulletin; 18 RNCP38786 and 40398, SBB
  supplements, RD 1687/2007, UNESPAR Loanda, ST0695, HSE pages on supervision and fatigue, SPMCIL notice; 19 BOE-A-2026-22595 (shoes), CNV shoe-trade
  pay table 2026, SBB brochure, RD 257/2011, DGT Footwear Maker, FDDI guideline, CFPIC, Institut pour les Savoir-Faire Français, ST0202, HSE SR22.
- **Reusable rows:** `chipfab:br-rs` / `shoe:br-rs` (floors of Rio Grande do Sul by industry), `chipfab:id-btm` (Batam electronics), `indpay:pt-ani-to`, `indpay:fr-met-9`,
  `addman:nl-apv`, `prsup:*` for heads of teams, `shoe:es-*` (the same agreement does not cover leather goods).
- **Weak cells (14--19):** composites (placing in France and Portugal, Brazil on IMBEL); supervisor (Saudi class D, Spanish group and Portuguese head levels by
  year assumed; Indonesia is only the legal minimum of Jakarta); UK SOC 8114 shared by 14 and 15, wide groups 3119 and 3112 for 16--17; NXP group 30 assumed;
  shoemaker (scale 3, levels and degrees by year assumed; UK prints only the middle percentiles). Legal floors of Rio Grande do Sul are shown as S.
- `tools/ai_stubs.py` also places the missing stubs of other books (harmless side effect). `scr/mont.sh` takes PDF pages, printed + 6.
- **Career 20, leather worker:** opened: IDCC 2528 pay agreement of 18 February 2026 (THCB-CGT copy; the same site has the 2026 agreements for shoe repair and
  tanning), BOE-A-2026-9023 (table 2026), BOE-A-2024-6193, BOE-A-2026-5851 (new classification), SBB supplement 971427 (saddler), CLRI notification, Puducherry
  gazette of 2024, Insee Focus 122, France Travail, NCS. Closed: fiepr.org.br (not read). Refused: hub.unido.org (403). Dead: CLRI advertisement 01/2025, the HMC guide.
  The Dutch agreement for shoes and leather goods on the CNV site is that of 2014--2016 and was not used; the Dutch cells are CBS groups of helpers and
  operators (weak). Brazil has the same floor of Rio Grande do Sul as the shoemaker. The Spanish yearly sum (base x 14 x 1.09 + incentive x 12) is ours.
- **pontotel.com.br** lists the 2026 conventions by number; terms still unread, not used.

## Stint 4 (2026-12-22): careers 21--30

- **Agreements and employer scales found and shared (`indpay:`):** AIMMAP--SINDEL (Portugal, metal), Nuclep (Brazil, federal), federal wage schedule of the Norfolk area with the
  OPM grading standards (3414, 3416, 3806, 3820, 3808, 3802, 3711; 4102 painting and 5423 blasting are saved for career 31), NAECI and BESA (Britain), BEML and BHEL (India).
  Helpers in `book2-research/cfg/common.py`: `pt_aim`, `br_nuc`, `us_fws`, `in_psu`, `uk_naeci`, `es_met`, `fr_met`, `nl_mt`.
- **Steel makers:** Tata Steel IJmuiden 2026--2027 (FNV PDF), Usiminas Ipatinga 2025/2026 (sindipa.org.br, floor only), Cleveland-Cliffs 2022 agreement (PDF on a union local's
  site; last rates of September 2025; it could be ended from 1 September 2026). **Foundries:** São Paulo convention 2024/2025 (metalurgicos.org.br); the floors of the later one were seen only on a law blog.
- **Closed to robots, not read:** usw.org, observatoire-metallurgie.fr. **Not used:** sec.gov (asks for a contact address). **Refused or dead:** careers.bhel.in (no answer), sail.co.in (unreachable),
  sailcareers.com inner pages (500), bls.gov OOH (403), jobs.service.gov.uk (403), expired jobs.ac.uk posts, OPM 4373 (404). A BHEL result list for foundrymen names people: not opened.
- **Searches with no result:** US foundry agreement with current rates, British foundry, steel or plating scale, a Spanish steel maker's table, SAIL pay on an official page, a British profile for electroplaters.
- **Layout:** `\needspace{17\baselineskip}` before `\section{Pay by experience}` keeps the measure box whole (28--30). PDF page = printed + 10 since chapter 27 (the contents grew).
- **Weak cells:** every placing in a group or class is assumed; Nuclep, BEML/BHEL and the Norfolk schedule pay above private workshops; UK 5212 and 8115 are wide groups shared by 27--28 and 29--30; US foundry
  worker (percentiles as years); steel, Brazil 5 and 10 years (floor + 3 % a grade). Boat builder's working day has thin support.
- **Next:** 31 industrial-spray-painter. Saved: `fws4102.txt`, `fws5423.txt`, `st0963.txt` (Surface finisher, level 3), `rd684.txt` (painting module 170 h), `indrt:br-fic-pintind` 160 h, Portuguese painter grades 7--10.

## Stint 5 (2026-12-22): look-alike pay tables, careers 31--38

- **Shared cells that are really shared.** Boilermaker and metal fabricator: one published grade covers both jobs in the Madrid metal agreement (group 5/6), the Portuguese agreement (plate and boiler
  work, same grades), the Saudi class C, Nuclep (categories E to G: "caldeiraria") and the Dutch metal agreement; their US, UK, French, Indian and Indonesian cells differ (boilermaker US: Hanford site agreement).
  Forge worker and foundry worker: the French, Dutch, Spanish and Portuguese metal agreements place both in the same groups; the other cells differ.
  Manufacturing technician and maintenance planner: Indonesian (Jakarta minimum wage) and Saudi (class D) cells identical; same Portuguese post and same British survey group 3116, with different years.
  Manufacturing and quality technician: Indian (HAL diploma technician) and Saudi cells identical. Metrology technician and draughtsperson: Brazilian (INB technician pay) and Saudi. NDT inspector and draughtsperson: Batam minimum and Saudi.
- **Reused agreements and scales:** Hanford site agreement (`indpay:us-han-boil`, `dl/hist.txt`: rates for many crafts, also for the electrical and maintenance careers); INB notice of 2026 (`indpay:br-inb`: names technicians in
  metrology, mechanics, toolmaking, electronics, instrumentation, automation; designer-draughtsperson); Spanish agreement of engineering and inspection companies (`indpay:es-ing`, levels 3--7, tables of 2024);
  SINTAC agreement of inspection companies in São Paulo (NDT, vehicle inspector); Portsmouth Naval Shipyard notices for series 3705 (WG 8 and WG 13) and 0895 (GS 11/12); army notices for series 1152 (GS 7 and 9);
  Indian Health Service notice for drafting (GS 8); HAL Bangalore notice of February 2026 (D6, same pay as Nashik); Cochin Shipyard notices of 24 December 2025 (W7) and January 2026 (W6, contract); LPSC (ISRO) August 2026.
- **OPM standards read:** 3378 calibrators, 1910 quality assurance, 0800 technical work (0895 industrial engineering, 0802 drafting), 1152 production control. No standard found for 3705 (fws3705.pdf 404).
- **Other sources:** California boilermaker apprentices (dir.ca.gov); RNCP and Afpa sheets for quality; NASA CR-134963 for the five test methods; Skills England ST0841, ST0164 (new title Engineering design technician), ST0154;
  Polman Bandung admission 2026; SENAI São Paulo course pages (1,200 h); RD 1630/2009, RD 1576/2011; KiesMBO pages; Portuguese posts of the metal agreement in BTE 10/2010 and 12/2024.
- **Closed to robots, not read:** convencoes.bond.com.br (Paraná agreement naming the NDT inspector), bapeten.go.id, aweil.in, peraturan.bpk.go.id, peraturan.go.id, jdih.kemendag.go.id, observatoire-metallurgie.fr (again).
- **Refused or dead, not used:** nrc.gov (403), findapprenticeshiptraining (403), ecfr.gov (redirect to an unblock page), loudoun.gov (403), oregon.gov (404), consumeraffairs.nic.in, services.bis.gov.in (404), gov.br CNCT pdf (404),
  cstaricalcutta (404), cespu (404), rrbranchi.gov.in, rrbsecunderabad, kemenperin.go.id, promeo-formation (503), akmet.kemendag.go.id, isep.ipp.pt, dges.gov.pt, etesp.ipca.pt, ipp.pt, inghro.idaho.gov (unreachable),
  one BARC pdf (404), two closed vacancies of findapprenticeship (empty), the Polman programme list of 2023 (404). dgt.gov.in answers its robots.txt with 403 but serves its curricula normally (UNKNOWN).
- **Searches with no result:** a US steel-shop agreement; HAL foundry or forge posts; the railway board's technician notice; Brazilian floors for quality inspector or draughtsperson in 2026 conventions; official Indian notices for
  quality or NDT staff; US union rates for NDT; an SBB quality qualification; the Indonesian allowance of the penera; a Portuguese metrology course; Indian public pay for a maintenance planner; a British agreement naming quality,
  metrology, manufacturing, drawing or planning technicians (so ASHE percentiles are read as years there).
- **Weak cells:** quality technician (US grades by year, SA class D, IN HAL + E); metrology (PT placing; UK mixes the careers service and ASHE 3119); NDT (UK straight line; IN BHEL artisan; ID Batam; BR one floor for all years; ES placing);
  manufacturing technician (IN after year 4 is only the HAL step; ID Jakarta minimum); draughtsperson (US grades from one notice for building drawings; ID Batam minimum); planner (IN stand-in post; UK first quartile at the start; years count in the post, said in print).
  Class D is the Saudi cell of 33--38: the highest class of the workers' scale.
- **Scripts:** `gen.py` takes `@g Pay | PAYLINE | auto`; `close.sh <slug>` (pay, tex, input, stubs, ledger and prose gates, size, twins), `ob.sh <full SOC code>`, `ed2.py <slug>` (stdin `old ||| new`), text sources in `src/`, prose helpers `br_inb`, `es_ing` in `common.py`.
- **Build trap:** a build that is cut off (here by a time limit) leaves a broken `.out`; delete the book's `.out`, `.aux`, `.toc` by name and build again. Builds take 5 to 10 minutes when three writers share the lock.

## Stint 6 (2026-12-22): careers 39--49, the part "Maintenance, electrical and electronic"

- **Pay plan of the part** (which published post belongs to which career; do not reuse without a reason):
  | no | FR | NL | ES | BR | IN | US | UK |
  |---|---|---|---|---|---|---|---|
  | 42 instrumentation | metal classes 5--8 | metal F | chemical agreement | INB | Indian Oil JEA-IV | FWS 3359 | ASHE 5224 |
  | 43 automation | INSEE 473B | metal G | metal | INB | HAL D6 | FWS 2606 | ASHE 5249 |
  | 44 mechatronics | metal | metal F, G | metal | INB | HAL C5 | Postal Service ET 10, 11 | ASHE 3113 |
  | 45 electronics | INSEE 473C | metal E, F | metal 5--3 | INB | CSIR-CMERI level 2 | FWS 2604 | ASHE 3112 |
  | 46 electronics assembler | metal classes 1--4 | metal C | metal 7--5 | Manaus floors | factory mean | OES 51-2028 | ASHE 8141 |
  | 47 panel builder | INSEE 622C | metal D | metal 6--4 | Manaus floors | BHEL semi-skilled | OES 51-2028 | between ASHE 8141 and 5249 |
  | 48 biomedical | hospital technician grid (TSH) | hospital agreement 45--50 | Balearic health service C1 | Ebserh technical level | matrix level 4 | Veterans Affairs GS 5--11 | NHS bands 4--6 |
  | 49 watchmaker | BJOH agreement | gold and silver trade (E) | metal 6--4 | jewellery convention of Minas Gerais | one Titan notice | OES 49-9064 | ASHE 5224 |
  Portugal: AIMMAP or ANIMEE grades for 39--47; for 48 and 49 the traders' agreement of Porto (BTE 27/2026, `dl/bte27`), which has pay tables for medical electronics technicians, computer technicians and watch repairers.
  39--41 are in their own ledgers (`indmaint`, `milwrt`, `indele`). `python3 tools/pay_twins.py 2`: no pair alike in 7 or more countries.
- **Weak cells:** Saudi class C or D is an assumption in every chapter; watchmaker: SA (class B, no pay found, marked E), IN (one expired notice), NL (agreement does not name watch repair);
  biomedical: IN (no notice for the post found), BR (hospital technical level taken for the post), ES (table of one region), ID (civil-service basic pay II/c lies below the Jakarta minimum wage, as in Book 4, said in print);
  panel builder: UK (a range between two survey groups), IN (scale raised by the allowance factor of artisans); electronics assembler: IN (mean of all factory workers). Metal groups and classes are assumed by the book everywhere.
- **French hospital grid:** the first steps are below the minimum wage of December 2026 (1,897.35), so the cells print the minimum wage; the grid is a private copy of the statutory table (the same values as the 2024 table of CDG 31).
- **New shared rows:** `indrt:br-senai-sc`, `indrt:id-smk-prog`. The Indonesian list of vocational-school programmes does give the lengths, as drawn ticks under "3 th" and "4 Th" that the text extraction loses (found by the coordinator, pages looked at): rows `indrt:id-smk-3y` and `indrt:id-smk-4y`; the older row `foodr:id-smk` (three years) is right.
- **Closed to robots, not read:** ecil.co.in, academictransfer.com, healthcareers.nhs.uk (page on clinical engineering), clockmakers.org, beoe.gov.pk.
- **Refused, dead or empty, not used:** eal.org.uk, osha.gov, jobs.service.gov.uk, cesgranrio.org.br, sp.senai.br/cursos/7, Mediador MTE, findapprenticeshiptraining (403); nqr.gov.in, peraturan.go.id, si.ips.pt, dges.gov.pt, saude.sp.gov.br, CEFET-MG,
  the HC-UFMG page of gov.br/hubrasil, rdsdeandhrapradesh.dgt.gov.in, techedu.hp.gov.in (unreachable); cnct, cotuca, several hse.gov.uk, CIDJ, NCS and KiesMBO addresses, O*NET 51-2028.00 (404 or empty); Diário da República detail pages (script only);
  transpetro.com.br (502); candidat.francetravail.fr (JavaScript only); the Zadkine brochure of 2025 (404; the course page serves). pontotel.com.br (Brazilian agreements, private) was not opened: its terms were not checked.
- **Searches with no result:** watch or clock courses in Indonesia, Saudi Arabia and Brazil; a watch trade in the present Indian list of trades (none); a Dutch agreement naming watch repair; an Indian or Saudi notice for a medical equipment technician.
- **Useful for later chapters:** BTE 27/2026 (pay of trades in shops of Porto: household appliances, computers, furniture, jewellery); the SBB survey of the Dutch watch trade; federal standards 2604, 2606, 3359, 4805; NSDC JobX (public Indian job portal: notices with pay; shows a contact, never copied).
- **Build lock:** since the end of stint 6 Book 2 builds under its own lock, `scratchpad/build2.lock` (coordinator); `scr/build.sh` uses it. Never two builds of Book 2 at once.

## Stint 7 (2026-12-22): careers 50 on, the part "Process plants and extraction"
- **A spreadsheet was fetched by mistake (18:36).** `https://www.fnem-fo.org/Grille-salariale-ieg` (pay grid of the French electricity and gas industry, FO Énergie) is a page address that redirects to `Grille-salariale-01-01-2026.xlsx` (91 KB). It was deleted at once, never opened, nothing in the book comes from it. `scr/o.sh` now looks at the headers first and refuses spreadsheets, CSV and ZIP files. The grid is a proposed file for the user to approve or not.
- **Pay plan of the part** (which published post belongs to which career; do not reuse without a reason):
  | no | FR | NL | ES | PT | BR | IN | ID | SA | US | UK |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 50 water treatment | private water companies 2025 (A) | water companies (A) | water cycle agreement 2026 (A) | Águas e Resíduos da Madeira 2025 (S) | Caesb notice (S, 2 E) | central matrix level 2 (E) | Jakarta minimum (E) | class C | federal wage schedule (S) | E |
  | 51 power plant | electricity and gas grid, hiring coefficients 2026 (A) | ENGIE Energie (A) | Naturgy (A) | EEM Madeira (A) | Itaipu notice (S, 3 E) | Odisha grid company (S, 3 E) | Central Java districts (S, 3 E) | class C | Corps of Engineers, Reclamation (S, one E) | ASHE 8133 mean (E) |
  | 52 nuclear reactor | electricity and gas grid (A) | energy producers (A) | Almaraz-Trillo 2021 (A) | none | CNEN notice 2025 (S, 3 E) | central matrix level 3 (E) | civil service II/c (S) | class D | OES 51-8011 (E) | careers service range (E) |
  | 53 chemical plant | chemical agreement (A) | Lanxess Rotterdam (A) | chemical agreement 3--5 (A) | chemical agreement VIII--VI (A) | São Paulo chemicals floor (A, 3 E) | RCF 2026 (S, 3 E) | Cilegon (S, 3 E) | class C | OES 51-8091 (E) | ASHE 8113 (E) |
  | 54 refinery | INSEE 625A (E) | Zeeland Refinery (A) | Moeve 2023 (A) | Petrogal 2026 (A) | Petrobras 2023 (S, 3 E) | Bharat Petroleum (S, 3 E) | oil refining, Balikpapan (S, 3 E) | class D | OES 51-8093 (E) | ASHE 8113 (E) |
  | 55 pharmaceutical | E | Delpharm (A) | A | E | E | S to 2--3 y, then E | S, 3 E | class C | E | E |
  | 56 paper mill | E | Schut (A) | A | Navigator (A) | A, 3 E | S, 3 E | Siak (S, 3 E) | class B | E | E |
  | 57 offshore | none | NAM (A) | Enagás, Gaviota (A) | none | Petrobras at sea (A) | Oil India VII (E) | oil and gas, East Kalimantan (S, 3 E) | class D | four oil groups (E) | Energy Services Agreement 2022 (A) |
  | 58 miner | INSEE 621G (E) | none | fluorspar mines of Asturias 2026 (A) | ANIET 2026 (A) | Vale floor (A, 3 E) | legal minimum below ground, WCL sirdar (S, 3 E) | coal, East Kalimantan (S, 3 E) | class C | OES 47-5041 (E) | ASHE 8132 points (E) |
  | 59 quarry worker | INSEE 626B (E) | Sibelco 2026 (A) | extractive, glass and ceramic industries 2026 (A) | ASSIMAGRA 2023 with the minimum wage of 2026 (A) | quarries of Santa Catarina 2026 (A, 3 E) | legal minimum above ground (S, 3 E) | stone and sand, Lebak (S, 3 E) | class B | OES 47-5051 (E) | minimum wage to NCS figure (3 E, G) |
  The exact source of each cell is in the `intro` line of `sources/notes/book2-research/cfg/<slug>.py` and in the ledger.
- **Career 55 renamed** to "Pharmaceutical process operator" (list title); all its files moved to that slug.
- **Tools:** `mkpay.py` takes `xx=("none","<ledger id>")` for a country without the job; `scr/ins.py` inserts or replaces single lines of a chapter source by the start of a line; `scr/o.sh` refuses spreadsheets.
- **Weak cells:** 52 UK (range of the careers service for nuclear technicians), 52 IN; 54 UK (no survey of refineries); 55 PT and BR (chemical agreement stands in); 55 and 56 UK (wider survey groups);
  57 IN (wells on land stand in for platforms), 57 US (posts mostly on land), 57 UK (rates of 2022); 58 ES (225 days with a bonus assumed), 58 BR (floor of all posts, not only below ground), 58 PT (no supplement for work below ground in the table; the Somincor agreement of 2019 has no pay table), 58 IN (the step at ten years is another post, mining sirdar), 58 UK (only four points of the survey are published; quarry workers are in the group), 58 FR (group also holds quarry and oil workers);
  59 PT (table of 2023), 59 UK (interpolated), 59 ES (agreement of pits for glass and ceramics; ornamental stone has provincial agreements, not found); Brazilian later years everywhere (steps of a public body).
- **Regional minimum wages for later chapters:** East Kalimantan 2026 (disnakertrans.kaltimprov.go.id/tahun-2026/): province: shipbuilding 3,936,933, logging 3,802,777, palm oil 3,801,502; Kutai Kartanegara shipbuilding 4,039,170; Balikpapan machine and turbine parts 3,999,700.66;
  Samarinda building and electrical installation 4,043,640, sea transport 4,043,640, plywood 4,226,899; Bontang chemicals 4,017,950, gas 4,975,637. Banten 2026 (ppid.bantenprov.go.id, `dl/qua_banten`): all its districts, by industry code.
- **For the shared tool `tools/pay_table.py`:** its note under the chart prints "The job does not exist in Netherlands" without the article.
- **Other files opened by mistake:** a PDF of Indian Oil (Haldia refinery) turned out to be a list of application numbers; closed after the first lines and deleted, nothing used.
- **Closed to robots, not read:** slc.gov (PDF), jdih.purworejokab.go.id, eixos.com.br, jdih.bapeten.go.id, sites.diretasistemas.com.br, mahanadicoal.in, aida.ineris.fr.
- **Refused, dead or empty, not used:** cdc.gov, eia.gov, nrc.gov, vision2030.gov.sa, findapprenticeshiptraining, jdih.jabarprov.go.id, ppid.kepriprov.go.id, archive.bcclweb.in, nclcil.in (notice), northyorkmoors.org.uk (403); ecfr.gov (captcha); ifmg.edu.br (robot check);
  mediacenter.riau.go.id and kaltimprov.go.id (certificate error, not bypassed); moil.nic.in (503); jdih.demakkab.go.id, rekrutmen.tirta.blitarkab.go.id, werkenbijwaterschappen.nl, chayan.mponline.gov.in, celesc.com.br, joinedup.edf.fr, npcilcareers.co.in, peraturan.go.id, leem.org, hemobras.gov.br, portal.ifrj.edu.br, bcclweb.in, hindustancopper.com, dgms.gov.in, coal.nic.in, clc.gov.in, ac.nu.edu.sa, unicem.fr, unpg.fr (unreachable);
  careers.seswater.co.uk, pro.kutaitimurkab.go.id, the Cogent Skills vacancy (410); iocl.com/latest-job-opening (no answer); certificaat-mijn.s-bb.nl, several CIDJ, INRS, EPA, NCS, FNV, hse.gov.uk, nstauthority.co.uk, epz.nl, apambiente and francechimie addresses (404); findajob.dwp.gov.uk and the francetravail job page on shotfirers (empty); the ICL trainee miner page (sends to a home page); ICL Terneuzen salary tables (images only).
  Private copies of the French quarry agreements (juristique.org and others) not opened: Légifrance itself refuses.
- **Searches with no result:** scales of Scottish Water and NI Water; an Indian water-board notice with pay; an Indonesian water-company scale; EDP agreement 2026; Copel and Cemig; PLN; NTPC; a newer Almaraz-Trillo agreement; the French petroleum grid (IDCC 1388) from a usable source; a Brazilian pharmaceutical floor; the Portuguese APIFARMA agreement; Brazilian paper conventions; the Riau decree; ONGC non-executive pay; Energy Services Agreement rates after 2022;
  coal miners' floor of Criciúma; a Somincor pay table; a British entry apprenticeship for miners; a Portuguese stone agreement after 2023; quarry accident figures for Britain.
- **Proposed dataset files (not fetched, for the user to decide):** the French electricity and gas pay grid 2026 (FO Énergie, one spreadsheet, address above); it would give the exact groups for the later years of careers 51 and 52, which are assumed now.
- **indiapost.gov.in: not used.** Its vacancies page serves normally, but every document there "opens a verification step". The direct addresses of the files stand in the page data; they were not used, because that would go round the check. One file of the site (a notice for staff car drivers, Bengaluru, August 2026) had been opened from a search result before this was seen; it was deleted and nothing comes from it. The notices for skilled artisans of the Mail Motor Service (car mechanic, vehicle electrician, tyre fitter, painter, blacksmith) would suit careers 60 to 64: a person can open them by hand and pass them on.
- **Also refused while planning "Vehicles and machines":** doe.juntaex.es and bop.diba.cat (CLOSED), borm.es (captcha).
- **Start of the pay plan for the next part, "Vehicles and machines" (60--73) and the drivers after it (found, not yet written into ledgers):**
  - FR: the bundled INSEE table has the units themselves: 634C car mechanics (60; also 65), 633C vehicle electricians (61), 634A body repairers (62; painters have no unit of their own), 634D maintenance of non-industrial equipment (68 to 70), 641A lorry (77), 641B bus (76), 642A taxi (75), 643A delivery (74), 644A refuse collection (82), 652A forklift (79), 652B dockers (81), 653A and 676C warehouse (80), 676B removals (84), 684B sorting of waste (83). They would make the French cells differ without any agreement. The official labour-code page for the car trade agreement (IDCC 1090) shows no figures, and the private copies are not used.
  - NL: car and two-wheeler trade agreement 2025--2027 (`dl/veh_mvt`, FNV, robots OPEN), monthly table from 1 February 2026, 38 hours, groups A to J by years in the job: C 2,817 to 2,956; D 2,864 to 3,057; E 2,937 to 3,279; F 3,059 to 3,476; G 3,260 to 3,672. The union's booklet (`dl/veh_mvtf`) says a first car technician is often in group F; there are separate job families for bicycles, scooters and motorcycles.
  - NL, 64 tyres: agreement of the tyre and wheel trade (`dl/veh_tyre`, FNV, robots OPEN), new groups from January 2026 (table 2.5b from July: C 2,609.66 to 2,953.03; D 2,686.55 to 3,154.51); the list of jobs with the new groups is in its annex 7.
  - UK: ASHE 5231 (vehicle technicians, mechanics, electricians; full-time P20 28,004, P40 34,379, median 37,305, P70 42,736) and 5232 (body builders and repairers; P20 29,399, median 35,030, P70 40,981); careers service for car mechanics 22,000 to 42,000, 38 to 45 hours (`dl/n_motor-mechanic`): the start is below the legal minimum.
  - US: O*NET 49-3023 read (percentiles 34,660 / 38,900 / 50,620 / 70,430 / 81,790; 825,800 employees; +5 to 6 %; 66,200 openings).
  - ES: Asturias has an agreement of its own for car repair and motorcycle sale (code 33001115011982, BOPA of 19 May 2025, term to 2027); the bulletin's file was not found yet. Málaga has another (FEDAMA). PT: agreement of the Madeira metal trades 2026 (`dl/veh_mad`, robots OPEN; grades 0 to 20, 980 to 1,692.50; the list of trades by grade is in an older text, to be found); no car trade agreement (ACAP, ARAN) found on the mainland.
  - IN: Karnataka's notification of 22 May 2026 covers the automobile workshops by skill and zone (an official copy is still to be found; dispute in court to be checked). BR: the city of Guarulhos (competition 10/2026) pays 2,152.51 for car, motorcycle and heavy-vehicle mechanics; only private copies found, the official address is to be found.
  - Routes: French CAP Maintenance des véhicules, options cars, lorries, motorcycles (RNCP39809, `dl/veh_cap`, now replaced by a newer version); Brazilian course lengths and Indian trades are already in `indrt` (`br-fic-autoleve`, `br-fic-moto`, `br-fic-bici`, `br-fic-funil`, `br-fic-pintauto`, `br-fic-pesado`, `in-cts-autoelec`, `in-cts-autobody`, `in-cts-diesel`, `in-cts-twowheel`); Indonesian lengths in `indrt:id-smk-3y`.

## Stint 8 (2026-12-22): careers 60--73, first half of the part "Vehicles and machines"
- **Shared ledger** `sources/ledger/study-vehicles.md` (prefix `veh`): agreements, public scales, minimum wages and wage surveys of the motor trade and its neighbours.
- **Pay plan as it was written** (the groups of agreements are assumed by the book unless the agreement names the post):
  | no | FR | NL | ES | PT | BR | IN | ID | SA | US | UK |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 60 car | INSEE 634C | car trade C, D, E, F | Navarra workshops | traders of Porto | notice of a small town in Goiás | Puducherry minimum | Semarang | C | OES 49-3023 | ASHE 5231 |
  | 61 vehicle electrician | car trade steps 6--11 | car trade D--G | Madrid metal 7--4 | ANTRAM electrician | same notice | Puducherry | Jakarta | C | OES 49-2096 | careers service |
  | 62 body repairer | INSEE 634A | car trade C--E | Navarra 3--1 | minimum wage, then construction | Paraná III | Puducherry | Tangerang, bodywork | B | OES 49-3021 | ASHE 5232 |
  | 63 painter | INSEE 634A | car trade B--E | Madrid metal 7--5 | ANTRAM painter | Nuclep | Puducherry | Serang | B | OES 51-9124 | minimum wage, ASHE 5233 |
  | 64 tyres | trade steps 3--8 | tyre trade | Navarra | Madeira metal | small notice 3,200 | Puducherry | tyre sector | B | OES 49-3093 | minimum wage, ASHE 8145 |
  | 65 motorcycles | INSEE 634C | car trade B, C, D, F | Madrid metal | AIMMAP 10--7 | small notice 4,200 | Puducherry | motorcycle sector | C | OES 49-3052 | careers service |
  | 66 bicycles | trade steps 3--9 | car trade B--E | Madrid metal | minimum wage, AIMMAP | Paraná III | Puducherry | Sukoharjo | B | OES 49-3091 | careers service |
  | 67 lorries, buses | trade steps 3--9 | car trade C, E, F | Madrid metal | ANTRAM mechanic | Paraná IV | Telangana state buses | Surakarta | C | OES 49-3031 | councils, fire services |
  | 68 farm machines | SDLM agreement A30--B10 | metal E | Madrid metal | minimum wage, dairy cooperative | small notice | Puducherry | Cilacap | C | OES 49-3041 | careers service |
  | 69 heavy equipment | SDLM agreement A40--B20 | metal F | Madrid metal | minimum wage, construction | small notice | BEML, BHEL | Semarang sector | C | federal wage schedule Norfolk 8--10 | careers service |
  | 70 boats | boating agreement 2026 | HISWA 3--6 | Madrid metal | AIMMAP 10--7 | Paraná III | Cochin Shipyard | shipbuilding, Tegal | C | OES 49-3051 | careers service |
  | 71 trains | metal 4--7 | Dutch railways 2026, scale 54 | Alstom Madrid 2026 | Lisbon metro 2026 | CBTU | Gujarat Metro | Jakarta | C | OES 49-3043 | careers service, ASHE |
  | 72 aircraft | metal 5, 6, 7, 9 | KLM ground staff F, G, H, J | Swiftair maintenance 2025 | OGMA 2025 | Paraná IV | HAL fitters C-5 | Batam | D | OES 49-3011 | ASHE 5234 |
  | 73 avionics | metal 5--6, 7, 8, 9 | KLM ground staff G, H, I, K | Air Nostrum Engineering 2025 | OGMA 2025 | INB, electronics technician | HAL diploma technicians D-6 | Tangerang | D | OES 49-2091 | careers service |
- **Weak cells:** every Dutch group and French class; 71 NL (scale 54 assumed); BR of 60, 61, 65, 68, 69 (one small-town notice serves five careers); BR of 73 (a public maker of nuclear fuel stands in) and 72 (state minimum); IN of 68 (minimum of vehicle workshops stands in); IN of 72 and 73 after four years (the posts end then);
  PT of 70 (AIMMAP grades by analogy); PT of 72 and 73 (the same OGMA steps, which name aircraft technicians without separating avionics); ID everywhere (minimum wage plus seniority steps); UK of 71 (careers service far under the ASHE median of 64,644) and of 73 (a range for all aerospace technicians).
- **Refused, dead or empty, not used:** legifrance.gouv.fr and nclcil.in (403); srfmtti.dacnet.nic.in, rrbsecunderabad and rrbguwahati, dgert.gov.pt, peraturan.go.id (bn314 and permenhub 9 of 2026, no answer); bro.gov.in, srp.edu.sa/en, caa.co.uk/aircraft-engineers, faa.gov/mechanics/become/basic and an FAA question page, rdw.nl on the yearly test, two HSE pages, NCS aircraft-maintenance-engineer (404);
  iari.res.in (redirects without end); espace-emploi.agefiph.fr (reCAPTCHA); imt-ip.pt (empty); findapprenticeshiptraining (403). rrbranchi.gov.in (no answer). **Closed to robots:** dual.pt, sicepot2.task.com.br.
- **Searches with no result:** pay table of CP, Renfe and Metro de Madrid workshops for 2026; TAP and SATA tables; branch minima of the French railways and airlines (private copies only); floors of Brazilian airline ground staff in an official text; conventions of Brazilian repair shops (Sindirepa); a car-trade agreement on the Portuguese mainland; the Asturias agreement after 2021; automobile-workshop notifications of Karnataka, Telangana and Gujarat in an official copy; HSE guidance on boatyards; an Indonesian or Saudi scale for any of the fourteen careers.
- **Leads for the drivers and handlers (74--84), pages opened, not yet in ledgers:** FR units 643A, 642A, 641B, 641A, 652A, 653A and 676C, 652B, 644A, 684B, 676B (table above, stint 7).
  PT: Boletim 6/2026 (https://bte.dgcp.mtsss.gov.pt/completos/2026/bte6_2026.pdf) has the Lisbon metro (drivers) and STCP Porto (drivers, series 1F); Boletim 28/2026 has ViaPorto; ANTRAM has the lorry and tanker posts; LACTICOOP its drivers.
  ES: airport ground handling BOE-A-2026-7015; car logistics BOE-A-2026-17817; railway contractors, cleaning levels, BOE-A-2026-3451. BR: SETCESP, road haulage of São Paulo (https://setcesp.org.br/?p=204650028). IN: driver scale of the Telangana state buses (rows `veh:in-tgs`, `veh:in-tgsd`). NL: agreements of the Dutch railways and of KLM ground staff (loaders).

## Stint 9 (2026-12-22): careers 74--84, the part "Road transport and logistics"
- **Shared ledger** `sources/ledger/study-road-transport.md` (prefix `roadt`): driver rules of the EU, UK, US, Brazil, India, Indonesia and Saudi Arabia; road haulage agreements NL, PT, BR (Guarulhos), Madrid logistics; Indian and Indonesian minimums.
- **Pay plan as it was written** (steps and scales over the years are assumed by the book unless the agreement fixes them):
  | no | FR | NL | ES | PT | BR | IN | ID | SA | US | UK |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 74 delivery | INSEE 643A | haulage C | Madrid logistics, van | ANTRAM light driver | Guarulhos, licence B | central minimum 794 a day | Tangerang district, sector 2 | B | 53-3033 | ASHE 8214 |
  | 75 taxi | minimum, INSEE 642A | taxi steps | national taxi agreement | minimum wage | IMBEL driver | NMPA staff car driver | Semarang | B | 53-3054 | careers service 38 h |
  | 76 bus | FNTV 140V | private coach steps | Bacoma 2025 | STCP G--K | Erechim | TGSRTC | Jakarta | B | 53-3052 | ASHE 8212 |
  | 77 lorry | minimum, INSEE 641A | haulage D | Guadalajara driver-mechanic | ANTRAM heavy, clause 61 | Guarulhos C/D to 7 axles | 1,024 a day | Cilegon sector 1 | B | 53-3032 | ASHE 8211 |
  | 78 tanker | INSEE 641A | haulage E | Exolum | ANTRAM with risk and tank allowances | Guarulhos + 30 % | 1,111 a day | Cilegon sector 1 | C | federal wage schedule 7--8 | careers service 48 h |
  | 79 forklift | INSEE 652A | haulage C | Guadalajara forklift hand | ANTRAM operator | Guarulhos forklift | 933 a day | city of Tangerang | B | 53-7051 | ASHE 8222 |
  | 80 warehouse | INSEE 653A | haulage B | Madrid logistics, hand | ANTRAM goods checker | Guarulhos, four posts | 704 a day | Cilegon sector 2 | A | 53-7065 | ASHE 9252 |
  | 81 docks | minimum, INSEE 652B (open top band) | Rotterdam bulk terminal | Las Palmas handlers | OPERFOZ IX--IV | IP-BR-PR2 | port lascar scale | Samarinda | B | ILA master contract | careers service 43 h |
  | 82 refuse | city of Paris, INSEE 644A | municipal scale 5 | Majadahonda with seniority | public service, operational assistant | Teresina collector + 40 % | 840 a day | Surakarta | A | New York City, line between two printed sums | ASHE 9225 |
  | 83 recycling | INSEE 684B | waste firms (GEO Services) scale B, April 2025 | recycling agreement 2026 with seniority | ARM Madeira levels 1--3 | Teresina landfill + 40 % | 565 a day | Tangerang district, sector 2 | A | 53-7062 | careers service 42 h |
  | 84 removals | minimum, INSEE 676B | haulage B, C, D | Guadalajara hand, packer | ANTRAM driver's helper | Guarulhos helper, stower | 840 a day | Cilacap | A | 53-7062 | ASHE 9253 |
- **Weak cells:** 78 FR (all lorry drivers stand in) and 81 BR (a state minimum stands in); 82 FR after five years (the band is of refuse lorry drivers, loaders have none); 82 NL (scale 5 assumed; loaders of waste firms stand in scale B of GEO Services, 2,768 to 2,943);
  82 US (one city, far above the national median of 49,690; said in the text); 83 NL (table of 2025; the agreement of April 2026 with twice 3.5 % is known from cnv.nl only as a summary); 83 PT (Madeira only, levels over the years assumed); 84 FR (one band for all ages) and UK (ASHE 9253 is the nearest group);
  83 and 84 share the US group 53-7062; IN of the whole part (the legal minimum by class of skill and area, raised by 3 % a year); ID everywhere.
- **Read with a proviso:** `stl.files.prepr.io` (Dutch reference functions) and `irp.cdn-website.com` (Teresina agreement) answer 403 for robots.txt itself (UNKNOWN in `tools/robots_ok.py`) but serve the files; eur-lex answers 202.
- **Refused, dead or empty, not used:** osha.gov (403 on all recycling pages); borm.es (bot gate); legifrance (403); www2.gov.pt (502); asdc.org.in forklift packs, HSE pages on refuse collection, material recycling and waste fires, a careers service page for refuse collectors (all 404); eur-lex 2008/68 (empty). Closed or private copies not opened: juristique, fiche-paie, travail-industrie, salerya, salaristabel, legisocial, convention.fr, salario.com.br, hukumonline, pontotel.
- **Searches with no result:** the pay table of GEO Services after April 2026; a Dutch or Portuguese qualification for refuse work; hours of the short courses in PT, IN and ID for 82--84; the American furniture movers as a group of their own.
- **Fetched HTML or PDF only**; no spreadsheet, data file or archive.

## Stint 10 (2026-12-22/23): the closing pass over all 84 careers
- **Edited straight in `parts/book2/careers/*.tex`.** The chapter sources in `sources/notes/book2-research/src/*.txt` are out of date from here on: never regenerate a chapter from them. Pay still comes from `cfg/<slug>.py` with `mkpay.py`, then `tools/pay_table.py <slug>`.
- **Outlook:** every sentence with openings or growth removed; the number of people in the job today stays with its row.
- **Refuse collector, US:** pay moved from New York City to the national percentiles of SOC 53-7081 (the method of the other careers: P10, P25, half-way to the median, median; all E). New York stays in the text as an example.
- **Pay rows on one employer or area in the US** now say so in the glance box: federal workshops, Postal Service, federal dams, a naval shipyard, federal hospitals, plants and drivers, the ports of the Atlantic and Gulf coasts (22 chapters).
- **Table cells:** "no figure found" printed under Length and under "How places are given" is now a dash or "none found" (279 cells).
- **Diagrams "Routes in":** in the car, lorry, farm, heavy equipment, aircraft, avionics and marine mechanics the two middle boxes were crossed (the course stood on the way for helpers, training at work on the way for school leavers); exchanged. Motorcycle, bicycle, tyre and recycling: boxes that were conditions or steps replaced. Chemical plant, refinery and reactor operators: a post held before the job is no longer drawn as its next step.
- **Preface:** the list of what a profile holds follows the finished chapters; careers services are named among the sources of pay.
- **Number check:** 131 or so blocks are left; all were judged. Eight of them are only the "4" of `\needspace` in front of a list. They are sums, differences and conversions, or two rows read together.
- **Assumption that stays:** the years on the arrows of "Where it leads" and the personality charts are the book's own, and say so.
- **Four more US rows on the national percentiles:** forge worker, surface treatment operator, industrial spray painter and quality inspector. Their federal pay at ten years (Norfolk area) lay at or above the best-paid tenth of the whole country, so the federal table was not a fair picture of the trade. All cells are now E. The other trades on federal scales stay there, with the national median in the text beside them.
- **Page breaks:** `\needspace` before each "Where it leads" diagram keeps the diagram and "Related careers" together, so that no chapter ends on a page with the related careers alone. Change its number if a chapter gets more related careers.
- **Shared on purpose:** six neighbouring metal chapters quote the same accident rates of their common branch (22.6, 26.4, 3.2), because no figure per trade was found.
- **After a stopped build** delete the truncated `.aux` and `.out` of Book 2 in `build/book2/` by name, or the next build dies with "File ended while scanning".
- **List introductions:** `\needspace` keeps "The technician:" and the like with its list in twelve chapters whose first page is full.
- **Length column:** a licence that must be held for some time before is an entry condition, not a length; it stands under Entry in the driver chapters.
- **For the page reader, first:** (1) "Routes in" diagrams of chapters 60--73, which were redrawn; (2) pay table, measure box and glance box of the refuse collector, forge worker, surface treatment operator, spray painter and quality inspector; (3) last pages of all chapters; (4) aircraft maintenance engineer and avionics technician side by side; (5) the shortest profiles, just above 2,100 words (recycling, forklift, metal fabricator, surface treatment, non-destructive testing, warehouse, sheet metal, removals); (6) the French pay bands, which are coarse, and the Indian rows that jump from a trainee's stipend to a scale.

## Stint 11 (2026-12-23): the page reader's findings corrected
All 153 lines of `sources/notes/book2-step3-findings.md` are marked at their start (FIXED, LEFT, REJECTED, with the reason for the last two).

- **French pay, one rule for the whole book.** Median band of gross annual pay by age, INSEE Base Tous salariés 2023, kind E (`data/derived/fr_insee_bts2023.csv`), wherever INSEE's list of trades puts the trade in a unit. Work is taken to start at about 20: entry = ages 19--22, 2--3 and 5 years = 23--26, 10 years = 27--30. A post reached after some nine years of work (production supervisor, maintenance planner) starts at 27--30, then 31--34 twice, then 39--42, and the box says so. No band for an age: the next older one; no band by age: all ages. A band at ten years below the one before it (few answers): the next older one. The lower end is never under the legal minimum of 2026 (22,768 euros). The minimum rates of the agreements stay in the text, named minimum rates; their rows (`<prefix>:fr-place`) stay in the ledgers for those sentences.
- **Unit per career:** 473B automation; 473C electronics technician, semiconductor; 474A draughtsperson; 474B manufacturing technician; 474C additive, non-destructive testing, quality technician; 477A maintenance planner (shifted); 477B industrial maintenance, instrumentation, mechatronics; 477C aircraft, avionics; 479B metrology; 484A production supervisor (shifted); 485A nuclear; 621G miner; 622C panel builder; 623A boilermaker, forge, sheet metal; 623G CNC, machine operator; 624E quality inspector; 624F surface treatment, spray painter; 625A chemical plant, refinery; 625C composites, plastics, pharmaceutical; 625D meat; 625F packaging; 625H power plant; 626B foundry, glass, quarry, steel; 626C paper mill; 627A textile; 627B sewing; 627D cabinetmaker, wood machinist; 627F printing; 628A millwright, rolling stock, toolmaker; 628B industrial electrician; 628E water treatment; 632C boat builder; 634A body repairer, vehicle painter; 634B metal fabricator; 634C car, motorcycle, bicycle, truck and bus, agricultural, vehicle electrician; 634D heavy equipment, marine, watchmaker; 635A shoemaker, leather, tailor, upholsterer; 641A lorry, tanker; 641B bus; 642A taxi; 643A delivery; 652A forklift; 652B dock; 653A warehouse; 672A electronics assembler; 673C production line; 674C food; 676B removals; 682A tyre; 684B recycling, refuse.
- **Not on the survey:** biomedical equipment technician (a public hospital scale, S) and offshore technician (no such job in France). No career keeps an agreement for its French row.
- **Flat French rows** (one band for all the ages the table needs, or bands from 27 only) are explained in the box: textile, sewing, paper mill, miner, delivery, taxi, lorry, tanker, dock, removals.
- **Pay file:** the survey rows are made by `fr()` in `sources/notes/book2-research/mkpay.py`; `fr_ages` in a config shifts the ages. New rows per career: `<prefix>:fr-bts`, `:fr-pcs`, `:fr-est-0`, `-2-3`, `-5`, `-10`.
- **British pay, one basis:** a full-time year of 37.5 hours a week at the legal minimum of 2026 (24,784.50 pounds, row `indpay:uk-floor`) is the lowest cell printed. Agricultural machinery, bicycle, dock, heavy equipment, marine, motorcycle, recycling, taxi, vehicle electrician and quarry run in a straight line from it to the careers service's figure at ten years; the box says so. Draughtsperson, nuclear, refinery and pharmaceutical entries were raised to it. Tanker driver: the survey of all lorry drivers read one step higher. Avionics: the same survey group (5234) as the aircraft mechanic.
- **Other bases changed:** NL millwright and industrial electrician on the metal agreement, group E, like the maintenance technician; ES chapters 60--67 on the workshop agreement of Navarra; ES lorry driver and forklift operator on the Madrid logistics agreement of the delivery driver and warehouse operative (rows `roadt:es-mdrv`, `roadt:es-mspe`); ID vehicle electrician on Semarang, forklift on Cilegon sector 2; BR aircraft mechanic on the public technician of INB, as avionics.
- **Lengths of British apprenticeships:** added where Skills England prints one (additive, marine 42 months; nuclear, vehicle painter, body repairer, maintenance planner 36; recycling 12). No duration is printed on the pages of sewing machinist, composites, mechatronics maintenance, engineering maintenance, supply chain warehouse and removals: the dash stays.
- **Told twice:** one place kept, the other given a fact of its own. Driving hours in 77 only, lifting advice in 80 only, accidents of lorry tyres in 64, under a car in 60, the French metal rate (22.6) in 25 for the metal part.
- **Script results after the last edit:** `pay_check.py 2` no "glance", no "falls", 16 "jump", each with its reason in the box (boat builder, spray painter, power plant, chemical plant, miner, quarry, vehicle electrician, motorcycle, agricultural, heavy equipment, marine, rolling stock); `pay_twins.py 2` 0 pairs; `pattern_check.py 2` only tables shared by neighbours and four sums of hours.
- **Hosts:** `robots_ok.py --ledger` on the changed ledgers: none CLOSED. UNKNOWN (robots.txt itself refused) are bls.gov, dgt.gov.in and six document hosts, all cited since earlier stints.
- **Shared style, not touched:** the box "How it is measured" is breakable in `styles/onecareer.sty`; in Book 2 `\needspace{17..19\baselineskip}` before the section keeps it whole. An unbreakable box would do it for every book.
- **Weak rows that stay:** 635A (tailors dominate it, so shoemaker and leather worker share one row; the boxes say so), 641A for the tanker driver, 652B (open top band, no figure under 23), 676B (one band for all ages).

## Stint 12 (2026-12-23): the American pay row on national figures
- **Rule (main session):** a national figure goes before the published scale of one employer or one area. 23 US rows moved from a federal, postal, hospital or single-firm scale to the national wage percentiles of the occupation (BLS wage data of May 2025, read on O*NET OnLine), kind E, with the book's usual mapping: entry the 10th percentile, 2--3 years the 25th, 5 years half-way to the median, 10 years the median.
- **Occupation per career:** 51-4041 CNC machinist; 51-4111 toolmaker; 47-2211 sheet metal; 47-2011 boilermaker; 51-4051 steel production (furnace operators; rolling operators' median in the text); 19-4099 quality technician; 17-3028 metrology; 17-3029 non-destructive testing; 17-3026 manufacturing (shared with additive manufacturing, said in the box); 17-3013 draughtsperson; 43-5061 planner; 49-9041 industrial maintenance; 49-9044 millwright; 47-2111 industrial electrician; 49-9012 instrumentation; 49-2094 automation; 17-3024 mechatronics; 17-3023 electronics; 49-9062 biomedical; 51-8031 water; 51-8013 power plant; 49-3042 heavy equipment; 53-3032 tanker.
- **Wide groups or neighbours, said in the box:** quality technician, non-destructive testing, planner, instrumentation, industrial electrician (all electricians, as in Britain), tanker driver (all lorry drivers).
- **Read one step higher** (25th percentile, half-way, median, 75th): planner and tanker driver, because their British rows were already read that way: a planner comes from the workshop, a tanker driver has a certificate on top of the lorry licence. In a config: `us_up="reason"`.
- **Only scale kept:** dock worker, on the agreement of all container ports of the Atlantic and Gulf coasts; the box says so.
- **The old scales** stay in the text as what one employer pays (Norfolk workshops, Postal Service, Maine shipyard, Veterans Affairs, Hanford, Cleveland-Cliffs, dams), each amount once. The rows `<prefix>:us-place` are gone.
- **Lorry driver corrected:** the 25th and 75th percentiles in the ledger (48,710 and 66,190) were not those of the page (47,960 and 69,120); its pay at 2--3 years is now 47,960. All other `us-oes` rows of the book were compared with their pages the same day: they agree. The address of 51-2028 (panel builder, assembler) did not exist; the page is that of 51-2022.
- **Tools:** `mkpay.py` knows `us_date`, `us_up`, `us_url`; the configs in `cfg/` are up to date and reproduce every ledger and pay file named here.
