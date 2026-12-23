"""people.py slug 'plural' 'reasoning' 'five numbers O C E A N' maths sd verbal sd: people file (ruling 12), middle half -20/+18 or -19/+19 near the edges"""
import sys
s,pl,why,oc,m,ms,v,vs=sys.argv[1:9]
sg=sys.argv[9] if len(sys.argv)>9 else pl
t=[]
for k,x in enumerate(int(a) for a in oc.split()):
    d=(19,19,20,20,18)[k]; t.append(f"{max(3,x-d)}/{min(97,x+(12 if x>66 else 19))}/{x}")
open(f"parts/book2/people/{s}.tex","w").write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {why}
\\section{{Who does this job}}

\\omBigFiveChart{{{pl}}}{{{', '.join(t)}}}

\\omReasoningChart{{{pl}}}{{{sg}}}{{{m}}}{{{ms}}}{{{v}}}{{{vs}}}
""")
