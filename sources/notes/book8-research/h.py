import sys,csv,subprocess
sys.path.insert(0,'/tmp/claude-1000/s/466890632937/scratchpad/book8/st6')
from mk import C,ROOT
import mkch
from mkch import chapter,routes,moves
P=('0','2-3','5','10')
CN=dict(fr='France',nl='the Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='the US',uk='the UK'); CN['in']='India'
def finish(c):
    """writes ledger+csv, runs the pay table, returns glance pay sentence and the usd dict"""
    c.write()
    r=subprocess.run(['python3','tools/pay_table.py',c.slug],cwd=ROOT,capture_output=True,text=True); print((r.stdout+r.stderr)[-500:])
    d={}
    for x in csv.reader(open(ROOT+f'figdata/out/{c.slug}_usd.csv')):
        if len(x)>=5 and x[0] in CN: d[x[0],x[1]]=(x[2],x[3],x[4])
    return d
def four(c,cc,vals,per,n,yr,kinds,led,note,meth=('','','',''),basis='base',desc=None,src=None,unit=None):
    """vals: 4 numbers or (low,high); kinds string; for E cells a ledger row is written from desc[i] with src"""
    for i,p in enumerate(P):
        l,h=vals[i] if isinstance(vals[i],tuple) else (vals[i],vals[i]); k=kinds[i]; L=led if isinstance(led,str) else led[i]
        m=meth if isinstance(meth,str) else meth[i]
        if k=='E':
            c.est(f'{cc}-est-{p}',f"{dict(CN,us='United States',uk='United Kingdom',nl='Netherlands')[cc]} {p.replace('-','--')} years: {desc if isinstance(desc,str) else desc[i]}",f'{l}' if l==h else f'{l}; {h}',unit,src)
            L=f'{c.p}:{cc}-est-{p} '+L
        c.pay(cc,p,l,h,per,n,yr,k,L,note if i==0 else '',m if k=='E' else '',basis)
def meas(c):
    """ledger list for the measure box: every id cited in the pay file"""
    o=[]
    for r in c.P:
        for i in r[9].split():
            if i not in o: o.append(i)
    return ', '.join(o)
def sa(c,g,why):
    S={'7':((7010),(7740,8105),(8835),(10660)),'8':(8010,(8840,9255),10085,12160),'6':(6065,(6675,6980),7590,9115),'5':(5240,(5770,6035),6565,7890),'4':(4530,(4990,5220),5680,6830),'3':(3945,(4325,4515),4895,5845),'9':(9275,(10215,10685),11625,13975)}[g]
    four(c,'sa',S,'month',12,2024,'EEEE',f'scipay:sa-g{g}',f"No published pay found: general civil-service scale, grade {g}, basic pay.",f'grade {g} of the general scale assumed',desc=f'no published pay found; general civil-service scale, grade {g} (scipay:sa-g{g}), one step a year, assumed {why}',src='SA-PSAU-GEN',unit='SAR a month')
def pt_ts(c,led,note,kinds='SSEE',why='first position kept until a move to the second, assumed by the tenth year'):
    four(c,'pt',(1499.15,1499.15,1499.15,1762.31),'month',14,2026,kinds,led+' scipay:pt-ts occth:pt-14',note,('degree career, first position assumed','degree career, first position assumed','first position assumed','second position assumed'),desc=f'public service, técnico superior (scipay:pt-ts): {why}',src='DGAEP-SRAP',unit='EUR a month')
