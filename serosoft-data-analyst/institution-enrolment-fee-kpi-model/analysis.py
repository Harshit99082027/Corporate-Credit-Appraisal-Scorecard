"""Institution Enrolment-to-Fee Collection KPI Model.
Simulated education-ERP data only (no real institution or student data).
Builds a student-term fact table, then KPI definitions a Power BI model would use:
fee collection %, overdue share, collection by institution quartile and programme.
"""
import random, json, statistics
from collections import defaultdict
random.seed(42)
institutions=[{"id":f"INST{ i:02d}","quality":random.betavariate(5,2)} for i in range(1,25)]
programmes=["BTech","MBA","BCom","BSc","MCA","BBA"]
terms=[f"2023-T{t}" for t in range(1,4)]+[f"2024-T{t}" for t in range(1,4)]
rows=[]
for inst in institutions:
    for prog in programmes:
        base_fee={"BTech":95000,"MBA":120000,"BCom":45000,"BSc":52000,"MCA":78000,"BBA":60000}[prog]
        for ti,term in enumerate(terms):
            n=int(random.gauss(38,7))
            for _ in range(max(n,15)):
                billed=base_fee*random.uniform(0.92,1.05)
                p_pay=min(0.97,max(0.55,0.62+0.33*inst["quality"]+random.gauss(0,0.05)-0.012*ti))
                paid=billed*p_pay if random.random()<0.9 else billed*random.uniform(0.2,0.6)
                rows.append({"institution":inst["id"],"programme":prog,"term":term,
                             "billed":round(billed,2),"collected":round(min(paid,billed),2)})
billed=sum(r["billed"] for r in rows); collected=sum(r["collected"] for r in rows)
by_inst=defaultdict(lambda:[0,0])
for r in rows:
    by_inst[r["institution"]][0]+=r["billed"]; by_inst[r["institution"]][1]+=r["collected"]
rates=sorted(((v[1]/v[0],k,v[0]-v[1]) for k,v in by_inst.items()))
bottom6=rates[:6]; top6=rates[-6:]
overdue=billed-collected
bottom_overdue=sum(x[2] for x in bottom6)
by_prog=defaultdict(lambda:[0,0])
for r in rows:
    by_prog[r["programme"]][0]+=r["billed"]; by_prog[r["programme"]][1]+=r["collected"]
prog_rates={k:round(100*v[1]/v[0],1) for k,v in by_prog.items()}
worst_prog=min(prog_rates,key=prog_rates.get); best_prog=max(prog_rates,key=prog_rates.get)
summary={
 "data":"simulated student-term records","records":len(rows),"institutions":24,"programmes":6,"terms":6,
 "overall_collection_pct":round(100*collected/billed,1),
 "bottom_quartile_institution_collection_pct":round(100*statistics.mean(x[0] for x in bottom6),1),
 "top_quartile_institution_collection_pct":round(100*statistics.mean(x[0] for x in top6),1),
 "overdue_share_from_bottom_6_institutions_pct":round(100*bottom_overdue/overdue,1),
 "programme_collection_pct":prog_rates,
 "worst_programme":worst_prog,"best_programme":best_prog,
 "programme_gap_pp":round(prog_rates[best_prog]-prog_rates[worst_prog],1),
}
print(json.dumps(summary,indent=2))
with open("summary.json","w") as f: json.dump(summary,f,indent=2)
