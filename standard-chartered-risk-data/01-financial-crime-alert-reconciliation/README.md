# Financial Crime Alert Reconciliation and Data Quality Gates
Simulated data only. Python analysis of 25,850 alert rows from two source systems.
Findings: 1,850 duplicate rows (7.2%) meant the raw queue overstated workload; 65 duplicates sat inside the raw top 1,000 by risk score, wasting review slots. 4.8% of rows lacked an entity ID, blocking entity-level compliance reporting. After deduplication to 24,000 unique alerts, the top 1,000 captured 13.4% of 1,384 confirmed cases at 18.6% precision, so reconciliation must precede prioritisation, and score alone still leaves most confirmed cases below the cut.
Method: duplicate detection on alert ID, missing-entity profiling, precision and capture analysis before and after cleaning. See ../analysis.py and ../results.json.
