import csv, os, json
base=os.path.expanduser("~/workspace/goals/finance-analytics-job-hunt-20l-in-hand-target/files/corporate-credit-appraisal")
# FY25 consolidated, Rs crore unless ratio. Sources in README. Derived ratios labelled.
# fields: company,sector,revenue,ebitda,ebitda_margin,net_debt,net_debt_ebitda,debt_equity,interest_cover,current_ratio,pat_margin,source_note
rows=[
["Reliance Industries","Energy/Retail/Telecom",1071174,183422,17.1,117083,0.64,0.41,5.55,1.10,7.6,"RIL FY25 media release/annual report; ratios third-party compiled from filings"],
["Tata Steel","Steel",218543,25802,11.8,82579,3.20,0.90,3.12,0.90,1.5,"Tata Steel Integrated Report FY25 financial highlights (group)"],
["Bharti Airtel","Telecom",172985,98436,56.9,129939,1.32,0.97,None,0.38,19.5,"Airtel FY25 filed statements compiled; EBITDA derived, current ratio stockanalysis FY25"],
["Vodafone Idea","Telecom",43571,18001,41.3,None,19.56,None,0.78,0.56,-62.8,"Equitymaster/ET FY25 consolidated; net debt/EBITDA stockanalysis incl leases, negative equity"],
["UltraTech Cement","Cement",75955,13302,17.5,18499,1.33,0.31,None,None,8.0,"UltraTech FY25 company baseline; net debt/EBITDA 1.33 company series"],
["TCS","IT Services",255324,None,None,None,-0.47,0.10,83.1,2.32,19.0,"TCS FY25; net cash, debt/EBITDA 0.14, current 2.32"],
["Hindustan Unilever","FMCG",61469,None,None,None,None,0.0,100.5,1.30,17.3,"HUL standalone disclosed ratios FY25"],
["Maruti Suzuki","Auto",152913,25179,16.5,-8891,-0.57,0.0,100.3,0.97,9.2,"Maruti FY25 consolidated compiled; net cash"],
["Larsen & Toubro","Infra/EPC",255734,30560,11.9,63233,2.42,1.12,6.69,1.22,6.9,"L&T FY25 filed; ratios compiled, incl financial services debt so leverage overstated vs core"],
["Sun Pharma","Pharma",52578,14594,27.8,None,None,0.03,60.4,2.89,20.9,"Sun Pharma FY25 consolidated; EBITDA ex other income"],
]
def score(r):
    s=0; reasons=[]
    nd=r[6]; ic=r[8]; cr=r[9]; de=r[7]; pm=r[10]
    # leverage 30
    if nd is not None:
        s+= 30 if nd<0 else 27 if nd<1 else 22 if nd<2 else 16 if nd<3 else 10 if nd<4 else 2
    elif de is not None:
        s+= 28 if de<0.1 else 22 if de<0.5 else 12
    # coverage 25
    if ic is not None:
        s+= 25 if ic>10 else 20 if ic>5 else 14 if ic>3 else 8 if ic>1.5 else 0
    else: s+=15
    # liquidity 20 (sector-aware note: telecom/auto negative WC normal)
    if cr is not None:
        s+= 20 if cr>=1.5 else 16 if cr>=1.1 else 12 if cr>=0.9 else 7 if cr>=0.6 else 3
    else: s+=12
    # profitability 15
    s+= 15 if pm>15 else 12 if pm>8 else 8 if pm>3 else 4 if pm>0 else 0
    # margin 10
    m=r[4]
    s+= 10 if (m or 0)>25 else 8 if (m or 0)>15 else 6 if (m or 0)>10 else 5
    return s
for r in rows:
    r.append(score(r))
    r.append("GO" if r[-1]>=70 else "GO WITH CONDITIONS" if r[-1]>=50 else "NO-GO / WATCH")
rows_sorted=sorted(rows,key=lambda x:-x[-2])
with open(f"{base}/data/credit_scorecard.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["Company","Sector","Revenue_RsCr_FY25","EBITDA_RsCr","EBITDA_margin_%","NetDebt_RsCr","NetDebt_EBITDA_x","Debt_Equity_x","InterestCover_x","CurrentRatio_x","PAT_margin_%","Source_note","Score_100","Recommendation"]); w.writerows(rows_sorted)
# stress: EBITDA -20%, rates +200bps proxy interest cover scaled
stress=[]
for r in rows_sorted:
    nd=r[6]; ic=r[8]
    stress.append([r[0], round(nd/0.8,2) if nd is not None and nd>0 else nd, round(ic*0.8,2) if ic else None, "Breach >4x leverage" if nd and nd/0.8>4 else "Breach cover <1.5x" if ic and ic*0.8<1.5 else "Pass"])
with open(f"{base}/data/stress_test.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["Company","NetDebt_EBITDA_EBITDA_minus20pct","InterestCover_EBIT_minus20pct","Flag"]); w.writerows(stress)
print(json.dumps(rows_sorted,indent=1)); print(stress)
