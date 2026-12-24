""" Pre-Provision Revenue and Loss Forecast Bridge. Simulated data only, generated in-script. """
import csv, os
ROWS=[['Net interest income', 420, 398], ['Fees', 310, 276], ['Expenses', -380, -372], ['Credit losses', -95, -168], ['PPNR after losses', 255, 134]]
HEADER=['line', 'baseline_m', 'stress_m']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Pre-Provision Revenue and Loss Forecast Bridge:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
