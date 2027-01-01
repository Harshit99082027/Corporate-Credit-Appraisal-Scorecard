"""Simulated client/market activity concentration analyser. Seeded.
Builds a BI-ready tidy table (Power BI star-schema style) from messy multi-source extracts."""
import json, csv, random, statistics
from pathlib import Path
random.seed(420191669)
clients=[f"Client-{i:03d}" for i in range(1,121)]
sectors=["Rates","Equities","Credit","FX","Commodities","Prime"]
rows=[]; dirty=0
for c in clients:
    for s in sectors:
        if random.random()<0.45: continue
        exposure=round(random.lognormvariate(3.2,0.9),1)  # USD m simulated
        activity=round(exposure*random.uniform(0.4,2.2),1)
        # inject data-quality issues to be cleaned
        issue=""
        if random.random()<0.03: issue="missing_sector"; dirty+=1
        elif random.random()<0.02: issue="duplicate_extract"; dirty+=1
        elif random.random()<0.02: issue="stale_feed"; dirty+=1
        rows.append({"client":c,"sector":s,"exposure_usd_m":exposure,
                     "activity_usd_m":activity,"source_issue":issue})
clean=[r for r in rows if not r["source_issue"]]
total=sum(r["exposure_usd_m"] for r in clean)
by_client={}
for r in clean: by_client[r["client"]]=by_client.get(r["client"],0)+r["exposure_usd_m"]
ranked=sorted(by_client.values(),reverse=True)
top10=sum(ranked[:10]); top20=sum(ranked[:20])
hhi=sum((v/total*100)**2 for v in by_client.values())
by_sector={}
for r in clean: by_sector[r["sector"]]=by_sector.get(r["sector"],0)+r["exposure_usd_m"]
out={"simulated":True,"seed":420191669,"raw_rows":len(rows),"clean_rows":len(clean),
     "data_quality_exceptions":dirty,"clients":len(by_client),"sectors":len(by_sector),
     "total_exposure_usd_m":round(total,1),
     "top10_client_share_pct":round(top10/total*100,1),
     "top20_client_share_pct":round(top20/total*100,1),
     "client_hhi":round(hhi),
     "largest_sector":max(by_sector,key=by_sector.get),
     "largest_sector_share_pct":round(max(by_sector.values())/total*100,1),
     "sector_shares_pct":{k:round(v/total*100,1) for k,v in sorted(by_sector.items())}}
Path("summary.json").write_text(json.dumps(out,indent=2))
with open("bi_ready_risk_insights.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(clean[0])); w.writeheader(); w.writerows(clean)
print(json.dumps(out,indent=2))
