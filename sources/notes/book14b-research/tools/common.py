# helpers shared by the specs of careers 12 on
PTS=('0','2-3','5','10')
def add(PAY,cc,vals,kind,ids,period='year',per='',year=2026,basis='total',note='',method=''):
    """vals: four numbers or (low,high)"""
    for pt,v in zip(PTS,vals):
        a,b=v if isinstance(v,tuple) else (v,v)
        PAY.append((cc,pt,a,b,period,per,year,kind,basis,ids,note if pt=='0' else '',method if kind=='E' else ''))
US_PROF=1567*52
def sa_vals(us):  # Saudi professionals x American ratio, grade steps
    g=10600*us/US_PROF
    return [int(round(g*x/10085,-1)) if not isinstance(x,tuple) else tuple(int(round(g*y/10085,-1)) for y in x) for x in (8010,(8840,9255),10085,12160)]
def id_vals(us):  # Indonesian graduate x American ratio
    r=us/US_PROF
    return [int(round(7308500*r,-4)),(int(round(7538700*r,-4)),int(round(7776200*r,-4))),(int(round(7776200*r,-4)),int(round(8105100*r,-4))),(int(round(8894400*r,-4)),int(round(9274500*r,-4)))]
NLFR=14.99/12.51; PTFR=12880/22768.20; PTES=12880/17094
def sc(vals,r): return [tuple(int(round(y*r,-1)) for y in v) if isinstance(v,tuple) else int(round(v*r,-1)) for v in vals]
ON=lambda soc,name:(f'O*NET OnLine (U.S. Department of Labor), {name}, with the national wages of May 2025',f'https://www.onetonline.org/link/details/{soc}.00')
