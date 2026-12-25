# API Marketplace Analytics (simulated)

Three analyses for a marketplace Data Analyst role. All data is simulated; run `marketplace_analytics.py` to reproduce every number.

## Findings
1. **Concentration:** top 1% of 4,200 simulated APIs earn 25.5% of revenue and top 5% earn 51.3%, while 14.3% of the catalogue earns 0.52%. Catalogue growth is not revenue growth; provider success and discovery should weight the head, and tail APIs need activation or pruning.
2. **Billing reconciliation:** duplicates 1.8%, missing 1.1%, overbilled 0.7% of 180,000 records. Net leakage is only 28.9% of gross breaks because errors offset, so netting hides customer-level billing errors. Reconcile gross, by account.
3. **Search experiment:** ranking change lifted subscribe conversion 6.5% to 7.2% (+0.68pp, 10.4% relative, z=3.29) with complaints guardrail +0.28pp to watch. Zero-result searches are 14.1% and convert 2.9% vs 7.5%, so zero-result repair is the bigger growth lever.

## Method
Python, NumPy, simulated usage/billing/session data, seeded for reproducibility. SQL/Power BI equivalents: window-function concentration shares, full-outer-join reconciliation, two-proportion z-test.
