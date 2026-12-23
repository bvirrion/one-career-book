#!/bin/bash
# ifs.sh name "search words" [initial|continue]: training search of the Institut pour les savoir-faire francais
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
q=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$2")
../scr/g.sh $1 "https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=$q&training_type=${3:-initial}"
sed -n '/Réinitialiser/,/Pagination/p' $1.txt | grep -iE "^ *(cap|bac|bp|bma|btm|dn|dt|fma|fcil|mc|cs|titre|lyc|cfa|ecole|institut|centre|campus|[0-9]{5})|résultats" | cut -c1-90 | paste -sd'|' | sed 's:| *\(\(CAP\|BAC\|Bac\|BP\|BMA\)\b\):\n\1:g' | head -${4:-25}
