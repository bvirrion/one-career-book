#!/usr/bin/env bash
# one serial Codex queue over the six books; stops on $S/img.stop or sources/PAUSE
S=/tmp/claude-1000/s/970553487341/scratchpad
cd /home/bvirrion/repositories/one-course/one-career-book
echo $$ > $S/img.pid
while [ ! -e $S/img.stop ]; do
  for f in $(ls -tr images/book9/ai/batch_*.txt images/book1[0-4]/ai/batch_*.txt 2>/dev/null); do
    [ -e $S/img.stop ] || [ -e sources/PAUSE ] && break
    stem=$(grep -m1 '|' "$f" | cut -d'|' -f1 | tr -d ' ')
    j=$(dirname "$f")/$stem.jpg
    [ -n "$stem" ] && [ -e "$j" ] && [ "$(stat -c %s "$j")" -gt 20000 ] && continue
    python3 tools/ai_images.py "$f" --work $S/imgwork >> $S/img.log 2>&1
  done
  sleep 120
done
