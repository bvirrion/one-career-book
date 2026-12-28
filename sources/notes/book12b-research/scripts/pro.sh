#!/bin/bash
# pro.sh name : body of a Prospects profile
sed -n '/Responsibilities\|^As a.*you.ll need to/,/Written by\|Was this page\|Related case\|Jobs and work exp/p' /tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/$1.txt | cut -c1-700
