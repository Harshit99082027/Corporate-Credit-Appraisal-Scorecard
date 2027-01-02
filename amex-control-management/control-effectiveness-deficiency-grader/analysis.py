"""Simulated control effectiveness testing. Fixed seed, no real data."""
import json, random
from pathlib import Path
random.seed(26018572)
families=["payments","onboarding","access","reconciliation","reporting"]
controls=[]
for i in range(240):
    fam=families[i%5]
    manual=random.random()<0.45
    evidence=random.uniform(0.3,1.0)
    owner_change=random.random()<0.18
    inherent=random.choice([1,2,3,3,4,5])
    p=0.04+(0.16 if manual else 0.03)+(1-evidence)*0.18+(0.10 if owner_change else 0)
    tests=[random.random()<p for _ in range(4)]
    fails=sum(tests)
    grade=("material weakness proxy" if fails>=3 and inherent>=4 else
           "significant deficiency" if fails>=2 and inherent>=3 else
           "deficiency" if fails>=1 else "effective")
    # automation scenario: manual controls, expected fails cut 40%
    exp_fails=p*4
    exp_after=exp_fails*(0.6 if manual else 1.0)
    controls.append(dict(id=i,family=fam,manual=manual,inherent=inherent,p=p,fails=fails,grade=grade,exp_fails=exp_fails,exp_after=exp_after))
total_tests=960
total_fails=sum(c["fails"] for c in controls)
from collections import Counter, defaultdict
grades=Counter(c["grade"] for c in controls)
fam_fails=defaultdict(lambda:[0,0])
for c in controls:
    fam_fails[c["family"]][0]+=c["fails"]; fam_fails[c["family"]][1]+=4
fam_rate={k:round(100*v[0]/v[1],2) for k,v in fam_fails.items()}
worst_family=max(fam_rate,key=fam_rate.get)
manual=[c for c in controls if c["manual"]]; auto=[c for c in controls if not c["manual"]]
def rate(cs): return round(100*sum(c["fails"] for c in cs)/(4*len(cs)),2)
risk_weighted=sum(c["fails"]*c["inherent"] for c in controls)
top20=sorted(controls,key=lambda c:c["fails"]*c["inherent"],reverse=True)[:20]
top20_share=round(100*sum(c["fails"]*c["inherent"] for c in top20)/risk_weighted,2) if risk_weighted else 0
exp_before=sum(c["exp_fails"] for c in controls); exp_after=sum(c["exp_after"] for c in controls)
summary=dict(simulated=True,controls=240,tests=total_tests,failed_tests=total_fails,
 overall_failure_rate_pct=round(100*total_fails/total_tests,2),
 grades=dict(grades),family_failure_rate_pct=fam_rate,worst_family=worst_family,
 manual_controls=len(manual),manual_failure_rate_pct=rate(manual),
 automated_failure_rate_pct=rate(auto),
 top20_risk_weighted_share_pct=top20_share,
 expected_failures_before=round(exp_before,1),expected_failures_after_automation=round(exp_after,1),
 expected_failure_reduction_pct=round(100*(exp_before-exp_after)/exp_before,2))
Path(__file__).with_name("summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
