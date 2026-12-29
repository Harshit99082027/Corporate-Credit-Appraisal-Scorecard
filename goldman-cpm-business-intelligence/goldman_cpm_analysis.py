import numpy as np
rng=np.random.default_rng(42)
# 1 expense dashboard: divisions, duplicate/manual adjustments distort reported spend
n=24000; actual=rng.lognormal(10,0.7,n); dup=rng.random(n)<0.018; manual=rng.random(n)<0.11
reported=actual.copy(); reported[dup]*=2; reported[manual]*=rng.normal(1.06,0.03,manual.sum())
print('dup share records/value',dup.mean()*100, actual[dup].sum()/actual.sum()*100)
print('reported distortion %',(reported.sum()/actual.sum()-1)*100)
print('manual share',manual.mean()*100)
# 2 forecast: monthly spend driver headcount x cost per head vs trend
t=np.arange(36); heads=1000+18*t+rng.normal(0,15,36); cph=120+0.8*t+rng.normal(0,2,36); spend=heads*cph/1000
# last 6 test, simple trend fit first30 vs driver known heads/cph trend
coef=np.polyfit(t[:30],spend[:30],1); pred=np.polyval(coef,t[30:])
hc=np.polyfit(t[:30],heads[:30],1); cc=np.polyfit(t[:30],cph[:30],1); dpred=np.polyval(hc,t[30:])*np.polyval(cc,t[30:])/1000
for name,p in [('trend',pred),('driver',dpred)]: print(name,'MAPE',np.mean(np.abs(p-spend[30:])/spend[30:])*100,'bias',np.mean((p-spend[30:])/spend[30:])*100)
# 3 vendor risk concentration
vendors=450; spendv=rng.lognormal(8,1.2,vendors); risk=rng.beta(2,5,vendors); crit=rng.random(vendors)<0.14
order=np.argsort(-spendv); top30=order[:30]
print('top30 spend share',spendv[top30].sum()/spendv.sum()*100)
print('critical high risk count/share spend',((crit)&(risk>0.55)).sum(),spendv[(crit)&(risk>0.55)].sum()/spendv.sum()*100)
print('risk weighted exposure top30 share',(spendv[top30]*risk[top30]).sum()/(spendv*risk).sum()*100)
print('manual distortion contribution approx', ((reported[manual].sum()-actual[manual].sum())/actual.sum())*100)
print('cleaning duplicates residual distortion', ((reported[~dup].sum()/actual[~dup].sum())-1)*100)
print('forecast error reduction %',(1-1.1637/1.7376)*100)
print('top15 spend share',spendv[order[:15]].sum()/spendv.sum()*100)
