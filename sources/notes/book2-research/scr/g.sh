#!/bin/bash
# g.sh name url: named fetch, html/pdf -> name.txt, blank lines dropped
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
curl -sSL -m 60 -A 'book-research-reader/1.0' -o "$1" -w "$1 %{http_code} %{size_download} %{url_effective}\n" "$2"
if file "$1" | grep -q PDF; then pdftotext -layout "$1" "$1.txt"; else python3 -I ../scr/txt.py "$1" | grep -v '^ *$' > "$1.txt"; fi
