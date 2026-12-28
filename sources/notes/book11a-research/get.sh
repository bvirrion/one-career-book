#!/usr/bin/env bash
# get.sh <slug> <name> <url> : robots check, polite fetch, text into sources/notes/book11a-research/<slug>/<name>.txt
cd /home/bvirrion/repositories/one-course/one-career-book
s=$1; n=$2; u=$3; D=/tmp/claude-1000/s/970553487341/scratchpad/book11a/dl/$s-$n; mkdir -p "$D" sources/notes/book11a-research/$s
r=$(python3 tools/robots_ok.py "$u"); case $r in CLOSED*) echo "$n: $r"; exit;; esac
c=$(curl -sSL --connect-timeout 12 -m 45 --compressed -A "book-research-reader/1.0" -o "$D/f" -w '%{http_code} %{content_type} %{url_effective}' "$u" 2>&1)
o=sources/notes/book11a-research/$s/$n.txt
if head -c 5 "$D/f" 2>/dev/null | grep -q '%PDF'; then pdftotext -layout "$D/f" "$o"
else python3 -I sources/notes/book11a-research/html2txt.py "$D/f" > "$o" 2>/dev/null; fi
{ echo "URL: $u"; echo "HTTP: $c"; cat "$o"; } > "$D/t" && cp "$D/t" "$o"
echo "$n: ${r%% *} $c words $(wc -w < "$o")"
