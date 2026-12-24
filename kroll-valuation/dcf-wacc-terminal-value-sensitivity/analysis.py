"""Simulated DCF sensitivity: WACC, terminal growth, terminal value concentration."""
# Simulated forecast FCF (Rs crore), 5 years
fcf=[82,91,101,112,124]
def ev(wacc,g):
    pv=sum(cf/(1+wacc)**(i+1) for i,cf in enumerate(fcf))
    tv=fcf[-1]*(1+g)/(wacc-g)
    pv_tv=tv/(1+wacc)**5
    return pv+pv_tv, pv_tv/(pv+pv_tv)*100
base,share=ev(0.115,0.04)
print(f"Base EV Rs {base:.1f} crore; PV of terminal value share {share:.1f}%")
for dw in (-0.01,0.01):
    v,_=ev(0.115+dw,0.04); print(f"WACC {11.5+dw*100:.1f}% EV {v:.1f} change {(v/base-1)*100:.1f}%")
for dg in (-0.01,0.01):
    v,_=ev(0.115,0.04+dg); print(f"g {4+dg*100:.1f}% EV {v:.1f} change {(v/base-1)*100:.1f}%")
lo,_=ev(0.125,0.03); hi,_=ev(0.105,0.05)
print(f"Combined downside {lo:.1f} ({(lo/base-1)*100:.1f}%), upside {hi:.1f} ({(hi/base-1)*100:.1f}%), range width {(hi-lo)/base*100:.1f}% of base")
# implied exit multiple check
print(f"Terminal value / Year5 FCF multiple {(1.04/(0.115-0.04)):.1f}x")
