#!/usr/bin/env python3
"""Pay CSV and derived ledger rows of one career of Book 2 (writer's helper, standard library only).

    python3 sources/notes/book2-research/mkpay.py <config.py>

The config is Python: slug, prefix, noun, date, and one entry per country (see production-line-operator.cfg.py).
It writes the whole of sources/ledger/<slug>.md (S: key, source, url; R: "id | quantity | value | unit | source" lines;
the pay rows are added) and data/pay/<slug>.csv. Re-run it after every change of the config; do not edit its outputs.
Conventions (notes/book2.md, "Scale library"): FR median band of the PCS unit by age (work from about 20);
US and UK percentiles: entry P10, 2--3 years P25, 5 years half-way to the median, 10 years the median.
"""
import csv, os, re, sys
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..")
P=["0","2-3","5","10"]
c={}; exec(open(sys.argv[1]).read(),c)
slug,pre,D=c["slug"],c["prefix"],c.get("date","2026-12-22")
out,rows,src=[],[],{}
def row(i,q,v,u,s):
    d=c["us_date"] if "us_date" in c and i.startswith(("us-oes","us-est")) else D
    rows.append(f"| {pre}:{i} | {q} | {v} | {u} | {s} | {d} |")
def cell(cc,p,lo,hi,per,py,yr,kind,ids,note="",method=""):
    out.append([cc,p,lo,hi,per,py,yr,kind,"base",ids,note,method])
f=lambda x:f"{x:,.0f}"
SMIC=22768  # legal minimum of December 2026, a full-time year (minw:fr-smic)
def fr(pcs,title,listed=""):
    """INSEE survey band by age. One rule for the whole book (notes, Stint 11): work starts at about 20: entry = ages 19--22,
    2--3 and 5 years = 23--26, 10 years = 27--30. A post reached after about nine years of work (fr_ages in the config) starts at
    27--30, then 31--34 twice, then 39--42. No band for an age: the next older one; none by age: that of all ages. A band at ten
    years that lies below the one before it (few answers) is replaced by the next older one. Lower end never under the legal minimum."""
    b={}; rid=c.get("fr_row","fr-bts")
    for r in csv.DictReader(open(os.path.join(ROOT,"data/derived/fr_insee_bts2023.csv"))):
        if r["pcs_ese"]==pcs: b[r["age_band_upper"]]=r["median_band_label"]
    src["INSEE-BTS2023"]="INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md"
    if listed:
        src["INSEE-PCS"+pcs]=f"INSEE, PCS 2003, unit {pcs.lower()}, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/{pcs.lower()}"
        rows.append(f"| {pre}:fr-pcs | France, INSEE's list of trades for unit {pcs} ({title}) names: {listed} | {pcs} | unit | INSEE-PCS{pcs} | 2026-12-23 |")
    ages=("23","27","31","35","39","43","47","51","55","59","all")
    lab={a:f"ages {int(a)-4}--{int(a)-1}" for a in ages if a!="all"}; lab["all"]="all ages"
    shown=c.get("fr_ages",("23","27","27","31")); more=[a for a in ("23","27","31","35","39","43") if a in b and int(a)>35 and int(a)<=int(shown[-1])]
    row(rid,f"France, INSEE Base Tous salariés 2023, PCS-ESE {pcs} {title}, full-time jobs held all year, median band of gross annual pay by age: 19-22 {b.get('23','not published')}; 23-26 {b.get('27','not published')}; 27-30 {b.get('31','not published')}; 31-34 {b.get('35')}; "+"".join(f"{int(a)-4}-{int(a)-1} {b[a]}; " for a in more)+f"all ages {b.get('all')}","bands","EUR a year","INSEE-BTS2023")
    def ends(k):
        n=[int(re.sub(r"\D","",x)) for x in re.findall(r"\d[\d \u202f\xa0]*\d",b[k])]
        return (n[0],n[1]) if len(n)>1 else (n[0],n[0])
    order=[k for k in ages if k in b]; prev=None
    start="about 29, the post being reached after about nine years of work" if "fr_ages" in c else "about 20"
    for p,a in zip(P,shown):
        k=next(x for x in order if x=="all" or int(x)>=int(a)); why=""
        if k!=a: why="; no band is published for the younger" if k!="all" else "; no band is published by age"
        if prev and ends(k)[0]<prev[0]:
            old=k; k=next((x for x in order[order.index(k)+1:] if ends(x)[0]>=prev[0]),k); why=f"; the band of {lab[old]} dips below the younger one, so the next older one is taken"
        lo,hi=ends(k); prev=(lo,hi)
        if lo<SMIC: why+="; its lower end is raised to the legal minimum of 2026"; lo,hi=SMIC,max(hi,SMIC)
        row(f"fr-est-{p}",f"Estimate, France, {p.replace('-','--')} years: the median band of the age group reached ({pre}:{rid}), work taken to start at {start}, age group {lab[k]}{why}",f"{lo}--{hi}","EUR a year","INSEE-BTS2023")
        cell("fr",p,lo,hi,"year","",2023,"E",f"{pre}:fr-est-{p} {pre}:{rid}"+(" minw:fr-smic" if lo==SMIC else ""),c.get("fr_note","") if p=="0" else "",f"INSEE 2023, unit {pcs}, median band of {lab[k]}"+("; the legal minimum as the lower end" if lo==SMIC else ""))
def pct(cc,ids,v,yr,key,s,floor=None):
    """v = (p10,p25,p50)"""
    a,b,m=v; e=[a,b,(b+m)/2,m]
    how=["the 10th percentile","the 25th percentile","half-way from the 25th percentile to the median","the median"]
    if c.get(cc+"_p10name"): how[0]=c[cc+"_p10name"]
    cur={"us":"USD","uk":"GBP"}[cc]; name={"us":"United States","uk":"United Kingdom"}[cc]
    for p,x,h in zip(P,e,how):
        fl=floor and x<floor
        if fl: x=floor
        x=round(x,-1)
        row(f"{cc}-est-{p}",f"Estimate, {name}, {p.replace('-','--')} years: {h} of the full-time pay of the occupation ({ids})"+(" would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor)" if fl else ""),f"{x:.0f}",f"{cur} a year",key)
        cell(cc,p,int(x),int(x),"year","",yr,"E",f"{pre}:{cc}-est-{p} {ids}"+(" indpay:uk-floor" if fl else ""),c.get(cc+"_note","") if p=="0" else "",("the legal minimum for a full-time year" if fl else h))
    src[key]=s
def ashe(soc,title):
    r=[x for x in csv.DictReader(open(os.path.join(ROOT,"data/derived/uk_ashe2025r_t14.csv"))) if x["soc2020"]==soc and x["basis"]=="full-time"][0]
    g=lambda k: float(r[k]) if r[k] else None
    lo="p10" if g("p10") else ("p20" if g("p20") else "p25")
    if lo!="p10": c["uk_p10name"]={"p20":"the 20th percentile","p25":"the 25th percentile"}[lo]
    if not g("p25"): raise SystemExit("no p25 "+soc)
    row("uk-ashe",f"United Kingdom, ASHE 2025 Table 14, SOC 2020 {soc} {title}, full-time employee jobs ({r['jobs_k']} thousand): gross annual pay, {lo.upper()} {f(g(lo))}, P25 {f(g('p25'))}, median {f(g('median'))}"+(f", P75 {f(g('p75'))}" if g('p75') else ""),f"{g('median'):.0f}","GBP a year","ONS-ASHE-T14")
    pct("uk",f"{pre}:uk-ashe",(g(lo),g("p25"),g("median")),2025,"ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv \\| data/derived/PAY_DATA.md".replace("\\|","|"),24784.5)
def us(soc,title,p10,p25,p50,p75,p90):
    """National wage percentiles. us_up = True in a config reads them one step higher (P25, half-way, median, P75), as `uk` does by
    hand for the planner and the tanker driver: a post reached from another trade, or one with a certificate on top (notes, Stint 12)."""
    row("us-oes",f"United States, wages of {title} (SOC {soc}), May 2025: P10 {f(p10)}, P25 {f(p25)}, median {f(p50)}, P75 {f(p75)}, P90 {f(p90)}",f"{p50}","USD a year","ONET-W")
    s=f"O*NET OnLine (US Department of Labor), local wages, {soc}, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/{c.get('us_url',soc)}.00"
    if not c.get("us_up"): pct("us",f"{pre}:us-oes",(p10,p25,p50),2025,"ONET-W",s); return
    for p,x,h in zip(P,(p25,int(round((p25+p50)/2,-1)),p50,p75),("the 25th percentile","half-way from the 25th percentile to the median","the median","the 75th percentile")):
        row(f"us-est-{p}",f"Estimate, United States, {p.replace('-','--')} years: {h} of the full-time pay of the occupation ({pre}:us-oes), one step above the usual reading; {c['us_up']}",f"{x}","USD a year","ONET-W")
        cell("us",p,x,x,"year","",2025,"E",f"{pre}:us-est-{p} {pre}:us-oes",c.get("us_note","") if p=="0" else "",h)
    src["ONET-W"]=s
for k in c["order"]:
    v=c[k]
    if isinstance(v,tuple) and v[0]=="none": out.append([k,"none","","","","","","","",v[1],"",""]); continue
    if k=="fr" and not isinstance(v,list): fr(*v)
    elif k=="uk" and not isinstance(v,list): ashe(*v)
    elif k=="us" and isinstance(v,tuple): us(*v)
    else:
        for p,x in zip(P,v): cell(k,p,*x)
for r in c.get("rows",[]): row(*r)
src.update(c.get("src",{}))
with open(os.path.join(ROOT,f"data/pay/{slug}.csv"),"w",newline="") as h:
    w=csv.writer(h,lineterminator="\n"); w.writerow("cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method".split(",")); w.writerows(out)
for k,a,b in c["S"]: src[k]=f"{a} | {b}"
for r in c["R"]:
    if isinstance(r,str): r=[x.strip() for x in r.split(" | ")]
    row(*r)
S="\n".join(f"| {k} | {v} |" for k,v in src.items()); R="\n".join(rows)
open(os.path.join(ROOT,f"sources/ledger/{slug}.md"),"w").write(f"""# Ledger --- {c["title"]} (prefix `{pre}`), Book 2, written {D}

{c["intro"].strip()}

## Sources

| key | source | URL |
|---|---|---|
{S}

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
{R}
""")
bad=[r for r in rows if len(r.split(" | "))!=6]
if bad: print("BAD CELLS",bad)
print(len(rows),"rows",len(src),"sources")
