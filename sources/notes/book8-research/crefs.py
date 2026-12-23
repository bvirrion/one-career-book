R={
'biochemist':[(r'\textbf{Chemist} (this book)',r'\textbf{Chemist} (\cref{ch:chemist})')],
'bioinformatician':[(r'\textbf{Epidemiologist} (this book)',r'\textbf{Epidemiologist} (\cref{ch:epidemiologist})')],
'biologist':[(r'\textbf{Bioinformatician} and \textbf{ecologist} (this book)',r'\textbf{Bioinformatician} (\cref{ch:bioinformatician}) and \textbf{ecologist} (\cref{ch:ecologist})')],
'geneticist':[(r'\textbf{Bioinformatician} and \textbf{plant scientist} (this book)',r'\textbf{Bioinformatician} (\cref{ch:bioinformatician}) and \textbf{plant scientist} (\cref{ch:plant-scientist})')],
'immunologist':[(r'\textbf{Virologist} (this book)',r'\textbf{Virologist} (\cref{ch:virologist})')],
'microbiologist':[(r'\textbf{Virologist} and \textbf{food scientist} (this book)',r'\textbf{Virologist} (\cref{ch:virologist}) and \textbf{food scientist} (this book)')],
'neuroscientist':[(r'\textbf{bioinformatician} (this book)',r'\textbf{bioinformatician} (\cref{ch:bioinformatician})')],
'toxicologist':[(r'\textbf{Epidemiologist} (this book)',r'\textbf{Epidemiologist} (\cref{ch:epidemiologist})')],
'forensic-scientist':[(r'\textbf{Crime scene investigator} (this part)',r'\textbf{Crime scene investigator} (\cref{ch:crime-scene-investigator})')],
}
A={ # after the item containing key, add item
'molecular-biologist':('\\textbf{Laboratory technician}',r'  \item \textbf{Cell biologist} (\cref{ch:cell-biologist}): looks at the living cell, where the molecular biologist looks at its genes.'),
'botanist':('\\textbf{Zoologist}',r'  \item \textbf{Plant scientist} (\cref{ch:plant-scientist}): works on the plants of the farm rather than those of the wild.'),
'zoologist':('\\textbf{Geneticist}',r'  \item \textbf{Entomologist} (\cref{ch:entomologist}): the zoologist of the insects.'),
'wildlife-biologist':('\\textbf{Ecologist}',r'  \item \textbf{Conservation biologist} (\cref{ch:conservation-biologist}): works to keep a species from disappearing.'),
}
import re
for k,l in R.items():
    s=open(k+'.tex').read()
    for a,b in l:
        if a not in s: print('MISS',k,a)
        s=s.replace(a,b)
    open(k+'.tex','w').write(s)
for k,(key,new) in A.items():
    s=open(k+'.tex').read()
    if new.split('}')[0] in s[s.index('Related careers'):]: print('has',k); continue
    i=s.index('Related careers'); m=s.index(key,i); j=s.index('\n',m); 
    # item may run over two lines
    while not s[j+1:].lstrip().startswith(('\\item','\\end')): j=s.index('\n',j+1)
    s=s[:j+1]+new+'\n'+s[j+1:]; open(k+'.tex','w').write(s)
