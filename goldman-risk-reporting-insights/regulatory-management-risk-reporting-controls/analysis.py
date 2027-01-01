"""Simulated regulatory/management reporting controls monitor. Seeded."""
import json, csv, random
from pathlib import Path
random.seed(20270101)
freqs=[("daily",90),("weekly",13),("monthly",3),("quarterly",1),("annual",1)]
reports=[]
for i in range(1,43):
    freq=freqs[i%len(freqs)][0] if i>5 else freqs[i-1][0]
    reports.append({"report_id":f"R{i:02d}","frequency":freq,
                    "domain":["Market","Credit","Liquidity","Operational","Firmwide"][i%5],
                    "owner_team":f"Team-{1+i%6}","criticality":["high","medium","low"][i%3]})
checks=[]
for r in reports:
    n={"daily":90,"weekly":13,"monthly":3,"quarterly":1,"annual":1}[r["frequency"]]
    for k in range(n):
        completeness=round(min(100,random.gauss(99.2,0.7)),2)
        timeliness=round(min(100,random.gauss(98.8,1.0)),2)
        breaks=max(0,int(random.gauss(1.2,1.4)))
        checks.append({**r,"cycle":k+1,"completeness_pct":completeness,
                       "timeliness_pct":timeliness,"open_breaks":breaks,
                       "ready": completeness>=98 and timeliness>=97 and breaks<=3})
not_ready=[c for c in checks if not c["ready"]]
high_not_ready=[c for c in not_ready if c["criticality"]=="high"]
by_freq={}
for f,_ in freqs:
    sub=[c for c in checks if c["frequency"]==f]
    by_freq[f]={"cycles":len(sub),"ready_pct":round(100*sum(c["ready"] for c in sub)/len(sub),1) if sub else None}
out={"simulated":True,"seed":20270101,"reports":len(reports),"submission_cycles":len(checks),
     "ready_cycles":sum(c["ready"] for c in checks),
     "ready_pct":round(100*sum(c["ready"] for c in checks)/len(checks),1),
     "not_ready_cycles":len(not_ready),"high_criticality_not_ready":len(high_not_ready),
     "total_open_breaks":sum(c["open_breaks"] for c in checks),"by_frequency":by_freq,
     "worst_frequency":min(by_freq,key=lambda f:by_freq[f]["ready_pct"])}
Path("summary.json").write_text(json.dumps(out,indent=2))
with open("reporting_controls.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(checks[0])); w.writeheader(); w.writerows(checks)
print(json.dumps(out,indent=2))
