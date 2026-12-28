#!/bin/bash
# jd.sh <name> <url> [chars] [start regex]: get.sh, then the long lines of the vacancy text, joined and cut
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b; bash $S/scripts/get.sh "$1" "$2"
grep -E '.{28,}|[€£$₹]|K€|[0-9]{2}\.[0-9]{3}' $S/dl/$1/t.txt | awk '!s[$0]++' | grep -viE 'cookie|privacy|newsletter|slimme|Vacature delen|This text|skeleton|alerte|consentement|linkedin|whatsapp|facebook|diverse|inclusi' | tr '\n' '~' | sed -E 's/.*Voir la description de poste//; s/Indiquer la référence.*//; s/.*Salary Max [^~]*~//' | cut -c1-${3:-1800}; echo
