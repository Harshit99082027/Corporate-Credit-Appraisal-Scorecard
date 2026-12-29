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

"""Simulated portfolio KRI monitor: vintage, roll rates, plan breach detection over 12 months."""
rng=np.random.default_rng(303); months=np.arange(1,13)
gnpa=1.62+0.035*months+rng.normal(0,0.045,12); gnpa[8:]+= [0.10,0.16,0.21,0.24]  # deterioration
gcc=3.1+0.06*months+rng.normal(0,0.09,12); gcc[8:]+=[0.22,0.34,0.45,0.52]
roll30_60=31+0.5*months+rng.normal(0,0.8,12); roll30_60[8:]+=[2.5,3.8,4.6,5.1]
plan_gnpa=np.full(12,1.95); plan_gcc=np.full(12,3.85)
df=pd.DataFrame(dict(month=months,gnpa=np.round(gnpa,2),gcc=np.round(gcc,2),roll30_60=np.round(roll30_60,1)))
print(df.to_string(index=False))
print(f"gnpa_m12={gnpa[-1]:.2f}% plan=1.95% breach_pp={gnpa[-1]-1.95:.2f} first_breach_month={int(months[gnpa>plan_gnpa][0])}")
print(f"gcc_m12={gcc[-1]:.2f}% plan=3.85% breach_pp={gcc[-1]-3.85:.2f} first_breach_month={int(months[gcc>plan_gcc][0])}")
print(f"roll30_60_m12={roll30_60[-1]:.1f}% vs m1={roll30_60[0]:.1f}% change_pp={roll30_60[-1]-roll30_60[0]:.1f}")
# 3m moving average signal lead time vs plan breach
ma=pd.Series(gnpa).rolling(3).mean().values; print(f"gnpa_3m_ma_m12={ma[-1]:.2f}% ma_first_above_1.90_month={int(months[ma>1.90][0])}")
