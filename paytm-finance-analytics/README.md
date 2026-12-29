# Payments Finance Analytics (Simulated)
Simulated data, fixed seed. Run `python3 paytm_finance_analysis.py`.
1. Settlement reconciliation: 2.21% of 80,000 transactions break, 0.83% value at risk; missing settlements 0.6% of volume carry 71.3% of break value. Completeness before fee accuracy.
2. Unit economics: PG 42.7% and Cards 37.9% of margin on 35% volume; UPI 5.2% margin on 55% volume. 5pp mix shift Cards to UPI cuts margin 9.0% at flat volume, so volume growth can hide margin dilution.
3. Revenue forecasting: trend forecast MAPE 10.1%, bias -9.3%; driver-based volume x take-rate MAPE 2.5%. Forecast drivers, not revenue directly.
