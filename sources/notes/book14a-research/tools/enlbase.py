# pay of the enlisted, shared by careers 24, 27 and 29 of half 14a
from offbase import p,pm,y,F,C
PT='acaapay:pt-nav-calc acaapay:pt-scm acaapay:pt-scm14 acaapay:pt-mil'
def enl():
    return {
'es':("Soldier in temporary service, with the supplement of the rank; the supplement of the post left out, no promotion counted.",[y((v,),2026,'S','total',C) for v in [20411.36,20411.36,20725.04,21352.40]]),
'sa':("General civil-service scale, assumed: no scale of the armed forces could be read; allowances left out.",[p(v,2025,'E','scipay:sa-g3','civil-service grade 3 assumed','grade 3 of the general scale assumed, step '+st,'SA-PSAU-GEN') for v,st in [((3945,),'1'),((4325,4515),'3 to 4'),((4895,),'6'),((5845,),'11')]]),
'us':("Basic pay by rank and years; housing, food and bonuses left out.",[p((2407.20,),2026,'S','acaapay:us-enl'),p((3015.00,3198.00),2026,'S','acaapay:us-enl soldie:us-rank'),p((3658.50,),2026,'E','acaapay:us-enl','rank E-4 assumed','rank E-4 with more than four years assumed','US-AK-PAY'),p((4395.30,),2026,'E','acaapay:us-enl','rank E-5 assumed','rank E-5 (sergeant) with more than ten years assumed','US-AK-PAY')]),
'uk':("Private, with the addition of 14.5~\\% for military life; one step a year to the top of the scale, no promotion counted.",[y(v,2026,'S','total','acaapay:uk-or') for v in [(27282,),(28001,29764),(31245,),(33823,)]]),
}
def fr(own):  # published pay of the job after one year, then the distribution of the enlisted
    return ('Pay the army publishes for this job after one year, without bonuses; then enlisted members of all forces, 2024, bonuses included.',[p((1982,),2026,'S',own)]+[y(v,2024,'E','total',F,a,a+' of the enlisted','FR-HCECM25') for v,a in [((26974,),'lowest quarter'),((26974,31513),'lowest quarter to median'),((31513,37351),'median to highest quarter')]])
