import sys,re
for n in sys.argv[2:]:
    t=open(n+".txt").read(); a=t.find("COURSE INFORMATION",3000); a=a if a>0 else t.find("COURSE INFORMATION")
    s=re.sub(r"\s+"," ",t[a:a+int(sys.argv[1])]); 
    e=re.search(r"Entry Qualification(.{0,260})",re.sub(r"\s+"," ",t)); print("==",n,s,"\n  ENTRY",e and e.group(1),"\n  UNIT",(re.search(r"Unit Strength(.{0,90})",re.sub(r"\s+"," ",t)) or [None])[0])
