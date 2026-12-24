# Risk Dashboard KPI Exception and Stale-Feed Monitor
Simulated data only. 2,160 daily KPI observations (12 KPIs, 180 days) for a CFCR-style risk dashboard.
Findings: only 2.9% of observations breached the exception threshold, but 23.8% of those 63 exceptions coincided with stale feeds, so nearly a quarter of dashboard alarms were data problems, not risk movement. The top 3 KPIs produced 38.1% of exceptions, concentrating remediation. Separating stale-feed exceptions from true exceptions (48) prevents stakeholders chasing false risk signals.
Method: threshold exception rules, stale-feed flagging, concentration analysis. See ../analysis.py and ../results.json.
