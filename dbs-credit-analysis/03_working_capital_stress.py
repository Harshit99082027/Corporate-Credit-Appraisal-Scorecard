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

"""Simulated working-capital facility sizing under cash-conversion stress."""
rng=np.random.default_rng(606); N=700
rev=np.exp(rng.normal(4.2,0.7,N))  # Rs cr annual revenue
dso=np.clip(rng.normal(62,22,N),15,150); dio=np.clip(rng.normal(38,18,N),5,110); dpo=np.clip(rng.normal(45,16,N),10,100)
ccc=dso+dio-dpo; wc_need=rev*ccc/365; margin=np.clip(rng.normal(0.09,0.07,N),-0.15,0.35)
# downside: DSO +20d, revenue -15%, margin -300bp
ccc_s=ccc+20; wc_s=rev*0.85*ccc_s/365; ebitda_s=rev*0.85*(margin-0.03)
facility=np.maximum(wc_need,0)*1.15
shortfall=np.maximum(wc_s-facility,0); breach=(ebitda_s<0.12*np.maximum(facility,1))  # illustrative debt-service proxy
print(f"borrowers={N} median_ccc={np.median(ccc):.0f}d median_wc_need_cr={np.median(wc_need):.1f} p90_wc_need_cr={np.percentile(wc_need,90):.1f}")
print(f"stress_median_ccc={np.median(ccc_s):.0f}d borrowers_with_shortfall={pct((shortfall>0).mean())}% median_shortfall_cr={np.median(shortfall[shortfall>0]):.1f}")
print(f"debt_service_breach_stress={pct(breach.mean())}% breach_when_ccc_gt_90={pct(breach[ccc>90].mean())}% vs ccc_le_45={pct(breach[ccc<=45].mean())}%")
pos=wc_need>1; print(f"wc_need_increase_stress_median_pct={pct(np.median((wc_s[pos]-wc_need[pos])/wc_need[pos]))}%")
