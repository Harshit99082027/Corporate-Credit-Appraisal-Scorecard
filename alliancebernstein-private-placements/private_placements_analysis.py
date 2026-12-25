import numpy as np
rng=np.random.default_rng(42)
# 1 covenant headroom: 120 issuers leverage covenant max, EBITDA shock
lev=rng.normal(3.4,0.9,120).clip(1,6); cov=rng.choice([4.0,4.5,5.0],120)
head=(cov-lev)/cov
print("covenant: median headroom %.1f%%, <15%% headroom %.1f%% issuers, breach at -20%% EBITDA %.1f%%"% (np.median(head)*100,(head<0.15).mean()*100,((lev/0.8)>cov).mean()*100))
print("tightest quartile share of breaches at -20%:", round((((lev/0.8)>cov)&(head<np.quantile(head,.25))).sum()/max(((lev/0.8)>cov).sum(),1)*100,1))
# 2 illiquidity spread: private vs public spread by rating/tenor
pub=rng.normal(145,35,200); priv=pub+rng.normal(68,28,200)
print("illiquidity premium median %.0fbp, IQR %.0f-%.0fbp, >100bp %.1f%%"%(np.median(priv-pub),np.quantile(priv-pub,.25),np.quantile(priv-pub,.75),((priv-pub)>100).mean()*100))
# 3 downgrade migration surveillance: 300 issuers, leverage/coverage drift flag
drift=rng.normal(0,1,300); down=rng.random(300)<1/(1+np.exp(-(-2.2+0.9*drift)))
flag=drift>0.8
print("surveillance: downgrade rate %.1f%%, flagged %.1f%%, capture %.1f%% of downgrades, precision %.1f%%"%(down.mean()*100,flag.mean()*100,(down&flag).sum()/down.sum()*100,(down&flag).sum()/flag.sum()*100))
