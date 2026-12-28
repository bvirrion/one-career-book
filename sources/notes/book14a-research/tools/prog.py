import csv,sys,re,datetime
R='/home/bvirrion/repositories/one-course/one-career-book/'; p=R+'sources/BOOK14A_PROGRESS.md'; t=open(p).read().split('\n')
for slug in sys.argv[2:]:
    c={};
    for r in csv.reader(open(R+f'data/pay/{slug}.csv')):
        if len(r)>8 and r[7]=='E': c[r[0]]=c.get(r[0],0)+1
    n=sum(1 for l in open(R+f'sources/ledger/{slug}.md') if re.match(r'\| \w+:',l) and '-est-' not in l)
    for i,l in enumerate(t):
        if f'| {slug} |' in l:
            a=l.split('|')[:5]; t[i]='|'.join(a)+f'| done {datetime.date.today()}, 0/0/0, pages looked at | 8 | {n} | {sum(c.values())}: '+' '.join(k+str(v) for k,v in c.items())+' |'
    s={'no':next(l.split('|')[1] for l in t if f'| {slug} |' in l)}
    g=R+'parts/book14/groups/'+('police-and-justice' if int(s['no'])<15 else 'armed-forces')+'.tex'; G=open(g).read(); inp=f'\\input{{parts/book14/careers/{slug}}}'
    if inp not in G: open(g,'a').write(('' if G.endswith('\n') else '\n')+inp+'\n')
for i,l in enumerate(t):
    if l.startswith('**Next:**'): t[i]='**Next:** '+sys.argv[1]
open(p,'w').write('\n'.join(t))
