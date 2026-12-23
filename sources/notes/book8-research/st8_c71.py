from h import *
from fin import fin
S='farrier'; p='farri'
c=C(S,p,'farrier',71,intro="Pay counts from the first paid year after training. Most farriers are self-employed; no official figure of their income was found in any of the ten countries. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `stabh`.\nCodes (not printed): O*NET-SOC 39-2021.00; ISCO-08 7221; SOC 2020 5212; ROME A1501; APE 01.62Z.\nNot read: gendarmerie.interieur.gouv.fr (403), americanfarriers.com (403).")
s=c.src; r=c.row
s('FR-LAV-FER','L\'Aventure du vivant (French Ministry of Agriculture), job page, farrier','https://www.laventureduvivant.fr/metiers/marechal-ferrant')
s('FR-SP-FER','Entreprendre Service Public, Maréchal-ferrant: conditions d\'accès et d\'exercice (checked 12 March 2026)','https://entreprendre.service-public.gouv.fr/vosdroits/F39055')
s('FR-KOH-FER','Kohen Avocats, pay of a farrier under agreement IDCC 1404, minimum pay from 1 March 2026','https://kohenavocats.com/salaire-marechal-ferrant-combien-gagne-salarie-a-son-compte-grille-droits/')
s('FR-JUR-SDLM','Juristique, minimum pay of the agreement for farm machinery, IDCC 1404, from 1 March 2026','https://www.juristique.org/conventionnel/salaires-tracteurs-machines-agricoles-2026')
s('UK-FRC-AR','Farriers Registration Council, Annual Report 2025','https://www.farrier-reg.gov.uk/fileadmin/user_upload/Annual_Report_2025_-_Final.pdf')
s('UK-SE-FAR','Skills England, farrier standard ST0172','https://skillsengland.education.gov.uk/apprenticeships/st0172-v1-6')
s('UK-SE-MAP','Skills England, occupational map, farrier','https://occupational-maps.skillsengland.education.gov.uk/maps/occupation/OCC0172')
s('UK-NCS-FAR','National Careers Service, farrier','https://nationalcareers.service.gov.uk/job-profiles/farrier')
s('NL-KVK-FAR','KVK (Dutch chamber of commerce), number of farriers, 28 November 2023','https://www.kvk.nl/pers/kvk-data-dinsdag-aantal-hoefsmeden-in-nederland-stabiel/')
s('NL-SBB-FAR','SBB, certificate supplement, farrier, July 2015','https://s-bb.nl/media/k1omujeo/hoefsmid-25467-1516-nl-juli2015.pdf')
s('BR-CNA-EQ','CNA/Senar, first class of the course in handling horses, 12 June 2026','https://cnabrasil.org.br/noticias/https-cnabrasil.org.br-admin-entries-noticias-367965-senar-certifica-alunos-da-1a-turma-do-senar-qualifica-em-manejo-de-equinos')
s('US-H2B-FAR','US Department of Labor, seasonal job order H-400-26002-528441, farrier, Mackinac Island','https://seasonaljobs.dol.gov/jobs/H-400-26002-528441')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-work','France, farrier: trims the hoof of unshod horses, takes off the worn shoe, cuts the old nails, cleans the foot, fits a ready-made or self-forged shoe; points out anything unusual to the owner; self-employed, or employed by studs and the army; mostly alone or with an apprentice; fitted van with tools, forge, buckets, halters, aprons; knows anatomy, faults of the legs, lameness; makes horses obey; very good with the hands','list','text','FR-LAV-FER')
r('fr-law','France: the trade needs a vocational certificate or higher in farriery, or three years of practice in the trade in the EU recognised by the chamber of trades; without it a fine of 7,500; use of the title up to one year of prison and 15,000','7500; 15000; 3','EUR; years','FR-SP-FER')
r('fr-tasks','France: horses and cattle; at the stable or farm; trims, forges or adjusts, fits cold or hot, hot for better hold; tools such as hoof knives, resins, anvil, gas forge; advises owners; works with vets on orthopaedic shoes; sport, leisure, draught and show horses; good physical condition','list','text','FR-SP-FER')
r('fr-sdlm','France, agreement IDCC 1404 from March 2026, a month: farrier from A30, 1,907.42, to A60, 2,020.06 (A40 1,936.01, A50 1,965.04); confirmed farrier from A60 to B20, 2,297.75; the higher trade certificate (BTM) opens A60; a year: 22,889.04; 23,232.12; 24,240.72; 27,573.00','1907.42; 1936.01; 1965.04; 2020.06; 2297.75','EUR a month','FR-KOH-FER; FR-JUR-SDLM')
r('fr-conf','France, confirmed farrier in that agreement: makes orthopaedic shoes, works on a vet\'s instructions and buys the materials of the workshop','text','text','FR-KOH-FER')
r('fr-self','France, self-employed farrier: charges for shoeing and trimming; income depends on turnover, costs and social contributions; answers for an injury to the horse','text','text','FR-KOH-FER')
r('fr-turn','France, example of a law firm for a self-employed farrier under the small-business scheme: of 40,000 taken in a year, 8,480 of social contributions, 20,000 of taxable profit; costs are iron, nails, forge and gas, fitted vehicle, fuel, liability insurance, tools','40000; 8480; 20000','EUR a year','FR-KOH-FER')
r('fr-trim','France, highest court: trimming a horse\'s foot is an act of medicine or surgery reserved to vets and farriers (15 December 2015); in a case decided at Limoges in 2023 and then brought before it, the diploma was held to be justified by the health of animals','2015; 2023','year','FR-KOH-FER')
r('uk-comp','Great Britain, 2025: 31 of 71 enquiries treated as formal complaints; 12 to the disciplinary committee, 6 letters of advice, 12 not upheld, 1 sent back','31; 12; 6; 12; 1','cases','UK-FRC-AR')
r('uk-reg','Great Britain, register at the end of 2025: 2,432 farriers in all (2,629 a year before), 2,389 in part 1 (2,574); 38 registered for the first time; 138 approved training farriers, 6 new, 14 resigned, 2 removed','2432; 2629; 2389; 2574; 38; 138','people','UK-FRC-AR')
r('uk-cond','Great Britain, 2025: 71 enquiries about registered farriers (72 in 2024, 78 in 2023); over 71 per cent purely about conduct, 18 per cent purely about workmanship, most often injury by too much trimming or poor shoeing; also rough handling of horses and poor communication','71; 72; 78; 71; 18','enquiries; per cent','UK-FRC-AR')
r('uk-over','Great Britain, 2025: 4 applications from overseas farriers, 3 registered at once; 52 applications for temporary licences, 40 of them for an international team competition','4; 3; 52; 40','applications','UK-FRC-AR')
r('uk-cpd','Great Britain: registered farriers must keep learning; 189 of 238 audited reached the standard, 23 needed advice','189; 238; 23','people','UK-FRC-AR')
r('uk-std','England, farrier standard: level 3, typically 42 or 48 months, usually five GCSEs with English, maths and a science; must be on the register before practising; judges gait, plans foot care, forges and changes shoes in steel and aluminium, trims sole, frog, bars and wall, nails or glues, finishes the nail tips; knows breeds, anatomy, lameness, when to refer to a vet; bookkeeping and tax','42-48; 5','months; GCSEs','UK-SE-FAR')
r('uk-map','England, occupational map, farrier: median pay of the group SOC 5212, metal plate workers, smiths and moulders','36687','GBP a year','UK-SE-MAP')
r('uk-ncs','United Kingdom, farrier: 40 to 48 hours, as customers demand; access course of one year at a college; apprenticeship of around four years with an approved training farrier; army route: after two years as mounted trooper of the Household Cavalry, a place in the forge; may spend nights away; protective clothing; later larger stables, breeders, mounted police and army, equine hospitals, suppliers, own apprentices','40-48; 1; 4; 2','hours; years','UK-NCS-FAR')
r('nl-kvk','Netherlands, farriers in the trade register: 613, five years later 639 (November 2023); 117 in North Brabant, 101 in Gelderland; a free trade since 1994, the farriers\' association reports fewer certified farriers and tells owners to ask for a diploma; training starts on feet of dead horses, then placements','613; 639; 117; 101; 1994','farriers; year','NL-KVK-FAR')
r('nl-sbb','Netherlands, vocational diploma in farriery, level 3: advise the customer, decide the treatment, set up the workplace, handle the animal, trim, fit and shoe; run a business, handle complaints, promote it, buy, keep the books; nearly always at the customer\'s; mostly self-employed, some employed by horse farms, sport stables, vets and clinics','3','level','NL-SBB-FAR')
r('br-cur','Brazil, Senar, first course in handling horses, finished in June 2026: 240 hours, half distance, half practice, with feeding, health, breeding, breaking in, hoof trimming and shoeing','240','hours','BR-CNA-EQ')
r('us-h2b','United States, seasonal farriers of a carriage company on Mackinac Island, Michigan, April to November 2026: four posts, 15.13 an hour, 35 hours or more, one year of experience and high-school diploma; fit, shape and attach rubber or steel shoes, take off worn ones, look for bruises and cracks, trim; classed with animal caretakers; a year of 2,080 hours 31,470.40','15.13; 31470.40; 4; 35','USD an hour; USD a year; posts; hours','US-H2B-FAR')
a=2500000; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-skh','Calculation from indpay:id-jt-dist (minimum of the district of Sukoharjo, 2,500,000) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2500000-{ids[2]}','IDR a month','IP-ID-JT')
four(c,'fr',(1907.42,(1907.42,2020.06),2020.06,2297.75),'month',12,2026,'AAEE','farri:fr-sdlm','Agreement IDCC 1404, which names the farrier and the confirmed farrier; employees only.',('','','lowest step of the confirmed farrier assumed','highest step of the confirmed farrier assumed'),desc=('','','coefficient A60, confirmed farrier (farri:fr-sdlm), assumed','coefficient B20, confirmed farrier (farri:fr-sdlm), assumed'),src='FR-KOH-FER',unit='EUR a month')
four(c,'nl',(2857,2973,3053,3411),'month',12,2026,'EEEE',('indpay:nl-mt-c','indpay:nl-mt-d','indpay:nl-mt-d','indpay:nl-mt-e'),'Metal and engineering agreement, holiday allowance left out.',('group C, start, assumed','group D, 2 years, assumed','group D, 5 years, assumed','group E, top step, assumed'),desc=('group C, 0 years (indpay:nl-mt-c)','group D, 2 years (indpay:nl-mt-d)','group D, 5 years','group E, top step (indpay:nl-mt-e)'),src='IP-NL-MT',unit='EUR a month')
four(c,'es',(20687.47,22030.78,22263.68,23930.65),'year','',2026,'EEEE',('indpay:es-met-g4',)*4,'Metal agreement of Madrid.',('group 7 assumed','group 6 assumed','group 5 assumed','group 4 assumed'),desc=('group 7 of the metal agreement of Madrid (indpay:es-met-g4), assumed','group 6, assumed','group 5, assumed','group 4, assumed'),src='IP-ES-MET',unit='EUR a year')
four(c,'pt',(975,1023,1032.50,1042),'month',14,2026,'EEEE',('stabh:pt-eq',)*4,'Farm agreement of Baixo Alentejo, posts with horses; 14 payments.',('horse keeper and breaker assumed','technician in horse management assumed','the same with one supplement','the same with two supplements'),desc=('level 3, horse keeper (stabh:pt-eq)','level 2, horse management technician (stabh:pt-eq)','the same with 9.50 after five years','the same with 19 after ten years'),src='PT-BTE26',unit='EUR a month')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: farmers of Baixo Alentejo and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
four(c,'br',(1884.75,1884.75,(2443,2972),2972),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul for employees of riding establishments.',('','','from the mean of the self-employed in agribusiness to that of employees','mean of employees in agribusiness'),desc=('','','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(12896,15262),(13988,16562),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','semi-skilled class assumed','skilled class assumed','skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','the same','legal minimum of the skilled class, assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','farri:id-skh','farri:id-skh','farri:id-skh'),'Legal minimum of the district of Sukoharjo, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Sukoharjo times the seniority growth of the civil-service scale (farri:id-skh)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(4280,4690,5305,7600),'month',12,2026,'EEEE',('indpay:sa-c farmp:sa-crf','indpay:sa-c','indpay:sa-c','indpay:sa-d'),'Pay table of government wage earners, craftsmen; for Saudi nationals only.',('class C assumed','class C after 2 years assumed','class C after 5 years assumed','class D after 10 years assumed'),desc=('class C of the craftsmen, who include grooms and saddlers (farmp:sa-crf), assumed','class C after 2 years, assumed','class C after 5 years, assumed','class D after 10 years, assumed'),src='IP-SA-WAGE',unit='SAR a month')
s('IP-SA-WAGE','Ministry of Human Resources, pay table of government wage earners','https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf')
four(c,'us',(29820,31470.40,39990,53580),'year','',2025,'EEEE',('farmp:us-w3','farri:us-h2b','farmp:us-w3','farmp:us-w3'),'Animal caretakers, one seasonal job order, animal trainers.',('25th percentile of animal caretakers','job order asking for one year of experience','median of animal trainers','75th percentile of animal trainers'),desc=('25th percentile of animal caretakers (farmp:us-w3)','one job order, 15.13 an hour (farri:us-h2b)','median of animal trainers (farmp:us-w3)','75th percentile of animal trainers (farmp:us-w3)'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,(25775.88,36687),36687,36687),'year','',2026,'SEEE',('minw:uk-nlw cropf:uk-basis','farri:uk-map cropf:uk-basis','farri:uk-map','farri:uk-map'),'Legal minimum for 39 hours a week at the start; then the occupational map.',('','from the legal minimum to the median of the group of smiths','median of the group of smiths','median of the group of smiths'),desc=('','from the legal minimum to the median of SOC 5212 (farri:uk-map)','median of SOC 5212, smiths among them (farri:uk-map)','the same'),src='UK-SE-MAP',unit='GBP a year')
d=dict(slug=S,title='Farrier',no=71,prefix=p,codes='O*NET-SOC 39-2021.00; ISCO-08 7221; SOC 2020 5212; ROME A1501; APE 01.62Z',art='a farrier',plural='farriers',
img='farrier-anvil',cap='The shoe is made to fit the foot, never the foot to fit the shoe.',
glance=[('The job','Trims hooves and makes, fits and changes horseshoes.','farri:fr-work, farri:fr-tasks'),
('Route in','A vocational certificate or an apprenticeship of about four years.','farri:fr-law, farri:uk-ncs'),
('Licence','France: a diploma or three recognised years. Britain: the register.','farri:fr-law, farri:uk-std'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','40 to 48 a week in Britain, as customers ask.','farri:uk-ncs'),
('Status','Mostly self-employed, with a van as workshop.','farri:nl-sbb, farri:fr-work')],
job=[("A farrier drives from stable to stable with a forge in the back of a van. The patient stands on three legs; the fourth lies across the farrier's knees.",'farri:fr-work, farri:fr-tasks'),
('Look first.',"The horse walks up and down. Does it put the foot down flat? Does it spare a leg? The farrier reads the gait, then the worn shoe, and decides.",'farri:uk-std, farri:fr-work'),
('Off with the old one.',"Cut the nails, lever off the shoe, clean the foot. Too much horn has grown since the last visit, and it goes, with knife, nippers and rasp, until the foot is level again.",'farri:fr-work, farri:fr-tasks'),
('Barefoot horses.',"Many horses need no iron. Their feet still have to be trimmed, unless they live in complete freedom and wear them down themselves.",'farri:fr-work'),
('The shoe.',"Some come ready-made and are adjusted. Others are forged from a bar. A shoe can be fitted cold or hot; hot, it sits better.",'farri:fr-tasks, farri:fr-work'),
('Nailing.',"Nails go in through the wall of the hoof, and their tips are cut off and turned over, so that nobody is hurt on them. Some modern shoes are glued.",'farri:uk-std'),
('Lame horses.',"With the vet the farrier works out special shoes that relieve a tendon or a joint. In the French agreement this is what separates the confirmed farrier from the farrier.",'farri:fr-tasks, farri:fr-conf'),
('Cattle.',"The same trade looks after the feet of cows, on the farm.",'farri:fr-tasks'),
('Knowing when to stop.',"The standard asks farriers to judge their own limits, and to pass a case on to a specialist or a vet in good time.",'farri:uk-std'),
('Advice.',"The owner hears what is wrong and when to call again. Whoever sees a foot so often notices early.",'farri:fr-work, farri:uk-std'),
('Office.',"Appointments, invoices, tax, steel to order, complaints. The Dutch diploma treats the running of a business as one of its two halves.",'farri:nl-sbb, farri:uk-std')],
people='26/62/42, 46/80/64, 30/68/48, 38/80/60, 24/60/42',reason=(95,13,98,12),why='craft with fire and iron, an eye for movement, a strong back',
day=[('7.10.',"February. Frost on the windscreen, gas bottle full, steel in the rack. First stop: a riding school.",'farri:fr-tasks, farri:nl-sbb'),
('7.45.',"Six ponies. Trimming only. A child holds the halter and asks whether it hurts. No. Like cutting fingernails.",'farri:fr-work'),
('9.30.',"The show jumper. Trot up, please. Again. The left hind lands on the outside. Old shoe off: worn on one side, there it is.",'farri:uk-std, farri:fr-work'),
('9.50.',"Forge on. Orange iron, five blows, turn, three blows. It hisses on the horn, blue smoke, smell of burnt hair.",'farri:fr-tasks'),
('11.40.',"Tea from the flask. Apron off. The back complains.",'farri:nl-kvk'),
('13.00.',"Clinic. The vet holds the X-ray up to the window: heel two degrees higher. A bar shoe, then.",'farri:fr-conf, farri:fr-tasks'),
('15.20.',"A draught horse, feet like dinner plates. It leans. Ninety seconds, down, breathe, up again.",'farri:fr-tasks'),
('17.30.',"In the van: three invoices, two calls, one date moved. Tomorrow donkeys.",'farri:nl-sbb')],
routes=[("The trade is learned at the elbow of somebody who knows it. Schools add anatomy and theory; the feet are in the stables.",'farri:nl-kvk, farri:uk-ncs'),
('France.',"The law asks for a vocational certificate in farriery, or a higher one, or three years in the trade within the European Union, recognised by the chamber of trades. Whoever shoes horses without it risks a fine of \\eur{7500}.",'farri:fr-law'),
('Who may trim.',"French courts had to say whether trimming alone, without a shoe, is free to all. It is not: the highest court called it an act of care, open to vets and farriers, and later it confirmed that asking for a diploma protects the health of animals.",'farri:fr-trim'),
('Britain.',"Nobody may shoe a horse without being on the register, and the way onto it is an apprenticeship with an approved training farrier: about four years of work, with periods at college. Usually five GCSEs are asked, English, maths and a science among them.",'farri:uk-std, farri:uk-ncs'),
('Access year.',"Some British colleges have a one-year course that prepares for the search for a master.",'farri:uk-ncs'),
('The army.',"After two years as a mounted trooper in the Household Cavalry a soldier can apply for the regiment's own forge.",'farri:uk-ncs'),
('Netherlands.',"Since 1994 anybody may call themselves a farrier. The diploma exists all the same, at level 3. Pupils begin on the feet of dead horses from the slaughterhouse, then go on placements. The trade association tells horse owners to ask for the paper.",'farri:nl-kvk, farri:nl-sbb'),
('Brazil.',"The rural training service Senar finished its first course in handling horses in June 2026: 240 hours, with hoof trimming and shoeing as one subject among several.",'farri:br-cur'),
('Spain.',"The course in riding activities trains assistants to the farrier.",'stabh:es-eq')],
fig1=routes(['Lower secondary\\\\ school','Apprenticeship or\\\\ farriery course','Groom, or\\\\ army horses','Years beside\\\\ a master','Farrier','Own van and\\\\ customers','Remedial shoes\\\\ with vets']),
fig1led='farri:fr-law, farri:uk-ncs',fig1cap='Usual routes to the forge.',
rt=dict(fr=(r"\loc{CAP agricole maréchal-ferrant}; then \loc{BTM}",'2 years for the first','lower secondary school','farmst:fr-len, farri:fr-law, farri:fr-sdlm'),
nl=(r"\loc{mbo Hoefsmid}, level 3",'level 3 of 4','school certificate','farri:nl-sbb, stappr:nl-roa-bbl3-level'),
es=(r"\loc{Técnico en Actividades Ecuestres}; practice",'middle grade','lower secondary certificate or test','stabh:es-eq'),
pt=("practice beside a farrier",'on the job','none','stabh:pt-eq'),
br=("course in handling horses; practice",'240 hours','none found','farri:br-cur'),
**{'in':("practice beside a farrier",'on the job','none','farmp:in-month')},
id=("practice beside a smith",'on the job','none','indpay:id-jt-dist'),
sa=("practice as a craftsman",'3 years for the higher class','fifth year of primary school, or 3 years in the craft','farmp:sa-crf'),
us=("farrier school or practice",'a year asked by one employer','high-school diploma in that post','farri:us-h2b'),
uk=("apprenticeship, then the register",'about 4 years','5 GCSEs, and a master with a place','farri:uk-std, farri:uk-ncs')),
sel=[("In Britain the apprentice must first find an approved farrier willing to take one on, and there are not many.",'farri:uk-ncs, farri:uk-reg'),
('Britain, in numbers.',"138 farriers were approved to train others at the end of 2025. During the year 6 joined the list and 16 left it. 38 people entered the register for the first time.",'farri:uk-reg'),
('A shrinking register.',"Britain had 2,432 registered farriers at the end of 2025, and 2,629 a year before.",'farri:uk-reg'),
('From abroad.',"Four farriers trained outside Britain applied in 2025. Three were registered straight away; the fourth had to take a test.",'farri:uk-over'),
('Netherlands.',"639 farriers stood in the trade register in 2023, 26 more than five years before. North Brabant had 117 and Gelderland 101, where the horses are.",'farri:nl-kvk'),
('What masters look for.',"Calm with animals, very good hands, a strong back, manners. A Dutch farrier needs no website: the work is the visiting card, and once there is a round of customers they stay.",'farri:fr-work, farri:nl-kvk')],
st=dict(fr=(r'Farriery schools, \loc{CAP agricole}','no figure found','farri:fr-law'),
nl=(r'\loc{mbo Hoefsmid}','no figure found','farri:nl-sbb'),
es=(r'\loc{Actividades Ecuestres}, middle grade','no figure found','stabh:es-eq'),
pt=('On the job','--','stabh:pt-eq'),
br=('Senar, centre for animal science, Feira de Santana','first class finished in 2026','farri:br-cur'),
**{'in':('On the job','--','farmp:in-month')},
id=('On the job','--','indpay:id-jt-dist'),
sa=('On the job','--','farmp:sa-crf'),
us=('Farrier schools; on the job','no figure found','farri:us-h2b'),
uk=('Approved training farriers with a college','138 masters, 38 new farriers in 2025','farri:uk-reg')),
meas="Pay before tax of employed farriers, or of the nearest group where a country has no pay table for them. Most farriers are self-employed, and no country publishes what they earn. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('France names the job.',"The agreement for farm machinery and related trades covers farriery and has two posts for it. A farrier earns at least \\eur{1907.42} a month, a confirmed farrier at most steps between \\eur{2020.06} and \\eur{2297.75}. The higher trade certificate, the \\loc{BTM}, opens \\eur{2020.06} from the first day.",'farri:fr-sdlm'),
('On one\'s own account.',"The self-employed charge by the horse: so much for a trim, so much for four shoes. Iron, nails, gas, the fitted van, fuel, liability insurance, tools and social contributions go off. A French law firm works an example: of \\eur{40000} taken in a year, \\eur{8480} go to contributions alone, before a single bill for steel. The cells of the table show pay as an employee.",'farri:fr-self, farri:fr-turn'),
('United Kingdom.',"The government's occupational map gives \\gbp{36687} for farriers. That is the middle pay of the whole group of smiths, metal plate workers and moulders.",'farri:uk-map'),
('United States.',"A carriage company on Mackinac Island in Michigan looked for four farriers for the summer of 2026, at \\usd{15.13} an hour with one year of experience.",'farri:us-h2b'),
('Saudi Arabia.',"The list of government craftsmen has grooms and saddlers. Farriers are not among the titles read, and the table assumes the class of an experienced craftsman.",'farmp:sa-crf'),
('Netherlands, Spain.',"Smiths in the metal trades are the nearest group with an agreement. The cells follow their scales.",'indpay:nl-mt-d, indpay:es-met-g4')],
cond=[('The back.',"The farrier works bent double under a horse. A Dutch farrier with ten years in the trade says it is only during the placements that many pupils find out how heavy it is.",'farri:nl-kvk'),
('The horse.',"It may kick, pull, lean or lie down. Knowing how to make a horse obey belongs to the trade; hitting one is a matter for the disciplinary body.",'farri:fr-work, farri:uk-cond'),
('Fire and iron.',"A gas forge, an anvil and hot iron travel in the van. Protective clothing is worn, and the standard asks for risks to be found and reduced before the horse is led out.",'farri:fr-tasks, farri:uk-ncs'),
('On the road.',"Work is nearly always at the customer's: a covered yard with luck, a field gate without. Now and then a night away.",'farri:nl-sbb, farri:uk-ncs'),
('Alone.',"Most work by themselves or with an apprentice.",'farri:fr-work'),
('Answering for it.',"71 enquiries about registered farriers reached the British council in 2025. Seven in ten were about behaviour and one in five about the work itself, mostly feet trimmed too short.",'farri:uk-cond'),
('Complaints.',"31 of those enquiries became formal complaints. Twelve went on to the disciplinary committee, twelve were closed without a finding, and six ended with a letter of advice.",'farri:uk-comp'),
('Never finished learning.',"British farriers must show each year what they have learned. Of 238 checked, 189 passed without remark.",'farri:uk-cpd')],
fig2=moves(['Apprentice','Farrier','Confirmed or\\\\ remedial farrier','Training\\\\ farrier'],['Smith or\\\\ metalworker','Hoof trimmer\\\\ for cattle','Groom or\\\\ breeder','Sales of\\\\ farrier supplies']),
fig2led='farri:uk-ncs, farri:fr-conf, farri:fr-tasks',fig2cap='Common moves. Dashed: trades next door.',
lead=[('One\'s own round.',"After the first years most farriers build a list of customers. A Dutch farrier says it took a while, and that the work itself is the advertisement.",'farri:nl-kvk, farri:nl-sbb'),
('Remedial shoeing.',"Clinics and vets send the difficult feet to those who make orthopaedic shoes.",'farri:fr-conf, farri:uk-ncs'),
('Masters.',"An experienced British farrier can be approved to take apprentices.",'farri:uk-ncs, farri:uk-reg'),
('What the diploma covers.',"The English standard goes from breeds and the anatomy of the leg to steel, aluminium and glue, and on to bookkeeping and tax. Whoever has it can work alone, or join a practice of several farriers.",'farri:uk-std'),
('Employed posts.',"Large stables, breeders, equine hospitals, mounted police and the army keep farriers of their own.",'farri:uk-ncs, farri:fr-work'),
('Competitions.',"Shoeing is also a contest. For an international team event in England in September 2025, 40 farriers from abroad asked for temporary licences.",'farri:uk-over')],
rel=[r"\textbf{Groom and stable hand} (\cref{ch:stable-hand}): with the same horses every day.",r"Welder (Book 1): hot metal, without the horse.",
r"Veterinarian (Book 5): decides on the treatment of a lame leg.",r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): cows have hooves too."],
prompt="""A farrier of about forty, of West African appearance, in a leather apron and plain work shirt, hammers a glowing horseshoe on an anvil beside the open rear doors of a van in a stable yard; a bay horse stands tied to a ring behind.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
