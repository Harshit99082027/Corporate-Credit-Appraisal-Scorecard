import random, json, statistics
random.seed(42)
# Simulated card accounts: risk score, utilisation, spend, margin, loss, line options
accts=[]
for i in range(6000):
    risk=random.betavariate(1.5,8)  # PD proxy
    spend=random.lognormvariate(9.5,0.7)  # annual spend INR
    util=min(0.98,max(0.02,random.betavariate(2,3)+risk*0.2))
    line=spend*random.uniform(0.8,1.6)
    accts.append(dict(risk=risk,spend=spend,util=util,line=line))
def profit(a,line_mult):
    # spend elasticity to line, interchange+interest margin, expected loss on exposure, capital cost
    spend=a["spend"]*(line_mult**0.18)
    exposure=a["line"]*line_mult*max(a["util"],0.15)
    margin=spend*0.038 + exposure*0.14*0.45  # interchange + revolving interest share
    loss=a["risk"]*0.60*exposure  # PD*LGD*EAD scaled
    capital=exposure*0.012
    return margin-loss-capital
bands=[(0,0.08),(0.08,0.16),(0.16,0.28),(0.28,1)]
opts=[0.7,0.85,1.0,1.15,1.3]
res={}
for lo,hi in bands:
    seg=[a for a in accts if lo<=a["risk"]<hi]
    vals={str(m):round(statistics.mean(profit(a,m) for a in seg),1) for m in opts}
    best=max(vals,key=vals.get)
    res[f"{lo}-{hi}"]={"n":len(seg),"avg_profit_by_line_mult":vals,"best_mult":float(best),
      "gain_vs_flat_pct":round((vals[best]/vals["1.0"]-1)*100,2) if vals["1.0"]>0 else None}
flat=sum(profit(a,1.0) for a in accts)
# optimal per band applied
def best_mult(r):
    for lo,hi in bands:
        if lo<=r<hi: return res[f"{lo}-{hi}"]["best_mult"]
opt=sum(profit(a,best_mult(a["risk"])) for a in accts)
high=[a for a in accts if a["risk"]>=0.28]
summary={"n_accounts":len(accts),"bands":res,"portfolio_profit_flat_inr":round(flat),
 "portfolio_profit_band_optimal_inr":round(opt),"uplift_pct":round((opt/flat-1)*100,2),
 "high_risk_share_pct":round(len(high)/len(accts)*100,2),
 "high_risk_line_cut_profit_change_pct":round((statistics.mean(profit(a,0.7) for a in high)/statistics.mean(profit(a,1.0) for a in high)-1)*100,2) if statistics.mean(profit(a,1.0) for a in high)!=0 else None}
print(json.dumps(summary,indent=2))
open("summary.json","w").write(json.dumps(summary,indent=2))
