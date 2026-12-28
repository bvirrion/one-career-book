"""Pay, architecture and space (run once, 2026-12-24)."""
import sys; sys.path.insert(0,'sources/notes/run-9-14-tools')
from lib13a import *
AG='architects and town planners at hiring, lowest tenth|lowest quarter|median|highest quarter'.split(',')[1].strip().split('|')
def in_spa(kind,job):
    if kind=='E':
        for pt,lo,hi,w in (('0',53000,53000,'post without experience'),('2-3',60000,70000,'posts with two and three years of experience'),('5',80000,80000,'post with four years of experience'),('10',95500,95500,'the post with four years of experience, 80000, raised by 3 per cent a year for six years')):
            est('in',pt,lo,hi,f'contract posts of a public planning school in Delhi for holders of a master in urban design or planning: {w}, assumed for {job}','artapay:in-spa',(w if pt!='10' else 'the last post raised by 3 \\% a year')+', assumed',per='month',n=12)
        note('in','Contract posts of the School of Planning and Architecture in Delhi, total pay, assumed for this job; the last figure raised by 3~\\% a year for six years.')
S('architect')
cells('fr',['2-3'],low=30000,high=34999); note('fr','Official pay by age of salaried architects in private employment. Ages 23 to 26 stand for entry and two to three years, 27 to 30 for five and 31 to 34 for ten years.')
cells('nl',['5'],low=4182,high=4182); cells('nl',['10'],low=4856,high=4856)
copyrow('pt','urban-designer')
for p,q in (('5',1499.15),('10',1762.31)): est('pt',p,q,q,('first' if p=='5' else 'second')+' position of the degree career assumed','scipay:pt-ts occth:pt-14',('first' if p=='5' else 'second')+' position of the career assumed',per='month',n=14)
note('pt','Degree career of the public service, the scale of an architect in a town hall.')
in_spa('E','an architect')
S('landscape-architect'); in_spa('E','a landscape architect')
S('urban-designer')
cells('fr',['2-3'],low=30000,high=34999); note('fr','Official pay by age of the group of salaried architects, private employees; the official list of titles names the town planner (\\loc{urbaniste}). Ages 23 to 26 stand for entry and two to three years, 27 to 30 for five and 31 to 34 for ten years.')
for p,v,w in (('0',2009,'lowest tenth'),('2-3',3000,'lowest quarter'),('5',4210,'median'),('10',9032,'highest quarter')):
    est('br',p,v,v,f'wages at hiring of architects and town planners, {w}','artapay:br-cg-urb',f'{w} at hiring',per='month',n=13)
note('br','Wages at hiring in the official job register, architects and town planners, 42 contracts.')
for s in ('set-designer','lighting-designer'):
    S(s)
    for p,v,w in (('0',2294.77,'hall of up to 200 seats'),('2-3',2927.23,'hall of up to 500 seats'),('5',2927.23,'hall of up to 500 seats'),('10',3635.53,'hall of more than 500 seats')):
        est('fr',p,v,v,f'minimum of the agreement of the private theatres, {w}, the size of the hall placed on the years by this book','artbpay:fr-prv',w+', placed on the years by this book',per='month',n=12)
    note('fr','Agreement of the private theatres, minimum by size of the hall: up to 200 seats, up to 500, more than 500; the sizes are placed on the years by this book.')
cells('pt','*',kind='E')
S('lighting-designer')
for p,v in (('0',1317),('2-3',1317),('5',1317),('10',1378)):
    pass
done()
