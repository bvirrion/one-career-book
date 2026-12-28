#!/bin/bash
# mont.sh <slug>: four pages in a 2x2 sheet -> m1.png ...
cd /tmp/claude-1000/s/970553487341/scratchpad/book14a/pg/$1 || exit 1
for x in m1 m2 m3 m4 m5; do rm -f $x.png; done
i=0; set -- $(ls | grep -E '^[0-9]+\.png$' | sort -V)
while [ $# -gt 0 ]; do i=$((i+1)); a=("$1" "${2:-$1}" "${3:-$1}" "${4:-$1}"); ffmpeg -v error -y -i ${a[0]} -i ${a[1]} -i ${a[2]} -i ${a[3]} -filter_complex "[0]crop=iw:ih*0.96:0:ih*0.03[p];[1]crop=iw:ih*0.96:0:ih*0.03[q];[2]crop=iw:ih*0.96:0:ih*0.03[r];[3]crop=iw:ih*0.96:0:ih*0.03[s];[p][q]hstack[t];[r][s]hstack[u];[t][u]vstack" m$i.png; [ $# -ge 4 ] && shift 4 || set --; done; ls | grep ^m | tr '\n' ' '
