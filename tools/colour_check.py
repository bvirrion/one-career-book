#!/usr/bin/env python3
"""Invented colour: sentences outside "A working day" whose words are not in the ledger rows cited beside them.

    python3 tools/colour_check.py [-q] <book>[a|b] [slug ...]      (run of Books 9-14, 2026-12-23)

For every block between two ledger marks (tables, figures, glance box and "A working day" left out) the content words are
looked up, by their first five letters, in the cited rows. Printed: blocks with at least 8 content words of which fewer than
30 % occur there, quotations that no cited row holds, and questions. Candidates for a person to judge; the summary line
gives the share of weak blocks (closed books: see the end of the output of a run on 3 store-manager). -q: summary only.
"""
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
STOP = set("about above after again against almost along already although always among another around because become before behind being below between beyond both cannot could country countries does doing done during each either else enough even every everything first from further given gives goes have having here hour hours however into itself just kept known large later least less like likely little long made main make makes many might month months more most much must near need needs never next none nothing often once only onto other others over part people perhaps person pound quite rather same several shall should since small some somebody something sometimes soon still such take taken takes than that their them themselves then there these they thing things this those though three through time times together toward twice under until upon used uses using usually very want well were what when where whether which while whole whom whose will with within without work worker workers working works would year years your france french british britain dutch netherlands spain spanish portugal portuguese brazil brazilian india indian indonesia indonesian saudi arabia american states united kingdom career careers".split())
q = "-q" in sys.argv
a = [x for x in sys.argv[1:] if x != "-q"]
m = re.match(r"(\d+)([ab]?)$", a[0]); n, h = m[1], m[2]
rows = {}
for f in glob.glob("sources/ledger/*.md") + ["sources/data_ledger.md"]:
    for l in open(f, encoding="utf8"):
        r = re.match(r"\|\s*([a-z][A-Za-z0-9]*:[^\s|]+)\s*\|(.*)", l)
        if r: rows[r[1]] = r[2].lower()
if a[1:]: fs = ["parts/book%s/careers/%s.tex" % (n, s) for s in a[1:]]
elif h:
    fs = []
    for l in open("sources/halves.tsv"):
        c = l.split("\t")
        if c[0] == n + h: fs += [x + ".tex" for x in re.findall(r"^\\input\{(parts/book\d+/careers/[^}]+)\}", open("parts/book%s/groups/%s.tex" % (n, c[1])).read(), re.M)]
else: fs = sorted(glob.glob("parts/book%s/careers/*.tex" % n))
stem = lambda w: w[:5]
for f in fs:
    t = open(f, encoding="utf8").read()
    t = re.sub(r"\\section\{A working day\}.*?(?=\\section\{)", "", t, flags=re.S)
    t = re.sub(r"\\begin\{(ataglance|tikzpicture|tabularx|measure)\}.*?\\end\{\1\}", "", t, flags=re.S)
    weak = total = quotes = 0; out = []
    buf = []
    for i, l in enumerate(t.split("\n")):
        k = re.search(r"(?<!\\)%\s*ledger:\s*(.*)$", l)
        buf.append(re.sub(r"(?<!\\)%.*", "", l))
        if not k: continue
        txt = " ".join(buf); buf = []
        ids = [x.strip() for x in re.split(r"[(;]", k[1], maxsplit=1)[0].split(",")]
        src = " ".join(rows.get(x, "") for x in ids)
        have = {stem(w) for w in re.findall(r"[a-zà-ÿ]{4,}", src)}
        for s in re.findall(r"``(.*?)''", txt):
            if s.lower().strip(" .,?!") not in src: quotes += 1; out.append("QUOTE  " + s[:90])
        clean = re.sub(r"\\paragraph\{[^}]*\}|\\[a-zA-Z]+\*?(\[[^\]]*\])?|[{}$~\\]", " ", txt)
        w = [x for x in re.findall(r"[a-zà-ÿ]{4,}", clean.lower()) if x not in STOP]
        if len(w) < 8: continue
        total += 1
        hit = sum(stem(x) in have for x in w) / len(w)
        if hit < 0.30: weak += 1; out.append("%3d%%  %s" % (100 * hit, re.sub(r"\s+", " ", clean).strip()[:230]))
    print("%-34s weak %2d of %2d blocks (%2d%%), unsourced quotations %d" % (os.path.basename(f)[:-4], weak, total, 100 * weak / max(1, total), quotes))
    if not q:
        for o in out: print("     " + o)
