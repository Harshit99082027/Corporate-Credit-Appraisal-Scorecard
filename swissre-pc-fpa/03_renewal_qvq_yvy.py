"""
Renewal Portfolio and Quarter Movement Commentary Pack
Simulated data only; fixed seed; standard library only.
"""
import random
random.seed(99)
treaties=640; renewed=0; prem_before=prem_after=0.0; price_changes=[]
for i in range(treaties):
    prem=random.lognormvariate(5.6,0.9); prem_before+=prem
    if random.random()<0.87:
        renewed+=1; pc=random.gauss(0.034,0.05); price_changes.append(pc); prem_after+=prem*(1+pc)
print(f"treaties={treaties} renewal_rate={renewed/treaties*100:.1f}% premium_retention={prem_after/prem_before*100:.1f}% avg_price_change={sum(price_changes)/len(price_changes)*100:.1f}%")
# simulated quarter path for commentary thresholds
q=[100,104.2,101.7,108.9]
print("qoq_pct=", [round((q[i]/q[i-1]-1)*100,1) for i in range(1,4)], f"yoy_pct={(q[-1]/q[0]-1)*100:.1f}%")
print(f"lost_treaties={treaties-renewed}")
