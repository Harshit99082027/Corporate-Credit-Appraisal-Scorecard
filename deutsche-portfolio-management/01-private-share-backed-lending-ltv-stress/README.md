# Private Share-Backed Lending Collateral Haircut and LTV Stress Monitor (simulated)

**Status:** Simulated data only. No real borrowers, collateral or bank data.

## Question
In wealth-management structured lending secured by private company shares, listed securities and real estate, how much collateral top-up does stress demand, and which collateral type drives margin-call risk?

## Method
`analysis.py` simulates 48 structured loans (USD 1,023.0m). Haircuts are 35-55% for private shares, 15-30% for listed securities and 25-40% for real estate, plus 5-10pp where single-name concentration exceeds 50-70%. LTV is measured on haircut-adjusted collateral. Adverse stress cuts private shares 25%, listed 18%, real estate 12%; severe cuts 45%, 32% and 25%. Breach is LTV above 75%; top-up restores 75%.

## Findings (actual run, see `summary.json`)
- Median base LTV 48.9%, maximum 59.7%: the book looks comfortable before stress.
- Adverse stress breaches 5 loans (USD 77.5m) needing USD 3.9m top-up; severe stress breaches 35 of 48 loans (USD 746.6m) needing USD 138.2m top-up.
- 27 of 29 private share-backed loans breach under severe stress, versus 8 of 19 listed and real estate loans: illiquid concentrated collateral is the tail risk.
- 19 loans hold over 70% single-name concentration, so concentration add-on haircuts matter before approval, not after a margin call.

## Outputs
`loan_collateral_stress.csv`, `scenario_summary.csv`, `summary.json`.

## Limitations
Static shocks, no correlation or forced-sale discount dynamics, no borrower cash top-up capacity. Run: `python3 analysis.py` (numpy, pandas).
