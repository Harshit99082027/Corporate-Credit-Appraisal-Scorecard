""" Merchant Acceptance Growth and Investment Optimiser. Simulated data only, generated in-script. """
import csv, os
ROWS=[['Retail', 4200, 18.5, 17094.0], ['Travel', 1800, 42, 19656.0], ['Dining', 2600, 12.4, 6125.6], ['Online', 3100, 28.7, 21352.8]]
HEADER=['segment', 'merchants', 'avg_monthly_spend_k', 'margin_pool_k']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Merchant Acceptance Growth and Investment Optimiser:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
