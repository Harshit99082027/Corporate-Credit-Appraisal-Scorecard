"""Corporate working-capital and leverage stress review from SEC EDGAR company facts.
Source: https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json (public filings).
Latest 10-K annual values per company; ratios + EBITDA/interest-cover stress at -20%/-40% EBIT.
"""
import json, urllib.request, pandas as pd, numpy as np, time
COMPANIES={"Apple":320193,"Microsoft":789019,"Ford":37996,"General Motors":1467858,"Boeing":12927,
"GE Aerospace":40545,"AT&T":732717,"Verizon":732712,"Exxon Mobil":34088,"Chevron":93410,
"Walmart":104169,"Amazon":1018724,"Delta Air Lines":27904,"American Airlines":6201,
"Carnival":815097,"Macy's":794367,"Kohl's":885639,"Intel":50863,"Pfizer":78003,"Coca-Cola":21344}
TAGS={"current_assets":["AssetsCurrent"],"current_liabilities":["LiabilitiesCurrent"],"assets":["Assets"],
"equity":["StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest","StockholdersEquity"],
"ebit":["OperatingIncomeLoss","IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest","ProfitLoss"],
"interest":["InterestExpenseNonoperating","InterestExpenseDebt","InterestExpense","InterestAndDebtExpense"],
"retained":["RetainedEarningsAccumulatedDeficit"],"cash":["CashAndCashEquivalentsAtCarryingValue"]}
def rows_for(facts,tags):
    for tag in tags:
        try: units=facts["facts"]["us-gaap"][tag]["units"]["USD"]
        except KeyError: continue
        rows=[u for u in units if u.get("form")=="10-K" and u.get("fp")=="FY"]
        if rows: return rows
    return []
def latest(facts,tags,end=None):
    for tag in tags:
        rows=rows_for(facts,[tag])
        if end: rows=[u for u in rows if u["end"]==end]
        if rows:
            r=max(rows,key=lambda u:u["end"]); return r["val"],r["end"]
    return None,None
def _unused(facts,tags,end=None):
    rows=rows_for(facts,tags)
    if not rows: return None,None
    r=max(rows,key=lambda u:u["end"]); return r["val"],r["end"]
out=[]
for name,cik in COMPANIES.items():
    req=urllib.request.Request(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json",
        headers={"User-Agent":"Harshit Kumar research vatsharsh1004@gmail.com"})
    facts=json.load(urllib.request.urlopen(req,timeout=30)); time.sleep(0.15)
    row={"company":name}
    _,row["fy_end"]=latest(facts,TAGS["assets"])
    for k,tags in TAGS.items(): row[k],_=latest(facts,tags,row["fy_end"])
    row["liabilities"]=(row["assets"]-row["equity"]) if row["assets"] and row["equity"] else None
    out.append(row); print(name,row["fy_end"])
df=pd.DataFrame(out)
df["current_ratio"]=df.current_assets/df.current_liabilities
df["working_capital_bn"]=(df.current_assets-df.current_liabilities)/1e9
df["debt_equity"]=df.liabilities/df.equity
df["interest_cover"]=df.ebit/df.interest
df["cover_ebit_minus20"]=0.8*df.ebit/df.interest
df["cover_ebit_minus40"]=0.6*df.ebit/df.interest
# Altman Z'' (emerging-market / non-manufacturer form): 6.56X1+3.26X2+6.72X3+1.05X4
df["altman_z2"]=6.56*(df.current_assets-df.current_liabilities)/df.assets+3.26*df.retained/df.assets \
    +6.72*df.ebit/df.assets+1.05*df.equity/df.liabilities
df["zone"]=np.where(df.altman_z2>2.6,"Safe",np.where(df.altman_z2>=1.1,"Grey","Distress"))
df=df.sort_values("altman_z2")
cols=["company","fy_end","current_ratio","working_capital_bn","debt_equity","interest_cover",
      "cover_ebit_minus20","cover_ebit_minus40","altman_z2","zone"]
print(df[cols].round(2).to_string(index=False))
df[cols].round(3).to_csv("data/working_capital_stress.csv",index=False)
print(df.zone.value_counts().to_dict(), "negative WC:", int((df.working_capital_bn<0).sum()),
      "cover<3x at -20% EBIT:", int((df.cover_ebit_minus20<3).sum()))
