#!/bin/bash
# sheet.sh <slug> [k]: k pages side by side per sheet
cd /tmp/claude-1000/s/970553487341/scratchpad/book9a/look/$1 || exit; K=${2:-2}; for x in sheet-?.png; do [ -f "$x" ] && rm "$x"; done
f=(p-*.png); i=0; n=1
while [ $i -lt ${#f[@]} ]; do g=("${f[@]:$i:$K}"); a=(); for x in "${g[@]}"; do a+=(-i "$x"); done
if [ ${#g[@]} -gt 1 ]; then ffmpeg -loglevel error -y "${a[@]}" -filter_complex hstack=inputs=${#g[@]} sheet-$n.png; else cp "${g[0]}" sheet-$n.png; fi; i=$((i+K)); n=$((n+1)); done; ls $PWD/sheet-*
