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

"""Simulated UPI credit-card score-cutoff policy: approval vs credit loss.
Seeded synthetic applicants only; no real customer data."""
rng=np.random.default_rng(57652); N=60000
score=np.clip(rng.normal(680,72,N),350,900)
util=np.clip(rng.beta(2.2,3.0,N),0,1); enq=rng.poisson(1.4,N); income=np.exp(rng.normal(10.6,0.55,N))
logit=-3.35-0.011*(score-650)+1.55*util+0.28*enq-0.35*np.log(income/40000)
pd_true=1/(1+np.exp(-logit)); bad=rng.random(N)<pd_true
limit=np.clip((income*1.8)*(0.45+ (score-500)/500),8000,250000); ead=limit*np.clip(util+0.18,0,1); lgd=0.72
rev_rate=0.042  # annual net revenue on EAD, simulated
rows=[]
for cut in [600,620,640,660,680,700]:
    m=score>=cut; loss=(ead[m]*lgd*pd_true[m]).sum(); rev=(ead[m]*rev_rate).sum()
    rows.append(dict(cutoff=cut,approval=pct(m.mean()),bad_rate=pct(bad[m].mean()),exp_loss_cr=round(loss/1e7,2),net_cr=round((rev-loss)/1e7,2)))
df=pd.DataFrame(rows); print(df.to_string(index=False))
print(f"AUC={auc(bad,-score+120*util+18*enq):.3f} applicants={N} overall_bad={pct(bad.mean())}%")
best=df.loc[df.net_cr.idxmax()]; base=df[df.cutoff==640].iloc[0]
print(f"best_cutoff={int(best.cutoff)} net_gain_vs_640_cr={best.net_cr-base.net_cr:.2f} approval_change_pp={best.approval-base.approval:.2f}")
thin=(score>=620)&(score<660); print(f"thin_file_band_share={pct(thin.mean())}% thin_bad={pct(bad[thin].mean())}% vs prime_bad={pct(bad[score>=720].mean())}%")
