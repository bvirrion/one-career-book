#!/usr/bin/env python3
"""Derive small pay-by-occupation tables from the approved raw datasets (user approval 2026-12-11).

    ../one-economics-book/.venv/bin/python -I tools/derive_pay_data.py

Reads data/raw/<key>/ (tools/fetch_data.py) and writes tidy CSVs to data/derived/, which the writers cite in their
ledgers (see data/derived/PAY_DATA.md). Workbooks are read with openpyxl in read-only mode (no macro ever runs).
Nothing is estimated here: each value is the published figure, or for INSEE the weighted median band of the
published microdata sample.

Outputs
  uk_ashe2025r_t14.csv     SOC 2020 4-digit (and its parents): jobs (thousand), median, mean, p10-p90 of gross annual
                           pay, for all employee jobs and for full-time jobs; ONS ASHE 2025 revised, table 14.7a
  uk_ashe2025r_t20.csv     age group x SOC 2020 2-digit, full-time gross annual pay; table 20.7a
  es_ine_ees2022_occ.csv   CNO-11 group/subgroup: mean and p10-p90 of gross annual pay, both sexes; INE 36830
  es_ine_ees2022_age.csv   CNO-11 major group x age band, mean gross annual pay, Spain, both sexes; INE 36865
  nl_cbs_86355.csv         BRC 2014 occupation x year: employees (thousand), hourly gross pay p25/median/p75; CBS 86355NED
  fr_insee_bts2023.csv     PCS-ESE 4-position x age band (4 years): sample jobs, weighted jobs, weighted median band of
                           gross annual pay (lower and upper bound, EUR) for full-time jobs held all year (CPFD=C,
                           DUREE=360, FILT=1); cells with fewer than 30 sample jobs are left out; INSEE Base Tous
                           salariés 2023, fichier détail postes (1/12 sample, weight POND)
"""
import csv
import glob
import os
import sys
from collections import defaultdict

import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(ROOT, "data", "derived")
PCT = ["p10", "p20", "p25", "p30", "p40", "p60", "p70", "p75", "p80", "p90"]


def num(x):
    if x is None or isinstance(x, str):
        return ""
    return round(float(x), 1)


def ashe_rows(path, sheet):
    wb = openpyxl.load_workbook(path, read_only=True)
    ws = wb[sheet]
    out = []
    for r in ws.iter_rows(values_only=True):
        if not r or r[0] is None or r[0] == "Description":
            continue
        if not isinstance(r[2], (int, float)) and r[2] != "x":
            continue
        code = (r[1] or "").lstrip("'")
        out.append((r[0].strip(), code, r))
    return out


def uk():
    d = os.path.join(RAW, "ashe2025r")
    t14 = glob.glob(os.path.join(d, "ashetable142025revised_extracted", "*Table 14.7a*Annual pay - Gross 2025.xlsx"))[0]
    rows = []
    for basis, sheet in (("all", "All"), ("full-time", "Full-Time")):
        for desc, code, r in ashe_rows(t14, sheet):
            rows.append([code, desc, basis, num(r[2]), num(r[3]), num(r[5])] + [num(v) for v in r[7:17]])
    write("uk_ashe2025r_t14.csv", ["soc2020", "title", "basis", "jobs_k", "median", "mean"] + PCT, rows)
    t20 = glob.glob(os.path.join(d, "ashetable202025revised_extracted", "*Table 20.7a*Annual pay - Gross 2025.xlsx"))[0]
    rows = []
    for desc, code, r in ashe_rows(t20, "Full-Time"):
        age = desc.split(" ")[0] if desc[:2].isdigit() else ""
        title = desc[len(age):].strip() if age else desc
        if not age:
            continue
        rows.append([age, code, title, num(r[2]), num(r[3]), num(r[5])] + [num(v) for v in r[7:17]])
    write("uk_ashe2025r_t20.csv", ["age", "soc2020", "title", "jobs_k", "median", "mean"] + PCT, rows)


def es_num(s):
    s = s.strip()
    return "" if s in ("", "..", ".") else float(s.replace(".", "").replace(",", "."))


def es():
    d = os.path.join(RAW, "ine_ees2022")
    rows = []
    with open(os.path.join(d, "ine_36830.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["Sexo"] != "Ambos sexos":
                continue
            g = r["Grupos y subgrupos principales de la CNO-11"]
            code, _, title = g.partition(" ")
            if g == "Todas las ocupaciones":
                code, title = "total", g
            rows.append([code, title, r["Media y percentiles"], r["Periodo"], es_num(r["Total"])])
    write("es_ine_ees2022_occ.csv", ["cno11", "title", "statistic", "year", "eur_gross_annual"], rows)
    rows = []
    with open(os.path.join(d, "ine_36865.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["Comunidad autónoma"] != "Total Nacional" or r["Sexo"] != "Ambos sexos":
                continue
            rows.append([r["Gran grupo de la CNO-11"], r["Edad del trabajador"], r["Periodo"], es_num(r["Total"])])
    write("es_ine_ees2022_age.csv", ["cno11_major_group", "age", "year", "eur_gross_annual_mean"], rows)


def nl():
    d = os.path.join(RAW, "cbs_86355", "86355NED_extracted")
    beroep = {}
    with open(os.path.join(d, "BeroepCodes.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            beroep[r["Identifier"]] = r["Title"]
    meas = {}
    with open(os.path.join(d, "MeasureCodes.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            meas[r["Identifier"]] = r["Title"]
    name = {"Werknemer": "employees_k", "25e percentiel": "hourly_p25", "Mediaan": "hourly_median", "50e percentiel (mediaan)": "hourly_median",
            "75e percentiel": "hourly_p75"}
    cells = defaultdict(dict)
    with open(os.path.join(d, "Observations.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            m = name.get(meas.get(r["Measure"], ""), meas.get(r["Measure"], r["Measure"]))
            v = r["Value"].replace(",", ".")
            cells[(r["Beroep"], r["Perioden"][:4])][m] = v
    cols = ["employees_k", "hourly_p25", "hourly_median", "hourly_p75"]
    rows = [[k[0], beroep.get(k[0], ""), k[1]] + [v.get(c, "") for c in cols] for k, v in sorted(cells.items())]
    write("nl_cbs_86355.csv", ["brc_id", "title", "year"] + cols, rows)
    extra = sorted({m for v in cells.values() for m in v} - set(cols))
    if extra:
        print("nl: measures not written:", extra, file=sys.stderr)


def fr():
    d = os.path.join(RAW, "insee_bts2023", "FD_POSTAN_2023_csv_extracted")
    labels, bands = {}, {}
    with open(os.path.join(d, "Varmod_POSTAN_2023.csv"), encoding="utf-8-sig") as f:
        for r in csv.reader(f, delimiter=";"):
            if r[0] == "PCS":
                labels[r[2]] = r[3]
            if r[0] == "TRBRUTT":
                bands[r[2]] = r[3]
    order = sorted(bands)
    acc = defaultdict(lambda: defaultdict(float))
    n = defaultdict(int)
    with open(os.path.join(d, "FD_POSTAN_2023.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            if r["CPFD"] != "C" or r["DUREE"] != "360" or r["FILT"] != "1" or not r["TRBRUTT"]:
                continue
            for age in (r["AGE_TR"], "all"):
                k = (r["PCS"], age)
                acc[k][r["TRBRUTT"]] += float(r["POND"])
                n[k] += 1
    rows = []
    for (pcs, age), h in sorted(acc.items()):
        if n[(pcs, age)] < 30:
            continue
        tot = sum(h.values())
        c = 0.0
        for b in order:
            c += h.get(b, 0.0)
            if c >= tot / 2:
                break
        rows.append([pcs, labels.get(pcs, ""), age, n[(pcs, age)], round(tot), b, bands[b]])
    write("fr_insee_bts2023.csv", ["pcs_ese", "title", "age_band_upper", "sample_jobs", "weighted_jobs",
                                   "median_band", "median_band_label"], rows)


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("%-26s %6d rows" % (name, len(rows)))


if __name__ == "__main__":
    uk(); es(); nl(); fr()
