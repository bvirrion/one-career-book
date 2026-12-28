import re,glob,os
B='parts/book13/careers/'; T={}
for f in glob.glob(B+'*.tex'):
    s=os.path.basename(f)[:-4]; T[re.search(r'\\chapter\{([^}]*)\}',open(f).read())[1].lower()]=s
T.update({'ux designer':'ux-and-ui-designer','film editor':'film-and-video-editor'})
c=0
for f in sorted(glob.glob(B+'*.tex')):
    s=os.path.basename(f)[:-4]; t=open(f).read(); i=t.index('\\section{The job}'); j=t.index('\\section{A working day}'); ps=re.split(r'(\n\s*\n)',t[i:j])
    for q,p in enumerate(ps):
        m=re.match(r'\s*\\paragraph\{([^}]*)\}',p)
        if not m or not re.search(r'iffer|eighbour|Live and studio|Other jobs in|Manager and agent|Stylist and|Documentary maker, j|Cinematographer, op|, .* and |designer and|, playwright,|, sound designer,|, camera operator,|, UX designer|and cinematographer|art department|Pilot and camera|Singer and',m[1]): continue
        h,b=p[:m.end()],p[m.end():]
        done=set()
        for n in sorted(T,key=len,reverse=True):
            k=T[n]
            if k==s or k in done or '{ch:'+k+'}' in b: continue
            for x in re.finditer(r'\b'+re.escape(n)+r's?\b',b,re.I):
                a=b[:x.start()]; l=a.rsplit('\n',1)[-1]
                if '% ledger' in l or re.search(r'(real|French|animated|\\loc\{[^}]*)$',a) : continue
                # inside a longer name already handled
                if re.match(r' (researcher|agency)',b[x.end():]): continue
                b=b[:x.end()]+f' (\\cref{{ch:{k}}})'+b[x.end():]; done.add(k); c+=1; break
        ps[q]=h+b
    t=t[:i]+''.join(ps)+t[j:]; open(f,'w').write(t)
print(c)
