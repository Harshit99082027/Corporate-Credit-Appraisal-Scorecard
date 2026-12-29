"""
LOB Submission Consistency and Forecast Challenge Checks
Simulated data only; fixed seed; standard library only.
"""
import random, statistics
random.seed(23)
subs=[]
for lob in range(14):
    for q in range(4):
        growth=random.gauss(0.05,0.022)
        if lob in (3,9) and q==2: growth+=0.09  # planted optimistic outliers
        expense_ratio=random.gauss(0.64,0.03)
        subs.append((lob,q,growth,expense_ratio))
growths=[s[2] for s in subs]; med=statistics.median(growths); mad=statistics.median([abs(g-med) for g in growths])
flags=[s for s in subs if abs(s[2]-med)>3*1.4826*mad]
breaks=sum(1 for s in subs if s[3]>0.72 or s[3]<0.55)
print(f"submissions={len(subs)} median_growth={med*100:.1f}% growth_outliers_flagged={len(flags)} expense_ratio_breaks={breaks}")
print("flagged_lob_quarters=", [(s[0],s[1],round(s[2]*100,1)) for s in flags])
print(f"clean_submission_rate={(len(subs)-len(flags)-breaks)/len(subs)*100:.1f}%")
