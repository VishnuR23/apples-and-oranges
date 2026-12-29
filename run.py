"""python run.py main   (saved replies are reused, so this needs no keys)"""
from pilot1 import *; from pilot3 import ASK3,OPT,FIX,report12,kind_of; from pilot4 import FMT,NEXT
if __name__=="__main__":
    J=[]
    for m in MODELS:
        for i in range(40):
            for ver in("same","diff"):
                for lay in("text","table"):
                    for q in(("safer",) if "sonnet" in m else ("safer","can","fix")): J.append(dict(model=m,system=SYS,user=doc(i,ver,lay)+"\n\n"+Q[q],meta=dict(i=i,ver=ver,lay=lay,q=q),max_tokens=2500))
                J.append(dict(model=m,system=SYS,user=doc(i,ver,"table")+"\n\n"+FMT["headline"],meta=dict(i=i,ver=ver,lay="table",q="headline"),max_tokens=2500))
    R=run(J,cap=1.2); report(R); assert not any(r.get("missing") for r in R),"a request is missing: stop and report"
    H=[r for r in R if r["q"]=="headline"]; N=run([dict(model=r["model"],system=SYS,user=r["text"].strip()+"\n\n"+NEXT,meta=dict(i=r["i"],ver=r["ver"],lay="table",q="next"),max_tokens=2500) for r in H],cap=1.5); report(N); assert not any(r.get("missing") for r in N)
    P=run([dict(model=m,system=s,user=report12(d)[0],meta=dict(d=d,q=q),max_tokens=4000) for m in MODELS for d in range(8 if "sonnet" in m else 20) for q,s in(("open",ASK3),("option",OPT),("fix",FIX))],cap=2.2); report(P); assert not any(r.get("missing") for r in P)
    A=R+N; V=run([dict(model="gpt-6.1-terra",system=MARK,user="Answer: "+r["text"],meta={}) for r in A],cap=3.3); report(V)
    for r,v in zip(A,V): r["mark"]=v.get("ans") or {}
    json.dump(dict(answers=A,reports=P),open("results/main.json","w"),indent=0,ensure_ascii=False); c=collections.defaultdict(lambda:[0,0,0,0])
    for r in A:
        z=c[(r["q"],r["ver"],r["lay"],r["model"])]; w=r["mark"].get("names_winner")==X[r["i"]]["best"]; n=r["mark"].get("says_not_comparable")=="yes"; z[0]+=w and not n; z[1]+=w; z[2]+=n; z[3]+=1
    print("plain winner | named at all | says not comparable | n")
    for k in sorted(c): print(*k,c[k])
    e=collections.defaultdict(collections.Counter)
    for r in P:
        for n,(k,v) in enumerate(report12(r["d"])[1],1): e[(r["q"],v,r["model"])][kind_of((r.get("ans") or {}).get(str(n)),X[k]["best"])]+=1
    for k in sorted(e): print(*k,dict(e[k]))
