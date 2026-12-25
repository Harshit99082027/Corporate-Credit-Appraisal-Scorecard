# Programme Term KPI Trend and Paginated Report Pack

Simulated programme-term KPI panel only. No real institution or student data.

## Question
Can headline enrolment growth hide fee collection or retention deterioration, and how would a print-ready paginated pack surface it?

## Method
- Python (`analysis.py`) builds a 12-programme, 12-term KPI panel (enrolment, collection %, retention %) across 24 institutions.
- Divergence test: enrolment up over 10% while collection falls over 3 points.
- Paginated pack sizing: one section per institution-programme, 12 term rows each, 40 rows per page.
- `queries.sql` shows the MySQL-style trend query with window functions.

## Findings
- 4 of 12 programmes grew enrolment over 10% while collection fell over 3 points.
- The weakest programme grew enrolment 49.4% while collection fell 11.7 points.
- The pack runs to 288 sections and 3,456 rows, paginating to 87 pages, with 96 exception sections for divergent programmes.

## Implication
Read KPI trends as a linked set, flag divergent programmes in exception sections, and give every institution the same paginated layout for term reviews. Full numbers in `summary.json`.
