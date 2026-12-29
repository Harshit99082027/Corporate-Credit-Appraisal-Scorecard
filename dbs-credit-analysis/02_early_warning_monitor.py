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

"""Simulated early-warning monitor: excesses, delays and covenant triggers."""
rng=np.random.default_rng(505); N=900
util=np.clip(rng.normal(0.78,0.24,N),0.05,1.30); delay_days=np.where(rng.random(N)<0.12,rng.poisson(24,N),rng.poisson(5,N)); dscr=np.clip(rng.normal(1.5,0.6,N),0.3,3.5)
lev=np.clip(rng.normal(2.8,1.4,N),0,7); overdue=rng.random(N)<0.08
logit=-2.6+2.0*np.maximum(util-0.9,0)*3+0.055*delay_days-0.8*(dscr-1)+0.35*lev+0.9*overdue
p=1/(1+np.exp(-logit)); stress=rng.random(N)<p
trigger=(util>1.0)|(delay_days>20)|(dscr<1.1)|(lev>4.0)|overdue
print(f"borrowers={N} stress_rate={pct(stress.mean())}% trigger_rate={pct(trigger.mean())}%")
print(f"trigger_sensitivity={pct((trigger&stress).sum()/stress.sum())}% trigger_precision={pct(stress[trigger].mean())}% stress_no_trigger={pct(stress[~trigger].mean())}%")
for name,m in [("util>100%",util>1.0),("delay>20d",delay_days>20),("DSCR<1.1x",dscr<1.1),("lev>4x",lev>4.0),("overdue",overdue)]:
    print(name, f"share={pct(m.mean())}% stress={pct(stress[m].mean()) if m.sum() else 0}%")
two=((util>1.0).astype(int)+(delay_days>20)+(dscr<1.1)+(lev>4.0)+overdue)>=2
print(f"two_plus_triggers_share={pct(two.mean())}% stress={pct(stress[two].mean())}% capture={pct((two&stress).sum()/stress.sum())}%")
