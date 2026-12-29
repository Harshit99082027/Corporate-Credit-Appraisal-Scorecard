"""Simulated regulatory report lineage and completeness validation. Stdlib only.
Synthetic capital/liquidity schedule cells; no production regulatory data."""
import random, statistics
random.seed(549801)
rows=[]
for i in range(18000):
    schedule=random.choice(["capital","liquidity","credit","market","resolution"])
    manual=random.random()<0.24
    value=random.lognormvariate(6,1.6)
    p_break=0.028 if manual else 0.007
    broke=random.random()<p_break
    kind=random.choice(["missing_source","stale_mapping","sign_error","unit_scale","late_adjustment"]) if broke else None
    # value impact fraction if break
    impact=value*random.uniform(0.05,0.9) if broke else 0
    rows.append(dict(schedule=schedule,manual=manual,value=value,broke=broke,kind=kind,impact=impact))
breaks=[r for r in rows if r["broke"]]
print(f"Report cells=18000 breaks={len(breaks)} ({len(breaks)/len(rows)*100:.2f}%)")
for label,sub in [("manual",[r for r in rows if r["manual"]]),("automated",[r for r in rows if not r["manual"]])]:
    print(f"  {label}: n={len(sub)} break rate={sum(r['broke'] for r in sub)/len(sub)*100:.2f}% share of breaks={sum(r['broke'] for r in sub)/len(breaks)*100:.1f}%")
total_val=sum(r["value"] for r in rows); impact=sum(r["impact"] for r in breaks)
print(f"Impact at risk={impact/total_val*100:.2f}% of reported value")
from collections import Counter
c=Counter(r["kind"] for r in breaks)
for k,n in c.most_common():
    imp=sum(r["impact"] for r in breaks if r["kind"]==k)
    print(f"  {k}: {n} breaks ({n/len(breaks)*100:.1f}%), {imp/impact*100:.1f}% of impact")
for s in sorted(set(r["schedule"] for r in rows)):
    sub=[r for r in rows if r["schedule"]==s]
    print(f"  schedule {s}: break rate={sum(r['broke'] for r in sub)/len(sub)*100:.2f}%")
top=sorted(breaks,key=lambda r:-r["impact"])[:50]
print(f"Top 50 breaks by impact = {sum(r['impact'] for r in top)/impact*100:.1f}% of impact at risk")
