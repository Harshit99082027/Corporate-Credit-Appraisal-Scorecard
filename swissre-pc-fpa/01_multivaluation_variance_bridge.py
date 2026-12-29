"""
P&C Plan versus Projection Multi-Valuation Variance Bridge
Simulated data only; fixed seed; standard library only.
"""
import random
random.seed(140143)
markets=["Japan","Australia","China","India","Korea","Singapore"]
# Simulated valuation views only; no production IFRS claim
views={"nominal":0.0,"economic":0.0,"ifrs_view":0.0}; plan={k:0.0 for k in views}; drivers={"premium":0.0,"claims":0.0,"expenses":0.0,"investment":0.0}
for m in markets:
    prem=random.uniform(220,680); claims=prem*random.uniform(0.58,0.74); exp=prem*random.uniform(0.22,0.30); inv=prem*random.uniform(0.03,0.06)
    p_prem,p_claims,p_exp,p_inv=prem*0.96,prem*0.64,prem*0.26,prem*0.04
    drivers["premium"]+=prem-p_prem; drivers["claims"]-=claims-p_claims; drivers["expenses"]-=exp-p_exp; drivers["investment"]+=inv-p_inv
    base=prem-claims-exp+inv; pbase=p_prem-p_claims-p_exp+p_inv
    for k,f in [("nominal",1.0),("economic",1.12),("ifrs_view",0.94)]:
        views[k]+=base*f; plan[k]+=pbase*f
for k in views: print(k, f"plan={plan[k]:.1f}", f"projection={views[k]:.1f}", f"variance_pct={(views[k]/plan[k]-1)*100:.2f}%")
for k,v in drivers.items(): print("driver",k,f"{v:.1f}")
print(f"markets={len(markets)}")
