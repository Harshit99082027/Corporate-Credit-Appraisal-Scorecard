# Navi Credit Risk Projects (simulated data)

Three credit risk analytics projects on simulated lending data, built for a
credit portfolio and model risk role. All numbers are from
`credit_risk_analysis.py` (seed 42); no real customer data.

1. **Vintage Roll-Rate Early Warning** - MOB3 DPD30 rate across 12 monthly
   cohorts correlates 0.95 with eventual 12-month loss rate; worst 3 cohorts
   carry 30.7% of total loss. Early vintage signals justify intervention
   months before losses crystallise.
2. **Credit Model Monitoring and Validation** - score PSI reaches only
   0.076 by quarter 4 (below the usual 0.10 watch threshold) while AUC
   decays 0.812 to 0.743. PSI alone misses concept drift; performance
   monitoring must sit beside population stability checks.
3. **Underwriting Cut-Off and Loss Forecasting Stress** - raising cut-off
   620 to 640 cuts approval 66.6% to 55.6% for bad rate 4.96% to 4.10%;
   the low approved band is 16.5% of approvals but 38.2% of stressed
   expected loss (base Rs10.9cr to stress Rs14.9cr, +36.4%).
