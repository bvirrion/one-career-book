#!/usr/bin/env python3
"""List the numbers of a chapter that none of the ledger rows cited beside them holds.

    python3 tools/number_check.py <book> [slug ...]

Reads parts/book<N>/careers/*.tex. A block runs from the last ledger mark to the next `% ledger:` mark; every
number of the block (\\num, \\eur, \\usd, plain digits; thousands and decimals normalised) has to occur in one of
the cited rows. Printed lines are candidates to look at, not errors: sums, roundings, years as text and
numbers written as words in the row are flagged too. Skips comments, labels, references, lengths and options.
"""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
         "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
         "half": 50, "quarter": 25, "third": 33}


def nums(s):
    s = s.replace("{,}", ",")
    s = re.sub(r"(?<=\d)(?:,|\\,|~| )(?=\d{3}(?!\d))", "", s)
    out = set()
    for m in re.findall(r"\d+(?:\.\d+)?", s):
        out.add(float(m))
    return out


rows = {}
for f in glob.glob("sources/ledger/*.md"):
    for l in open(f, encoding="utf8"):
        m = re.match(r"\|\s*([a-z0-9]+:[A-Za-z0-9-]+)\s*\|(.*)", l)
        if m:
            t = m.group(2).rsplit("|", 3)[0]
            v = nums(t)
            v |= {float(WORDS[w]) for w in re.findall(r"[a-z]+", t.lower()) if w in WORDS}
            rows[m.group(1)] = v

DROP = [r"\\paragraph\{\d\d?[.:]\d\d\.?\}", r"after 2--3, 5 and 10 years", r"2--3, 5 and 10 years", r"\\usd\{[\d.]+\}" if "--no-usd" in sys.argv else r"(?!)", r"\\(?:cref|Cref|ref|label|input|includegraphics|hspace|vspace|caption@?)\*?(?:\[[^\]]*\])?\{[^}]*\}",
        r"\\begin\{(?:tabular|tabularx|longtable)\}(?:\[[^\]]*\])?(?:\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})+",
        r"\[[^\]]*(?:cm|mm|pt|em|ex)[^\]]*\]", r"\d*\.?\d+\s*\\(?:linewidth|textwidth)", r"\d*\.?\d+\s*(?:cm|mm|pt|em|ex)\b"]


def known(n, have):
    """True when a cited row holds n, n in thousands or millions, its rest to 100, or a sum or difference of two of its values."""
    if n in (0, 2026) or n in have or 100 - n in have:
        return True
    if any(abs(h * k - n) < 0.51 * (1 if n >= 100 else 0.01) for h in have for k in (1, 1e3, 1e6, 12, 1 / 12)):
        return True
    small = [h for h in have if h <= 100]
    return n <= 100 and any(abs(a + b - n) < 1e-6 for a in small for b in small if a != b)


def check(path):
    bad, buf, tikz = [], "", False
    for i, l in enumerate(open(path, encoding="utf8"), 1):
        m = re.search(r"%\s*ledger:\s*(.*)", l)
        text = re.sub(r"(?<!\\)%.*", "", l)
        if "\\begin{tikzpicture}" in text:
            tikz, buf = True, ""
        if tikz:
            tikz = "\\end{tikzpicture}" not in text
            continue
        if re.match(r"\s*\\(?:chapter|omimg|omaiimage|glance\{Pay\}|caption|input|node|draw)", text):
            continue
        buf += text
        if text.strip().startswith("\\section") :
            buf = ""
        if not m:
            continue
        ids = [x.strip() for x in re.split(r"[,\s]+", m.group(1)) if ":" in x]
        have = set()
        for x in ids:
            have |= rows.get(x, set())
        t = buf
        for d in DROP:
            t = re.sub(d, " ", t)
        miss = [n for n in sorted(nums(t)) if not known(n, have)]
        if miss and ids:
            s = re.sub(r"\s+", " ", t).strip()
            bad.append((i, miss, s[-230:], ids))
        buf = ""
    return bad


def main(a):
    a = [x for x in a if x != "--no-usd"]
    n, slugs = a[0], a[1:]
    fs = ["parts/book%s/careers/%s.tex" % (n, s) for s in slugs] or sorted(glob.glob("parts/book%s/careers/*.tex" % n))
    tot = 0
    for f in fs:
        b = check(f)
        tot += len(b)
        for i, miss, s, ids in b:
            print("%s:%d  %s\n    %s\n    [%s]" % (os.path.basename(f), i, " ".join("%g" % x for x in miss), s, ", ".join(ids)))
    print("book %s: %d chapters, %d blocks to look at" % (n, len(fs), tot))


main(sys.argv[1:])
