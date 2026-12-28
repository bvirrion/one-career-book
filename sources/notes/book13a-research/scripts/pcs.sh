#!/usr/bin/env bash
# pcs.sh code... : INSEE's list of job titles of an occupational unit (PCS-ESE 2017, employees)
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a
for c in "$@"; do scripts/get.sh pcs-$c https://www.insee.fr/fr/metadonnees/pcsese2017/rubriqueRegroupee/$c >/dev/null
echo "=== $c"; sed -n '/typiques\|Professions les plus/,/ditions de dif\|Donn.es personnelles\|Vous souhaitez/p' dl/pcs-$c/page.txt | awk 'NF' | tr '\n' ';' | sed "s,Nos sites partenaires.*,," | cut -c1-2600; echo; done
