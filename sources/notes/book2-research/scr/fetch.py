#!/usr/bin/env python3
"""fetch.py name url [name url ...]   (or -g 'regex' [-c ctx] [-m max] first)  Named fetch into scratch dl/, text in name.txt.
Order: robots.txt of the full address (tools/robots_ok.py), headers, robots.txt of the final address after redirects, then the page;
spreadsheets, CSV, ZIP and other data files are refused from the headers AND from the first bytes, before anything is saved."""
import subprocess as sp, sys, re, os, concurrent.futures as cf
R="/home/bvirrion/repositories/one-course/one-career-book/"; D="/tmp/claude-1000/s/466890632937/scratchpad/book2/dl/"
UA="book-research-reader/1.0"
BAD=re.compile(r'spreadsheet|ms-excel|text/csv|/zip|x-zip|octet-stream.*\.(xls|csv|zip)|\.(xlsx?|xlsm|ods|csv|zip|parquet|sav|dta)([?"; ]|$)|/download/?$',re.I)
def rob(u):
    r=sp.run(["python3",R+"tools/robots_ok.py",u],capture_output=True,text=True).stdout.strip(); return r
def one(n,u):
    if BAD.search(u): return f"{n} REFUSED (data file address) {u}"
    r=rob(u)
    if not r.startswith(("OPEN","UNKNOWN")): return f"{n} {r[:150]}"
    h=sp.run(["curl","-sIL","-m","25","-A",UA,"-w","final-url: %{url_effective}\n",u],capture_output=True,text=True,errors="replace").stdout.replace("\r","")
    hs="\n".join(l for l in h.split("\n") if re.match(r"(?i)(content-type|content-disposition|final-url|location):",l))
    if any(BAD.search(l) for l in hs.split("\n")): return f"{n} DATASET FILE, NOT FETCHED: {u}"
    fin=re.findall(r"final-url: (.*)",h); fin=fin[-1] if fin else u
    if fin!=u:
        r2=rob(fin)
        if not r2.startswith(("OPEN","UNKNOWN")): return f"{n} redirects to {r2[:150]}"
    p=sp.Popen(["curl","-sSL","-m","90","-A",UA,"-w","%{stderr}%{http_code} %{content_type} %{url_effective}\n",u],stdout=sp.PIPE,stderr=sp.PIPE)
    first=p.stdout.read(4096)
    if first[:2]==b"PK" or first[:4]==b"\xd0\xcf\x11\xe0": p.kill(); return f"{n} ZIP/OFFICE BYTES, NOT SAVED: {u}"
    data=first+p.stdout.read(); err=p.stderr.read().decode(errors="replace").strip().split("\n")[-1]
    if BAD.search(err.split(" ",1)[-1].split(" http")[0]): return f"{n} DATASET TYPE, NOT SAVED: {err[:200]}"
    open(D+n,"wb").write(data)
    if data[:5]==b"%PDF-" or b"%PDF-" in data[:1024]: sp.run(["pdftotext","-layout",D+n,D+n+".txt"],capture_output=True)
    else:
        t=sp.run(["python3","-I",D+"../scr/txt.py",D+n],capture_output=True,text=True).stdout
        open(D+n+".txt","w").write("\n".join(l for l in t.split("\n") if l.strip()))
    return f"{n} {r.split()[0]} {len(data)}b txt {os.path.getsize(D+n+'.txt') if os.path.exists(D+n+'.txt') else 0} {err[:140]}"
def main():
    a=sys.argv[1:]; g=None; c=1; m=40
    while a and a[0] in("-g","-c","-m"):
        if a[0]=="-g": g=a[1]
        elif a[0]=="-c": c=int(a[1])
        else: m=int(a[1])
        a=a[2:]
    P=list(zip(a[::2],a[1::2]))
    with cf.ThreadPoolExecutor(6) as ex: res=list(ex.map(lambda x:one(*x),P))
    for (n,u),r in zip(P,res):
        print("##",r)
        if g and os.path.exists(D+n+".txt") and "txt" in r:
            o=sp.run(["grep","-niE","-C",str(c),g,D+n+".txt"],capture_output=True,text=True).stdout.split("\n")
            print("\n".join(re.sub(r"\s{3,}","  ",l)[:260] for l in [x for x in o if x!="--" or c][:m]))
main()
