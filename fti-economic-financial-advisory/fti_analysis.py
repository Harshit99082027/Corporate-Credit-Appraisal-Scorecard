import numpy as np
rng=np.random.default_rng(261676)
# 1 But-for lost profits: 5yr, base revenue 100cr, growth, margin, WACC
def damages(g,m,w,mit=0.0):
    rev=100; tot=0
    for t in range(1,6):
        rev*= (1+g); tot+= rev*m*(1-mit)/(1+w)**t
    return tot
base=damages(.12,.18,.11)
print('base damages cr',round(base,2))
for label,args in [('WACC+200bp',(.12,.18,.13)),('WACC-200bp',(.12,.18,.09)),('growth 8%',(.08,.18,.11)),('growth 16%',(.16,.18,.11)),('margin 14%',(.12,.14,.11)),('margin 22%',(.12,.22,.11)),('mitigation 30%',(.12,.18,.11,.30))]:
    v=damages(*args); print(label,round(v,2),round((v/base-1)*100,1),'%')
# Monte Carlo
sims=[damages(rng.normal(.12,.03),rng.normal(.18,.025),rng.normal(.11,.015),rng.uniform(0,.3)) for _ in range(20000)]
print('MC median',round(np.median(sims),2),'p10',round(np.percentile(sims,10),2),'p90',round(np.percentile(sims,90),2))
# 2 DiD merger price effect: treated vs control markets, 24 months pre/post
n=40; months=24
rows=[]
for i in range(n):
    treated=i<20; fe=rng.normal(0,2)
    for t in range(2*months):
        post=t>=months; trend=0.08*t
        effect=3.2 if treated and post else 0
        price=100+fe+trend+effect+rng.normal(0,1.5)
        rows.append((treated,post,price))
import collections
means={}
for tr in [0,1]:
 for po in [0,1]:
  vals=[p for a,b,p in rows if a==tr and b==po]; means[tr,po]=np.mean(vals)
did=(means[1,1]-means[1,0])-(means[0,1]-means[0,0])
print('DiD price effect',round(did,2),'pct',round(did/means[1,0]*100,2))
# placebo pre-period split
rows_pre=[r for r in rows if not r[1]]
# need time; redo simple placebo via first/second half approx using stored order
print('treated pre/post',round(means[1,0],2),round(means[1,1],2),'control',round(means[0,0],2),round(means[0,1],2))
# overcharge: 3.2 on sales volume
print('overcharge on 500cr affected sales', round(500*did/means[1,1],2))
# 3 Forensic accounting: approval-threshold bunching in journal entries
def ledger(manip,n=12000):
    r=np.random.default_rng(7)
    amt=np.exp(r.normal(9.3,1.1,n)); weekend=r.random(n)<2/7
    if manip:
        m=r.random(n)<0.12
        amt[m]=r.uniform(42000,49999,m.sum())  # just below 50k approval limit
        weekend[m]=r.random(m.sum())<0.45
    return amt,weekend
for label,manip in [('clean',False),('manipulated',True)]:
    a,w=ledger(manip)
    print(label,'just-below-50k share',round(np.mean((a>42000)&(a<50000))*100,2),'%','weekend share',round(w.mean()*100,1),'%','weekend mean premium',round((a[w].mean()/a[~w].mean()-1)*100,1),'%')
