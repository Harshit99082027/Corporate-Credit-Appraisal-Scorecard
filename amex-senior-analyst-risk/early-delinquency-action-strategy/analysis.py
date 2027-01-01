import random, json, statistics
random.seed(43)
# Simulated early delinquency (1-30 DPD) accounts, treatments with cost and cure lift by segment
segs={"low_balance_recent_payer":{"n":0,"cure_base":0.72,"bal":18000},
 "high_util_stressed":{"n":0,"cure_base":0.38,"bal":95000},
 "first_time_missed":{"n":0,"cure_base":0.61,"bal":42000},
 "repeat_delinquent":{"n":0,"cure_base":0.29,"bal":68000}}
treatments={"digital_nudge":{"cost":12,"lift":0.03},"agent_call":{"cost":180,"lift":0.09},
 "payment_plan_offer":{"cost":320,"lift":0.14},"line_freeze_plus_call":{"cost":210,"lift":0.11}}
accts=[]
for i in range(5000):
    s=random.choices(list(segs),weights=[0.34,0.22,0.26,0.18])[0]
    bal=max(2000,random.gauss(segs[s]["bal"],segs[s]["bal"]*0.35))
    accts.append((s,bal))
    segs[s]["n"]+=1
LGD=0.72; roll_to_loss=0.42  # uncured early delinq -> eventual loss prob
res={}
for s,meta in segs.items():
    seg=[b for ss,b in accts if ss==s]
    avg_bal=statistics.mean(seg)
    rows={}
    for t,tm in treatments.items():
        # lift decays for repeat / stressed for nudge, plan works better stressed
        lift=tm["lift"]
        if s=="repeat_delinquent" and t=="digital_nudge": lift=0.01
        if s=="high_util_stressed" and t=="payment_plan_offer": lift=0.18
        if s=="low_balance_recent_payer" and t!="digital_nudge": lift*=0.5
        avoided=lift*avg_bal*LGD*roll_to_loss
        rows[t]={"cost_inr":tm["cost"],"cure_lift_pp":round(lift*100,1),
          "avoided_loss_per_acct_inr":round(avoided,1),"net_value_per_acct_inr":round(avoided-tm["cost"],1)}
    best=max(rows,key=lambda k:rows[k]["net_value_per_acct_inr"])
    res[s]={"n":len(seg),"avg_balance_inr":round(avg_bal),"base_cure_pct":meta["cure_base"]*100,
      "treatments":rows,"best_treatment":best,"best_net_per_acct_inr":rows[best]["net_value_per_acct_inr"]}
# strategy value: best per segment vs agent_call for all
best_total=sum(res[s]["best_net_per_acct_inr"]*res[s]["n"] for s in res)
call_total=sum(res[s]["treatments"]["agent_call"]["net_value_per_acct_inr"]*res[s]["n"] for s in res)
summary={"n_accounts":len(accts),"segments":res,"segmented_net_value_inr":round(best_total),
 "call_all_net_value_inr":round(call_total),"uplift_vs_call_all_inr":round(best_total-call_total),
 "uplift_pct":round((best_total/call_total-1)*100,2) if call_total>0 else None}
print(json.dumps(summary,indent=2))
open("summary.json","w").write(json.dumps(summary,indent=2))
