#!/bin/bash
# r.sh "name name ..." [maxchars] [minlen] : body lines (longer than minlen) of fetched pages, short 404/unpublished notice
cd /tmp/claude-1000/s/970553487341/scratchpad/book12b/pages
for n in $1; do echo "##### $n"; [ -f $n.txt ] || { echo "(no text)"; continue; }
if grep -qiE "offre a été dépubliée|page not found|non trouvée|404 -" $n.txt; then echo "(gone)"; continue; fi
awk -v m=${3:-45} 'length($0)>m && !s[$0]++' $n.txt | grep -viE 'cookie|mot de passe|minimum$|newsletter' | cut -c1-600 | head -c ${2:-3000}; echo; done
