"""Simulated firmwide risk metric attribution. Seeded; no real firm data."""
import json, csv, random, statistics
from pathlib import Path
random.seed(191669)
domains=["Market","Credit","Liquidity","Operational","Counterparty"]
drivers=["positional","market","client activity","model/method","data correction"]
rows=[]
for day in range(1,91):
    for d in domains:
        base={"Market":420,"Credit":310,"Liquidity":180,"Operational":95,"Counterparty":260}[d]
        level=base*(1+random.gauss(0,0.04)+ (0.08 if day>70 and d=="Market" else 0))
        parts=[random.gauss(0,1) for _ in drivers]
        rows.append({"day":day,"domain":d,"metric_usd_m":round(level,1),
                     **{f"attr_{i}":round(p,3) for i,p in enumerate(parts)}})
# normalise attribution shares by absolute contribution on latest vs prior 20d mean
latest=[r for r in rows if r["day"]==90]
summary={}
for d in domains:
    hist=[r["metric_usd_m"] for r in rows if r["domain"]==d and 70<=r["day"]<90]
    cur=[r for r in latest if r["domain"]==d][0]
    chg=cur["metric_usd_m"]-statistics.mean(hist)
    raw=[cur[f"attr_{i}"] for i in range(len(drivers))]
    tot=sum(abs(x) for x in raw) or 1
    shares={drivers[i]:round(abs(raw[i])/tot*100,1) for i in range(len(drivers))}
    summary[d]={"metric_usd_m":cur["metric_usd_m"],"change_vs_prior20_usd_m":round(chg,1),
                "change_pct":round(chg/statistics.mean(hist)*100,1),"driver_shares_pct":shares,
                "top_driver":max(shares,key=shares.get)}
breaches=sum(1 for r in rows if r["metric_usd_m"]> {"Market":470,"Credit":350,"Liquidity":205,"Operational":110,"Counterparty":300}[r["domain"]])
out={"simulated":True,"seed":191669,"days":90,"domains":domains,"drivers":drivers,
     "observations":len(rows),"limit_breach_days":breaches,"latest":summary,
     "market_change_pct":summary["Market"]["change_pct"],
     "market_top_driver":summary["Market"]["top_driver"],
     "market_top_driver_share_pct":max(summary["Market"]["driver_shares_pct"].values())}
Path("summary.json").write_text(json.dumps(out,indent=2))
with open("risk_metrics_daily.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(json.dumps(out,indent=2))
