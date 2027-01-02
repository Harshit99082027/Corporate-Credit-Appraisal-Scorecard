# Control Effectiveness Testing and Deficiency Severity Grader (simulated)

Simulated control-testing analytics for a payments control environment. No real
company, customer or American Express data is used. All records are generated
in `analysis.py` with a fixed seed and stated assumptions.

## Question
Which controls fail most often, how severe are the deficiencies, and where
should retesting and remediation focus first?

## Method
- Simulate 240 controls across payments, onboarding, access, reconciliation
  and reporting families, each tested 4 times in a year (960 tests).
- Each control has a true failure propensity driven by manual steps, evidence
  quality and owner change; a test fails with that probability.
- Grade deficiencies by failure count and inherent risk: effective, deficiency,
  significant deficiency, material weakness proxy.
- Risk-weighted failure score = failures x inherent risk weight.
- Scenario: automate evidence capture for manual controls, cutting their
  failure propensity by a stated 40% in simulation.

## Run
`python3 analysis.py` writes `summary.json` beside this file.

## Limits
Simulated only. Severity grades are an analytical proxy, not an audit opinion
or a regulatory classification. Assumptions are in the code for interview
discussion.
