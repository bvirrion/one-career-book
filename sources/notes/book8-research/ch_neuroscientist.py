from mkch import *
from paylib import RESLED
p='nrsc'
E4=lambda cc:', '.join(f'{p}:{cc}-est-{x}' for x in ('0','2-3','5','10'))
d=dict(slug='neuroscientist',title='Neuroscientist',no=12,prefix='nrsc',codes='O*NET-SOC 19-1042.00 (nearest); ISCO-08 2131; SOC 2020 2112',art='a neuroscientist',plural='neuroscientists',
img='neuroscientist-eeg',cap='Fitting a cap of electrodes before a recording: the brain is measured while its owner looks at pictures.',
glance=[('The job','Studies the brain and the nerves, from single cells to behaviour, mostly in research.','nrsc:uk-man, nrsc:in-nbrc, nrsc:us-sfn'),
('Route in','A degree in a life science, medicine, psychology or engineering, then a doctorate.','nrsc:in-nbrc, nrsc:uk-man, nrsc:us-edu'),
('Licence','None found for research; treating patients is the work of physicians and psychologists, who have their own.','nrsc:uk-man, nrsc:in-nbrc'),
('Pay',r"After the doctorate, from \usd{2916} a year (Indonesia) to \usd{64800} (US); ten years on, from \usd{3848} to \usd{103410}.",'phys:id-pns, phys:id-tf, nrsc:us-est-0, nrsc:us-est-10'),
('Hours',r"Full time; 48~\% of US medical scientists, the nearest group, work more than 40 a week.",'nrsc:uk-man, nrsc:us-ctx'),
('Status','Employee of a university, institute or hospital, long on fixed-term contracts; some in industry.','nrsc:uk-man, nrsc:in-nbrc, nrsc:es-ryc, nrsc:us-ind')],
job=[("The brain cannot be opened to see a thought, so it is approached from several sides at once: its cells, its circuits, its electrical activity and the behaviour that results.",'nrsc:uk-man, nrsc:in-nbrc'),
('Cells.',"India's brain research centre looks for a researcher to follow the cells that build the cortex and to find out how they go wrong in autism. The tools are cultures, a confocal microscope and the editing of genes.",'nrsc:in-nbrc'),
('Circuits.',"In Manchester the question is sleep: how does the immune system shape the small region of the brain that decides between sleeping and waking? Electrodes record the signals of the nerve cells.",'nrsc:uk-man'),
('Behaviour.',"The Manchester project works with mice: delicate surgery, then tests of how the animals behave.",'nrsc:uk-man'),
('Papers and money.',"The result has to be published, and the next project has to be paid for. Applications for grants, judged by other scientists, are part of the job at every level above the doctorate.",'nrsc:us-sfn, nrsc:uk-man')],
people='62/91/79, 49/86/68, 23/64/43, 32/71/52, 30/69/50',reason=(121,12,119,12),why='holders of a doctorate from many first degrees',
day=[('An experiment.',"Techniques and apparatus are chosen or developed for the question, then the data are collected and analysed. New methods have to be learnt all through the career.",'nrsc:uk-man, nrsc:us-sfn'),
('The group.',"Doctoral students and younger researchers are guided along the way, and a talk at a conference or a poster is prepared with them.",'nrsc:us-sfn'),
('Teaching.',"How much depends on the place: a great deal in a small college, little in a medical school, where the students are mostly those of the laboratory.",'nrsc:us-sfn'),
('Inside.',"94~\\% of US medical scientists spend every day in a building with a controlled climate, and 66~\\% sit for about half of the time.",'nrsc:us-ctx'),
('The week.',"48~\\% of them work more than 40 hours, 46~\\% work 40. A deadline is felt every day by 16~\\% and every week by another 38~\\%.",'nrsc:us-ctx')],
routes=[("People come to the brain from many first degrees. The Indian post accepts a doctorate in science or in engineering, or a medical degree; the one in Manchester names neuroscience, behavioural sciences and sleep.",'nrsc:in-nbrc, nrsc:uk-man'),
('The doctorate.',"It is the entry ticket to research. It is paid at least \\eur{2300} a month in France, and \\eur{3204} in the first year at a Dutch university; Portugal gives a grant of \\eur{1359.64}.",'phys:fr-doc, phys:nl-phd, phys:pt-grant'),
('The years of contracts.',"Eighteen months in Manchester, one year renewable for two at the Indian centre: the first posts are short. A permanent post is looked for in the meantime.",'nrsc:uk-man, nrsc:in-nbrc'),
('Without a doctorate.',"25~\\% of the US answers put the entry level of medical scientists at a master's, 36~\\% at the doctorate, 25~\\% at training after it.",'nrsc:us-edu'),
('Moving between countries.',"Research posts are advertised worldwide. Spain's Ramón y Cajal contracts drew applicants from 33 countries in 2025, and none of the posts read for this chapter asks for a licence.",'nrsc:es-ryc')],
fig1=routes(['Upper-secondary\\\\ certificate','Degree in a life science,\\\\ psychology, engineering','Degree in\\\\ medicine',"Master's",'Doctorate in\\\\ neuroscience','Research group\\\\ leader','Postdoctoral\\\\ contracts'],doc=True),
fig1led='nrsc:in-nbrc, nrsc:uk-man, nrsc:us-edu, nrsc:us-sfn',fig1cap='From school to a research group. The years of contracts lie between the doctorate and a stable post.',
rt=dict(fr=('Doctorate, then competition for the research bodies','3 years (doctorate)','competition','phys:fr-doc, phys:fr-crcn'),nl=("Master's, then doctorate",'\\nodata','vacancy, as an employee','phys:nl-phd'),
es=('Doctorate, then national contracts','1--4 years (paid contract)','national calls','phys:es-predoc, nrsc:es-ryc'),pt=('Doctorate with a national grant','\\nodata','national call','phys:pt-grant'),br=('Doctorate with a national grant','\\nodata','\\nodata','phys:br-grants'),
**{'in':('PhD in science or engineering, or a medical degree','\\nodata','vacancy; 40 years old at most','nrsc:in-nbrc'),'id':('\\nodata','\\nodata','\\nodata','phys:id-pns'),'sa':('\\nodata','\\nodata','\\nodata','phys:sa-fac'),
'us':("Doctorate (36~\\%) or master's (25~\\%)",'\\nodata','\\nodata','nrsc:us-edu'),'uk':('PhD in neuroscience or a related field','\\nodata','vacancy','nrsc:uk-man')}),
sel=[('The stable post.',"This is the narrow gate. Spain gave 494 Ramón y Cajal contracts for 2,725 applications in all sciences in its 2025 call, 18~\\%; those who succeeded were 36 to 38 years old on average.",'nrsc:es-ryc'),
('In the US.',"The learned society of the field reckons that about a quarter of new doctors find a post that can become permanent; it was a third in 1993. The 181,000 jobs of medical scientists include many outside the university.",'nrsc:us-sfn, nrsc:us-ind'),
('The first degree.',"Biomedical sciences, a common start, are selective: Edinburgh made offers to 37~\\% of its applicants from the rest of the UK in 2025, and Unesp in Brazil had 27.3 applicants for each place.",'scist:uk-edin-bmed, scist:br-unesp')],
st=dict(fr=('Lycée Saint-Louis, Paris, \\loc{BCPST}','144 places, 3,972 applicants (2026)','scist:fr-bcpst-stlouis'),nl=('Universiteit Utrecht, \\loc{Biologie}','no limit on places stated','scist:nl-uu-bio'),
es=('Ramón y Cajal contracts, all fields','2,725 applications, 494 contracts (2025 call)','nrsc:es-ryc'),pt=('Universidade de Lisboa, \\loc{Bioquímica}','70 places; last placed 145.5 out of 200 (2026--2027)','scist:pt-ul-bioquimica'),
br=('Unesp, \\loc{Ciências Biomédicas}','32 places (2026), 27.3 applicants a place at the exam before','scist:br-unesp'),**{'in':('Institutes of science education and research','2,343 seats, all sciences (2027)','scist:in-iiser'),
'id':('Universitas Indonesia, \\loc{Biologi}','7.36~\\% of applicants admitted (2026)','scist:id-ui'),'sa':('\\nodata','\\nodata','phys:sa-fac'),'us':('Cal Poly, San Luis Obispo, science and mathematics','30.3~\\% of applicants selected (2025)','scist:us-calpoly-sci'),
'uk':('University of Edinburgh, Biomedical Sciences','755 applications, 279 offers (rest of the UK, 2025)','scist:uk-edin-bmed')}),
meas="Base pay of a researcher in neuroscience, counted from the first post after the doctorate. Public research pays all sciences on the same scales: contract and permanent researchers in France, postdocs and researchers of the Dutch universities, national contracts in Spain, the research career in Portugal, professors and institute researchers in Brazil, research associates in India, researchers of the state in Indonesia, assistant professors in Saudi Arabia. US: national percentiles of medical scientists, the nearest group. UK: a post advertised in Manchester, then the scale of another university. Seven cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=RESLED+', nrsc:in-nbrc, nrsc:in-est-5, nrsc:in-est-10, '+E4('us')+', nrsc:uk-man, phys:uk-york, nrsc:uk-est-2-3',
pay=[('The same scale for all.',"A French public researcher starts at \\eur{2358.01} a month whatever the science, plus a yearly bonus of \\eur{4800}.",'phys:fr-crcn, phys:fr-ripec'),
('The first contract.',"Manchester offered \\gbp{37694} a year in October 2026. The Indian centre pays \\inr{58000} a month, to which house rent is added.",'nrsc:uk-man, nrsc:in-nbrc'),
('Outside the university.',"Half of the US medical scientists earn less than \\usd{103410} a year. The median is \\usd{125700} in research firms and \\usd{98620} in hospitals.",'bls:medical-scientists')],
cond=[('Uncertainty.',"Contracts of one to three years follow one another, sometimes in several countries.",'nrsc:uk-man, nrsc:in-nbrc, phys:uk-prog'),
('Hazards.',"36~\\% of US medical scientists face hazardous conditions every day; the others mostly less than once a week.",'nrsc:us-ctx'),
('Freedom.',"41~\\% have a lot of freedom in their decisions and 59~\\% some.",'nrsc:us-ctx'),
('Living animals.',"Work with mice, surgery included, is asked for in Manchester; the Indian post counts it as an advantage.",'nrsc:uk-man, nrsc:in-nbrc')],
fig2=moves(['Doctoral\\\\ student','Postdoctoral\\\\ researcher','Group leader','Professor or head\\\\ of an institute'],['Industrial\\\\ research','Clinical trials','Data science','Science\\\\ administration']),
fig2led='nrsc:us-sfn, nrsc:uk-man, phys:uk-prog',fig2cap='The academic ladder. Dashed: common exits after the doctorate or the first contracts.',
lead=[('Away from the bench.',"With seniority the scientist teaches less and experiments less: writing grants, guiding others and managing the research fill the time.",'nrsc:us-sfn')],
rel=["\\textbf{Neurologist} (Book~5): the physician who treats the diseases of the nerves.","\\textbf{Molecular biologist} (\\cref{ch:molecular-biologist}): studies the genes and the cells that neuroscience often starts from.","\\textbf{Clinical research associate} (\\cref{ch:clinical-research-associate}): follows the trials of new treatments.","\\textbf{Physicist} and \\textbf{statistician} (Book~7): the signals, the images and the numbers.","\\textbf{Immunologist} and \\textbf{bioinformatician} (this book): neighbours in the same institutes."],
prompt="""A quiet university research room, medium shot from the side: a neuroscientist, a woman in her forties of South Asian appearance with
shoulder-length dark hair, in a plain grey pullover, stands behind a seated volunteer, a young man in his twenties of
Northern European appearance, and gently adjusts a soft white cap with many small round electrodes and thin coloured wires on
his head. The volunteer sits relaxed in a comfortable chair, hands on his knees, looking ahead. A small amplifier box with no
markings stands on the table beside a roll of paper towels and a small jar of clear gel. Soft daylight through blinds, pale
walls with sound-absorbing panels. No labels, signs, logos or lettering anywhere; no screens. Friendly, careful, calm.
Realistic scene; ordinary natural faces, not any real person, no readable text, no logo.""")
chapter(d)
