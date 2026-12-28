#!/bin/bash
python3 -I /tmp/claude-1000/s/970553487341/scratchpad/book10a/scripts/t.py /tmp/claude-1000/s/970553487341/scratchpad/book10a/ncs/$1.html | grep -v '^\s*$' | sed -n '/Average salary/,/Current opportunities\|Apprenticeships in/p' | cut -c1-330
