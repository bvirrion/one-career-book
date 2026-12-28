import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book12b/scripts')
from mk import *
c=C('anthropologist','anthro','Anthropologist',28,'Shared pay rows: `study-sciences-pay.md` (scipay), `mathematician.md` (math, Book 7), `university-lecturer.md` (univlec, half A), `study-us-bls-9-14.md` (bls), `study-12b-schools.md` (humbsch), `social-researcher.md` (socires).')
c.src(('FR-CN38','Comité national de la recherche scientifique, rapport de conjoncture 2024, section 38, Anthropologie','https://rapports-du-comite-national.cnrs.fr/rapport_conjoncture_2024/section-38-anthropologie-et-etude-comparative-des-societes-contemporaines/'),
('UK-READ-ANT','University of Reading, Lecturer in Social Anthropology, 2026 (EASA)','https://easaonline.org/jobs-calls/lecturer-in-social-anthropology-university-of-reading/'),
('NL-UVA-ANT','University of Amsterdam, Assistant Professor in Visual and Medical Anthropology, 2026 (EASA)','https://easaonline.org/jobs-calls/assistant-professor-in-visual-and-medical-anthropology/'),
('US-GLBA','National Park Service, Cultural Resources Program Manager, Glacier Bay, December 2026','https://freehire.me/jobs/cultural-resources-program-manager-national-park-service-fwsrmnzi'),
('BR-INCRA25','Edital conjunto nº 1/2025, IBAMA/INCRA, 11 December 2025','https://dhg1h5j42swfq.cloudfront.net/2025/12/12064202/edital-conjunto-no-1_2025-ibama_incra-de-11-de-dezembro-de-2025-edital-conjunto-no-1_2025-ibama_incra-de-11-de-dezembro-de-2025-dou-imprensa-nacional.pdf'),
('IN-PIB-ANT','Press Information Bureau, Direct Recruitment to various posts, 30 March 2026','https://www.pib.gov.in/PressReleasePage.aspx?PRID=2246821&reg=3&lang=1'),
('IN-ANSI-FEL','Anthropological Survey of India, Fellowship','https://ansi.gov.in/fellowship?lang=en'),
('SA-RCU-ACH','Royal Commission for AlUla, Archaeology and Cultural Heritage Research','https://www.rcu.gov.sa/en/strategic-initiatives/acc/archaeology-cultural-heritage-research'),
('ES-UGR-ANT','BOE-A-2026-10484, university of Granada, posts of university teachers, 14 May 2026','https://www.boe.es/boe/dias/2026/05/14/pdfs/BOE-A-2026-10484.pdf'),
('US-ONET-ANT','O*NET OnLine, 19-3091.00 Anthropologists and Archeologists','https://www.onetonline.org/link/details/19-3091.00'))
r=c.row
r('us-tasks','United States, anthropologists: collect information by observation, interviews and documents; compare the economic, health, political, linguistic and religious institutions of cultural groups, communities and organisations; make records with photographs, film and sound; write and speak for specialists and for the public; teach; advise governments, firms and communities on the effects of plans; work with doctors and health officials on beliefs that affect health; settle conflicts over the use of land with traditional knowledge; organise exhibitions','list','text','US-ONET-ANT')
r('us-ctx','United States, anthropologists and archaeologists asked: over 40 hours a week 70 %; irregular schedules 50 %; strict deadlines once a week or more 50 %; a lot of freedom to decide 50 %, some 45 %; outdoors in all weather once a month or more 37 %','70; 50; 50; 50; 45; 37','%','US-ONET-ANT')
r('us-nps','United States, Glacier Bay national park in Alaska, December 2026: manager of cultural resources, open to historians, cultural anthropologists and archaeologists, federal grade GS-12; checks that plans of the park respect cultural sites, directs staff and contractors; 24 pay periods of work a year; uniform, driving licence','12; 24','grade; pay periods','US-GLBA')
r('fr-long','France, CNRS section for anthropology: about 170 researchers of the CNRS in anthropology, 100 of them at the school of advanced studies in social sciences (EHESS) in Paris; 36 research units, almost all with several disciplines','170; 100; 36','researchers; units','FR-CN38')
r('fr-conc','France, competition of the CNRS in anthropology: 117 candidates in 2023, 104 in 2024; average age at the competition about 41; doctorate at about 34 and 7.5 years after the master\'s; about 45 % of the candidates heard','117; 104; 41; 34; 7.5; 45','candidates; years; %','FR-CN38')
r('fr-mast','France, students enrolled in a master\'s in anthropology: 933 in 2020--2021, 779 in 2023--2024','933; 779','students','FR-CN38')
r('fr-area','France, anthropologists of the CNRS: work in Africa has fallen from 34.2 % to 22.8 % of the researchers between 2012 and 2024, work in France and Europe has grown','34.2; 22.8','%','FR-CN38')
r('fr-dir','France, CNRS, competition for research directors in anthropology 2024: 8 women and 12 men as candidates','8; 12','candidates','FR-CN38')
r('uk-read','United Kingdom, Reading, lecturer in social anthropology 2026, in the department of archaeology: collections and archives, museums, material culture; teaches, supervises, publishes, applies for grants; doctorate; probation with a mentor','list','text','UK-READ-ANT')
r('uk-readpay','Reading, the same: grade 7, 47,389 to 54,893 a year, full time','47389; 54893','GBP a year','UK-READ-ANT')
r('nl-uva','Netherlands, University of Amsterdam, assistant professor in visual and medical anthropology 2026: teaches theory and methods, film and sound as methods of ethnography, health, medicines, disability; research with outside funds; public work outside the university; doctorate; Dutch within two years; 38 hours, one year, then permanent; 4,728 to 6,433 a month','38; 1; 2; 4728; 6433','hours; years; EUR a month','NL-UVA-ANT')
r('br-incra','Brazil, land reform institute INCRA, competition of December 2025, analyst in anthropology: master\'s and doctorate in anthropology; checks studies on what roads, dams and other works do to quilombola communities, the descendants of escaped slaves; writes technical documents, takes part in hearings, consultations, public meetings and inspections in the communities; 40 hours; 9,861.23 a month; temporary contract; objective and written test','40; 9861.23','hours; BRL a month','BR-INCRA25')
r('in-upsc','India, March 2026: the national commission for public service advertised two posts of anthropologist at the Anthropological Survey of India, one for cultural, one for physical anthropology','2','posts','IN-PIB-ANT')
r('in-fel','India, Anthropological Survey, fellowship examination 2026: junior, senior and visiting fellows in physical, socio-cultural and linguistic anthropology; written examination, then interview; master\'s in anthropology or a related field','list','text','IN-ANSI-FEL')
r('sa-rcu','Saudi Arabia, Royal Commission for AlUla: a research team with doctorates and master\'s in archaeology, anthropology and related sciences develops and leads research projects and trains young Saudi colleagues; about 12 projects a year in the oases of AlUla, Khaybar and Tayma, over 200 archaeologists usually in the field in the autumn and winter-spring seasons, with offers for the local communities','12','projects','SA-RCU-ACH')
r('es-ugr','Spain, university of Granada, May 2026: one post of titular in social anthropology: theory and history of anthropology; research on migration and school','1','post','ES-UGR-ANT')
c.scale('fr',[2358.01,(2535.23,2781.37),2781.37,3189.96],'12','S','math:fr-crcn','Researchers of the CNRS, normal class, without premiums.')
c.scale('nl',[4925,5425,5760,6437],'12','S','math:nl-scales','Assistant professor, scale 11, a step a year.')
c.cell('es','0',31863.44,period='year',year=2025,kind='S',ids='math:es-contr',note='Assistant with a doctorate, permanent contract, then civil-service post, without personal supplements.')
c.cell('es','2-3',31863.44,period='year',year=2025,kind='S',ids='math:es-contr')
c.cell('es','5',35316,period='year',year=2025,kind='S',ids='math:es-contr')
c.cell('es','10',38735.36,period='year',year=2025,kind='S',ids='math:es-titular')
c.scale('pt',[1499.15,1499.15,1762.31,1762.31],'14','E','scipay:pt-ts','Degree career of the public service.','first and second positions of the degree career assumed',src='DGAEP-SRAP')
for p in ('0','2-3'): c.cell('br',p,5255.40,period='month',per=13,kind='S',ids='socires:br-ibgepay',note='Analyst in social sciences at the statistics office with a first degree; from five years on, analyst at the land reform institute with a doctorate.' if p=='0' else '')
for p in ('5','10'): c.cell('br',p,9861.23,period='month',per=13,kind='S',ids='anthro:br-incra')
c.scale('in',[56100,(59500,61300),65000,75400],'12','E','scipay:in-l10','Level 10 of the central pay matrix, one step a year, without allowances.','level 10 of the central matrix, the entry grade of senior posts of the state, assumed',src='IN-7CPC-RULES')
c.scale('id',[2785700,(2873500,2964000),3089300,3390500],'12','S','scipay:id-pns3','Basic pay of a degree holder in the civil service, without allowances.')
c.scale('sa',[7620,(8500,8940),11100,13575],'12','E','scipay:sa-lect math:sa-fac','University scale, lecturer, then assistant professor.','university scale assumed for a research team of the state',src='KSU-FAC')
c.cell('us','0',61722,period='year',kind='S',ids='scipay:us-gs',note='Federal scale without local supplement: grade GS-9, then GS-11 and GS-12.')
c.cell('us','2-3',74678,77168,period='year',kind='S',ids='scipay:us-gs')
c.cell('us','5',89508,period='year',kind='S',ids='scipay:us-gs anthro:us-nps')
c.cell('us','10',98459,101443,period='year',kind='S',ids='scipay:us-gs anthro:us-nps')
c.cell('uk','0',47389,period='year',kind='S',ids='anthro:uk-readpay',note='Lecturer at Reading, grade 7, without promotion.')
c.cell('uk','2-3',47389,54893,period='year',kind='S',ids='anthro:uk-readpay')
c.cell('uk','5',47389,54893,period='year',kind='S',ids='anthro:uk-readpay')
c.cell('uk','10',54893,period='year',kind='S',ids='anthro:uk-readpay')
c.write()
