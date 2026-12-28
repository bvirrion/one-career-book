import json
f='/home/bvirrion/.claude/projects/-home-bvirrion-repositories-one-course/b28edc5c-ff8b-44ec-ae47-e6802e3fd5b9/subagents/agent-abd40a526610f866a.jsonl'
cmd=None
for l in open(f):
    if 'NCMA-CPCM' in l:
        d=json.loads(l); c=d.get('message',{}).get('content')
        if isinstance(c,list):
            for b in c:
                if b.get('type')=='tool_use' and "t+='''ROWS=[" in str(b['input'].get('command','')) and cmd is None: cmd=b['input']['command']
i=cmd.index("t+='''")+6; j=cmd.index("'''\nopen(p,'w')",i)
body=cmd[i:j].replace("\\\\'","\\'")
p='w/contract-manager.py'; t=open(p).read()
a=t.index("('LAW-IN-MP25'"); b=t.index(']\n',a)
t=t[:a]+t[b:]+body
t=t.replace("('NL-TIL-CM',","('UK-CMCP-F','Government Commercial Function, Foundation, two-page flyer','https://www.gov.uk/government/publications/civil-service-helping-you-with-managing-suppliers-and-contracts/foundation-two-page-flyer-html'),\n('NL-TIL-CM',",1)
t=t.replace("('us-cpcm','United","('uk-cmcp3','United Kingdom, same programme, foundation level: flexible online course for anybody who works on contracts of lower value, lower complexity or lower risk','rule','text','UK-CMCP-F'),\n('us-foreign','United States, same certificate: for degrees from outside the United States an independent evaluation of equivalence is needed','rule','text','US-NCMA-CPCM'),\n('us-cpcm','United",1)
open(p,'w').write(t)
p='w/contract-manager.txt'; t=open(p).read()
t=t.replace("- > Company lawyer ::","- > In-house counsel ::").replace("Quantity surveyor (Book 6)","Quantity surveyor (Book 1)")
t=t.replace("The forms of contract differ, and so does the law behind them; the habit of following a contract does not. ","")
t=t.replace("sorts its people by the value, the risk and the complexity of what they look after","gives its first level to people with contracts of lower value, risk and complexity, and the higher ones to the rest")
open(p,'w').write(t)
