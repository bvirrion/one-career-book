#!/bin/bash
# get.sh name url : robots check of the full URL first, then fetch
cd /home/bvirrion/repositories/one-course/one-career-book
D=/tmp/claude-1000/s/466890632937/scratchpad/book3/dl8
r=$(python3 tools/robots_ok.py "$2" 2>&1); echo "$r" | cut -c1-200
case "$r" in CLOSED*) exit 1;; esac
curl -sSL -m 30 -A "book-research-reader/1.0" -o "$D/$1" -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
f=$(file -b "$D/$1"); case "$f" in PDF*) pdftotext -layout "$D/$1" "$D/$1.txt";; HTML*|*INI*|*text*|*HTML*|*data*|*ASCII*|*UTF-8*|*Unicode*|*Java*|*script*|*SGML*) python3 -I - "$D/$1" <<'P'
import sys,re,html
s=open(sys.argv[1],errors='replace').read()
s=re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>',' ',s)
s=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td|/th)[^>]*>',lambda m:' | ' if m.group(1).lower() in('/td','/th') else '\n',s)
s=html.unescape(re.sub(r'<[^>]+>',' ',s))
s=re.sub(r'[ \t\xa0]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
open(sys.argv[1]+'.txt','w').write(s)
P
;; esac
wc -w "$D/$1.txt" 2>/dev/null
