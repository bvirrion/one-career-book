"""view.py [-n] <slug>...: paragraphs of a chapter joined to one line, tables left out; -n: number_check rows too."""
import re,sys,subprocess
A=sys.argv[1:];N='-n' in A;A=[a for a in A if a!='-n']
rows={}
if N:
    import glob
    for f in glob.glob('sources/ledger/*.md'):
        for l in open(f,encoding='utf8'):
            m=re.match(r'\|\s*([a-z0-9]+:[A-Za-z0-9-]+)\s*\|(.*)',l)
            if m: rows[m[1]]=m[2]
for s in A:
    t=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read()
    print('\n#####',s,len(t.split()))
    t=re.sub(r'(?s)\\begin\{ataglance\}.*?\\end\{ataglance\}','',t)
    t=re.sub(r'(?s)\\begin\{measure\}.*?\\end\{measure\}','',t)
    t=re.sub(r'(?s)\\begin\{figure\}.*?\\end\{figure\}','',t)
    def tk(m):
        return 'TIKZ: '+'; '.join(x.replace('\\\\ ',' ').replace('\\\\',' ') for x in re.findall(r'\\node\[[^\]]*\] *\(\w+\)[^{]*\{(.*?)\};',m[0].replace('\n',' ')))+' CAP '+' '.join(re.findall(r'\{\\small (.*?)\}',m[0],re.S))
    t=re.sub(r'(?s)\\begin\{omfigure\}.*?\\end\{omfigure\}',tk,t)
    t=re.sub(r'(?<!\\)%.*','',t)
    for p in re.split(r'\n\s*\n|(?=\\item)|(?=\\section)',t):
        p=re.sub(r'\s+',' ',p).strip()
        p=re.sub(r'\\(input|label|begin|end|Needspace\*?|FloatBarrier)(\{[^}]*\})+(\[[^\]]*\])?','',p).strip()
        if not p: continue
        if p.startswith('\\section{Related'): break
        p=p.replace('\\paragraph','¶').replace('\\textbf','').replace('\\item','-').replace('\\cref{ch:','{>').replace('~\\%','%').replace('\\,\\%','%').replace('\\loc','')
        if p.startswith('\\section'): p='=='+p[9:-1] if p.endswith('}') else '=='+p[8:]
        print(p)
    if N:
        o=subprocess.run(['python3','tools/number_check.py','9',s],capture_output=True,text=True).stdout.split('\n')
        print('NUMBERS:')
        for j in range(0,len(o)-2):
            m=re.match(r'\S+\.tex:(\d+)  (.*)',o[j])
            if not m: continue
            if re.match(r'\s*\S*\\paragraph\{\d\d?\.\d\d\.\}',o[j+1]): continue
            ids=re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',o[j+2])
            print(' L%s n=%s | %s'%(m[1],m[2],o[j+1].strip()[:90]))
            for x in ids: print('    ',x,'|',rows.get(x,'MISSING')[:230])
