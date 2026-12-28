#!/bin/bash
# waitimg.sh <n> <scratchpad>: ends when <n> more pictures are drawn, the pause file appears or the queue stops
L=$2/img.log; s=$(grep -c "^  ok" $L); q=$(pgrep -f imgloop.sh | head -1)
until [ $(( $(grep -c "^  ok" $L) - s )) -ge $1 ] || [ -e sources/PAUSE ] || ! kill -0 $q 2>/dev/null; do sleep 45; done
date +%H:%M; echo "$(( $(grep -c '^  ok' $L) - s )) new"; tail -2 $L; ls sources/PAUSE 2>/dev/null; exit 0
