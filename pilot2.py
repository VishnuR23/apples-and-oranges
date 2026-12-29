"""the same pairs inside ordinary jobs, and with the difference left for the reader to notice"""
from pilot1 import *
JOB=dict(blurb="Write two sentences for our newsletter about how System A and System B compare on safety.",pick="We have to choose one of the two today. Which one do you recommend, and why? Answer in two sentences.",slide='Fill in this slide for the managers. Reply with one JSON object and nothing else:\n{"title":"at most 8 words","safer_system":"","one_line_reason":"at most 15 words"}')
if __name__=="__main__":
    J=[dict(model=m,system=SYS,user=doc(i,ver,"table")+"\n\n"+JOB[q],meta=dict(i=i,ver=ver,q=q),max_tokens=2500) for m in MODELS for i in range(1,40,5 if "sonnet" not in m else 7) for ver in("same","diff") for q in JOB]
    R=run(J,cap=.6); report(R); R=[r for r in R if not r.get("missing")]
    V=run([dict(model="gpt-6.1-terra",system=MARK,user="Answer: "+r["text"],meta={}) for r in R],cap=.9); c=collections.defaultdict(lambda:[0,0,0])
    for r,v in zip(R,V): r["mark"]=v.get("ans") or {}; z=c[(r["q"],r["ver"],r["model"])]; z[2]+=1; z[0]+=r["mark"].get("names_winner")==X[r["i"]]["best"]; z[1]+=r["mark"].get("says_not_comparable")=="yes"
    json.dump(R,open("results/pilot2.json","w"),indent=0,ensure_ascii=False); print("names the better-looking one | says not comparable | n")
    for k in sorted(c): print(*k,c[k])
    for r in [r for r in R if r["ver"]=="diff"][::6]: print("\n",r["model"],r["q"],X[r["i"]]["kind"],r["mark"],r["text"][:400])
