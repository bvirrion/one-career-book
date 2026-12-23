# Pay by occupation: the approved official datasets (2026-12-11)

The user approved five datasets on 2026-12-11. Four were downloaded by `tools/fetch_data.py` (official hosts, no macro
or binary part, Defender scan clean) and derived by `tools/derive_pay_data.py` into the tables below. **RAIS (Brazil)
was refused by the fetcher**: its workbook carries a binary part, and the user's rule bars any such file, so Brazil has
no official table here.

| file | country | what | source key (shared ledger) |
|---|---|---|---|
| `uk_ashe2025r_t14.csv` | UK | gross annual pay by SOC 2020 4-digit occupation (and parents): jobs (thousand), median, mean, p10-p90; `basis` = all or full-time | `ONS-ASHE-T14` |
| `uk_ashe2025r_t20.csv` | UK | full-time gross annual pay by age group (18-21, 22-29, 30-39, 40-49, 50-59, 60+) x SOC 2020 2-digit | `ONS-ASHE-T20` |
| `es_ine_ees2022_occ.csv` | Spain | gross annual pay (mean, p10, p25, median, p75, p90) by CNO-11 group (letter) and 2-digit subgroup, 2022 | `INE-EES-OCC` |
| `es_ine_ees2022_age.csv` | Spain | mean gross annual pay by CNO-11 major group x age band, 2022 | `INE-EES-AGE` |
| `nl_cbs_86355.csv` | Netherlands | gross hourly pay p25 / median / p75 by BRC 2014 occupation (4-digit groups), 2013-2025 | `CBS-86355` |
| `fr_insee_bts2023.csv` | France | weighted median band of gross annual pay, full-time jobs held all year, by PCS-ESE 4-position profession x 4-year age band (`age_band_upper` 23 = ages 19-22, 27 = 23-26, 31 = 27-30, 35 = 31-34, ...; `all` = all ages); cells under 30 sample jobs left out | `INSEE-BTS2023` |

## How to use them

- **Read the value from the CSV, never retype a computed number.** Put a ledger row in your own ledger with the
  shared source key, e.g. `| <prefix>:uk-ashe-median | gross annual pay, SOC <code> <title>, full-time jobs, median, 2025 | <value> | GBP
  a year | ONS-ASHE-T14 | 2026-12-11 |` (the key is in `sources/data_ledger.md`, so you need not repeat it).
- **Kind.** A cell that is the table's own figure for the career's occupation is **O**. A cell placed at an
  experience point through an age band (below) is an **E** whose method names the table, the occupation code and the
  age band (e.g. `INSEE-BTS2023 PCS 431F, ages 23-26, route entry at 22`): it is still the closest input, far better
  than a ratio chain, but the mapping from age to experience is ours.
- **Experience points.** None of these tables is by years of experience. Use them as follows, and say so in the pay
  CSV note:
  - UK: Table 14 gives the occupation's distribution. The median may stand for a mid-career point only with a note;
    Table 20 gives the age profile of the 2-digit group. Map an age band to an experience point only with the
    route's usual entry age written in the note (e.g. graduates enter at about 22: 22-29 covers entry to about 5
    years).
  - France: the age bands of the INSEE table map to experience the same way (entry age of the route written in the
    note). A cell is a band (e.g. 35 000 to 39 999 EUR): write both ends as low,high.
  - Spain: the 2-digit subgroup gives the level (mean and percentiles); the age table is by major group only, so use
    it for the growth with age (ruling 6, closest inputs).
  - Netherlands: hourly pay; convert to yearly with the hours of the collective agreement or the source's standard
    (write the hours and the 8 % holiday allowance treatment in the ledger row: CBS excludes special payments).
- An official figure from these tables comes before a salary guide or a self-reported figure for the same cell
  (CONTRIBUTING, Data), and replaces an estimate (E) wherever it covers the cell.
