""" Capital Ratio Stress Scenario Forecaster. Simulated data only, generated in-script. """
import csv, os
ROWS=[['Baseline', 13.8, 1240, 171.1], ['Adverse', 12.1, 1310, 158.5], ['Severely Adverse', 10.4, 1395, 145.1]]
HEADER=['scenario', 'capital_ratio_pct', 'rwa_bn', 'capital_bn']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Capital Ratio Stress Scenario Forecaster:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
