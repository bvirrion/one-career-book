#!/usr/bin/env python3
"""Pay-by-experience table and PPP chart of one career, from its sourced CSV.

    python3 tools/pay_table.py nurse          # figdata/out/nurse_pay.tex, nurse_pay_chart.tex, nurse_ppp.csv
    python3 tools/pay_table.py --all

Input: data/pay/<slug>.csv, ONE ROW PER COUNTRY AND EXPERIENCE POINT, columns:

  cc        fr nl es pt br in id sa us uk
  point     0 | 2-3 | 5 | 10      (years of experience: entry, 2-3 years, 5 years, 10 years)
            none                  the job is illegal or does not exist in this country (user, 2026-12-22): ONE row for
                                  the country, low/high/kind empty, `ledger` naming the row that shows it. The table
                                  prints "the job does not exist here" and the chart leaves the country out.
  low,high  the published figure; for a single figure write it in both; for a published
            range (a salary guide's "45-55k") write both ends. Never compute a figure
            the source does not print (no interpolation between two steps, no midpoint
            you made up). A scale step reached after N years IS a published figure when
            the scale says which step N years give.
  period    year | month | hour        (what the source publishes)
  per_year  payments or hours a year for month/hour (12, 13, 14, 2080 ...); empty for year
  year      the year the figure is for
  kind      O official statistics (a survey median or quantile for that experience or age)
            S public pay scale (statutory step)
            A collective agreement (minimum or scale for that grade or seniority)
            G salary guide of a recruiter or professional body
            R self-reported data (a salary-transparency site or survey of individuals)
            E estimate (user, 2026-12-10: no cell may stay empty; when nothing is published,
              estimate from a proxy occupation, another point of the same country, or a
              comparison with similar countries). An E row needs `method`, and its ledger
              ids name one `<prefix>:<cc>-est-<point>` row whose quantity column gives the
              formula and the input ids, so the arithmetic can be rechecked.
  basis     base | total     (total = with bonus or variable pay, as the source says)
  ledger    ledger ids, space-separated (must exist)
  note      optional short LaTeX note about this country (printed once, under the table)
  method    for kind E only: a short LaTeX phrase saying how the estimate was made
            ("the UK's entry-to-10-year growth applied to the entry agreement rate");
            printed in the country's note

Every amount is gross, local currency. The script annualises (x per_year), prints thousands
of local currency (three significant figures) with the kind letter, a range as low--high,
and converts to international dollars at PPP (World Bank PA.NUS.PRVT.PP, ledger ids
ppp:<cc>-<year>) for the chart, using the midpoint of a published range. A missing point
prints "--"; a country with no point at all prints \\nodata.

Each country also gets a grey line in US dollars at the 2025 average market exchange rate
(World Bank PA.NUS.FCRF, ledger ids fx:<cc>-2025), for direct comparison; the chart stays at PPP.
figdata/out/<slug>_usd.csv holds the dollar values, for the text (quote them, never recompute).

Output (\\input inside a dated box): figdata/out/<slug>_pay.tex (the table),
figdata/out/<slug>_pay_chart.tex (a TikZ chart: one row per country, the four points at PPP),
figdata/out/<slug>_ppp.csv (the PPP values). Standard library only.
"""
import csv
import math
import os
import sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_ledger import ledger_files, read_ledger  # noqa: E402

ORDER = ["fr", "nl", "es", "pt", "br", "in", "id", "sa", "us", "uk"]
POINTS = ["0", "2-3", "5", "10"]
PLABEL = {"0": "Entry", "2-3": "2--3 years", "5": "5 years", "10": "10 years"}
NOJOB = "the job does not exist here"
KINDS = {"O": "official statistics", "S": "public pay scale", "A": "collective agreement",
         "G": "salary guide (recruiter or professional body)", "R": "self-reported data",
         "E": "estimate, made where nothing is published"}
NAME = {"fr": "France", "nl": "Netherlands", "es": "Spain", "pt": "Portugal", "br": "Brazil",
        "in": "India", "id": "Indonesia", "sa": "Saudi Arabia", "us": "United States",
        "uk": "United Kingdom"}
CUR = {"fr": "EUR", "nl": "EUR", "es": "EUR", "pt": "EUR", "br": "BRL", "in": "INR",
       "id": "IDR", "sa": "SAR", "us": "USD", "uk": "GBP"}
ISO3 = {"FRA": "fr", "NLD": "nl", "ESP": "es", "PRT": "pt", "BRA": "br", "IND": "in",
        "IDN": "id", "SAU": "sa", "USA": "us", "GBR": "uk"}
PPP_LAST = 2025
FX_YEAR = 2025   # every US-dollar figure uses the 2025 average market rate (shared ledger fx:<cc>-2025)
SHADE = {"0": "omGlance!35", "2-3": "omGlance!60", "5": "omGlance!85", "10": "omCard"}


def ppp_table():
    out = {}
    with open(os.path.join(ROOT, "data", "derived", "ppp_private_consumption.csv")) as f:
        for r in csv.DictReader(f):
            out[(ISO3[r["iso3"]], int(r["year"]))] = float(r["lcu_per_intl_dollar"])
    return out


def fx_table():
    out = {}
    with open(os.path.join(ROOT, "data", "derived", "fx_official.csv")) as f:
        for r in csv.DictReader(f):
            out[(ISO3[r["iso3"]], int(r["year"]))] = float(r["lcu_per_usd"])
    return out


def ledger_ids():
    ids = set()
    for p in ledger_files():
        ids |= {rid for rid, _, _ in read_ledger(p)[1]}
    return ids


def sig3(x):
    if x == 0:
        return 0.0
    return round(x, 2 - int(math.floor(math.log10(abs(x)))))


def k(x, scale=1000.0):
    v = sig3(x / scale)
    return ("%.0f" % v) if v >= 100 else ("%.1f" % v if v >= 10 else "%.2f" % v)


# Every amount carries its unit (user, 2026-12-10): k = thousand; Indonesian rupiah in millions (M), whose thousands
# would run to five digits.
def unit(cur):
    return (1e6, "M") if cur == "IDR" else (1e3, "k")


def annual(v, r, src):
    v = float(v)
    if r["period"] == "year":
        return v
    if r["period"] not in ("month", "hour") or not r["per_year"]:
        raise ValueError("%s: %s %s: period month/hour needs per_year" % (src, r["cc"], r["point"]))
    return v * float(r["per_year"])


def load(slug, ids):
    src = os.path.join(ROOT, "data", "pay", slug + ".csv")
    rows, notes, nojob = {}, defaultdict(list), set()
    with open(src, encoding="utf8") as f:
        for r in csv.DictReader(f):
            r = {a: (b or "").strip() for a, b in r.items() if a}
            if not r.get("cc"):
                continue
            if r["point"] == "none" and r["cc"] in ORDER:
                if r["low"] or r["high"] or not r["ledger"] or r["cc"] in nojob:
                    raise ValueError("%s: %s none: one row, no figure, with a ledger id" % (src, r["cc"]))
                for i in r["ledger"].split():
                    if i not in ids:
                        raise ValueError("%s: %s none: ledger id %s has no row" % (src, r["cc"], i))
                nojob.add(r["cc"])
                continue
            if r["cc"] not in ORDER or r["point"] not in POINTS:
                raise ValueError("%s: bad cc/point %r/%r" % (src, r["cc"], r["point"]))
            if (r["cc"], r["point"]) in rows:
                raise ValueError("%s: two rows for %s %s" % (src, r["cc"], r["point"]))
            if r.get("note") and r["note"] not in notes[r["cc"]]:
                notes[r["cc"]].append(r["note"])
            if not r["low"] and not r["high"]:
                continue
            if r["kind"] not in KINDS or r["basis"] not in ("base", "total"):
                raise ValueError("%s: %s %s: kind must be one of %s, basis base|total"
                                 % (src, r["cc"], r["point"], "".join(KINDS)))
            if not r["ledger"]:
                raise ValueError("%s: %s %s: no ledger id" % (src, r["cc"], r["point"]))
            for i in r["ledger"].split():
                if i not in ids:
                    raise ValueError("%s: %s %s: ledger id %s has no row" % (src, r["cc"], r["point"], i))
            if r["kind"] == "E" and not r.get("method"):
                raise ValueError("%s: %s %s: an estimate needs a method" % (src, r["cc"], r["point"]))
            lo = annual(r["low"] or r["high"], r, src)
            hi = annual(r["high"] or r["low"], r, src)
            rows[(r["cc"], r["point"])] = dict(r, lo=lo, hi=hi, yr=int(r["year"]))
    both = sorted(c for c in nojob if any((c, p) in rows for p in POINTS))
    if both:
        raise ValueError("%s: figures and a 'none' row for %s" % (src, ", ".join(both)))
    missing = ["%s %s" % (c, p) for c in ORDER for p in POINTS if (c, p) not in rows and c not in nojob]
    if missing:
        raise ValueError("%s: %d empty cell(s), none allowed (user, 2026-12-10): %s"
                         % (src, len(missing), ", ".join(missing)))
    return rows, notes, nojob


def rng(lo, hi, cur):
    sc, u = unit(cur)

    def one(x):
        # a thousand thousands is printed as millions (INR 1050k -> 1.05M; books run, 2026-12-11)
        if u == "k" and x >= 1e6:
            return "\\num{%s}M" % k(x, 1e6)
        return "\\num{%s}%s" % (k(x, sc), u)
    return one(lo) if abs(hi - lo) < 0.5 else "%s--%s" % (one(lo), one(hi))


def build(slug, ppp, ids, fx):
    rows, notes, nojob = load(slug, ids)
    used_kinds, lines, foot, chart, total_basis, usd = set(), [], [], [], False, []
    for cc in ORDER:
        cells, ucells = [], []
        rate = fx[(cc, FX_YEAR)]
        for p in POINTS:
            r = rows.get((cc, p))
            if not r:
                cells.append("--")
                continue
            used_kinds.add(r["kind"])
            mark = r["kind"] + ("$^{+}$" if r["basis"] == "total" else "")
            total_basis |= r["basis"] == "total"
            tag = "\\,\\textcolor{omGlance}{\\scriptsize(\\textsf{%s})}" % mark
            cells.append("%s\\,{\\scriptsize %s}%s" % (rng(r["lo"], r["hi"], CUR[cc]), CUR[cc], tag))
            ucells.append("\\textcolor{black!60}{%s\\,{\\scriptsize USD}}\\phantom{%s}"
                          % (rng(r["lo"] / rate, r["hi"] / rate, "USD"), tag))
            usd.append((cc, p, round(r["lo"] / rate), round(r["hi"] / rate), r["kind"]))
            fac = ppp[(cc, min(r["yr"], PPP_LAST))]
            chart.append((cc, p, round((r["lo"] + r["hi"]) / 2 / fac), r["kind"] == "E"))
        if cc in nojob:
            lines.append("%s & \\multicolumn{4}{r}{\\textit{%s}} \\\\[2pt]" % (NAME[cc], NOJOB))
        elif all(c == "--" for c in cells):
            lines.append("%s & \\multicolumn{4}{r}{\\nodata{}} \\\\" % NAME[cc])
        else:
            lines.append("%s & %s \\\\" % (NAME[cc], " & ".join(cells)))
            if cc != "us":
                lines.append("\\textcolor{black!60}{\\quad in USD} & %s \\\\[2pt]" % " & ".join(ucells))
        est = [(p, rows[(cc, p)]["method"]) for p in POINTS
               if (cc, p) in rows and rows[(cc, p)]["kind"] == "E"]
        parts = list(notes.get(cc, []))
        if est:
            by_m = defaultdict(list)
            for p, m in est:
                by_m[m].append(PLABEL[p].lower() if p != "0" else "entry")
            parts.append("Estimated \\textcolor{omGlance}{(\\textsf{E})}: " + "; ".join(
                "%s: %s" % (", ".join(ps), m) for m, ps in by_m.items()) + ".")
        if parts:
            foot.append("\\textbf{%s.} %s" % (NAME[cc], " ".join(parts)))
    legend = "; ".join("\\textcolor{omGlance}{(\\textsf{%s})} %s" % (x, KINDS[x]) for x in KINDS if x in used_kinds)
    if total_basis:
        legend += "; $^{+}$ with bonus or variable pay"
    out = ["% generated by tools/pay_table.py from data/pay/" + slug + ".csv --- do not edit",
           "{\\footnotesize\\setlength{\\tabcolsep}{1.5pt}",
           "\\begin{tabular*}{\\linewidth}{@{\\extracolsep{\\fill}}l*{4}{r}@{}}", "\\toprule",
           "Country & " + " & ".join(PLABEL[p] for p in POINTS) + " \\\\",
           "\\midrule"] + lines + [
           "\\bottomrule", "\\end{tabular*}\\par\\smallskip",
           "\\noindent Gross pay a year (k = thousand, M = million): local currency, then (grey) US dollars at the "
           "2025 average market exchange rate; a range is the source's own. "
           "Source of each figure, in blue: " + legend + ".\\par"]
    # Per-country notes and estimate methods are NOT printed (user, 2026-12-10): the table carries only the
    # legend; the methods live in data/pay/<slug>.csv and the ledger.
    out.append("}")
    outdir = os.path.join(ROOT, "figdata", "out")
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, slug + "_pay.tex"), "w", encoding="utf8").write("\n".join(out) + "\n")
    with open(os.path.join(outdir, slug + "_ppp.csv"), "w", encoding="utf8") as f:
        f.write("cc,point,ppp\n")
        for cc, p, v, e in chart:
            f.write("%s,%s,%d\n" % (cc, p, v))
    with open(os.path.join(outdir, slug + "_usd.csv"), "w", encoding="utf8") as f:
        f.write("cc,point,usd_low,usd_high,kind\n")
        for row in usd:
            f.write("%s,%s,%d,%d,%s\n" % row)
    write_chart(slug, chart, nojob)
    return len({c[0] for c in chart})


def write_chart(slug, chart, nojob=()):
    """One row per country with a figure; four dots at PPP, joined by a line."""
    by = defaultdict(dict)
    est = set()
    for cc, p, v, e in chart:
        by[cc][p] = v / 1000.0
        if e:
            est.add((cc, p))
    ccs = [c for c in ORDER if c in by]
    missing = [NAME[c] for c in ORDER if c not in by and c not in nojob]
    absent = [NAME[c] for c in ORDER if c in nojob]
    path = os.path.join(ROOT, "figdata", "out", slug + "_pay_chart.tex")
    t = ["% generated by tools/pay_table.py --- do not edit"]
    if not ccs:
        t.append("\\par\\noindent\\nodata{} in any country.\\par")
        open(path, "w", encoding="utf8").write("\n".join(t) + "\n")
        return
    vmax = max(v for d in by.values() for v in d.values())
    step = next(s for s in (5, 10, 20, 25, 50, 100, 200, 250, 500, 1000) if vmax / s <= 8)
    xmax = step * math.ceil(vmax * 1.05 / step)
    W = 10.0
    sx = W / xmax
    n = len(ccs)
    bottom = -(n - 0.4) * 0.55
    t.append("\\begin{tikzpicture}[font=\\footnotesize]")
    for i in range(0, int(xmax) + 1, step):
        t.append("\\draw[black!12] (%.3f,0.3) -- (%.3f,%.3f);" % (i * sx, i * sx, bottom))
        t.append("\\node[below, black!70] at (%.3f,%.3f) {%d};" % (i * sx, bottom, i))
    t.append("\\node[below] at (%.3f,%.3f) {thousands of international dollars a year (PPP)};"
             % (W / 2, bottom - 0.4))
    for j, cc in enumerate(ccs):
        y = -j * 0.55
        d = by[cc]
        vs = [d[p] for p in POINTS if p in d]
        t.append("\\node[left] at (-0.1,%.3f) {%s};" % (y, NAME[cc]))
        if len(vs) > 1:
            t.append("\\draw[omCard!45, line width=1.2pt] (%.3f,%.3f) -- (%.3f,%.3f);"
                     % (min(vs) * sx, y, max(vs) * sx, y))
        for p in POINTS:
            if p in d:
                if (cc, p) in est:
                    t.append("\\draw[%s, fill=white, line width=1pt] (%.3f,%.3f) circle[radius=2.3pt];"
                             % (SHADE[p], d[p] * sx, y))
                else:
                    t.append("\\fill[%s] (%.3f,%.3f) circle[radius=2.6pt];" % (SHADE[p], d[p] * sx, y))
    xs = 0.0
    for p in POINTS:
        t.append("\\fill[%s] (%.2f,0.7) circle[radius=2.6pt];" % (SHADE[p], xs))
        t.append("\\node[right] at (%.2f,0.7) {%s};" % (xs + 0.08, PLABEL[p]))
        xs += 2.2
    if est:
        t.append("\\draw[black!60, fill=white, line width=1pt] (%.2f,0.7) circle[radius=2.3pt];" % xs)
        t.append("\\node[right] at (%.2f,0.7) {estimate};" % (xs + 0.08))
    t.append("\\end{tikzpicture}")
    if missing:
        t.append("\\par\\smallskip{\\footnotesize No figure: %s.}" % ", ".join(missing))
    if absent:
        absent = [("the " + c) if c in ("Netherlands", "United States", "United Kingdom") else c for c in absent]
        t.append("\\par\\smallskip{\\footnotesize The job does not exist in %s.}"
                 % (" and ".join([", ".join(absent[:-1]), absent[-1]]) if len(absent) > 1 else absent[0]))
    open(path, "w", encoding="utf8").write("\n".join(t) + "\n")


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    slugs = ([os.path.splitext(f)[0] for f in sorted(os.listdir(os.path.join(ROOT, "data", "pay")))
              if f.endswith(".csv")] if argv[1] == "--all" else argv[1:])
    ppp, ids, fx = ppp_table(), ledger_ids(), fx_table()
    for s in slugs:
        n = build(s, ppp, ids, fx)
        print("pay_table: %s: %d of 10 countries with at least one figure" % (s, n))


if __name__ == "__main__":
    main(sys.argv)
