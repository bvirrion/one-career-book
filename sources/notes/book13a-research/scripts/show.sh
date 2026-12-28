#!/usr/bin/env bash
# show.sh NN slug prefix : own rows (no estimates), old tables, picture, pay in short
L=~/repositories/one-course/one-career-book
sed -n '/^| id/,$p' $L/sources/ledger/$2.md | grep "^| $3" | grep -v "est-" | cut -d'|' -f2-4 | sed "s/ $3://" | cut -c1-650
grep "^ROUTE\|^MAP\|^IMG\|^M " old/c$1.txt | cut -c1-1000; sed -n '/^TR/,/^[A-Z] /p;/^TS/,/^S /p' old/c$1.txt | cut -c1-500
cut -d, -f1-4,8 $L/data/pay/$2.csv | tr '\n' ' '
