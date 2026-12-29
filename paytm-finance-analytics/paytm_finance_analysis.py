import numpy as np
rng=np.random.default_rng(7)
#1 settlement recon 80000 txns
n=80000; amt=rng.lognormal(6,1,n)
missing=rng.random(n)<0.006; dup=rng.random(n)<0.002; fee_err=rng.random(n)<0.015
break_amt=amt*(missing|dup)+amt*0.02*fee_err
print("break_rate", (missing|dup|fee_err).mean(), "value_at_risk_pct", break_amt.sum()/amt.sum())
print("missing_share_value", amt[missing].sum()/break_amt.sum(), "fee_share", (amt*0.02*fee_err).sum()/break_amt.sum())
#2 unit economics segments
seg=["UPI","Cards","Wallet","PG"]
vol=np.array([.55,.2,.1,.15]); take=np.array([.001,.018,.008,.022]); cost=np.array([.0008,.014,.005,.016])
margin=vol*(take-cost); print("margin_share",margin/margin.sum(),"blended_take", (vol*take).sum())
# mix shift 5pp cards->UPI
vol2=vol+np.array([.05,-.05,0,0]); print("mix_margin_change", (vol2*(take-cost)).sum()/(vol*(take-cost)).sum()-1)
#3 forecast variance 24 months
actual=100*np.cumprod(1+rng.normal(.03,.04,24)); fc=100*np.cumprod(1+np.full(24,.03))
print("mape",np.mean(np.abs(actual-fc)/actual),"bias",np.mean((fc-actual)/actual))
# driver forecast using volume*takerate
vol_m=actual/0.012; fc2=vol_m*0.0117; print("driver_mape",np.mean(np.abs(actual-fc2)/actual))
