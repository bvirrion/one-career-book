#!/bin/bash
# two.sh <slug> : pairs of rendered pages (130 dpi) side by side, no scaling -> pg/<slug>-pairK.png
cd /tmp/claude-1000/s/970553487341/scratchpad/book10b/pg
f=($(ls -v $1-[0-9]*.png)); k=1
for ((i=0;i<${#f[@]};i+=2)); do a=${f[i]}; b=${f[i+1]:-$a}; ffmpeg -loglevel error -y -i $a -i $b -filter_complex "[0]pad=iw+20[x];[x][1]hstack=2,crop=iw:ih-60:0:30" $1-pair$k.png; echo pair$k $a $b; k=$((k+1)); done
