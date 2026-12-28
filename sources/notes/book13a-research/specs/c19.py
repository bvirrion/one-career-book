import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-GSA':('The Glasgow School of Art, Textile Design, 2027 entry','https://www.gsa.ac.uk/study/undergraduate-degrees/textile-design'),
'UK-HWU':('Heriot-Watt University, Design for Textiles (Fashion, Interior, Art), 2027 entry','https://www.hw.ac.uk/study/undergraduate/design-for-textiles-fashion-interior-art'),
'US-RISD':('Rhode Island School of Design, department of textiles','https://www.risd.edu/academics/textiles'),
'UK-PROSP':('Prospects (Jisc), job profile, Textile designer','https://www.prospects.ac.uk/job-profiles/textile-designer'),
'UK-NCS':('National Careers Service (England), job profile, Textile designer','https://nationalcareers.service.gov.uk/job-profiles/textile-designer'),
'US-ONET':('O*NET OnLine, search for ``textile designer'', which leads to Fashion Designers (27-1022.00) and Commercial and Industrial Designers (27-1021.00)','https://www.onetonline.org/find/quick?s=textile+designer'),
}
R_=[
('uk-tasks','United Kingdom, duties: original sketches, designs and patterns to a brief, colours and fabrics, computer programs, changes to existing designs, samples for clients, colour accuracy and quality with production, manufacturers, filing of designs, dates and budget, trends, exhibitions, museums, trade fairs','text','text','UK-PROSP'),
('uk-types','United Kingdom: fashion, interior or surface pattern; printed textiles, woven or knitted textiles, mixed media, digital design','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; with experience; senior designer or design director','20000--26000; 27000--35000; 35000--60000','GBP a year','UK-PROSP'),
('uk-free','United Kingdom: many work freelance and to commission, often through an agent, incomes vary greatly and some add teaching; designs are also sold under licence','text','text','UK-PROSP'),
('uk-hours','United Kingdom: office hours Monday to Friday, longer before launches and trade shows; studio, factory, workshop or home; some travel','text','text','UK-PROSP'),
('uk-ncs','United Kingdom: beginner; experienced','25000; 45000','GBP a year','UK-NCS'),
('uk-route','United Kingdom: a degree is the most common way; portfolio; work experience usually essential; posts not always advertised, studios recruit at graduation shows and from speculative letters; apprenticeships in production as a side door','text','text','UK-PROSP'),
('uk-emp','United Kingdom: makers of clothing and furnishings, large retailers and lifestyle brands, independent studios and agencies, print and surface pattern companies, wallpaper; studios in London, old textile areas of Scotland, the North West and the Midlands','text','text','UK-PROSP'),
('uk-lead','United Kingdom: junior or assistant, designer, senior with clients, staff and projects; own studio or brand; fabric technologist, textile buyer, stylist, lecturer','text','text','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on place, size and type of employer, experience and responsibility; the high end in London and with international firms','text','text','UK-PROSP'),
('uk-press','United Kingdom: deadlines and fresh ideas are demanding, above all the balance of creative wishes and sales; a design that becomes a finished product is satisfying','text','text','UK-PROSP'),
('uk-master','United Kingdom: a master is not needed; it gives the opportunity to try out ideas and techniques','text','text','UK-PROSP'),
('us-class','United States: the official classification puts textile designers nearest to fashion designers and industrial designers','27-1022; 27-1021','code','US-ONET'),
('fr-indep','France 2023, artist-authors who declare as textile artists or in other visual arts stand in the study artapay:fr-aa-plast','1','cross-reference','FR-DEPS-AA23'),
('pt-year','Portugal, calculation: level 6 of the agreement of Aveiro (artapay:pt-aveiro, 1351.02 a month) times 14','18914.28','EUR a year','PT-BTE23'),
]
R_=[r for r in R_ if r[0]!='fr-indep']
from more11 import MORE; R_+=MORE.get('textile-designer',[])
from pay12 import PAY12; pay=PAY12['textile-designer']
career('textile-designer','textdes','textile-designer (prefix `textdes`), Book 13 no. 19, written 2026-12-23',S,R_,pay)
