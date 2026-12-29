"""
APAC Market Unit KPI and Combined Ratio Driver Analysis
Simulated data only; fixed seed; standard library only.
"""
import random
random.seed(2027)
units=[]
for i in range(18):
    prem=random.uniform(80,520); loss=random.gauss(0.66,0.07); exp=random.gauss(0.27,0.035)
    units.append((f"MU{i+1:02d}",prem,loss,exp,loss+exp))
wcr=sum(u[1]*u[4] for u in units)/sum(u[1] for u in units)
above=[u for u in units if u[4]>1.0]
print(f"market_units={len(units)} premium_usdm={sum(u[1] for u in units):.0f} weighted_combined_ratio={wcr*100:.1f}% units_above_100={len(above)}")
worst=max(units,key=lambda u:u[4]); best=min(units,key=lambda u:u[4])
print(f"worst={worst[0]} CR={worst[4]*100:.1f}% loss={worst[2]*100:.1f}% expense={worst[3]*100:.1f}%")
print(f"best={best[0]} CR={best[4]*100:.1f}%")
# 2pp loss ratio improvement on above-100 units
print(f"uw_gain_2pp_loss_on_above100_usdm={sum(u[1] for u in above)*0.02:.1f}")
