# Shared parts of the pay configs of Book 2 (exec'd by each cfg): sources that come back, and the cells of the
# countries whose scale is the same for many trades. Read by mkpay.py through each config.
L="sources/ledger/study-industrial-pay.md"
SRC={
"IP-NL-MT":("FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`)",L),
"IP-BR-IMB":("IMBEL, pay table of April 2026 (as read for `indpay`)",L),
"IP-IN-BEML":("BEML, operators on tenure basis, notice of 2026 (as read for `indpay`)",L),
"IP-IN-ASI":("Annual Survey of Industries 2024--25 (as read for `indpay`)",L),
"IP-ES-QUIG":("XXI Convenio general de la industria química, group definitions (as read for `indpay`)",L),
"IP-ES-MET":("Madrid metal agreement, tables 2026 (as read for `indpay`)",L),
"IP-PT-ANI":("Portugal, electrical and electronic goods agreement, 2026 (as read for `indpay`)",L),
"ES-EES-OCC":("INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv","data/derived/PAY_DATA.md"),
"NL-CBS-86355":("CBS table 86355NED, hourly pay by occupation 2025, via data/derived/nl_cbs_86355.csv","data/derived/PAY_DATA.md"),
"UK-ASHE-T14":("ONS, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
}
P4=("0","2-3","5","10")
def SS(*keys): return [(k,)+SRC[k] for k in keys]
def nl_mt(g,vals,placing,group):
    """Dutch metal agreement: g letter, vals (0, 2, 3, 5, 7 years)."""
    a,b,c3,d,e=vals; ids=f"indpay:nl-mt-{g} {placing}"
    n=f"Metal and engineering agreement, March 2026, group {g.upper()}, a step a year to the seventh, placing assumed; 8\\,\\% holiday allowance and 14\\,\\% for shift work on top."
    return [(a,a,"month",12,2026,"A",ids,n,group),(b,c3,"month",12,2026,"A",ids,"",group),(d,d,"month",12,2026,"A",ids,"",group),(e,e,"month",12,2026,"A",ids,"",group+", top step")]
def id_min(note="The Jakarta minimum wage of 2026 at entry; industrial districts set their own."):
    return [(x,x,"month",12,2026,"E",f"indpay:id-est-{p} minw:id-ump","" if i else note,"the Jakarta minimum wage times the seniority steps of the civil service") for i,(p,x) in enumerate(zip(P4,(5730000,5910000,6100000,6690000)))]
def in_asi(note="Mean wage per factory worker of the Annual Survey of Industries 2024--25, taken as the pay after five years."):
    return [(x,x,"year","",2024,"E",f"indpay:in-est-{p} indpay:in-asi","" if i else note,"the survey mean moved by 3\\,\\% a year of service") for i,(p,x) in enumerate(zip(P4,(196700,211800,228000,264400)))]
SA={"a":(3000,3250,3375,3625,4250),"b":(3560,3890,4055,4385,5210),"c":(4280,4690,4895,5305,6330),"d":(5150,5640,5885,6375,7600)}
def sa_w(cl,who):
    v=SA[cl]; ids=f"indpay:sa-{cl} indpay:sa-def"
    n=f"Basic pay of a Saudi government wage earner of class {cl.upper()} ({who}), one step a year, a scale for Saudi nationals only; other nationals are paid by contract."
    return [(v[0],v[0],"month",12,2026,"S",ids,n,""),(v[1],v[2],"month",12,2026,"S",ids,"",""),(v[3],v[3],"month",12,2026,"S",ids,"",""),(v[4],v[4],"month",12,2026,"S",ids,"","")]
def br_range(pre,lo,hi,idlo,idhi,note,rows):
    """Entry range from two published rows, then 3 % a grade every five years; appends the two estimate rows."""
    q="indpay:br-imb-step"; base=f"{idlo} {idhi}"; out=[]
    for i,(p,k) in enumerate(zip(P4,(1,1,1.03,1.0609))):
        a,b=round(lo*k,2),round(hi*k,2)
        if i<2: out.append((a,b,"month",13,2026,"S",base+(f" {q}" if i else "")+" elec:br-13",note if not i else "",""))
        else:
            out.append((a,b,"month",13,2026,"E",f"{pre}:br-est-{p} {base} {q}","",f"the entry range raised by {'one grade' if p=='5' else 'two grades'} of 3\\,\\%"))
            rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the entry range ({idlo}, {idhi}) times {'one grade' if p=='5' else 'two grades'} of 3 % ({q}): {lo:,.2f} x {k}; {hi:,.2f} x {k} | {a:.2f}--{b:.2f} | BRL a month | IP-BR-IMB")
    return out

SRC.update({
"IP-PT-INCM":("INCM company agreement, pay table 2025 (as read for `indpay`)",L),
"IP-PT-INCM24":("INCM company agreement, careers 2024 (as read for `indpay`)",L),
"IP-IN-SPM":("SPMCIL, Currency Note Press, advertisement of April 2026 (as read for `indpay`)",L),
"IP-ID-JT":("Central Java, district and sector minimum wages 2026 (as read for `indpay`)",L),
})
def rng(i): return i.replace("-","--")
def id_sector(pre,rows,lo,hi,idlo,idhi,note):
    """Indonesia: entry = legal minimum(s) of the industry or its district (S), later points x seniority (E); src key IP-ID-JT."""
    out=[]
    for p,k in zip(P4,(1,1.0315,1.0640,1.1677)):
        a,b=round(lo*k,-3 if k>1 else 0),round(hi*k,-3 if k>1 else 0)
        if p=="0": out.append((lo,hi,"month",12,2026,"S",f"{idlo} {idhi}" if idlo!=idhi else idlo,note,""))
        else:
            rows.append(f"id-est-{p} | Estimate, Indonesia, {rng(p)} years: the legal minimum at entry ({idlo}, {idhi}) times the seniority factor {k} (indpay:id-sen) | {a:.0f}--{b:.0f} | IDR a month | IP-ID-JT")
            out.append((a,b,"month",12,2026,"E",f"{pre}:id-est-{p} {idlo} indpay:id-sen","","the legal minimum of the industry's districts times the seniority steps of the civil service"))
    return out
def grow3(pre,rows,cc,base,ids,name,cur,key,per=("month",12,2026),note="",kind0="S",how="the first step raised by the yearly increment of 3\\,\\%"):
    """Entry from a published first step, then 3 % a year (E)."""
    out=[]
    for p,k in zip(P4,(0,2.5,5,10)):
        v=round(base*1.03**k,-1) if k else base
        if not k: out.append((v,v)+per+(kind0,ids,note,""))
        else:
            rows.append(f"{cc}-est-{p} | Estimate, {name}, {rng(p)} years: the first step ({ids}) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): {base:,.0f} x 1.03^{k} | {v:.0f} | {cur} | {key}")
            out.append((v,v)+per+("E",f"{pre}:{cc}-est-{p} {ids} indpay:in-bhel","",how))
    return out

SRC.update({
"IP-NL-MITT":("Fashion, interior, carpet and textile agreement 2025--2026 (as read for `indpay`)",L),
"IP-ES-TEXB":("Textile and clothing agreement 2024--2026 (as read for `indpay`)",L),
"IP-PT-FES":("FESETE, agreements of 2026 (as read for `indpay`)",L),
"IP-BR-SCT":("SINTEX conventions 2026 (as read for `indpay`)",L),
})
MITT={2:(15.27,15.63,.0070),3:(15.37,16.15,.0131),4:(15.61,16.98,.0183),5:(16.23,18.15,.0205),6:(16.98,19.84,.0250),7:(17.95,22.23,.0309)}
def mitt(g,n):
    lo,hi,st=MITT[g]; return round(min(hi,lo*(1+n*st)),2)
def nl_mitt(ga,gb,ids,note,grp):
    """Dutch textile agreement: from group ga (low) to group gb (high), a step a year, 38 hours x 52 weeks."""
    out=[]
    for i,(p,n) in enumerate(zip(P4,((0,0),(2,3),(5,5),(10,10)))):
        a,b=mitt(ga,n[0]),mitt(gb,n[1]); out.append((a,b,"hour",1976,2026,"A",ids,note if not i else "",grp))
    return out
def es_tex(months,pna,ids,note,levels):
    """Spanish textile agreement: monthly bases at the four points x 14 x (1+6 %+pna), +3 % per five years; legal minimum 17,094."""
    out=[]
    for i,(p,m,s5,lv) in enumerate(zip(P4,months,(1,1,1.03,1.06),levels)):
        a,b=[round(max(17094,x*14*(1.06+pna)*s5),0) for x in m]
        out.append((a,b,"year","",2026,"A",ids,note if not i else "",lv))
    return out
def br_floor(pre,rows,first,later,idr,note,key="IP-BR-SCT",who="floor after 90 days"):
    """Brazil: floor on hiring and after 90 days (A), then 3 % a grade every five years (E)."""
    ids=f"{idr} elec:br-13"; q="indpay:br-imb-step"
    out=[(first,later,"month",13,2026,"A",ids,note,""),(later,later,"month",13,2026,"A",ids,"",who)]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        v=round(later*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the {who} ({idr}) times {t} of 3 % ({q}): {later:,.2f} x {k} | {v:.2f} | BRL a month | {key}")
        out.append((v,v,"month",13,2026,"E",f"{pre}:br-est-{p} {ids} {q}","",f"the {who} raised by {t} of 3\\,\\%"))
    return out

SRC.update({"IP-PT-AVE":("Aveiro trade and services agreement, tables 2026 (as read for `indpay`)",L),
"IP-IN-7CPC":("7th CPC pay matrix (as read for `indpay`)",L),"IP-IN-PIB-DA":("Dearness allowance from July 2026 (as read for `indpay`)",L)})
IL={1:(18000,19100,19700,20900,24200),2:(19900,21100,21700,23100,26800),3:(21700,23100,23800,25200,29300),4:(25500,27100,27900,29600,34300)}
def in_matrix(lv,ids,note):
    """India, central government post: pay-matrix cells with the 63 % dearness allowance, a year (S)."""
    v=IL[lv]; i=f"indpay:in-l{lv} indpay:in-da {ids}"; f=lambda x: round(x*1.63*12,0)
    b="basic pay x dearness allowance"
    return [(f(v[0]),f(v[0]),"year","",2026,"S",i,note,b),(f(v[1]),f(v[2]),"year","",2026,"S",i,"",b),(f(v[3]),f(v[3]),"year","",2026,"S",i,"",b),(f(v[4]),f(v[4]),"year","",2026,"S",i,"",b)]
def pt_ave(ids,note):
    """Portugal, Aveiro trade and services agreement: third, second, first class; smallest to large firms."""
    i="indpay:pt-ave elec:pt-14 "+ids; T=((981.64,1071.67,"third class"),(1073.01,1167.65,"second class"),(1114.98,1211.59,"first class"),(1114.98,1211.59,"first class"))
    return [(a,b,"month",14,2026,"A",i.strip(),note if not k else "",g) for k,(a,b,g) in enumerate(T)]
SRC.update({"IP-BR-SINR":("Clothing convention of Fortaleza 2026/2027 (as read for `indpay`)",L)})

SRC.update({"IP-NL-IBM":("Interior-fitting and furniture agreement 2026--2028 (as read for `indpay`)",L),
"IP-ES-RIOJA":("La Rioja wood industries agreement 2024--2027 (as read for `indpay`)",L),
"IP-ES-MUR":("Murcia carpentry, cabinetmaking and upholstery agreement 2026--2027 (as read for `indpay`)",L),
"IP-PT-CCT37":("Construction agreement, BTE 37/2026 (as read for `indpay`)",L),
"IP-BR-CHAP":("Chapecó pay notice, January 2026 (as read for `indpay`)",L)})
IBM={"b":(2524,2610,2696,2783,2869),"c":(2564,2645,2727,2808,2889,2971),"d":(2677,2762,2848,2933,3019,3104),"e":(2807,2895,2983,3071,3159,3247,3335),"f":(3005,3104,3203,3302,3401,3500,3599)}
def nl_ibm(cells,ids,note):
    """Dutch furniture agreement: cells = four (group, first step, last step), steps counted from 1."""
    out=[]
    for i,(g,a,b) in enumerate(cells):
        out.append((IBM[g][a-1],IBM[g][b-1],"month",12,2026,"A",f"indpay:nl-ibm-{g} indpay:nl-ibm-posts indpay:nl-ibm-extra {ids}",note if not i else "",f"group {g.upper()}"))
    return out
def es_wood(tab,cells,ids,note):
    """Spanish wood agreements: tab 'rio' or 'mur', cells = four (low group, high group)."""
    T={"rio":{"III":25702.45,"IV":25239.20,"V":24049.20,"VI":23407.45,"VII":22718.95},"mur":{"III":22578.08,"IV":20587.03,"V":19746.14,"VI":18458.98,"VII":18342.14}}[tab]
    return [(T[a],T[b],"year","",2026,"A",f"indpay:es-mad-{tab} {ids}",note if not i else "",f"group {a}" if a==b else f"groups {a}--{b}") for i,(a,b) in enumerate(cells)]
def br_post(pre,rows,helper,post,idr,note,who):
    """Brazil: helper's floor to the craftsman's floor at entry (A), craftsman's floor (A), then 3 % a grade (E)."""
    ids=f"{idr} elec:br-13"; q="indpay:br-imb-step"
    out=[(helper,post,"month",13,2026,"A",ids,note,""),(post,post,"month",13,2026,"A",ids,"",f"floor of {who}")]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        v=round(post*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the floor of {who} ({idr}) times {t} of 3 % ({q}): {post:,.2f} x {k} | {v:.2f} | BRL a month | IP-BR-CHAP")
        out.append((v,v,"month",13,2026,"E",f"{pre}:br-est-{p} {ids} {q}","",f"the floor of {who} raised by {t} of 3\\,\\%"))
    return out
SRC.update({"IP-BR-SIMOV":("Paraná furniture convention 2026/2027 (as read for `indpay`)",L),"IP-IN-VITM":("VITM advertisement 10-2025 (as read for `indpay`)",L)})
def br_pr(pre,rows,note,who="a level II professional"):
    """Brazil, Paraná furniture industry: helper--level I (A), level II (A), then 3 % a grade (E)."""
    ids="indpay:br-pr-mov elec:br-13"; q="indpay:br-imb-step"
    out=[(2285.80,2631.20,"month",13,2026,"A",ids,note,"floors of a helper and of a level I professional"),(2631.20,2974.40,"month",13,2026,"A",ids,"","floors of levels I and II")]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        v=round(2974.40*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the floor of {who} (indpay:br-pr-mov) times {t} of 3 % ({q}): 2,974.40 x {k} | {v:.2f} | BRL a month | IP-BR-SIMOV")
        out.append((v,v,"month",13,2026,"E",f"{pre}:br-est-{p} {ids} {q}","",f"the floor of {who} raised by {t} of 3\\,\\%"))
    return out
def pt_cct(cells,ids,note):
    """Portugal, construction agreement, wood trades from 31 July 2026: cells = four (low, high, label)."""
    return [(a,b,"month",14,2026,"A",f"indpay:pt-mad elec:pt-14 {ids}",note if not i else "",g) for i,(a,b,g) in enumerate(cells)]
SRC.update({"IP-NL-KRLI":("Plastics, rubber and glue industry agreement 2026--2028 (as read for `indpay`)",L),
"IP-ES-QUI":("Chemical industry agreement, tables 2026 (as read for `indpay`)",L),
"IP-PT-QUI":("Chemical industry agreement 2026 (as read for `indpay`)",L),
"IP-BR-FET":("Notice on the plastics convention of Chapecó 2026/2027 (as read for `indpay`)",L)})
SRC.update({"IP-IN-HAL":("HAL Nashik, operators on tenure basis, December 2025 (as read for `indpay`)",L),
"IP-FR-MET":("Metalworking agreement, minimum pay 2026 (as read for `indpay`)",L),"IP-PT-MET":("Madeira metal agreement 2026 (as read for `indpay`)",L)})

SRC.update({k:(n+" (as read for `indpay`)",L) for k,n in {"IP-PT-AIM":"Portugal, metalworking agreement, pay table 2026","IP-PT-AIM10":"Portugal, metalworking agreement, posts and grades, 2010",
"IP-BR-NUC":"Nuclep, pay table 2025/2026","IP-BR-NUCP":"Nuclep, plan of posts, careers and pay","IP-US-FWS":"Federal wage schedule, Norfolk area, November 2025","IP-US-USC":"Title 5 of the US Code, section 5343","IP-UK-NAECI":"NAECI communiqué 02(26), rates of 2026","IP-IN-BHEL":"BHEL, pay scales"}.items()})
AIM={3:1128,4:1034,5:1020,6:985,7:970,8:955,9:945,10:935,11:925}
def pt_aim(cells,ids,note="Agreement of the metalworking industry, April 2026, by the grades of the post; the years are assumed; 14 payments."):
    """cells = four (low grade number for low pay, grade for high pay)."""
    return [(AIM[a],AIM[b],"month",14,2026,"A",f"indpay:pt-aim indpay:pt-aim-posts elec:pt-14 {ids}".strip(),note if not i else "",f"grade {a}" if a==b else f"grades {a} to {b}") for i,(a,b) in enumerate(cells)]
NUC={"A":(2033.31,2714.70),"B":(2465.41,3291.64),"C":(2989.29,3991.15),"D":(3624.53,4839.22),"E":(4394.76,5867.57),"F":(5328.66,7114.46),"G":(6461.02,8626.28),"H":(7833.99,10459.39),"I":(9498.75,9498.75)}
def br_nuc(cells=("A","EF","G","HI"),ids="",note="Pay table of the federal company Nuclep, October 2025, first level of the category open after that many years of experience; 13 payments."):
    return [(NUC[c[0]][0],NUC[c[-1]][0],"month",13,2025,"S",f"indpay:br-nuc indpay:br-nuc-exp indpay:br-nuc-posts elec:br-13 {ids}".strip(),note if not i else "","category "+c if len(c)==1 else f"categories {c[0]} and {c[1]}") for i,c in enumerate(cells)]
WG={5:(22.63,23.57,24.51,25.46,26.40),6:(24.52,25.54,26.56,27.58,28.61),7:(26.40,27.51,28.61,29.70,30.82),8:(28.31,29.48,30.66,31.85,33.02),9:(30.19,31.45,32.70,33.96,35.22),10:(32.07,33.41,34.75,36.08,37.41),11:(33.97,35.39,36.79,38.21,39.63),13:(37.74,39.32,40.89,42.46,44.03)}
def us_fws(cells,ids,note="Federal wage schedule for the Norfolk area, Virginia, November 2025, 40 hours a week; the grades for the first years are assumed."):
    """cells = four ((grade,step),(grade,step))."""
    out=[]
    for i,((g,s),(h,t)) in enumerate(cells):
        lab=f"grade {g}, step {s}" if (g,s)==(h,t) else (f"grade {g}, steps {s} to {t}" if g==h else f"grade {g}, step {s} to grade {h}, step {t}")
        out.append((WG[g][s-1],WG[h][t-1],"hour",2080,2026,"S",f"indpay:us-fws-nor indpay:us-fws-step {ids}",note if not i else "",lab))
    return out
def in_psu(ids="",note="Two public engineering companies, BEML (contract posts) and BHEL (artisans), basic pay with 59.1\\,\\% dearness allowance, 3\\,\\% more a year; private workshops pay less than this."):
    i="indpay:in-psu indpay:in-beml indpay:in-bhel indpay:in-ida "+ids
    return [(26888,46935,"month",12,2026,"S",i.strip(),note,"first steps of the two scales"),(28525,51287,"month",12,2026,"S",i.strip(),"","the two scales"),(54410,54410,"month",12,2026,"S",i.strip(),"","BHEL scale"),(63076,63076,"month",12,2026,"S",i.strip(),"","BHEL scale")]
NAE={1:(14.59,13.07),2:(16.73,15.00),3:(19.02,17.00),4:(22.50,19.90),5:(23.45,20.91),6:(24.43,21.85)}
def uk_naeci(cells,ids,note="National agreement of the engineering construction industry, May 2026, 38 hours a week, from the guaranteed rate to that of large sites; the grades for the first years are assumed."):
    """cells = four (grade low, grade high)."""
    return [(NAE[a][1],NAE[b][0],"hour",1976,2026,"A",f"indpay:uk-naeci {ids}".strip(),note if not i else "",f"grade {a}" if a==b else f"grades {a} to {b}") for i,(a,b) in enumerate(cells)]
def es_met(cells,ids,note="Metal agreement of the Madrid region, tables of 2026, yearly pay; the groups for the years are assumed."):
    T={1:35378.96,2:29689.98,3:26768.79,4:23930.65,5:22263.68,6:22030.78,7:20687.47}
    return [(T[a],T[b],"year","",2026,"A",f"indpay:es-met-g4 gaseng:es-met-map {ids}",note if not i else "",f"group {a}" if a==b else f"groups {a} to {b}") for i,(a,b) in enumerate(cells)]
def fr_met(cells,ids,note="National metalworking agreement, yearly minimum of 2026 for 35 hours a week; the classes are assumed."):
    T={1:21980,2:22100,3:22710,4:23620,5:24510,6:25780,7:26680,8:28700,9:30760}
    return [(max(22768.20,T[a]),max(22768.20,T[b]),"year","",2026,"A",f"indpay:fr-met-1 indpay:fr-met-5 minw:fr-smic {ids}",note if not i else "",f"class {a}" if a==b else f"classes {a} to {b}") for i,(a,b) in enumerate(cells)]
SRC["IP-UK-BESA"]=("BESA and Unite, operative wage settlement 2025--2028 (as read for `indpay`)",L)
SRC["IP-UK-NAECIB"]=("National Agreement for the Engineering Construction Industry 2024--2025 (as read for `indpay`)",L)
SRC["IR-NL-CONS"]=("SBB, Allround constructiewerker (as read for `indrt`)","sources/ledger/study-industrial-routes.md")
# --- stint 5 ---
SRC["ID-BTM"]=("Governor of the Riau Islands, decree on the Batam minimum wage 2026 (as read for `chipfab`)","sources/ledger/semiconductor-fabrication-technician.md")
SRC["IP-US-HAN"]=("Hanford Site Stabilization Agreement, Appendix A, wage rates of 2026 (as read for `indpay`)",L)
def in_bhel(ids="",note="Artisan scale of the public company BHEL, basic pay with 59.1\\,\\% dearness allowance, 3\\,\\% more a year; private workshops pay less than this."):
    i="indpay:in-psu indpay:in-bhel indpay:in-ida "+ids
    return [(x,x,"month",12,2026,"S",i.strip(),"" if k else note,"BHEL artisan scale") for k,x in enumerate((46935,51287,54410,63076))]
def id_btm(note="The Batam minimum wage of 2026 at entry."):
    return [(x,x,"month",12,2026,"E",f"chipfab:id-est-{p} chipfab:id-btm","" if i else note,"the Batam minimum wage times the seniority steps of the civil service") for i,(p,x) in enumerate(zip(P4,(5360000,5530000,5700000,6260000)))]

SRC["IP-BR-INB"]=("INB, public competition of 2026, notice and pay (as read for `indpay`)",L)
SRC["US-OPM-RUS26"]=("Office of Personnel Management, General Schedule 2026, Rest of U.S. (as read for `hca`, `bmls`, `diet`)","https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/salary-tables/26Tables/html/RUS.aspx")
SRC["ID-BKN-PP5"]=("Government Regulation 5 of 2024, civil-service basic pay (as read for `scipay`)","sources/ledger/lab-pay.md")
def br_inb(pre,rows,post,note=None):
    """Brazil: basic pay of a technician of INB (S), then 3 % a grade every five years (E)."""
    ids="indpay:br-inb elec:br-13"; q="indpay:br-imb-step"
    note=note or f"Basic pay of {post} at INB, the federal maker of nuclear fuel, notice of 2026; 13 payments."
    out=[(3452,3452,"month",13,2026,"S",ids,note,""),(3452,3452,"month",13,2026,"S",ids,"","")]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        v=round(3452*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the basic pay at INB (indpay:br-inb) times {t} of 3 % ({q}): 3,452 x {k} | {v:.2f} | BRL a month | IP-BR-INB")
        out.append((v,v,"month",13,2026,"E",f"{pre}:br-est-{p} {ids} {q}","",f"the first pay raised by {t} of 3\\,\\%"))
    return out

SRC["IP-ES-ING24"]=("Spain, pay tables 2024 of the agreement of engineering and inspection companies (as read for `indpay`)",L)
SRC["IP-US-PNSY"]=("USAJOBS, Portsmouth Naval Shipyard, WG-3705-08 (as read for `indpay`)",L)
ING={3:21519.36,4:19936.66,5:18079.14,6:17094,7:17094}
def es_ing(cells,ids,note="Agreement of engineering, inspection and quality control companies, tables of 2024, the latest found; the minimum wage of 2026 where it is higher; the levels for the years are assumed."):
    """cells = four (level low, level high)."""
    out=[]
    for i,(a,b) in enumerate(cells):
        out.append((ING[a],ING[b],"year","",2026,"A",f"indpay:es-ing indpay:es-ing-cl minw:es-smi {ids}".strip(),note if not i else "",(f"level {a}" if a==b else f"levels {a} to {b}")+(", at the minimum wage" if a>5 else "")))
    return out
# --- stint 8: vehicles and machines ---
V="sources/ledger/study-vehicles.md"
for _k,_t in {"VH-NL-MVT":"FNV, agreement of the car and two-wheeler trade","VH-ES-NAV":"Navarra vehicle workshops agreement","VH-PT-ANT":"Portuguese road haulage agreement 2026","VH-PT-POR":"Porto traders' agreement 2026","VH-IN-PY":"Puducherry minimum wages, automobile workshops","VH-BR-SMA":"São Miguel do Araguaia, notice of 2026","VH-ID-JT":"Central Java, minimum wages 2026","VH-ID-BAN":"Banten, sectoral minimum wages 2026"}.items(): SRC[_k]=(_t+" (as read for `veh`)",V)
MVT={"B":(2728,2795,2842,2880,2915),"C":(2817,2855,2890,2924,2956),"D":(2864,2908,2948,2988,3023,3057),"E":(2937,3000,3061,3119,3174,3228,3279),"F":(3059,3129,3194,3258,3318,3373,3426,3476),"G":(3260,3331,3396,3459,3516,3572,3624,3672),"H":(3488,3564,3636,3704,3768,3828,3885,3937,3987)}
def nl_mvt(gs,ids="",note="Agreement of the car and two-wheeler trade, table of February 2026, 38 hours a week, with 8\\,\\% holiday pay; the groups for the years are assumed."):
    """gs = four groups (letters; two letters = a range), read at 0, 2--3, 5, 10 years in the job"""
    out=[]
    y=((0,0),(2,3),(5,5),(10,10))
    for i,g in enumerate(gs):
        a,b=MVT[g[0]],MVT[g[-1]]; p,q=y[i]
        lo=a[min(p,len(a)-1)]; hi=b[min(q,len(b)-1)]
        lab=("group "+g if len(g)==1 else f"groups {g[0]} to {g[-1]}")+{0:", start",1:", after 2 and 3 years",2:", after 5 years",3:", last step"}[i]
        out.append((round(lo*12.96),round(hi*12.96),"year","",2026,"A",f"veh:nl-tab veh:nl-hol veh:nl-fam {ids}".strip(),note if not i else "",lab))
    return out
NAV={"s":26424.86,"3":26854.24,"2":27577.06,"1":28981.68}
def es_nav(cells="s321",diag=False,note="Agreement of the vehicle workshops of Navarra, tables of 2025, 1,720 hours a year; the classes for the years are assumed; other provinces have agreements of their own."):
    N={"s":"specialist","3":"third-class craftsman","2":"second-class craftsman","1":"first-class craftsman"}
    out=[(NAV[c],NAV[c],"year","",2025,"A","veh:es-nav veh:es-hours",note if not i else "",N[c]) for i,c in enumerate(cells)]
    if diag:
        x=out[-1]; out[-1]=(x[0],round(x[1]+704.90,2),"year","",2025,"A","veh:es-nav veh:es-diag","",N[cells[-1]]+", without and with the diagnosis supplement")
    return out
def pt_ant(cells,note="Road haulage agreement, workshop posts, table of March 2026; the levels for the years are assumed; 14 payments."):
    """cells = four (low, high, label)"""
    return [(a,b,"month",14,2026,"A","veh:pt-ant elec:pt-14",note if not i else "",l) for i,(a,b,l) in enumerate(cells)]
def in_py(pre,rows,first,later,l1,l2,note="Legal minimum of 2024 for the automobile workshops of Puducherry, before a cost-of-living allowance that is not counted."):
    """legal minimum by post at 0 and 2--3 years (S), then 3 % a year (E)"""
    out=[(first,first,"month",12,2024,"S","veh:in-py",note,l1),(later,later,"month",12,2024,"S","veh:in-py","",l2)]
    for p,k,n in (("5",1.0609,2),("10",1.2299,7)):
        v=round(later*k)
        rows.append(f"in-est-{p} | Estimate, India, {p} years: the legal minimum of the post in Puducherry (veh:in-py) with {n} yearly increments of 3 % (indpay:in-psu, public companies): {later:,} x {k} | {v} | INR a month | VH-IN-PY")
        out.append((v,v,"month",12,2024,"E",f"{pre}:in-est-{p} veh:in-py indpay:in-psu","",f"the same minimum raised by 3\\,\\% a year from the third year"))
    return out
def br_sma(pre,rows,v,who):
    """Brazil: basic pay in the town's notice (S), then 3 % a grade every five years (E)."""
    ids="veh:br-sma elec:br-13"; q="indpay:br-imb-step"
    out=[(v,v,"month",13,2026,"S",ids,f"Basic pay of {who} for a town in Goiás, notice of 2026, 40 hours a week; 13 payments.",""),(v,v,"month",13,2026,"S",ids,"","")]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        x=round(v*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the basic pay of the town (veh:br-sma) times {t} of 3 % ({q}, a public body): {v:,} x {k} | {x:.2f} | BRL a month | VH-BR-SMA")
        out.append((x,x,"month",13,2026,"E",f"{pre}:br-est-{p} {ids} {q}","",f"the first pay raised by {t} of 3\\,\\%"))
    return out
def id_veh(pre,rows,v,ids,note,key="VH-ID-JT"):
    n=len(rows); out=id_sector(pre,rows,v,v,ids,ids,note)
    rows[n:]=[r.replace("IP-ID-JT",key) for r in rows[n:]]
    return out
def uk_ncs(pre,rows,hours,top,key,ids,floor=None,note=None):
    """UK: legal minimum for the hours of the careers service -> its figure for experienced workers. ids = (pay row, hours row)."""
    hours=37.5  # one full-time year for the whole book (indpay:uk-floor), whatever the week of the careers service; 2026-12-23
    base=round(12.71*hours*52,-1); out=[]
    pay,hr=ids
    for p,k,t in (("0",0,f"legal minimum of 12.71 an hour for {hours} hours a week"),("2-3",.25,"a quarter of the way from the first to the last step"),("5",.5,"half-way from the first to the last step")):
        v=round(base+k*(top-base),-1)
        how=f"12.71 (minw:uk-nlw) x {hours} hours (the full-time year of this book, indpay:uk-floor) x 52 weeks" if p=="0" else f"{base:,.0f} + {k} x ({top:,} - {base:,.0f})"
        rows.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: {how}, rounded; {top:,} is the figure of the careers service for experienced workers ({pay}) | {v:.0f} | GBP a year | {key}")
        out.append((v,v,"year","",2026,"E",f"{pre}:uk-est-{p} {pay} {hr} minw:uk-nlw",(note or f"From the legal minimum of 2026 for {hours} hours a week to the figure of the careers service for experienced workers; its figure for starters is below that minimum and is not used.") if p=="0" else "",t))
    out.append((top,top,"year","",2026,"G",pay,"","the careers service, experienced"))
    return out
SRC["VH-PT-CON"]=("Portuguese construction agreement 2026, metal trades (as read for `veh`)",V)
SRC["IP-BR-PR2"]=("Paraná, regional minimum 2026 (as read for `indpay`)",L)
def br_prs(pre,rows,v,ids,note):
    """Brazil: regional minimum of Paraná (S), then 3 % a grade every five years (E)."""
    i=f"{ids} elec:br-13"; q="indpay:br-imb-step"
    out=[(v,v,"month",13,2026,"S",i,note,""),(v,v,"month",13,2026,"S",i,"","")]
    for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
        x=round(v*k,2)
        rows.append(f"br-est-{p} | Estimate, Brazil, {p} years: the regional minimum ({ids}) times {t} of 3 % ({q}, a public body): {v:,} x {k} | {x:.2f} | BRL a month | IP-BR-PR2")
        out.append((x,x,"month",13,2026,"E",f"{pre}:br-est-{p} {i} {q}","",f"the regional minimum raised by {t} of 3\\,\\%"))
    return out
SRC["VH-UK-ISO"]=("Health and Safety Executive, 2-pack isocyanate paints (as read for `veh`)",V)
SRC["VH-UK-TYR"]=("Health and Safety Executive, Tyre removal, replacement and inflation (as read for `veh`)",V)
SRC["VH-UK-WHL"]=("Health and Safety Executive, Multipiece vehicle wheel with pneumatic tyres (as read for `veh`)",V)
SRC["INSEE-BTS2023"]=("INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv","data/derived/PAY_DATA.md")
def fr_smu(pre,rows,unit,label,note=None):
    """France: legal minimum at entry (S), then the median band of an INSEE unit by age (E); needs INSEE-BTS2023 in SS()"""
    import csv,re
    B={}
    for r in csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"../../../../data/derived/fr_insee_bts2023.csv"))):
        if r and r[0]==unit and "à" in r[-1]:
            a=[int(x.replace(" ","").replace("\u202f","").replace("\xa0","")) for x in re.findall(r"\d[\d \u202f\xa0]*",r[-1])]; B[r[2]]=a[:2]; name=r[1]
    rows.append(f"fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE {unit} {name}, full-time jobs held all year, median band of gross annual pay by age: 23-26 {B['27'][0]:,} to {B['27'][1]:,}; 27-30 {B['31'][0]:,} to {B['31'][1]:,} | bands | EUR a year | INSEE-BTS2023")
    out=[(22768.20,22768.20,"year","",2026,"S","minw:fr-smic",note or f"The legal minimum at entry, then a survey of all {label} of 2023, by age.","the legal minimum")]
    for p,k,t in (("2-3","27","23--26"),("5","27","23--26"),("10","31","27--30")):
        lo,hi=B[k]; assert lo>=20000
        rows.append(f"fr-est-{p} | Estimate, France, {p.replace('-','--')} years: the median band of {label} aged {t} ({pre}:fr-bts), work taken to start at about 20 | {lo}--{hi} | EUR a year | INSEE-BTS2023")
        out.append((lo,hi,"year","",2023,"E",f"{pre}:fr-est-{p} {pre}:fr-bts","",f"INSEE 2023, unit {unit}, median band of ages {t}"))
    return out
SRC["VH-FR-SAL"]=("Convention collective nationale des services de l'automobile, avenant no. 113 of 21 October 2026 (as read for `veh`)",V)
SRC["VH-FR-RNQ"]=("ANFA, RNQSA, first half of 2026 (as read for `veh`)",V)
SRC["VH-FR-SDLM"]=("Agreement for farm, building and handling machinery (SDLM), amendment no. 16, March 2026 (as read for `veh`)",V)
FRS={1:1899,2:1917,3:1936,4:1950,5:1967,6:2005,7:2035,8:2082,9:2144,10:2191,11:2245,12:2293}
def fr_sav(steps,ids="",note="Agreement of the car, motorcycle and bicycle trade, minimum pay by step for 35 hours a week, signed in October 2026; many firms pay more; the steps for the years are assumed."):
    """steps = four (low, high) steps of the workers' ladder"""
    return [(FRS[a],FRS[b],"month",12,2026,"A",f"veh:fr-sal veh:fr-rnq {ids}".strip(),note if not i else "",f"step {a}" if a==b else f"steps {a} to {b}") for i,(a,b) in enumerate(steps)]
SDL={"A30":1907.42,"A40":1936.01,"A50":1965.04,"A60":2020.06,"A70":2076.62,"A80":2134.76,"B10":2198.81,"B20":2297.75,"B30":2401.16,"B40":2509.20}
def fr_sdlm(cells,ids="",note="Agreement for the repair, sale and hire of farm, building and handling machines, minimum pay from March 2026 for 35 hours a week; the grades for the years are assumed."):
    return [(SDL[a],SDL[b],"month",12,2026,"A",f"veh:fr-sdlm {ids}".strip(),note if not i else "",f"grade {a}" if a==b else f"grades {a} to {b}") for i,(a,b) in enumerate(cells)]
SRC["VH-IN-TGS"]=("Telangana recruitment board, notice for the state road transport corporation, 2025 (as read for `veh`)",V)
def in_tgs(pre,rows,v,name,note):
    """India: first step of a TGSRTC scale (S), then 3 % a year (E); needs VH-IN-TGS in SS()"""
    return grow3(pre,rows,"in",v,"veh:in-tgs",name,"INR a month","VH-IN-TGS",note=note)
SRC["VH-PT-LAC"]=("Portuguese agreement of the LACTICOOP group of milk co-operatives (as read for `veh`)",V)
SRC["VH-ES-MQ"]=("Real Decreto 255/2011, Técnico en Electromecánica de Maquinaria (as read for `veh`)",V)
# ---- stint 9: road transport and logistics (shared ledger sources/ledger/study-road-transport.md, prefix roadt)
RT="sources/ledger/study-road-transport.md"
SRC.update({
"RT-NL-GOED":("Dutch road haulage agreement 2026 (as read for `roadt`)",RT),
"RT-PT-ANT":("Portuguese road haulage agreement, March 2026 (as read for `roadt`)",RT),
"RT-BR-GUA":("Road haulage floors for Guarulhos and Arujá, May 2026 (as read for `roadt`)",RT),
"RT-ES-MLOG":("Madrid logistics and parcels agreement, tables 2026 (as read for `roadt`)",RT),
"RT-IN-NMP":("New Mangalore Port Authority, pay structure (as read for `roadt`)",RT),
"RT-ID-BAN":("Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`)",RT),
"RT-ID-KAL":("Governor of East Kalimantan, sectoral minimum wages 2026 (as read for `roadt`)",RT),
"MW-IN-SGC2":("Central sphere minimum wages from 1 October 2026 (as read for `minw`)","sources/ledger/study-minimum-wage.md"),
})
NLG={"A":(2559.54,2573.49,2676.41,2783.46,2894.81,3010.60),"B":(2604.97,2709.15,2817.50,2930.20,3047.43,3169.34),"C":(2717.80,2826.50,2939.55,3057.12,3179.39,3306.57),"D":(2893.55,3009.29,3129.65,3254.83,3385.00,3520.40),"E":(3034.77,3156.17,3282.44,3413.75,3550.32,3692.32,3840.02)}
def nl_goed(cells,ids,note):
    """Dutch road haulage: cells = four (scale, first step, last step)"""
    out=[]
    for i,(g,a,b) in enumerate(cells):
        k={"A":"ab","B":"ab"}.get(g,g.lower())
        out.append((NLG[g][a-1],NLG[g][b-1],"month",12,2026,"A",f"roadt:nl-{k} {ids}",note if not i else "",f"scale {g}, step {a}" if a==b else f"scale {g}, steps {a} to {b}"))
    return out
def es_mlog(t,note):
    """Madrid logistics: t = 'mdrv' (driver-mechanic), 'mvan' (driver of vans), 'mspe' (specialised hand, the same rate) or 'mhan'"""
    v={"mdrv":(24782,25438,26095,27409),"mspe":(24522,25179,25836,27150),"mvan":(24522,25179,25836,27150),"mhan":(24281,24938,25595,26909)}[t]
    return [(x,x,"year","",2026,"A",f"roadt:es-{t}",note if not i else "",l) for i,(x,l) in enumerate(zip(v,("without seniority","after two years","after four years","after nine years")))]
def pt_road(base,label,note,n=(0,0,1,3)):
    """Portuguese road haulage: base pay plus seniority of 24.63 every three years"""
    out=[]
    for i,k in enumerate(n):
        v=round(base+24.63*k,2); out.append((v,v,"month",14,2026,"A","roadt:pt-tab roadt:pt-diu elec:pt-14",note if not i else "",label if not k else f"{label}, with {k} seniority payment{'s' if k>1 else ''}"))
    return out
def br_road(cells,note):
    """Brazilian road haulage floors: cells = four (value, label)"""
    return [(v,v,"month",13,2026,"A","roadt:br-gua elec:br-13",note if not i else "",l) for i,(v,l) in enumerate(cells)]
def in_day(pre,rows,day,ids,name,note):
    """India: legal minimum a day x 26 days (S at entry and in the third year), then 3 % a year (E)"""
    b=day*26; out=[(b,b,"month",12,2026,"S",ids,note,f"{day} rupees a day, 26 days"),(b,b,"month",12,2026,"S",ids,"","the same minimum")]
    for p,k,n in (("5",1.0609,2),("10",1.2299,7)):
        v=round(b*k)
        rows.append(f"in-est-{p} | Estimate, India, {p} years: the legal minimum of {name} ({ids}), {day} x 26 days, with {n} yearly increments of 3 % (indpay:in-psu, public companies): {b:,} x {k} | {v} | INR a month | MW-IN-SGC2")
        out.append((v,v,"month",12,2026,"E",f"{pre}:in-est-{p} {ids} indpay:in-psu","","the same minimum raised by 3\\,\\% a year from the third year"))
    return out
