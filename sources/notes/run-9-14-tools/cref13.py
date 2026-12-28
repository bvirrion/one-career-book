import re,glob,os,sys
B='parts/book13/careers/'
T={}
for f in glob.glob(B+'*.tex'):
    s=os.path.basename(f)[:-4]; T[re.search(r'\\chapter\{([^}]*)\}',open(f).read())[1].lower()]=s
AL={'conservator':'art-conservator','painter':'painter-and-fine-artist','fine artist':'painter-and-fine-artist','model':'fashion-model','agent':'talent-agent','video editor':'film-and-video-editor','editor':'film-and-video-editor','film editor':'film-and-video-editor','producer':'film-and-tv-producer','director':'film-director','presenter':'radio-and-tv-presenter','ux designer':'ux-and-ui-designer','composer':'composer','make-up artist':'makeup-artist','visual effects artist':'visual-effects-artist','violin maker':'luthier'}
dry='-n' in sys.argv
for f in sorted(glob.glob(B+'*.tex')):
    s=os.path.basename(f)[:-4]; t=open(f).read(); i=t.index('\\section{Related careers}'); h,r=t[:i],t[i:]; out=[]
    for l in r.split('\n'):
        m=re.match(r'(\\item \\textbf\{([^}]*)\})(.*)',l)
        if m:
            n=m[2].lower(); k=T.get(n) or AL.get(n)
            if '\\cref' in m[3] : pass
            elif k and not re.search(r'\(Book \d',m[3]):
                rest=re.sub(r'^ \((this book|in this book)[^)]*\)','',m[3]); 
                l=f'{m[1]} (\\cref{{ch:{k}}}){rest}'
                if n not in T: print(s,'ALIAS',m[2],'->',k)
            else: print(s,'?',l[:150])
        out.append(l)
    if not dry: open(f,'w').write(h+'\n'.join(out))
