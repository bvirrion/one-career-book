#!/bin/bash
S=/tmp/claude-1000/s/970553487341/scratchpad/book10a
python3 -I $S/scripts/t.py $S/dl/rn/$1.html | grep -v '^\s*$' | awk '/^ *Intitulé|N° de fiche|Etat *$|Objectifs et contexte/{p=1} /Base légale/{p=0} p' | cut -c1-${2:-700} | head -${3:-70}
