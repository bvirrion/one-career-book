#!/bin/bash
# mont.sh FIRST LAST: render pages at 130 dpi (pg.sh) and lay them side by side, two per image: pg/mFIRST.png ...
d="$(cd "$(dirname "$0")" && pwd)"; bash "$d/pg.sh" $1 $2 >/dev/null; cd /tmp/claude-1000/s/466890632937/scratchpad/book2/pg
for ((i=$1;i<=$2;i+=2)); do j=$((i+1)); if [ $j -le $2 ]; then ffmpeg -loglevel error -y -i p$i.png -i p$j.png -filter_complex hstack m$i.png; else cp p$i.png m$i.png; fi; echo m$i.png; done
