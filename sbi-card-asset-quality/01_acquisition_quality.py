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

"""Simulated new-acquisition quality: FPD and early delinquency by sourcing channel."""
rng=np.random.default_rng(22311); N=80000
channel=rng.choice(["Branch","Digital","DSA","Co-brand"],N,p=[0.34,0.28,0.22,0.16])
score=np.clip(rng.normal(np.select([channel=="Branch",channel=="Digital",channel=="DSA",channel=="Co-brand"],[705,688,662,696]),55),480,880)
logit=-3.1-0.009*(score-680)+np.select([channel=="Branch",channel=="Digital",channel=="DSA",channel=="Co-brand"],[-0.15,0.05,0.42,0.0])
p=1/(1+np.exp(-logit)); fpd=rng.random(N)<p*0.55; early30=rng.random(N)<p
bal=np.exp(rng.normal(10.0,0.6,N))
rows=[]
for c in ["Branch","Digital","DSA","Co-brand"]:
    m=channel==c; rows.append(dict(channel=c,share=pct(m.mean()),avg_score=int(score[m].mean()),fpd=pct(fpd[m].mean()),early30=pct(early30[m].mean()),bal_cr=round(bal[m].sum()/1e7,1)))
df=pd.DataFrame(rows); print(df.to_string(index=False))
print(f"overall_fpd={pct(fpd.mean())}% overall_early30={pct(early30.mean())}% AUC={auc(early30,-score):.3f}")
# shift 5pp of mix from DSA to Branch at channel early rates
dsa=df[df.channel=="DSA"].iloc[0]; br=df[df.channel=="Branch"].iloc[0]
print(f"mix_shift_5pp_DSA_to_Branch_early30_change_pp={-0.05*(dsa.early30-br.early30):.3f}")
print(f"DSA_excess_early_accounts_vs_branch_rate={int(((channel=='DSA').sum())*(dsa.early30-br.early30)/100)}")
