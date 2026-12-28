#!/usr/bin/env bash
# bk.sh name : the career text of a Berklee page
awk '/^View All Careers/{p=1;next} /^Discover what/{exit} p' /tmp/claude-1000/s/970553487341/scratchpad/book13b/dl/$1/t.txt | grep -v "^Copy Link\|^Copied\|^Collapse\|^Expand\|^Schedule\|^.\{0,3\}$" | head -c ${2:-3500}
