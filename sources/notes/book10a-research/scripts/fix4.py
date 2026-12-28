import sys,re
slug=sys.argv[1]; p=f'parts/book10/careers/{slug}.tex'; s=open(p,encoding='utf8').read()
cmds=[]; cur=None
for l in sys.stdin.read().split('\n'):
    m=re.match(r'^(P|I|D|S|G|M|B|C|Y|X|W)\|(.*)$',l)
    if m: cur=[m[1],m[2],[]]; cmds.append(cur)
    elif cur: cur[2].append(l)
def par(a,st=0):
    i=s.find('\\paragraph{'+a+'}',st)
    return i if i>=0 else s.find('\\paragraph{'+a+'.}',st)
def blk(start):
    e=s.find('\n\n',start); return e if e>=0 else len(s)
for k,a,t in cmds:
    t='\n'.join(t).strip('\n')
    if k=='X':
        i=par(a,s.index('\\section{Pay by experience}')); assert i>=0,a; e=blk(i); s=s[:e]+'\n\n'+t+s[e:]
    elif k=='Y':
        i=par(a,s.index('\\section{Pay by experience}')); assert i>=0,a; s=s[:i]+t+s[blk(i):]
    elif k in 'PID':
        i=par(a); assert i>=0,('no paragraph',a); e=blk(i)
        if k=='P': s=s[:i]+t+s[e:]
        elif k=='I': s=s[:e]+'\n\n'+t+s[e:]
        else: s=s[:i]+s[e+2:]
    elif k=='S':   # first text block after a section (up to its ledger line end)
        i=s.find('\\section{'+a+'}'); assert i>=0,('no section',a); i=s.index('\n',i)+1
        m=re.compile(r'(?<!\\)% ledger:[^\n]*\n').search(s,i); s=s[:i]+t+'\n'+s[m.end():]
    elif k=='W':
        i=s.index('\\section{A working day}'); e=s.index('\\section{',i+5); s=s[:i]+'\\section{A working day}\n'+t+'\n\n'+s[e:]
    elif k=='G':
        i=s.find('\\glance{'+a+'}'); assert i>=0,a; m=re.compile(r'% ledger:[^\n]*\n').search(s,i); s=s[:i]+t+'\n'+s[m.end():]
    elif k=='M':
        i=s.index('\\begin{measure}'); i=s.index('\n',i)+1; e=s.index('\\end{measure}'); s=s[:i]+t+'\n'+s[e:]
    elif k=='B':   # bullet \item \textbf{a...
        i=s.find('\\item \\textbf{'+a); assert i>=0,a; e=s.index('\n',i); s=s[:i]+t+s[e:]
    elif k=='C':   # plain text old => new in t separated by ' ==> '
        o,n=t.split(' ==> ',1); assert o in s,('no text',o); s=s.replace(o,n,1)
open(p,'w',encoding='utf8').write(s)
