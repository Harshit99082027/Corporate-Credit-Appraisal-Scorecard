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

"""Simulated DPD roll-rate and collections contact prioritisation."""
rng=np.random.default_rng(202); N=38000
dpd=rng.choice([0,30,60,90],N,p=[0.82,0.09,0.05,0.04])
bal=np.exp(rng.normal(9.3,0.7,N)); score=np.clip(rng.normal(665,70,N),400,880)
# transition to worse / cure depends on bucket and score
p_worse=np.select([dpd==0,dpd==30,dpd==60,dpd==90],[0.045,0.34,0.46,0.55])*(1.25-(score-650)/600)
p_cure=np.select([dpd==0,dpd==30,dpd==60,dpd==90],[0.0,0.42,0.26,0.14])*(0.8+(score-650)/500)
u=rng.random(N); worse=u<p_worse; cure=(u>=p_worse)&(u<p_worse+p_cure)
for b in [0,30,60,90]:
    m=dpd==b; print(f"DPD{b}: share={pct(m.mean())}% roll_forward={pct(worse[m].mean())}% cure={pct(cure[m].mean())}% bal_cr={bal[m].sum()/1e7:.2f}")
# contact top-risk 20% of delinquent by expected loss vs random
m=dpd>0; el=bal*p_worse; k=int(0.20*m.sum()); idx=np.where(m)[0][np.argsort(-el[m])[:k]]
print(f"delinquent={int(m.sum())} contacted_top20={k} el_covered={pct(el[idx].sum()/el[m].sum())}% bal_covered={pct(bal[idx].sum()/bal[m].sum())}%")
print(f"expected_recovery_top_cr={0.38*bal[idx].sum()/1e7:.2f} random_same_n_cr={0.38*bal[m].mean()*k/1e7:.2f}")
