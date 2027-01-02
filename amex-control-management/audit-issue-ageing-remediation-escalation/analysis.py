"""Simulated audit issue ageing and remediation escalation. Fixed seed."""
import json, random
from pathlib import Path
from collections import Counter, defaultdict
random.seed(18572)
teams=["payments ops","card onboarding","access mgmt","finance reporting","vendor mgmt","data ops"]
issues=[]
for i in range(360):
    sev=random.choices(["high","medium","low"],weights=[0.25,0.45,0.30])[0]
    team=teams[i%6]
    opened=random.randint(0,330)
    sla={"high":60,"medium":90,"low":120}[sev]
    due=opened+sla
    # closure time: lognormal-ish via expovariate, slower for high severity / repeat
    repeat=random.random()<0.22
    mean_close={"high":95,"medium":75,"low":55}[sev]*(1.35 if repeat else 1.0)
    close_after=int(random.expovariate(1/mean_close))+10
    closed_day=opened+close_after
    open_at_snapshot=closed_day>365
    overdue_days=max(0,365-due) if open_at_snapshot else 0
    issues.append(dict(sev=sev,team=team,repeat=repeat,open=open_at_snapshot,overdue=overdue_days,closed_late=(not open_at_snapshot and closed_day>due)))
open_issues=[x for x in issues if x["open"]]
overdue=[x for x in open_issues if x["overdue"]>0]
buckets=Counter("1-30" if x["overdue"]<=30 else "31-90" if x["overdue"]<=90 else "over 90" for x in overdue)
high_open=[x for x in open_issues if x["sev"]=="high"]
high_overdue=[x for x in overdue if x["sev"]=="high"]
team_overdue=defaultdict(int)
for x in high_overdue: team_overdue[x["team"]]+=1
worst_team=max(team_overdue,key=team_overdue.get) if team_overdue else None
repeat_rate=round(100*sum(x["repeat"] for x in issues)/len(issues),2)
repeat_overdue_share=round(100*sum(x["repeat"] for x in overdue)/len(overdue),2) if overdue else 0
# escalation scenario on high-severity overdue over 30 days
escalated=[x for x in high_overdue if x["overdue"]>30]
assumed_closed=int(round(0.55*len(escalated)))
summary=dict(simulated=True,issues=360,open_at_snapshot=len(open_issues),overdue_open=len(overdue),
 overdue_share_of_open_pct=round(100*len(overdue)/len(open_issues),2) if open_issues else 0,
 ageing_buckets=dict(buckets),high_severity_open=len(high_open),high_severity_overdue=len(high_overdue),
 high_overdue_share_of_overdue_pct=round(100*len(high_overdue)/len(overdue),2) if overdue else 0,
 worst_team_high_overdue=worst_team,worst_team_high_overdue_count=team_overdue.get(worst_team,0),
 repeat_finding_rate_pct=repeat_rate,repeat_share_of_overdue_pct=repeat_overdue_share,
 escalated_high_over_30d=len(escalated),assumed_closed_after_escalation=assumed_closed,
 overdue_after_escalation=len(overdue)-assumed_closed)
Path(__file__).with_name("summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
