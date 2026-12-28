"""dump.py <slug>...: compact text of a chapter for reading: line numbers, no TikZ drawing, own rows of numbers not found in the cited rows."""
import re,sys,csv,subprocess,glob
rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\|\s*([a-z0-9]+:[A-Za-z0-9-]+)\s*\|(.*)',l)
        if m: rows[m[1]]=m[2]
KIND={}
for s in sys.argv[1:]:
    p='parts/book9/careers/%s.tex'%s
    print('\n######',s)
    tik=False;skip=False;sec=''
    for i,l in enumerate(open(p,encoding='utf8'),1):
        l=l.rstrip('\n')
        if '\\begin{measure}' in l: print('MEASURE:')
        if '\\begin{tikzpicture}' in l: tik=True;nod=[]
        if tik:
            for m in re.finditer(r'\\node\[(\w+)[^\]]*\] *\((\w+)\)[^{]*\{(.*?)\};',l): nod.append(m[2]+('*' if m[1]=='lat' else '')+'='+m[3].replace('\\\\ ',' ').replace('\\\\',' '))
            for m in re.finditer(r'\\draw.*?node\[[^\]]*\]\s*\{(.*?)\}',l): nod.append('['+m[1]+']')
            if '\\end{tikzpicture}' in l: tik=False;print(i,'TIKZ:','; '.join(nod))
            continue
        t=re.sub(r'(?<!\\)%.*','',l).strip()
        if not t or re.match(r'\\(input|begin|end|toprule|midrule|bottomrule|label|FloatBarrier|omimg)|\{\\footnotesize',t) and not t.startswith('\\omimg'): continue
        t=t.replace('\\paragraph','¶').replace('\\textbf','').replace('\\item','-').replace('\\section','§').replace('\\glance','G').replace('\\cref{ch:','{>').replace('~\\%','%').replace('\\,\\%','%').replace('\\loc','')
        print(i,t)
    r=list(csv.DictReader(open('data/pay/%s.csv'%s,encoding='utf8')))
    P={(x['cc'],x['point']):x['ppp'] for x in csv.DictReader(open('figdata/out/%s_ppp.csv'%s,encoding='utf8'))}
    print('PAY:',' | '.join(cc+' '+''.join(x['kind'] for x in r if x['cc']==cc)+' '+'/'.join(P.get((cc,q),'?')[:-3]+'k' for q in ('0','5','10')) for cc in 'fr nl es pt br in id sa us uk'.split()))
    o=subprocess.run(['python3','tools/number_check.py','9',s],capture_output=True,text=True).stdout.split('\n')
    print('NUMBERS:');
    for j in range(0,len(o)-2):
        m=re.match(r'\S+\.tex:(\d+)  (.*)',o[j])
        if not m: continue
        if re.match(r'\s*\S*\\paragraph\{\d\d?[.:]',o[j+1]) or re.match(r'^\d\d?\.[0-5]$|^\d\d?$',m[2].strip()) and ('paragraph{%s'%m[2].split('.')[0]) in o[j+1]: continue
        ids=re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',o[j+2])
        print(' L%s n=%s'%(m[1],m[2]))
        for x in ids: print('    ',x,'|',rows.get(x,'MISSING')[:260])
