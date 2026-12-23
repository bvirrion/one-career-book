# Book 2 progress --- Industrial Trades (writer's state; read first after a restart)

Run file: `sources/BATCH_BOOKS_2_3_8.md`. Notes: `sources/notes/book2.md` (your log: scale library, sources refused,
searches done, gaps, datasets that would fill them). Entry `one_career_book_2_industrial-trades.tex`; build `build/book2`.
Scaffold by the main session, 2026-12-22.

**Next:** nothing left to write; the book is ready for the main session to close (Stint 12 below).

## Step 0: shared research

| ledger | prefix | status | rows |
|---|---|---|---|
| `sources/ledger/study-industrial-pay.md` (agreements, public scales, wage surveys) | `indpay` | written 2026-12-22 | 144 |
| `sources/ledger/study-industrial-routes.md` (qualification lists PT, BR, IN; accident rates FR, ES, UK, US by industry) | `indrt` | written 2026-12-22 | 236 |
| `sources/ledger/study-vehicles.md` (motor trade, transport and vehicle makers: agreements, scales, minimum wages) | `veh` | written 2026-12-22 | 69 |
| `sources/ledger/study-road-transport.md` (driver rules, road haulage agreements, minimum wages) | `roadt` | written 2026-12-22 | 40 |

## Step 1: the 84 careers (slugs fixed here; prefixes registered when chosen)


**Production** (`\part{Production}` added with career 1)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 1 | production line operator | production-line-operator | `plineop` | written 2026-12-22, pages looked at | 8 | 71 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 2 | machine operator | machine-operator | `machop` | written 2026-12-22, pages looked at | 8 | 61 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 3 | food production operative | food-production-operative | `foodop` | written 2026-12-22, pages looked at | 7 | 60 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 4 | meat process worker | meat-process-worker | `meatpw` | written 2026-12-22, pages looked at | 7 | 70 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 5 | packaging technician | packaging-technician | `packtec` | written 2026-12-22, pages looked at | 7 | 52 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 6 | printing press operator | printing-press-operator | `prpress` | written 2026-12-22, pages looked at | 7 | 73 | fr 4 in 3 id 3 us 4 uk 4 (18) |
| 7 | textile machine operator | textile-machine-operator | `texop` | written 2026-12-22, pages looked at | 7 | 53 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 8 | sewing machinist | sewing-machinist | `sewmac` | written 2026-12-22, pages looked at | 7 | 54 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 9 | tailor and dressmaker | tailor-and-dressmaker | `tailor` | written 2026-12-22, pages looked at | 7 | 62 | fr 4 br 2 id 3 us 4 uk 4 (17) |
| 10 | upholsterer | upholsterer | `uphol` | written 2026-12-22, pages looked at | 7 | 69 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 11 | cabinetmaker and furniture maker | cabinetmaker-and-furniture-maker | `cabin` | written 2026-12-22, pages looked at | 7 | 62 | fr 4 br 2 id 3 us 4 uk 4 (17) |
| 12 | wood machinist | wood-machinist | `woodmac` | written 2026-12-22, pages looked at | 7 | 66 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 13 | boat builder | boat-builder | `boat` | written 2026-12-22, pages looked at | 7 | 78 | fr 4 br 4 in 2 id 3 us 4 uk 4 (21) |
| 14 | plastics moulding technician | plastics-moulding-technician | `plasmo` | written 2026-12-22, pages looked at | 8 | 59 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 15 | composites technician | composites-technician | `compo` | written 2026-12-22, pages looked at | 8 | 43 | br 2 in 3 id 4 us 4 uk 4 (17) |
| 16 | additive manufacturing technician | additive-manufacturing-technician | `addman` | written 2026-12-22, pages looked at | 112--119 | 59 | fr 4 br 2 id 4 us 4 uk 4 (18) |
| 17 | semiconductor fabrication technician | semiconductor-fabrication-technician | `chipfab` | written 2026-12-22, pages looked at | 120--127 | 68 | fr 4 br 2 id 4 us 4 uk 4 (18) |
| 18 | production supervisor | production-supervisor | `prsup` | written 2026-12-22, pages looked at | 128--135 | 68 | fr 4 br 2 in 3 id 4 us 4 uk 4 (21) |
| 19 | shoemaker | shoemaker | `shoe` | written 2026-12-22, pages looked at | 136--143 | 68 | fr 4 br 2 in 4 id 3 us 4 uk 4 (21) |
| 20 | leather worker | leather-worker | `leath` | written 2026-12-22, pages looked at | 144--150 | 64 | nl 4 br 2 id 3 us 4 uk 4 (17) |
| 21 | glass production operator | glass-production-operator | `glasop` | written 2026-12-22, pages looked at | 7 | 58 | br 2 id 4 us 4 uk 4 (14) |

**Metal** (`\part{Metal}` added with career 22)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 22 | CNC machinist | cnc-machinist | `cncmac` | written 2026-12-22, pages looked at | 7 | 34 | fr 4 id 4 us 4 uk 2 (14) |
| 23 | toolmaker | toolmaker | `toolm` | written 2026-12-22, pages looked at | 7 | 35 | fr 4 id 4 us 4 uk 4 (16) |
| 24 | sheet metal worker | sheet-metal-worker | `sheetm` | written 2026-12-22, pages looked at | 7 | 28 | fr 4 id 4 us 4 (12) |
| 25 | metal fabricator | metal-fabricator | `metfab` | written 2026-12-22, pages looked at | 7 | 26 | id 4 (4) |
| 26 | boilermaker | boilermaker | `boilm` | written 2026-12-22, pages looked at | 7 | 28 | fr 4 id 4 us 4 (12) |
| 27 | forge worker | forge-worker | `forgew` | written 2026-12-22, pages looked at | 7 | 36 | id 4 uk 4 (8) |
| 28 | foundry worker | foundry-worker | `foundw` | written 2026-12-22, pages looked at | 7 | 46 | br 2 id 4 us 4 uk 4 (14) |
| 29 | steel production operator | steel-production-operator | `steelop` | written 2026-12-22, pages looked at | 7 | 42 | fr 4 br 2 id 4 us 4 uk 4 (18) |
| 30 | surface treatment operator | surface-treatment-operator | `surft` | written 2026-12-22, pages looked at | 7 | 31 | id 4 uk 4 (8) |
| 31 | industrial spray painter | industrial-spray-painter | `spray` | written 2026-12-22, pages looked at | 7 | 53 | in 2 id 4 uk 4 (10) |

**Quality and methods** (`\part{Quality and methods}` added with career 32)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 32 | quality inspector | quality-inspector | `qinsp` | written 2026-12-22, pages looked at | 7 | 40 | in 4 id 4 uk 4 (12) |
| 33 | quality technician | quality-technician | `qtech` | written 2026-12-22, pages looked at | 7 | 37 | fr 4 in 3 us 4 uk 4 (15) |
| 34 | metrology technician | metrology-technician | `mtrol` | written 2026-12-22, pages looked at | 8 | 42 | fr 4 br 2 us 4 uk 4 (14) |
| 35 | non-destructive testing inspector | non-destructive-testing-inspector | `ndti` | written 2026-12-22, pages looked at | 7 | 46 | fr 4 id 4 us 4 uk 4 (16) |
| 36 | manufacturing technician | manufacturing-technician | `mfgt` | written 2026-12-22, pages looked at | 8 | 40 | fr 4 in 3 id 4 us 4 uk 4 (19) |
| 37 | mechanical draughtsperson | mechanical-draughtsperson | `mdraw` | written 2026-12-22, pages looked at | 8 | 36 | fr 4 br 2 id 4 us 4 uk 4 (18) |
| 38 | maintenance planner | maintenance-planner | `mplan` | written 2026-12-22, pages looked at | 8 | 37 | fr 4 in 3 id 4 us 4 uk 4 (19) |

**Maintenance, electrical and electronic** (`\part{Maintenance, electrical and electronic}` added with career 39)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 39 | industrial maintenance technician | industrial-maintenance-technician | `indmaint` | written 2026-12-22, pages looked at | 8 | 50 | fr 4 id 4 us 4 uk 4 (16) |
| 40 | millwright | millwright | `milwrt` | written 2026-12-22, pages looked at | 8 | 38 | fr 4 in 3 id 4 us 4 (15) |
| 41 | industrial electrician | industrial-electrician | `indele` | written 2026-12-22, pages looked at | 8 | 39 | fr 4 br 2 in 3 id 4 us 4 uk 4 (21) |
| 42 | instrumentation technician | instrumentation-technician | `instec` | written 2026-12-22, pages looked at | 8 | 37 | fr 4 br 2 in 3 id 4 us 4 uk 4 (21) |
| 43 | automation and PLC technician | automation-technician | `autotec` | written 2026-12-22, pages looked at | 8 | 40 | fr 4 br 2 in 3 id 4 us 4 uk 4 (21) |
| 44 | mechatronics and robotics technician | mechatronics-technician | `mectro` | written 2026-12-22, pages looked at | 8 | 35 | fr 4 br 2 in 3 id 4 us 4 uk 4 (21) |
| 45 | electronics technician | electronics-technician | `eltech` | written 2026-12-22, pages looked at | 8 | 37 | fr 4 br 2 id 4 us 4 uk 4 (18) |
| 46 | electronics assembler | electronics-assembler | `elasm` | written 2026-12-22, pages looked at | 8 | 32 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 47 | electrical panel builder | electrical-panel-builder | `panelb` | written 2026-12-22, pages looked at | 8 | 37 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 48 | biomedical equipment technician | biomedical-equipment-technician | `bioeq` | written 2026-12-22, pages looked at | 8 | 44 | br 4 in 4 us 4 (12) |
| 49 | watchmaker | watchmaker | `wtchm` | written 2026-12-22, pages looked at | 8 | 45 | nl 4 br 2 in 4 id 4 sa 4 us 4 uk 4 (26) |

**Process plants and extraction** (`\part{Process plants and extraction}` added with career 50)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 50 | water and wastewater treatment operator | water-treatment-operator | `watop` | written 2026-12-22, pages looked at | 8 | 54 | fr 4 br 2 in 4 id 4 us 4 uk 4 (22) |
| 51 | power plant operator | power-plant-operator | `ppop` | written 2026-12-22, pages looked at | 8 | 53 | fr 4 br 3 in 3 id 3 us 4 uk 4 (21) |
| 52 | nuclear reactor operator | nuclear-reactor-operator | `nucop` | written 2026-12-22, pages looked at | 8 | 46 | br 3 in 4 us 4 uk 4 (15) |
| 53 | chemical plant operator | chemical-plant-operator | `cheop` | written 2026-12-22, pages looked at | 8 | 49 | br 3 in 3 id 3 us 4 uk 4 (17) |
| 54 | refinery operator | refinery-operator | `refop` | written 2026-12-22, pages looked at | 8 | 54 | fr 4 br 3 in 3 id 3 us 4 uk 4 (21) |
| 55 | pharmaceutical process operator | pharmaceutical-process-operator | `phaop` | written 2026-12-22, pages looked at | 8 | 45 | fr 4 pt 4 br 4 in 3 id 3 us 4 uk 4 (26) |
| 56 | paper mill operator | paper-mill-operator | `papop` | written 2026-12-22, pages looked at | 7 | 58 | fr 4 br 3 in 3 id 3 us 4 uk 4 (21) |
| 57 | offshore oil and gas technician | offshore-technician | `ofs` | written 2026-12-22, pages looked at | 8 | 52 | in 4 id 3 us 4 (11) |
| 58 | miner | miner | `miner` | written 2026-12-22, pages looked at | 7 | 62 | fr 4 br 3 in 3 id 3 us 4 uk 4 (21) |
| 59 | quarry worker | quarry-worker | `quarry` | written 2026-12-22, pages looked at | 8 | 52 | fr 4 br 3 in 3 id 3 us 4 uk 3 (20) |

**Vehicles and machines** (`\part{Vehicles and machines}` added with career 60)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 60 | car mechanic | car-mechanic | `carme` | written 2026-12-22, pages looked at | 8 | 42 | fr 4 br 2 in 2 id 3 us 4 uk 4 (19) |
| 61 | vehicle electrician and EV technician | vehicle-electrician | `vehel` | written 2026-12-22, pages looked at | 8 | 27 | br 2 in 2 id 4 us 4 uk 3 (15) |
| 62 | vehicle body repairer | vehicle-body-repairer | `vbody` | written 2026-12-22, pages looked at | 8 | 37 | fr 4 br 2 in 2 id 3 us 4 uk 4 (19) |
| 63 | vehicle paint technician | vehicle-paint-technician | `vpain` | written 2026-12-22, pages looked at | 8 | 33 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 64 | tyre and fast-fit technician | tyre-technician | `tyret` | written 2026-12-22, pages looked at | 8 | 41 | br 2 in 2 id 3 us 4 uk 4 (15) |
| 65 | motorcycle mechanic | motorcycle-mechanic | `motom` | written 2026-12-22, pages looked at | 8 | 34 | fr 4 br 2 in 2 id 3 us 4 uk 3 (18) |
| 66 | bicycle mechanic | bicycle-mechanic | `bicym` | written 2026-12-22, pages looked at | 8 | 33 | br 2 in 2 id 3 us 4 uk 3 (14) |
| 67 | truck and bus mechanic | truck-and-bus-mechanic | `trubu` | written 2026-12-22, pages looked at | 8 | 41 | br 2 in 3 id 3 us 4 (12) |
| 68 | agricultural machinery technician | agricultural-machinery-technician | `agmac` | written 2026-12-22, pages looked at | 8 | 33 | br 2 in 2 id 3 us 4 uk 3 (14) |
| 69 | heavy equipment mechanic | heavy-equipment-mechanic | `hvyeq` | written 2026-12-22, pages looked at | 8 | 29 | fr 4 br 2 id 3 us 4 uk 3 (16) |
| 70 | marine mechanic | marine-mechanic | `marme` | written 2026-12-22, pages looked at | 8 | 41 | br 2 in 2 id 3 us 4 uk 3 (14) |
| 71 | rolling stock technician | rolling-stock-technician | `rolst` | written 2026-12-22, pages looked at | 8 | 36 | id 4 us 4 uk 2 (10) |
| 72 | aircraft maintenance engineer | aircraft-maintenance-engineer | `airme` | written 2026-12-22, pages looked at | 8 | 40 | br 2 in 2 id 4 us 4 uk 4 (16) |
| 73 | avionics technician | avionics-technician | `avion` | written 2026-12-22, pages looked at | 8 | 30 | br 2 in 2 id 3 us 4 uk 2 (13) |

**Road transport and logistics** (`\part{Road transport and logistics}` added with career 74)

| # | career | slug | prefix | status | pages | own rows | E cells |
|---|---|---|---|---|---|---|---|
| 74 | delivery driver | delivery-driver | `deliv` | written 2026-12-22, pages looked at | 567--574 | 43 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 75 | taxi and ride-hail driver | taxi-driver | `taxid` | written 2026-12-22, pages looked at | 575--581 | 48 | fr 2 br 2 in 3 id 3 us 4 uk 3 (17) |
| 76 | bus and coach driver | bus-and-coach-driver | `buscd` | written 2026-12-22, pages looked at | 582--588 | 40 | in 3 id 4 us 4 uk 4 (15) |
| 77 | lorry driver | lorry-driver | `lorry` | written 2026-12-22, pages looked at | 589--596 | 34 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 78 | tanker and hazardous goods driver | tanker-driver | `tankd` | written 2026-12-22, pages looked at | 597--603 | 34 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 79 | forklift operator | forklift-operator | `forkl` | written 2026-12-22, pages looked at | 604--611 | 42 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 80 | warehouse operative | warehouse-operative | `wareh` | written 2026-12-22, pages looked at | 612--619 | 42 | fr 4 in 2 id 3 us 4 uk 4 (17) |
| 81 | dock worker | dock-worker | `dockw` | written 2026-12-22, pages looked at | 620--627 | 41 | fr 4 br 2 in 3 id 3 uk 3 (15) |
| 82 | refuse collector | refuse-collector | `refus` | written 2026-12-22, pages looked at | 628--634 | 45 | fr 2 in 2 id 3 us 2 uk 4 (13) |
| 83 | recycling plant operative | recycling-plant-operative | `recyc` | written 2026-12-22, pages looked at | 635--642 | 50 | fr 4 in 2 id 3 us 4 uk 3 (16) |
| 84 | removals operative | removals-operative | `remov` | written 2026-12-22, pages looked at | 643--650 | 47 | fr 2 in 2 id 3 us 4 uk 4 (15) |

## Stint log

- **Stint 1, 2026-12-22.** Step 0 (two shared ledgers) and careers 1--5, 37 pages of careers. Build clean (0 errors,
  0 undefined, 0 overfull), gates green, five AI stubs in place. All pages looked at; the Dutch pay of career 3 corrected
  (one column too far). No `sources/PAUSE` seen.
- **Stint 2, 2026-12-22.** Chapters 1--5 read against their ledgers and corrected; careers 6--13 written (eight); the new
  floor (2,100 words of source, at most 6 empty cells, `python3 tools/profile_size.py 2`) met by all 13. Closed sources
  replaced (`tools/robots_ok.py --ledger`: no CLOSED). Build 0/0/0, gates green, no AI stub left. Every page of
  chapters 5--13 looked at. No `sources/PAUSE` seen. A new pay config: copy `sources/notes/book2-research/cfg/boat-builder.py`,
  run `mkpay.py`, then `tools/pay_table.py <slug>`.
- **Stint 3, 2026-12-22.** onisep.fr taken out of careers 1--13 (92 rows: 63 replaced, 29 removed with their sentences); O*NET
  local-wage addresses completed in all 13 ledgers. Careers 14--20 written (seven); shoemaker and leather worker share the ASHE group
  5412 but not the pay cells or paragraphs. Build 0/0/0, gates green. Every page of chapters 14--20 looked at. No `sources/PAUSE` seen.
  Not looked at again after the Onisep edits: chapters 1--5, 8, first half of 11, end of 12, 13.
- **Stint 4, 2026-12-22.** Changed pages of stint 3 looked at. Careers 21--30 written (ten), each built and every page looked at; build 0/0/0, gates green.
  Log of sources and weak cells in `sources/notes/book2.md`. No `sources/PAUSE` seen. Next: 31 industrial-spray-painter.
- **Stint 5, 2026-12-22.** Look-alike pay tables (boilermaker, metal fabricator, forge worker, foundry worker) given their own
  figures; boat builder's working day strengthened; last pages of chapters 8, 12, 13 looked at. Careers 31--38 written (eight),
  which closes the part "Quality and methods"; every page looked at. No `sources/PAUSE` seen. Shared cells, sources and weak
  cells in `sources/notes/book2.md`. Next: 39 industrial-maintenance-technician.
- **Stint 6, 2026-12-22.** Careers 39--49 written (eleven), the whole part "Maintenance, electrical and electronic". Pay planned for the part
  as a whole (table in `sources/notes/book2.md`, section "Stint 6"). Build 0/0/0, 388 pages,
  gates green; every page of chapters 39--49 looked at (small wording changes in 46--49 after the look were checked in the text only).
  No `sources/PAUSE` seen. Next: 50 water-treatment-operator.
- **Stint 7, 2026-12-22.** Careers 50--59 written (ten), the whole part "Process plants and extraction", pay planned for the part as a whole (table in
  `sources/notes/book2.md`, section "Stint 7"). Lengths of the Indonesian vocational schools filled in for careers 41--47. Build 0/0/0, gates green;
  every page of chapters 50--59 looked at (captions and one box of 58 and 59 changed after the look). A spreadsheet fetched by mistake was deleted unread (notes). No `sources/PAUSE` seen.
  Research for career 60 begun, nothing of it in a ledger yet. Next: 60 car-mechanic.
- **Stint 8, 2026-12-22.** Careers 60--73 written (fourteen), the first half of the part "Vehicles and machines", with a shared ledger
  `sources/ledger/study-vehicles.md` (`veh`, 69 rows); pay plan, weak cells, refused sources and leads for 74--84 in `sources/notes/book2.md`,
  section "Stint 8". Every page of chapters 60--73 looked at, changed pages again after the last build. Build 0/0/0, 585 pages, gates green, no AI stub left.
  The paragraphs "The first months" of 60--66 and 68 said more than their ledger rows and were replaced; chapters 1--59 were not searched for the same
  pattern, and a few unsourced turns may remain in 60--73 (62.5 "School results matter less than hands and eyes"; "What it takes" everywhere). No `sources/PAUSE` seen. Next: 74 delivery-driver.
- **Stint 9, 2026-12-22.** Careers 74--84 written (eleven), the whole part "Road transport and logistics", which finishes the list of 84. Shared ledger
  `sources/ledger/study-road-transport.md` (`roadt`, 40 rows); pay plan, weak cells and refused sources in `sources/notes/book2.md`, section "Stint 9".
  Build 0/0/0, 672 pages, gates green, no AI stub left, PDF copied to `draft/`. Every page of chapters 74--84 looked at in full size, then small defects
  corrected (wide Length columns, captions, unsourced turns) and all of them looked at again as contact sheets after the last build. The profiles have
  2,119--2,327 words: above the floor of 2,100, but only career 74 reaches the 2,300 aimed at. Left for the closing pass: the "What it takes" lines are
  the book's own wording; 79.7 has its intro line on one page and its bullets after the pay chart on the next. No `sources/PAUSE` seen.
- **Stint 10, 2026-12-22/23.** Closing pass over all 84 chapters. Outlook sentences out, invented colour and invented quotations out, all 131
  remaining number blocks judged, routes diagrams corrected, own facts for avionics technician and aircraft maintenance engineer, five US pay rows
  moved to the national percentiles (refuse collector, forge worker, surface treatment operator, industrial spray painter, quality inspector), 22
  chapters that say in the glance box when the US row is a federal or employer scale, preface checked, `\cref` throughout, page breaks (diagram
  and related careers together, list introductions with their list), shorter Length cells. Chapters are now edited directly: the sources in
  `sources/notes/book2-research/src/` are out of date. All profiles have 2,100 words or more. No `sources/PAUSE` seen.
  Build 0/0/0, gates green, no AI stub left, PDF copied to `draft/`, 672 pages.
- **Stint 11, 2026-12-23.** The page reader's 153 findings worked through and marked in `sources/notes/book2-step3-findings.md`. French pay on the
  INSEE survey band by age wherever a unit fits (no career keeps an agreement; biomedical stays on its public scale, offshore has no French job), British cells never
  below a full-time year of 37.5 hours at the legal minimum, one Spanish, Dutch or Brazilian basis for neighbouring trades, boxes that explain every jump and
  flat row, facts told twice reduced to one place, outlook wording out. Rules, units and script results in `sources/notes/book2.md`, section "Stint 11".
  Build 0/0/0, 678 pages, gates green, every changed page looked at, PDF copied to `draft/`. All profiles 2,100 words or more. No `sources/PAUSE` seen.
- **Stint 12, 2026-12-23.** US pay rows on national wage percentiles (kind E): the 21 careers that showed a federal, postal or hospital scale, and boilermaker
  and steel production operator, which showed the agreement of one site and one firm. Dock worker keeps the coast-wide agreement; the box says why. Planner and
  tanker driver are read one step higher, as their British rows were. Lorry driver: two US percentiles corrected from the page. The old scales stay in the text as
  what one employer pays. Rules and occupations in `sources/notes/book2.md`, section "Stint 12". `pay_check` 0 glance, 0 falls, 15 jumps explained in the boxes;
  `pay_twins` 0 pairs; no profile under 2,100 words. Build 0/0/0, 677 pages, gates green, every changed page looked at, PDF copied to `draft/`. No `sources/PAUSE` seen.
