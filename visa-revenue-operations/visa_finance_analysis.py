import numpy as np
rng=np.random.default_rng(42)
#1 reconciliation: 12000 client submissions, reported volume, fee rate, FX; breaks from stale FX, wrong fee tier, missing license
n=12000; vol=rng.lognormal(12,1.1,n); rate=rng.choice([0.0008,0.0012,0.0018],n,p=[.5,.35,.15]); fx=rng.normal(83,1.5,n)
expected=vol*rate*fx/1e5 # lakh INR
reported=expected.copy()
stale=rng.random(n)<0.018; reported[stale]*=rng.normal(0.94,0.02,stale.sum())
tier=rng.random(n)<0.011; reported[tier]*=rng.choice([0.67,1.5],tier.sum())
missing=rng.random(n)<0.007; reported[missing]=0
diff=np.abs(reported-expected); tol=np.maximum(0.005*expected,0.01)
br=diff>tol
print(f"breaks {br.mean()*100:.2f}% value_at_risk_lakh {diff[br].sum():.1f} total_expected {expected.sum():.0f} var_pct {diff[br].sum()/expected.sum()*100:.2f}")
for name,m in [('stale FX',stale),('fee tier',tier),('missing',missing)]:
    print(name, f"{m.mean()*100:.2f}% submissions", f"{diff[m&br].sum()/diff[br].sum()*100:.1f}% break value")
# tolerance sensitivity
for t in [0.001,0.005,0.02]:
    b=diff>np.maximum(t*expected,0.01); print(f"tol {t*100:.1f}% breaks {b.mean()*100:.2f}% caught_value {diff[b].sum()/diff[br].sum()*100:.1f}%")
#2 SOX journal QA: 8000 journals, error rate by preparer experience/manual vs automated, sampling
n=8000; manual=rng.random(n)<0.35; err=np.where(manual, rng.random(n)<0.042, rng.random(n)<0.008)
print(f"journal error overall {err.mean()*100:.2f}% manual {err[manual].mean()*100:.2f}% automated {err[~manual].mean()*100:.2f}% manual share errors {err[manual].sum()/err.sum()*100:.1f}%")
for p in [0.01,0.02]:
    import math; print(f"sample detect {p*100:.0f}% at 95%: {math.ceil(math.log(0.05)/math.log(1-p))}")
# stratified: review all manual > threshold (top 10% value) + sample rest
val=rng.lognormal(10,1.4,n); hi=manual&(val>np.quantile(val,0.9))
print(f"review high-value manual {hi.mean()*100:.1f}% journals catches {err[hi].sum()/err.sum()*100:.1f}% errors")
#3 pre-bill variance: quarterly fees, forecast vs actual, prior quarter adjustments
q=40; clients=300
base=rng.lognormal(8,1,clients)
actual=[]; fc=[]
for i in range(q):
    growth=1+0.02*np.sin(i/4*2*np.pi)+rng.normal(0,0.03,clients)
    a=base*growth; f=base*(1+0.02*np.sin(i/4*2*np.pi)) # forecast misses idiosyncratic
    actual.append(a.sum()); fc.append(f.sum()); base=a*1.005
actual=np.array(actual); fc=np.array(fc); var=(actual-fc)/fc*100
print(f"prebill variance mean {var.mean():.2f}% sd {var.std():.2f}% maxabs {np.abs(var).max():.2f}% quarters >2% {(np.abs(var)>2).mean()*100:.0f}%")
# client-level: top contributors to variance
# stratified QA effort: sample 299 manual vs 299 random detection of errors
print(f"299 manual sample expected errors {299*err[manual].mean():.1f} vs random {299*err.mean():.1f}")
# client variance concentration one quarter
rng2=np.random.default_rng(7); base=rng2.lognormal(8,1.2,300); shock=rng2.normal(0,0.08,300); shock[:15]+=rng2.normal(0.25,0.1,15)
contrib=np.abs(base*shock); order=np.argsort(-contrib)
for k in [5,15,30]: print(f"top {k} clients {contrib[order[:k]].sum()/contrib.sum()*100:.1f}% variance")
print(f"net variance {np.sum(base*shock)/base.sum()*100:.2f}% gross {contrib.sum()/base.sum()*100:.2f}%")
