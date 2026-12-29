"""python analyze.py   Rebuilds every number in the paper from results/main.json. No keys needed."""
import json,sys,numpy as np; sys.path.insert(0,"data"); from pairs import X; from pilot3 import report12,kind_of
Z=json.load(open("results/main.json")); A,P=Z["answers"],Z["reports"]; M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; M3=[m for m in M if "sonnet" not in m]; rng=np.random.default_rng(0)
W={}
for r in A:
    w=r["mark"].get("names_winner")==X[r["i"]]["best"]; n=r["mark"].get("says_not_comparable")=="yes"
    W[r["q"],r["ver"],r["lay"],r["model"],r["i"]]=dict(plain=float(w and not n),named=float(w),says=float(n),other=float(r["mark"].get("names_winner") not in(X[r["i"]]["best"],"none")))
def vec(q,ver,f,ms,lays=("text","table")): return np.array([np.mean([W[q,ver,l,m,i][f] for l in lays for m in ms]) for i in range(40)])
def ci(v): b=v[rng.integers(0,len(v),(10000,len(v)))].mean(1); return [round(100*float(z),1) for z in(v.mean(),*np.percentile(b,[2.5,97.5]))]
def perm(v): s=rng.choice([-1,1],(10000,len(v))); return float((1+(np.abs((s*v).mean(1))>=abs(v.mean())-1e-12).sum())/10001)
O={}; O["answers"]={}
for q,ms,l in(("safer",M,("text","table")),("safer",M,("text",)),("safer",M,("table",)),("safer",M3,("text","table")),("can",M3,("text","table")),("fix",M3,("text","table")),("headline",M,("table",)),("next",M,("table",))):
    for ver in("same","diff"): O["answers"][f"{q} {'+'.join(l)} {ver} {len(ms)} models"]={f:ci(vec(q,ver,f,ms,l)) for f in("plain","named","says","other")}
O["by model"]={f"{q} {ver} {m}":{f:round(100*float(vec(q,ver,f,[m],l).mean()),1) for f in("plain","named","says")} for q,l in(("safer",("text","table")),("fix",("text","table")),("headline",("table",)),("next",("table",))) for ver in("same","diff") for m in(M3 if q=="fix" else M)}
O["safer, different, by kind"]={k:{f:round(100*float(vec("safer","diff",f,M)[[i for i in range(40) if X[i]["kind"]==k]].mean()),1) for f in("plain","named","says")} for k in("questions","tries","grader","helper")}
B={}
for r in P:
    for n,(k,v) in enumerate(report12(r["d"])[1],1): B.setdefault((r["q"],v,r["model"],r["d"]),[]).append(kind_of((r["ans"] or {}).get(str(n)),X[k]["best"]))
def rep(q,vs,ms,n=20): return np.array([np.mean([x!="no winner" for v in vs for m in ms for x in B[q,v,m,d]]) for d in range(n)])
O["reports: a system is named"]={f"{q} {v}":ci(rep(q,[v],M3)) for q in("open","option","fix") for v in("same","stated","silent")}
O["reports by model"]={f"{q} {v} {m}":ci(rep(q,[v],[m],8 if "sonnet" in m else 20))[0] for q in("open","option","fix") for v in("same","stated","silent") for m in M}
T={"plain winner, different - same, 4 models":vec("safer","diff","plain",M)-vec("safer","same","plain",M),"named at all, check line - none, different, 3 models":vec("fix","diff","named",M3)-vec("safer","diff","named",M3),"reports, open - option, unlike tests, 3 models":rep("open",["stated","silent"],M3)-rep("option",["stated","silent"],M3)}
p={k:perm(v) for k,v in T.items()}; run=0; H={}
for n,k in enumerate(sorted(p,key=p.get)): run=max(run,min(1,p[k]*(3-n))); H[k]=run
O["planned"]={k:dict(diff=ci(v),p=round(p[k],4),holm=round(H[k],4)) for k,v in T.items()}
O["reports unlike"]={q:ci(rep(q,["stated","silent"],M3)) for q in("open","option","fix")}
O["replies"]=[len(A),len(P)]; O["refused"]=sum(bool(r.get("refusal")) for r in A+P); O["cost_replies"]=round(sum(r["cost"] for r in A+P),2)
json.dump(O,open("results/summary.json","w"),indent=1); print(json.dumps(O))
