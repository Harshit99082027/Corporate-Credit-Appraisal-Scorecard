# CPM Business Intelligence Analytics (Simulated)
Simulated data, fixed seed. Run `python3 goldman_cpm_analysis.py`.
1. Expense reporting integrity: duplicates are 1.80% of 24,000 records and 1.86% of value; reported spend is distorted 2.52%. Insight: deduplication and manual-adjustment controls precede dashboard design.
2. Driver-based expense forecast: headcount x cost-per-head MAPE 1.16% vs trend 1.74%, bias -0.13% vs -1.68%. Insight: planning drivers explain spend better than extrapolating totals.
3. Third-party risk concentration: top 30 of 450 vendors hold 38.0% of spend and 40.1% of risk-weighted exposure; 4 critical high-risk vendors hold 1.57% of spend. Insight: governance should follow concentration and criticality, not vendor count.
