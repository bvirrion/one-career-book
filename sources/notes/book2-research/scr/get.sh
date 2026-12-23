#!/bin/bash
# get.sh name url -> dl/name ; prints code,size,type
curl -sSL -m 60 -A 'book-research-reader/1.0' -o "/tmp/claude-1000/s/466890632937/scratchpad/book2/dl/$1" -w '%{http_code} %{size_download} %{content_type} %{url_effective}\n' "$2"
