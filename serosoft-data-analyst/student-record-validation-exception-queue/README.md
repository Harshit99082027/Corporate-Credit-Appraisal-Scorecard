# Student Record Validation Rules and Exception Queue

Simulated education-ERP data only. No real institution or student data.

## Question
How much student-record messiness reaches reporting, and how much can be cleaned automatically before a dashboard refresh?

## Method
- Python (`analysis.py`) applies 8 validation rules to 48,000 simulated student records: missing contact, duplicate student ID, invalid programme code, fee mismatch, admission date inconsistency, orphan institution ID, invalid email format and term status conflict.
- Exceptions split into auto-fixable formatting issues and an owner-routed queue needing judgement.
- `queries.sql` shows MySQL-style validation checks.

## Findings
- 9.8% of records failed at least one rule, producing 4,913 exceptions.
- Just 3 rules caused 63.4% of exceptions, led by invalid email format, missing contact and fee mismatch.
- 47.3% of exceptions were auto-fixable, leaving a 2,588-record residual queue (5.4% of records).

## Implication
Run validation in MySQL before refresh, fix source entry for the top 3 fields first, and route only judgement cases to owners. Full numbers in `summary.json`.
