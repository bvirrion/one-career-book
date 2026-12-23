#!/bin/bash
# sheet.sh FIRST LAST: contact sheets, 8 pages each (4x2), pages already rendered by pg.sh
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/pg
for ((s=$1;s<=$2;s+=8)); do e=$((s+7)); [ $e -gt $2 ] && e=$2; ffmpeg -loglevel error -y -start_number $s -i p%d.png -frames:v 1 -vf "trim=end_frame=$((e-s+1)),scale=560:-1,tile=4x2:padding=6:color=gray" c$s.png; echo c$s.png; done
