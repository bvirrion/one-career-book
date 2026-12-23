#!/usr/bin/env python3
"""E cells = base career cell (another pay CSV) x ratio. usage: scale.py PREFIX BASESLUG SRCKEY REFNAME 'cc:pt=ratiodesc;...'
ratiodesc = 'A-id mid X / B-id mid Y [note]' -> ratio X/Y. Prints CSV rows then ledger rows."""
import csv, sys, re, math
prefix, base, src, refname, spec = sys.argv[1:6]
CUR = {'fr':'EUR','nl':'EUR','es':'EUR','pt':'EUR','br':'BRL','in':'INR','id':'IDR','sa':'SAR','us':'USD','uk':'GBP'}
B = {(r['cc'], r['point']): r for r in csv.DictReader(open('/home/bvirrion/repositories/one-course/one-career-book/data/pay/%s.csv' % base))}
def sig3(v):
    p = 10 ** (math.floor(math.log10(abs(v))) - 2); return int(round(v / p) * p)
def num(x):
    v = float(x); return int(v) if v == int(v) else v
rows, led = [], []
for item in spec.split(';'):
    t, desc = item.split('=', 1); cc, pt = t.split(':')
    d = B[(cc, pt)]
    nums = [float(x) for x in re.findall(r'mid ([0-9.]+)', desc)]
    r = nums[0] / nums[1]
    lo, hi = sig3(float(d['low']) * r), sig3(float(d['high']) * r)
    if d['period'] == 'hour':
        lo, hi = round(float(d['low'])*r, 1), round(float(d['high'])*r, 1)
    lid = f"{prefix}:{cc}-est-{pt}"
    bid = d['ledger'].split()[0]
    built = ' (an estimate built on an estimate)' if d['kind'] == 'E' else ''
    rows.append(f"{cc},{pt},{lo},{hi},{d['period']},{d['per_year']},{d['year']},E,base,{lid},,{refname}{built}")
    led.append(f"| {lid} | Estimate (E): {bid} ({num(d['low'])}--{num(d['high'])} a {d['period']}{', kind '+d['kind'] if d['kind']=='E' else ''}) $\\times$ ({desc} = {r:.4f}), rounded to three significant figures | {lo}--{hi} | {CUR[cc]} a {d['period']} | {src} | 2026-12-12 |")
print('\n'.join(rows)); print(); print('\n'.join(led))
