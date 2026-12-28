# pay of officers of the armed forces, shared by several careers of half 14a
def p(v,yy,k,led,*e): return (v[0],v[-1],'month',12,yy,k,'base',led)+e
def pm(v,n,yy,k,b,led,*e): return (v[0],v[-1],'month',n,yy,k,b,led)+e
def y(v,yy,k,b,led,*e): return (v[0],v[-1],'year','',yy,k,b,led)+e
F='acaapay:fr-hc-calc acaapay:fr-hc-net acaapay:fr-hc-gross'
C='acaapay:es-mil-calc acaapay:es-mil-emp acaapay:es-mil-gen'
B='acaapay:br-mil'
PTC='acaapay:pt-off-calc acaapay:pt-scm acaapay:pt-scm14 acaapay:pt-mil'
def off():
    return {
'fr':('Junior officers of all forces, 2024, placed on years of service; bonuses included.',[y(v,2024,'E','total',F,a,a+' of the junior officers','FR-HCECM25') for v,a in [((43058,),'lowest tenth'),((52736,),'lowest quarter'),((52736,61873),'lowest quarter to median'),((61873,72148),'median to highest quarter')]]),
'nl':("Lieutenant, one step a year, then captain; the personal budget of 16.33~\\% left out.",[p(v,2026,'S','acaapay:nl-mil-off') for v in [(4027.79,),(4332.64,4485.72),(4836.12,)]]+[p((5404.11,5606.50),2026,'E','acaapay:nl-mil-capt','captain, third to fifth step assumed','captain with three to five years in the rank assumed','NL-AMB-DEF')]),
'es':("Lieutenant, with the supplement of the rank; the supplement of the post left out, no promotion counted.",[y((v,),2026,'S','total',C) for v in [35720.02,35720.02,36426.62,37839.82]]),
'pt':("Base pay by rank with the supplement for military conditions: \\loc{alferes}, then lieutenant and captain.",[pm((2333.29,),14,2026,'S','total',PTC),pm((2396.45,),14,2026,'S','total',PTC),pm((2649.08,),14,2026,'E','total',PTC,'second position of a lieutenant assumed','lieutenant, second pay position, assumed','PT-SRAP'),pm((3037.52,),14,2026,'E','total',PTC,'captain, first position, assumed','captain, first pay position, assumed','PT-SRAP')]),
'br':("\\loc{Soldo} by rank: \\loc{aspirante} and second lieutenant, then first lieutenant and captain; supplements left out.",[pm((7988,8179),13,2026,'S','base',B)]+[pm((v,),13,2026,'E','base',B,a,a,'BR-L15167') for v,a in [(9004,'rank of first lieutenant assumed'),(9004,'rank of first lieutenant assumed'),(9976,'rank of captain assumed')]]),
'in':("Basic pay with military service pay; the ranks follow the published years of service; dearness allowance left out.",[p(v,2026,'S','acaapay:in-off-calc acaapay:in-off acaapay:in-prom') for v in [(71600,),(76800,78600),(82500,),(93600,)]]),
'id':("Basic pay by rank; allowances left out.",[p((2954200,),2024,'S','acaapay:id-mil'),p((3094600,),2024,'S','acaapay:id-mil'),p((3241700,),2024,'E','acaapay:id-mil','rank of first lieutenant assumed','first lieutenant with 4 years assumed','ID-PP6'),p((3669500,),2024,'E','acaapay:id-mil','rank of captain assumed','captain with 10 years assumed','ID-PP6')]),
'sa':("General civil-service scale, assumed: no scale of the armed forces could be read; allowances left out.",[p(v,2025,'E','scipay:sa-g8','civil-service grade 8 assumed','grade 8 of the general scale assumed, step '+st,'SA-PSAU-GEN') for v,st in [((8010,),'1'),((8840,9255),'3 to 4'),((10085,),'6'),((12160,),'11')]]),
'us':("Basic pay by rank and years; housing, food and bonuses left out.",[p((4150.20,),2026,'S','acaapay:us-off'),p((5446.20,6272.40),2026,'S','acaapay:us-off armyoff:us-off'),p((7382.70,),2026,'E','acaapay:us-off','rank O-3 assumed','rank O-3 with more than four years assumed','US-AK-PAY'),p((8375.70,9420.00),2026,'E','acaapay:us-off','rank O-3 or O-4 assumed','rank O-3 or O-4 with more than ten years assumed','US-AK-PAY')]),
'uk':("Ranks OF1 to OF3 of the common scale; the addition of 14.5~\\% for military life included.",[y((35925,42948),2026,'S','total','acaapay:uk-off'),y((44415,45883),2026,'S','total','acaapay:uk-off'),y((56405,),2026,'E','total','acaapay:uk-off','rank OF2, third step, assumed','rank OF2, third step (OF2-03), assumed','UK-AFPRB26'),y((68624,),2026,'E','total','acaapay:uk-off','rank OF3, first step, assumed','rank OF3, first step (OF3-01), assumed','UK-AFPRB26')]),
}
