"""Concentrated equity collateral valuation sensitivity (simulated).
12 private companies pledged as collateral. DCF (WACC/g sensitivity), trading comps
EV/EBITDA, transaction multiples; blended value, downside case and implied LTV."""
import json, numpy as np, pandas as pd
rng=np.random.default_rng(461209); n=12
ebitda=np.round(rng.uniform(8,90,n),1); rev=ebitda*rng.uniform(3,6,n)
fcf0=ebitda*rng.uniform(.45,.65,n); growth=rng.uniform(.04,.14,n); wacc=rng.uniform(.10,.14,n); tg=rng.uniform(.02,.035,n)
def dcf(fcf,g,w,t,shift_w=0,shift_g=0):
    w=w+shift_w; g=max(g+shift_g,-0.05); pv=0
    for yr in range(1,6):
        pv+=fcf*(1+g)**yr/(1+w)**yr
    pv+=fcf*(1+g)**5*(1+t)/(w-t)/(1+w)**5
    return pv
rows=[]
for i in range(n):
    base=dcf(fcf0[i],growth[i],wacc[i],tg[i])
    down=dcf(fcf0[i],growth[i],wacc[i],tg[i],0.02,-0.04)   # WACC +200bp, growth -4pp
    up=dcf(fcf0[i],growth[i],wacc[i],tg[i],-0.01,0.02)
    comps_mult=rng.uniform(7,13); trans_mult=comps_mult*rng.uniform(1.05,1.25)
    comps=ebitda[i]*comps_mult; trans=ebitda[i]*trans_mult
    blended=0.5*base+0.3*comps+0.2*trans
    downside=min(down,comps*0.8)  # conservative collateral value
    loan=blended*rng.uniform(.28,.45)  # structured loan sized off blended value
    rows.append(dict(company=f"PC-{i+1:02d}",revenue_usd_m=round(rev[i],1),ebitda_usd_m=ebitda[i],
      dcf_usd_m=round(base,1),dcf_downside_usd_m=round(down,1),dcf_upside_usd_m=round(up,1),
      comps_ev_ebitda_x=round(comps_mult,1),comps_usd_m=round(comps,1),
      transaction_multiple_x=round(trans_mult,1),transaction_usd_m=round(trans,1),
      blended_usd_m=round(blended,1),downside_collateral_usd_m=round(downside,1),
      loan_usd_m=round(loan,1),ltv_blended_pct=round(loan/blended*100,1),
      ltv_downside_pct=round(loan/downside*100,1),
      valuation_spread_pct=round((max(base,comps,trans)-min(base,comps,trans))/blended*100,1)))
df=pd.DataFrame(rows); df.to_csv("valuation_sensitivity.csv",index=False)
summary=dict(companies=n,total_blended_usd_m=round(float(df.blended_usd_m.sum()),1),
 total_downside_usd_m=round(float(df.downside_collateral_usd_m.sum()),1),
 downside_haircut_pct=round(float((1-df.downside_collateral_usd_m.sum()/df.blended_usd_m.sum())*100),1),
 median_valuation_spread_pct=round(float(df.valuation_spread_pct.median()),1),
 max_valuation_spread_pct=round(float(df.valuation_spread_pct.max()),1),
 loans_above_60_downside_ltv=int((df.ltv_downside_pct>60).sum()),
 loans_above_75_downside_ltv=int((df.ltv_downside_pct>75).sum()),
 median_ltv_blended_pct=round(float(df.ltv_blended_pct.median()),1),
 median_ltv_downside_pct=round(float(df.ltv_downside_pct.median()),1),
 total_loan_usd_m=round(float(df.loan_usd_m.sum()),1))
json.dump(summary,open("summary.json","w"),indent=2); print(json.dumps(summary,indent=2))
