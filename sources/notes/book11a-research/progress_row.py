"""progress_row.py <slug>... : write status, pages, own rows, E cells of finished careers into BOOK11A_PROGRESS.md (repo root)."""
import csv,re,sys
P='sources/BOOK11A_PROGRESS.md'; t=open(P,encoding='utf8').read()
for s in sys.argv[1:]:
    m=re.search(r'\| (\d+) \| ([^|]+) \| %s \| (\w+) \|[^\n]*'%s,t); n,name,pre=m.groups()
    rows=len(re.findall(r'^\| %s:'%pre,open('sources/ledger/%s.md'%s,encoding='utf8').read(),re.M))
    R=list(csv.DictReader(open('data/pay/%s.csv'%s,encoding='utf8'))); e=[r['cc'] for r in R if r['kind']=='E']
    pg=''
    for f in ('build/book11a/ch/one_career_book_11_%s.aux'%s,'build/book11a/one_career_book_11_a.aux'):
        try: a=open(f,encoding='utf8').read()
        except OSError: continue
        x=re.search(r'newlabel\{ch:%s\}\{\{[^}]*\}\{(\d+)\}'%s,a); y=re.search(r'newlabel\{ch:%s:end\}\{\{[^}]*\}\{(\d+)\}'%s,a)
        if x and y: pg=str(int(y.group(1))-int(x.group(1))+1); break
    by=' '.join('%s%d'%(c,e.count(c)) for c in dict.fromkeys(e))
    t=t.replace(m.group(0),'| %s | %s | %s | %s | done, all pages looked at | %s | %d | %d (%s) |'%(n,name,s,pre,pg,rows,len(e),by))
    print(s,pg,rows,len(e),by)
open(P,'w',encoding='utf8').write(t)
