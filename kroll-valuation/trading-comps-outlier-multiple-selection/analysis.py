"""Simulated trading comps: outlier distortion and multiple selection."""
# Simulated peers: EV/EBITDA, EBITDA margin %, revenue growth %
peers=[("A",14.2,18,12),("B",15.6,20,14),("C",13.8,17,10),("D",16.1,22,16),("E",14.9,19,13),("F",28.4,31,38),("G",9.7,11,4),("H",15.2,21,15)]
import statistics
mults=[p[1] for p in peers]
print(f"All peers mean {statistics.mean(mults):.1f}x median {statistics.median(mults):.1f}x")
core=[p for p in peers if p[0] not in ("F","G")]
cm=[p[1] for p in core]
print(f"Core peers mean {statistics.mean(cm):.1f}x median {statistics.median(cm):.1f}x range {min(cm):.1f}-{max(cm):.1f}x")
target_ebitda=240 # Rs crore simulated
for label,m in [("all-peer mean",statistics.mean(mults)),("core median",statistics.median(cm))]:
    print(f"{label} {m:.1f}x implies EV Rs {m*target_ebitda:,.0f} crore")
print(f"Outlier distortion {(statistics.mean(mults)/statistics.median(cm)-1)*100:.1f}% above core-median EV")
# margin/growth explanation
for p in peers: print(p[0], f"{p[1]}x margin {p[2]}% growth {p[3]}%")
