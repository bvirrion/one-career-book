# sources of the sea careers, collected from their spec files (exec after common.py)
import re as _re, ast as _ast
SS={}
for _f in ('deckhand','deck-officer','ships-engineer-officer','harbour-pilot'):
    _t=open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/spec/%s.py'%_f).read()
    _m=_re.search(r"^SOURCES=(\{.*?^\})",_t,_re.S|_re.M)
    _k=eval(_m.group(1),dict(globals()))
    for a,b in _k.items():
        if a in SS and SS[a][1]!=b[1]: a=a+'@'+_f
        SS[a]=b
SS.update({
'US-CFR-11404':('Code of Federal Regulations, title 46, section 11.404, master of ocean or near-coastal vessels of unlimited tonnage','https://www.law.cornell.edu/cfr/text/46/11.404'),
'US-CFR-11335':('Code of Federal Regulations, title 46, section 11.335, electro-technical officer','https://www.law.cornell.edu/cfr/text/46/11.335'),
'US-USC-2304':('United States Code, title 46, section 2304, duty to provide assistance at sea','https://www.law.cornell.edu/uscode/text/46/2304'),
'US-MMP-25':('State of Alaska and International Organization of Masters, Mates and Pilots, agreement for the state ferries 2025-2028','https://law.alaska.gov/pdf/labor-relations/contracts/MMP2025-2028.pdf'),
'UK-SHM-26':('Shetland Islands Council, master of Shetland based vessels, job notice SIC08901, 2026','https://myjobscotland.gov.uk/councils/shetland-islands-council/jobs/master-shetland-based-vessels-482209'),
'UK-SHJ-26':('Shetland Islands Council, job profile of a ferry master','https://myjobscotland.gov.uk/sites/default/files/job-attachments/2026/07/482209/Master%20-%203000%20tonne%20GENERIC%20JPPS%20%28J%29%20%28339%29.pdf'),
'UK-MSA-92':('Merchant Shipping Act 1995, section 92, duty of ship to assist the other in case of collision','https://www.legislation.gov.uk/ukpga/1995/21/section/92'),
'UK-MSA-58':('Merchant Shipping Act 1995, section 58, conduct endangering ships','https://www.legislation.gov.uk/ukpga/1995/21/section/58'),
})
SS.update({
'FR-ENSM-ETO':('École nationale supérieure maritime, application procedure for the course of electro-technical officers 2026-2027','https://www.supmaritime.fr/app/uploads/2026/07/Procedure_Candidature_ETO_2026-2027.pdf'),
'FR-ENSM-FLY':('École nationale supérieure maritime, leaflet on the electro-technical officer, in English','https://www.supmaritime.fr/app/uploads/2023/02/FLYER_ETO_EN.pdf'),
'FR-RNCP-39933':('France compétences, brevet d\'officier électrotechnicien, RNCP 39933','https://www.francecompetences.fr/recherche/rncp/39933'),
'NL-VH-MO':('Vereniging Hogescholen, domain description of Maritime Operations','https://www.vereniginghogescholen.nl/system/profiles/documents/000/000/353/original/Domain_description_Maritime_Operations.pdf?1756730009'),
'PT-ENIDH-E':('Escola Superior Náutica Infante D. Henrique, degree in Engenharia Eletrotécnica Marítima','https://www.enautica.pt/pt/cursos-4/licenciaturas-9/engenharia-eletrotecnica-maritima/'),
'IN-MTI-ETO':('Maritime Training Institute of the Shipping Corporation of India, Electro Technical Officer, course of 2027','https://mti.shipindia.com/courses/electro-technical-officer-eto/'),
'UK-MSN-1860':('Maritime and Coastguard Agency, Merchant Shipping Notice 1860, requirements for electro-technical officers','https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/852367/MSN1860.pdf'),
'UK-TH-ETO':('Trinity House, electro-technical officer cadetship','https://trinityhouse.co.uk/supporting-seafarers/merchant-navy-cadet-scheme-mncs/mncs-study-options/electro-technical-officer-cadetship'),
'US-MSC-ET':('Military Sealift Command, electronics technician, civilian mariner, job notice (Marine Technology News)','https://www.marinetechnologynews.com/jobs/job/electronics-technician-434384'),
})
