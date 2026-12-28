import sys; sys.path.insert(0,'../scripts'); from mk import *
from pay13 import *
S={
'FR-CIDJ-TAT':('CIDJ (France), job sheet, tatoueur','https://www.cidj.com/s-orienter/metiers/tatoueur-tatoueuse'),
'FR-ARS-IDF':('Agence régionale de santé Ile-de-France, tattooing, piercing and permanent make-up, information for professionals','https://www.iledefrance.ars.sante.fr/tatouage-piercing-et-maquillage-permanent'),
'FR-ARS-PACA':('Agence régionale de santé Provence-Alpes-Côte d\'Azur, tattooing, body piercing and permanent make-up','https://www.paca.ars.sante.fr/activite-de-tatouage-percage-corporel-et-maquillage-permanent-0?parent=6995'),
'FR-INPI-TAT':('INPI (France), directory of activities, tattooing and piercing','https://www.inpi.fr/annuaire-activites-et-professions/tatouage-percage'),
'UK-NCS-TAT':('National Careers Service (England), tattooist and body piercer','https://nationalcareers.service.gov.uk/job-profiles/tattooist-and-body-piercer'),
'UK-GOV-TAT':('GOV.UK, tattoo, piercing and electrolysis licence (England and Wales)','https://www.gov.uk/skin-piercing-and-tattooing'),
'NL-KVK-TAT':('Kamer van Koophandel (Netherlands), starting as a self-employed tattoo artist','https://www.kvk.nl/starten/zelfstandig-tattoo-artist-worden-zo-pak-je-het-aan/'),
'NL-RIJK-TAT':('Rijksoverheid (Netherlands), rules for tattoos and piercings','https://www.rijksoverheid.nl/onderwerpen/bescherming-van-consumenten/vraag-en-antwoord/welke-regels-gelden-er-bij-het-laten-zetten-van-een-piercing-of-tatoeage'),
'ES-CAT-TMP':('Generalitat de Catalunya, health and hygiene training and register for tattoos, micropigmentation and piercings','https://salutweb.gencat.cat/ca/ambits-actuacio/perfils/empreses-establiments/tatuatges-micropigmentacio-pircings/formacio-higienicosanitaria-registre'),
'ES-CLM-TMP':('Castilla-La Mancha, note on tattooing, micropigmentation and piercing (PDF)','https://empleoyformacion.castillalamancha.es/sites/default/files/2021-07/TATUAJE%2C%20MICROPIGMENTACI%C3%93N%20Y%20PEARCING.pdf'),
'PT-DGE-TAT':('Direção-Geral da Educação (Portugal), leaflet on tattoos (PDF)','https://www.dge.mec.pt/sites/default/files/ficheiros/tatuagens_final.pdf'),
'BR-MEI-T':('Brazil, federal government, activities open to the individual micro-entrepreneur, letter T','https://www.gov.br/empresas-e-negocios/pt-br/empreendedor/quero-ser-mei/atividades-permitidas/t'),
'BR-CBO-TAT':('Numerando, official Brazilian classification of occupations, 5169-05 tattoo artist','https://numerando.com.br/profissoes/tatuador'),
'SA-MOMAH-BEA':('Ministry of Municipalities and Housing (Saudi Arabia), executive rules for women\'s beauty salons, December 2024 (PDF)','https://momah.gov.sa/sites/default/files/2024-12/alqwa%60d%20altnfy.pdf'),
'US-OR-TAT':('Oregon Health Authority, tattoo artists, license information','https://www.oregon.gov/OHA/PH/HLO/Pages/Board-Body-Art-Practitioners-Tattoo-Artists-License.aspx'),
'US-CT-TAT':('Connecticut Department of Public Health, tattoo training permits','https://portal.ct.gov/DPH/Practitioner-Licensing--Investigations/Tattoo/Training-Permits'),
'US-NYC-TAT':('New York City Department of Health, infection prevention and control practices for tattoo artists (PDF)','https://www.nyc.gov/assets/doh/downloads/pdf/hany/tattoo-manual.pdf'),
'US-LW-1019':('O*NET OnLine, national wages 27-1019.00, Artists and Related Workers, All Other (BLS, 2025)','https://www.onetonline.org/link/localwages/27-1019.00'),
}
R_=[
('fr-work','France: listens to the client, says what is possible, warns of pain, infection and healing time; takes account of the part of the body, its shape and the colour of the skin; usually transfers the drawing to the skin with a stencil, then an electric machine sets the colour under the surface; may advise against a tattoo; known artists create their own designs','text','text','FR-CIDJ-TAT'),
('fr-rules','France: single-use needles and inks, gloves, glasses, sometimes a mask; checks the identity papers; parents\' consent for minors; separate room for tattooing; pregnant women are not tattooed','text','text','FR-CIDJ-TAT'),
('fr-learn','France: no state diploma named; learning alone, with an experienced tattoo artist, in a stage of about six months or as an employed beginner; later own studio; income of the self-employed varies with the number of clients','6','months','FR-CIDJ-TAT'),
('fr-hyg','France: compulsory training in hygiene, at least 21 hours on 3 days in a row, 14 of theory and 7 of practice, with a test; certificate of the regional health agency valid 5 years; refresher of 7 hours','21; 3; 14; 7; 5; 7','hours; days; hours; hours; years; hours','FR-ARS-PACA'),
('fr-decl','France: each tattoo artist declares the start, move and end of the activity to the regional health agency; informs clients aloud, by poster and in writing; written consent of a parent for minors','text','text','FR-ARS-IDF'),
('fr-risk','France: risk of splashes of blood for the artist; hepatitis B and C, HIV; contract for the disposal of medical waste','text','text','FR-ARS-PACA'),
('fr-pmu','France, permanent make-up: a diploma in beauty care (CAP, BEP or higher), three years of practice, or work under a qualified person','3','years','FR-INPI-TAT'),
('uk-work','United Kingdom, tasks: discusses the design; checks that the client knows it is permanent; copies the design freehand or by transfer; follows the outline with the needle; sterilises; explains how to care for the tattoo','text','text','UK-NCS-TAT'),
('uk-route','United Kingdom: good with the hands, attention to detail, accepts criticism; styles and history of tattooing in different cultures are useful; may begin as customer service assistant; starts as assistant in a studio with a registered tattooist; portfolio of own art; short courses do not make a qualified tattooist; many have studied art and design; hepatitis B vaccination needed','text','text','UK-NCS-TAT'),
('uk-hours','United Kingdom, tattooist and body piercer: hours a week, variable, evenings, as customers demand; the service gives no salary','30--40','hours a week','UK-NCS-TAT'),
('uk-later','United Kingdom: with experience self-employed, renting a chair in a studio, or own studio that employs others or rents out space','text','text','UK-NCS-TAT'),
('uk-lic','England and Wales: the artist and the premises register with the local council, usually after an inspection; one-off fee; in Greater London a special treatments licence that is renewed','text','text','UK-GOV-TAT'),
('nl-shops','Netherlands, tattoo shops in the trade register on 1 January 2026','3363','shops','NL-KVK-TAT'),
('nl-lic','Netherlands: permit of the municipal health service after an inspection, about 250 to 400 euros, valid three years; no official training and no diploma required','250--400; 3','EUR; years','NL-KVK-TAT'),
('nl-age','Netherlands: no tattoo under 12; from 12 to 16 only with a parent present and not on head, neck, wrists or hands; from 16 the person decides','12; 16','years of age','NL-RIJK-TAT'),
('es-cat','Spain, Catalonia: approved course in health and hygiene; first course; renewal','35; 10','hours','ES-CAT-TMP'),
('es-clm','Spain, Castilla-La Mancha: approved course, at least; holders of the higher diploma in beauty are exempt','25','hours','ES-CLM-TMP'),
('pt-law','Portugal, education ministry: the activity and the products have no specific rules, but good practice exists; every studio must keep a complaints book; badly cleaned tools are a grave risk; removal leaves marks','text','text','PT-DGE-TAT'),
('br-mei','Brazil: the independent tattoo artist is on the list of activities of the individual micro-entrepreneur','text','text','BR-MEI-T'),
('br-cbo','Brazil, official classification 5169-05: designs for the shape of the body, regulates force and speed of the machine, corrects scars and other flaws, gets the client\'s written consent, obtains the licences, has needles and infected waste collected','text','text','BR-CBO-TAT'),
('sa-ban','Saudi Arabia, executive rules for women\'s beauty salons, December 2024, article on forbidden practices: devices for tattooing (tattoo, microblading) are forbidden; the rules cover these salons only, and no rule for other places was found','text','text','SA-MOMAH-BEA'),
('us-or','United States, Oregon, licence: 360 hours of approved training, 210 of theory and 150 of practice; at least 50 finished tattoos; one teacher to one student; age 18; high-school diploma; first aid; written exam of 100 questions, pass at 75 per cent','360; 210; 150; 50; 18; 100; 75','hours; hours; hours; tattoos; years of age; questions; %','US-OR-TAT'),
('us-ct','United States, Connecticut: student tattoo technicians register with the state and work under personal supervision for at most two years','2','years','US-CT-TAT'),
('us-nyc','United States, New York City: licence after an exam on health, age 18 or older, valid two years; no tattoo under 18, proof of age is checked','18; 2; 18','years of age; years; years of age','US-NYC-TAT'),
('us-nychyg','United States, New York City manual: new or sterile needles; separate zones for tattooing and cleaning; machines worked by foot; steam steriliser for reusable tools;  cover on hand pieces and lamps; stencil used once; record with name and age of each client and date of the tattoo, kept by law; sterile dressing for three to five hours; written care instructions','3--5','hours','US-NYC-TAT'),
('us-nycrisk','United States, the same manual: risk of needle injuries for the artist; vaccination against hepatitis B, none against hepatitis C and HIV; allergic reactions, above all to red ink; scars','text','text','US-NYC-TAT'),
('us-1019','United States 2025, artists and related workers not listed elsewhere, a year: 10th percentile; 25th; median; 75th; 90th','36580; 42010; 71240; 115150; 136660','USD a year','US-LW-1019'),
]
CR='Agreement of beauty institutes, December 2026, which covers permanent make-up; tattoo artists are not named, and the level is assumed.'
def m4(xs,t): return [t%x for x in xs]
UQ=['legal minimum for a full week','median of beauticians','60th percentile of beauticians','70th percentile of beauticians']
UM=['lowest tenth of the group','lowest quarter of the group','from the lowest quarter to the median of the group','median of the group']
FN=['coefficient 160','coefficient 180','coefficient 200','coefficient 230']
NN=['first step of the hairstylist','fourth step of the hairstylist','third step of the allround hairdresser','top step of the topstylist']
PN=['third class','second class','first class','first class']
BN=['lowest tenth at hiring','lowest quarter at hiring','median at hiring','from the median to the highest quarter at hiring']
EN=['group III','group IV','group IV','group IV']
IN_=['class of skilled work','class of skilled work','class of highly skilled work','class of highly skilled work']
pay=[
 P('fr','E',[1915,1955,2035,2113],'leis:fr-scale leis:fr-class',period='month',per=12,year=2026,src='FR-3032-SAL',note='Agreement of beauty institutes, December 2026; tattoo artists are not named, and the level is assumed.',method=m4(FN,'%s, assumed'),q=m4(FN,'%s of the agreement of beauty institutes (leis:fr-scale), assumed for a tattoo artist')),
 P('nl','E',[2552.78,2636.51,2701.93,3017.51],'hairb:nl-scale',period='month',per=12,year=2026,src='NL-STCRT-KAP',note='No agreement covers tattoo shops; steps of the hair salons are used instead.',method=NN,q=m4(NN,'%s (hairb:nl-scale), assumed for a tattoo artist')),
 P('es','E',[1350,1375,1375,1375],'hairb:es-scale hairb:es-groups',period='month',per=14,year=2026,src='ES-BOE-IMAGEN',note='Agreement of hair and beauty salons, which names micropigmentation in group IV but not tattooing.',method=m4(EN,'%s, assumed'),q=m4(EN,'%s of the agreement (hairb:es-scale), assumed because micropigmentation stands in group IV (hairb:es-groups)')),
 P('pt','E',[952,978,1010,1010],'hairb:pt-scale',period='month',per=14,year=2026,src='PT-BTE31-ALG',note='Agreement of commerce and services of the Algarve, classes of hairdressers and beauty workers; tattooing is not named.',method=m4(PN,'%s, assumed'),q=m4(PN,'%s of hairdressers and beauty workers (hairb:pt-scale), assumed for a tattoo artist')),
 P('br','E',[1621,2000,2361,(2361,5750)],'artapay:br-cg-art',period='month',per=13,year=2026,src='BR-CAGED',note='Wages at hiring in the official job register, visual artists; most tattoo artists are self-employed.',method=BN,q=m4(BN,'%s of visual artists (artapay:br-cg-art), placed on the years by this book')),
 P('in','E',[28285.47,28285.47,31114.02,31114.02],'leis:in-kar leis:in-kar-rule',period='month',per=12,year=2026,src='IN-KAR-MAY26',note='Legal minimum of Karnataka, Bengaluru zone, May 2026; tattooing is not named, and the class is assumed.',method=m4(IN_,'%s, assumed'),q=m4(IN_,'%s (leis:in-kar), assumed for a tattoo artist')),
 idr('craft','a tattoo artist'),
 sar('craft','a tattoo artist'),
 P('us','E',[36580,42010,(42010,71240),71240],'tattart:us-1019',year=2025,src='US-LW-1019',note='Official group of artists not listed elsewhere, all ages; no separate figure exists for tattoo artists.',method=UM,q=m4(UM,'%s (tattart:us-1019), placed on the years by this book')),
 P('uk','E',[FL,24881,26232,27252],['indpay:uk-floor beaut:uk-ashe','beaut:uk-ashe','beaut:uk-ashe','beaut:uk-ashe'],year=2025,src='ONS-ASHE-T14',note='Official survey of beauticians and related workers, full time, all ages; the careers service gives no salary for tattooists.',method=UQ,q=m4(UQ,'%s (indpay:uk-floor, beaut:uk-ashe), placed on the years by this book')),
]
career('tattoo-artist','tattart','tattoo artist (prefix `tattart`), Book 13 no. 33, written 2026-12-23',S,R_,pay)
