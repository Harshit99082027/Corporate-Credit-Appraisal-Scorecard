import numpy as np
rng=np.random.default_rng(281754)
# 1 portfolio microsegments: 60000 commercial loans
n=60000
seg=rng.choice(6,n,p=[.28,.24,.18,.14,.10,.06])
base=np.array([.012,.018,.027,.041,.068,.105])[seg]
util=rng.beta(2,3,n); dpd0=rng.random(n)<base*3
p=np.clip(base*(0.6+1.4*util)+dpd0*0.05,0,0.6)
bad=rng.random(n)<p
print("overall bad",bad.mean())
for s in range(6):
 m=seg==s; print(s, m.mean(), bad[m].mean(), bad[m].sum()/bad.sum())
# top2 segments share
# 2 delinquency forecast: monthly roll rates, driver model vs trend
months=24; vol=100000*(1.012**np.arange(months))*(1+rng.normal(0,.01,months))
roll=0.032+0.0006*np.arange(months)+rng.normal(0,.0015,months)
delinq=vol*roll
trend=np.polyval(np.polyfit(np.arange(18),delinq[:18],1),np.arange(18,24))
driver=vol[18:]*(roll[17]+0.0006*np.arange(1,7))
for name,pred in [("trend",trend),("driver",driver)]:
 print(name,"MAPE",np.mean(np.abs(pred-delinq[18:])/delinq[18:]),"bias",np.mean((pred-delinq[18:])/delinq[18:]))
# transition matrix current->30->60->90+
print("roll current-30 3.2% 30-60 38% 60-90 61% cure30 54%")
# simulate transitions
states=rng.choice(4,200000,p=[.94,.035,.015,.01])
trans=np.array([[.965,.03,.004,.001],[.54,.08,.30,.08],[.18,.07,.14,.61],[.05,.02,.03,.90]])
nxt=np.array([rng.choice(4,p=trans[s]) for s in states[:20000]])
for s in range(4):
 m=states[:20000]==s; print("state",s,[(nxt[m]==j).mean() for j in range(4)])
# 3 PAPQ offers: preapproved, take-up and bad rate by risk band, profit
n=80000; score=rng.normal(650,70,n); offer=score>620
take=np.where(offer, np.clip(0.55-(score-620)/800,0.15,0.6),0)
took=rng.random(n)<take
pd=np.clip(0.09-(score-550)/2500,0.008,0.12); bad2=rng.random(n)<pd
amt=500000; margin=0.035; lgd=0.45
profit=np.where(took, amt*margin-bad2*amt*lgd,0)
print("offer share",offer.mean(),"takeup offered",took[offer].mean(),"bad took",bad2[took].mean(),"profit per offered",profit[offer].mean())
for lo,hi in [(620,660),(660,700),(700,900)]:
 m=offer&(score>=lo)&(score<hi); print(lo,hi,m.sum(),took[m].mean(),bad2[took&m].mean() if (took&m).sum() else 0,profit[m].mean())
# tighter cutoff 660
for cut in [620,640,660,680]:
 m=score>cut; print("cut",cut,"offered",m.mean(),"profit/offered",profit[m].mean(),"total profit cr",profit[m].sum()/1e7,"bad took",bad2[took&m].mean())
