from career import *; import tex as T, sys
c=C('concert-promoter','concpro',35,'concert promoters','SOC 13-1121; ISCO-08 3332; SOC 2020 3557; ROME L1302; CBO 3548-20','')
S=c.source; r=c.row
S('US-BERK-CP','Berklee College of Music, careers, concert promoter','https://www.berklee.edu/career-pathways/concert-promoter')
S('UK-NCS-MPM','National Careers Service, music promotions manager','https://nationalcareers.service.gov.uk/job-profiles/music-promotions-manager')
S('UK-PROSP-EV','Prospects, event manager','https://www.prospects.ac.uk/job-profiles/event-manager')
S('UK-TEN','GOV.UK, temporary events notice (England and Wales)','https://www.gov.uk/temporary-events-notice')
S('UK-PREM','GOV.UK, premises licence (England and Wales)','https://www.gov.uk/premises-licence')
S('UK-MVT-25','Music Venue Trust, annual report 2025','https://www.musicvenuetrust.com/wp-content/uploads/2026/01/MVT_2025-Annual-Report_Single-Pages.pdf')
S('FR-SP-ENT',"Service Public Entreprendre, récépissé d'entrepreneur de spectacles",'https://entreprendre.service-public.gouv.fr/vosdroits/F22365')
S('FR-CNM-25','Centre national de la musique, la diffusion live en 2025','https://cnm.fr/la-diffusion-des-spectacles-de-musiques-actuelles-et-de-varietes-en-france/')
S('FR-CNM-FEST','Centre national de la musique, festivals of 2025, first results','https://cnm.fr/communiques/pour-la-deuxieme-annee-consecutive-le-centre-national-de-la-musique-dresse-un-bilan-anticipe-des-festivals-pour-2025-en-partenariat-avec-le-ministere-de-la-culture/')
S('ES-APM-26','Asociación de Promotores Musicales, yearbook of live music 2026','https://apmusicales.com/anuario-de-la-musica-en-vivo-2026-la-musica-en-vivo-supera/')
S('ES-FIESTA-26','Boletín Oficial del Estado, BOE-A-2026-10862, agreement of nightclubs, dance halls and entertainment venues, tables of 2026','https://www.boe.es/buscar/doc.php?id=BOE-A-2026-10862')
S('NL-HBA-EV','Herman Brood Academie, Utrecht, Medewerker evenementenorganisatie','https://hermanbroodacademie.nl/opleiding/medewerker-evenementenorganisatie/')
S('FR-RNCP40399','France compétences, chef de projet musical (RNCP 40399)','https://www.francecompetences.fr/recherche/rncp/40399/')
r('berk','United States, Berklee: funds, organises, markets and carries out concerts, festivals and tours; takes the financial risk of a show; secures venues, negotiates with booking agents, plans local marketing; on the night settles tickets, production costs and merchandise with the venue','list','text','US-BERK-CP')
r('berk-route','United States, same page: entry in street teams, with own local shows or as assistant of a buyer of talent; then regional promoter, national buyer of talent, senior post in tours; independent local club promoters and regional promoters of large companies','list','text','US-BERK-CP')
r('berk-life','United States, same page: intense and stressful; contracts and budgets by day, visits to venues in the evening, settlement late at night, weekends; persuasion, contacts, quick solutions, resilience, calculated risk; close control of expenses and attention to detail','list','text','US-BERK-CP')
r('berk-pay','United States, same page, income a year: 10,000 to 1,000,000 dollars','10000-1000000','USD a year','US-BERK-CP')
r('ncs','United Kingdom, careers service, promoter for live music: chooses and books artists and bands, deals with agents, caterers and suppliers, arranges a programme of shows, marketing and publicity, applies for entertainment licences; keeps track of emerging talent; negotiates contracts','list','text','UK-NCS-MPM')
r('ncs-route','United Kingdom, same page: university, college, apprenticeship as event assistant, volunteering, direct application; helpful to organise and promote local gigs or festivals, write reviews, work in student radio; basic knowledge of accounting, contract law and marketing','list','text','UK-NCS-MPM')
r('ncs-pay','United Kingdom, same page: starter 25,000, experienced 60,000; 38 to 44 hours a week, evenings, weekends, bank holidays, away from home','25000; 60000; 38-44','GBP a year; hours','UK-NCS-MPM')
r('ncs-leads','United Kingdom, same page: larger label or publisher, contracts, copyright, events management, freelance, own promotions company, agent or manager of artists','list','text','UK-NCS-MPM')
r('prosp','United Kingdom, event managers: assistants and coordinators 24,000 to 30,000; with experience 28,000 to 35,000; event managers 35,000 to 50,000; senior 45,000 to 60,000; heads of events 70,000 or more','24000-30000; 28000-35000; 35000-50000; 45000-60000; 70000','GBP a year','UK-PROSP-EV')
r('uk-ten','England and Wales, notice for a single event with music in a place without a licence: fewer than 500 people with staff; at least 10 clear working days before; at most 5 a year for a person without a personal licence for alcohol; without it a fine, up to 6 months in prison or both','500; 10; 5; 6','people; days; notices; months','UK-TEN')
r('uk-prem','England and Wales, premises licence for a venue with alcohol or entertainment: fee for the application 100 to 1,905 pounds; applicant 18 or over','100-1905; 18','GBP; years','UK-PREM')
r('mvt','United Kingdom, small music venues 2025: 801 venues, average capacity 316, on average 122 people at a show with tickets, average ticket 11.56 pounds; profit margin 2.5 %, 53.8 % without profit; live music cost 255.9 million and brought in 179.2 million pounds','801; 316; 122; 2.5; 53.8; 255.9; 179.2','venues; people; %; GBP million','UK-MVT-25')
r('ex','Computed from the report: 122 people x 11.56 pounds = 1,410 pounds a show','1410','GBP','UK-MVT-25')
r('mvt-tour','United Kingdom, same report: 59 % of the small venues, 475, work without a major promoter','59; 475','%; venues','UK-MVT-25')
r('fr-law','France: producers and organisers of shows and tours declare their activity and receive a receipt that serves as a licence, for 5 years; own categories for venues, for tours with the employment of the cast, and for whoever takes care of public, tickets and safety; adult, with a higher diploma, or 6 months of work in live entertainment, or a course of 125 hours; training in the safety of shows; without it a fine of 1,500 euros for a person, 7,500 for a firm; not needed below 7 shows a year for those with another main activity','5; 6; 125; 1500; 7500; 7','years; months; hours; EUR; shows','FR-SP-ENT')
r('fr-cnm','France 2025: ticket income of concerts and variety 1.7 billion euros without tax, 8 % more than in 2024; 89 % of the paid shows in venues, the rest at festivals; 1,291 festivals with paid entry, 9 % fewer','1.7; 8; 89; 1291; 9','EUR billion; %; festivals','FR-CNM-25')
r('fr-fest','France, festivals of 2025, first results: on average 80 % of the places filled; 34 % of 546 festivals with a deficit above 5 %, 41 % balanced, 25 % with a surplus; 36 % of the festivals held met with extreme weather (heat, storms, heavy rain); costs of insurance up for 35 %, of security for 40 % of the festivals of popular music; most hold 1,000 to 5,000 people','80; 34; 41; 25; 36; 35; 40','%','FR-CNM-FEST')
r('es-apm','Spain 2025: ticket sales of live music 807.2 million euros, 11.24 % more than in 2024; Madrid, Catalonia and Andalusia 63 %','807.2; 11.24; 63','EUR million; %','ES-APM-26')
r('es-venue','Spain, agreement of entertainment venues, minimum 2026, a year in 14 payments: assistant stage director, second head of the hall 21,760.44; head of the hall 28,288.57; artistic director 30,464.62; manager (administrador, gerente) 32,640.67','21760.44; 28288.57; 30464.62; 32640.67','EUR a year','ES-FIESTA-26')
r('nl-ev','Netherlands, Utrecht, event organisation worker, level 4: 3 years, 2 to 2.5 with havo; logistics, promotion, safety, production, catering, technology; two placements; entry with vmbo of the higher tracks, pass to the fourth year of havo or mbo level 2 or 3; no further selection','3','years','NL-HBA-EV')
r('fr-cert','France, title chef de projet musical, level 6: strategy, budget, contracts and teams; posts as production officer, programmer, booker; entry with the level of the baccalauréat and some experience in music','6','level','FR-RNCP40399')
r('uk-est','Estimate, United Kingdom, from concpro:prosp and concpro:ncs-pay: entry the starter 25,000; 2--3 years the coordinator with experience; 5 years the event manager; 10 years the senior event manager','25000; 28000-35000; 35000-50000; 45000-60000','GBP a year','UK-PROSP-EV')
r('fr-est','Estimate, France (artbpay:fr-svp-adm, artbpay:fr-svp-jobs): 2--3 and 5 years production officer or programmer 2,130.59; 10 years director of production 2,875.78','2130.59; 2875.78','EUR a month','B13B-SHARED')
r('br-est','Estimate, Brazil, from artbpay:br-cg-event (event organisers, wages at hiring): entry the lowest tenth 1,800; 2--3 years the lowest quarter 1,907; 5 years the median 1,910; 10 years the highest quarter 3,740','1800; 1907; 1910; 3740','BRL a month','B13B-SHARED')
c.pay('fr',[1935.42,2130.59,2130.59,2875.78],'month',12,2026,['A','E','E','E'],'concpro:fr-est artbpay:fr-svp-adm artbpay:fr-svp-jobs','Agreement of private live entertainment, September 2026.',['','production officer or programmer','production officer or programmer','director of production'])
c.pay('nl',[2590.82,(2756.50,2839.37),3005.07,3419.31],'month',12,2026,'A','artbpay:nl-np artbpay:nl-np-jobs','Programming workers of theatres and concert halls, scale 5, 36 hours a week, holiday pay left out.')
c.pay('es',[21760.44,21760.44,28288.57,32640.67],'year','',2026,['A','E','E','E'],'concpro:es-venue','Agreement of entertainment venues, 2026.',['','second head of the hall','head of the hall','manager'])
c.pay('pt',[(938,979),(938,979),(1014,1084),(1110,1334)],'month',14,2026,'E','evpl:pt-pay evpl:pt-jobs','Event staff in the hotels agreement.',['events assistant','events assistant','events coordinator','banquet manager'])
c.pay('br',[1800,1907,1910,3740],'month',13,2026,'E','concpro:br-est artbpay:br-cg-event','Event organisers, wages at hiring.',['lowest tenth','lowest quarter','median','highest quarter'])
c.pay('in',[22411,22411,24356,24356],'month',12,2025,'E','trava:in-est hosp:in-delhi','Legal minimum wages in Delhi.',['skilled workers','skilled workers','supervisors and graduates','supervisors and graduates'])
c.idn('3a','assumed for want of a figure')
c.sa(6,'assumed for want of a figure')
c.us('bls:meeting-convention-and-event-planners',36830,61160,'year','meeting, convention and event planners')
c.pay('uk',[25000,(28000,35000),(35000,50000),(45000,60000)],'year','',2026,['G','E','E','E'],'concpro:uk-est concpro:ncs-pay concpro:prosp','Careers guides for music promotion and events.',['','event coordinator with experience','event manager','senior event manager'])
c.save()
T.people('concert-promoter','concert promoters','takes financial risks; persuades people; stays calm late at night',T.oc(62,60,72,46,38),104,106)
T.prompt('concert-promoter','empty-hall','''Empty mid-sized concert hall in the afternoon: a concert promoter, a man of about forty of South Asian origin in a plain shirt, stands on the floor with a clipboard and talks with a venue worker. Behind them two crew members set up plain lights on the stage. Soft daylight from a side door. No logos, no readable text, no recognisable person.''')
T.write('concert-promoter','Concert promoter',35,c.codes,'empty-hall','A concert promoter checks the hall on the afternoon of a show.',
r'''The job | Organises concerts, books the artists and carries the financial risk. @ concpro:berk
Route in | From own small concerts, work for a promoter or a course in events. @ concpro:berk-route, concpro:ncs-route
Licence | In France a declared activity; elsewhere permits for the venue or the event. @ concpro:fr-law, concpro:uk-ten, concpro:uk-prem
Pay | Independent promoters keep the profit or bear the loss. As an employee, <<PAY>>. @ concpro:berk, concpro:fr-est
Hours | 38 to 44 a week in Britain, often evenings and weekends. @ concpro:ncs-pay
Status | Self-employed, in a small firm or employed by a venue or a large promoter. @ concpro:berk-route, artbpay:nl-np-jobs''',
r'''A concert promoter pays for concerts and organises them. The promoter books the artist, rents the venue and sells the tickets. If too few people come, the promoter bears the loss. @ concpro:berk
Choosing artists | Promoters follow new bands and look for acts that fit their town and their hall. They arrange a full programme of shows for a season. @ concpro:ncs
The deal | The promoter negotiates the fee with the booking agent of the artist. The contract also covers the travel, the technical equipment and the food for the band. @ concpro:berk, concpro:ncs
The budget | All costs are planned before the first ticket is sold. The hall, the fee, the crew, the security and the advertising are set against the expected ticket income. Promoters keep a close control of expenses. @ concpro:berk, concpro:berk-life
Selling tickets | Promoters plan the marketing for each town. They advertise online, work with local media and send teams with posters and flyers through the streets. @ concpro:berk-route, concpro:ncs, concpro:berk
Permits and safety | Concerts need permission. In England and Wales an event with fewer than 500 people in a place without a licence requires a notice to the council, at least ten working days before. The promoter also watches the sound level: the average in the audience should not exceed 107~decibels. @ concpro:uk-ten, dj:hse
The night of the show | The promoter meets the band and the crew and solves problems with the venue. When the concert is over, promoter and venue settle the ticket income, the costs and the share of the merchandise. @ concpro:berk, concpro:berk-life
Promoter, agent and manager | The agent sells the shows of the artist, the manager directs the career, and the promoter buys the show and presents it to the public. @ concpro:berk, artiman:berk, taleage:uk-pay
Two kinds of promoter | An independent local promoter books developing bands in clubs and does most of the work alone, from the online advertising to the evening at the venue. A regional promoter in a large company organises many shows with a team. @ concpro:berk-route, concpro:berk
Festivals | Some promoters organise festivals. Most French festivals have room for 1,000 to 5,000 people, and on average 80~\% of the places were filled in 2025. @ concpro:fr-fest
In a venue | Many concert halls have their own programme staff. In Dutch theatres a programmer controls the budget, signs contracts and keeps in touch with agents and producers. The venue then carries the risk. @ artbpay:nl-np-jobs''',
r'''10.00 | Ticket sales of the past day. The show on Friday has sold 310 of 450 tickets. @ concpro:berk
10.30 | More online advertising for Friday is ordered. @ concpro:berk-route
11.30 | Call with a booking agent about a band for March. The fee is 500 euros above the budget. @ concpro:ncs
14.00 | E-mail to the council about the permit for an open-air concert. @ concpro:ncs
16.00 | Arrival at the club for the show of the evening. The crew unloads the equipment. @ concpro:berk-life
18.30 | The caterer is late, and the promoter buys food for eight people. @ concpro:ncs
20.00 | Doors open. The promoter watches the entrance and the bar. @ concpro:berk-life
23.45 | Settlement with the tour manager and the venue in the office. @ concpro:berk''',
r'''Most countries require no diploma. Promoters often learn with small shows, and some take a course in events or music business. @ concpro:berk-route, concpro:ncs-route
Own shows | Many people start by organising local gigs or a small festival. The British careers service recommends this, with concert reviews for the student press and work at a student or community radio station. @ concpro:berk-route, concpro:ncs-route
Work for a promoter | Beginners work in the street teams that distribute posters and flyers. Others become assistants of the person who buys the talent, that is, who books the artists for a company. @ concpro:berk-route, concpro:ncs-route
Vocational course | In Utrecht a three-year course trains event organisers. Logistics, promotion, safety and catering are taught, and students do two placements. Spain has a higher technician in the production of audiovisual media and shows. @ concpro:nl-ev, artbsch:es-prodesp
British routes | A degree in music business or events, a college course or an apprenticeship as event assistant all lead to a first post. Knowledge of accounting, contract law and marketing helps. @ concpro:ncs-route
French rules | Producers and organisers of shows must declare their activity to the state. They need a higher diploma, six months of work in live entertainment or a course of 125 hours, and one person must be trained in safety. The receipt is valid for five years. @ concpro:fr-law
French title | The title for heads of musical projects leads to posts as production officer, programmer or booker. @ concpro:fr-cert''',
T.route([['Own small shows','Course in events\\\\ or music business'],['Assistant of\\\\ a promoter','Programme staff\\\\ of a venue'],['Promoter for a\\\\ town or region'],['Own company or\\\\ national tours']],None,'Common routes into concert promotion.','concpro:berk-route, concpro:ncs-route'),
T.tab('routes',[r'title \loc{chef de projet musical}, level 6; declaration of the activity & none found & \loc{baccalauréat}, some experience @ concpro:fr-cert, concpro:fr-law',
r'\loc{mbo}, event organisation, level 4 & 3 years & \loc{vmbo} or \loc{mbo} level 2 or 3 @ concpro:nl-ev',
r'\loc{técnico superior}, production of shows & 2 years & \loc{Bachillerato} or \loc{técnico} @ artbsch:es-prodesp, artbsch:es-ilum',
r'\loc{licenciatura} in theatre, production & 3 years & interview and written test @ artbsch:pt-estc-prod, artbsch:pt-lic',
r'\loc{técnico em eventos} & 830 hours & end of secondary school @ evpl:br-course',
r'practice; bachelor & 3 to 4 years & class 12 and entrance exam @ scideg:in-12',
r'applied bachelor in events (\loc{D-IV}) & 4 years & own selection of the school @ evpl:id-d4',
r'practice; bachelor & 4 years & school marks and two national tests @ dev:sa-bach',
r'practice; often a bachelor & 4 years & own selection by each university @ concpro:berk-route, evpl:us-edu',
r'none required; degree in music business & 3 years & 88 to 112 points at A level or equal @ artiman:uk-bnu']),
r'''The market | No school or examination selects promoters. The audience decides whether a show pays for itself. @ concpro:berk
Venues | Small British music venues filled 122 places on average at a show with tickets, in rooms for 316 people. The average ticket cost \gbp{11.56}. @ concpro:mvt
Large companies | International companies organise the big tours and employ regional promoters. In Britain 59~\% of the small venues work without any major promoter. @ concpro:berk-route, concpro:mvt-tour
Utrecht | The course in event organisation accepts applicants with the right school diploma and has no further selection. @ concpro:nl-ev
Lisbon | The state theatre school has 17 places for production. A written test counts for 65~\% and an interview for 35~\%. @ artbsch:pt-estc-prod''',
T.tab('sel',[r'\loc{Chef de projet musical} & file, some experience in music @ concpro:fr-cert',r'Herman Brood Academie, Utrecht & no further selection @ concpro:nl-ev',r'Production of shows, public schools & \loc{Bachillerato}, title or entrance test @ artbsch:es-prodesp',
r'ESTC, Lisbon, production & 17 places (2026/27) @ artbsch:pt-estc-prod',r'Federal institute, \loc{técnico em eventos} & 35 places a year @ evpl:br-course',r'none found & -- @ hosp:in-delhi',r'Polytechnic of tourism, Makassar & none found @ evpl:id-d4',r'Universities, bachelor & school marks and two national tests @ dev:sa-bach',r'Event planners & 172,100 jobs in the country @ evpl:us-edu',r'Buckinghamshire, music business & 88 to 112 points @ artiman:uk-bnu']),
r'''No country publishes a yearly pay for concert promoters. Cells marked \textsf{A} are the minimum pay of employees in agreements: programme staff of Dutch venues, production assistants in France and staff of Spanish entertainment venues. \textsf{G} is a British careers guide. The <<NN>> cells marked \textsf{E} are estimates from event planners, event staff of hotels, production staff or public servants; the Indian ones are legal minimum wages. The profit or loss of an independent promoter does not appear in the table. @ artbpay:nl-np, artbpay:fr-svp-adm, concpro:es-venue, concpro:ncs-pay, concpro:prosp, concpro:br-est, evpl:pt-pay, trava:in-est, bls:meeting-convention-and-event-planners''',
'an employee in concert promotion',
r'''Independent promoters | They live on what remains after a show. An American guide gives a range from \$10,000 to \$1,000,000 a year. @ concpro:berk-pay
How thin the margin is | Small British venues had a profit margin of 2.5~\% in 2025, and 54~\% made no profit. Their live music cost about 256~million pounds and brought in 179~million. @ concpro:mvt
Festivals | Of 546 French festivals, 34~\% closed 2025 with a deficit above 5~\% of the budget, and 25~\% had a surplus. @ concpro:fr-fest
Size of a show | With 122 visitors and tickets at \gbp{11.56}, an average show in a small British venue takes about \gbp{1410}, before tax, fees and staff. @ concpro:mvt, concpro:ex
Employees of venues | A programme worker in a Dutch theatre starts at \eur{2591} a month. A programmer with full responsibility earns \eur{3336} to \eur{4682} between the first and the tenth step. @ artbpay:nl-np, artbpay:nl-np-jobs
Event managers | British event managers earn \gbp{35000} to \gbp{50000}, and heads of events \gbp{70000} or more. @ concpro:prosp''',
r'''Hours | Contracts and budgets fill the day, shows the evening. The settlement often takes place after midnight, and weekends are working days. @ concpro:berk-life, concpro:ncs-pay
Risk | The promoter takes the financial risk of the show. Of the French festivals held in 2025, 36~\% reported extreme weather such as heat, storms or heavy rain, and about a third paid more for insurance. @ concpro:berk, concpro:fr-fest
Growing costs | Four in ten French festivals of popular music paid more for security in 2025 than the year before. In Britain a premises licence for a venue costs between \gbp{100} and \gbp{1905} for the application alone. @ concpro:fr-fest, concpro:uk-prem
Pressure | Problems must be solved within minutes on the night of a show. An American guide describes the work as intense and stressful and names persuasion and resilience among the main qualities. @ concpro:berk-life
Law | Without the declaration a French organiser risks a fine of \eur{1500}, a company \eur{7500}. In England and Wales music without the necessary permission can lead to a fine or to prison. @ concpro:fr-law, concpro:uk-ten
Travel | Promoters often work away from home, and tours fill whole weekends. A local club promoter works mainly in one town. @ concpro:ncs-pay, concpro:berk-life''',
T.mp(['Assistant','Local promoter','Regional\\\\ promoter','Head of tours\\\\ or own firm'],['Programmer\\\\ of a venue','Booking agent','Artist manager','Event manager'],1,'Common moves. Dashed: neighbouring fields.','concpro:berk-route, concpro:ncs-leads'),
r'''Larger shows | Promoters move from clubs to larger halls. In a large company they become responsible for a region and later for national tours. @ concpro:berk-route
Own company | Promoters with experience also work freelance or start their own promotions company. @ concpro:ncs-leads
Venues | Experienced promoters take charge of the programme of a concert hall. In Dutch theatres the head of programming directs the department and controls its budget. @ artbpay:nl-np-jobs
Agent or manager | The contacts with artists also open the way to work as an agent or as a manager of artists. @ concpro:ncs-leads
Size of the market | Ticket income in France reached \eur{1.7}~billion in 2025, 8~\% more than the year before. In Spain it was \eur{807}~million. The number of French festivals with paid entry fell by 9~\%. @ concpro:fr-cnm, concpro:es-apm''',
r'''Artist manager | directs the career of a musician.
Talent agent | sells the shows of the artist to the promoter.
Live sound engineer | mixes the sound of the concert.
Stage manager | runs the show behind the scenes.
Event planner (Book 3) | organises conferences, parties and other events.''')
