import random, json, statistics
random.seed(44)
# Simulated applicants at onboarding: credit PD, fraud prob, expected annual profit if good, loss if bad/fraud
apps=[]
for i in range(12000):
    pd=random.betavariate(1.8,6)
    fraud=min(0.6,random.betavariate(1.2,18)*(1+pd*2))
    spend=random.lognormvariate(9.6,0.65)
    apps.append(dict(pd=pd,fraud=fraud,spend=spend))
def ev(a):
    profit=a["spend"]*0.024+1800  # interchange + fees net of servicing, INR/yr
    credit_loss=a["pd"]*0.55*a["spend"]*0.35
    fraud_loss=a["fraud"]*0.9*a["spend"]*0.22
    return profit-credit_loss-fraud_loss
for a in apps: a["ev"]=ev(a)
# policies: approve by pd cutoff only, fraud cutoff only, joint EV>0, joint EV with review band
def policy(name,fn):
    approved=[a for a in apps if fn(a)]
    return {"policy":name,"approval_rate_pct":round(len(approved)/len(apps)*100,2),
      "total_ev_inr":round(sum(a["ev"] for a in approved)),
      "avg_ev_approved_inr":round(statistics.mean(a["ev"] for a in approved),1) if approved else 0,
      "bad_rate_proxy_pct":round(statistics.mean(a["pd"]+a["fraud"] for a in approved)*100,2) if approved else 0,
      "good_declined":sum(1 for a in apps if not fn(a) and a["ev"]>3000)}
policies=[
 policy("pd_cutoff_0.20",lambda a:a["pd"]<=0.20),
 policy("pd_cutoff_0.30",lambda a:a["pd"]<=0.30),
 policy("joint_pd_0.25_fraud_0.08",lambda a:a["pd"]<=0.25 and a["fraud"]<=0.08),
 policy("ev_positive",lambda a:a["ev"]>0),
 policy("ev_positive_fraud_cap_0.12",lambda a:a["ev"]>0 and a["fraud"]<=0.12),
]
# marginal band: pd 0.20-0.30 but low fraud
band=[a for a in apps if 0.20<a["pd"]<=0.30 and a["fraud"]<=0.05]
summary={"n_applicants":len(apps),"policies":policies,
 "marginal_band_n":len(band),"marginal_band_avg_ev_inr":round(statistics.mean(a["ev"] for a in band),1) if band else 0,
 "marginal_band_positive_ev_share_pct":round(sum(1 for a in band if a["ev"]>0)/len(band)*100,2) if band else 0,
 "fraud_only_declines_ev_positive":sum(1 for a in apps if a["fraud"]>0.08 and a["ev"]>0)}
print(json.dumps(summary,indent=2))
open("summary.json","w").write(json.dumps(summary,indent=2))
