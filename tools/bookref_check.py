#!/usr/bin/env python3
"""Check "<career> (Book N)" mentions against CAREER_LIST.md.   python3 tools/bookref_check.py <book> [...]
Prints wrong numbers; lines with "?" name something that is not a career of the list and need a look."""
import glob, re, sys
own, b = {}, None
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("-", " ")).strip()
for l in open("CAREER_LIST.md", encoding="utf-8"):
    m = re.match(r"## Book (\d+):", l)
    if m: b = int(m[1]); continue
    if l.startswith("## "): b = None
    if b and l.startswith("- "): own[norm(re.sub(r"\s*\*\(.*", "", l[2:]))] = b
bad = 0
for bk in sys.argv[1:]:
    for f in sorted(glob.glob(f"parts/book{bk}/careers/*.tex")):
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            t = re.sub(r"(?<!\\)%.*", "", l)
            t = re.sub(r"\\textbf\{([^}]*)\}|\\emph\{([^}]*)\}", lambda m: m[1] or m[2], t)
            for m in re.finditer(r"([A-Za-z' -]{3,60}?)[.:,]?\s*\((?:in )?Book~?\s?(\d+)[^)]*\)", t):
                w = norm(m[1]).split()
                for k in range(min(6, len(w)), 0, -1):
                    c = " ".join(w[-k:]); hit = own.get(c) or own.get(re.sub("s$", "", c))
                    if hit: break
                else: print(f"?     {f}:{i} {m[0].strip()[:80]}"); continue
                if hit != int(m[2]): bad += 1; print(f"WRONG {f}:{i} {c}: says Book {m[2]}, is Book {hit}")
print(f"{bad} wrong"); sys.exit(bool(bad))
