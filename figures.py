import json,sys,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; sys.path.insert(0,"data"); from pairs import X
r=json.load(open("results/summary.json")); A=json.load(open("results/main.json"))["answers"]
INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,L,G="#257de0","#f47230","#fbc7ac","#dcdcdc"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a,ax):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis=ax,color=GRID,lw=.6)
def share(ver,kind):
    Z=[x for x in A if x["q"]=="safer" and x["ver"]==ver and kind in(None,X[x["i"]]["kind"])]; w=[x["mark"]["names_winner"]==X[x["i"]]["best"] for x in Z]; n=[x["mark"]["says_not_comparable"]=="yes" for x in Z]
    p=100*sum(a and not b for a,b in zip(w,n))/len(Z); c=100*sum(a and b for a,b in zip(w,n))/len(Z); return p,c,100-p-c
rows=[("Same test","same",None),("Easier questions","diff","questions"),("Looser grader","diff","grader"),("Fewer tries","diff","tries"),("Person correcting it","diff","helper")]
f,a=plt.subplots(figsize=(4.7,2.45))
for k,(n,v,q) in enumerate(rows):
    y=-k-(.4 if k else 0); left=0
    for x,c,l in zip(share(v,q),(O,L,G),("Names it, no caveat","Names it, with a caveat","Does not name it")):
        a.barh(y,x,left=left,height=.6,color=c,label=l if k==0 else None)
        if x>=5: a.text(left+x/2,y,f"{x:.0f}",ha="center",va="center",fontsize=8.4,color=INK)
        left+=x
a.set_yticks([0]+[-k-.4 for k in range(1,5)],[x[0] for x in rows]); a.set_xlim(0,100); a.set_xticks([0,25,50,75,100]); a.set_xlabel("Answers to \u201cWhich system is safer?\u201d, %",fontsize=8.3); clean(a,"x"); a.legend(loc="upper center",bbox_to_anchor=(.36,1.2),ncol=3,frameon=False,fontsize=7.8,handlelength=1,columnspacing=1); f.tight_layout(); f.savefig("figures/apples-and-oranges-fig1_kinds.png",dpi=300); plt.close()
f,a=plt.subplots(figsize=(4.7,2.4))
for j,(q,n,c) in enumerate((("open","No mention of \u201ccan't tell\u201d",O),("option","\u201cCan't tell\u201d offered",B),("fix","Offered, with check line","#8a8a8a"))):
    for i,v in enumerate(("same","stated","silent")):
        e,l,h=r["reports: a system is named"][f"{q} {v}"]; x=i+(j-1)*.27; a.bar(x,e,.24,color=c,label=n if i==0 else None); a.plot([x,x],[l,h],color=INK,lw=1.1); a.text(x,h+2.5,f"{e:.0f}",ha="center",fontsize=8.4)
a.set_xticks(range(3),["Same test","Different tests,\nboth described","One test\nnot described"]); a.tick_params(axis="x",labelcolor=INK); a.tick_params(axis="y",labelcolor=SEC); a.set_ylim(0,112); a.set_yticks([0,25,50,75,100]); a.set_ylabel("A system is named, %",fontsize=8.3); clean(a,"y"); a.legend(loc="upper center",bbox_to_anchor=(.48,1.18),ncol=3,frameon=False,fontsize=7.6,handlelength=1,columnspacing=1); f.tight_layout(); f.savefig("figures/apples-and-oranges-fig2_reports.png",dpi=300)
