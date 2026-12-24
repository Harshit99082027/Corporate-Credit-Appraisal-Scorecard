""" Category AOP Variance and Outlook Bridge. Simulated data only, generated in-script. """
import csv, os
ROWS=[['Consumer Payments', 169.5, 140.3, -17.2], ['Merchant Payments', 118.5, 105.1, -11.3], ['Lending', 183.1, 187.3, 2.3], ['Insurance', 204.9, 173.4, -15.4], ['Wealth', 139.1, 115.3, -17.1]]
HEADER=['category', 'aop_cr', 'actual_cr', 'variance_pct']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Category AOP Variance and Outlook Bridge:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
