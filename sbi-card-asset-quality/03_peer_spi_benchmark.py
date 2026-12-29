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

"""Simulated peer SPI-style benchmarking: gap decomposition by segment (mix vs rate)."""
rng=np.random.default_rng(404)
seg=np.array(["Prime","Near-prime","Subprime","New-to-credit"])
own_share=np.array([0.46,0.30,0.14,0.10]); peer_share=np.array([0.54,0.28,0.10,0.08])
own_bad=np.array([1.1,2.9,6.8,4.6]); peer_bad=np.array([1.0,2.6,6.1,4.0])  # % 90+ simulated
own=(own_share*own_bad).sum(); peer=(peer_share*peer_bad).sum()
mix=((own_share-peer_share)*peer_bad).sum(); rate=(own_share*(own_bad-peer_bad)).sum()
for i,s in enumerate(seg): print(s, f"own_share={own_share[i]*100:.0f}% peer_share={peer_share[i]*100:.0f}% own_bad={own_bad[i]}% peer_bad={peer_bad[i]}%")
print(f"own_90plus={own:.2f}% peer_90plus={peer:.2f}% gap_pp={own-peer:.2f} mix_effect_pp={mix:.2f} rate_effect_pp={rate:.2f}")
print(f"mix_share_of_gap={pct(mix/(own-peer))}% rate_share_of_gap={pct(rate/(own-peer))}%")
# closing half the subprime share gap
new_share=own_share.copy(); new_share[2]-=0.02; new_share[0]+=0.02
print(f"shift_2pp_subprime_to_prime_new_90plus={float((new_share*own_bad).sum()):.2f}% improvement_pp={own-float((new_share*own_bad).sum()):.2f}")
