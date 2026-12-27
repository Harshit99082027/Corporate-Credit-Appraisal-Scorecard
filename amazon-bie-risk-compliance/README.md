# Business Intelligence for Risk and Compliance

Simulated analysis (no Amazon or seller data) built for business intelligence work in risk and compliance: compliance exception prioritisation, reporting-pipeline data quality, and a seller early-warning score. SQL-style joins and aggregations are mirrored in Python/Pandas so every number is reproducible.

## Findings
- Exception volume is not control quality: a broad flag rule caught 50.7% of simulated breaches but flagged 33.5% of volume at 6.6% precision, while a prioritised cut flagged 11.3% at 8.4% precision and 21.7% recall. Reviewer capacity should be allocated by expected breach density, with the broad rule kept as a monitoring layer, not a work queue. Jurisdiction D new sellers were 0.9% of volume with a 13.9% breach rate against 4.4% overall, so segment concentration, not headline flag counts, should drive second-line oversight. Prioritised cases also breached the 48-hour review SLA at 9.3% versus 3.4%, showing queue design and SLA reporting belong in the same dashboard.
- Small pipeline defects move the KPI unevenly: 2.0% duplicates, 1.1% missing and 3.4% late records distorted reported revenue by +0.82% overall, but Electronics by +1.93% against Grocery at -0.28%. A single global data-quality threshold would pass the total and miss the category error stakeholders actually act on. Dedupe plus median imputation cut distortion to -0.45%, so reconciliation checks should run by category and source before dashboards refresh, not after a stakeholder queries the number.
- An early-warning score ranks risk but does not replace segment context: AUC was 0.615 overall, the top quintile had a 16.7% event rate capturing 32.2% of events against 6.3% in the bottom quintile, yet within-segment AUC fell to 0.552-0.589. Much of the headline lift is segment mix, so self-service reporting must show score performance inside each segment or stakeholders will over-trust the ranking.

## Run
`python3 amazon_bie_analysis.py` (NumPy/Pandas only, deterministic seed).
