from career import *; import tex as T, sys
c=C('artist-manager','artiman',34,'artist managers','SOC 13-1011; ISCO-08 3339; SOC 2020 3416; ROME L1303; CBO 2621-05','')
S=c.source; r=c.row
S('US-BERK-AM','Berklee College of Music, careers, artist manager','https://www.berklee.edu/career-pathways/artist-manager')
S('US-BERK-TM','Berklee College of Music, careers, tour manager','https://www.berklee.edu/career-pathways/tour-manager')
S('EU-EMMA-26','European Music Managers Alliance, survey of music managers, 5 February 2026','https://emma.community/new-survey-indicates-the-majority-of-european-music-managers-are-investing-directly-in-artists-careers/')
S('UK-MMF-CERT','Music Managers Forum, manager certification','https://themmf.net/manager-certification/')
S('UK-MMF-ABOUT','Music Managers Forum, about','https://themmf.net/about/')
S('UK-MMF-ASK','Music Managers Forum, artist seeking manager','https://themmf.net/artist-seeking-manager/')
S('FR-BPI-AGENT','Bpifrance Création, activités réglementées, agent artistique','https://bpifrance-creation.fr/activites-reglementees/agent-artistique')
S('FR-RNCP40399','France compétences, chef de projet musical (RNCP 40399)','https://www.francecompetences.fr/recherche/rncp/40399/')
S('NL-HBA-MIP','Herman Brood Academie, Utrecht, Music Industry Professional','https://hermanbroodacademie.nl/opleiding/music-industry-professional/')
S('UK-BNU-MB','Buckinghamshire New University, BA music business','https://www.bucks.ac.uk/courses/undergraduate/ba-hons-music-business')
S('UK-UWL-MM','University of West London, BA music management','https://www.uwl.ac.uk/course/undergraduate/music-management')
S('UK-NCS-MPM','National Careers Service, music promotions manager','https://nationalcareers.service.gov.uk/job-profiles/music-promotions-manager')
r('berk','United States, Berklee: shapes the career of the artist day by day and in the long run; books shows, plans albums, releases and tours, marketing and merchandise, sees that the artist is paid; negotiates record contracts, settles conflicts in the band, speaks for the artist with labels, producers, agents and promoters; at times helps with mental and physical health; income from the name of the band','list','text','US-BERK-AM')
r('berk-pay','United States, same page: 10 to 20 per cent of the revenue of the client; little money at first; managers of the most famous artists earn millions','10-20','%','US-BERK-AM')
r('berk-route','United States, same page: friends or relatives of an artist without training, or people who work up from local acts, in a management company, or come from work as personal assistant, project manager, talent agent, talent scout; most have several clients; the most successful found companies','list','text','US-BERK-AM')
r('berk-life','United States, same page: little separation of work and free time; meetings and small business by day, concerts and contacts at night; frequent travel; behind the scenes; flexible, organised, thick-skinned','list','text','US-BERK-AM')
r('tour','United States, Berklee, tour manager: a sheet with the plan of each day for band and crew, interviews and visits, the money of the tour and its budget; mostly freelance, paid by the week','list','text','US-BERK-TM')
r('emma-who','Europe, survey of 330 music managers in more than 30 countries, 2025: more than five years in management 64 %, more than ten 42.4 %; 1 to 2 clients 34.2 %, 5 to 9 25.5 %, 10 to 20 12.1 %; more than 49 hours a week 24.7 %','330; 64; 42.4; 34.2; 25.5; 12.1; 24.7','managers; %','EU-EMMA-26')
r('emma-pay','Europe, same survey: 49.1 % earned less than 20,000 euros from management, 24.8 % more than 50,000; 56 % live mainly on commission, 22 % charge fees for advice','49.1; 24.8; 56; 22','%','EU-EMMA-26')
r('emma-inv','Europe, same survey: own savings and income the main source of investment in the artist 56.3 %; no investment 26.2 %; public or private grants 10 %; less than 10,000 euros 49.2 %; recording and writing 32.5 % of the use, tours 18.2 %','56.3; 26.2; 10; 49.2; 32.5; 18.2','%','EU-EMMA-26')
r('emma-rev','Europe, same survey: tours and tickets a very important or significant source of the income of the clients 51.9 %, streaming 17 %, merchandise 14.4 %, music in films and advertising 5.6 %; tours described as typically profitable 60.9 %, in the United Kingdom 45.9 %','51.9; 17; 14.4; 5.6; 60.9; 45.9','%','EU-EMMA-26')
r('emma-skill','Europe, same survey, skills rated very important: live events and tours 70.2 %, negotiation 66.0 %, dealing with vulnerability, health and wellbeing 55.6 %, marketing 50.2 %, accounts and financial planning 49.1 %','70.2; 66.0; 55.6; 50.2; 49.1','%','EU-EMMA-26')
r('mmf-cert','United Kingdom, association of music managers: voluntary certificate for professional members who represent at least one artist, songwriter, producer or musician; law, finance, management, code of practice; valid three years','3','years','UK-MMF-CERT')
r('mmf','United Kingdom, same association: over 1,200 members in the country; guides, training sessions','1200','members','UK-MMF-ABOUT')
r('mmf-co','United Kingdom, same association: 41 management companies among the members','41','companies','UK-MMF-ABOUT')
r('ex','Computed: 20,000 euros at a commission of 15 per cent: 20,000 / 0.15 = 133,300','133300','EUR a year','FR-BPI-AGENT')
r('tour2','United States, Berklee, tour manager: moves to better-known bands, to a record label or a concert promotion company','list','text','US-BERK-TM')
r('berk-first','United States, same page as artiman:berk: it can be difficult to find the first artist; some start with artists they know, others apply to management companies, found their own or join the team of an artist as business manager, agent or personal assistant; the manager does parts of the work of a talent scout, press agent, business manager and talent agent, depending on the stage of the career; partnerships with brands','list','text','US-BERK-AM')
r('mmf-ask','United Kingdom, same association: artists who look for a manager can leave their details in a form, which the members see; the association does not match them itself','rule','text','UK-MMF-ASK')
r('fr-law','France: whoever represents performers for money, also under the name of manager or impresario, needs a written mandate with the tasks, the reports, the pay and the end; at most 10 % of the gross pay of the artist, 15 % with special tasks for the organisation and development of the career; no producing of films; a live producer with a licence takes no commission from the cast; pay not calculated as a percentage: fine of 1,500 euros','10; 15; 1500','%; EUR','FR-BPI-AGENT')
r('fr-cert','France, title chef de projet musical, level 6: strategy, budget, contracts and teams of a musical project; jobs in management, live music, recording and publishing; entry with the level of the baccalauréat, knowledge of the music business and some experience','6','level','FR-RNCP40399')
r('nl-mip','Netherlands, Utrecht, Music Industry Professional, three years of vocational education: copyright, planning for artists, promotion, tour management, booking; half a year of placement at the end; for future bookers, programmers, band managers and tour managers','3','years','NL-HBA-MIP')
r('nl-mipsel','Netherlands, same course, admission: vmbo diploma of the higher tracks, pass to the fourth year of havo or mbo level 2 or 3; application from 1 October to 31 March, a home assignment within 15 days; the first 75 with a good assignment get a place','75; 15','places; days','NL-HBA-MIP')
r('uk-bnu','United Kingdom, Buckinghamshire New University, BA music business: three years; artist management, publishing, contracts, digital marketing; typical offer 88 to 112 tariff points','3; 88-112','years; points','UK-BNU-MB')
r('uk-uwl','United Kingdom, University of West London, BA music management: first year release of recordings, live industry, copyright and contracts; students help in concert promotion and artist management and work for the record label of the university','1','year','UK-UWL-MM')
r('ncs','United Kingdom, careers service, music promotions manager, the nearest profile: starter 25,000, experienced 60,000; publicity, tours with travel and accommodation, contracts, advice to artists on marketing; later agent or manager of artists','25000; 60000','GBP a year','UK-NCS-MPM')
r('fr-est','Estimate, France: posts of the private live sector (artbpay:fr-svp-jobs), September 2026: entry attaché de production 1,935.42; 2--3 and 5 years chargé de production 2,130.59; 10 years administrator of tours 2,875.78','1935.42; 2130.59; 2875.78','EUR a month','B13B-SHARED')
r('uk-est','Estimate, United Kingdom: entry and 2--3 years the starter of artiman:ncs, 25,000; 5 and 10 years the talent agents of taleage:uk-pay, 29,000 to 33,000 and 45,000','25000; 29000-33000; 45000','GBP a year','UK-NCS-MPM')
c.pay('fr',[1935.42,2130.59,2130.59,2875.78],'month',12,2026,'E','artiman:fr-est artbpay:fr-svp-adm artbpay:fr-svp-jobs','Office posts in private live entertainment.',['production assistant','production officer','production officer','tour administrator'])
c.pay('nl',[2421.01,(2756.50,2839.37),3347.10,3850.11],'month',12,2026,'E','artbpay:nl-np artbpay:nl-np-jobs','Programming staff of theatres and concert halls, holiday pay left out.',['assistant, scale 4','programming worker, scale 5, steps 2 and 3','all-round worker, scale 6, step 5','all-round worker, scale 6, step 10'])
c.pay('es',[19475,24551,29627,45204],'year','',2022,'E','taleage:es-est bizbpay:es-35','Representatives and commercial agents, 2022.',['lowest quarter','halfway to the median','median','highest quarter'])
c.pay('pt',[(17000,21000),(20333,23333),(22000,24500),(27000,28000)],'year','',2026,'E','taleage:pt-est bizapay:pt-ad-acc','Account handlers of agencies.',['least of the guide','a third of the way','halfway','most of the guide'])
c.pay('br',[1621,2098,4000,5636],'month',13,2026,'E','taleage:br-est artbpay:br-cg-cult','Cultural producers, wages at hiring.',['lowest tenth','lowest quarter','median','highest tenth'])
c.pay('in',[(35000,42000),(35000,42000),42000,50000],'month',12,2025,'E','taleage:in-est taleage:in-pb taleage:in-pb1','Sellers of advertising time of the public broadcaster.',['range outside the metropolitan cities','range outside the metropolitan cities','grade I','most in the metropolitan cities'])
c.idn('3a','assumed for want of a figure')
c.sa(6,'assumed for want of a figure')
c.us('taleage:us-wage',48010,82890,'year','agents and business managers of artists and athletes')
c.pay('uk',[25000,25000,(29000,33000),45000],'year','',2026,'E','artiman:uk-est artiman:ncs taleage:uk-pay','Careers guides, promotions staff and talent agents, commission left out.',['starter in music promotion','starter in music promotion','experienced talent agent','talent agent with ten years'])
c.save()
T.people('artist-manager','artist managers','stands behind another person; negotiates; plans years ahead',T.oc(62,64,68,48,40),104,110)
T.prompt('artist-manager','backstage-talk','''Backstage corridor of a mid-sized concert venue before the show: an artist manager, a woman of about forty-five of East Asian origin in a dark jacket, shows a tablet with a plain timetable to a young singer with a guitar case. A crew member passes with a flight case. Warm lamp light, neutral walls. No logos, no readable text, no recognisable person.''')
T.write('artist-manager','Artist manager',34,c.codes,'backstage-talk','An artist manager goes through the evening with a singer.',
r'''The job | Plans and runs the career of a musician or band and speaks for them in business matters. @ artiman:berk
Route in | From local bands, a management company or another job in music. @ artiman:berk-route
Licence | None in most places; France requires a written mandate and limits the commission. @ artiman:fr-law, taleage:us-ny
Pay | A share of the income of the artist, usually 10 to 20~\%. For salaried neighbours <<PAY>>. @ artiman:berk-pay, artiman:fr-est
Hours | Long; a quarter of European managers work more than 49 hours a week. @ artiman:emma-who
Status | Mostly self-employed or in small firms. @ artiman:emma-inv, artiman:berk-route''',
r'''An artist manager directs the career of a musician or a band. The manager plans records and tours, negotiates contracts and gives advice on everyday decisions. The pay is a share of what the artist earns. @ artiman:berk, artiman:berk-pay
Planning | Manager and artist agree on goals for the next months and years. The manager plans recordings, release dates and concerts in an order that builds an audience. Marketing and the sale of shirts or records are part of the plan. @ artiman:berk
Negotiating | Record labels, producers, booking agents and promoters deal with the manager first. The manager negotiates the contracts and checks later whether the other side keeps to them. @ artiman:berk
Money | The manager sees that fees and royalties arrive and that tours stay within the budget. In a European survey 52~\% of the managers called tours and tickets a significant source of their clients' income. Streaming was named by 17~\%, merchandise by 14~\% and music in films and advertising by 6~\%. @ artiman:berk, artiman:emma-rev
Many roles | The tasks change with the size of the act. For a new artist the manager also does work that a talent scout, a press officer, a business manager or an agent does for a famous one. Employers and partners hear the artist's interests from the manager. @ artiman:berk-first, artiman:berk
Brand partnerships | Managers use the name of the band for additional income. They look for companies as partners and negotiate what the artist does for them. @ artiman:berk-first, artiman:berk
On tour | Managers of small bands travel with them. Larger tours have a tour manager, who writes the plan for each day and controls the money on the road. @ artiman:tour, artiman:berk-life
Conflicts and health | Managers settle disputes within a band. At times they also help a client with physical or mental health. In the European survey 56~\% rated the care for health and wellbeing as very important for the job. @ artiman:berk, artiman:emma-skill
Investing | Many managers pay for the first recordings or a video of a new artist. In a European survey 56~\% named their own savings and income as the main source of this money. About half of them have less than \eur{10000} to invest, and recording and writing take the largest part. @ artiman:emma-inv
Manager and agent | A talent agent finds engagements and negotiates them for many clients. A manager has few clients and looks after the whole career. In New York a manager who finds work only occasionally does not need the licence of an agency. @ taleage:us-ny, artiman:emma-who, artiman:berk''',
r'''9.30 | E-mails from a label in Berlin and a festival in Spain. @ artiman:berk
10.30 | Call with the lawyer about a record contract. One clause gives the label the rights for too long. @ artiman:berk
12.00 | The drummer and the singer disagree about the next single. The manager listens to both. @ artiman:berk
14.00 | Budget for a tour of eleven cities. The hotel costs are too high by 900 euros. @ artiman:tour
16.00 | Meeting with a designer about the cover and the shirts. @ artiman:berk
18.00 | Arrival at the club. The fee and the time of the show are checked against the contract. @ artiman:berk
20.30 | The band plays. The manager talks with a promoter from another city at the bar. @ artiman:berk-life
23.45 | The fee is settled, and the plan for the next day is sent to everyone. @ artiman:tour''',
r'''No training is required. People enter the job through an artist, through a company or from a neighbouring occupation. @ artiman:berk-route
With a band | Many managers begin with friends or with a local band. They book concerts, answer e-mails and learn the business as the band grows. @ artiman:berk-route
In a company | Management companies hire assistants. They keep diaries, book travel and prepare contracts for experienced managers, and later they receive artists of their own. @ artiman:berk-route, taleage:uk-route
From another job | Personal assistants, talent agents and project managers change to management. Work in a label or for a promoter also brings the necessary contacts. @ artiman:berk-route, artiman:ncs
Vocational course | In Utrecht a three-year course trains bookers, tour managers and band managers. Copyright, promotion and the planning of tours are taught, and the last placement lasts half a year. @ artiman:nl-mip
Degree | British universities offer three-year degrees in music business or music management. Students learn about contracts, publishing and marketing and run small concerts or a record label. Conservatoires in Spain have a speciality in production and management. @ artiman:uk-bnu, artiman:uk-uwl, artbsch:es-rd631
French title | France has a title for heads of musical projects at the level of a bachelor's degree. It covers strategy, budget, contracts and teams, and management companies are among the employers. @ artiman:fr-cert
Certificate | The British association of music managers certifies members who already represent an artist. The certificate covers law, finance and good practice and is valid for three years. @ artiman:mmf-cert''',
T.route([['Local band\\\\ or friends','Course in\\\\ music business'],['Assistant in a\\\\ company','Manager of a\\\\ first artist'],['Manager with\\\\ several artists'],['Own company']],None,'Common routes into artist management.','artiman:berk-route, artiman:nl-mip'),
T.tab('routes',[r'title \loc{chef de projet musical}, level 6; written mandate & none found & \loc{baccalauréat}, some experience @ artiman:fr-cert, artiman:fr-law',
r'\loc{mbo}, Music Industry Professional & 3 years & \loc{vmbo} or \loc{mbo} level 2 or 3, assignment @ artiman:nl-mip, artiman:nl-mipsel',
r'\loc{título superior de música}, production and management & 4 years & \loc{Bachillerato} and specific test @ artbsch:es-rd631',
r'\loc{licenciatura} in theatre, production & 3 years & interview and written test @ artbsch:pt-estc-prod, artbsch:pt-lic',
r'practice; \loc{bacharelado} & 4 years & entrance exam @ scideg:br-bio, scideg:br-enem',
r'practice; bachelor & 3 to 4 years & class 12 and entrance exam @ scideg:in-12',
r'practice; \loc{sarjana} & 4 years & national test or own test @ dev:id-s1',
r'practice; bachelor & 4 years & school marks and two national tests @ dev:sa-bach',
r'practice; often a bachelor & 4 years & own selection by each university @ artiman:berk-route, bls:nc-agents-and-business',
r'none required; degree in music business & 3 years & 88 to 112 points at A level or equal @ artiman:uk-bnu']),
r'''Finding artists | The selection works in both directions. Managers go to concerts and listen to recordings, and artists choose the person they trust. The British association lets artists leave their details in a form that all its members can see. @ artiman:berk-life, artiman:mmf-ask
How many | A third of the managers in the European survey have one or two clients. A quarter have five to nine. @ artiman:emma-who
Utrecht | The course for the music industry has 75 places. Applicants do an assignment at home within 15 days, and those who do it well are admitted in the order of application. @ artiman:nl-mipsel
Lisbon | The state theatre school offers 17 places for production. A written test counts for 65~\% and an interview for 35~\%. @ artbsch:pt-estc-prod
First post | The first artist is hard to find. People begin with musicians they know, apply to a management company or join the team of an artist as assistant or agent. The British association has more than 1,200 members, among them about 41 companies. @ artiman:berk-first, artiman:mmf, artiman:mmf-co''',
T.tab('sel',[r'\loc{Chef de projet musical} & file, some experience in music @ artiman:fr-cert',r'Herman Brood Academie, Utrecht & 75 places, home assignment @ artiman:nl-mipsel',r'Higher conservatoires, management & specific entrance test @ artbsch:es-rd631',
r'ESTC, Lisbon, production & 17 places (2026/27) @ artbsch:pt-estc-prod',r'Public universities, \loc{Sisu} & marks of the national exam @ scideg:br-enem',r'none found & -- @ taleage:in-est',r'Universities, \loc{sarjana} & national test or own test @ dev:id-s1',r'Universities, bachelor & school marks and two national tests @ dev:sa-bach',r'Agents and business managers & 26,900 jobs in the country @ bls:nc-agents-and-business',r'Buckinghamshire, music business & 88 to 112 points @ artiman:uk-bnu']),
r'''No country publishes a yearly pay for artist managers. All <<NN>> cells (\textsf{E}) are estimates from salaried posts near the job. The American ones are national wages of agents and business managers, athletes' managers included. The French ones come from production staff of private live entertainment, the British ones from guides for promotion staff and agents. The Dutch ones follow the staff who book the programme of theatres and concert halls. The others show commercial agents, account handlers, cultural producers or public servants. A manager who lives on commission may earn far less or far more. @ taleage:us-wage, artiman:fr-est, artiman:uk-est, artbpay:nl-np, taleage:es-est, taleage:pt-est, taleage:br-est, taleage:in-est, artiman:emma-pay''',
'a salaried post close to artist management',
r'''Commission | Managers receive 10 to 20~\% of the income of the artist. In France the limit is 10~\% of the artist's gross pay, or 15~\% when the manager also develops the career. @ artiman:berk-pay, artiman:fr-law
What European managers earn | In a survey of 330 managers for 2025, 49~\% earned less than \eur{20000} from management. About 25~\% earned more than \eur{50000}. @ artiman:emma-pay, artiman:emma-who
What a commission means | At a commission of 15~\%, a manager receives \eur{20000} only when the artists together earn about \eur{133000}. @ artiman:ex
Other models | In the same survey 56~\% live mainly on commission, and 22~\% charge a fee for their advice. @ artiman:emma-pay
At the beginning | A new manager often earns almost nothing, because the artist does not earn yet. Managers of world-famous artists earn millions. @ artiman:berk-pay''',
r'''Hours | Office work fills the day, and concerts fill the evening. Work and free time are hard to separate. @ artiman:berk-life
Travel | Managers visit concerts, festivals and partners in other cities. With small bands they go on the whole tour. @ artiman:berk-life
Risk | The income depends on a few artists. In the European survey 34~\% of the managers had only one or two clients. About 61~\% of the managers say that tours usually make a profit; in Britain the share is 46~\%. @ artiman:emma-rev, artiman:emma-who
Pressure | Managers work around the clock at busy times. They remain in the background, argue for the artist with labels and promoters and need a thick skin. @ artiman:berk-life, artiman:berk
Skills | European managers rate live events and tour management as the most important skill (70~\%), before negotiation (66~\%), marketing (50~\%) and accounting (49~\%). @ artiman:emma-skill
Contracts | A written contract names the tasks, the commission and the end. In France these points are compulsory, and an agent who is not paid by percentage can be fined \eur{1500}. @ artiman:fr-law''',
T.mp(['Assistant','Manager of one\\\\ artist','Manager of\\\\ several artists','Head of a\\\\ company'],['Tour\\\\ manager','Booking\\\\ agent','Record label','Concert\\\\ promoter'],1,'Common moves. Dashed: neighbouring fields.','artiman:berk-route, artiman:tour, artiman:ncs'),
r'''Own company | Successful managers found a company, take on more artists and employ other managers. @ artiman:berk-route
More clients | Most long-term managers look after several artists at the same time. Their income then no longer depends on one career. @ artiman:berk-route, artiman:berk-pay
Labels and publishers | Holders of the French project title also work as product managers in record companies, as talent scouts or in music publishing. @ artiman:fr-cert
Live music | Tour managers with experience move to better-known bands, to labels or to concert promoters. @ artiman:tour2
Experience | In the European survey 42~\% of the managers had done the job for more than ten years. @ artiman:emma-who''',
r'''Talent agent | finds work for actors, musicians and other artists.
Concert promoter | organises concerts and carries the financial risk.
Music producer | makes the recordings.
Musician | plays and writes the music.
Film and TV producer | finances and organises films and programmes.''')
