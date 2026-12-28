#!/bin/bash
# g.sh name url  -> robots check, download into its own folder, text in dl/name/t.txt, prints size and head
S=/tmp/claude-1000/s/970553487341/scratchpad/book14b; n=$1; u=$2
c=$(cd /home/bvirrion/repositories/one-course/one-career-book && python3 tools/robots_ok.py "$u" | head -1)
case "$c" in *CLOSED*) echo "$n CLOSED $u"; exit;; esac
mkdir -p $S/dl/$n; code=$(curl -sSL -m 90 -A "book-research-reader/1.0" -o $S/dl/$n/f -w '%{http_code}' "$u" 2>$S/dl/$n/err)
k=$(file -b $S/dl/$n/f 2>/dev/null | cut -c1-40)
[ -s $S/dl/$n/f ] || { echo "$n $code EMPTY $(head -c 80 $S/dl/$n/err)"; exit; }
case "$k" in PDF*) pdftotext -layout $S/dl/$n/f $S/dl/$n/t.txt;; *) python3 -I $S/py/h2t.py $S/dl/$n/f > $S/dl/$n/t.txt;; esac
echo "$n $code [$k] $(wc -w < $S/dl/$n/t.txt) words | ${c:0:60} $(head -c 100 $S/dl/$n/err)"
