"""Private share-backed lending collateral haircut and LTV stress monitor (simulated).
No real borrowers, collateral or bank data. Deterministic seed."""
import json, numpy as np, pandas as pd
rng=np.random.default_rng(461207)
n=48
types=rng.choice(["Private company shares","Listed securities","Real estate"],n,p=[.46,.33,.21])
loan=np.round(rng.lognormal(np.log(18),0.55,n),2)  # USD m
# origination collateral set so opening LTV 35-60%
open_ltv=rng.uniform(.35,.60,n)
haircut=np.where(types=="Private company shares",rng.uniform(.35,.55,n),
        np.where(types=="Listed securities",rng.uniform(.15,.30,n),rng.uniform(.25,.40,n)))
conc=rng.uniform(.15,.95,n)  # largest single-name share of collateral
liq_add=np.where(conc>0.7,0.10,np.where(conc>0.5,0.05,0.0))
eff_haircut=np.minimum(haircut+liq_add,0.70)
collateral=loan/(open_ltv*(1-eff_haircut))  # gross collateral sized so haircut-adjusted LTV = opening LTV
adj_coll=collateral*(1-eff_haircut); ltv=loan/adj_coll
# stress shocks by collateral type
shocks={"Base":np.zeros(n),
 "Adverse":np.where(types=="Private company shares",-0.25,np.where(types=="Listed securities",-0.18,-0.12)),
 "Severe":np.where(types=="Private company shares",-0.45,np.where(types=="Listed securities",-0.32,-0.25))}
rows=[]
for name,sh in shocks.items():
    stressed=adj_coll*(1+sh); s_ltv=loan/stressed
    breach=s_ltv>0.75; topup=np.maximum(loan/0.75-stressed,0)
    rows.append(dict(scenario=name,breaches=int(breach.sum()),breach_loan_usd_m=round(float(loan[breach].sum()),1),
                     topup_usd_m=round(float(topup.sum()),1),median_ltv_pct=round(float(np.median(s_ltv)*100),1),
                     max_ltv_pct=round(float(s_ltv.max()*100),1)))
scen=pd.DataFrame(rows)
df=pd.DataFrame(dict(loan_id=[f"SL-{i+1:03d}" for i in range(n)],collateral_type=types,loan_usd_m=loan,
 collateral_usd_m=np.round(collateral,2),haircut_pct=np.round(eff_haircut*100,1),
 concentration_pct=np.round(conc*100,1),adj_collateral_usd_m=np.round(adj_coll,2),ltv_pct=np.round(ltv*100,1),
 severe_ltv_pct=np.round(loan/(adj_coll*(1+shocks["Severe"]))*100,1)))
df["watchlist"]=np.where(df.severe_ltv_pct>75,"Margin-call risk",np.where(df.ltv_pct>65,"Watch","Pass"))
df.to_csv("loan_collateral_stress.csv",index=False); scen.to_csv("scenario_summary.csv",index=False)
priv=df[df.collateral_type=="Private company shares"]
summary=dict(loans=n,total_loan_usd_m=round(float(loan.sum()),1),
 private_share_loans=int(len(priv)),private_share_loan_usd_m=round(float(priv.loan_usd_m.sum()),1),
 median_ltv_pct=round(float(np.median(ltv)*100),1),
 loans_above_65_ltv=int((ltv>0.65).sum()),
 concentrated_above_70pct=int((conc>0.7).sum()),
 scenarios=rows,
 severe_private_breaches=int(((df.severe_ltv_pct>75)&(df.collateral_type=="Private company shares")).sum()))
json.dump(summary,open("summary.json","w"),indent=2); print(json.dumps(summary,indent=2))
