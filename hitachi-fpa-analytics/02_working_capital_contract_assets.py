"""Simulated working capital and contract asset movement analysis. Stdlib only."""
import random, statistics
random.seed(2926)
factories=[f"Factory {chr(65+i)}" for i in range(8)]
rows=[]
for f in factories:
    rev_m=random.uniform(30,90); dso0=random.uniform(52,88); dio0=random.uniform(38,75); dpo0=random.uniform(35,60)
    ca_ratio=random.uniform(0.08,0.30)  # contract assets / monthly revenue
    for m in range(18):
        rev=rev_m*random.gauss(1,0.06); cos=rev*random.uniform(0.68,0.78)
        dso=dso0+0.35*m+random.gauss(0,3); dio=dio0+random.gauss(0,4); dpo=dpo0+random.gauss(0,3)
        rec=rev*dso/30; inv=cos*dio/30; pay=cos*dpo/30
        ca=rev*ca_ratio*(1+0.02*m)*random.gauss(1,0.08); cl=rev*random.uniform(0.05,0.14)
        nwc=rec+inv+ca-pay-cl
        rows.append(dict(f=f,m=m,rev=rev,cos=cos,dso=dso,dio=dio,dpo=dpo,rec=rec,inv=inv,pay=pay,ca=ca,cl=cl,nwc=nwc,ccc=dso+dio-dpo))
first=[r for r in rows if r["m"]==0]; last=[r for r in rows if r["m"]==17]
def tot(rs,k): return sum(r[k] for r in rs)
for k in ["rec","inv","ca","pay","cl","nwc"]:
    print(f"{k}: {tot(first,k):.1f}m -> {tot(last,k):.1f}m ({(tot(last,k)/tot(first,k)-1)*100:+.1f}%)")
dnwc=tot(last,"nwc")-tot(first,"nwc")
print(f"NWC increase={dnwc:.1f}m over 17 months; receivables share of increase={(tot(last,'rec')-tot(first,'rec'))/dnwc*100:.1f}%, contract assets share={(tot(last,'ca')-tot(first,'ca'))/dnwc*100:.1f}%")
print(f"Avg CCC first={statistics.mean(r['ccc'] for r in first):.1f} days last={statistics.mean(r['ccc'] for r in last):.1f} days; avg DSO last={statistics.mean(r['dso'] for r in last):.1f}")
# Cash release if worst-quartile DSO factories move to median DSO (last month)
dsos=sorted(r["dso"] for r in last); median=statistics.median(dsos)
release=sum(r["rev"]*(r["dso"]-median)/30 for r in last if r["dso"]>median)
worst=sorted(last,key=lambda r:-r["nwc"])[:2]
print(f"Median DSO={median:.1f} days; cash release bringing above-median factories to median={release:.1f}m")
print(f"Top 2 factories hold {sum(r['nwc'] for r in worst)/tot(last,'nwc')*100:.1f}% of NWC; contract assets = {tot(last,'ca')/tot(last,'nwc')*100:.1f}% of NWC")
# Overdue proxy: receivables above 60-day terms
overdue=sum(max(0,r["rec"]-r["rev"]*60/30) for r in last)
print(f"Receivables above 60-day terms={overdue:.1f}m = {overdue/tot(last,'rec')*100:.1f}% of receivables")
