"""Simulated business performance tracking linking non-financial KPIs to cost. Stdlib only."""
import random, statistics, math
random.seed(4768)
rows=[]
for biz in range(4):
    base_cost=random.uniform(420,900)
    for m in range(12):
        downtime=random.uniform(2,11)          # % unplanned downtime
        yield_pct=random.uniform(86,96)
        volume=random.uniform(8000,20000)*(1-downtime/100)
        unit_cost=base_cost*(1+0.018*downtime-0.012*(yield_pct-91)+random.gauss(0,0.015))
        budget_cost=base_cost*1.12; forecast_cost=base_cost*(1+0.018*downtime-0.012*(yield_pct-91))
        rows.append(dict(biz=biz,m=m,downtime=downtime,yield_pct=yield_pct,volume=volume,
                         unit_cost=unit_cost,budget=budget_cost,forecast=forecast_cost))
def corr(xs,ys):
    mx,my=statistics.mean(xs),statistics.mean(ys)
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
print(f"Business-months={len(rows)} businesses=4 months=12")
print(f"Corr downtime vs unit cost={corr([r['downtime'] for r in rows],[r['unit_cost'] for r in rows]):.2f}; corr yield vs unit cost={corr([r['yield_pct'] for r in rows],[r['unit_cost'] for r in rows]):.2f}")
# Note unit cost levels differ by business, so also within-business demeaned correlation
dx=[]; dy=[]
for biz in range(4):
    sub=[r for r in rows if r["biz"]==biz]
    md=statistics.mean(r["downtime"] for r in sub); mc=statistics.mean(r["unit_cost"]/r["budget"] for r in sub)
    dx+=[r["downtime"]-md for r in sub]; dy+=[r["unit_cost"]/r["budget"]-mc for r in sub]
print(f"Within-business corr downtime vs cost/budget={corr(dx,dy):.2f}")
over=[r for r in rows if r["unit_cost"]>r["budget"]]
print(f"Months over budget unit cost={len(over)}/{len(rows)} ({len(over)/len(rows)*100:.1f}%); avg downtime over-budget={statistics.mean(r['downtime'] for r in over):.1f}% vs on-budget={statistics.mean(r['downtime'] for r in rows if r not in over):.1f}%")
mape_b=statistics.mean(abs(r["unit_cost"]-r["budget"])/r["budget"] for r in rows)*100
mape_f=statistics.mean(abs(r["unit_cost"]-r["forecast"])/r["forecast"] for r in rows)*100
print(f"Unit cost MAPE vs budget={mape_b:.2f}% vs KPI-linked forecast={mape_f:.2f}%")
excess=sum((r["unit_cost"]-r["budget"])*r["volume"] for r in over)
print(f"Excess cost in over-budget months={excess/1e6:.2f}m; top 6 months share={sum(sorted([(r['unit_cost']-r['budget'])*r['volume'] for r in over],reverse=True)[:6])/excess*100:.1f}%")
print(f"Each +1pp downtime associated with approx +1.8% unit cost by construction; observed over-budget downtime gap={statistics.mean(r['downtime'] for r in over)-statistics.mean(r['downtime'] for r in rows if r not in over):.1f}pp")
