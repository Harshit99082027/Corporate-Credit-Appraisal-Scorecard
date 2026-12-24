# Entity Reference Data Completeness for Compliance Reporting
Simulated data only. 8,500 entities checked across LEI, country, risk rating, industry code and ownership fields.
Findings: only 46.1% of entities were report-ready with all five fields complete, and incomplete entities carried 54.1% of exposure, so completeness risk is material, not cosmetic. The top decile of incomplete entities by exposure held 44.4% of incomplete exposure, so remediation should be exposure-weighted. 73.5% of incomplete entities missed just one field, making targeted capture a quick win. Ownership (21.5% missing) and LEI (18.3%) were the weakest fields.
Method: field completeness profiling, exposure-weighted readiness, remediation prioritisation. See ../analysis.py and ../results.json.
