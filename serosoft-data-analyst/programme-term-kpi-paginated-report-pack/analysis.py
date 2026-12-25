"""Programme Term KPI Trend and Paginated Report Pack.
Simulated programme-term KPI panel only. Tests whether headline enrolment growth
hides collection or retention deterioration, then sizes a paginated, print-ready
report pack (one section per institution-programme, fixed rows per page).
"""
import random, json, math
from collections import defaultdict
random.seed(11)
programmes=[f"PROG{i:02d}" for i in range(1,13)]
terms=12; institutions=24
panel=[]
for prog in programmes:
    growth=random.uniform(-0.01,0.045)          # enrolment trend per term
    collect_drift=random.uniform(-0.012,0.006)  # collection trend per term
    retain_drift=random.uniform(-0.008,0.005)
    base_enrol=random.uniform(800,2400); base_coll=random.uniform(0.80,0.93); base_ret=random.uniform(0.78,0.92)
    for t in range(terms):
        seasonal=1+0.06*math.sin(2*math.pi*t/3)
        panel.append({"programme":prog,"term":t+1,
          "enrolment":round(base_enrol*((1+growth)**t)*seasonal),
          "collection_pct":round(100*min(0.98,max(0.6,base_coll+collect_drift*t+random.gauss(0,0.004))),1),
          "retention_pct":round(100*min(0.98,max(0.55,base_ret+retain_drift*t+random.gauss(0,0.004))),1)})
by_prog=defaultdict(list)
for r in panel: by_prog[r["programme"]].append(r)
divergent=[]; enrol_change={}; coll_change={}
for prog,rs in by_prog.items():
    rs.sort(key=lambda x:x["term"])
    e=100*(rs[-1]["enrolment"]/rs[0]["enrolment"]-1); c=rs[-1]["collection_pct"]-rs[0]["collection_pct"]
    enrol_change[prog]=round(e,1); coll_change[prog]=round(c,1)
    if e>10 and c<-3: divergent.append(prog)
# paginated pack sizing: institution x programme sections, 12 term rows each, 40 rows/page
sections=institutions*len(programmes); rows=sections*terms; rows_per_page=40
pages=math.ceil(rows/rows_per_page)
# exception pages: sections for divergent programmes only
exception_sections=institutions*len(divergent)
summary={
 "data":"simulated programme-term KPI panel","programmes":len(programmes),"terms":terms,"institutions":institutions,
 "programmes_enrolment_up_over_10pct_but_collection_down_over_3pp":len(divergent),
 "divergent_programmes":divergent,
 "enrolment_change_pct_by_programme":enrol_change,
 "collection_change_pp_by_programme":coll_change,
 "paginated_sections":sections,"report_rows":rows,"rows_per_page":rows_per_page,"paginated_pages":pages,
 "exception_sections_for_divergent_programmes":exception_sections,
}
print(json.dumps(summary,indent=2))
with open("summary.json","w") as f: json.dump(summary,f,indent=2)
