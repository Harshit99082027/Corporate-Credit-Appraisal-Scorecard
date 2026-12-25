"""Navi credit risk projects - simulated data only, labelled as such.
1 Vintage roll-rate early warning
2 Credit model monitoring: PSI drift and AUC decay
3 Underwriting cut-off trade-off and loss forecasting stress
"""
import numpy as np
rng=np.random.default_rng(42)

# 1 Vintage: 12 monthly cohorts, MOB3 DPD30 rate vs eventual 12m loss rate
cohorts=12; loans=rng.integers(8000,14000,cohorts)
quality=rng.normal(0,1,cohorts)  # higher = worse underwriting month
dpd30_mob3=np.clip(0.021+0.011*quality+rng.normal(0,0.002,cohorts),0.005,None)
loss12=np.clip(0.018+0.85*dpd30_mob3+rng.normal(0,0.0025,cohorts),0.005,None)
corr=np.corrcoef(dpd30_mob3,loss12)[0,1]
worst=np.argsort(dpd30_mob3)[-3:]
share_loss=loss12[worst].sum()/loss12.sum()
print(f"VINTAGE corr MOB3 DPD30 vs 12m loss = {corr:.2f}")
print(f"VINTAGE worst 3 of 12 cohorts share of loss rate sum = {share_loss*100:.1f}%")
print(f"VINTAGE dpd30 range {dpd30_mob3.min()*100:.1f}%-{dpd30_mob3.max()*100:.1f}%, loss range {loss12.min()*100:.1f}%-{loss12.max()*100:.1f}%")

# 2 Model monitoring: score PSI by quarter + AUC decay
def psi(expected, actual):
    e=np.clip(expected,1e-4,None); a=np.clip(actual,1e-4,None)
    return float(np.sum((a-e)*np.log(a/e)))
base=np.array([.08,.12,.18,.24,.20,.12,.06])
quarters=[]
for q in range(4):
    drift=np.array([.02,.015,.005,-.01,-.01,-.01,-.01])*(q+1)*0.7
    act=base+drift; act=act/act.sum()
    quarters.append(psi(base,act))
auc=[0.812,0.798,0.771,0.743]
print("PSI by quarter", [round(x,3) for x in quarters])
print(f"AUC decay {auc[0]:.3f} to {auc[-1]:.3f} = {(auc[0]-auc[-1])*100:.1f} points")

# 3 Cut-off trade-off: applicants score, bad rate by band; loss forecast stress
n=60000; score=rng.normal(650,70,n)
pd=1/(1+np.exp((score-620)/45))*0.22
bad=rng.random(n)<pd
for cut in [600,620,640,660]:
    m=score>=cut
    print(f"CUTOFF {cut}: approval {m.mean()*100:.1f}%, bad rate approved {bad[m].mean()*100:.2f}%")
# loss forecast: base EL, macro stress PD x1.6 in worst segment (score<640 approved)
m=score>=620; lgd=0.65; ead=85000
base_el=(pd[m]*lgd*ead).sum()/1e7  # crore
stress_pd=np.where(score[m]<640, np.minimum(pd[m]*1.6,0.6), pd[m]*1.25)
stress_el=(stress_pd*lgd*ead).sum()/1e7
print(f"EL base Rs{base_el:.1f}cr stress Rs{stress_el:.1f}cr uplift {(stress_el/base_el-1)*100:.1f}%")
low=(score[m]<640)
print(f"Low band share of approved {(low).mean()*100:.1f}%, share of stress EL {(stress_pd[low]*lgd*ead).sum()/(stress_pd*lgd*ead).sum()*100:.1f}%")
