#!/usr/bin/env python3
"""Outlook charts for a career profile, from data/outlook/<slug>.csv (user, 2026-12-10: "for the projection, graphs
would be nicer"). One shared look for every career: the same country colours (omC<cc> in onecareer.sty), the same
fonts, grids and labels. Every number comes from the CSV, every CSV row cites ledger ids.

CSV columns:  chart,type,cc,series,x,value,ledger,note
  chart   an id, e.g. jobs, open, density; one output file per id: figdata/out/<slug>_outlook_<chart>.tex
  type    one of:
    path      employment over time, indexed to 100 at the base year of each country's projection.
              series = recorded | projected; x = year; value = jobs (any unit, the tool indexes).
              The first projected year of a country is its base (it must also have the value of that year);
              recorded points before it are drawn solid, projected ones dashed over a shaded band.
    openings  openings a year per 100 jobs, split into new jobs and replacement (people who retire or leave).
              series = jobs | growth | replacement; value = absolute counts (jobs = employment at the base year;
              growth and replacement = openings a year); x = the period, e.g. 2025-35 (printed).
              Countries that publish only the total: series = total instead of growth + replacement.
    compare   one indicator across countries, bars sorted from the largest.
              series = value (x = the year of the figure, printed small) | ref (cc = a short label, e.g.
              "EU average"; drawn as a dashed line).
    unit      one row per chart: note = the axis title (e.g. "nurses per 10,000 people"), value unused.
  cc      fr nl es pt br in id sa us uk (or, for a compare ref row, the label)
  ledger  ledger ids (space-separated), checked against sources/ledger/<slug>.md and sources/data_ledger.md
  note    unit rows: the axis title; path rows: an optional label replacing the country name (e.g. England)

Usage: python3 tools/outlook_chart.py <slug>|--all
In the profile:  \\outlookchart{<slug>}{<chart>}{Caption}{Source line}
"""
import csv
import glob
import math
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["fr", "nl", "es", "pt", "br", "in", "id", "sa", "us", "uk"]
NAME = {"fr": "France", "nl": "Netherlands", "es": "Spain", "pt": "Portugal", "br": "Brazil", "in": "India",
        "id": "Indonesia", "sa": "Saudi Arabia", "us": "United States", "uk": "United Kingdom"}
TYPES = {"path", "openings", "compare", "unit"}


def ledger_ids(slug):
    ids = set()
    for p in [os.path.join(ROOT, "sources", "ledger", slug + ".md"), os.path.join(ROOT, "sources", "data_ledger.md")]:
        if os.path.exists(p):
            for line in open(p, encoding="utf8"):
                m = re.match(r"\|\s*([^|\s]+)\s*\|", line)
                if m:
                    ids.add(m.group(1))
    return ids


def fail(msg):
    sys.exit("outlook_chart: " + msg)


def num(v):
    """Thousands separator via siunitx; keep one decimal for small values."""
    if abs(v) >= 100:
        return "\\num{%d}" % round(v)
    if abs(v) >= 10:
        return "\\num{%.1f}" % v if abs(v - round(v)) > 0.05 else "\\num{%d}" % round(v)
    return "\\num{%.1f}" % v


def nice_step(span, target=6):
    raw = span / target
    for s in (0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000):
        if s >= raw:
            return s
    return 10 ** math.ceil(math.log10(raw))


def load(slug):
    path = os.path.join(ROOT, "data", "outlook", slug + ".csv")
    if not os.path.exists(path):
        return None
    ids = ledger_ids(slug)
    charts = defaultdict(lambda: {"type": None, "rows": [], "unit": ""})
    for i, r in enumerate(csv.DictReader(open(path, encoding="utf8")), start=2):
        if None in r:
            fail("%s:%d: more fields than the header: quote any text that contains a comma" % (path, i))
        t = r["type"].strip()
        if t not in TYPES:
            fail("%s:%d: unknown type %r" % (path, i, t))
        c = charts[r["chart"].strip()]
        if t == "unit":
            c["unit"] = re.sub(r"(?<!\\)%", r"\\%", r["note"].strip())
            continue
        if c["type"] and c["type"] != t:
            fail("%s:%d: chart %s mixes types" % (path, i, r["chart"]))
        c["type"] = t
        for lid in r["ledger"].split():
            if lid not in ids:
                fail("%s:%d: unknown ledger id %s" % (path, i, lid))
        if not r["ledger"].strip():
            fail("%s:%d: row without a ledger id" % (path, i))
        c["rows"].append({k: (v or "").strip() for k, v in r.items()})
    return charts


# ---------------------------------------------------------------- path: indexed employment, recorded + projected
def chart_path(rows, unit):
    by = defaultdict(dict)       # cc -> year -> (value, projected?)
    label = dict(NAME)
    for r in rows:
        if r["note"]:
            label[r["cc"]] = re.sub(r"(?<!\\)%", r"\\%", r["note"])   # e.g. "England" when the series covers only part of the country
        if r["cc"] not in NAME:
            fail("path: unknown country %s" % r["cc"])
        by[r["cc"]][int(r["x"])] = (float(r["value"]), r["series"] == "projected")
    series = {}
    for cc, d in by.items():
        proj = sorted(y for y, (v, p) in d.items() if p)
        if not proj:
            fail("path: %s has no projected point" % cc)
        base = proj[0]
        bv = d[base][0]
        pts = sorted((y, 100.0 * v / bv, p) for y, (v, p) in d.items())
        series[cc] = (base, pts)
    ccs = [c for c in ORDER if c in series]
    x0 = min(p[0] for _, pts in series.values() for p in pts)
    x1 = max(p[0] for _, pts in series.values() for p in pts)
    ys = [p[1] for _, pts in series.values() for p in pts]
    lo, hi = min(ys + [100]), max(ys + [100])
    pad = max(2.0, (hi - lo) * 0.12)
    step = nice_step(hi - lo + 2 * pad, 5)
    y0 = step * math.floor((lo - pad) / step)
    y1 = step * math.ceil((hi + pad) / step)
    W, H = 9.2, 5.0
    sx = W / max(1, x1 - x0)
    sy = H / (y1 - y0)
    X = lambda x: (x - x0) * sx
    Y = lambda y: (y - y0) * sy
    t = ["\\begin{tikzpicture}[font=\\footnotesize, line cap=round, line join=round]"]
    base_min = min(b for b, _ in series.values())
    t.append("\\fill[omGlance!7] (%.3f,0) rectangle (%.3f,%.3f);" % (X(base_min), X(x1), H))
    t.append("\\node[anchor=north west, omGlance!80!black, font=\\scriptsize\\itshape] at (%.3f,%.3f) {projection period};"
             % (X(base_min) + 0.06, H - 0.05))
    v = y0
    while v <= y1 + 1e-9:
        t.append("\\draw[black!10] (0,%.3f) -- (%.3f,%.3f);" % (Y(v), W, Y(v)))
        t.append("\\node[left, black!65] at (0,%.3f) {%s};" % (Y(v), ("%g" % v)))
        v += step
    t.append("\\draw[black!45, thin] (0,%.3f) -- (%.3f,%.3f);" % (Y(100), W, Y(100)))
    ystep = nice_step(x1 - x0, 6)
    ystep = max(1, int(round(ystep)))
    yr = ystep * math.ceil(x0 / ystep)      # ticks on round years (2020, 2025, ...)
    while yr <= x1:
        t.append("\\draw[black!35] (%.3f,0) -- ++(0,-0.08);" % X(yr))
        t.append("\\node[below, black!65] at (%.3f,-0.06) {%d};" % (X(yr), yr))
        yr += ystep
    t.append("\\draw[black!50] (0,0) -- (%.3f,0);" % W)
    t.append("\\node[rotate=90, anchor=south, black!70] at (-0.9,%.3f) {%s};"
             % (H / 2, unit or "jobs, base year = 100"))
    ends = []
    for cc in ccs:
        base, pts = series[cc]
        col = "omC" + cc
        rec = [(y, v) for y, v, p in pts if y <= base]
        pro = [(y, v) for y, v, p in pts if y >= base]
        if len(rec) > 1:
            t.append("\\draw[%s, line width=1.6pt] %s;" % (col, " -- ".join("(%.3f,%.3f)" % (X(y), Y(v)) for y, v in rec)))
        if len(pro) > 1:
            t.append("\\draw[%s, line width=1.6pt, dash pattern=on 4pt off 2.5pt] %s;"
                     % (col, " -- ".join("(%.3f,%.3f)" % (X(y), Y(v)) for y, v in pro)))
        t.append("\\fill[%s] (%.3f,%.3f) circle[radius=2.2pt];" % (col, X(base), Y(100)))
        ey, ev = pro[-1]
        t.append("\\fill[white] (%.3f,%.3f) circle[radius=2.6pt]; \\fill[%s] (%.3f,%.3f) circle[radius=1.8pt];"
                 % (X(ey), Y(ev), col, X(ey), Y(ev)))
        ends.append([Y(ev), cc, ev, base, ey, X(ey), Y(ev)])
    # end labels (two lines each), spread so that they never overlap, joined to their point by a thin leader
    ends.sort()
    gap = 0.66
    for i in range(1, len(ends)):
        if ends[i][0] - ends[i - 1][0] < gap:
            ends[i][0] = ends[i - 1][0] + gap
    over = ends[-1][0] - (H - 0.2) if ends else 0
    if over > 0:
        for e in ends:
            e[0] -= over
    for ly, cc, ev, base, ey, px, py in ends:
        t.append("\\draw[omC%s!60, thin] (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f);"
                 % (cc, px + 0.08, py, W + 0.05, ly, W + 0.12, ly))
        ch = ev - 100
        t.append("\\node[right, %s, font=\\footnotesize\\bfseries] at (%.3f,%.3f) {%s %s%s\\,\\%%};"
                 % ("omC" + cc, W + 0.12, ly, label[cc], "+" if ch >= 0 else "$-$", ("%.0f" % abs(ch)) if abs(ch) >= 9.5 else ("%.1f" % abs(ch)).rstrip("0").rstrip(".")))
        t.append("\\node[right, black!55, font=\\scriptsize] at (%.3f,%.3f) {%d--%s};"
                 % (W + 0.12, ly - 0.29, base, str(ey)[2:]))
    lx = 0.1
    t.append("\\draw[black!70, line width=1.6pt] (%.2f,%.2f) -- ++(0.55,0);" % (lx, H + 0.45))
    t.append("\\node[right] at (%.2f,%.2f) {recorded};" % (lx + 0.6, H + 0.45))
    t.append("\\draw[black!70, line width=1.6pt, dash pattern=on 4pt off 2.5pt] (%.2f,%.2f) -- ++(0.55,0);"
             % (lx + 2.3, H + 0.45))
    t.append("\\node[right] at (%.2f,%.2f) {official projection};" % (lx + 2.9, H + 0.45))
    t.append("\\end{tikzpicture}")
    return t


# ---------------------------------------------------------------- openings: per 100 jobs a year
def chart_openings(rows, unit):
    by = defaultdict(dict)
    period = {}
    for r in rows:
        by[r["cc"]][r["series"]] = float(r["value"])
        if r["x"]:
            period[r["cc"]] = r["x"]
    data = []
    for cc in ORDER:
        if cc not in by:
            continue
        d = by[cc]
        if "jobs" not in d:
            fail("openings: %s has no jobs row" % cc)
        g = d.get("growth")
        rp = d.get("replacement")
        tot = d.get("total", (g or 0) + (rp or 0))
        per = lambda v: 100.0 * v / d["jobs"] if v is not None else None
        data.append((cc, per(g), per(rp), per(tot), tot, period.get(cc, "")))
    data.sort(key=lambda z: -z[3])
    vmax = max(z[3] for z in data)
    step = nice_step(vmax * 1.1, 5)
    xmax = step * math.ceil(vmax * 1.45 / step)
    W = 9.0
    sx = W / xmax
    bh, row = 0.44, 0.78
    n = len(data)
    t = ["\\begin{tikzpicture}[font=\\footnotesize]"]
    bottom = -(n - 1) * row - 0.45
    v = 0
    while v <= xmax + 1e-9:
        t.append("\\draw[black!10] (%.3f,0.45) -- (%.3f,%.3f);" % (v * sx, v * sx, bottom))
        t.append("\\node[below, black!65] at (%.3f,%.3f) {%g};" % (v * sx, bottom, v))
        v += step
    t.append("\\node[below, black!70] at (%.3f,%.3f) {%s};" % (W / 2, bottom - 0.42, unit or "openings a year per 100 jobs"))
    for j, (cc, g, rp, tot, abs_tot, per) in enumerate(data):
        y = -j * row
        t.append("\\node[left, font=\\footnotesize\\bfseries, omC%s] at (-0.08,%.3f) {%s};" % (cc, y + 0.1, NAME[cc]))
        if per:
            t.append("\\node[left, black!55, font=\\scriptsize] at (-0.08,%.3f) {%s};" % (y - 0.24, per.replace("-", "--")))
        if g is not None and rp is not None:
            t.append("\\fill[omGlance] (0,%.3f) rectangle (%.3f,%.3f);" % (y - bh / 2, g * sx, y + bh / 2))
            t.append("\\fill[omCard!35] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (g * sx, y - bh / 2, (g + rp) * sx, y + bh / 2))
        else:
            t.append("\\fill[black!30] (0,%.3f) rectangle (%.3f,%.3f);" % (y - bh / 2, tot * sx, y + bh / 2))
        t.append("\\node[right, fill=white, inner sep=1.5pt] at (%.3f,%.3f) {\\textbf{%s}\\enspace{\\scriptsize\\color{black!55}%s openings a year}};"
                 % (tot * sx + 0.05, y, "%.1f" % tot, num(abs_tot)))
    ly = 0.85
    t.append("\\fill[omGlance] (0,%.2f) rectangle ++(0.38,0.22); \\node[right] at (0.42,%.2f) {new jobs};" % (ly - 0.11, ly))
    t.append("\\fill[omCard!35] (2.3,%.2f) rectangle ++(0.38,0.22); \\node[right] at (2.72,%.2f) {replacing people who retire or leave};" % (ly - 0.11, ly))
    if any(z[1] is None for z in data):
        t.append("\\fill[black!30] (8.0,%.2f) rectangle ++(0.38,0.22); \\node[right] at (8.42,%.2f) {total only};" % (ly - 0.11, ly))
    t.append("\\end{tikzpicture}")
    return t


# ---------------------------------------------------------------- compare: one indicator, ten countries
def chart_compare(rows, unit):
    vals, refs = [], []
    for r in rows:
        if r["series"] == "ref":
            refs.append((r["cc"], float(r["value"])))
        elif r["series"] == "value":
            if r["cc"] not in NAME:
                fail("compare: unknown country %s" % r["cc"])
            vals.append((r["cc"], float(r["value"]), r["x"]))
        else:
            fail("compare: series must be value or ref")
    vals.sort(key=lambda z: -z[1])
    vmax = max([v for _, v, _ in vals] + [v for _, v in refs])
    step = nice_step(vmax * 1.05, 5)
    xmax = step * math.ceil(vmax * 1.12 / step)
    W = 9.4
    sx = W / xmax
    bh, row = 0.4, 0.58
    n = len(vals)
    bottom = -(n - 1) * row - 0.42
    t = ["\\begin{tikzpicture}[font=\\footnotesize]"]
    v = 0
    while v <= xmax + 1e-9:
        t.append("\\draw[black!10] (%.3f,0.35) -- (%.3f,%.3f);" % (v * sx, v * sx, bottom))
        t.append("\\node[below, black!65] at (%.3f,%.3f) {%s};" % (v * sx, bottom, num(v) if v >= 1000 else "%g" % v))
        v += step
    t.append("\\node[below, black!70] at (%.3f,%.3f) {%s};" % (W / 2, bottom - 0.42, unit))
    for k, (lab, val) in enumerate(refs):
        t.append("\\draw[black!65, dash pattern=on 3pt off 2pt, thick] (%.3f,0.35) -- (%.3f,%.3f);"
                 % (val * sx, val * sx, bottom))
        t.append("\\node[above, black!75, font=\\scriptsize\\itshape] at (%.3f,%.3f) {%s %s};"
                 % (val * sx, 0.35 + 0.3 * k, lab, num(val)))
    for j, (cc, val, yr) in enumerate(vals):
        y = -j * row
        t.append("\\node[left, font=\\footnotesize\\bfseries, omC%s] at (-0.08,%.3f) {%s};" % (cc, y, NAME[cc]))
        t.append("\\fill[omC%s] (0,%.3f) rectangle (%.3f,%.3f);" % (cc, y - bh / 2, val * sx, y + bh / 2))
        t.append("\\node[right, fill=white, inner sep=1.5pt] at (%.3f,%.3f) "
                 "{\\textbf{%s}\\enspace{\\scriptsize\\color{black!55}%s}};" % (val * sx + 0.05, y, num(val), yr))
    missing = [NAME[c] for c in ORDER if c not in {z[0] for z in vals}]
    t.append("\\end{tikzpicture}")
    if missing:
        t.append("\\par\\smallskip{\\footnotesize No figure: %s.}" % ", ".join(missing))
    return t


def build(slug):
    charts = load(slug)
    if charts is None:
        return 0
    outdir = os.path.join(ROOT, "figdata", "out")
    os.makedirs(outdir, exist_ok=True)
    for cid, c in charts.items():
        if not c["rows"]:
            fail("%s: chart %s has no data" % (slug, cid))
        fn = {"path": chart_path, "openings": chart_openings, "compare": chart_compare}[c["type"]]
        t = ["% generated by tools/outlook_chart.py from data/outlook/" + slug + ".csv --- do not edit"]
        t += fn(c["rows"], c["unit"])
        open(os.path.join(outdir, "%s_outlook_%s.tex" % (slug, cid)), "w", encoding="utf8").write("\n".join(t) + "\n")
    print("outlook_chart: %s: %d chart(s): %s" % (slug, len(charts), ", ".join(sorted(charts))))
    return len(charts)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    slugs = ([os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(ROOT, "data", "outlook", "*.csv")))]
             if argv[1] == "--all" else argv[1:])
    for s in slugs:
        build(s)


if __name__ == "__main__":
    main(sys.argv)
