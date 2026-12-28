# reads the job posting embedded in a werkenbijdefensie.nl page already fetched
import re,sys,html,json
for d in sys.argv[2:]:
    s=open('/tmp/claude-1000/s/970553487341/scratchpad/book14a/dl/'+d+'/f',encoding='utf-8',errors='replace').read()
    i=s.find('"JobPosting"')
    print('=====',d)
    if i>0:
        k=s.rfind('{"@context"',0,i); j,_=json.JSONDecoder().raw_decode(s[k:])
        t=re.sub(r'<[^>]+>',' ',html.unescape(j.get('description','')));t=re.sub(r'\s+',' ',t)
        t=re.sub(r'PLUSPUNTEN VAN DEZE FUNCTIE.*?(?=Hier ga je werken|Je opleiding|$)','',t)
        print(t[:int(sys.argv[1])]); print(j['title'],j.get('datePosted'),(j.get('baseSalary')or{}).get('value'))
    s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),s).replace('\\/','/').replace('\\"','"')
    s=re.sub(r'<[^>]+>','¦',html.unescape(s))
    seen=set()
    for m in re.findall(r'[^¦"]{0,160}(?:jaar en|vmbo|VMBO|HAVO|havo|VWO|vwo|Dienverplichting|dienverplichting|zwemdiploma|nationaliteit)[^¦"]{0,200}',s):
        m=re.sub(r'\s+',' ',m).strip()
        if m[:60] not in seen and len(seen)<9: seen.add(m[:60]); print('  *',m[:330])
