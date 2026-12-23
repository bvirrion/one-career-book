# o NAME URL: robots check first, then a look at the headers (a link may redirect to a spreadsheet: no dataset
# downloads, CLAUDE.md), then fetch (never a CLOSED page)
o(){ r=$(python3 tools/robots_ok.py "$2"); echo "$r"; case "$r" in OPEN*|UNKNOWN*)
  h=$(curl -sIL -m 25 -A "book-research-reader/1.0" -w 'final-url: %{url_effective}\n' "$2" | tr -d '\r' | grep -iE '^(content-type|content-disposition|final-url|location):')
  if echo "$h" | grep -qiE 'spreadsheet|ms-excel|text/csv|/zip|x-zip|\.(xlsx?|xlsm|ods|csv|zip|parquet|sav|dta)([?"; ]|$)|/download/?$'; then echo "$1 DATASET FILE, NOT FETCHED: $2"; echo "$h"
  else (cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl; timeout 50 ../scr/g.sh "$1" "$2" 2>/dev/null); fi;; esac; }
