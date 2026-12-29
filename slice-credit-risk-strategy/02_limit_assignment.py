import numpy as np, pandas as pd
def auc(y,s):
    y=np.asarray(y); s=np.asarray(s); order=np.argsort(s); ranks=np.empty(len(s),float); ranks[order]=np.arange(1,len(s)+1)
    # average ranks for ties
    ss=s[order]; i=0
    r=ranks[order]
    while i<len(ss):
        j=i
        while j+1<len(ss) and ss[j+1]==ss[i]: j+=1
        if j>i: r[i:j+1]=r[i:j+1].mean()
        i=j+1
    ranks[order]=r; p=y.sum(); n=len(y)-p
    return float((ranks[y==1].sum()-p*(p+1)/2)/(p*n))
def pct(x): return round(float(x)*100,2)

"""Simulated credit-limit assignment: expected loss vs revenue by limit multiplier."""
rng=np.random.default_rng(101); N=45000
score=np.clip(rng.normal(695,58,N),520,880); income=np.exp(rng.normal(10.65,0.5,N))
base_pd=1/(1+np.exp(-(-3.1-0.008*(score-680))))
rows=[]
for mult in [0.7,0.85,1.0,1.15,1.3,1.5]:
    limit=np.clip(income*1.6*mult,10000,300000)
    util=np.clip(rng.beta(2.0,3.2,N)*(0.75+0.25*mult),0.02,0.98)
    pd_adj=np.clip(base_pd*(1+0.55*np.maximum(util-0.75,0)*4),0,0.6)
    ead=limit*util; loss=(ead*0.72*pd_adj).sum(); rev=(ead*0.045).sum()
    rows.append(dict(multiplier=mult,avg_limit=int(limit.mean()),util=pct(util.mean()),exp_loss_cr=round(loss/1e7,2),net_cr=round((rev-loss)/1e7,2),loss_rate=pct(loss/ead.sum())))
df=pd.DataFrame(rows); print(df.to_string(index=False))
b=df.loc[df.net_cr.idxmax()]; print(f"optimal_multiplier={b.multiplier} net_cr={b.net_cr} gain_vs_1.0_cr={b.net_cr-df[df.multiplier==1.0].net_cr.iloc[0]:.2f}")
hi=score>=740; lo=score<640
for name,m in [("prime",hi),("subprime",lo)]:
    print(name, f"share={pct(m.mean())}% pd={pct(base_pd[m].mean())}%")

# Segment-level incremental economics of raising multiplier 1.0 -> 1.3 (same seed draws)
for name,m in [("prime740+",score>=740),("mid640-739",(score>=640)&(score<740)),("sub640",score<640)]:
    nets={}
    for mult in [1.0,1.3]:
        limit=np.clip(income[m]*1.6*mult,10000,300000); util=np.clip(0.38*(0.75+0.25*mult),0.02,0.98)
        pd_adj=np.clip(base_pd[m]*(1+0.55*max(util-0.75,0)*4),0,0.6); ead=limit*util
        nets[mult]=(ead*0.045-ead*0.72*pd_adj).sum()/1e7
    print(f"{name}: share={pct(m.mean())}% net_1.0_cr={nets[1.0]:.2f} net_1.3_cr={nets[1.3]:.2f} incremental_cr={nets[1.3]-nets[1.0]:.2f}")
