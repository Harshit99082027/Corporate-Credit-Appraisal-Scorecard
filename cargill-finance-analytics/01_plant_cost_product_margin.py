"""Simulated APAC plant cost driver and product margin analysis. Stdlib only."""
import random, statistics
random.seed(334768)
plants=["Plant A","Plant B","Plant C","Plant D","Plant E"]
rows=[]
for pl in plants:
    energy_rate=random.uniform(0.9,1.35); yield_base=random.uniform(0.86,0.95)
    for prod in range(30):
        tonnes=random.uniform(500,8000); price_t=random.uniform(600,2400)
        raw=price_t*random.uniform(0.45,0.62)/yield_base
        energy=price_t*0.07*energy_rate*random.gauss(1,0.08)
        labour=price_t*random.uniform(0.05,0.10); logistics=price_t*random.uniform(0.04,0.11)
        fixed=price_t*random.uniform(0.05,0.12)
        cost_t=raw+energy+labour+logistics+fixed
        rows.append(dict(pl=pl,prod=prod,tonnes=tonnes,rev=price_t*tonnes,cost=cost_t*tonnes,
                         raw=raw*tonnes,energy=energy*tonnes,labour=labour*tonnes,logistics=logistics*tonnes,fixed=fixed*tonnes,
                         margin=(price_t-cost_t)/price_t*100))
rev=sum(r["rev"] for r in rows); cost=sum(r["cost"] for r in rows)
print(f"Plant-product lines={len(rows)} plants=5 products=30 revenue={rev/1e6:.1f}m margin={(rev-cost)/rev*100:.1f}%")
for k in ["raw","energy","labour","logistics","fixed"]:
    print(f"  {k}: {sum(r[k] for r in rows)/cost*100:.1f}% of cost")
by_plant={pl:(sum(r['rev'] for r in rows if r['pl']==pl)-sum(r['cost'] for r in rows if r['pl']==pl))/sum(r['rev'] for r in rows if r['pl']==pl)*100 for pl in plants}
print("Plant margins: "+", ".join(f"{k} {v:.1f}%" for k,v in sorted(by_plant.items(),key=lambda x:x[1])))
neg=[r for r in rows if r["margin"]<5]
print(f"Lines below 5% margin={len(neg)}/{len(rows)} ({len(neg)/len(rows)*100:.1f}%) holding {sum(r['rev'] for r in neg)/rev*100:.1f}% of revenue")
# Yield sensitivity: +1pp yield cuts raw cost per tonne approx raw*yield/(yield+0.01)
# Approximate with 1.1% raw saving on below-5% lines
gain=sum(r["raw"]*0.011 for r in neg)
print(f"+1pp yield on sub-5% lines saves approx {gain/1e6:.2f}m = {gain/rev*100:.2f}pp of revenue")
worst=sorted(rows,key=lambda r:r["margin"])[:15]
print(f"Worst 15 lines avg margin={statistics.mean(r['margin'] for r in worst):.1f}% vs portfolio {(rev-cost)/rev*100:.1f}%; energy share of their cost={sum(r['energy'] for r in worst)/sum(r['cost'] for r in worst)*100:.1f}% vs {sum(r['energy'] for r in rows)/cost*100:.1f}% overall")

raw_shock=sum(r["raw"]*0.05 for r in neg)
print(f"5% raw-cost inflation on sub-5% lines costs {raw_shock/1e6:.2f}m = {raw_shock/rev*100:.2f}pp of revenue; raw share of sub-5% line cost={sum(r['raw'] for r in neg)/sum(r['cost'] for r in neg)*100:.1f}%")
