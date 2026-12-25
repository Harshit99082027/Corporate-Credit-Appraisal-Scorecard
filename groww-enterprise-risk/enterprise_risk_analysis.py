"""Simulated enterprise risk analytics for a fintech/NBFC-style platform.
All data is synthetic and generated with a fixed seed. Three analyses:
1) KRI breach escalation, 2) operational loss event RCA, 3) risk register heatmap concentration.
"""
import numpy as np, pandas as pd
rng=np.random.default_rng(42)

# 1 KRI: 24 KRIs, 52 weeks, thresholds amber/red
kris=[f"KRI-{i:02d}" for i in range(1,25)]
rows=[]
for i,k in enumerate(kris):
    base=rng.uniform(0.55,0.85); drift=rng.normal(0.0015,0.003)
    for w in range(52):
        v=base+drift*w+rng.normal(0,0.07)
        rows.append((k,w,v))
df=pd.DataFrame(rows,columns=["kri","week","ratio_to_limit"])
df["status"]=np.where(df.ratio_to_limit>=1,"red",np.where(df.ratio_to_limit>=0.85,"amber","green"))
red=df[df.status=="red"]; amber=df[df.status=="amber"]
# persistence: red weeks that follow amber/red previous week
df=df.sort_values(["kri","week"]); df["prev"]=df.groupby("kri").status.shift(1)
persist=((df.status=="red")&(df.prev.isin(["amber","red"]))).sum()
top_red=red.groupby("kri").size().sort_values(ascending=False)
print(f"KRI obs {len(df)} red {len(red)} ({len(red)/len(df)*100:.1f}%) amber {len(amber)} ({len(amber)/len(df)*100:.1f}%)")
print(f"red preceded by amber/red {persist} ({persist/max(len(red),1)*100:.1f}% of reds)")
print("top5 red KRIs share", round(top_red.head(5).sum()/len(red)*100,1), top_red.head(5).to_dict())
# escalation lag simulated: weeks from first amber to first red per KRI
lags=[]
for k,g in df.groupby("kri"):
    a=g[g.status.isin(["amber","red"])]; r=g[g.status=="red"]
    if len(a) and len(r): lags.append(r.week.min()-a.week.min())
print("median amber-to-red lag weeks", float(np.median(lags)), "KRIs ever red", df[df.status=='red'].kri.nunique())

# 2 Loss events RCA
n=860
cats=["Process failure","System outage","Human error","External fraud","Vendor failure","Compliance breach"]
p=np.array([.30,.16,.24,.12,.10,.08])
cat=rng.choice(cats,size=n,p=p)
sev=np.where(cat=="External fraud",rng.lognormal(12.2,0.9,n),
     np.where(cat=="System outage",rng.lognormal(11.6,0.8,n),rng.lognormal(10.8,0.9,n)))
loss=pd.DataFrame({"category":cat,"loss_inr":sev})
g=loss.groupby("category").loss_inr.agg(["count","sum","mean"]).sort_values("sum",ascending=False)
g["share_pct"]=g["sum"]/g["sum"].sum()*100
print(g.round(1).to_string())
print("total loss cr",round(loss.loss_inr.sum()/1e7,2),"top2 share",round(g.share_pct.head(2).sum(),1))
# repeat root cause within 90d simulated flag
loss["repeat"]=rng.random(n)<np.where(loss.category.isin(["Process failure","Human error"]),0.38,0.18)
print("repeat-cause share",round(loss.repeat.mean()*100,1),"repeat loss share",round(loss[loss.repeat].loss_inr.sum()/loss.loss_inr.sum()*100,1))

# 3 Risk register heatmap
m=140
domains=["Credit","Market","Operational","Compliance","Technology","Liquidity","Conduct","Third-party"]
dom=rng.choice(domains,size=m,p=[.16,.08,.20,.15,.16,.07,.08,.10])
lik=rng.integers(1,6,m); imp=rng.integers(1,6,m)
# correlate tech/compliance higher
imp=np.clip(imp+np.where(np.isin(dom,["Technology","Compliance"]),rng.integers(0,2,m),0),1,5)
reg=pd.DataFrame({"domain":dom,"likelihood":lik,"impact":imp})
reg["score"]=reg.likelihood*reg.impact
reg["band"]=pd.cut(reg.score,[0,4,9,14,25],labels=["low","medium","high","extreme"])
print(reg.band.value_counts(normalize=True).mul(100).round(1).to_dict())
hi=reg[reg.score>=15]
print("high+extreme count",len(hi),"share risks",round(len(hi)/m*100,1))
print(hi.domain.value_counts(normalize=True).mul(100).round(1).head(3).to_dict())
print("top3 domains share of high/extreme",round(hi.domain.value_counts().head(3).sum()/len(hi)*100,1))
print("score concentration top decile share",round(reg.nlargest(14,'score').score.sum()/reg.score.sum()*100,1))
