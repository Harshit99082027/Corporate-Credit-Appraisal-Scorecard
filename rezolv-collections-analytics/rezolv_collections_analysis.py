"""Simulated collections analytics: roll rates, self-cure propensity, channel experiment.
All data simulated for portfolio demonstration; no lender data used."""
import numpy as np, pandas as pd
rng=np.random.default_rng(42)

# 1) Roll-rate transitions by bucket and contactability
n=60000
bucket=rng.choice(['Current','1-30','31-60','61-90','90+'],n,p=[.55,.18,.11,.07,.09])
contactable=rng.random(n)<np.where(bucket=='Current',.92,np.where(bucket=='90+',.48,.72))
roll_p={'Current':.06,'1-30':.34,'31-60':.46,'61-90':.52,'90+':.68}
cure_p={'Current':0,'1-30':.48,'31-60':.31,'61-90':.18,'90+':.07}
roll=np.array([rng.random()<roll_p[b]*(0.72 if c else 1.35) for b,c in zip(bucket,contactable)])
cure=np.array([rng.random()<cure_p[b]*(1.25 if c else 0.55) for b,c in zip(bucket,contactable)])
df=pd.DataFrame({'bucket':bucket,'contactable':contactable,'roll':roll,'cure':cure})
print("ROLL/CURE BY BUCKET")
print(df.groupby('bucket').agg(n=('roll','size'),roll=('roll','mean'),cure=('cure','mean'),contactable=('contactable','mean')).round(3))
print(df.groupby(['bucket','contactable'])[['roll','cure']].mean().round(3))

# 2) Self-cure propensity
m=45000
dpd=rng.gamma(2.2,18,m).clip(1,180)
ptp_hist=rng.binomial(6,rng.beta(2,3,m))
bounce=rng.poisson(1.1,m)
util=rng.beta(3,2,m); income_ratio=rng.lognormal(-0.4,.55,m)
contact=rng.random(m)<.74
logit=0.05-0.018*dpd+0.34*ptp_hist-0.42*bounce-1.15*util+0.55*np.log1p(income_ratio)+0.65*contact
p=1/(1+np.exp(-logit)); y=rng.random(m)<p
X=pd.DataFrame({'dpd':dpd,'ptp_hist':ptp_hist,'bounce':bounce,'util':util,'income_ratio':income_ratio,'contact':contact.astype(int)})
idx=rng.permutation(m); te=idx[:m//5]; tr=idx[m//5:]
Xv=X.values; mu,sd=Xv[tr].mean(0),Xv[tr].std(0)
Z=(Xv-mu)/sd; Z=np.c_[np.ones(m),Z]
w=np.zeros(Z.shape[1])
for _ in range(800):
    pr=1/(1+np.exp(-Z[tr]@w)); w-=0.15*(Z[tr].T@(pr-y[tr])/len(tr)+0.001*w)
pred=1/(1+np.exp(-Z[te]@w)); yte=pd.Series(y[te])
def auc(yy,pp):
    o=np.argsort(pp); ranks=np.empty(len(pp)); ranks[o]=np.arange(1,len(pp)+1)
    pos=yy.astype(bool); return (ranks[pos].sum()-pos.sum()*(pos.sum()+1)/2)/(pos.sum()*(~pos).sum())
order=np.argsort(-pred); top=order[:len(order)//5]
print(f"\nSELF-CURE AUC {auc(yte.values,pred):.3f} base cure {yte.mean():.3f}")
print(f"Top quintile cure {yte.iloc[top].mean():.3f} captures {yte.iloc[top].sum()/yte.sum():.3f} of cures")
print(f"Bottom quintile cure {yte.iloc[order[-len(order)//5:]].mean():.3f}")

# 3) Voice-agent vs SMS experiment, stratified by bucket
k=30000
treat=rng.random(k)<.5
early=rng.random(k)<.62
base=np.where(early,.34,.13)
lift=np.where(early,.045,.012)
cure2=rng.random(k)<base+treat*lift
esc=rng.random(k)<0.018-treat*0.004
ptp=rng.random(k)<np.where(early,.46,.22)+treat*np.where(early,.07,.02)
for name,mask in [('overall',np.ones(k,bool)),('early',early),('late',~early)]:
    a=cure2[mask&treat].mean(); b=cure2[mask&~treat].mean()
    se=np.sqrt(a*(1-a)/(mask&treat).sum()+b*(1-b)/(mask&~treat).sum())
    print(f"{name}: cure voice {a:.3f} vs sms {b:.3f} diff {a-b:+.3f} z={(a-b)/se:.2f}")
print(f"PTP voice {ptp[treat].mean():.3f} vs sms {ptp[~treat].mean():.3f}; escalation {esc[treat].mean():.3f} vs {esc[~treat].mean():.3f}")
