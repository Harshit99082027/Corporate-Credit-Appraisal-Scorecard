"""Simulated operational loss and KRI breach monitor. Fixed seed."""
import json, random
from pathlib import Path
from collections import defaultdict
random.seed(26018)
kris=["manual overrides","reconciliation breaks","access exceptions","vendor SLA misses","complaint spikes"]
rows=[]
for unit in range(8):
    stress=random.uniform(0.7,1.4)
    prev_reds=0
    for month in range(36):
        reds={}
        for k in kris:
            base={"manual overrides":0.16,"reconciliation breaks":0.20,"access exceptions":0.12,"vendor SLA misses":0.14,"complaint spikes":0.15}[k]
            reds[k]=random.random()<min(0.6,base*stress)
        n_red=sum(reds.values())
        p_loss=min(0.85,0.05+0.11*n_red+0.05*prev_reds)
        loss=random.random()<p_loss
        severity=round(random.lognormvariate(10.2,0.9)) if loss else 0  # INR
        rows.append(dict(unit=unit,month=month,reds=reds,n_red=n_red,prev_reds=prev_reds,loss=loss,severity=severity))
        prev_reds=n_red
def loss_rate(rs): return round(100*sum(r["loss"] for r in rs)/len(rs),2) if rs else 0
no_red=[r for r in rows if r["n_red"]==0]
any_red=[r for r in rows if r["n_red"]>=1]
two_plus=[r for r in rows if r["n_red"]>=2]
kri_stats={}
for k in kris:
    red=[r for r in rows if r["reds"][k]]; notred=[r for r in rows if not r["reds"][k]]
    kri_stats[k]=dict(red_months=len(red),loss_rate_when_red_pct=loss_rate(red),loss_rate_when_not_red_pct=loss_rate(notred))
strongest=max(kri_stats,key=lambda k:kri_stats[k]["loss_rate_when_red_pct"])
total_loss=sum(r["severity"] for r in rows)
loss_in_two_plus=sum(r["severity"] for r in two_plus)
summary=dict(simulated=True,unit_months=len(rows),loss_events=sum(r["loss"] for r in rows),
 total_loss_inr=total_loss,total_loss_lakh=round(total_loss/100000,2),
 loss_rate_no_red_pct=loss_rate(no_red),loss_rate_any_red_pct=loss_rate(any_red),
 loss_rate_two_plus_red_pct=loss_rate(two_plus),
 two_plus_red_months=len(two_plus),
 share_of_loss_in_two_plus_red_pct=round(100*loss_in_two_plus/total_loss,2) if total_loss else 0,
 kri_stats=kri_stats,strongest_kri=strongest)
Path(__file__).with_name("summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
