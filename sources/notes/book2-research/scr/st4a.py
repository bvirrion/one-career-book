import re
B='parts/book2/careers/'
def sub(f,pairs):
    s=open(B+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:60]); s=s.replace(a,b)
    open(B+f,'w').write(s)
sub('meat-process-worker.tex',[("\\item \\textbf{Animals.} The posts at the head of the line are those of killing and bleeding. % ledger: meatpw:us-tasks\n","")])
sub('machine-operator.tex',[("Plastics moulding technician: sets","Plastics moulding technician (\\cref{ch:plastics-moulding-technician}): sets")])
for f in('tailor-and-dressmaker.tex','upholsterer.tex'): sub(f,[("\\item Leather worker: ","\\item Leather worker (\\cref{ch:leather-worker}): ")])
s=open(B+'wood-machinist.tex').read()
m=re.search(r"\\paragraph\{How automatic it is\.\}.*?\n\n",s,re.S); auto=m.group(0); s=s.replace(auto,'')
s=s.replace("\\paragraph{The sawmill.}",auto+"\\paragraph{The sawmill.}")
s=s.replace("jobs. % ledger: woodmac:uk-next, woodmac:fr-next\n\n\\paragraph{Towards whole pieces.} Others move","jobs. Others move")
i=s.index("jobs. Others move"); 
open(B+'wood-machinist.tex','w').write(s)
