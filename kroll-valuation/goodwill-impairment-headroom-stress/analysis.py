"""Simulated goodwill impairment headroom stress (value in use)."""
carrying=1850.0 # Rs crore incl goodwill 620
goodwill=620.0
fcf=[168,178,189,200,212]
def viu(wacc,g):
    pv=sum(cf/(1+wacc)**(i+1) for i,cf in enumerate(fcf))
    tv=fcf[-1]*(1+g)/(wacc-g)
    return pv+tv/(1+wacc)**5
base=viu(0.12,0.035)
print(f"Base VIU Rs {base:,.0f} crore vs carrying {carrying:,.0f}; headroom {(base/carrying-1)*100:.1f}% (Rs {base-carrying:,.0f} crore)")
for dw,dg,label in [(0.005,0,"WACC +50bp"),(0.01,0,"WACC +100bp"),(0,-0.01,"g -100bp"),(0.01,-0.01,"WACC +100bp and g -100bp")]:
    v=viu(0.12+dw,0.035+dg); print(f"{label}: VIU {v:,.0f}, headroom {(v/carrying-1)*100:.1f}%")
# breakeven WACC
lo,hi=0.12,0.20
for _ in range(60):
    mid=(lo+hi)/2
    if viu(mid,0.035)>carrying: lo=mid
    else: hi=mid
print(f"Breakeven WACC {lo*100:.2f}% (+{(lo-0.12)*10000:.0f}bp) before impairment")
# FCF haircut breakeven
print(f"Uniform FCF haircut breakeven {(1-carrying/base)*100:.1f}%")
