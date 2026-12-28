#!/bin/bash
# sheet.sh <pdf> <out prefix> [tile] [width]: page sheets with ffmpeg
d=$(mktemp -d); pdftoppm -png -r 110 "$1" $d/q; i=0; for f in $(ls $d/q*.png|sort); do i=$((i+1)); mv $f $d/z$(printf %03d $i).png; done
ffmpeg -loglevel error -y -framerate 1 -start_number 1 -i $d/z%03d.png -vf "scale=${4:-660}:-1:flags=lanczos,tile=${3:-3x1}" $2-%02d.png; ls $2-*.png
