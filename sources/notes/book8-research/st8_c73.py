from h import *
from fin import fin
S='forester'; p='forst'
c=C(S,p,'forester',73,intro="Pay counts from the first post as a trained forester. Shared rows: `forwk`, `farmp`, `farmst`, `scipay`, `scist`, `ecolo`, `prang`.\nCodes (not printed): O*NET-SOC 19-1032.00; ISCO-08 2132, 3143; SOC 2020 1212, 2112; ROME A1204, A1303; CBO 2221.\nNot read: digital.ucas.com (403), vie-publique.fr (empty body).")
s=c.src; r=c.row
L='L\'Aventure du vivant (French Ministry of Agriculture), job page, '; U='https://www.laventureduvivant.fr/metiers/'
s('FR-LAV-TECF',L+'forest technician',U+'technicien-forestier')
s('FR-LAV-INGF',L+'forest engineer',U+'ingenieur-forestier')
s('FR-ONF-FONT','Choisir le service public, ONF, territorial forest technician, Fontainebleau, AGRI_2026-16073','https://choisirleservicepublic.gouv.fr/offre-emploi/AGRI_2026-16073/')
s('FR-PS26-FOR-MEYM','Parcoursup 2026, École forestière de Meymac, two-year technician course in forest management','https://dossierappel.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod=3161')
s('UK-FE-RES','Forestry England, vacancy, Resilience Project Forester, closing 26 July 2026','https://jobs.forestryengland.uk/members/modules/job/detail.php?record=675')
s('UK-FE-HEAD','Forestry England, vacancy, Head of Forestry and Timber, Yorkshire, closing 16 March 2026','https://careers.forestryengland.uk/jobs/job/Head-of-Forestry-and-Timber-Yorkshire/495')
s('US-ONET-FORSTR','O*NET OnLine, Foresters','https://www.onetonline.org/link/summary/19-1032.00')
s('NL-CAO-BOS','FNV, agreement Bos en Natuur, part for forestry, 1 July 2026 to 30 June 2028','https://www.fnv.nl/getmedia/fe73897f-8061-4f9a-85a5-bea69619e544/748-bos-en-natuur-bosbouw-cao-01-07-2026-tm-30-06-2028-v11092026.pdf')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: ANEFA and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
r('fr-tech','France, forest technician: writes the management plan from the history of the forest, soil, plants and climate; plans and supervises work; explains rules and methods to owners; marks trees to be cut; writes the sale sheet with number, species, volume and an estimated price, negotiates in private forests; checks sites, theft and damage, certifies the end of the work; public officers may report offences; works for the state forest office, ministry, chambers, cooperatives, firms','list','text','FR-LAV-TECF')
r('fr-tech2','France, forest technician: mostly outdoors, above all in winter when trees are marked, with much office work too; very independent under an engineer or owner; long walks in all weathers; costs, profitability, reports, plans; negotiation; promotion by competition or seniority to principal and chief technician, then engineer; in private firms engineer or expert','list','text','FR-LAV-TECF')
r('fr-eng','France, forest engineer: decides on fellings and planting, plans for 10 or 15 years, counts of plants and animals, reserves, fire, floods, landslides, dieback and pests; paths, picnic sites and roads for the public; half office, half forest; leads staff, meets owners, buyers, contractors and mayors; ministries, regions, state forest office, cooperatives, wood industry, experts, parks, NGOs, research, FAO; ten years to the next grade in public service','10-15; 10','years','FR-LAV-INGF')
r('fr-font','France, state forest office, Fontainebleau, end of 2026: unit of 18 territorial technicians on 18 beats, 24,300 ha of state forests and 900 of other public forests; 2,500 ha of reserves; near 15 million visits a year; beat of 1,592 ha, 1,504 of them with forestry; oaks and conifers on rocky ground, risk of fire, camp sites, hunting lot; follows fellings from plan to reception, draws up a programme of work, checks boundaries, records offences; two-year technician diploma in forest management or experience; forest, hunting and environment law','18; 24300; 2500; 15; 1592; 1504','technicians; ha; million visits','FR-ONF-FONT')
r('fr-meym','France, Parcoursup 2026, École forestière de Meymac, forest management: places; applicants; ranked; chose to enrol','59; 468; 382; 44','places; candidates','FR-PS26-FOR-MEYM')
r('uk-fe','England, Forestry England, July 2026: project forester for resilience, 33,854 a year, 37 hours, fixed term to March 2029; programme to restore ancient woodland sites and make forests more resistant; district of 30,000 ha, near 150,000 tonnes of timber a year, seven visitor centres, 2.5 million visits; 25 days of holiday rising to 30; pension contribution 28.97 per cent on average','33854; 37; 30000; 150000; 2.5; 25-30; 28.97','GBP a year; hours; ha; tonnes; million; days; per cent','UK-FE-RES')
r('uk-head','England, Forestry England, March 2026: head of forestry and timber for Yorkshire, 48,765 to 52,557, permanent, 37 hours; leads timber trade and forest management; certification, climate change, safety; interview with a technical test and questions sent beforehand','48765-52557','GBP a year','UK-FE-HEAD')
r('uk-ben','England, Forestry England: continual professional development, individual learning plans, sponsored membership of professional bodies','list','text','UK-FE-RES; UK-FE-HEAD')
r('us-task','United States, foresters: short and long-term plans, cutting programmes and timber sales, ways to cut and remove wood with least waste and damage, contracts, inspection, supervision, advice to owners, firefighters, agencies; soil and vegetation maps, growth and value of timber; sites prepared by burning, bulldozer or herbicide; habitats, soil and water; fire fighting; public programmes','list','text','US-ONET-FORSTR')
r('nl-bas','Netherlands, forestry agreement: the forest manager (bosbaas) runs the forest firm day to day when the owner is away; group V, a month from 1 September 2026: 3,283.91 at 0 years, 3,432.07 at 2, 3,498.35 at 3, 3,637.72 at 5, 3,705.16 at 6 and after','3283.91; 3432.07; 3498.35; 3637.72; 3705.16','EUR a month','NL-CAO-BOS')
r('pt-tec','Portugal, forest and farm contractors, technicians and graduates: 1,072 a month in the first year, 1,138 after','1072; 1138','EUR a month','PT-BTE26')
four(c,'fr',(1944.50,(2087.26,2215.25),2215.25,2550),'month',12,2026,'SSSS','ecolo:fr-iae','State engineers of agriculture and environment, to whom forest engineers in public service belong; index pay without bonuses.')
four(c,'nl',(3283.91,(3432.07,3498.35),3637.72,3705.16),'month',12,2026,'AAAA','forst:nl-bas','Forestry agreement, forest manager, group V; holiday allowance left out.')
four(c,'es',(22224.26,22224.26,28664.12,28664.12),'year','',2024,'AAEE',('ecolo:es-ing',)*4,'Agreement of engineering and technical-study companies, graduate.',('','','level 1 of the agreement assumed','level 1 of the agreement assumed'),desc=('','','level 1 of the agreement (ecolo:es-ing), assumed','level 1 of the agreement, assumed'),src='ES-ING-24',unit='EUR a year')
four(c,'pt',(1072,1138,1138,1138),'month',14,2026,'AAAA','forst:pt-tec farmp:pt-anefa','Agreement of forest and farm contractors, technicians and graduates; 14 payments, meal allowance left out.')
four(c,'br',((9011,9736),(9686.60,10851),(10514,11360),(12288.40,13277)),'month',13,2026,'SSSS','scipay:br-ambns ecolo:br-law','Federal environment bodies, environment analyst, one step a year; 13 payments.')
four(c,'in',(35400,(37600,38700),41100,47600),'month',12,2026,'EEEE',('scipay:in-l6 prang:in-ladder',)*4,'Range officer in a territorial forest service, basic pay without allowances.',('level 6 of the central table assumed for level 6B',)*4,desc=('level 6, cell 1 (scipay:in-l6), for the range officer of prang:in-ladder','level 6, cells 3 and 4','level 6, cell 6','level 6, cell 11'),src='IN-7CPC-RULES',unit='INR a month')
four(c,'id',(2785700,(2873500,2964000),3089300,(3390500,3533900)),'month',12,2024,'SSEE',('scipay:id-hutan scipay:id-pns3',)*4,'Forest service of the state, degree entrant, basic pay without allowances.',('','','promotion at the earliest date assumed','promotion at the earliest date assumed'),desc=('','','grade III/b after 4 years (scipay:id-pns3), assumed','grade III/b to III/c after 10 years, assumed'),src='ID-BKN-PP5',unit='IDR a month')
four(c,'sa',(7010,(7740,8105),8835,10660),'month',12,2024,'EEEE',('scipay:sa-g7',)*4,'General civil-service scale, basic pay.',('grade 7 assumed',)*4,desc=('grade 7, step 1 (scipay:sa-g7), assumed','grade 7, steps 3 and 4','grade 7, step 6','grade 7, step 11'),src='SA-PSAU-GEN',unit='SAR a month')
four(c,'us',(50790,62710,76400,91640),'year','',2025,'EEEE',('farmp:us-w2',)*4,'National wages of foresters.',('10th percentile','25th percentile','median','75th percentile'),desc=('10th percentile of foresters (farmp:us-w2)','25th percentile','median','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(33854,33854,(33854,48765),(48765,52557)),'year','',2026,'SSEE',('forst:uk-fe','forst:uk-fe','forst:uk-fe forst:uk-head','forst:uk-head'),'Forestry England, project forester, 37 hours.',('','','between forester and head of forestry','post of head of forestry assumed'),desc=('','','between the forester\'s post and the head of forestry (forst:uk-fe, forst:uk-head)','head of forestry and timber (forst:uk-head), assumed'),src='UK-FE-HEAD',unit='GBP a year')
d=dict(slug=S,title='Forester',no=73,prefix=p,codes='O*NET-SOC 19-1032.00; ISCO-08 2132, 3143; SOC 2020 1212, 2112; ROME A1204, A1303; CBO 2221',art='a forester',plural='foresters',
img='forester-marking',cap='A dot of paint, and the tree is part of the next sale.',
glance=[('The job','Plans, marks, sells and protects the trees of a forest, for its owner or the state.','forst:fr-tech, forst:us-task'),
('Route in','A two-year technician course or a degree in forestry.','forst:fr-font, scist:pt-ul-florestal'),
('Licence','None for the title; public posts by competition.','forst:fr-tech2'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 a week at Forestry England; outdoors most in winter.','forst:uk-fe, forst:fr-tech2'),
('Employers','State forest services, owners\' cooperatives, timber firms, parks.','forst:fr-tech, forst:fr-eng')],
job=[("A forester decides what happens to a forest: what is cut, what is planted, what is left alone. The plan on the desk runs for ten or fifteen years.",'forst:fr-eng, forst:fr-tech'),
('Adviser.',"Private owners, towns, fire services and firms ask foresters what to do with their woods. In France technicians also hold meetings on new rules and methods.",'forst:us-task, forst:fr-tech'),
('Knowing the forest.',"Which trees stand where, how old, how thick, on what soil? What happened here before? The plan starts with an inventory and with the history of the place.",'forst:fr-tech, forst:us-task'),
('Marking.',"In winter the forester walks from trunk to trunk and marks those that will go. Some go to make room for the better ones. Others stay for good, because a species or a corner of the forest is to be protected.",'forst:fr-tech, forst:fr-eng'),
('Selling.',"Before an auction every lot gets a sheet: number of trees, species, volume, deadline, estimated price. In private forests the forester also bargains with the buyers.",'forst:fr-tech'),
('Work on site.',"Contractors plant, thin and fell. The forester decides how the wood leaves with the least damage to soil and streams, visits, and signs at the end that all is in order.",'forst:us-task, forst:fr-tech'),
('Protecting.',"Pests and dieback, fire, floods, landslides, but also illegal clearing and stolen trees. Sworn foresters in public service can report an offence.",'forst:fr-eng, forst:fr-tech'),
('New forests.',"Choosing the species, preparing the ground, watching over the nursery and the first years. In the United States that can mean controlled burning before planting.",'forst:us-task'),
('Wildlife and water.',"Counting plants and animals, setting up a reserve, keeping hunting within its limits.",'forst:fr-eng, forst:fr-font'),
('People.',"Around Fontainebleau there are 15 million visits a year. Paths, camp sites, talks with the mayor: that is forestry too.",'forst:fr-font, forst:fr-eng')],
people='40/72/56, 44/80/62, 46/80/64, 36/76/56, 26/62/44',reason=(108,12,110,12),why='weighing timber, nature and visitors over decades',
day=[('7.45.',"January. Beat 11, minus four. Paint can in the inside pocket so that it does not freeze.",'forst:fr-tech2'),
('8.10.',"This one? Crown thin, two better neighbours. A dot at chest height, a dot at the foot. Next.",'forst:fr-tech'),
('10.30.',"An old oak with holes. Three points in a triangle: stays. The colleague writes it down.",'forst:fr-eng'),
('11.50.',"A mountain biker asks why trees are being killed. Ten minutes, two mittens, one nod.",'forst:fr-eng, forst:fr-font'),
('13.15.',"Office. 412 trees, 380 cubic metres. The price of the last sale, minus the steep slope.",'forst:fr-tech'),
('14.40.',"The contractor wants to start on Monday. After this rain? The machine stays on the hard road until it freezes.",'forst:us-task, forst:fr-tech'),
('16.00.',"Town hall. The mayor would like a picnic site and no more puddles. A map comes out.",'forst:fr-eng'),
('17.20.',"On the way home, stop at the new planting. Something has eaten the tops. Fence.",'forst:fr-tech')],
routes=[("Two ladders lead to the same forest. One starts with a technician course and goes up by practice; the other starts at university and goes out into the wood.",'forst:fr-tech2, forst:fr-eng'),
('Technician.',"In France the two-year course in forest management after secondary school is the usual ticket. The state forest office asks for it, or for proven experience.",'forst:fr-font'),
('Degree.',"Forestry is a subject of its own at some universities: at Lisbon with natural resources, at Gadjah Mada in Yogyakarta, at Unesp in São Paulo state as forest engineering.",'scist:pt-ul-florestal, scist:id-ugm, scist:br-unesp'),
('Applied degree.',"In the Netherlands Van Hall Larenstein teaches forest and nature management over four years. 78 per cent of the graduates with a job work in their field.",'scist:nl-bnb'),
('Up from the ranks.',"In Ladakh in northern India a forest guard with a degree can become a forester after four years, and beyond that lies the post of range officer.",'prang:in-ladder'),
('Competitions.',"State forest services choose by examination. In France a technician can later sit the competition for engineer.",'forst:fr-tech2'),
('What the studies cover.',"Soil, plants and climate, tree species and their pests, measuring wood, law, accounts, maps and computers. The Fontainebleau post asks for forest, hunting and environmental law.",'forst:fr-tech, forst:fr-tech2, forst:us-task, forst:fr-font'),
('Britain.',"Apprenticeships go up to a degree as professional forester, for those who prefer to earn while they learn.",'forwk:uk-ncs')],
fig1=routes(['Secondary\\\\ school','Two-year course,\\\\ forest management','Forest guard or\\\\ worker','Degree in\\\\ forestry','Forester','Head of\\\\ district','Independent\\\\ expert']),
fig1led='forst:fr-font, forst:fr-eng, prang:in-ladder',fig1cap='Usual routes to a beat of one\'s own.',
rt=dict(fr=(r"\loc{BTSA Gestion forestière}; engineering degree",'2 years; 5 years','secondary school','forst:fr-meym, forst:fr-font'),
nl=(r"\loc{hbo Bos- en Natuurbeheer}",'4 years','secondary school or mbo','scist:nl-bnb'),
es=("degree in forest engineering",'4 years','cut-off mark 5.404 of 14 at Madrid','scist:es-mad'),
pt=("degree in forest engineering and natural resources",'3 years','last mark 127.8 of 200 at Lisbon','scist:pt-ul-florestal'),
br=("forest engineering",'5 years','entrance examination, 1.8 a place at Unesp','scist:br-unesp'),
**{'in':("forest service, from guard or by examination",'in steps','class 12 for guards; a degree above','prang:in-guard, prang:in-ladder')},
id=("degree in forestry",'4 years','own or national test','scist:id-ugm, dev:id-s1'),
sa=("degree in agriculture",'4 years','national tests','dev:sa-bach'),
us=("bachelor's degree in forestry",'4 years','admission by file','forst:us-task'),
uk=("degree, or degree apprenticeship",'3 to 4 years','A levels, or GCSEs and A levels','forwk:uk-ncs')),
sel=[('France, technician course.',"468 people applied for the 59 places at the forestry school of Meymac in 2026. It ranked 382 of them, and 44 came. At Besançon 305 applied for 17 places; 92 could have had an offer and 16 enrolled. Nogent-sur-Vernisson had 274 applicants for 36.",'forst:fr-meym, farmst:fr-fs, farmst:fr-fn'),
('Lisbon.',"20 places. The last student admitted in the first round of 2026 had 127.8 of 200.",'scist:pt-ul-florestal'),
('São Paulo state.',"Forest engineering at Unesp has 32 places and drew 1.8 candidates for each: far easier to enter than agronomy, with up to 6.8.",'scist:br-unesp'),
('Madrid.',"The cut-off mark for forest engineering was 5.404 of 14, which is just above a pass.",'scist:es-mad'),
('Indonesia.',"300 places a year in forestry at Gadjah Mada. The ministry's great recruitment of 2026 included 1,136 posts for controllers of forest ecosystems and 1,147 for advisers.",'scist:id-ugm, scipay:id-hutan'),
('Who gets on.',"French employers look for stamina, independence and a talent for negotiating.",'forst:fr-tech2'),
('Getting the first post.',"Forestry England sends its questions ahead of the interview and adds a short technical test. Dutch graduates needed eleven months on average to find a substantial job.",'forst:uk-head, scist:nl-bnb')],
st=dict(fr=('Meymac; Nogent-sur-Vernisson; Besançon','59; 36; 17 places, 274 to 468 applicants each','forst:fr-meym, farmst:fr-fn, farmst:fr-fs'),
nl=('Van Hall Larenstein','73 per cent go straight on to the second year','scist:nl-bnb'),
es=('Universidad Politécnica de Madrid','cut-off 5.404 of 14','scist:es-mad'),
pt=('Universidade de Lisboa','20 places, last mark 127.8 of 200','scist:pt-ul-florestal'),
br=('Unesp','32 places, 1.8 candidates a place','scist:br-unesp'),
**{'in':('State and territorial forest services','no figure found','prang:in-ladder')},
id=('Universitas Gadjah Mada','300 places','scist:id-ugm'),
sa=('Universities, agriculture','no figure found','dev:sa-bach'),
us=('State universities, forestry','no figure found','forst:us-task'),
uk=('Universities and degree apprenticeships','no figure found','forwk:uk-ncs')),
meas="Pay before tax of foresters in public service or under a forest agreement; basic pay without bonuses in the state scales. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('State scales.',"Many foresters work for the state, and its scale sets their pay. A French state engineer starts at \\eur{1944.50} a month before bonuses and stands at \\eur{2550} after eight years.",'ecolo:fr-iae'),
('Brazil.',"The federal environment bodies pay their analysts between \\brl{9011} and \\brl{9736} a month at the start. The posts ask for a degree, not for one in forestry only.",'scipay:br-ambns'),
('England.',"Forestry England offered \\gbp{33854} for a project forester in July 2026 and \\gbp{48765} to \\gbp{52557} for the head of forestry and timber in Yorkshire. On top comes a pension contribution of almost 29 per cent on average.",'forst:uk-fe, forst:uk-head'),
('Pension and extras.',"State foresters also get bonuses in France and allowances in Indonesia, which the table leaves out.",'ecolo:fr-iae, scipay:id-hutan'),
('Netherlands.',"The forest agreement knows the \\loc{bosbaas}, who runs the firm when the owner is away: \\eur{3283.91} a month at the start, \\eur{3705.16} from the sixth year.",'forst:nl-bas'),
('Portugal.',"Technicians and graduates of the forest contractors get \\eur{1072} a month in the first year and \\eur{1138} afterwards, 14 times a year.",'forst:pt-tec'),
('United States.',"Half of all foresters earned over \\usd{76400} in 2025, the top tenth over \\usd{109700}.",'farmp:us-w2'),
('Indonesia.',"A degree entrant in the forest service begins at \\idr{2785700} a month in basic pay, with an allowance for the post on top.",'scipay:id-pns3, ecolo:id-peh'),
('Spain.',"Engineering firms that carry out environmental studies pay graduates at least \\eur{22224} a year, and \\eur{28664} once a post requires the higher degree.",'ecolo:es-ing'),
('Weak spots.',"No scale for foresters was found in Saudi Arabia, and the Indian cells take the nearest level of the central table.",'scipay:sa-g7, scipay:in-l6')],
cond=[('The unit.',"The French post at Fontainebleau belongs to a unit of 18 technicians for 24,300 hectares of state forest and 900 hectares of other public woods.",'forst:fr-font'),
('Boots and desk.',"French engineers divide their time between forest and office. Technicians are out most in winter, when trees are marked, and still have a good deal of paperwork.",'forst:fr-eng, forst:fr-tech2'),
('A beat of rocks and oaks.',"Risk of fire, camp sites, a hunting lot, protected areas: the Fontainebleau post lists them all for one person.",'forst:fr-font'),
('Alone, with a large area.',"One beat at Fontainebleau covers 1,592 hectares. The forester plans the week alone and answers for it.",'forst:fr-font, forst:fr-tech2'),
('Weather and distance.',"Long walks in any season, on slopes and in brambles.",'forst:fr-tech2'),
('Between all chairs.',"The timber trade wants wood, the visitors want their forest, the law protects wildlife, and the climate is changing. The French advertisement asks for somebody who can explain things and keep a dialogue going.",'forst:fr-font'),
('Security of the job.',"Leading posts are advertised as permanent, projects are not: the English post for resilient forests ends in March 2029.",'forst:uk-fe, forst:uk-head'),
('Time off.',"37 hours a week and 25 days of holiday at Forestry England, rising to 30 with service.",'forst:uk-fe'),
('Authority.',"A sworn forester who finds an illegal clearing or a moved boundary writes a report.",'forst:fr-tech'),
('Fire season.',"In dry regions foresters help to plan firebreaks, and some go out with the crews.",'forst:us-task, forst:fr-eng')],
fig2=moves(['Assistant or\\\\ technician','Forester with\\\\ a beat','District or\\\\ unit head','Head of\\\\ forestry'],['Timber\\\\ buyer','Independent\\\\ expert','Nature\\\\ reserve','Research or\\\\ teaching']),
fig2led='forst:fr-tech2, forst:fr-eng, forst:uk-head',fig2cap='Common moves. Dashed: other work with forests.',
lead=[('A unit.',"A head and a deputy lead the technicians of a French unit. In public service the next grade comes by competition or by years of service.",'forst:fr-font, forst:fr-tech2'),
('Engineer.',"French technicians can become engineers by internal competition, by examination or from a list of candidates.",'forst:fr-tech2'),
('Timber trade.',"Buying and selling wood for cooperatives and the wood industry.",'forst:fr-eng, forst:uk-head'),
('Expert.',"Independent experts value forests and write plans for private owners.",'forst:fr-tech2, forst:fr-eng'),
('Private forests.',"Cooperatives, contractors and forest experts look after the woods of private owners, from the plan to the sale.",'forst:fr-tech, forst:fr-tech2'),
('Abroad.',"The FAO, development agencies and environmental organisations employ forest engineers.",'forst:fr-eng'),
('Keeping up.',"British forest staff are supported in further training, and membership of a professional body is paid for.",'forst:uk-ben'),
('New tasks.',"Forests that can stand drought and storms are now a programme of their own. The English state forest service advertised a post for nothing else in 2026.",'forst:uk-fe')],
rel=[r"\textbf{Forestry worker} (\cref{ch:forestry-worker}): fells what the forester has marked.",r"\textbf{Ecologist} (\cref{ch:ecologist}): the same wood, without the timber sale.",
r"\textbf{Park ranger} (\cref{ch:park-ranger}): visitors and wardens' work.",r"\textbf{Arborist} (\cref{ch:arborist}): one tree at a time, in the street.",
r"\textbf{Soil scientist} (\cref{ch:soil-scientist}): what the roots stand in."],
prompt="""A forester of about fifty, of Mediterranean appearance, in a green jacket and wool hat without any badge, marks the trunk of a beech with a small dot of orange paint in a bare winter forest with thin snow; a folded map under the arm.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
