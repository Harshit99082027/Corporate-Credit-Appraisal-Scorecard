# Revenue Operations Finance Controls (Simulated)

Three decision problems from a global revenue operations desk, modelled on
simulated data with a fixed seed. No real client data is used.
Run `python3 visa_finance_analysis.py` (NumPy only) to reproduce every number.

## 1. Client submission reconciliation and break RCA
12,000 simulated submissions: reported volumes, fee tiers and FX rates are
independently recomputed against expected fees.
- 2.51% of submissions break reconciliation; 1.18% of expected fees at risk.
- Missing submissions: 0.71% of volume but 61.2% of break value.
- Wrong fee tiers: 32.8% of break value. Stale FX: 1.74% of submissions,
  only 6.6% of break value.
**Insight:** completeness checks outrank rate checks. Recompute, do not accept.

## 2. SOX journal entry QA and control sampling
8,000 simulated journals, manual vs automated.
- Error rate 3.99% manual vs 0.76% automated; 73.2% of errors are manual.
- Sampling 299 manual journals expects 11.9 errors vs 5.6 random;
  299 detects a 1% error rate at 95% confidence.
**Insight:** size QA to risk, and automate manual journals to remove error
at source rather than only catching it after posting.

## 3. Pre-bill variance and prior-quarter adjustment review
300 simulated clients; gross vs net variance and concentration.
- 7.04% gross variance hid behind 1.08% net variance.
- Top 30 clients drive 52.0% of variance; top 15 drive 34.6%.
- Quarterly pre-bill variance SD 0.29% over 40 quarters sets an escalation band.
**Insight:** chase gross movements and concentrated movers; offsetting errors
cancel in totals and survive into billing.
