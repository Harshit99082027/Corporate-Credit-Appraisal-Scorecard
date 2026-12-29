"""
Actuals versus Forecast Variance Bridge and Risk Flags
Simulated data only; fixed seed; standard library only.
"""
import random
random.seed(84582)
lobs=["Custody","Wealth","Markets","Issuer Services","Investment Mgmt"]
rows=[]
for lob in lobs:
    for month in range(12):
        fc_rev=random.uniform(180,420); fc_exp=fc_rev*random.uniform(0.58,0.72)
        act_rev=fc_rev*(1+random.gauss(0.008,0.018)); act_exp=fc_exp*(1+random.gauss(0.014,0.015))
        rows.append((lob,month,fc_rev,act_rev,fc_exp,act_exp))
fc_ni=sum(r[2]-r[4] for r in rows); act_ni=sum(r[3]-r[5] for r in rows)
rev_var=sum(r[3]-r[2] for r in rows); exp_var=sum(r[5]-r[4] for r in rows)
print(f"lob_months={len(rows)} forecast_ni_usdm={fc_ni:.1f} actual_ni_usdm={act_ni:.1f} variance_pct={(act_ni/fc_ni-1)*100:.2f}%")
print(f"revenue_variance_usdm={rev_var:.1f} expense_variance_usdm={exp_var:.1f}")
for lob in lobs:
    s=[r for r in rows if r[0]==lob]; f=sum(r[2]-r[4] for r in s); a=sum(r[3]-r[5] for r in s)
    print(lob, f"ni_variance_pct={(a/f-1)*100:.2f}%")
flags=sum(1 for r in rows if abs((r[3]-r[5])/(r[2]-r[4])-1)>0.08)
print(f"months_beyond_8pct_ni_variance={flags} of {len(rows)}")
