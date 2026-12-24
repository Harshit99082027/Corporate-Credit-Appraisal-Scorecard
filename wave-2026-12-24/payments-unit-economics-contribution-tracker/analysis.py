""" Payments Unit Economics Contribution Tracker. Simulated data only, generated in-script. """
import csv, os
ROWS=[['UPI P2M', 12.4, 9.1, 3.3, 26.6], ['Bill Pay', 18.2, 11.4, 6.8, 37.4], ['Recharge', 9.6, 7.8, 1.8, 18.8], ['Lending Referral', 142, 96, 46, 32.4], ['Insurance', 88, 61, 27, 30.7]]
HEADER=['product', 'revenue_per_txn', 'cost_per_txn', 'contribution', 'margin_pct']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Payments Unit Economics Contribution Tracker:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
