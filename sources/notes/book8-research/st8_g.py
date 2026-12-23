#!/usr/bin/env python3
"""g.py name url [name url ...]: robots.txt check on every hop, refuses spreadsheets/zip/csv before saving, then saves to dl8 and makes text."""
import sys,re,subprocess,os
from urllib.parse import urljoin,urlsplit
from concurrent.futures import ThreadPoolExecutor
import requests
sys.path.insert(0,'/home/bvirrion/repositories/one-course/one-career-book/tools')
import robots_ok as R
D='/tmp/claude-1000/s/466890632937/scratchpad/book8/dl8/'; H='/tmp/claude-1000/s/466890632937/scratchpad/book8/sh/h2t.py'
UA={'User-Agent':'book-research-reader/1.0','Accept':'text/html,application/pdf,*/*'}
C={}
BAD=re.compile(r'\.(xlsx?|xlsm|xlsb|ods|csv|tsv|zip|7z|rar|gz|docm|exe|bin)(\W|$)',re.I)
BT=re.compile(r'spreadsheet|ms-excel|text/csv|application/(x-)?zip|x-7z|x-rar|gzip$|octet-stream',re.I)
def rob(u):
    s=urlsplit(u); root=f'{s.scheme}://{s.netloc}'
    if root not in C: C[root]=R.rules(root)
    p,why=C[root]
    if p is None: return 'UNKNOWN'
    if p=='none': return 'OPEN'
    bad=[a for a in R.AGENTS if not p.can_fetch(a,u)]
    return 'CLOSED '+','.join(bad) if bad else 'OPEN'
def get(a):
    n,u=a; st=''
    try:
        for hop in range(6):
            if BAD.search(urlsplit(u).path): return f'{n} REFUSED file type {u}'
            st=rob(u)
            if st.startswith('CLOSED'): return f'{n} {st} {u[:90]}'
            r=requests.get(u,headers=UA,timeout=60,stream=True,allow_redirects=False)
            if r.is_redirect: u=urljoin(u,r.headers['location']); r.close(); continue
            break
        ct=r.headers.get('content-type',''); cd=r.headers.get('content-disposition','')
        if BAD.search(cd) or (BT.search(ct) and not re.search(r'\.pdf',cd+u,re.I)): r.close(); return f'{n} REFUSED {ct} {cd}'
        b=b''
        for ch in r.iter_content(65536):
            if not b and ch[:2]==b'PK': r.close(); return f'{n} REFUSED zip container'
            b+=ch
            if len(b)>40_000_000: r.close(); return f'{n} too big'
        open(D+n+'.raw','wb').write(b)
        if b[:1024].find(b'%PDF')>=0: subprocess.run(['pdftotext','-layout',D+n+'.raw',D+n+'.txt'],stderr=subprocess.DEVNULL); k='pdf'
        else: open(D+n+'.txt','w').write(subprocess.run(['python3','-I',H,D+n+'.raw'],capture_output=True,text=True).stdout); k=ct[:20]
        z=os.path.getsize(D+n+'.txt') if os.path.exists(D+n+'.txt') else 0
        open(D+'urls.txt','a').write(f'{n}\t{r.status_code}\t{u}\n')
        return f'{n} [{st}] {r.status_code} {k} {z}'
    except Exception as e: return f'{n} [{st}] ERR {type(e).__name__} {str(e)[:100]}'
A=sys.argv[1:]; P=list(zip(A[::2],A[1::2]))
for u in {f'{urlsplit(u).scheme}://{urlsplit(u).netloc}':u for _,u in P}.values(): rob(u)
with ThreadPoolExecutor(6) as ex:
    for x in ex.map(get,P): print(x)
