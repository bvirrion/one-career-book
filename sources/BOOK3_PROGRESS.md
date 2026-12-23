# Book 3 progress --- Service Trades (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOKS_2_3_8.md`. Notes: `sources/notes/book3.md` (your log: scale library, sources refused,
searches done, gaps, datasets that would fill them). Entry `one_career_book_3_service-trades.tex`; build `build/book3`.
Scaffold by the main session, 2026-12-22.

**Next:** nothing open for the writer. All 74 careers are written, the page reader (Step 3) has looked at every page, and its 101 findings are worked through (100 fixed, 1 left).

## Closing pass (careers 1--41, stint 8, 2026-12-22)

- **Invented colour: done for all of careers 1--41.** Every sentence without a number was read against the rows of its ledger; 34 opening
  paragraphs and about 50 other sentences in 36 chapters were rewritten from the rows, or cut. Careers 42--74 were written or checked under the rule.
- **Sentences with a number were not re-read against the saved sources in this pass** (they had been, chapter by chapter, when written).
- **Pay cells:** the United States cells of cook, kitchen porter, barber, beautician and lifeguard moved from estimates to the scale of New York State
  (20 cells, E to S). Hotel housekeeper and animal care worker stay estimates: the state's titles are other jobs.
- **Worked through in stint 9 (see the notes there); until then not worked through:** the other scales listed in the notes under "Stint 6" (CNIS in Portugal, Extremadura, French public grids and IDCC 2264, Dutch
  hospital and nursing-home agreements). Boulder gives a minimum, a middle and a maximum but no years, so its cells would stay estimates.
- Paragraphs that said the same thing twice inside one chapter removed (`tools/dup.py` in the research folder): hotel housekeeper, hotel manager, hotel
  receptionist, barber, mobile phone repair technician.
- Chapter titles of careers 42--74 put into sentence case, as in the other books.

## Step 0: shared research

| ledger | prefix | status | rows |
|---|---|---|---|
| study-hospitality-pay | hosp | done; add rows for careers 10--27 as needed | 42 |
| study-culinary-training | culi | done | 39 |
| study-bakery-pay | bakp | done; ES row replaced in stint 2 (Valencian agreement) | 11 |
| study-food-rules | foodr | done in stint 2: hygiene rules (BR, IN, ID) and lengths of vocational courses (IN ITI, BR technical courses, ID SMK, PT level 2 and 4); fills the last column of every food and hospitality routes table | 17 |
| study-food-shops-pay | foods | done (butchers, fish shops, meat trade: FR, NL, ES, PT) | see file |
| study-travel-pay | trav | done in stint 4 (travel agencies, guides) | see file |
| study-hairbeauty-pay | hairb | done in stint 4 (hairdressing, barbers, beauty) | see file |
| study-leisure-pay | leis | done in stint 5 (sport, pools, guides, Karnataka's minimum wages by zone) | 23 |
| study-care-pay | carpay | done in stint 6 (care, childcare, porters, homes, household work) | see file |
| study-ny-state-pay | nyst | done in stint 6 (New York State grades 5--14, 17, 19; titles for many service jobs) | see file |
| (retail, cleaning, security) |  | to do, before the first career of each family |  |

## Step 1: the 74 careers (slugs fixed here; prefixes registered when chosen)


**Food** (`\part{Food}` added with career 1)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | fast-food crew member | fast-food-crew-member | crew | written, pages looked at | 8 | 45 | 20 (nl 3, in 4, id 3, sa 4, us 4, uk 2) |
| 2 | cook | cook | cook | written, pages looked at | 8 | 37 | 14 (fr 3, nl 3, id 4, sa 1, uk 3) |
| 3 | chef | chef | chef | written, pages looked at | 7 | 27 | 14 (fr 3, nl 3, id 4, uk 4) |
| 4 | pastry chef | pastry-chef | past | written, pages looked at | 7 | 32 | 21 (fr 3, nl 3, id 4, sa 4, us 4, uk 3) |
| 5 | baker | baker | baker | written, pages looked at | 7 | 21 | 24 (fr 3, nl 3, es 3, id 4, sa 4, us 4, uk 3) |
| 6 | butcher | butcher | butch | written, pages looked at | 7 | 36 | 24 (fr 2, es 3, in 4, id 4, sa 4, us 4, uk 3) |
| 7 | fishmonger | fishmonger | fishm | written, pages looked at | 7 | 32 | 23 (br 4, in 4, id 4, sa 4, us 4, uk 3) |
| 8 | cheesemaker | cheesemaker | chee | written, pages looked at | 7 | 35 | 20 (fr 3, br 2, in 4, id 4, us 4, uk 3) |
| 9 | chocolatier | chocolatier | choc | written, pages looked at | 7 | 27 | 11 (id 4, us 4, uk 3) |
| 10 | catering manager | catering-manager | catm | written, pages looked at | 7 | 43 | 19 (nl 3, id 4, sa 4, us 4, uk 4) |
| 11 | kitchen porter | kitchen-porter | porter | written, pages looked at | 7 | 26 | 5 (id 3, uk 2) |

**Hospitality and travel** (`\part{Hospitality and travel}` added with career 12)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 12 | waiter | waiter | waiter | written, pages looked at | 7 | 40 | 10 (nl 1, id 3, us 4, uk 2) |
| 13 | barista | barista | barista | written, pages looked at | 7 | 46 | 11 (nl 2, id 3, sa 4, uk 2) |
| 14 | bartender | bartender | barten | written, pages looked at | 7 | 37 | 11 (nl 2, id 3, us 4, uk 2); sa: the job does not exist |
| 15 | sommelier | sommelier | somm | written, pages looked at | 7 | 33 | 21 (nl 2, br 4, in 4, id 4, us 4, uk 3); sa: the job does not exist |
| 16 | restaurant manager | restaurant-manager | restm | written, pages looked at | 7 | 30 | 22 (nl 2, in 4, id 4, sa 4, us 4, uk 4) |
| 17 | hotel receptionist | hotel-receptionist | hrec | written, pages looked at | 7 | 38 | 15 (nl 2, id 3, sa 4, us 4, uk 2) |
| 18 | hotel housekeeper | hotel-housekeeper | hskp | written, pages looked at | 7 | 37 | 14 (nl 1, id 3, sa 4, us 4, uk 2) |
| 19 | concierge | concierge | concg | written, pages looked at | 7 | 31 | 20 (nl 3, in 4, id 3, sa 4, us 4, uk 2) |
| 20 | hotel manager | hotel-manager | hman | written, pages looked at | 7 | 39 | 29 (nl 1, es 4, br 4, in 4, id 4, sa 4, us 4, uk 4) |
| 21 | tour guide | tour-guide | tourg | written, pages looked at | 7 | 42 | 27 (nl 2, pt 4, br 3, in 4, id 3, sa 4, us 4, uk 3) |
| 22 | mountain guide | mountain-guide | mtg | written, pages looked at | 7 | 35 | 35 (fr 4, nl 2, es 4, pt 4, br 4, in 3, id 4, sa 4, us 4, uk 2) |
| 23 | travel agent | travel-agent | trava | written, pages looked at | 7 | 26 | 29 (fr 2, nl 2, pt 2, br 4, in 4, id 4, sa 4, us 4, uk 3) |
| 24 | holiday representative | holiday-representative | horep | written, pages looked at | 7 | 21 | 28 (nl 2, pt 4, br 4, in 4, id 3, sa 4, us 4, uk 3) |
| 25 | event planner | event-planner | evpl | written, pages looked at | 7 | 21 | 31 (fr 3, nl 3, pt 2, br 4, in 4, id 4, sa 4, us 4, uk 3) |
| 26 | casino dealer | casino-dealer | casd | written, pages looked at | 7 | 36 | 21 (fr 2, nl 3, es 2, pt 3, in 4, us 4, uk 3); br, id, sa: the job does not exist |
| 27 | front office manager | front-office-manager | fofm | written, pages looked at | 7 | 23 | 22 (nl 2, in 4, id 4, sa 4, us 4, uk 4) |

**Personal services** (`\part{Personal services}` added with career 28)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 28 | hairdresser | hairdresser | hairdr | written, pages looked at | 7 | 28 | 19 (br 4, in 1, id 4, sa 4, us 4, uk 2) |
| 29 | barber | barber | barbr | written, pages looked at | 7 | 19 | 15 (br 4, in 1, id 4, sa 4, uk 2) |
| 30 | beautician | beautician | beaut | written, pages looked at | 7 | 32 | 21 (nl 4, pt 2, br 4, in 1, id 4, sa 4, uk 2) |
| 31 | nail technician | nail-technician | nailt | written, pages looked at | 7 | 29 | 23 (nl 4, br 4, in 1, id 4, sa 4, us 4, uk 2) |
| 32 | massage therapist | massage-therapist | massg | written, pages looked at | 8 | 33 | 28 (fr 1, nl 4, pt 2, br 4, in 4, id 3, sa 4, us 4, uk 2) |
| 33 | fitness instructor and personal trainer | fitness-instructor | fitn | written, pages looked at | 7 | 38 | 30 (fr 4, nl 4, es 1, pt 1, br 3, in 3, id 4, sa 4, us 4, uk 2) |
| 34 | ski instructor | ski-instructor | skii | written, pages looked at | 7 | 38 | 31 (fr 4, nl 4, es 2, pt 1, br 2, in 4, id 4, sa 4, us 4, uk 2) |
| 35 | dive instructor | dive-instructor | dive | written, pages looked at | 7 | 43 | 35 (fr 4, nl 4, es 4, pt 1, br 4, in 4, id 4, sa 4, us 4, uk 2) |
| 36 | lifeguard | lifeguard | lifeg | written, pages looked at | 7 | 35 | 20 (nl 4, br 3, in 4, id 3, sa 4, uk 2) |
| 37 | driving instructor | driving-instructor | drivi | written, pages looked at | 8 | 50 | 28 (fr 2, nl 4, br 4, in 4, id 4, sa 4, us 4, uk 2) |
| 38 | dog groomer | dog-groomer | dogg | written, pages looked at | 7 | 52 | 26 (fr 1, nl 4, pt 4, in 4, id 4, sa 4, us 4, uk 1) |
| 39 | animal care worker | animal-care-worker | anica | written, pages looked at | 8 | 47 | 29 (fr 1, nl 4, pt 4, br 3, in 4, id 4, sa 4, us 4, uk 1) |
| 40 | funeral director | funeral-director | funer | written, pages looked at | 7 | 51 | 26 (pt 4, br 4, in 4, id 4, sa 4, us 4, uk 2) |
| 41 | embalmer | embalmer | embal | written, pages looked at | 8 | 45 | 29 (nl 4, pt 4, br 4, in 3, id 4, sa 4, us 4, uk 2) |
| 42 | spa therapist | spa-therapist | spath | checked and repaired in stint 7, pages looked at | 7 | 24 | 24 (nl 3, br 4, in 4, id 3, sa 4, us 4, uk 2) |
| 43 | yoga instructor | yoga-instructor | yogai | checked and repaired in stint 7, pages looked at | 7 | 19 | 27 (fr 4, nl 4, br 4, in 2, id 3, sa 4, us 4, uk 2) |
| 44 | riding instructor | riding-instructor | ridin | checked and repaired in stint 7, pages looked at | 7 | 36 | 29 (fr 3, nl 4, es 2, pt 1, br 4, in 2, id 4, sa 4, us 3, uk 2) |

**Care** (`\part{Care}` added with career 45)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 45 | care assistant | care-assistant | carea | rewritten in stint 7 (sourced text only), pages looked at | 8 | 28 | 17 (nl 4, br 2, in 2, id 4, sa 3, uk 2) |
| 46 | home care worker | home-care-worker | homec | rewritten in stint 7 (sourced text only), pages looked at | 8 | 29 | 18 (nl 4, br 2, in 2, id 4, sa 4, uk 2) |
| 47 | disability support worker | disability-support-worker | dsupp | rewritten in stint 7 (sourced text only), pages looked at | 7 | 33 | 17 (nl 4, br 2, in 2, id 4, sa 3, uk 2) |
| 48 | childcare worker | childcare-worker | childc | rewritten in stint 7 (sourced text only), pages looked at | 7 | 33 | 15 (br 2, in 2, id 4, sa 4, us 3) |
| 49 | nanny | nanny | nannies | rewritten in stint 7 (sourced text only), pages looked at | 7 | 23 | 22 (fr 4, br 2, in 2, id 4, sa 4, us 3, uk 3) |
| 50 | domestic worker | domestic-worker | domw | rewritten in stint 7 (sourced text only), pages looked at | 7 | 18 | 12 (fr 2, br 2, id 4, sa 4) |
| 51 | hospital porter | hospital-porter | hospp | rewritten in stint 7 (sourced text only), pages looked at | 7 | 29 | 10 (nl 4, br 2, id 4) |
| 52 | residential care worker | residential-care-worker | resic | rewritten in stint 7 (sourced text only), pages looked at | 7 | 25 | 10 (br 2, id 4, sa 4) |
| 53 | childminder | childminder | chmind | rewritten in stint 7 (sourced text only), pages looked at | 7 | 24 | 26 (fr 4, es 4, br 2, id 4, sa 4, us 4, uk 4) |
| 54 | nursery manager | nursery-manager | nursm | rewritten in stint 7 (sourced text only), pages looked at | 7 | 27 | 19 (fr 4, br 3, id 4, sa 4, us 4) |
| 55 | care home manager | care-home-manager | carehm | rewritten in stint 7 (sourced text only), pages looked at | 7 | 29 | 18 (nl 4, br 4, id 4, sa 4, uk 2) |

**Retail** (`\part{Retail}` added with career 56)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 56 | cashier | cashier | cashi | written in stint 7, every page looked at | 7 | 26 | 8 (id 4, sa 4) |
| 57 | sales assistant | sales-assistant | salesa | written in stint 7, every page looked at | 7 | 32 | 10 (id 4, sa 4, us 2) |
| 58 | visual merchandiser | visual-merchandiser | vismer | written in stint 7, every page looked at | 8 | 37 | 19 (es 4, br 4, id 4, sa 4, us 3) |
| 59 | florist | florist | flori | written in stint 7, every page looked at | 8 | 38 | 11 (id 4, sa 4, us 2, uk 1) |
| 60 | car salesperson | car-salesperson | carsal | written in stint 7, every page looked at | 8 | 27 | 16 (nl 1, pt 4, id 4, sa 4, us 3) |
| 61 | store manager | store-manager | stoma | written in stint 7, every page looked at | 8 | 30 | 15 (br 4, id 4, sa 4, us 3) |
| 62 | bookseller | bookseller | bksel | written in stint 7, every page looked at | 8 | 37 | 15 (es 4, id 4, sa 4, us 2, uk 1) |
| 63 | mobile phone repair technician | mobile-phone-repair-technician | phorep | written in stint 7, every page looked at | 8 | 41 | 23 (nl 4, pt 4, br 4, id 4, sa 4, us 3) |

**Security and cleaning** (`\part{Security and cleaning}` added with career 64)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 64 | security guard | security-guard | guard | written, pages looked at | 7 | 48 | 13 (id 4, sa 4, us 3, uk 2) |
| 65 | CCTV operator | cctv-operator | cctv | written, pages looked at | 8 | 46 | 13 (id 4, sa 4, us 3, uk 2) |
| 66 | parking enforcement officer | parking-enforcement-officer | parke | written, pages looked at | 8 | 51 | 20 (br 3, in 4, id 4, sa 4, us 3, uk 2) |
| 67 | private investigator | private-investigator | pinv | written, pages looked at | 8 | 50 | 39 (fr 4, nl 4, es 4, pt 4, br 4, in 4, id 4, sa 4, us 3, uk 4) |
| 68 | cleaner | cleaner | clnr | written, pages looked at | 7 | 28 | 5 (id 4, uk 1) |
| 69 | window cleaner | window-cleaner | wincl | written, pages looked at | 8 | 36 | 14 (in 4, id 4, sa 4, uk 2) |
| 70 | laundry and dry-cleaning worker | laundry-worker | laund | written, pages looked at | 8 | 44 | 14 (br 4, in 2, id 4, sa 4) |
| 71 | pest control technician | pest-control-technician | pestc | written, pages looked at | 8 | 53 | 21 (nl 4, in 4, id 4, sa 4, us 3, uk 2) |
| 72 | postal worker | postal-worker | postw | written, pages looked at | 8 | 78 | 13 (br 3, id 4, sa 4, uk 2) |
| 73 | door supervisor | door-supervisor | doors | written, pages looked at | 8 | 58 | 13 (id 4, sa 4, us 3, uk 2) |
| 74 | close protection officer | close-protection-officer | clpro | written, pages looked at | 8 | 54 | 28 (fr 4, nl 4, in 4, id 4, sa 4, us 4, uk 4) |

## Stint log

- **Stint 1 (2026-12-22):** Step 0 for food and hospitality (three shared ledgers); careers 1--5. Build 0/0/0, gates OK, five AI
  stubs in place. Every page of the five chapters looked at, 130 dpi, one page per render, and the edited pages again. Two sources
  dropped at the close because their robots.txt names Anthropic's agents under `Disallow: /`: khn.nl (replaced by the
  Staatscourant text of the same agreement) and itdc.co.in (replaced by the President's Secretariat recruitment rules).
- **Stint 2 (2026-12-22):** caib.es row replaced (robots.txt closes to ClaudeBot) by the Valencian agreement; chapters 1--5 read
  against their saved sources (about 60 unsupported sentences or labels removed); careers 6--11 written.
- **Stint 2, end:** new floor of the brief (2,100 words, at most 6 `\nodata`): all eleven chapters enriched from opened sources and
  checked with `tools/profile_size.py 3` (0 THIN, at most 3 empty cells); the routes tables of careers 1--5 float now; every page looked at.
  Career 12 (waiter) written directly to the floor. Careers 1--12: 12 profiles, build 0/0/0, gates OK.
- **Stint 3 (2026-12-22):** careers 13--20 (barista, bartender, sommelier, restaurant manager, hotel receptionist, hotel housekeeper,
  concierge, hotel manager), each with its own grade of the hospitality agreements; cross-references added in waiter, barista, chef, catering
  manager, fast-food crew member, hotel receptionist. Bartender India moved from an estimate to Puducherry's legal minimum of 2024. Every page
  looked at. The Indonesian packed-food rule (five empty cells) could not be read: see the notes.
- **Stint 4 (2026-12-22):** careers 21--29 (tour guide, mountain guide, travel agent, holiday representative, event planner, casino dealer, front office
  manager, hairdresser, barber); two shared ledgers. India's rows in travel agent and event planner were moved to Delhi's legal minimum at the close,
  because their source stood under a path closed to Claude agents (see the notes).
- **Stint 5 (2026-12-22):** look-alike pay tables separated (only barber and hairdresser remain, explained per country in the notes); careers 30--41
  (beautician, nail technician, massage therapist, fitness, ski, dive and driving instructors, lifeguard, dog groomer, animal care worker, funeral director,
  embalmer); new shared ledger `study-leisure-pay`. 336 of 480 pay cells are estimates (70 %). The page look found a UK estimate under the legal minimum in
  dog groomer and animal care worker: the minimum is printed instead. Pay searches and refused sources: notes, stint 5.
- **Stint 6 (2026-12-22):** careers 42--55 (spa therapist, yoga and riding instructor, and all of Care: care assistant, home care worker, disability support
  worker, childcare worker, nanny, domestic worker, hospital porter, residential care worker, childminder, nursery manager, care home manager). Two shared
  ledgers. 560 pay cells: S 180, A 115, G 1, E 264 (47 %, against 70 % in stint 5). Santos source replaced by the city gazette. `\cref` added where
  earlier chapters named careers that now exist. `pay_twins`: only barber and hairdresser.
- **Stint 7 (2026-12-22):** first the repair ordered by the coordinator: careers 45--55 rewritten paragraph by paragraph (no general statement, number or
  quotation without a source outside "A working day"; also figure captions, glance lines, "How this pay is measured" and "Related careers"), 42--44 checked and
  corrected. Then the pay plan of Retail and of Security and cleaning (notes, "Stint 7"), then Retail, careers 56--63 (cashier, sales assistant,
  visual merchandiser, florist, car salesperson, store manager, bookseller, mobile phone repair technician). Two shared ledgers: `study-retail-pay.md` and
  `study-security-cleaning-pay.md`. 320 pay cells: A 115, S 60, R 25, G 3, E 117 (37 %). `pay_twins`: only barber and hairdresser.
- **Stint 8 (2026-12-22):** careers 64--74 (security guard, CCTV operator, parking enforcement officer, private investigator, cleaner, window cleaner,
  laundry and dry-cleaning worker, pest control technician, postal worker, door supervisor, close protection officer), which completes the list.
  440 pay cells: O 9, S 83, A 159, E 189 (43 %). Then the closing pass over careers 1--41 (above), `\cref` for careers that now exist, and the preface
  put in line with the book. `pay_twins`: only barber and hairdresser. Sources refused and weakest cells: notes, "Stint 8".
  Last build: 570 pages, 0 errors, 0 undefined, 0 overfull, gates OK; PDF in `draft/`. Pages looked at: all of careers 64--74, the changed pay pages of careers
  2, 11, 29, 30 and 36, and a dozen more pages of careers 6--44. The other pages of careers 1--41 with a rewritten sentence were checked by script only (gaps, short pages,
  heading at the foot) and by their text.
- **Stint 9 (2026-12-22):** closing pass. All 199 blocks of `tools/number_check.py 3` looked at; about 70 needed a change, some ten sentences and twenty
  "Years" cells were wrong or unsupported. Ten pay cells moved from estimate to a published scale (baker India, chef United States, lifeguard France).
  Outlook paragraphs and generic he/she removed. Retail profiles lengthened. Short last pages pulled back where a small cut did it. `pay_twins`: only barber and
  hairdresser. Last build: 567 pages, 0 errors, 0 undefined, 0 overfull, gates OK, PDF in `draft/`. Details: notes, "Stint 9".
- **Fixer, Step 3 (2026-12-22):** the 101 findings of `sources/notes/book3-step3-findings.md`, each marked there: 100 fixed, 1 left, none rejected. Main changes: `none` rows for
  bartender and sommelier in Saudi Arabia, the shared units of three Spanish certificates, United States pay of security guard and parking officer on national statistics,
  outlook sentences gone, repeated paragraphs of neighbouring chapters cut or replaced from the ledgers, fourteen route diagrams redrawn, "Years" column cleaned, a "Licence" row
  in every glance box. Every changed page looked at. Last build: 565 pages, 0 errors, 0 undefined, 0 overfull, gates OK, PDF in `draft/`. `pay_twins`: only barber and hairdresser;
  `profile_size`: none thin (lowest 2,101 words, car salesperson). Details: notes, "Step 3".
