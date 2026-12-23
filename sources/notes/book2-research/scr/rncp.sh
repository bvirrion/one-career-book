#!/bin/bash
# rncp.sh n...: the useful part of a RNCP sheet
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
for n in "$@"; do [ -s rncp$n.txt ] || ../scr/g.sh rncp$n https://www.francecompetences.fr/recherche/rncp/$n/ >/dev/null
echo "=== RNCP $n"; grep -m1 -E 'RNCP[0-9]+ - ' rncp$n.txt
sed -n '/Résumé de la certification/,/Pour plus d.information/p' rncp$n.txt | grep -vE '^ *(\||Bouton|Oui|Non|-)? *$' | cut -c1-${W:-1200} | sed -n "1,${M:-70}p"; done
