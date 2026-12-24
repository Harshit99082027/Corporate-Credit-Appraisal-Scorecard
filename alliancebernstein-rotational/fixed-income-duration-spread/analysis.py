"""Simulated fixed-income portfolio shock decomposition (deterministic inputs)."""
import numpy as np
sectors = ["Rates/Treasury","IG Credit","HY Credit","EM Debt","Securitised"]
w = np.array([.30,.30,.15,.10,.15]); dur = np.array([6.5,5.8,3.9,5.2,4.4])
sdur = np.array([0,5.5,3.6,4.8,4.0]); carry = np.array([3.8,5.1,7.4,6.2,5.6])
spread_shock = np.array([0,.8,1.6,1.2,.9])  # +100bp rates; spreads widen by sector
rate_loss, spread_loss, carry_c = -(w*dur*1.0), -(w*sdur*spread_shock), w*carry
for s,a,b,c in zip(sectors,rate_loss,spread_loss,carry_c): print(s,round(a,2),round(b,2),round(c,2))
print("total rate",round(rate_loss.sum(),2),"spread",round(spread_loss.sum(),2),"carry",round(carry_c.sum(),2),
      "net",round(rate_loss.sum()+spread_loss.sum()+carry_c.sum(),2))
print("spread share of losses %",round(abs(spread_loss.sum())/(abs(rate_loss.sum())+abs(spread_loss.sum()))*100,1))
print("portfolio duration",round((w*dur).sum(),2),"carry breakeven bp",round(carry_c.sum()/(w*dur).sum()*100))
