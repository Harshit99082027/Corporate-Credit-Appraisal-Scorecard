# Regulatory and Management Risk Reporting Controls Monitor (simulated)

**Status:** Simulated data only (seed 20270101). No real firm or regulatory data.

## Question
Are daily-to-annual management and regulatory risk reports complete, timely
and break-free enough to submit, and where do controls fail first?

## Method
`analysis.py` simulates 42 reports across daily, weekly, monthly, quarterly
and annual frequencies (880 submission cycles), scoring each cycle on
completeness, timeliness and open breaks. A cycle is submission-ready only if
completeness is at least 98%, timeliness at least 97% and open breaks at most
3. Outputs: `summary.json`, `reporting_controls.csv`, structured for a Power
BI control dashboard by frequency, domain, owner team and criticality.

## Findings (computed)
- 90.7% of 880 cycles (798) were submission-ready; 82 cycles were held back
  by at least one control, so a single readiness gate would have stopped
  roughly 1 in 11 submissions for remediation first.
- 21 held cycles were high-criticality, the escalation list that matters most
  for regulatory deadlines.
- Daily reporting was strongest at 91.0% ready (720 cycles); weekly lagged at
  88.9%, suggesting less frequent reports get less control attention.
- 835 total open breaks across the period show break ageing, not headline
  completeness, is the binding constraint.

## Relevance
Accurate, timely management and regulatory reporting, robust monitoring and
data controls, and systematic workflows across financial and non-financial
risk. Tools: Python, Power BI-ready control tables.
