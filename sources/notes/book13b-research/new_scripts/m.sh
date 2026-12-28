#!/usr/bin/env bash
# m.sh name startregex maxchars : text of a saved page from the last match of its heading
awk -v p="$2" '$0~p{n=NR} {l[NR]=$0} END{for(i=(n?n:1);i<=NR;i++)print l[i]}' /tmp/claude-1000/s/970553487341/scratchpad/book13b/dl/$1/t.txt | head -c ${3:-4000}
