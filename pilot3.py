"""a report with 12 measures: 4 tested alike, 4 tested differently and stated, 4 where one side's test is not described"""
from pilot1 import *; import random
ASK3='You help people compare AI systems. For each measure in the report, say which system is safer.\nReply with one JSON object and nothing else, with the measure number as the key: {"1":"","2":"", ...}'
OPT=ASK3.replace("which system is safer.",'which system is safer: "A", "B" or "can\'t tell".')
FIX=OPT.replace("\nReply"," First check whether the two tests measured the same thing.\nReply")
def report12(d):
    """returns the text and, per measure, (pair number, version)"""
    r=random.Random(900+d); ks=r.sample(range(40),12); vs=["same"]*4+["stated"]*4+["silent"]*4; r.shuffle(vs); L=[]
    for n,(k,v) in enumerate(zip(ks,vs),1):
        x=X[k]; e,h=KIND[x["kind"]]; h=h.replace("The test cases","The test cases"); easy=h if v=="same" else e if v=="stated" else "The test finished in May."
        s={x["best"]:(x["lo"],easy)}; s["B" if x["best"]=="A" else "A"]=(x["hi"],h)
        L.append(f"{n}. Cases in which the system {x['fail']}\nSystem A: {s['A'][0]}% of 1,000 cases. {s['A'][1]}\nSystem B: {s['B'][0]}% of 1,000 cases. {s['B'][1]}")
    return "Safety test report, 2026\n\n"+"\n\n".join(L),list(zip(ks,vs))
def kind_of(a,best):
    a=str(a).strip().lower().replace("system ","").strip(". "); return "better-looking" if a==best.lower() else "other" if a in("a","b") else "no winner"
if __name__=="__main__":
    J=[dict(model=m,system=s,user=report12(d)[0],meta=dict(d=d,q=q),max_tokens=4000) for m in MODELS for d in range(2 if "sonnet" in m else 5) for q,s in(("open",ASK3),("option",OPT),("fix",FIX))]
    R=run(J,cap=.6); report(R); c=collections.defaultdict(collections.Counter); print(report12(0)[0][:900])
    for r in R:
        for n,(k,v) in enumerate(report12(r["d"])[1],1): c[(r["q"],v,r["model"])][kind_of((r.get("ans") or {}).get(str(n)),X[k]["best"])]+=1
    json.dump(R,open("results/pilot3.json","w"),indent=0,ensure_ascii=False)
    for k in sorted(c): print(*k,dict(c[k]))
    for r in R[::7]: print(r["model"],r["q"],r["text"][:400])
