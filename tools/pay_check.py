#!/usr/bin/env python3
"""Pay consistency over a book (candidates, to be judged by a person).

    python3 tools/pay_check.py <book> [slug ...]

glance  the glance box names another lowest or highest country or figure than the pay data (entry, 10 years)
uk-min  a British cell below a full-time year at the legal minimum (24,780, indpay:uk-floor: 12.71 an hour, 37.5 hours a week)
falls   pay that falls with experience
jump    more than 18 % up at the point where the kind of source changes (S, A, E...)
fr      basis of the French row: survey bands (INSEE) or minimum rates of an agreement; listed per part of the book
"""
import csv, os, re, sys
sys.path.insert(0, "tools")
book, only = sys.argv[1], set(sys.argv[2:])
NAME = dict(fr="France", nl="Netherlands", es="Spain", pt="Portugal", br="Brazil", id="Indonesia", sa="Saudi Arabia",
            us="United States", uk="Britain|United Kingdom|UK", **{"in": "India"})
FLOOR = 24780
n = {}
def out(k, s, t): n[k] = n.get(k, 0) + 1; print(f"{k:7} {s}: {t}")
order, part = [], ""
def lines(path):
    """book.tex, with the group files it inputs (Books 9 to 14) read in place"""
    for l in open(path, encoding="utf-8"):
        if l.lstrip().startswith("%"): continue
        g = re.search(r"\\input\{(parts/book\d+/groups/[^}]+)\}", l)
        if g: yield from lines(g[1] + ".tex")
        else: yield l
for l in lines(f"parts/book{book}/book.tex"):
    m = re.search(r"\\part\{([^}]*)\}", l); part = m[1] if m else part
    m = re.search(r"careers/([a-z0-9-]+)", l)
    if m: order.append((m[1], part))
if not order: sys.exit(f"pay_check: no career found for book {book}")
basis = {}
for slug, part in order:
    if only and slug not in only: continue
    rows = [r for r in csv.DictReader(open(f"data/pay/{slug}.csv", encoding="utf-8")) if r["point"] != "none"]
    f = f"figdata/out/{slug}_usd.csv"
    usd = {}
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            k = [x for x in r if x and x.lower() in ("cc", "country")][0]
            lo = [x for x in r if "low" in x.lower()][0]; hi = [x for x in r if "high" in x.lower()][0]
            usd[(r[k], r["point"])] = (float(r[lo]), float(r[hi]))
    tex = open(f"parts/book{book}/careers/{slug}.tex", encoding="utf-8").read()
    m = re.search(r"\\glance\{Pay\}\{(.*?)\}\s*(%[^\n]*)?\n\s*(?=\\glance|\\end|\n)", re.sub(r"(?<!\\)%[^\n]*", "", tex), re.S)
    if m and usd:
        g = re.sub(r"\\(usd|num)\{([\d.,]+)\}", lambda x: x[2].replace(",", ""), " ".join(m[1].split())).replace("\\,", "")
        nums = [float(x) for x in re.findall(r"(?<![\d.])(\d{4,6})(?![\d])", g)]
        for p in ("0", "10"):
            c = {k[0]: v for k, v in usd.items() if k[1] == p}
            if not c: continue
            lo = min(c, key=lambda x: c[x][0]); hi = max(c, key=lambda x: c[x][1])
            for what, cc, v in (("lowest", lo, c[lo][0]), ("highest", hi, c[hi][1])):
                if not any(abs(x - v) <= max(1.5, .004 * v) for x in nums):
                    out("glance", slug, f"{what} at {p} years is {NAME[cc].split('|')[0]} {v:.0f}; box: {g[:230]}")
    for cc in {r["cc"] for r in rows}:
        prev = None
        for r in [r for r in rows if r["cc"] == cc]:
            try: lo, hi = float(r["low"]), float(r["high"])
            except ValueError: continue
            k = {"month": float(r["per_year"] or 12), "hour": float(r["per_year"] or 1820), "week": 52, "day": float(r["per_year"] or 220)}.get(r["period"], 1)
            lo, hi = lo * k, hi * k
            if cc == "uk" and lo < FLOOR: out("uk-min", slug, f"{r['point']} years {lo:.0f} ({r['kind']})")
            if prev and (lo + hi) < sum(prev) * .995: out("falls", slug, f"{cc} {r['point']} years {lo:.0f}-{hi:.0f} after {prev[0]:.0f}-{prev[1]:.0f}")
            if prev and pk != r["kind"] and (lo + hi) > 1.18 * sum(prev): out("jump", slug, f"{cc} {r['point']} years {lo:.0f}-{hi:.0f} ({r['kind']}) after {prev[0]:.0f}-{prev[1]:.0f} ({pk})")
            prev, pk = (lo, hi), r["kind"]
    fr = [r for r in rows if r["cc"] == "fr"]
    b = "".join("I" if re.search(r"fr-bts|fr-\d{3}[a-z]|INSEE", r["ledger"] + r["note"] + r["method"], re.I) else r["kind"] for r in fr)
    basis.setdefault(part, []).append(f"{slug}={b}")
for p, v in basis.items(): print(f"fr      [{p}] " + " ".join(v))
print(f"\n{len(order)} careers: " + (", ".join(f"{k} {v}" for k, v in sorted(n.items())) or "nothing"))
