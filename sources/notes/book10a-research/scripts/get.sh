#!/bin/bash
# get.sh <<< "name url" lines: robots check, polite curl, text in dl/x/<name>/f.txt
S=/tmp/claude-1000/s/970553487341/scratchpad/book10a; R=/home/bvirrion/repositories/one-course/one-career-book
while read -r n u; do [ -z "$n" ] && continue
( d=$S/dl/x/$n; mkdir -p "$d"
r=$(cd $R; python3 tools/robots_ok.py "$u" 2>&1 | tail -1); case "$r" in *CLOSED*) echo "$n CLOSED $u"; exit;; esac
c=$(curl -sSL -A "book-research-reader/1.0" -m 60 -o "$d/f.bin" -w '%{http_code} %{content_type}' "$u" 2>&1)
case "$(head -c 5 "$d/f.bin" 2>/dev/null)" in %PDF*) mv "$d/f.bin" "$d/f.pdf"; pdftotext -layout "$d/f.pdf" "$d/f.txt";; *) python3 -I $S/scripts/t.py "$d/f.bin" 2>/dev/null | grep -v '^\s*$' > "$d/f.txt";; esac
echo "$n | $(echo $r | cut -c1-60) | $c | $(wc -w < "$d/f.txt") words" ) &
done; wait
