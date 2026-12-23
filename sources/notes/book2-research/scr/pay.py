import csv,sys
D='data/derived/'
def es():
    r={}
    for x in csv.reader(open(D+'es_ine_ees2022_occ.csv')):
        if len(x)>=5: r.setdefault((x[0],x[1]),{})[x[2]]=x[-1]
    return r
def uk():
    rows=list(csv.reader(open(D+'uk_ashe2025r_t14.csv'))); return rows
m=sys.argv[1]
if m=='es':
    for k,v in es().items():
        if k[0][:1] in '789' or k[0] in('32','51','58','59'): print(k[0],k[1][:60],[v.get('Percentil '+p) for p in('10','25','50','75','90')])
if m=='uk':
    rows=uk(); print(rows[0])
    for r in rows:
        if any(c in sys.argv[2:] for c in r[:2]): print(r)
if m=='nl':
    for r in csv.reader(open(D+'nl_cbs_86355.csv')):
        print(r[:12])
