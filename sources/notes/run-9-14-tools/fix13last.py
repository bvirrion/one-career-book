D='parts/book13/careers/'
def e(s,*p):
    t=open(D+s+'.tex').read()
    for a,b in p:
        if t.count(a)!=1: print('MISS',s,t.count(a),a[:50]); continue
        t=t.replace(a,b)
    open(D+s+'.tex','w').write(t)
def it(s,name):
    t=open(D+s+'.tex').read(); i=t.index('\\section{Related careers}'); L=t[i:].split('\n'); n=[l for l in L if not l.startswith('\\item \\textbf{'+name+'}')]
    print(s,name,len(L)-len(n)); open(D+s+'.tex','w').write(t[:i]+'\n'.join(n))
e('graphic-designer',('call the field extremely competitive and 53~\\% highly competitive.','call the field extremely and 53~\\% highly competitive.'),('Most British\ndesigners have to change jobs to move up.','Many\nBritish designers change jobs to move up.'))
it('graphic-designer','Marketing manager')
e('glassblower',("In Salem former students found work in chemistry, electronics and at universities.","Former students from Salem work in chemistry and electronics."),("\\paragraph{The industry.} French makers of crystal reported lower sales in 2025 and high energy prices. % ledger: glassb:fr-2025\n\n",""))
it('glassblower','Lighting designer')
e('luthier',("86~\\% use their hands almost all the time, and 41~\\% repeat the same movements almost all the time.","86~\\% use their hands and 41~\\% repeat the same movements almost all the time."),("Others hire out instruments or, after further training, value them for auctions.","Others hire out instruments or value them for auctions."))
e('bookbinder',("Teams are usual in binderies. By contrast, 65~\\% of the French hand binders work alone.","Teams are usual in binderies, but 65~\\% of the French hand binders work alone."),("every day. \\item \\textbf{Exactness.}","every day.\n\\item \\textbf{Exactness.}"))
it('bookbinder','Ceramicist')
e('music-producer',("The British profile\nnames live events as a further field, where a salary is more common than an hourly fee.","The British profile\nalso names live events, mostly with a salary."))
it('music-producer','Sound designer')
e('sculptor',("For most, this second job pays for the studio in the first years.","At first this work often pays for the studio."),("Stone carvers move to the care of historic buildings, where the same person\nsurveys decay, cleans stone and carves replacements.","Stone carvers also repair historic buildings."))
e('art-dealer',("the artist\nor the heirs receive a share in Britain. It is \\gbp{6500} on a price of \\gbp{200000}, and nothing below \\gbp{1000}.","the artist\nor the heirs receive a share in Britain: \\gbp{6500} on a price of \\gbp{200000}, nothing below \\gbp{1000}."),("in an auction house, a known gallery or a museum.","in an auction house, a gallery or a museum."))
it('art-dealer','Store manager')
e('makeup-artist',('make-up artists','makeup artists')); e('fashion-model',('hair and make-up artists','hairdressers and makeup artists'),('\\num{4200}','4,200'))
e('opera-singer',("so\nnobody should read it as the income of the average opera singer.","so\nthe table does not show the income of the average opera singer."))
e('painter-and-fine-artist',("28 cells marked","Apart from the Netherlands, India and\nthe United Kingdom the figures are the same as for the sculptor (\\cref{ch:sculptor}). 28 cells marked"))
