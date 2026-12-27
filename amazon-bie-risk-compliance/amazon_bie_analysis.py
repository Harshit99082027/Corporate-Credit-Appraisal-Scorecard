"""Simulated BI projects for risk and compliance analytics. No Amazon data.
1) Compliance exception prioritisation, 2) reporting-pipeline data quality,
3) seller early-warning score. Deterministic seed; NumPy/Pandas only."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)

def auc(y, s):
    order = np.argsort(s); ranks = np.empty(len(s)); ranks[order] = np.arange(1, len(s)+1)
    pos = y.sum(); neg = len(y)-pos
    return (ranks[y].sum() - pos*(pos+1)/2) / (pos*neg)

# 1) Compliance exceptions: which flags deserve reviewer time first?
n = 120_000
jur = rng.choice(list("ABCD"), n, p=[.40,.30,.20,.10])
seller_age = rng.gamma(2, 180, n); txn = rng.lognormal(3, 1, n)
risk = np.where(jur=="D",.09,np.where(jur=="C",.055,.028)) + np.where(seller_age<90,.035,0) + np.where(txn>80,.02,0)
breach = rng.random(n) < risk
score = risk*100 + rng.normal(0, 2.2, n)
for label, flag in [("broad rule", score > 5.5), ("prioritised", score > 8.5)]:
    print(label, f"flag {flag.mean():.1%}", f"precision {breach[flag].mean():.1%}", f"recall {flag[breach].mean():.1%}")
seg = (jur=="D") & (seller_age<90)
print(f"Jurisdiction D new sellers: {seg.mean():.1%} of volume, breach {breach[seg].mean():.1%} vs {breach.mean():.1%} overall")
hours = rng.lognormal(2.6,.7,n) * (1 + (score>8.5)*.4)
print(f"Review SLA >48h: prioritised {(hours[score>8.5]>48).mean():.1%} vs rest {(hours[score<=8.5]>48).mean():.1%}")

# 2) Reporting pipeline: duplicates, missing and late records distort the KPI
m = 200_000
true_rev = rng.lognormal(4,1,m)
cat = rng.choice(["Electronics","Home","Beauty","Grocery"], m, p=[.35,.25,.20,.20])
dup_p = np.where(cat=="Electronics",.032,np.where(cat=="Grocery",.008,.016))
dup = rng.random(m) < dup_p; missing = rng.random(m) < .011; late = rng.random(m) < .034
reported = true_rev.copy(); reported[missing] = 0
reported_total = reported.sum() + true_rev[dup].sum()
print(f"\nDuplicates {dup.mean():.1%}, missing {missing.mean():.1%}, late {late.mean():.1%}; reported revenue distortion {reported_total/true_rev.sum()-1:+.2%}")
for c in ["Electronics","Home","Beauty","Grocery"]:
    mm = cat==c; rep = true_rev[mm].copy(); rep[missing[mm]] = 0
    rep = rep.sum() + true_rev[mm & dup].sum()
    print(c, f"distortion {rep/true_rev[mm].sum()-1:+.2%}", f"dup {dup[mm].mean():.1%}")
clean = true_rev.copy(); clean[missing] = np.median(true_rev)
print(f"After dedupe + median imputation: distortion {clean.sum()/true_rev.sum()-1:+.2%}")

# 3) Seller early-warning score: rank risk before the compliance event
k = 60_000
segment = rng.choice(["New","Established","Enterprise"], k, p=[.30,.55,.15])
base = np.where(segment=="New",.11,np.where(segment=="Established",.045,.018))
complaints = rng.poisson(np.where(segment=="New",3,np.where(segment=="Established",1.2,.5)))
late_ship = rng.beta(2,8,k)
score3 = complaints*18 + late_ship*100 + rng.normal(0,12,k)
event = rng.random(k) < np.clip(base + complaints*.012 + late_ship*.12, 0, .6)
q = pd.qcut(score3, 5, labels=False)
print(f"\nEvent rate {event.mean():.1%}, score AUC {auc(event,score3):.3f}")
print(f"Top quintile event {event[q==4].mean():.1%} capturing {event[q==4].sum()/event.sum():.1%} of events; bottom {event[q==0].mean():.1%}")
for s in ["New","Established","Enterprise"]:
    mm = segment==s; print(s, f"event {event[mm].mean():.1%}", f"AUC {auc(event[mm],score3[mm]):.3f}")
