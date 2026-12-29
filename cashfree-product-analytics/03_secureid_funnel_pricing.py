"""
SecureID Verification Funnel Fraud Catch and Pricing Sizing
Simulated data only; fixed seed; standard library only.
"""
import random
random.seed(1401)
checks=95000; fraud_rate=0.018; tp=fp=fn=tn=0; revenue=0.0
for i in range(checks):
    fraud=random.random()<fraud_rate
    flagged=random.random()<(0.86 if fraud else 0.031)
    if fraud and flagged: tp+=1
    elif fraud: fn+=1
    elif flagged: fp+=1
    else: tn+=1
    revenue+=14 if i%3 else 9  # simulated blended price tiers, INR per check
print(f"checks={checks} fraud_prevalence={fraud_rate*100:.1f}% catch_rate={tp/(tp+fn)*100:.1f}% false_positive_rate={fp/(fp+tn)*100:.1f}% precision={tp/(tp+fp)*100:.1f}%")
print(f"tp={tp} fp={fp} fn={fn} simulated_revenue_inr={revenue:,.0f}")
print(f"checks_reviewed_per_fraud_caught={(tp+fp)/tp:.1f}")
# 5% price rise, 1.2% volume elasticity loss
print(f"price_plus5_net_revenue_change_pct={(1.05*0.988-1)*100:.2f}%")
