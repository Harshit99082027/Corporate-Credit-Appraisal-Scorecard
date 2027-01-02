# Operational Loss and KRI Breach Early-Warning Monitor (simulated)

Simulated operational risk analytics linking key risk indicators (KRIs) to
operational loss events. No real company, customer or American Express data
is used. All records are generated in `analysis.py` with a fixed seed.

## Question
Do KRI breaches precede loss months often enough to act as an early warning,
and which KRI carries the strongest signal?

## Method
- Simulate 36 months across 8 business units (288 unit-months).
- Five KRIs per unit-month: manual overrides, reconciliation breaks, access
  exceptions, vendor SLA misses, complaint spikes; each has an amber/red
  threshold.
- Loss probability and severity rise with the number of red KRIs that month,
  with a one-month lag variant tested as well.
- Compare loss rate in red-breach versus no-breach unit-months and rank KRIs
  by loss rate when red.

## Run
`python3 analysis.py` writes `summary.json` beside this file.

## Limits
Simulated only, with the KRI to loss link built into the assumptions. It shows
monitoring method, not evidence about any real portfolio.
