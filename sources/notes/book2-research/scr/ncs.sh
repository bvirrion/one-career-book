#!/bin/bash
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
bash ../scr/get.sh n_$1.html https://nationalcareers.service.gov.uk/job-profiles/$1; python3 -I ../scr/txt.py n_$1.html | grep -vE '^\s*$' > n_$1.txt
sed -n '/Average salary/,/Current opportunities/p' n_$1.txt | grep -vE 'cookie|Find out more|^ *You can (also )?(find|search|get)|equivalent entry|Apply to' | cut -c1-230 | head -${2:-75}
