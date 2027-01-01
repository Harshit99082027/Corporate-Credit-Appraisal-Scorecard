"""Covenant headroom early-warning tracker for structured lending (simulated).
36 borrowers x 8 quarters. Covenants: leverage <=4.5x, interest cover >=2.5x, DSCR >=1.20x, liquidity >=USD 5m."""
import json, numpy as np, pandas as pd
rng=np.random.default_rng(461208); nb=36; q=8
rows=[]
for b in range(nb):
    lev=rng.uniform(2.2,4.0); ic=rng.uniform(2.8,5.5); dscr=rng.uniform(1.25,1.9); liq=rng.uniform(6,30)
    drift=rng.normal(0.02,0.06); loan=rng.lognormal(np.log(22),0.5)
    for t in range(q):
        lev*= (1+drift+rng.normal(0,0.03)); ic*= (1-drift*0.7+rng.normal(0,0.04))
        dscr*= (1-drift*0.6+rng.normal(0,0.03)); liq*= (1-drift*1.2+rng.normal(0,0.08))
        head_lev=(4.5-lev)/4.5*100; head_ic=(ic-2.5)/2.5*100; head_dscr=(dscr-1.20)/1.20*100; head_liq=(liq-5)/5*100
        min_head=min(head_lev,head_ic,head_dscr,head_liq)
        binding=["Leverage","Interest cover","DSCR","Liquidity"][int(np.argmin([head_lev,head_ic,head_dscr,head_liq]))]
        rows.append(dict(borrower=f"SB-{b+1:03d}",quarter=t+1,loan_usd_m=round(loan,1),leverage_x=round(lev,2),
          interest_cover_x=round(ic,2),dscr_x=round(dscr,2),liquidity_usd_m=round(liq,1),
          min_headroom_pct=round(min_head,1),binding_covenant=binding,
          status="Breach" if min_head<0 else "Watchlist" if min_head<15 else "Pass"))
df=pd.DataFrame(rows); df.to_csv("covenant_panel.csv",index=False)
latest=df[df.quarter==q].copy()
# next-quarter projection: extend each borrower min-headroom trend (last 4Q slope)
proj=[]
for b,g in df.groupby("borrower"):
    slope=np.polyfit(g.quarter.tail(4),g.min_headroom_pct.tail(4),1)[0]
    proj.append((b,round(float(g.min_headroom_pct.iloc[-1]+slope),1),round(float(slope),1)))
proj=pd.DataFrame(proj,columns=["borrower","projected_headroom_pct","headroom_slope_pp_per_q"])
latest=latest.merge(proj,on="borrower"); latest.to_csv("latest_watchlist.csv",index=False)
summary=dict(borrowers=nb,quarters=q,observations=int(len(df)),
 latest_breaches=int((latest.status=="Breach").sum()),latest_watchlist=int((latest.status=="Watchlist").sum()),
 latest_pass=int((latest.status=="Pass").sum()),
 watchlist_or_breach_loan_usd_m=round(float(latest[latest.status!="Pass"].loan_usd_m.sum()),1),
 total_loan_usd_m=round(float(latest.loan_usd_m.sum()),1),
 projected_breach_next_q=int(((latest.projected_headroom_pct<0)&(latest.status!="Breach")).sum()),
 binding_counts=latest[latest.status!="Pass"].binding_covenant.value_counts().to_dict(),
 median_min_headroom_pct=round(float(latest.min_headroom_pct.median()),1),
 deteriorating_3q=int((proj.headroom_slope_pp_per_q<-3).sum()))
json.dump(summary,open("summary.json","w"),indent=2); print(json.dumps(summary,indent=2))
