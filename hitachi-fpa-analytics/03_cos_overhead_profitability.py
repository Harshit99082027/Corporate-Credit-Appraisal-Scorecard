"""Simulated cost of sales, overhead absorption and product profitability. Stdlib only."""
import random, statistics
random.seed(801)
products=[]
for i in range(40):
    price=random.uniform(40,400); vol=random.uniform(200,5000)
    std_mat=price*random.uniform(0.38,0.55); std_lab=price*random.uniform(0.08,0.16); std_oh=price*random.uniform(0.10,0.20)
    mat_var=random.gauss(0.03,0.06); lab_eff=random.gauss(0.01,0.05)
    act_mat=std_mat*(1+mat_var); act_lab=std_lab*(1+lab_eff)
    # overhead: fixed pool absorbed on volume; actual volume deviates
    vol_act=vol*random.gauss(0.94,0.10)
    oh_pool=std_oh*vol; absorbed=std_oh*vol_act; under=oh_pool-absorbed
    act_oh_unit=(oh_pool*random.gauss(1.02,0.04))/vol_act
    rev=price*vol_act; cos=(act_mat+act_lab+act_oh_unit)*vol_act
    gm=(rev-cos)/rev*100
    products.append(dict(i=i,rev=rev,cos=cos,gm=gm,mat_var=(act_mat-std_mat)*vol_act,
                         lab_var=(act_lab-std_lab)*vol_act,under=under,vol_ratio=vol_act/vol))
rev=sum(p["rev"] for p in products); cos=sum(p["cos"] for p in products)
print(f"Products=40 revenue={rev/1000:.1f}m COS={cos/1000:.1f}m gross margin={(rev-cos)/rev*100:.1f}%")
mat=sum(p["mat_var"] for p in products); lab=sum(p["lab_var"] for p in products); under=sum(p["under"] for p in products)
gross_var=sum(abs(p["mat_var"])+abs(p["lab_var"])+abs(p["under"]) for p in products)
print(f"Material price/usage variance={mat/1000:+.2f}m labour efficiency={lab/1000:+.2f}m under-absorption={under/1000:+.2f}m")
print(f"Shares of gross COS variance: material={sum(abs(p['mat_var']) for p in products)/gross_var*100:.1f}% labour={sum(abs(p['lab_var']) for p in products)/gross_var*100:.1f}% absorption={sum(abs(p['under']) for p in products)/gross_var*100:.1f}%")
neg=[p for p in products if p["gm"]<10]
print(f"Products below 10% gross margin={len(neg)}/40 ({len(neg)/40*100:.1f}%) holding {sum(p['rev'] for p in neg)/rev*100:.1f}% of revenue")
bottom=sorted(products,key=lambda p:p["gm"])[:10]
print(f"Bottom quartile avg GM={statistics.mean(p['gm'] for p in bottom):.1f}% vs top quartile={statistics.mean(p['gm'] for p in sorted(products,key=lambda p:-p['gm'])[:10]):.1f}%")
# Margin if material variance halved on below-10% products
gain=sum(p["mat_var"]*0.5 for p in neg if p["mat_var"]>0)
print(f"Halving adverse material variance on sub-10% products recovers {gain/1000:.2f}m = {gain/rev*100:.2f}pp of revenue margin")
print(f"Avg actual/standard volume={statistics.mean(p['vol_ratio'] for p in products)*100:.1f}%")

print(f"Material variance={mat/rev*100:.2f}% of revenue; under-absorption={under/rev*100:.2f}% of revenue; bottom-quartile revenue share={sum(p['rev'] for p in bottom)/rev*100:.1f}%")
