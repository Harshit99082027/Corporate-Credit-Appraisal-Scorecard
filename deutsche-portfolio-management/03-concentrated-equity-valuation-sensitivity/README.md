# Concentrated Equity Collateral Valuation Sensitivity (simulated)

**Status:** Simulated data only. No real companies, valuations or bank data.

## Question
When a structured loan is secured by concentrated private equity, how far apart are DCF, trading comps and transaction multiples, and what LTV does the downside value really imply?

## Method
`analysis.py` values 12 simulated private companies three ways: 5-year DCF (WACC 10-14%, terminal growth 2-3.5%, downside WACC +200bp and growth -4pp), trading comps at 7-13x EV/EBITDA, and transaction multiples at a 5-25% premium to comps. Blended value weights DCF 50%, comps 30%, transactions 20%. Downside collateral value is the lower of downside DCF and comps less 20%. Loans are sized at 28-45% of blended value.

## Findings (actual run, see `summary.json`)
- Blended value totals USD 5,967.7m against downside collateral value of USD 3,808.3m, a 36.2% downside haircut: advance rates should be set off downside value.
- Median spread across the three methods is 24.4% of blended value, widest 69.7%: single-method valuation is unsafe for concentrated share collateral.
- Median LTV is 34.9% on blended value but 55.0% on downside value, and 4 of 12 loans exceed 60% downside LTV, which is the credit committee conversation.

## Outputs
`valuation_sensitivity.csv`, `summary.json`.

## Limitations
Simulated cash flows and multiples, no control or marketability discount calibration, no debt-like items. Run: `python3 analysis.py` (numpy, pandas).
