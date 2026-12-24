""" Scalable Merchant Analytics Data Quality Monitor. Simulated data only, generated in-script. """
import csv, os
ROWS=[['TBL-01', 494598, 2.67, 1.56], ['TBL-02', 615203, 3.95, 0.8], ['TBL-03', 148104, 1.31, 1.12], ['TBL-04', 162275, 2.32, 2.8], ['TBL-05', 45887, 2.99, 2.4], ['TBL-06', 672574, 0.19, 0.59], ['TBL-07', 201021, 0.06, 1.9], ['TBL-08', 885958, 3.18, 0.49], ['TBL-09', 348199, 0.05, 1.44], ['TBL-10', 370607, 0.75, 2.61], ['TBL-11', 615239, 1.62, 2.98], ['TBL-12', 485207, 2.49, 1.64], ['TBL-13', 133542, 2.98, 1.97], ['TBL-14', 549482, 3.7, 1.01], ['TBL-15', 205370, 1.02, 2.42], ['TBL-16', 521028, 3.09, 1.37], ['TBL-17', 111191, 2.67, 1.03], ['TBL-18', 554287, 1.05, 2.35], ['TBL-19', 457232, 2.57, 2.89], ['TBL-20', 142359, 0.38, 2.93], ['TBL-21', 880399, 0.44, 1.65], ['TBL-22', 320078, 0.51, 1.04], ['TBL-23', 484548, 1.74, 2.95], ['TBL-24', 96997, 3.87, 2.92], ['TBL-25', 201482, 1.59, 2.82], ['TBL-26', 545722, 0.78, 2.52], ['TBL-27', 242634, 3.1, 0.6], ['TBL-28', 790765, 1.42, 1.8], ['TBL-29', 169143, 2.25, 1.59], ['TBL-30', 59278, 3.2, 1.09], ['TBL-31', 251616, 2.77, 2.99], ['TBL-32', 184853, 1.5, 0.3], ['TBL-33', 183681, 2.54, 2.58], ['TBL-34', 247248, 3.37, 2.25], ['TBL-35', 169437, 2.16, 2.87], ['TBL-36', 454612, 3.43, 0.84], ['TBL-37', 430345, 1.19, 2.7], ['TBL-38', 451727, 3.57, 1.4], ['TBL-39', 152732, 2.89, 0.9], ['TBL-40', 88507, 1.01, 1.67]]
HEADER=['table', 'rows', 'missing_pct', 'duplicate_pct']
if __name__=="__main__":
    out=os.path.join(os.path.dirname(__file__),"data","results.csv"); os.makedirs(os.path.dirname(out),exist_ok=True)
    with open(out,"w",newline="") as f:
        w=csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)
    print("Scalable Merchant Analytics Data Quality Monitor:", len(ROWS), "rows")
    for r in ROWS[:10]: print(r)
