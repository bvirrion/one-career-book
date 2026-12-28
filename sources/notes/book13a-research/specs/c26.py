import sys; sys.path.insert(0,'../scripts'); from mk import *
from pay12 import *
U='https://nationalcareers.service.gov.uk/job-profiles/'
S={
'UK-PROSP':('Prospects (Jisc), job profile, Furniture designer','https://www.prospects.ac.uk/job-profiles/furniture-designer'),
'UK-NCS':('National Careers Service (England), job profile, Furniture designer',U+'furniture-designer'),
'UK-NCS-M':('National Careers Service (England), job profile, Furniture maker',U+'furniture-maker'),
'US-RISD':('Rhode Island School of Design, Furniture Design, bachelor of fine arts','https://www.risd.edu/academics/furniture-design/bachelors-program'),
'US-RISD-A':('Rhode Island School of Design, first-year application requirements','https://www.risd.edu/admissions/first-year/apply'),
'ES-TODOFP':('Todo FP (Spanish ministry of education), Técnico Superior en Diseño y Amueblamiento','https://www.todofp.es/que-estudiar/familias-profesionales/madera-mueble-corcho/diseno-amueblamiento.html'),
'ID-POLI':('Politeknik Industri Furnitur dan Pengolahan Kayu, Kendal (ministry of industry)','https://poltek-furnitur.ac.id/'),
'IN-NID-MD':('National Institute of Design, India, Master of Design','https://www.nid.edu/academics/programmes/master-of-design-mdes'),
'IN-NIDH':('National Institute of Design Haryana, notice of teaching and other posts (PDF)','https://www.nidh.ac.in/_files/ugd/f0c2c3_391e6a87be464e5badb210671ca20a99.pdf'),
'US-ONET-CID':('O*NET OnLine, summary report 27-1021.00, Commercial and Industrial Designers','https://www.onetonline.org/link/summary/27-1021.00'),
'NL-IBM-26':('FNV, cao Interieurbouw en Meubelindustrie, 1 July 2026 to 31 January 2028 (PDF)','https://www.fnv.nl/getmedia/8220f3ad-39c9-4f0f-8106-8ad9961743ef/1077-interieurbouw-en-meubelindustrie-cao-01-07-2026-tm-31-01-2028-v07092026.pdf?ext=.pdf'),
'ES-MMA':('Boletín Oficial de la Comunidad de Madrid 182 (1 August 2026), agreement of the wood industry, pay table 2026 (PDF)','https://bocm.es/boletin/CM_Orden_BOCM/2026/08/01/BOCM-20260801-3.PDF'),
'BR-NUM-PM':('Numerando, wages at hiring from the official job register, projetista de móveis (CBO 318805), October 2026','https://numerando.com.br/salarios/projetista-de-moveis'),
}
R_=[
('uk-fields', "United Kingdom, fields of furniture design: pieces to a client's brief; furniture for workplaces, hotels and other businesses; fitted furniture for kitchens and bedrooms; ranges made in larger quantities; schedules around deadlines and available resources", 'text', 'text', 'UK-PROSP'),
('us-risd3', 'United States, Rhode Island School of Design, the same degree: technique and models in the second year, new materials in the third, professional practice and a final body of work in the last; about a dozen graduate students beside the 75; teachers are practising designers', '75; 12', 'students', 'US-RISD'),
('uk-tasks','United Kingdom, tasks: work with craftspeople, engineers and production staff; sketches, computer models and prototypes; brief, budget and requirements with clients or manufacturers; costs, safety, comfort and methods of manufacture weighed; existing products improved; schedules around deadlines; drawings and specifications for manufacture; styles, trends and products of competitors studied; materials and fittings chosen for life, environment and use; workshop tools for making and testing if the post includes making','10','tasks','UK-PROSP'),
('uk-size','United Kingdom: in a larger company work beside designers, engineers and production staff; in a small workshop a project may be taken from the first idea on; duties differ between manufacturer, studio and self-employment','text','text','UK-PROSP'),
('uk-self','United Kingdom, self-employed: finding clients, pricing commissions, marketing and running the firm; exhibitions and trade fairs help to meet buyers; income depends on commissions and on the costs of materials and workshop, and may be unpredictable at first','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities, average pay in the technical posts of the field: junior joinery CAD technician; intermediate joinery CAD designer; senior','29400; 36800; 45900','GBP a year','UK-PROSP'),
('uk-ncs','United Kingdom, furniture designer: beginner; experienced; hours a week','25000; 40000; 37--42','GBP a year; hours','UK-NCS'),
('uk-maker','United Kingdom, furniture maker: beginner; experienced','23000; 32000','GBP a year','UK-NCS-M'),
('uk-hours','United Kingdom: 37 to 42 hours a week in a studio, an office or a workshop, with travel to clients, suppliers or trade shows; some flexible hours; hybrid work less common in posts led by the workshop; self-employed people may work evenings or weekends before deadlines','37--42','hours a week','UK-PROSP'),
('uk-route','United Kingdom: higher education, college course or apprenticeship; a degree is one way and not required for every post; entry is competitive; portfolio with sketches, CAD work, models and pictures of finished pieces, with the brief and the decisions explained','text','text','UK-PROSP'),
('uk-in','United Kingdom: one or two A levels for a foundation degree or higher national diploma, two or three for a degree; four or five GCSEs at grade 4 or above for a T level','2--3','A levels','UK-NCS'),
('uk-app','United Kingdom, apprenticeships at level 3, about two years: fitted furniture design technician; bespoke furniture maker','2','years','UK-NCS'),
('uk-emp','United Kingdom, employers: large manufacturers, small furniture firms, interior and multidisciplinary studios, exhibition and display companies, public bodies that order furniture','text','text','UK-PROSP'),
('uk-next','United Kingdom: senior designer, project lead, design management; own consultancy or small practice; related: furniture buying, teaching, curating, design journalism','text','text','UK-PROSP'),
('uk-train','United Kingdom: after entry the CAD system, the drawing standards, the products and the production of the firm are learnt; short courses in upholstery, carpentry or restoration; technical posts value knowledge of computer-controlled manufacture','text','text','UK-PROSP'),
('us-risd','United States, Rhode Island School of Design, four-year bachelor in furniture design: second year technical skill with several materials, models and built pieces; third year new materials and human factors; last year professional practice and a final body of work','4','years','US-RISD'),
('us-risdn','United States, the same school: undergraduates in furniture design, about; graduate students a dozen or more; work shown at the fairs of New York and Milan','75; 12','students','US-RISD'),
('us-risda','United States, the same school: portfolio of recent work; application fee and portfolio fee','12--20; 60; 10','examples; USD','US-RISD-A'),
('us-risdai','United States, the same school: work made with artificial intelligence in the portfolio must be described as such','1','rule','US-RISD-A'),
('us-task','United States, industrial designers: weigh looks, safety, function, ease of repair, budget and cost of production; make or direct models in wood, fabric, plastic, metal or glass; visit shows and study the products of competitors','text','text','US-ONET-CID'),
('us-cont','United States, industrial designers asked about their work: exactness extremely important 58; sit almost all the time 50; indoors every day 94','58; 50; 94','%','US-ONET-CID'),
('es-fp','Spain, state higher diploma in design and furnishing: 2,000 hours; proposals for furniture and joinery after the trends of the market, technical design with a check that it can be made at the price, improvement after prototypes and tests, fitting-out projects, supply of materials','2000','hours','ES-TODOFP'),
('es-fpjob','Spain, the same diploma, jobs: technician for the development of joinery and furniture, manager of a wood and furniture firm, head of production, quality technician; employed or self-employed; subjects: production processes, manufacture, drawing, prototypes, design of joinery and furniture','text','text','ES-TODOFP'),
('id-poli','Indonesia, state polytechnic of the furniture industry, Kendal, course in furniture design: drawing and form, construction, ergonomics and measures of the body, furniture with several uses, models','text','text','ID-POLI'),
('id-polin','Indonesia, the same polytechnic, three courses in all: graduates of 2026; share in work, in an own firm or in further study','119; 90.76','persons; %','ID-POLI'),
('in-nid','India, National Institute of Design: master of design of two and a half years in 19 fields, among them furniture and interior design','2.5; 19','years; fields','IN-NID-MD'),
('in-nidh','India, National Institute of Design Haryana, posts for designers who also teach: designer, pay level 10 from 56,100, five years of experience; associate senior designer, level 11 from 67,700, seven years with a master','56100; 67700','INR a month','IN-NIDH'),
('nl-ibm','Netherlands, interior fitting and furniture industry, monthly pay from 1 July 2026, group G (draughtsperson, work planner, cost estimator), steps 0; 1; 2; 3; 4; 5; 6; 7','3151; 3257; 3362; 3468; 3573; 3679; 3785; 3890','EUR a month','NL-IBM-26'),
('nl-hol','Netherlands, the same agreement: holiday pay; working week','8; 37.5','%; hours','NL-IBM-26'),
('es-mma','Spain, wood industry of Madrid, minimum a year in 2026: group 4 (technical draughtsperson); group 3 (project designer, head of projects)','23120.56; 27495.27','EUR a year','ES-MMA'),
('pt-porto-y','Portugal, calculation: level II of the agreement of the shops of Porto (artapay:pt-porto, 1110 a month) times 14','15540','EUR a year','PT-BTE24'),
('pt-def','Portugal, the same agreement: a designer for fashion, furniture, graphics or industry prepares design projects and develops products and services for the shops','text','text','PT-BTE24'),
('br-num','Brazil, October 2026, monthly wage at hiring, formal contracts, furniture project designers (CBO 318805), 340 contracts: lowest tenth; lowest quarter; median; highest quarter; highest tenth','1773; 2058; 2255; 2867; 3500','BRL a month','BR-NUM-PM'),
]
S['PT-BTE24']=('Portugal, Boletim do Trabalho e Emprego 24/2026 (PDF)','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte24_2026.pdf')
N=['group G, %s, assumed'%x for x in ('step 0','steps 2 to 3','step 5','step 7 (last)')]
E4=['group 4 of the wood agreement assumed']*2+['group 3 of the wood agreement assumed']*2
BL=['lowest quarter','median','highest quarter','highest tenth']
pay=[
 fr465('the designer of furniture','O'),
 P('nl','E',[3151,(3362,3468),3679,3890],'furndes:nl-ibm',period='month',per=12,year=2026,src='NL-IBM-26',note='Agreement of the interior fitting and furniture industry, group of the draughtsperson; the designer is placed there by this book; holiday pay of 8~\\% left out.',method=N,q=['pay of the furniture industry (furndes:nl-ibm), %s for a furniture designer'%x for x in N]),
 P('es','E',[23120.56,23120.56,27495.27,27495.27],'furndes:es-mma',year=2026,src='ES-MMA',note='Agreement of the wood industry of Madrid, minimum a year; the groups are placed on the years by this book.',method=E4,q=['minimum of the wood industry of Madrid (furndes:es-mma), %s for a furniture designer'%x for x in E4]),
 P('pt','A',[1110]*4,'artapay:pt-porto',period='month',per=14,year=2026,src='PT-BTE24',note='Agreement of the shops of Porto, which names the furniture designer: one level, whatever the experience.'),
 P('br','E',[2058,2255,2867,3500],'furndes:br-num',period='month',per=13,src='BR-NUM-PM',note='Wages at hiring in the official job register, furniture project designers of all ages.',method=['%s at hiring'%l for l in BL],q=['wages at hiring of furniture project designers (furndes:br-num), %s'%l for l in BL]),
 inn('',[46990,53340,56100,67700],['E']*4,[A+'in-iith-calc',A+'in-iith-calc','furndes:in-nidh','furndes:in-nidh'],'Public posts: product designer with a master at an institute of technology, then designers with five and with seven years of experience at a national design institute.',['post of a product designer assumed','post of a product designer in the third year assumed','designer with five years of experience at a design institute assumed','associate senior designer at a design institute assumed'],['product designer with a master at an institute of technology, first two years (artapay:in-iith-calc), assumed for a furniture designer','the same post in the third year (artapay:in-iith-calc)','designer post with five years of experience, pay level 10 (furndes:in-nidh, 56100), assumed for a furniture designer','associate senior designer with seven years of experience, pay level 11 (furndes:in-nidh, 67700), assumed for a furniture designer']),
 idr('prod','a furniture designer'), sar('prod','a furniture designer'), usr('prod','commercial and industrial designers'),
 P('uk','G',[25000,29400,36800,45900],['furndes:uk-ncs','furndes:uk-pay','furndes:uk-pay','furndes:uk-pay'],year=2026,src='UK-PROSP',note='Starting pay from the state careers service; then junior, intermediate and senior from the guide of the careers service of the universities, which takes its figures from the technical posts of the field.'),
]
career('furniture-designer','furndes','furniture-designer (prefix `furndes`), Book 13 no. 26, written 2026-12-23',S,R_,pay)
