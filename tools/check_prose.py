#!/usr/bin/env python3
"""Prose gates of the career book, over .tex files or directories.

    python3 tools/check_prose.py parts/samples

Comments are ignored. Checked:
  1. no straight " in prose (write ``...'');
  2. no career advice: no "we recommend", no "you should become/choose/study ...", no
     "the best career/job/school/university/employer", no "dream job", no ranking of
     careers by worth;
  3. no employer or firm named unless the line carries a `% ledger:` comment (a fact with a
     public source, never a choice). Universities, schools and programmes ARE named (user,
     2026-12-10: the reader must know where to study), each with a ledger source;
  4. no "should" or "ought" in a \\chapter, \\section or \\cardsection title;
  5. a dated box carries its year: \\begin{dated}{2026};
  6. no drafty "..." (use \\dots) and no TODO/XXX left;
  7. no person invented as if real: a working day is written about "the nurse", never
     about a named individual ("Maria starts her shift").
Exit 1 on any finding.
"""
import re
import sys
from pathlib import Path

ADVICE = re.compile(
    r"\b(we recommend|I recommend|(?:you|they|students?|readers?) (?:should|must|ought to) "
    r"(?:become|choose|pick|study|train|apply|avoid|go for|consider)|"
    r"the best (?:career|job|profession|school|university|college|employer|firm|bank|course)s?|"
    r"dream job|follow your passion|worth (?:it|becoming|choosing)|"
    r"(?:better|worse|best|worst) (?:career|job|profession) (?:than|of|in|for))\b", re.I)
PLACE = re.compile(
    r"\b(University of \w+|\w+ University|Universit[éeà] (?:de|du|d')|Universidad|Universidade|"
    r"Universiteit|Hogeschool|Institut[eo]? (?:of|de|Teknologi|Tecnol)\w*|\w+ Business School|"
    r"IIT\b|IIM\b|Polytechnique|Centrale|Sciences Po|HEC|ESSEC|INSEAD|MIT\b|Stanford|Harvard|Oxford|"
    r"Cambridge|Imperial College|ETH\b|Coursera|Udemy|OpenClassrooms|Le Wagon|Ironhack)\b")
FIRM = re.compile(
    r"\b(Google|Alphabet|Meta|Facebook|Amazon|Microsoft|Apple|Netflix|IBM|Oracle|SAP|Infosys|TCS|Wipro|"
    r"Accenture|Capgemini|Jane Street|Citadel|Two Sigma|Renaissance|D\. ?E\. Shaw|Optiver|IMC|"
    r"Flow Traders|Hudson River|Jump Trading|Goldman|Morgan Stanley|J\.?P\.? ?Morgan|BNP|Soci[ée]t[ée] G[ée]n[ée]rale|"
    r"Barclays|HSBC|Deutsche Bank|UBS|Natixis|Schneider|Siemens|ABB|Legrand|Vinci|Bouygues|Eiffage|Engie|EDF|"
    r"Enedis|Iberdrola|Aramco|NHS Professionals|Bupa|Ramsay|Apollo Hospitals|Fortis)\b")
TITLE = re.compile(r"\\(?:chapter|section|subsection|cardsection|careercard)\*?\{[^}]*\b(should|ought)\b", re.I)
NAMED_DAY = re.compile(r"\b(?:Maria|Marie|Sophie|Lucas|Ana|Priya|Rahul|Budi|Siti|Ahmed|Fatima|John|Sarah|Emma|Tom)\b"
                       r"(?= (?:starts|begins|arrives|checks|works|finishes|leaves|is|has|takes))")


def strip_comment(line):
    return re.split(r"(?<!\\)%", line, 1)[0]


def files(args):
    for a in args:
        p = Path(a)
        yield from (sorted(p.rglob("*.tex")) if p.is_dir() else [p])


def main(argv):
    findings = []
    for f in files(argv[1:] or ["parts"]):
        for n, raw in enumerate(f.read_text(encoding="utf8").splitlines(), 1):
            line = strip_comment(raw)
            text = re.sub(r"\\(?:url|href|code|texttt)\{[^}]*\}", "", line)
            ledgered = re.search(r"%\s*ledger:", raw) is not None
            for rx, msg in ((ADVICE, "advice phrasing"), (NAMED_DAY, "named invented person")):
                m = rx.search(text)
                if m:
                    findings.append("%s:%d: %s: %r" % (f, n, msg, m.group(0)))
            if '"' in text:
                findings.append("%s:%d: straight quote" % (f, n))
            m = FIRM.search(text)
            if m and not ledgered:
                findings.append("%s:%d: names a firm without a `%% ledger:` comment: %r" % (f, n, m.group(0)))
            if TITLE.search(line):
                findings.append("%s:%d: prescriptive title" % (f, n))
            if re.search(r"\\begin\{dated\}(?!\{\d{4}\})", line):
                findings.append("%s:%d: dated box without its year" % (f, n))
            if "..." in text or re.search(r"\b(TODO|XXX|FIXME)\b", text):
                findings.append("%s:%d: drafty text" % (f, n))
            # 2026-12-12: every country is searched; \nodata means searched and not found.
            if re.search(r"\bnot (?:yet )?searched\b", text, re.I):
                findings.append("%s:%d: 'not searched' in print (search the country, then \\nodata if nothing)" % (f, n))
    for x in findings:
        print(x)
    print("check_prose: %s" % ("%d finding(s)" % len(findings) if findings else "OK"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
