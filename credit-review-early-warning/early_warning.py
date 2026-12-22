"""Credit review early-warning watchlist on UCI Default of Credit Card Clients.
Source: UCI ML Repository dataset 350 (Yeh & Lien 2009), 30,000 clients, Taiwan 2005.
Download: https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip
Place the .xls in data/ or pass path as argv[1]. Outputs segment + watchlist CSVs.
"""
import sys, pandas as pd, numpy as np
path = sys.argv[1] if len(sys.argv)>1 else "data/default of credit card clients.xls"
df = pd.read_csv(path, header=1) if path.endswith(".csv") else pd.read_excel(path, header=1)
df.columns=[c.strip() for c in df.columns]
y=df["default payment next month"]
df["utilisation"]=df["BILL_AMT1"]/df["LIMIT_BAL"].replace(0,np.nan)
df["repay_ratio"]=df["PAY_AMT1"]/df["BILL_AMT1"].replace(0,np.nan)
df["max_delay"]=df[["PAY_0","PAY_2","PAY_3","PAY_4","PAY_5","PAY_6"]].max(axis=1)
print(f"clients={len(df)} default_rate={y.mean():.4f}")
segs=[]
def seg(name,mask):
    segs.append(dict(segment=name,clients=int(mask.sum()),share=round(mask.mean(),4),
                     default_rate=round(y[mask].mean(),4) if mask.sum() else None))
for d in [-2,-1,0,1,2,3]:
    seg(f"max_delay={d}", df.max_delay==d)
seg("max_delay>=2", df.max_delay>=2)
seg("utilisation>0.9", df.utilisation>0.9)
seg("utilisation 0.5-0.9", df.utilisation.between(0.5,0.9))
seg("utilisation<0.3", df.utilisation<0.3)
seg("repay_ratio<0.05 & bill>0", (df.repay_ratio<0.05)&(df.BILL_AMT1>0))
seg("repay_ratio>=0.5", df.repay_ratio>=0.5)
seg("limit<50k", df.LIMIT_BAL<50000)
seg("limit>=300k", df.LIMIT_BAL>=300000)
s=pd.DataFrame(segs); print(s.to_string(index=False)); s.to_csv("data/segments.csv",index=False)
# Tiered watchlist for credit review queue: Red = current delay 2+ months;
# Amber = delayed 2+ months in last 6 with repayment under 10% of bill.
red=df.PAY_0>=2
amber=(df.max_delay>=2)&(df.repay_ratio<0.1)&~red
for name,w in [("RED PAY_0>=2",red),("AMBER delay>=2 & repay<0.1",amber),("RED+AMBER",red|amber)]:
    tp=int((w&(y==1)).sum())
    print(f"{name}: {int(w.sum())} clients ({w.mean():.1%} of book), default {y[w].mean():.3f} vs rest {y[~w].mean():.3f}, recall {tp/(y==1).sum():.3f}")
pd.DataFrame([dict(tier=n,clients=int(w.sum()),share=round(w.mean(),4),
  default_rate=round(y[w].mean(),4),default_rate_rest=round(y[~w].mean(),4),
  recall=round(int((w&(y==1)).sum())/(y==1).sum(),4)) for n,w in
  [("RED",red),("AMBER",amber),("RED+AMBER",red|amber)]]).to_csv("data/watchlist.csv",index=False)
