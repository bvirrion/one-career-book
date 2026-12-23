#!/usr/bin/env python3
"""List recurring defects found by Book 3's page reader (candidates, to be judged by a person).

    python3 tools/pattern_check.py <book> [slug ...]
"""
import re, sys, glob, os
from collections import defaultdict
book, slugs = sys.argv[1], set(sys.argv[2:])
files = [f for f in sorted(glob.glob(f"parts/book{book}/careers/*.tex"))
         if not slugs or os.path.basename(f)[:-4] in slugs]
LINE = [
 ("outlook", re.compile(r"openings (a|every|each) year|(until|by|to) 20[34]\d|expected to (grow|rise|fall|shrink)|growing (demand|market)|paragraph\{Outlook|more work ahead", re.I)),
 ("article+own", re.compile(r"\b(the|an|a) own\b")),
 ("he/she", re.compile(r"\b(he or she|his or her|him or her)\b", re.I)),
 ("this book", re.compile(r"\((in )?this book\)")),
 ("advice", re.compile(r"\byou(r)? (should|must|can)\b", re.I)),
 ("small-caps gcse", re.compile(r"textsc\{gcse", re.I)),
]
n = defaultdict(int); shingles = defaultdict(set)
def out(kind, f, i, text):
    n[kind] += 1; print(f"{kind:16} {os.path.basename(f)}:{i}  {text.strip()[:170]}")
for f in files:
    slug = os.path.basename(f)[:-4]; raw = open(f, encoding="utf-8").read(); lines = raw.split("\n")
    for i, l in enumerate(lines, 1):
        body = re.split(r"(?<!\\)%", l)[0]
        for k, r in LINE:
            if r.search(body): out(k, f, i, body)
        if re.search(r"no figure found", body) and body.count("&") >= 2: out("no-figure cell", f, i, body)
        # "N hours ... a of, b to, c ...": more than two parts that do not add up
        for s in re.split(r"(?<=[.;])\s", body):
            m = re.search(r"(?:\\num\{)?(\d{3,4})\}? hours", s)
            if m:
                nums = [int(x) for x in re.findall(r"(?<![\d,.])(\d{2,4})(?![\d,.]*\d)", s)]
                t = int(m.group(1)); rest = [x for x in nums if x != t]
                if len(rest) >= 3 and sum(rest) > t: out("hours sum", f, i, f"{t} against {sum(rest)}: {s}")
    if "\\glance{Licence}" not in raw: out("no Licence row", f, 0, "glance box")
    pay = f"data/pay/{slug}.csv"
    if os.path.exists(pay):
        p = open(pay, encoding="utf-8").read()
        for c, name in (("sa", "Saudi Arabia"), ("in", "India"), ("id", "Indonesia"), ("br", "Brazil")):
            if re.search(rf"^{c},\d", p, re.M) and re.search(rf"{name}[^.\\]{{0,80}}(illegal|forbidden|banned|no \w+ work)", raw):
                out("illegal but paid", f, 0, name)
    text = re.sub(r"(?<!\\)%.*", "", raw); text = re.sub(r"\\[a-zA-Z]+\*?|[{}\\,$]", " ", text)
    for s in re.split(r"(?<=[.:;])\s", text):
        w = re.findall(r"[A-Za-z0-9']+", s.lower())
        for j in range(len(w) - 9): shingles[" ".join(w[j:j+10])].add(slug)
pairs = defaultdict(list)
for s, k in shingles.items():
    if len(k) == 2: pairs[tuple(sorted(k))].append(s)
for k, v in sorted(pairs.items(), key=lambda x: -len(x[1]))[:25]:
    if len(v) >= 6: n["shared text"] += 1; print(f"{'shared text':16} {k[0]} / {k[1]}: {len(v)} runs of ten words, e.g. '{v[0]}'")
print("\n" + ", ".join(f"{k} {v}" for k, v in sorted(n.items())) or "nothing")
