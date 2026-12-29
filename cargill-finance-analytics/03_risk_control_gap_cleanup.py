"""Simulated risk and control reporting gap assessment and cleanup. Stdlib only.
No real system data; access/control records are synthetic."""
import random, statistics
random.seed(334)
rows=[]
for i in range(2400):
    sensitive=random.random()<0.18
    dormant=random.random()<(0.22 if sensitive else 0.10)
    sod_conflict=random.random()<(0.14 if sensitive else 0.04)   # segregation of duties
    no_owner=random.random()<0.09
    overdue_review=random.random()<(0.30 if dormant else 0.12)
    rows.append(dict(sensitive=sensitive,dormant=dormant,sod=sod_conflict,no_owner=no_owner,overdue=overdue_review))
def rate(rs,k): return sum(r[k] for r in rs)/len(rs)*100
sens=[r for r in rows if r["sensitive"]]; nons=[r for r in rows if not r["sensitive"]]
gaps=[r for r in rows if r["sod"] or r["no_owner"] or (r["sensitive"] and r["dormant"])]
print(f"Records=2400 sensitive={len(sens)} ({len(sens)/len(rows)*100:.1f}%)")
print(f"SoD conflict rate sensitive={rate(sens,'sod'):.1f}% vs non-sensitive={rate(nons,'sod'):.1f}%")
print(f"Dormant sensitive={sum(r['sensitive'] and r['dormant'] for r in rows)}; no owner={rate(rows,'no_owner'):.1f}%; overdue review={rate(rows,'overdue'):.1f}%")
print(f"Records with at least one priority gap={len(gaps)} ({len(gaps)/len(rows)*100:.1f}%)")
crit=[r for r in rows if r["sensitive"] and (r["sod"] or r["dormant"])]
print(f"Critical (sensitive + SoD or dormant)={len(crit)} = {len(crit)/len(gaps)*100:.1f}% of all gaps; clearing critical first removes highest-risk {len(crit)/len(rows)*100:.1f}% of records")
# Cleanup sequencing: wave 1 critical, wave 2 remaining gaps
print(f"Wave 1 critical={len(crit)}, wave 2 remaining gaps={len(gaps)-len(crit)}; overdue among critical={rate(crit,'overdue'):.1f}% vs overall {rate(rows,'overdue'):.1f}%")
