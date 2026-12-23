import re,sys
for i in sys.argv[1:]:
    t=open(f'/tmp/claude-1000/s/466890632937/scratchpad/book8/dl8/sa/{i}.raw').read()
    m=re.search(r'\\"occupation\\":\{\\"id\\":'+i+r'.*?\\"title\\":\\"(.*?)\\",\\"description\\":\\"(.*?)\\".*?careerCode\\":\\"(\d+)',t)
    q=t[m.end():t.find('occupationSkills',m.end())]; k=t[t.find('occupationSkills',m.end()):]
    print(i,m[1],m[3],'|',m[2],'| DEG:',', '.join(re.findall(r'categoryTitle\\":\\"[^"]*\\",\\"title\\":\\"(.*?)\\"',q)),'| SK:',', '.join(re.findall(r'\\"title\\":\\"([^"]*?)\\",\\"description\\":\\"[^"]*?\\",\\"necessity\\":\\"essential',k))[:600]); print()
