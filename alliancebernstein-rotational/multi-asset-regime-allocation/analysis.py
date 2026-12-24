"""Simulated multi-asset regime allocation study (180 months, seed 10)."""
import numpy as np
rng = np.random.default_rng(10); months = 180; stress = rng.random(months) < 0.15
eq = np.where(stress, rng.normal(-0.025,0.06,months), rng.normal(0.013,0.033,months))
bd = np.where(stress, 0.35*eq+rng.normal(0.001,0.016,months), -0.15*eq+rng.normal(0.003,0.011,months))
cm = np.where(stress, rng.normal(0.010,0.045,months), rng.normal(0.004,0.038,months))
def stats(r):
    dd = (np.cumprod(1+r)/np.maximum.accumulate(np.cumprod(1+r))-1).min()*100
    return round(r.mean()*1200,2), round(r.std()*np.sqrt(12)*100,2), round(dd,2)
print("stress months", stress.sum(), "corr normal", round(np.corrcoef(eq[~stress],bd[~stress])[0,1],2),
      "corr stress", round(np.corrcoef(eq[stress],bd[stress])[0,1],2))
print("60/40 ann%,vol%,maxDD%", stats(.6*eq+.4*bd))
print("45/35/20 ann%,vol%,maxDD%", stats(.45*eq+.35*bd+.20*cm))
print("stress mean % eq/bd/cm", [round(x[stress].mean()*100,2) for x in (eq,bd,cm)])
