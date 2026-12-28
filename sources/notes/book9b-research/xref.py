import re,os
R='/home/bvirrion/repositories/one-course/one-career-book/'
slugs=[l[:-4] for l in os.listdir(R+'sources/notes/book9b-research/chap')]
m={s.replace('-',' ').replace('it auditor','IT auditor'):s for s in slugs}; m={k[0].upper()+k[1:]:v for k,v in m.items()}
for s in sorted(slugs):
    p=R+f'parts/book9/careers/{s}.tex'; t=open(p).read(); n=0
    for name,sl in m.items():
        if sl==s: continue
        a=f'\\item \\textbf{{{name}}}: '
        if a in t: t=t.replace(a,f'\\item \\textbf{{{name}}} (\\cref{{ch:{sl}}}): '); n+=1; print(s,'->',sl)
    if n: open(p,'w').write(t)
    q=R+f'sources/notes/book9b-research/chap/{s}.txt'; t=open(q).read(); u=t
    for name,sl in m.items():
        if sl!=s: t=t.replace(f'- *{name}*: ',f'- *{name}* ({{{{{sl}}}}}): ')
    if t!=u: open(q,'w').write(t)
