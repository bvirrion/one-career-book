"""Pay matrix of Book 12: one line per career for a country. mat12.py cc [first] [last]"""
import csv,sys,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')
order=[]
for g in ['education','languages-and-writing','psychology','social-work-and-guidance','social-sciences-and-heritage','sport']:
    order+=re.findall(r'^\\input\{parts/book12/careers/([^}]+)',open(f'{R}/parts/book12/groups/{g}.tex').read(),re.M)
if __name__=='__main__':
    a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 79
    for cc in sys.argv[1].split(','):
        print('##',cc)
        for n,s in enumerate(order,1):
            if not a<=n<=b: continue
            o=[]
            for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')):
                if r['cc']!=cc: continue
                if r['point']=='none': o.append('NONE'); continue
                k=float(r['per_year'] or 1)
                l,h=float(r['low'])*k,float(r['high'])*k
                f=lambda v:'%.4g'%(v/1000)
                o.append(f(l)+('-'+f(h) if h!=l else '')+r['kind']+('+' if r['basis']=='total' else ''))
            print(n,s,' | '.join(o))
