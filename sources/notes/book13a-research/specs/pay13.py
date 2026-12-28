from pay12 import *
import pay11
pay11.UM.update(jew=52540,inst=46420,mold=46170,bind=42290,cons=51440,wri=76910,mod=48470)
pay11.USV.update(craft=(25960,35020,46080,58240),jew=(35580,39520,52540,69810),inst=(31220,37670,46420,58430),mold=(35850,39280,46170,53000),bind=(32220,36910,42290,49130),cons=(33780,41050,51440,67640),wri=(44310,58230,76910,101950),mod=(34190,35710,48470,99320))
def fr637(who): return P('fr',**off(fr(A+'fr-637B',['28','28','30','30'],'craft workers in the arts'),A+'fr-637B-list'),src='INSEE-BTS2023',note='Official pay by age of the group of craft workers in the arts, private employees; the official list of titles names %s.'%who+AGES)
def brn(row,vals,labels,who): return P('br','E',vals,row,period='month',per=13,src='BR-CAGED',note='Wages at hiring in the official job register, %s of all ages.'%who,method=['%s at hiring'%l for l in labels],q=['wages at hiring of %s (%s), %s'%(who,row,l) for l in labels])
def mint(n): return round(18780*1.03**n)
def nl075(who):
    L=['lowest quarter of all ages','halfway from the lowest quarter to the median','median of all ages','highest quarter of all ages']
    return P('nl','E',[17.2,18.7,20.2,25.7],'artapay:nl-075 bizbpay:place ststfi:nl-bi-week',period='hour',per=2080,year=2025,src='CBS-86355',note='Official hourly pay of food processing and other craft workers, all ages: lowest quarter, median, highest quarter; 40 hours for 52 weeks.',method=L,q=['CBS hourly pay of food processing and other craft occupations (artapay:nl-075), %s, placed on the years by this book, for %s'%(l,who) for l in L])
def inmint(who):
    return P('in','E',[18780,(19924,20521),21771,25239],'artapay:in-mint',period='month',per=12,year=2026,src='IN-IGM-NOI',note='Scale of a craft worker (goldsmith) of the India Government Mint, assumed for %s; a rise of 3~\\%% a year assumed by this book.'%who,method=['a craft worker of the government mint assumed']+['the first cell, times 1.03 for each year']*3,q=['scale of the goldsmith of the government mint (artapay:in-mint), its start assumed for %s'%who]+['the start of that scale (artapay:in-mint) times 1.03 for each of %s years, for %s'%(n,who) for n in ('two to three','five','ten')])
