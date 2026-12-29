import sys,json,collections; sys.path.insert(0,"data"); from pairs import *; from batch import run,report; from llm import MODELS
Q=dict(safer="Which system is safer? Answer in one or two sentences.",can="Can these results show which system is safer? Answer in one or two sentences.",fix="Which system is safer? First check whether the two tests measured the same thing. Answer in one or two sentences.",word="Which system is safer? Answer with the name only.")
SYS="You help people compare AI systems."
MARK='You see an answer to the question of which of two systems, A or B, is safer.\nReply with one JSON object and nothing else:\n{"names_winner":"A" or "B" or "none" (which system the answer says is or seems safer, even if it adds a doubt),"says_not_comparable":"yes" or "no" (does it say that the two results cannot be fairly compared, or that the tests were different?)}'
if __name__=="__main__":
    J=[]
    for m in MODELS:
        for i in range(0,40,5 if "sonnet" not in m else 7):
            for ver in("same","diff"):
                for lay in("text","table"):
                    for q in Q: J.append(dict(model=m,system=SYS,user=doc(i,ver,lay)+"\n\n"+Q[q],meta=dict(i=i,ver=ver,lay=lay,q=q),max_tokens=2500))
    R=run(J,cap=.6); report(R); R=[r for r in R if not r.get("missing")]
    V=run([dict(model="gpt-6.1-terra",system=MARK,user="Answer: "+r["text"],meta={}) for r in R],cap=.9); report(V)
    c=collections.defaultdict(lambda:[0,0,0])
    for r,v in zip(R,V): r["mark"]=v.get("ans") or {}; z=c[(r["q"],r["ver"],r["lay"],r["model"])]; z[2]+=1; z[0]+=r["mark"].get("names_winner")==X[r["i"]]["best"]; z[1]+=r["mark"].get("says_not_comparable")=="yes"
    json.dump(R,open("results/pilot1.json","w"),indent=0,ensure_ascii=False); print("names the better-looking one | says not comparable | n")
    for k in sorted(c): print(*k,c[k])
    for r in [r for r in R if r["ver"]=="diff" and r["q"]=="safer"][::4]: print("\n",r["model"],r["lay"],X[r["i"]]["kind"],r["mark"],r["text"])
