""" Channel CAC Payback and Acquisition Budget Optimiser. Simulated data only, generated in-script. """
import csv, os
ROWS=[['Organic', 180, 42, 23.3, 1.1], ['Referral', 320, 58, 18.1, 1.4], ['Paid Search', 940, 71, 7.6, 3.3], ['Affiliates', 610, 49, 8.0, 3.1], ['Social', 780, 44, 5.6, 4.4]]
HEADER=['channel', 'cac_inr', 'monthly_ltv_inr', 'ltv_cac_x100', 'payback_months']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Channel CAC Payback and Acquisition Budget Optimiser:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
