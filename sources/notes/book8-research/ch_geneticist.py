from mkch import *
p='genc'
E4=lambda cc:', '.join(f'{p}:{cc}-est-{x}' for x in ('0','2-3','5','10'))
d=dict(slug='geneticist',title='Geneticist',no=11,prefix='genc',codes='O*NET-SOC 19-1029.03; ISCO-08 2131; SOC 2020 2112',art='a geneticist',plural='geneticists',
img='geneticist-plants',cap='Two lines of the same plant, grown side by side: the difference between them is in the genes.',
glance=[('The job','Studies how traits are inherited and how genes act, in people, animals, plants and microorganisms.','genc:us-tasks, genc:us-nhgri, genc:uk-ncs-day'),
('Route in',"A life-science degree and usually a master's in genetics; a doctorate for many posts in research.",'genc:uk-ncs, genc:us-edu, genc:us-nhgri'),
('Licence','None found for research; in British hospitals registration as a clinical scientist after a training programme.','scist:uk-stp, genc:uk-ncs'),
('Pay',r"At entry from \usd{2029} a year (Indonesia) to \usd{60430} (US); at 10 years from \usd{2469} to \usd{98920}.",'scipay:id-pns3, genc:id-est-0, genc:id-est-10, genc:us-est-0, genc:us-est-10'),
('Hours',r"38 to 40 a week in the UK; 84~\% of US geneticists work more than 40.",'genc:uk-ncs, genc:us-ctx'),
('Status','Employee: universities, research institutes, hospital laboratories.','genc:uk-ncs-day, genc:uk-gep, genc:us-tasks')],
job=[("Why does one plant resist a disease and its neighbour not? Why does an illness run in a family? The geneticist looks for the answer in the genes, and has to prove it with numbers.",'genc:us-tasks, genc:us-nhgri'),
('Reading.',"DNA is extracted and tested, the results are compared between individuals, and statistics say whether a difference means anything.",'genc:us-tasks'),
('Changing.',"Part of the profession looks for ways to alter a trait or to produce a new one. A laboratory at Salamanca creates and selects mutants to learn what a gene does.",'genc:us-tasks, scipay:es-csic-posts'),
('In the hospital.',"The laboratory geneticist chooses the test, interprets a result that is often complex, and drafts the report for the doctor. The physician who sees the family is another person, the clinical geneticist.",'genc:uk-gep'),
('By computer.',"Models of genes built on data and statistics are part of the work, and in some posts the whole of it.",'genc:uk-ncs-day, genc:us-nhgri')],
people='58/90/76, 50/86/69, 23/64/43, 33/71/53, 27/67/47',reason=(120,12,116,12),why='many holders of a doctorate, with statistics in daily use',
day=[('The notebook.',"Methods, procedures and results are written down as they happen; without that record an experiment cannot be repeated.",'genc:us-tasks'),
('At the bench.',"DNA is extracted, copied by polymerase chain reaction and separated on a gel, often by a technician whose results the geneticist reviews and approves.",'genc:us-tasks'),
('At the screen.',"Calculations, literature and applications for research money fill the other half: 56~\\% of US geneticists sit for about half of their time and 40~\\% for more.",'genc:us-ctx, genc:us-tasks'),
('In a hospital team.',"Technologists run the platforms, bioinformaticians sort the data, and the scientist discusses the finding with them and with the clinic.",'genc:uk-gep'),
('The week.',"84~\\% of US geneticists work more than 40 hours, though 80~\\% have a regular schedule. In the UK it is 38 to 40, with some evenings and weekends.",'genc:us-ctx, genc:uk-ncs')],
routes=[("A second degree is close to the rule. In the US 32~\\% of the answers ask for a master's, 20~\\% for a doctorate and 36~\\% for training after it; British employers may expect a doctorate held or under way.",'genc:us-edu, genc:uk-ncs'),
('Which degree.',"Genetics exists as a degree of its own, but biology, biochemistry and molecular biology lead to the same master's courses.",'genc:uk-ncs'),
('The hospital route.',"In the UK it passes through the scientist training programme, with a speciality in genomics, a salary at band 6 and a funded master's degree.",'genc:uk-ncs, scist:uk-stp'),
('The research route.',"French research engineers are recruited with a master's or an engineering degree. India's medical research council accepts genetics, medical genetics and molecular genetics for its national examination.",'scipay:fr-itcorps, scipay:in-icmrb'),
('Moving between countries.',"No licence was found for research. In British hospitals clinical scientists are on a statutory register.",'scist:uk-stp')],
fig1=routes(['Upper-secondary\\\\ certificate','Life-science degree','Laboratory\\\\ technologist',"Master's or hospital\\\\ training",'Geneticist','Doctorate','Research group\\\\ leader']),
fig1led='genc:uk-ncs, genc:us-edu, genc:uk-gep, scist:uk-stp',fig1cap='From school to the first post. The doctorate opens the direction of research.',
rt=dict(fr=("Master's or engineering degree",'5 years','competition of the research bodies','scipay:fr-itcorps'),nl=('\\nodata','\\nodata','\\nodata','genc:nl-est-0'),es=("\\loc{Grado}, any science",'\\nodata','test, written papers, practical case','scipay:es-opi'),
pt=('\\nodata','\\nodata','\\nodata','genc:pt-est-0'),br=('\\nodata','\\nodata','\\nodata','genc:br-est-0'),**{'in':("Master's in genetics",'\\nodata','national examination; 35 years old at most','scipay:in-icmrb'),
'id':('\\nodata','\\nodata','\\nodata','genc:id-est-0'),'sa':('\\nodata','\\nodata','\\nodata','genc:sa-est-0'),'us':("Master's (32~\\%) or doctorate and after (56~\\%)",'\\nodata','\\nodata','genc:us-edu'),
'uk':("Life-science degree or master's in genetics",'\\nodata','3 A levels with a science','genc:uk-ncs')}),
sel=[('Hospital posts.',"The British training programme had 780 applicants for 16 posts in genomics in 2026, 948 for 12 in cancer genomics, and 535 for 8 in the bioinformatics of genomics.",'scist:uk-stp26'),
('Research posts.',"84~\\% of US geneticists call their field highly or extremely competitive. Spain's research council opened 49 places in the life sciences, plant experiments and cell biology together in its competition of December 2025.",'genc:us-ctx, scipay:es-opi'),
('The first degree.',"At Cambridge 576 of the 2,644 applicants in natural sciences took up a place in 2025. The Complutense in Madrid admitted to biology with 9.936 out of 14.",'scist:uk-cam-ns, scist:es-mad')],
st=dict(fr=('Lycée agricole de Toulouse-Auzeville, \\loc{BCPST}','35 places, 1,628 applicants (2026)','scist:fr-bcpst-auzeville'),nl=('Universiteit Utrecht, \\loc{Biologie}','no limit on places stated','scist:nl-uu-bio'),
es=('Universidad Politécnica de Madrid, \\loc{Biotecnología}','cut-off mark 12.728 out of 14 (2025--2026)','scist:es-mad'),pt=('Universidade de Lisboa, \\loc{Biologia}','174 places; last placed 155.5 out of 200 (2026--2027)','scist:pt-ul-biologia'),
br=('Unesp, \\loc{Ciências Biomédicas}','32 places (2026), 27.3 applicants a place at the exam before','scist:br-unesp'),**{'in':('Medical research council, Scientist~B','25 posts, all subjects (2026)','scipay:in-icmrb'),
'id':('Universitas Indonesia, \\loc{Biologi}','7.36~\\% of applicants admitted (2026)','scist:id-ui'),'sa':('\\nodata','\\nodata','genc:sa-est-0'),'us':('Cal Poly, San Luis Obispo, science and mathematics','30.3~\\% of applicants selected (2025)','scist:us-calpoly-sci'),
'uk':('NHS training programme, genomics','780 applicants, 16 posts (2026)','scist:uk-stp26')}),
meas="Base pay of a geneticist without a doctorate, counted from the first post. France: research engineer of the national research centre, without bonuses. Netherlands and Portugal: the degree scales of the public service, assumed. Spain: a technical research post of the national research council. Brazil: graduate staff of public biomedical research, assumed. India: scientist of the medical research council. Indonesia and Saudi Arabia: no pay found; civil-service scales assumed. US: percentiles of the biological scientists without a box of their own. UK: the careers service, starter to experienced pay. Twenty-nine cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled='scipay:fr-ir, '+E4('nl')+', scipay:nl-rijk, scipay:es-csic, genc:es-est-0, genc:es-est-2-3, scipay:pt-ts, '+E4('pt')+', scipay:br-tecbio, '+E4('br')+', scipay:in-icmrb, scipay:in-l10, '+E4('id')+', '+E4('sa')+', '+E4('us')+', genc:uk-ncs, genc:uk-est-2-3, genc:uk-est-5, genc:uk-est-10',
pay=[('Britain pays the speciality.',"The careers service gives a geneticist \\gbp{35000} at the start and \\gbp{58000} with experience, against \\gbp{24000} and \\gbp{40000} for a biologist.",'genc:uk-ncs, biol:uk-ncs'),
('France.',"A research engineer starts at \\eur{2289.09} a month before bonuses and ends the first class at \\eur{4110.52}.",'scipay:fr-ir'),
('With a doctorate.',"France's public researchers start at \\eur{2358.01} a month, and India's research associates at \\inr{58000} plus house rent.",'phys:fr-crcn, phys:in-ra')],
cond=[('Indoors.',"92~\\% of US geneticists spend every day in a building with a controlled climate.",'genc:us-ctx'),
('Chemicals.',"16~\\% meet hazardous conditions every day, a further 24~\\% every week, 12~\\% never.",'genc:us-ctx'),
('Exactness.',"72~\\% call it extremely important.",'genc:us-ctx'),
('Freedom.',"64~\\% have a lot of freedom in their decisions, and the other 36~\\% some.",'genc:us-ctx')],
fig2=moves(['Geneticist','Senior scientist','Laboratory\\\\ supervisor','Clinical study\\\\ manager'],['Bioinformatician','Forensic scientist','Genetic\\\\ counsellor','University\\\\ lecturer']),
fig2led='genc:uk-ncs-day',fig2cap='Common moves, after the British careers service. Dashed: careers that use the same knowledge.',
lead=[('Beyond the laboratory.',"Agricultural science and medical ethics are two other fields to which geneticists move.",'genc:uk-ncs-day')],
rel=["\\textbf{Molecular biologist} (\\cref{ch:molecular-biologist}): studies how a gene works inside the cell.","\\textbf{Biochemist} (\\cref{ch:biochemist}): studies the proteins that the genes describe.","\\textbf{Forensic scientist} (\\cref{ch:forensic-scientist}): compares DNA for the courts.","\\textbf{Genetic counsellor} (Book~5): explains the result to the family.","\\textbf{Bioinformatician} and \\textbf{plant scientist} (this book): the data, and the field."],
prompt="""A research greenhouse with a glass roof in soft morning light, medium shot from the side: a geneticist, a man in his sixties of South
Asian appearance with grey hair and a short grey beard, wearing an open white laboratory coat over a plain shirt, stands at a
waist-high bench between two rows of young wheat plants in identical small black pots, one row tall and pale green, the other
short and dark green, and gently holds a leaf of the short row between two fingers. Next to him a woman in her thirties of
Latin American appearance, in a white laboratory coat and thin gloves, cuts a tiny piece of leaf with small scissors over an
open tube rack. A closed plain notebook and a pencil lie on the bench. No labels, signs, plant tags with writing, logos or
lettering anywhere; no screens. Curious, calm, everyday. Realistic scene; ordinary natural faces, not any real person, no
readable text, no logo.""")
chapter(d)
