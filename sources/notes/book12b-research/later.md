# Half 12B: research kept for careers 13 to 41

Page texts are in the session scratchpad only: `/tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/` (raw files in `dl/`). If it is gone, fetch again:
`ncs-<slug>` = nationalcareers.service.gov.uk/job-profiles/<slug>; `rome-<code>` = the ROME sheets; `fr-ase` = assistant socio-educatif; `nl-inh`,
`nl-hansw`, `nl-hantoe` = Dutch social-work degrees; `ep-jesc` = youth and community service manager points; `fo-*` = HMPPS pages.
Figures below were read, but are **not in a ledger yet**: add the row (with source and date) before citing.

## Helpers (`scripts/`)
`mk.py` (ledger and pay file from a small Python file, see `example-pay.py`), `prof.py` (chapter, people file and image prompt from a text spec, see
`example-text.txt`), `go.sh <slug>` (all steps and the chapter build), `sheet.sh <slug>` (page sheets), `sub.py` (replacements), `prog.py` (progress row),
`multi.sh` (reads "name url" lines, checks robots.txt, saves text). The paths inside point to the scratchpad: change them if it is gone.
Limits: at most four top boxes in an `L` line; only `{cc:0|2|5|10}` keys; no bare `&`.

## France, INSEE wage bands by age (BTS 2023, medians, EUR a year; ages 23 = 19 to 22, 27 = 23 to 26, 31, 35, 39, 43, 47 likewise)
- 343A psychologists and guidance 35, 39: 30,000 to 34,999; 43, 47: 35,000 to 39,999
- 351A librarians, archivists, curators 31: 30,000 to 34,999; 35: 35,000 to 39,999; 39 to 47: 40,000 to 49,999
- 425A sub-librarians 27, 31: 26,000 to 27,999; 35, 39: 28,000 to 29,999; 43: 30,000 to 34,999
- 434A social managers 27, 31: 35,000 to 39,999; from 35: 40,000 to 49,999
- 434B and 434C social-service assistants, family advisers 23: 26,000 to 27,999; 27: 28,000 to 29,999; 31 to 43: 30,000 to 34,999; 47: 35,000 to 39,999
- 434D specialised educators 23: 26,000 to 27,999; 27: 28,000 to 29,999; 31 to 39: 30,000 to 34,999; 43: 35,000 to 39,999
- 434E 23: 24,000 to 25,999; 27: 26,000 to 27,999; 31 to 39: 28,000 to 29,999
- 435A 31, 35: 26,000 to 27,999; 39: 30,000 to 34,999
- 435B youth and leisure workers 23: 20,000 to 21,999; 27, 31: 24,000 to 25,999; 35: 26,000 to 27,999; 39: 28,000 to 29,999
- 342F 31 to 39: 40,000 to 49,999; 342H 26,000 to 27,999
- 333E 23: 26,000 to 27,999; 27: 30,000 to 34,999; 31: 35,000 to 39,999; 35 to 43: 40,000 to 49,999
- 451E 23: 26,000 to 27,999; 27: 28,000 to 29,999; 31 to 39: 30,000 to 34,999

## Netherlands, CBS 86355, 2025, EUR an hour (lower quarter, middle, upper quarter)
1021 social workers 27.1, 31.0, 35.8; 1022 psychologists and sociologists 31.0, 38.0, 44.6; 1041 group and residential workers 23.6, 27.2, 30.9

## Spain, INE 2022, EUR a year (p25, median, p75)
CNO 28: 19,810.22, 26,099.47, 36,428.56 (p10 12,656.66, p90 46,527.78); CNO 29: 18,792.12, 29,668.85, 45,126.71; CNO 37: 9,459.31, 17,578.70, 25,403.88.
A1 civil servant, level 24: `lawbpay:es-n24`.

## United Kingdom, ASHE 2025, full time, GBP a year (median unless "mean")
2461 social workers 44,666.5 (p10 33,761.7, p20 38,047, p25 39,441.9); 2462 probation, mean 46,550.7; 2464 youth work professionals, mean 37,857.9;
2469 41,446; 3221 youth and community workers 32,654 (p10 23,754, p20 26,295.5, p25 27,044.9); 3223 housing officers 34,548.7 (p20 27,060.5, p25 28,665.5);
3224 counsellors 31,030.5 (p20 27,705.3); 3229 30,121.1 (p20 25,165.5); 3572 careers advisers 32,389.1 (p20 27,256.6); 1232 42,835.1;
2115 social scientists 43,310 (p20 28,963); 2119 43,566; 2162 43,749.5 (p20 38,161.4); 4135 library clerks 28,012.8; 2471 and 2472 still to look up.
Points 45,997, 47,432, 48,863 for youth and community service managers (`ep-jesc`).

## United States
Rows of `study-us-bls-9-14.md` exist for social workers, probation officers, counselors, social service managers, librarians, anthropologists, historians,
political scientists, sociologists and survey researchers.

## Pay rows ready in `study-12b-pay.md`
`fr-ase` (social-service grade), `nl-sw-5` to `nl-sw-12`, `es-ais*`, `pt-tss`, `pt-dgrsp` (probation), `in-delhi7`, `id-psm`, `sa-list`; `forepsy:uk-*` for HMPPS.

# Stint 2 leads (2026-12-23)

Specs of careers 13 to 22 are in `specs/` (`<slug>.py` makes ledger and pay, `<slug>.txt` the text; copy both to the scratch `work/` folder, change the scratch paths, run
`scripts/go.sh <slug>`). Best models: victim-support-worker, mental-health-support-worker, careers-adviser. Addresses of all pages read: `pages-index.md`.
`scripts/glance.py` prints the lowest and highest country of every pay table beside the glance line: run it before stopping.

## Career 23, refugee caseworker (refucas): nothing written yet
- **Readable**: `uk-bcp` International Care Network, Bournemouth, refugee resettlement support worker, 25,890.72 GBP, 37.5 hours, driving licence and own car (September 2025);
  `nl-vwn` VluchtelingenWerk: 69,400 people helped in the asylum procedure in 2025, 276 municipalities (about 80 %), 7,000 volunteers; `br-poa` Porto Alegre, transit house for Venezuelan families.
- **Only seen in search results, to open before use**: Cruz Roja offers on InfoJobs (Tarragona, about 26,300 EUR; Barcelona 26,000 to 27,000); COA casemanager 3,936.78 to 5,712.25 EUR a month;
  Portuguese agency AIMA, 4 graduates in November 2025, level 16; UNHCR Jakarta, grade GS-5, about 256.9 million IDR a year; usajobs 884195100 (US asylum service).
- French reception centres: agreement CHRS, `https://nexem.fr/sites/default/files/uploads/2021/02/Accords_CHRS_NEXEM_2022_WEB.pdf` (not opened).
- **Rows ready**: BLS social and human service assistants (34,200; 45,930), `scipay:pt-ts`, `humbpay:nl-sw-*`, `humbpay:es-ais`, French social-work grade `fr-ase`. Saudi Arabia has no asylum law: possibly
  "the job does not exist" (`sa,none`), to be decided with a source.
- **Refused or silent**: unhcr.org and unvacancies.org, untalent.org, aima.gov.pt PDFs, werkenbijcoa.nl, werkzoeken.nl, charityjob.co.uk, rippling, hellowork (see `../book12b.md`).

## Career 24, social care manager: pages already read
O*NET 11-9151 (`on-scm`), ASHE 2025 social services managers 1232: median 42,835.1; youth and community service managers points 45,997 to 48,863 (`uk-jnc25`), Dutch agreement scales (`nl-cao`, `nl-ggzcao`).

# Stint 3 leads (careers 34 to 41)

- **34 librarian**: `bls:librarians` (median 68,270; lowest tenth 43,660); ASHE 2471 median 38,635.1; `humbsch:id-ui` Perpustakaan 796 applicants, 24 admitted; `humbsch:br-unesp` Biblioteconomia 22 places;
  BOE offer 2026 (`archiv:es-oep` source): 18 general places in the libraries section, 103 assistants of archives, libraries and museums; `scipay:br-pcce` class E for federal universities; Delhi and national public scales level 6 and 7;
  chartistes' competition for library curators, 7 posts (ministry page refuses automated reading, 403).
- **35 museum curator**: French jury report 2025 (`archiv:fr-inp` source): museums 13 of 48 posts, admission mark 235 (state, external), 228.50 (local); BOE 2026: corps of museum curators 23 general places, 25 in all;
  `humbpay:pt-ipss-levels` (museum keeper, level IV); ASHE 2472 archivists and curators 34,346.3 (p25 31,026.2; p60 36,926.2). bls.gov page of curators: 403.
- **36 geographer**: `humbsch:id-ui` Geografi 514 applicants, 42 admitted; `humbsch:br-unesp` Geografia; IBGE and BPS ledgers of career 29.
- **37 political scientist**: `humbsch:id-ui` Politik 737, 24; `humbsch:id-ugm` 80 places; pay on the pattern of careers 27 and 31 (university scales).
- **38 linguist, 39 philosopher**: university scales as in 27 and 31; `humbsch:id-ui` Filsafat 262, 24; `humbsch:br-unesp` Filosofia Marilia 26.
- **40 museum educator, 41 heritage officer**: Cantanhede and Evora posts (`archae:pt-cant`, `archae:pt-evo`), Pamong Budaya (`archae:id-pam`), Iphan (`archae:br-pss`, `archae:br-mg`), Dixie forest (`archae:us-dixie`).
- When 34, 35, 37, 41 exist, give their slug to the related lines of archivist, archaeologist, historian, anthropologist, sociologist and social researcher (now "-") and rebuild.
