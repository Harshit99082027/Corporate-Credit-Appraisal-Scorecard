# Audit Issue Ageing and Remediation Escalation Tracker (simulated)

Simulated audit and control issue management analytics. No real company,
customer or American Express data is used. All records are generated in
`analysis.py` with a fixed seed and stated assumptions.

## Question
Which open issues are ageing past due date, which owners carry the overdue
high-severity load, and what would earlier escalation change?

## Method
- Simulate 360 issues with severity, owner team, open date, due date and
  closure behaviour; snapshot at day 365.
- Ageing buckets: current, 1-30, 31-90 and over 90 days overdue.
- Overdue high-severity share and repeat-finding rate by team.
- Scenario: escalation at 30 days overdue for high severity, assumed to close
  55% of those issues within the next 30 days in simulation.

## Run
`python3 analysis.py` writes `summary.json` beside this file.

## Limits
Simulated only. Closure assumptions are illustrative and stated in code, not
observed remediation performance.
