import sys,re
for n in sys.argv[1:]:
    t=open(n+".txt").read(); a=t.find("Average salary"); b=t.find("Current opportunities"); b=b if b>0 else len(t)
    t=re.sub(r"\n+"," / ",t[a:b])
    for x in (r"You can (also )?(find|search|get)[^/]*/",r"Find out more[^/]*/",r"Restrictions and Requirements",r"equivalent entry requirements[^/]*/",r"You may be able to[^/]*/",r"\| *",r"cookies?[^/]*/"): t=re.sub(x,"",t)
    print("==",n,re.sub(r"( / )+"," / ",re.sub(r"\s+"," ",t))[:3300])
