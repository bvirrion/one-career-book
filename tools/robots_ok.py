#!/usr/bin/env python3
"""Does a site's robots.txt close a page to Claude's agents, or to every robot?

    python3 tools/robots_ok.py URL [URL ...]
    python3 tools/robots_ok.py --ledger sources/ledger/<slug>.md [...]

One line per URL (one robots.txt request per host): OPEN, CLOSED (agent names) or UNKNOWN (robots.txt refused or
unreachable). A CLOSED page is not read and not cited (run of 2026-12-22). Exit code 1 if any page is CLOSED.
"""
import re
import subprocess
import sys
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

AGENTS = ("ClaudeBot", "Claude-User", "Claude-Web", "Claude-SearchBot", "anthropic-ai", "*")
UA = "one-career-book fact check"


def rules(root):
    r = subprocess.run(["curl", "-sL", "-m", "20", "-A", UA, "-w", "\n%{http_code}", root + "/robots.txt"],
                       capture_output=True)
    body, _, code = r.stdout.decode("utf8", "replace").rpartition("\n")
    if r.returncode or not code.isdigit():
        return None, "unreachable"
    if code == "200" and "<html" not in body[:2000].lower():
        p = urllib.robotparser.RobotFileParser()
        p.parse(body.splitlines())
        return p, ""
    if code in ("200", "404", "410"):
        return "none", "no robots.txt"
    return None, "robots.txt answers " + code


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--ledger":
        urls = sorted({u.rstrip(".,;") for f in args[1:]
                       for u in re.findall(r"https?://[^\s|)>]+", open(f, encoding="utf8").read())})
    else:
        urls = args
    closed = 0
    roots = sorted({"%s://%s" % urlsplit(u)[:2] for u in urls})
    with ThreadPoolExecutor(12) as ex:      # one request per host, hosts in parallel
        seen = dict(zip(roots, ex.map(rules, roots)))
    for u in urls:
        s = urlsplit(u)
        root = "%s://%s" % (s.scheme, s.netloc)
        p, why = seen[root]
        if p is None:
            print("UNKNOWN", u, "(%s)" % why)
        elif p == "none":
            print("OPEN   ", u, "(no robots.txt)")
        else:
            bad = [a for a in AGENTS if not p.can_fetch(a, u)]
            closed += bool(bad)
            print("CLOSED " if bad else "OPEN   ", u, "(%s)" % ", ".join(bad) if bad else "")
    sys.exit(1 if closed else 0)


if __name__ == "__main__":
    main()
