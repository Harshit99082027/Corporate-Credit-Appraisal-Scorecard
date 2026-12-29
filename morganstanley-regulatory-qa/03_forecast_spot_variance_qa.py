"""Simulated capital forecast vs spot variance QA and threshold calibration. Stdlib only."""
import random, statistics
random.seed(801174)
rows=[]
for port in range(8):
    base=random.uniform(400,3000); bias=random.uniform(-0.015,0.012)
    for q in range(12):
        forecast=base*(1+0.01*q)
        # genuine move + reporting error in some quarters
        genuine=random.gauss(0,0.008); err=random.choice([-1,1])*random.uniform(0.025,0.06) if random.random()<0.18 else 0
        spot=forecast*(1+bias+genuine+err)
        rows.append(dict(port=port,q=q,forecast=forecast,spot=spot,var=(spot-forecast)/forecast*100,has_err=err!=0))
absvar=[abs(r["var"]) for r in rows]
print(f"Portfolio-quarters={len(rows)} portfolios=8 quarters=12")
print(f"Mean |forecast-spot variance|={statistics.mean(absvar):.2f}% median={statistics.median(absvar):.2f}% sd={statistics.pstdev([r['var'] for r in rows]):.2f}%")
print(f"Quarters with injected reporting error={sum(r['has_err'] for r in rows)} ({sum(r['has_err'] for r in rows)/len(rows)*100:.1f}%); their mean |var|={statistics.mean(abs(r['var']) for r in rows if r['has_err']):.2f}% vs clean={statistics.mean(abs(r['var']) for r in rows if not r['has_err']):.2f}%")
for thr in [2,3,4,5]:
    flagged=[r for r in rows if abs(r["var"])>thr]
    caught=sum(r["has_err"] for r in flagged); total_err=sum(r["has_err"] for r in rows)
    print(f"  threshold {thr}%: flags={len(flagged)} ({len(flagged)/len(rows)*100:.1f}%), catches {caught}/{total_err} errors ({caught/total_err*100:.1f}%), precision={caught/len(flagged)*100:.1f}%")
by_port={p:statistics.mean(r["var"] for r in rows if r["port"]==p) for p in range(8)}
print("Mean signed variance by portfolio: "+", ".join(f"P{p} {v:+.2f}%" for p,v in by_port.items()))
biased=[p for p,v in by_port.items() if abs(v)>1.5]
print(f"Portfolios with |mean bias|>1.5%={len(biased)}/8")
