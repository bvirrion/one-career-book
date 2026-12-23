#!/bin/bash
# rs.sh n...: objectives, activities (short), sectors, jobs of RNCP sheets
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
for n in "$@"; do [ -s rncp$n.txt ] || ../scr/g.sh rncp$n https://www.francecompetences.fr/recherche/rncp/$n/ >/dev/null
echo "=== RNCP $n"; grep -m1 -E '<title|<h1' rncp$n | head -1 | cut -c1-200
sed -n '/Objectifs et contexte de la cert/,/Compétences attestées/p' rncp$n.txt | cut -c1-${W:-420} | head -${M:-22}
echo ---; sed -n "/Secteurs d.activités/,/Code(s) ROME/p" rncp$n.txt | cut -c1-600 | head -30
grep -nE 'insertion|Nombre de certifi|Taux' rncp$n.txt | head -4; done
