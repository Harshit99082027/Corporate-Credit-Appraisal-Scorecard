"""
Merchant Activation Retention and SecureID Cross-Sell Cohort
Simulated data only; fixed seed; standard library only.
"""
import random, collections
random.seed(20261229)
merchants=[]
for i in range(2400):
    seg=random.choices(["SMB","mid","enterprise"],weights=[62,28,10])[0]
    activated=random.random()<{"SMB":0.54,"mid":0.71,"enterprise":0.86}[seg]
    retained=activated and random.random()<{"SMB":0.68,"mid":0.82,"enterprise":0.93}[seg]
    secureid=retained and random.random()<0.23
    rev=random.lognormvariate(10.4,0.8) if retained else 0
    merchants.append((seg,activated,retained,secureid,rev))
act=sum(m[1] for m in merchants); ret=sum(m[2] for m in merchants); cross=sum(m[3] for m in merchants)
print(f"merchants={len(merchants)} activation={act/len(merchants)*100:.1f}% retained_of_activated={ret/act*100:.1f}% cross_sell_of_retained={cross/ret*100:.1f}%")
for seg in ["SMB","mid","enterprise"]:
    s=[m for m in merchants if m[0]==seg]; a=sum(m[1] for m in s); r=sum(m[2] for m in s)
    print(seg, len(s), f"activation={a/len(s)*100:.1f}%", f"retention={r/a*100:.1f}%" if a else "")
# lift SMB activation to mid level: extra retained merchants
smb=[m for m in merchants if m[0]=="SMB"]; mid=[m for m in merchants if m[0]=="mid"]
gap=sum(m[1] for m in mid)/len(mid)-sum(m[1] for m in smb)/len(smb)
print(f"smb_activation_gap_pp={gap*100:.1f} extra_activated_if_closed={gap*len(smb):.0f}")
print(f"cross_sell_candidates_retained_without_secureid={ret-cross}")
