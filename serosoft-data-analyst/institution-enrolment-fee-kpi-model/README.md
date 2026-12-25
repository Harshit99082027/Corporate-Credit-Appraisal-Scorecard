# Institution Enrolment-to-Fee Collection KPI Model

Simulated education-ERP data only. No real institution or student data.

## Question
Does fee collection vary more by institution or by programme, and where should a KPI dashboard focus follow-up?

## Method
- Python (`analysis.py`) generates 32,450 simulated student-term records across 24 institutions, 6 programmes and 6 terms.
- KPI definitions mirror a Power BI model: fee collection %, overdue amount, institution quartile, programme and term cuts.
- `queries.sql` shows the MySQL-style queries behind those KPIs.

## Findings
- Overall collection was 77.6%, hiding a 14.0 point gap between top-quartile institutions (83.5%) and bottom-quartile institutions (69.5%).
- The bottom 6 of 24 institutions produced 34.1% of all overdue fees.
- Programme collection rates differed by only 0.6 points, so institution process, not programme mix, drives collection.

## Implication
Rank institutions first in the dashboard, alert on the bottom quartile, and keep programme and term as secondary cuts. Full numbers in `summary.json`.
