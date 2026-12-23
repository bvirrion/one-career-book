#!/usr/bin/env python3
"""Is a profile thinner than the brief allows?  python3 tools/profile_size.py 2 3 8

Per chapter: words of the .tex source without comments, and the "no figure found" cells (\\nodata). THIN = under 2,100
words or more than 6 empty cells (run of 2026-12-22; the median of Book 5 is 2,500 words and 5 cells).
"""
import glob
import os
import re
import sys

WORDS, EMPTY = 2100, 6
for n in sys.argv[1:]:
    rows = []
    for f in glob.glob("parts/book%s/careers/*.tex" % n):
        t = re.sub(r"(?<!\\)%.*", "", open(f, encoding="utf8").read())
        rows.append((len(t.split()), t.count(r"\nodata"), os.path.basename(f)[:-4]))
    thin = [r for r in rows if r[0] < WORDS or r[1] > EMPTY]
    print("book %s: %d profiles, %d THIN" % (n, len(rows), len(thin)))
    for w, e, s in sorted(rows):
        print("  %5d words %3d empty  %s%s" % (w, e, s, "   THIN" if (w, e, s) in thin else ""))
