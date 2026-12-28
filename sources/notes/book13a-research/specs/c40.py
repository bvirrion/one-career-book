import sys; sys.path.insert(0,'../scripts'); from mk import *
from pay13 import *
S={
'US-NORC25':('NORC, National Survey of Artists, findings report, October 2025 (PDF)','https://www.norc.org/content/dam/norc-org/pdf2025/National%20Survey%20of%20Artists%20-%20Findings%20Report.pdf'),
'US-STUDIO':('Studio Museum in Harlem, artist-in-residence programme, application','https://www.studiomuseum.org/artist-in-residence/application'),
'US-WA-PAINT':('Washington State Department of Health, painting and pastels','https://doh.wa.gov/node/17085'),
'US-KENT':('Kent State University, art safety: painting and drawing','https://www.kent.edu/facilitiesplanning/art-safety-painting-and-drawing'),
'UK-RP':('Royal Society of Portrait Painters, commissioning a portrait','https://therp.co.uk/commission-portrait-step-step-guide/'),
'UK-ARTQ':('Artquest (London), gallery commission','https://artquest.org.uk/how-to-articles/gallery-commission/'),
'UK-NG':('The National Gallery (London), glossary: ground','https://www.nationalgallery.org.uk/paintings/glossary/ground'),
'UK-RAS':('On the Move, call for the Royal Academy Schools postgraduate programme 2027','https://on-the-move.org/news/royal-academy-schools-postgraduate-programme-2027-2029-uk'),
'NL-MF-ST':('Mondriaan Fund, Artist Start grant','https://www.mondriaanfonds.nl/en/application/artist-start'),
'NL-MF-AB':('Mondriaan Fund, Artist Basic grant','https://www.mondriaanfonds.nl/en/application/artist-basic'),
'IN-POST-ART':('Department of Posts (India), recruitment rules for the post of artist, 2024 (PDF)','https://utilities.cept.gov.in/dop/pdfbind.ashx?id=11010'),
'IN-LKA':('Lalit Kala Akademi (India), scholarships','https://lalitkala.gov.in/scholarship'),
'ES-ROMA26':('Official gazette (Spain), grants for the Academy of Spain in Rome 2026--2027 (PDF)','https://boe.es/boe/dias/2026/05/20/pdfs/BOE-B-2026-16319.pdf'),
'PT-EN-PIN':('Exames Nacionais (Portugal), degree in painting, Lisbon','https://www.examesnacionais.com.pt/cursos-superiores/pintura-universidade_de_lisboa_-_faculdade_de_belas-artes/'),
}
R_=[
('us-norc','United States, national survey of artists 2025: 54 per cent earned money from the sale of their work in the past year; 53 per cent were paid by an employer, 48 per cent were self-employed; 20 per cent had a grant or award; 21 per cent teach art for income; median pay of the main job 15,000','54; 53; 48; 20; 21; 15000','%; USD a year','US-NORC25'),
('us-studio','United States, Studio Museum in Harlem: residency of eleven months for three emerging artists; 50,000 dollars, paid every two weeks; at least twenty hours a week in the studio; five to ten pictures of works in the application','11; 3; 50000; 20; 5--10','months; artists; USD; hours a week; pictures','US-STUDIO'),
('us-safe','United States, health department: turpentine and thinners give off harmful vapours; pigment powders may hold cadmium, lead or nickel; water-based paints, exhaust fan, closed containers, gloves, mask for sanding','text','text','US-WA-PAINT'),
('us-safe2','United States, Kent State University: the main danger in usual painting is to swallow pigment by eating or smoking at work or pointing the brush with the lips; most paints for students hold no metal pigments','text','text','US-KENT'),
('uk-rp','United Kingdom, Royal Society of Portrait Painters: six to ten sittings of an hour and a half to two hours from life, one or two when photographs are used; three to six months; a deposit first and the rest on completion; meeting, brief, quote, letter of agreement','6--10; 1.5--2; 3--6','sittings; hours; months','UK-RP'),
('uk-rp2','United Kingdom, the same: a drawing of head and shoulders by a member from 1,500; a family group by a renowned artist about 100,000; frame and travel extra','1500; 100000','GBP','UK-RP'),
('uk-comm','United Kingdom, Artquest: no standard commission; galleries often add between 33 and 100 per cent to the price of the artist; the same price inside and outside the gallery; commission agreed in writing','33--100','%','UK-ARTQ'),
('uk-ground','The ground prepares the support for painting: gesso on a panel, layers of paint on canvas; its colour changes the effect of the layers above; some painters like red-brown grounds, others white','text','text','UK-NG'),
('uk-ras','United Kingdom, Royal Academy Schools, London: three-year postgraduate programme in contemporary fine art, no fees; own studio space, workshops, group criticism, tutorials','3','years','UK-RAS'),
('nl-start','Netherlands, Mondriaan Fund, Artist Start: 24,900 euros for twelve months, once, for visual artists with one to four years of practice and an income of at most 55,000; a committee judges the works and the plan and ranks the applications','24900; 12; 1--4; 55000','EUR; months; years; EUR a year','NL-MF-ST'),
('nl-basic','Netherlands, Mondriaan Fund, Artist Basic: 50,000 euros paid over two to four years to artists with at least four years of practice','50000; 2--4; 4','EUR; years; years','NL-MF-AB'),
('nl-basic-y','Netherlands, calculation: the grant of 50,000 (painart:nl-basic) divided by four and by two years','12500--25000','EUR a year','NL-MF-AB'),
('in-post','India, Department of Posts, rules of 2024 for the post of artist, two posts in the division that prepares stamps: level 6 of the federal pay table; age 18 to 30; twelve school years and a diploma, or a degree, in commercial, fine or applied art; two years on trial','2; 6; 18--30; 2','posts; level; years of age; years','IN-POST-ART'),
('in-lka','India, national academy of art: at most 75 scholarships a year for artists of 21 to 35; 20,000 a month for twelve months; work in the studios of the academy; photographs of at least two works a month','75; 21--35; 20000; 12; 2','scholarships; years of age; INR a month; months; works','IN-LKA'),
('es-roma','Spain, Academy of Spain in Rome 2026/27: 1,400 a month and up to 5,000 and 15,000 for making the works','1400; 5000; 15000','EUR a month; EUR','ES-ROMA26'),
('pt-pin','Portugal, Universidade de Lisboa, degree in painting: 50 places for 2026/27; mark of the last person admitted 165.8 out of 200','50; 165.8','places; marks out of 200','PT-EN-PIN'),
]
PM=['decorator of artistic pottery, starting class, assumed','thrower, first class, assumed','thrower, first class, assumed','modeller, first class, assumed']
L=['level 6, first cell','level 6, third and fourth cells','level 6, sixth cell','level 6, eleventh cell']
pay=[
 P('fr','E',[(40000,49999)]*4,'artapay:fr-354A',year=2023,src='INSEE-BTS2023',note='Private employees among visual artists, a small group in which INSEE counts the painter; all ages together.',method='pay band of all ages',q='pay band of visual artists on a payroll, all ages (artapay:fr-354A), the only band published for the group with the painter'),
 P('nl','S',[24900,24900,(12500,25000),(12500,25000)],['painart:nl-start','painart:nl-start','painart:nl-basic painart:nl-basic-y','painart:nl-basic painart:nl-basic-y'],year=2026,src='NL-MF-ST',note='Grants of the Mondriaan Fund for visual artists: a year for beginners, then 50,000 euros spread over two to four years; other income is allowed.'),
 P('es','A',[18904.20]*4,'artapay:es-cer artapay:es-cer-alf',year=2026,src='ES-VID-26',note='National agreement of glass and ceramics, minimum of group 4, which names the painter of artistic ceramics; one amount for all years.'),
 P('pt','E',[975,995,995,1065],'artapay:pt-pot',period='month',per=14,year=2026,src='PT-BTE31',note='Agreement of artistic pottery, assumed for a painter employed in a workshop.',method=PM,q=['agreement of artistic pottery (artapay:pt-pot), %s for a painter'%x for x in PM]),
 brc('art','visual artists, whose official title includes the painter',vs='artapay:br-cbo-web'),
 P('in','S',[35400,(37600,38700),41100,47600],'scipay:in-l6 painart:in-post',period='month',per=12,year=2024,src='IN-POST-ART',note='Post of artist in the Department of Posts, level 6 of the federal pay table; allowances left out.'),
 idr('fine','a painter'), sar('fine','a painter'),
 P('us',['S','S','E','E'],[50000,50000,55490,83200],['painart:us-studio','painart:us-studio','artapay:us-lw-fine','artapay:us-lw-fine'],year=2026,src='US-STUDIO',note='Residency for emerging artists at a museum in New York; then the median and the highest quarter of employed fine artists.',method=['','','median, assumed','highest quarter, assumed'],q=['','','the median of employed fine artists (artapay:us-lw-fine), assumed for a painter after five years','the upper figure of employed fine artists (artapay:us-lw-fine), assumed for a painter after ten years']),
 ukr('uk-2142',[26216.2,27005.6,32572.7,40000],'graphic and multimedia designers','lowest fifth, lowest quarter, median, highest quarter'),
]
career('painter-and-fine-artist','painart','painter and fine artist (prefix `painart`), Book 13 no. 40, written 2026-12-23',S,R_,pay)
