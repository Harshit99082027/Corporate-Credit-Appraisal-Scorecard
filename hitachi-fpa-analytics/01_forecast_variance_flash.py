"""Simulated BU forecast variance and flash commentary. Stdlib only, seeded."""
import random, statistics
random.seed(152926)
bus = ["Grid Integration","High Voltage","Transformers","Grid Automation","Service","Power Quality"]
rows=[]
for bu in bus:
    base = random.uniform(80,220)
    bias = random.uniform(-0.045,0.02)  # systematic forecast bias per BU
    for m in range(24):
        fc_rev = base*(1+0.004*m)*random.gauss(1,0.02)
        act_rev = fc_rev*(1+bias+random.gauss(0,0.035))
        fc_ebit = fc_rev*random.uniform(0.09,0.14)
        # EBIT variance bridge components (currency m)
        price = random.gauss(0.6,1.8); volume = (act_rev-fc_rev)*0.28
        mix = random.gauss(-0.2,1.1); material = random.gauss(-0.9,1.6)
        sga = random.gauss(-0.3,0.8); fx = random.gauss(0,0.9)
        act_ebit = fc_ebit+price+volume+mix+material+sga+fx
        rows.append(dict(bu=bu,fc_rev=fc_rev,act_rev=act_rev,fc_ebit=fc_ebit,act_ebit=act_ebit,
                         price=price,volume=volume,mix=mix,material=material,sga=sga,fx=fx))
mape = statistics.mean(abs(r["act_rev"]-r["fc_rev"])/r["fc_rev"] for r in rows)*100
rev_bias = (sum(r["act_rev"] for r in rows)/sum(r["fc_rev"] for r in rows)-1)*100
ebit_var = sum(r["act_ebit"]-r["fc_ebit"] for r in rows)
gross = sum(abs(r["act_ebit"]-r["fc_ebit"]) for r in rows)
by_bu = {bu: sum(abs(r["act_ebit"]-r["fc_ebit"]) for r in rows if r["bu"]==bu) for bu in bus}
top2 = sum(sorted(by_bu.values(),reverse=True)[:2])/gross*100
comp = {k: sum(r[k] for r in rows) for k in ["price","volume","mix","material","sga","fx"]}
gross_comp = sum(abs(v) for v in comp.values())
print(f"BU-months={len(rows)} BUs={len(bus)} months=24")
print(f"Revenue forecast MAPE={mape:.2f}%  revenue bias={rev_bias:+.2f}%")
print(f"EBIT variance net={ebit_var:.1f}m gross BU-month |variance|={gross:.1f}m net/gross={abs(ebit_var)/gross*100:.1f}%")
print(f"Top 2 BUs share of gross EBIT variance={top2:.1f}%  by BU=" + ", ".join(f"{k}:{v/gross*100:.1f}%" for k,v in sorted(by_bu.items(),key=lambda x:-x[1])))
for k,v in sorted(comp.items(),key=lambda x:-abs(x[1])):
    print(f"  bridge {k}: {v:+.1f}m ({abs(v)/gross_comp*100:.1f}% of gross bridge)")
# Flash rule: flag BU-months with |EBIT var| > 5% of forecast EBIT
flags=[r for r in rows if abs(r["act_ebit"]-r["fc_ebit"])>0.20*r["fc_ebit"]]
print(f"Flash flags (>20% of forecast EBIT)={len(flags)}/{len(rows)} ({len(flags)/len(rows)*100:.1f}%), covering {sum(abs(r['act_ebit']-r['fc_ebit']) for r in flags)/gross*100:.1f}% of gross variance")
