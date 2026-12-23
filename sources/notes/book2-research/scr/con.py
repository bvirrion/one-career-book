# con.py: O*NET work-context shares, compact, one line per code
import sys,subprocess,re
for c in sys.argv[1:]:
    o=subprocess.run(["python3","-I","../scr/onet.py",f"o_{c}.00.txt"],capture_output=True,text=True).stdout
    for a,b in (("Continually or almost continually","always"),("Every day","daily"),("Extremely important","ext"),("Very important","very")): o=o.replace(a,b)
    print("==",c,re.sub(r"\s+"," ",o.replace("\n"," ; "))[:1900])
