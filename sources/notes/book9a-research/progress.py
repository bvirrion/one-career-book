"""Refresh pages, own rows and E cells of the done careers in BOOK9A_PROGRESS.md from the files (run from the repo root)."""
import re,csv,subprocess,collections
P='sources/BOOK9A_PROGRESS.md'; pdf='build/book9a/one_career_book_9_a.pdf'
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout)[1])
st=[]
for p in range(6,n+1):
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout
    m=re.search(r'^Chapter (\d+)\n',t,re.M)
    if m and 'At a glance' in t: st.append(p)
    elif re.search(r'^Part II$|^Markets and investment\n',t,re.M) and 'glance' not in t and p>20 and 'Part' in t: st.append(-p)
out=[];k=0
starts=[abs(x) for x in st]; ch=[x for x in st if x>0]
for L in open(P,encoding='utf8'):
    c=[x.strip() for x in L.split('|')]
    if len(c)==10 and c[1].isdigit() and c[5]=='done':
        s,pre,i=c[3],c[4],int(c[1]); a=ch[i-1]; b=min([x for x in starts if x>a]+[n+1])
        rows=sum(1 for l in open(f'sources/ledger/{s}.md') if l.startswith(f'| {pre}:'))
        E=collections.OrderedDict()
        tot=0
        for r in csv.DictReader(open(f'data/pay/{s}.csv')):
            if r['kind']=='E': E[r['cc']]=E.get(r['cc'],0)+1; tot+=1
        L=f"| {c[1]} | {c[2]} | {s} | {pre} | done | {b-a} | {rows} | {tot}: {', '.join(f'{k} {v}' for k,v in E.items())} |\n"
        print(i,s,a,b-a,rows,tot)
    out.append(L)
open(P,'w',encoding='utf8').writelines(out)
