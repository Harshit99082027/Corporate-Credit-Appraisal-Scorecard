"""Simulated FinTech transactions research: precedent M&A multiples, financing
round step-ups, and IPO pricing. All data simulated with a fixed seed."""
import numpy as np, statistics as st
rng=np.random.default_rng(42)

# 1. Precedent FinTech M&A: EV/Revenue by subsector, growth adjustment
sectors={"Payments":(6.5,0.22),"Lending":(3.2,0.18),"Wealth":(8.0,0.28),
         "InsurTech":(4.5,0.20),"B2B SaaS FinTech":(9.5,0.32)}
deals=[]
for s,(base,g) in sectors.items():
    for _ in range(24):
        growth=max(0.02,rng.normal(g,0.09)); margin=rng.normal(0.12,0.14)
        mult=base*(0.65+1.6*growth)*(1+0.55*max(margin,0))*rng.lognormal(0,0.22)
        deals.append((s,growth,margin,mult))
med={s:st.median([d[3] for d in deals if d[0]==s]) for s in sectors}
hi=[d[3] for d in deals if d[1]>0.30]; lo=[d[3] for d in deals if d[1]<0.15]
print("deals",len(deals)); print("median EV/Rev",{k:round(v,1) for k,v in med.items()})
print("growth>30% median",round(st.median(hi),1),"n",len(hi),"growth<15% median",round(st.median(lo),1),"n",len(lo))
print("ratio hi/lo",round(st.median(hi)/st.median(lo),2))
# naive pooled median vs sector median error for lending
pooled=st.median([d[3] for d in deals]); print("pooled median",round(pooled,1),"lending overstatement %",round((pooled/med['Lending']-1)*100,1))

# 2. Private financing step-ups: last round to exit/IPO valuation
n=140; years=rng.uniform(1.5,5,n); step=rng.lognormal(np.log(1.9),0.55,n)
down=np.mean(step<1)*100; med_step=st.median(step)
ann=step**(1/years)-1
print("financings",n,"median step-up",round(med_step,2),"down rounds %",round(down,1),
      "median annualised",round(st.median(ann)*100,1),"% top quartile step",round(np.percentile(step,75),2))
# stale round (>3y) vs fresh
print("step stale>3y median",round(st.median(step[years>3]),2),"fresh<=3y",round(st.median(step[years<=3]),2))

# 3. FinTech IPO pricing: offer vs first close, by profitability
n=90; prof=rng.random(n)<0.45; pop=np.where(prof,rng.normal(0.18,0.16,n),rng.normal(0.07,0.24,n))
print("IPOs",n,"profitable share %",round(prof.mean()*100,1),
      "pop profitable %",round(pop[prof].mean()*100,1),"unprofitable %",round(pop[~prof].mean()*100,1),
      "below offer profitable %",round((pop[prof]<0).mean()*100,1),"unprofitable %",round((pop[~prof]<0).mean()*100,1))
# 6-month drift
drift=np.where(prof,rng.normal(0.05,0.22,n),rng.normal(-0.14,0.30,n))
print("6m drift profitable %",round(drift[prof].mean()*100,1),"unprofitable %",round(drift[~prof].mean()*100,1))
