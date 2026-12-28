#!/usr/bin/env bash
# brief.sh NN slug : rows, old tables, maps, usd line, shared rows used
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/careers
python3 - $1 $2 <<'P'
import sys,re
nn,slug=sys.argv[1:]
R='/home/bvirrion/repositories/one-course/one-career-book/'
p=open(R+'sources/ledger/%s.md'%slug).read()
for l in p.split('\n'):
    if l.startswith('|') and not l.startswith('|--'):
        c=[x.strip() for x in l.strip('|').split('|')]
        print(c[0].split(':')[-1],'|',' | '.join(c[1:4])[:520])
o=open('old/c%s.txt'%nn).read().split('\n') if nn!='01' else []
keep=0;ids=set()
for l in o:
    ids|=set(re.findall(r'(?:artasch|scideg|dev|ststfi|bls|arta?pay|scipay|spain|artbpay):[\w-]+',l))
    k=l.split(' ')[0]
    if k in('TR','TS'): keep=11
    if keep>0 or k in('ROUTE','MAP','REL','BIG5','IMG','META','CAP'): print(l[:700]); keep-=1
import csv
for r in csv.DictReader(open(R+'data/pay/%s.csv'%slug)): print(r['cc'],r['point'],r.get('amount_low') or list(r.values())[2:9],r['ledger']); ids|=set(r['ledger'].split())
import glob
led={}
for f in glob.glob(R+'sources/ledger/study-13*.md')+glob.glob(R+'sources/ledger/study-shared*.md'):
    for l in open(f):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>3 and ':' in c[0]: led[c[0].strip('`')]=c
for i in sorted(ids):
    if i in led and not i.startswith('artapay:sa-min'): print(i,'|',' | '.join(led[i][1:4])[:420])
P
