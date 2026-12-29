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

"""Simulated digital-economy corporate credit scorecard for credit-memo triage."""
rng=np.random.default_rng(92073); N=1200
rev_growth=rng.normal(0.22,0.28,N); ebitda_m=rng.normal(0.08,0.14,N); lev=np.clip(rng.normal(2.6,1.5,N),0,8)
dscr=np.clip(rng.normal(1.45,0.65,N),0.2,4); runway=np.clip(rng.normal(18,11,N),2,48); conc=np.clip(rng.beta(2,5,N),0,1)
logit=-3.6-2.2*ebitda_m+0.42*lev-0.85*(dscr-1)-0.045*runway+1.5*conc-0.7*rev_growth
p=1/(1+np.exp(-logit)); default=rng.random(N)<p
score=np.clip(64+38*ebitda_m-4.2*lev+7*(dscr-1)+0.35*runway-16*conc+6*rev_growth,5,98)
band=pd.cut(score,[0,45,60,75,101],labels=["Watch","Adequate","Good","Strong"])
for b in ["Watch","Adequate","Good","Strong"]:
    m=np.asarray(band==b); print(b, f"share={pct(m.mean())}% default={pct(default[m].mean())}% avg_lev={lev[m].mean():.1f}x avg_dscr={dscr[m].mean():.2f}x")
print(f"AUC={auc(default,-score):.3f} borrowers={N} overall_default={pct(default.mean())}%")
m=score<45; print(f"watchlist={int(m.sum())} watch_defaults_share={pct(default[m].sum()/default.sum())}%")
