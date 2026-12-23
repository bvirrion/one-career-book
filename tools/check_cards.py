#!/usr/bin/env python3
"""Each card fills one spread (2 pages) or at most two (4 pages): it starts on a left-hand
(even) page and ends on a right-hand page.

    python3 tools/check_cards.py build/one_career_book_samples.aux [more .aux]

Reads the card:<slug> and card:<slug>:end labels written by \\careercard and
\\careercardend (styles/onecareer.sty). Exit 1 on any card that is not one spread.
"""
import re
import sys

LAB = re.compile(r"\\newlabel\{card:([^}:]+)(:end)?\}\{\{[^}]*\}\{(\d+)\}")


def main(argv):
    bad, n = 0, 0
    for aux in argv[1:]:
        start, end = {}, {}
        for line in open(aux, encoding="utf8", errors="replace"):
            m = LAB.search(line)
            if m:
                (end if m.group(2) else start)[m.group(1)] = int(m.group(3))
        for slug, p in sorted(start.items()):
            n += 1
            q = end.get(slug)
            if q is None:
                print("%s: card %s has no \\careercardend" % (aux, slug)); bad += 1
            elif p % 2 or q not in (p + 1, p + 3):
                print("%s: card %s runs pp. %d-%d (must start on an even page and fill one or two spreads)" % (aux, slug, p, q)); bad += 1
            else:
                print("card %s: pp. %d-%d OK" % (slug, p, q))
    if not n:
        print("check_cards: no card found"); return 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
