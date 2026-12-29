"""
Payouts Success Rate and API Failure RCA
Simulated data only; fixed seed; standard library only.
"""
import random, collections
random.seed(64408)
rails={"UPI":(0.72,0.982),"IMPS":(0.18,0.971),"NEFT":(0.10,0.958)}
merchants=420; txns=180000; fails=collections.Counter(); total=collections.Counter(); value_fail=0.0; value_total=0.0
for i in range(txns):
    r=random.random(); rail="UPI" if r<0.72 else "IMPS" if r<0.90 else "NEFT"
    amt=random.lognormvariate(8.2,0.9); value_total+=amt; total[rail]+=1
    # Tuesday dip for one bank route
    p=rails[rail][1]-(0.018 if i%7==2 and rail=="IMPS" else 0)
    if random.random()>p:
        code=random.choices(["bank_timeout","beneficiary_error","insufficient_balance","api_validation"],weights=[46,24,18,12])[0]
        fails[code]+=1; value_fail+=amt
failed=sum(fails.values())
print(f"merchants={merchants} txns={txns} success_rate={(1-failed/txns)*100:.2f}% failed={failed}")
for k,v in fails.most_common(): print(k, v, f"{v/failed*100:.1f}% of failures")
print(f"value_at_risk_pct={value_fail/value_total*100:.2f}%")
# fixing half of bank timeouts
print(f"recoverable_success_pp={fails['bank_timeout']*0.5/txns*100:.2f}")
