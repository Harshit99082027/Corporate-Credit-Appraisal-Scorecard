# Covenant Headroom Early-Warning Tracker for Structured Lending (simulated)

**Status:** Simulated data only. No real borrowers or bank data.

## Question
Can covenant headroom trends flag structured-lending borrowers for watchlist and annual review before a covenant test actually fails?

## Method
`analysis.py` simulates 36 borrowers over 8 quarters (288 observations). Covenants: leverage at most 4.5x, interest cover at least 2.5x, DSCR at least 1.20x, liquidity at least USD 5m. Headroom is distance to each covenant as a percentage; the binding covenant is the smallest headroom. Below 0% is breach, below 15% is watchlist. Next-quarter headroom is projected from the last 4-quarter trend.

## Findings (actual run, see `summary.json`)
- By quarter 8, 7 borrowers breach and 4 sit on watchlist: 11 of 36 flagged, covering USD 307.9m of USD 873.3m loans, so reviews should be prioritised by exposure.
- Leverage is the binding covenant for 6 of 11 flagged borrowers, ahead of DSCR (2), interest cover (2) and liquidity (1).
- 1 further borrower is projected to breach next quarter, and 6 borrowers are deteriorating by more than 3pp of headroom per quarter: a forward watchlist, not just a test-date report.
- Median minimum headroom is 33.5%, so portfolio averages hide the flagged tail.

## Outputs
`covenant_panel.csv`, `latest_watchlist.csv`, `summary.json`.

## Limitations
Linear trend projection, no cure rights, waivers or sponsor support. Run: `python3 analysis.py` (numpy, pandas).
