# Corporate Working-Capital and Leverage Stress Review

Credit review of 20 large listed corporates from SEC EDGAR filings: liquidity,
leverage, interest cover under EBIT stress, and Altman Z'' zone.

## Data
SEC EDGAR company facts API (public 10-K filings):
https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json
Latest fiscal year per company (mostly FY2025, year-ends in data file).
Run: `python3 working_capital_stress.py` (needs internet, sets a User-Agent).

## Method
Current ratio, working capital, liabilities/equity, EBIT/interest cover, cover
after EBIT falls 20% and 40%, and Altman Z'' = 6.56X1 + 3.26X2 + 6.72X3 + 1.05X4
(working capital, retained earnings, EBIT, equity/liabilities, all scaled by
assets except X4). Zones: Safe above 2.6, Grey 1.1 to 2.6, Distress below 1.1.
All inputs taken at the same fiscal year-end per company.

## Findings
- 10 Safe, 5 Grey, 5 Distress. Distress: American Airlines (-1.56), Delta (0.03),
  Carnival (0.09), Ford (0.38), AT&T (0.88).
- 6 of 20 run negative working capital, including Walmart (-$22.6bn) and
  Delta (-$16.7bn); in retail that is a supplier-funded model, in airlines it
  sits with thin equity, so the same ratio needs different credit judgement.
- At EBIT down 20%, 7 of the 15 companies with disclosed interest fall below
  3x cover (Boeing 1.24x, Carnival 2.66x, AT&T 2.84x among them).
- Boeing liabilities/equity is 29.8x and Ford 7.0x, yet both show current
  ratios above 1.1: short-term liquidity can look fine while solvency is weak.

## Files
- working_capital_stress.py, data/working_capital_stress.csv

## Limitations
Z'' is not calibrated for airlines, retail or financial subsidiaries inside
autos (Ford/GM finance arms inflate leverage). Interest tags differ by filer,
so cover is missing for 5 companies rather than estimated. Book equity is
distorted by buybacks (Apple, McDonald's style balance sheets). Screening
tool for review priority, not a lending decision.
