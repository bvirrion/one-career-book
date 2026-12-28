"""mk.py: helper for ledger + pay CSV of one career. Usage: from mk import C; c=C('slug','prefix','Title',no)"""
import csv,os
R='/home/bvirrion/repositories/one-course/one-career-book/'
D='2026-12-23'
PT=['0','2-3','5','10']
class C:
    def __init__(s,slug,pre,title,no,head=''):
        s.slug,s.pre,s.title,s.no,s.head=slug,pre,title,no,head; s.S=[];s.R=[];s.P=[]
    def src(s,*t):
        for k,a,u in t: s.S.append((k,a,u))
    def row(s,i,q,v,u,k): s.R.append((f'{s.pre}:{i}',q,v,u,k))
    def cell(s,cc,p,lo,hi=None,period='year',per='',year=2026,kind='E',ids='',note='',method='',f='',src='',basis='base'):
        hi=lo if hi is None else hi
        if kind=='E':
            i=f'{cc}-est-{p}'; s.row(i,f'Estimate, {CN[cc]}, {p} years: {f or method}',f'{lo}' if lo==hi else f'{lo}--{hi}',f"{CU[cc]} a {period}",src)
            ids=f'{s.pre}:{i} '+ids
        s.P.append([cc,p,lo,hi,period,per,year,kind,basis,ids.strip(),note,method])
    # --- standard blocks
    def fr_insee(s,pcs,name,bands,entry,note='',ids=''):
        for p,(b,l,h) in zip(PT,bands):
            m=f'official table of pay by age, profession {name}, ages {b}, route entry at {entry}'
            s.cell('fr',p,l,h,year=2023,note=note if p=='0' else '',method=m,f=f'INSEE-BTS2023 PCS {pcs}, median band of ages {b}, full-time jobs held all year, entry at {entry}',src='INSEE-BTS2023',**(dict(kind='O',ids=ids) if ids else {}))
    def us_bls(s,lid,p10,med,name,src,note='',top=None):
        v=[p10,p10+(med-p10)/4,p10+(med-p10)/2,med]
        ms=['10th percentile','a quarter of the way from the 10th percentile to the median','half way from the 10th percentile to the median','median']
        for p,x,m in zip(PT,v,ms): s.cell('us',p,round(x),year=2025,ids=lid,note=(note or f'National wages of {name}.') if p=='0' else '',method=m,f=f'{m} of {lid}',src=src)
    def scale(s,cc,vals,per,kind,ids,note='',method='',year=2026,src='',period='month',f=''):
        for p,v in zip(PT,vals):
            lo,hi=v if isinstance(v,tuple) else (v,v)
            s.cell(cc,p,lo,hi,period=period,per=per,year=year,kind=kind,ids=ids,note=note if p=='0' else '',method=method,f=(f or method)+(' ('+ids+')' if kind=='E' else ''),src=src)
    def write(s):
        import glob,re
        have={k for k,_,_ in s.S}; need={k.strip() for r in s.R for k in re.split('[;,]',r[4])}-have
        for f in ['sources/data_ledger.md']+sorted(glob.glob(R+'sources/ledger/study*.md'))+sorted(glob.glob(R+'sources/ledger/*.md')):
            if not need: break
            f=f if f.startswith('/') else R+f
            for l in open(f):
                m=re.match(r'\| ([A-Za-z0-9-]+) \| (.*) \| (https?://\S+) \|$',l)
                if m and m[1] in need: s.S.append((m[1],m[2],m[3])); need.discard(m[1])
        data=open(R+'sources/data_ledger.md').read()
        for k in list(need):
            if k in data: need.discard(k)
        if need: print('KEYS UNKNOWN',need)
        with open(R+f'sources/ledger/{s.slug}.md','w') as fo:
            fo.write(f'# Ledger --- {s.title} (prefix `{s.pre}`), Book 12, no. {s.no} of half B, written {D}\n\n{s.head}\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n')
            fo.write(''.join(f'| {a} | {b} | {c} |\n' for a,b,c in s.S)+'\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n')
            fo.write(''.join(f'| {a} | {b} | {c} | {d} | {e} | {D} |\n' for a,b,c,d,e in s.R))
        with open(R+f'data/pay/{s.slug}.csv','w',newline='') as fo:
            w=csv.writer(fo,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
            order='fr nl es pt br in id sa us uk'.split()
            w.writerows(sorted(s.P,key=lambda r:(order.index(r[0]),PT.index(r[1]) if r[1] in PT else 0)))
        n=sum(1 for r in s.P if r[7]=='E'); by={}
        for r in s.P:
            if r[7]=='E': by[r[0]]=by.get(r[0],0)+1
        print(s.slug,'rows',len(s.R),'E',n,by)
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); CN['in']='India'
CU=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP'); CU['in']='INR'
def pt_ts(c,note='Civil service or public university, degree post.',extra='',kind='S'):
    b=(extra+' scipay:pt-ts occth:pt-14').strip()
    for p in ('0','2-3'):
        if kind=='S': c.cell('pt',p,1499.15,period='month',per=14,kind='S',ids=b,note=note if p=='0' else '')
        else: c.cell('pt',p,1499.15,period='month',per=14,ids=b,note=note if p=='0' else '',method='first position of the civil-service career',src='DGAEP-SRAP')
    c.cell('pt','5',1499.15,period='month',per=14,ids=b,method='first position assumed',f='first position of the career técnico superior; a move needs 8 appraisal points',src='DGAEP-SRAP')
    c.cell('pt','10',1762.31,period='month',per=14,ids=b,method='second position assumed',f='second position of the career técnico superior assumed',src='DGAEP-SRAP')
