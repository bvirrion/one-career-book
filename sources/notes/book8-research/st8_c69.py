from h import *
from fin import fin
S='fisher'; p='fishr'
c=C(S,p,'fisher',69,intro="Pay counts from the first season as a member of the crew; later figures include the step to skipper where a source gives it. Shared rows: `farmp`, `fishf`, `minw`, `indpay`, `scipay`, `scist`.\nCodes (not printed): O*NET-SOC 45-3031.00, 53-5021.00; ISCO-08 6222, 6223, 9216; SOC 2020 9119, 5119; ROME N3101, N3102; CBO 6310, 6311.\nNot read: seafish.org and gov.scot (closed by robots.txt), bls.gov chart of fatal injuries (403), enim.eu (refuses automated reading), findajob.dwp.gov.uk (no answer).")
s=c.src; r=c.row
s('FR-DREETS-PART','DREETS Bretagne and Pays de la Loire, information sheet, pay by share in fishing, January 2023','https://bretagne.dreets.gouv.fr/sites/bretagne.dreets.gouv.fr/IMG/pdf/fiche_portant_sur_le_salaire_a_la_part_a_la_peche.pdf')
s('FR-ENIM-26','L\'Officiel des métiers, lump-sum wages of seafarers from 1 April 2026 (order of 19 March 2026)','https://www.lofficieldesmetiers.fr/?p=5396')
s('FR-MER-FORM','French Ministry for the Sea, brochure on initial maritime training, 2025','https://formations.mer.gouv.fr/sites/default/files/2025-05/brochure-formation-initiale-maritime%20VF.pdf')
s('FR-FAM-MER26','FranceAgriMer, sector sheet on fishing and aquaculture, February 2026','https://www.franceagrimer.fr/sites/default/files/2026-02/35_FICHE_FILIERE_PECHE_AQUA_2026.pdf')
s('NL-WUR-FISH','Wageningen University & Research, fisheries record modest profit for second consecutive year, 10 July 2026','https://www.wur.nl/en/news/fisheries-record-modest-profit-second-consecutive-year')
s('NL-WUR-KOT','Wageningen Social & Economic Research, economic developments of the cutter fleet 2025','https://edepot.wur.nl/708544')
s('PT-BTE30','Boletim do Trabalho e Emprego no. 30 of 15 August 2026: company agreement of Primemarineship','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte30_2026.pdf')
s('UK-MAIB-24','Marine Accident Investigation Branch, annual report 2024','https://assets.publishing.service.gov.uk/media/687903be760bf6cedaf5be62/2025-MAIBAnnualReport2024.pdf')
s('US-AK-FISH','Alaska Department of Labor and Workforce Development, fishing vessel jobs','https://jobs.alaska.gov/seafood/fishing.html')
s('US-AK-HARV','Alaska Department of Labor and Workforce Development, career streams, harvesting','https://jobs.alaska.gov/seafood/careerstreams/harvesting.htm')
s('US-ONET-3031','O*NET OnLine, fishing and hunting workers (45-3031.00)','https://www.onetonline.org/link/details/45-3031.00')
s('ES-TODOFP-MAR','TodoFP (Spanish Ministry of Education), family of sea and fishing courses','https://www.todofp.es/que-estudiar/familias-profesionales/maritimo-pesquera.html')
s('SA-IRSHAD-FW','Human Resources Development Fund, careers guide, high-seas fisher','https://irshad.hrdf.org.sa/en/careers/search-job/4133')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-part','France, pay by share: the catch is sold, the common costs named in the contract are taken off (fishing gear and its upkeep, transport of the fish, some taxes, food), and the rest is divided between the boat and the crew; the owner must keep the accounts open for the labour inspector','text','text','FR-DREETS-PART')
r('fr-min','France, crew paid by share on small-scale boats: a guaranteed minimum for each day worked equal to the yearly lump-sum wage of category 4 divided by 225 days, checked every half-year; the owner pays the difference','225','days','FR-DREETS-PART')
r('fr-enim','France, lump-sum wages of seafarers from April 2026, a year: category 3 22,044.98; category 4 24,318.23; category 7 28,522.44; category 10 33,340.30; category 12 39,297.69','24318.23; 28522.44; 33340.30','EUR a year','FR-ENIM-26')
r('fr-day','Calculation from fishr:fr-min and fishr:fr-enim: 24,318.23 / 225 = 108.08 a day','108.08','EUR a day','FR-ENIM-26')
r('fr-fleet','France: 4,240 vessels in the mainland fleet in 2023, 3,411 of them under 12 metres and 194 over 24; 474,000 tonnes caught in 2024; 34 fish auctions; scallops, sardine, monkfish, hake and mackerel sold most','4240; 3411; 194; 474000; 34','vessels; tonnes; auctions','FR-FAM-MER26')
r('fr-mar','France, maritime schools of the ministry for the sea, most pupils boarding: CAP for the basic level of a sailor or engine hand; vocational baccalaureate in running a maritime business, fishing option, or marine farming; BTS in fishing and the marine environment; certificates of deckhand, captain 200 fishing and fishing skipper on the way','list','text','FR-MER-FORM')
r('nl-share','Netherlands, cutters: fuel and other costs of the trip are taken from the sales first; the rest is divided between crew and owner by fixed percentages; cheaper fuel in 2025 left more to divide','text','text','NL-WUR-KOT')
r('nl-fleet','Netherlands 2025: cutter fleet with sales of about 196 million euros and a net result of about 15 million; average hull almost 40 years old','196; 15; 40','million EUR; years','NL-WUR-FISH')
r('nl-n','Netherlands, first half of 2025: 204 cutters active, after 224 in 2023 and 212 in 2024','204; 224; 212','vessels','NL-WUR-KOT')
r('pt-ae','Portugal, company agreement of a crewing firm, from August 2026, a month: fisher 1,105.00 base, 276.25 for freedom from fixed hours, 349.47 for days on board, 218.42 share of days off, holiday and Christmas pay: 1,949.14 in all; boatswain 2,580.53; cook 1,980.01; captain 4,175.00; for about 30 workers','1949.14; 2580.53; 1980.01; 4175.00','EUR a month','PT-BTE30')
r('uk-maib','United Kingdom, deaths of fishing vessel crew 2015 to 2024: 7, 9, 5, 6, 5, 2, 10, 3, 4, 2, together 53; 22 deaths and injuries reported in 2024; 4,728 fishing vessels registered; both deaths of 2024 were crew lost overboard','53; 2; 22; 4728','persons; vessels','UK-MAIB-24')
r('us-ak','United States, Alaska: employers look for people free for the whole season, able to stand and work long hours and move heavy objects, who get on with others in wet, cold and remote places; warning: for every success there are many failures, and fishing is rated as one of the most hazardous occupations of the country','text','text','US-AK-FISH')
r('us-duties','United States, Alaska, deckhand: watches at lookout, wheel and engine; fastens floats, weights and markers, guides nets and lines aboard, takes fish out, sorts, cleans, returns undersized or illegal catch, stows it on ice, washes the deck, small repairs; the greenhorn, the least experienced, gets the smallest percentage of the catch; other posts: deck boss, engineer, cook, captain','list','text','US-AK-HARV')
r('us-cap','United States, Alaska, captain: finds the grounds, steers, directs the fishing, keeps the log, buys fuel, food and gear, arranges the sale of the catch','list','text','US-AK-HARV')
r('us-cond','United States, fishing and hunting workers: 89 % outdoors in all weathers every day; 80 % more than 40 hours a week; 60 % a lot of freedom in decisions; 58 % protective gear every day','89; 80; 60; 58','%','US-ONET-3031')
r('es-fp','Spain, vocational courses: middle grade in coastal navigation and fishing, higher grade in maritime transport and deep-sea fishing, others in diving, engines and aquaculture','list','text','ES-TODOFP-MAR')
r('sa-fw','Saudi Arabia, careers guide of the state fund: coastal and high-seas fishers and boat captains as occupations of their own','text','text','SA-IRSHAD-FW')
a=2700926; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-pkl','Calculation from indpay:id-jt-dist (minimum of the port city of Pekalongan, 2,700,926) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2700926-{ids[2]}','IDR a month','IP-ID-JT')
four(c,'fr',(24318.23,(28000,29999),(30000,34999),(30000,34999)),'year','',2026,'AEEE',('fishr:fr-min fishr:fr-enim','scipay:fr-692a','scipay:fr-692a','scipay:fr-692a'),'Guaranteed minimum of crew paid by share, 225 days of work.',('','most frequent band at 23 to 26 years, 2023','most frequent band from 27 years, 2023','most frequent band from 31 years, 2023'),desc=('','band of fishers and fish farm workers aged 23 to 26 (scipay:fr-692a)','band from 27 years','band from 31 years'),src='INSEE-BTS2023',unit='EUR a year')
four(c,'nl',(2636.54,(2788.61,2864.65),3208.47,(3506.01,3924.22)),'month',12,2026,'EEEE','farmp:nl-ot farmp:nl-otf','Crew pay is a share of the catch and no figure for one person was found: the agreement for open cultivation taken instead.',('group E assumed','group E assumed','group F assumed','groups F to G assumed'),desc=('agreement for open cultivation (farmp:nl-ot), group E, assumed','the same after two or three years','group F after five years, assumed','top of group F to top of group G, assumed'),src='NL-CAO-OT',unit='EUR a month')
four(c,'es',(17094,17360.67,19558.69,21930.88),'year','',2026,'SEEE',('minw:es-smi','fishf:es-pay','fishf:es-pay','fishf:es-pay'),'Legal minimum; no published table for fishing boats was found.',('','specialist of marine aquaculture assumed','first-class hand of marine aquaculture assumed','boat skipper of marine aquaculture assumed'),desc=('','specialist of the agreement for marine aquaculture (fishf:es-pay), assumed','first-class hand, assumed','boat skipper, assumed'),src='ES-BOE-6078',unit='EUR a year')
four(c,'pt',(1949.14,1949.14,1949.14,(1949.14,2580.53)),'month',12,2026,'AAAE','fishr:pt-ae','Company agreement of a crewing firm, fisher, days on board and holiday pay included.',('','','','fisher to boatswain assumed'),desc='fisher to boatswain of the same agreement (fishr:pt-ae), assumed',src='PT-BTE30',unit='EUR a month')
four(c,'br',(1884.75,1884.75,2443,2972),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul, which names fishing firms.',('','','mean of the self-employed in agribusiness','mean of employees in agribusiness'),desc=('','','mean of the self-employed in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(12896,15262),(13988,16562),(15262,18330)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('unskilled class assumed','semi-skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('legal minimum of the unskilled class (farmp:in-month), assumed','legal minimum of the semi-skilled class, assumed','legal minimum of the skilled class, assumed','legal minimum of the highly skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','fishr:id-pkl','fishr:id-pkl','fishr:id-pkl'),'Legal minimum of the port city of Pekalongan, first year of work.',('','minimum of the city times the seniority of the civil service','minimum of the city times the seniority of the civil service','minimum of the city times the seniority of the civil service'),desc='minimum of the city of Pekalongan times the seniority growth of the civil-service scale (fishr:id-pkl)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'EEEE','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners; for Saudi nationals only.',('group of farm workers assumed',)*4,desc='pay table of government wage earners (farmp:sa-ordp), group of farm workers and animal keepers, assumed for a fisher',src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',(31760,36630,44990,(58220,92460)),'year','',2025,'EEEE',('farmp:us-w2',)*4,'National wages of fishing and hunting workers in employment.',('10th percentile','median','75th percentile','90th percentile to the median of captains and mates'),desc=('10th percentile of fishing and hunting workers (farmp:us-w2)','median (farmp:us-w2)','75th percentile (farmp:us-w2)','90th percentile to the median of captains, mates and pilots of vessels (farmp:us-w2)'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,26916,30060,30060),'year','',2026,'SEEE',('minw:uk-nlw cropf:uk-basis','scipay:uk-9119','scipay:uk-5119','scipay:uk-5119'),'Legal minimum for 39 hours a week; crew paid by share have no such floor.',('','median of fishing and other elementary farm jobs, 2025','median of skilled farm and fishing trades, 2025','median of skilled farm and fishing trades, 2025'),desc=('','median of SOC 9119, fishing and other elementary agriculture occupations (scipay:uk-9119)','median of SOC 5119, agricultural and fishing trades (scipay:uk-5119)','the same'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Fisher',no=69,prefix=p,codes='O*NET-SOC 45-3031.00, 53-5021.00; ISCO-08 6222, 6223, 9216; SOC 2020 9119, 5119; ROME N3101, N3102; CBO 6310, 6311',art='a fisher',plural='fishers',
img='fisher-hauling',cap='Hauling creels at first light. The empty ones go back, the full ones are sorted at once.',
glance=[('The job','Catches fish, crabs and shellfish with nets, lines and traps, from a boat.','fishr:us-duties, fishr:fr-fleet'),
('Route in','A place on a boat, or a maritime school after lower secondary school.','fishr:us-duties, fishr:fr-mar'),
('Licence','A medical and a sailor\'s certificate for the crew; a skipper\'s certificate for the wheel.','fishr:fr-mar, fishf:uk-ssf'),
('Pay','Often a share of the catch. In employment from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Over 40 a week for four in five; days or weeks at sea.','fishr:us-cond, fishr:pt-ae'),
('Risk','53 deaths in the British fleet in ten years.','fishr:uk-maib')],
job=[("Few jobs are this simple to describe and this hard to do. A boat goes out, puts gear into the water, hauls it back and brings home what is in it.",'fishr:us-duties'),
('Small boats, big boats.',"In mainland France 3,411 of 4,240 fishing vessels are shorter than twelve metres. They leave before dawn and are back by the afternoon. The few large ones stay out for days or weeks.",'fishr:fr-fleet, fishr:pt-ae'),
('Setting.',"Floats, weights and markers are fastened, the net or the string of traps runs out over the stern. Fingers and feet stay away from running rope.",'fishr:us-duties'),
('Hauling.',"The winch pulls, the crew guides the gear aboard. Now everything goes fast: fish out of the mesh, sorted, gutted, rinsed, on ice in the hold.",'fishr:us-duties'),
('What must go back.',"Every species has its rules on size, season and quantity. Animals that are too small or not allowed are put back into the sea, and the catch is written into the log.",'fishr:us-duties, fishr:us-cap'),
('Many ways to catch.',"Nets towed over the ground, nets set in a ring around a shoal, lines with hooks, pots for crabs and lobsters, dredges for scallops. Each needs its own boat, its own grounds and its own skill. A salmon seiner has a second small boat, whose driver holds one end of the net while the circle closes.",'fishr:us-duties, fishr:us-gear'),
('Watch.',"Between hauls somebody stands at the wheel, somebody looks after the engine, somebody cooks. On a crew of five each does several jobs.",'fishr:us-duties'),
('Harbour.',"Unloading, fish auction, fuel, ice. Then the net is mended, because a hole costs money tomorrow.",'fishr:us-cap, fishr:fr-fleet'),
('The skipper.',"Chooses the ground, steers, keeps the log, buys fuel and food, arranges the sale. A wrong guess is paid for by the whole crew.",'fishr:us-cap, fishr:fr-part')],
people='28/72/48, 40/76/58, 26/68/46, 32/74/54, 18/54/34',reason=(88,14,94,12),why='reading sea, weather and instruments; the skipper needs more than the deckhand',
day=[('3.40.',"The engine shakes the bunk awake. Tea, two pullovers, oilskins.",'fishr:us-duties'),
('4.15.',"Harbour lights astern. Forecast: north-west four, five later.",'fishr:us-cap, fishr:us-duties'),
('5.50.',"First string of creels. Hook, winch, pot on the rail. Two brown crabs, one too small. Back it goes.",'fishr:us-duties'),
('7.30.',"Forty pots done. Bait stinks, nobody notices any more. The youngest stacks, the oldest ties.",'fishr:us-duties'),
('9.10.',"A pot stuck on the ground. The boat goes round it slowly, the rope groans, comes free.",'fishr:us-duties, fishr:us-cap'),
('11.30.',"Bread and sausage standing up. The wind is a five now.",'fishr:us-cond'),
('13.20.',"In the lee of the pier. Crates up, weighed, the buyer's van waits with its doors open.",'fishr:us-cap'),
('15.00.',"Two pots to mend, deck hosed. The skipper types the catch into the log. Tomorrow at four? Tomorrow at four.",'fishr:us-duties, fishr:us-cap')],
routes=[("The oldest route still works: ask on the quay. A better one goes through school.",'fishr:us-ak, fishr:fr-mar'),
('Greenhorn.',"In Alaska the beginner on deck has a name and the smallest share of the catch. The state's employment office tells applicants what boats look for: people who are free for the whole season, can stand and lift for hours, and get along with others in the cold.",'fishr:us-duties, fishr:us-ak'),
('Maritime school.',"France runs its maritime schools under the ministry for the sea, and most pupils board there. The \\loc{CAP} trains a deckhand or engine hand. The vocational baccalaureate adds how to run a fishing business, and the certificates needed to command small vessels.",'fishr:fr-mar'),
('Spain.',"A middle-grade course covers coastal navigation and fishing, a higher one deep-sea fishing and transport.",'fishr:es-fp'),
('University.',"Fishery engineering in Brazil leads ashore more often than out to sea: to processing, fish farms and the authorities.",'scist:br-unesp'),
('Two trades at once.',"On small boats everybody fishes and does something else as well: engine, galley, wheel. Whoever arrives with a trade, as a mechanic for instance, has a use for it on board.",'fishr:us-duties'),
('Becoming skipper.',"Time on deck comes first, then the certificates. In France the certificates climb from deckhand to the captain's certificate called \\loc{capitaine 200 pêche} and to fishing skipper.",'fishr:fr-mar')],
fig1=routes(['Lower\\\\ secondary school','Maritime\\\\ school','A place\\\\ on a boat','Deckhand\\\\ certificate','Fisher','Mate or\\\\ engineer','Skipper']),
fig1led='fishr:fr-mar, fishr:us-duties',fig1cap='Usual routes from the quay to the wheelhouse.',
rt=dict(fr=(r"\loc{CAP} or \loc{bac pro}, maritime school",'2 to 3 years','lower secondary school','fishr:fr-mar'),
nl=("a place on a cutter; maritime course",'none found','school certificate, or none','stappr:nl-roa-bbl3-level'),
es=(r"\loc{Técnico en Navegación y Pesca de Litoral}",'middle grade','lower secondary certificate','fishr:es-fp'),
pt=("a place on a boat; seafarer's papers",'on the job','compulsory school','fishr:pt-ae'),
br=(r"practice; \loc{Engenharia de Pesca}",'5 years','university entrance test','scist:br-unesp'),
**{'in':("family boat; degree in fisheries",'practice, or 4 years','national entrance test','farmst:in-icar')},
id=("family boat; degree in fishery products",'practice, or 4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'3 years','primary school','fishr:sa-fw'),
us=("a season as greenhorn",'on the job','none; crew licence in Alaska','fishr:us-ak, fishr:us-duties'),
uk=("a place on a boat; safety courses",'on the job','seafarer\'s medical','fishf:uk-ssf, fishr:uk-maib')),
sel=[("Boats take whom they can trust. A small crew has no room for somebody who does not pull along.",'fishr:us-ak'),
('A frank warning.',"The labour department of Alaska writes that for every success story there are many failures, and advises applicants to find out why the last crew member left. A boat with many empty bunks in high season deserves questions.",'fishr:us-ak'),
('Schools.',"The French maritime schools are small, with 90 to 270 pupils each. Some take apprentices, and the same schools train sailors who come back for the next certificate.",'fishr:fr-sch'),
('Brazil.',"Fishery engineering at the São Paulo state university had 24 places and 0.9 candidates for each.",'scist:br-unesp'),
('Indonesia.',"75 places a year for the technology of fishery products at Universitas Gadjah Mada.",'scist:id-ugm'),
('The boat itself.',"To become an owner takes a vessel, a licence and money. Many boats are old. The average Dutch cutter has a hull of nearly 40 years, and researchers doubt that present profits pay for a new fleet.",'fishr:nl-fleet')],
st=dict(fr=('Maritime schools of the ministry','90 to 270 pupils each','fishr:fr-sch'),
nl=('On a cutter','--','fishr:nl-n'),
es=('Vocational schools for sea and fishing','no figure found','fishr:es-fp'),
pt=('On a boat','--','fishr:pt-ae'),
br=('Unesp, fishery engineering','24 places, 0.9 candidates a place','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, fishery products','75 places','scist:id-ugm'),
sa=('Intermediate and vocational schools','no figure found','fishr:sa-fw'),
us=('On a boat','--','fishr:us-ak'),
uk=('On a boat','--','fishr:uk-maib')),
meas="Pay before tax of crew members in employment, or guaranteed minimum pay. A share of the catch can be far higher or lower than these figures. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('The share.',"On most boats nobody earns a fixed wage. In France the catch is sold, the common costs named in the contract are taken off, and the rest is divided between the boat and the crew. Dutch cutters work the same way, with fixed percentages. When fuel became cheaper in 2025, more was left to divide.",'fishr:fr-part, fishr:nl-share'),
('The floor.',"French crews on small-scale boats have a guaranteed minimum for each day worked. With the rates of April 2026 it comes to about \\eur{108}. It is checked every half-year, and the owner must make up the difference.",'fishr:fr-min, fishr:fr-day'),
('Good weeks and bad.',"A share follows the auction. A full hold on a day of low prices may bring less than half a hold on a good one, and a week in harbour brings nothing but the guaranteed minimum, where there is one.",'fishr:fr-part, fishr:fr-min'),
('Portugal.',"One crewing company has signed an agreement with fixed pay. A fisher gets \\eur{1105} a month as a base. With the supplements for days on board, for irregular hours and for holidays it is \\eur{1949.14}. The boatswain has \\eur{2580.53}, the captain \\eur{4175}.",'fishr:pt-ae'),
('France in figures.',"Full-time fishers and fish farm workers from the age of 27 most often earned \\eur{30000} to \\eur{34999} in 2023.",'scipay:fr-692a'),
('United States.',"Fishing workers in employment earned \\usd{36630} in the middle in 2025, captains and mates of all kinds of vessels \\usd{92460}. Self-employed fishers are in neither figure.",'farmp:us-w2'),
('Dutch cutters.',"The whole fleet sold fish for about \\eur{196} million in 2025 and kept about \\eur{15} million as profit. 204 boats were active in the first half of the year, twenty fewer than two years before.",'fishr:nl-fleet, fishr:nl-n')],
cond=[('Danger.',"Between 2015 and 2024 53 people died on British fishing vessels, in the worst year ten and in the best two. Both deaths of 2024 were crew members lost overboard. Alaska calls the trade one of the most hazardous in the country.",'fishr:uk-maib, fishr:us-ak'),
('What goes wrong.',"British investigators name the causes in their reports: no safe procedure for shooting the nets, a damaged life jacket, too little practice in getting somebody back on board. Most of it can be put right before the boat leaves.",'fishr:uk-safe'),
('Weather.',"89 per cent of American fishing workers are outside in all weathers every day. Work goes on in rain, spray and darkness, on a deck that moves.",'fishr:us-cond'),
('Hours.',"Four in five work more than 40 hours a week. Tides and fish set the clock, and sleep comes in pieces.",'fishr:us-cond, fishr:us-duties'),
('Away.',"Coastal fishers sleep at home. On distant waters the crew shares cabins for weeks, and the Portuguese agreement pays a supplement for every day on board and a share for the days off.",'fishr:pt-ae'),
('On deck.',"Watch at the wheel and the lookout, nets in and out, sorting, gutting, ice, washing down, small repairs: a deckhand in Alaska does all of it in turn.",'fishr:us-duties'),
('Body.',"Standing, hauling, lifting wet weight with cold hands. Boat employers in Alaska ask outright whether applicants can stand for long hours and move heavy objects.",'fishr:us-ak, fishf:uk-ssf'),
('Freedom.',"Six in ten American fishing workers say that they have a lot of freedom in their decisions.",'fishr:us-cond')],
fig2=moves(['Deckhand','Mate or\\\\ deck boss','Skipper','Own boat'],['Engine\\\\ hand','Fish farm','Harbour or\\\\ fish auction','Patrol or\\\\ inspection']),
fig2led='fishr:us-duties, fishr:us-cap, fishr:fr-mar',fig2cap='Common moves. Dashed: with the same sea legs, elsewhere.',
lead=[('Deck boss and mate.',"The lead deckhand is chosen by the captain and directs the work on deck. The step brings a larger share.",'fishr:us-duties'),
('A boat of one\'s own.',"In mainland France eight vessels in ten are shorter than twelve metres. On such a boat the owner decides, sells and pays, and the boat's share of the catch has to cover the vessel.",'fishr:fr-fleet, fishr:fr-part'),
('Engine.',"Whoever likes machines becomes engineer, repairs winches and pumps, and still helps on deck.",'fishr:us-duties'),
('Skipper.',"Needs certificates, knowledge of the grounds and the trust of a crew. With money, or a bank, the next step is a boat of one's own.",'fishr:us-cap, fishr:fr-mar'),
('Other vessels.',"Sailors with fishing papers also move to ferries, tugs, survey ships and patrol boats, usually with a further certificate.",'fishr:fr-mar'),
('Fish farms.',"The world's catch has stood still since the late 1980s, while farms have grown. The British careers service counts sea fishing as useful experience for work there.",'fishf:fao, fishf:uk-ncs')],
rel=[r"\textbf{Fish farmer} (\cref{ch:fish-farmer}): feeds the fish first.",r"\textbf{Fisheries officer} (this book): checks catch, gear and log.",
r"\textbf{Marine biologist} (\cref{ch:marine-biologist}): counts the stocks on which quotas rest.",r"\textbf{Oceanographer} (\cref{ch:oceanographer}): studies the same sea with instruments.",
r"\textbf{Farm worker} (\cref{ch:farm-worker}): seasonal work with a firm floor."],
prompt="""On the deck of a small coastal fishing boat at dawn: a fisher of about forty-five, of West African appearance, in yellow oilskins, a plain life vest and gloves, pulls a round lobster pot over the rail while a younger
crew member reaches for it; coils of rope, plastic crates with ice, grey-blue sea with a light swell. Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or
brand.""")
r('fr-sch','France, maritime vocational schools: between 90 and 270 pupils each, most of them boarding; school route, also apprenticeship and further training','90-270','pupils','FR-MER-FORM')
r('us-gear','United States, fishing workers: nets, lines, traps, dredges and diving gear; attach floats, weights, flags and markers, bait and set traps; seine skiff operator holds one end of the purse seine while it circles the school','list','text','US-ONET-3031; US-AK-HARV')
r('uk-safe','United Kingdom, safety issues named by the investigators in reports on fishers lost overboard: no safe procedure for shooting the nets, a damaged personal flotation device, recovery of a person from the water','text','text','UK-MAIB-24')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
