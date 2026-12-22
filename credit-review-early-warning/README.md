# Credit Review Early-Warning Watchlist

Tiered credit-review queue built on 30,000 real credit-card clients, so reviewers
work the riskiest accounts first instead of reviewing the whole book.

## Data
UCI Machine Learning Repository, Default of Credit Card Clients (Yeh and Lien, 2009),
Taiwan, April to September 2005. Download:
https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip
Convert the .xls to CSV, then run: `python3 early_warning.py <csv-path>`

## Method
Features: utilisation (bill / limit), repayment ratio (payment / bill), and maximum
repayment delay over six months (PAY_0 to PAY_6). Segments are scored by realised
default rate next month (book average 22.1%). Watchlist tiers:
- RED: current delay of 2+ months (PAY_0 >= 2)
- AMBER: delayed 2+ months in the last six and repaid under 10% of the bill

## Findings
- RED: 3,130 clients (10.4% of book), 69.6% default vs 16.6% for the rest.
- AMBER: 3,383 clients (11.3%), 33.7% default.
- RED + AMBER together: 21.7% of the book holding 50.0% of all defaults,
  50.9% default rate vs 14.1% outside the watchlist.
- Delay dominates: default rises from 10.8% (never delayed) to 43.6% at
  2 months delayed and 62.2% at 3 months. Utilisation alone is weak
  (26.3% above 90% utilised vs 18.3% below 30%).
- Low limits default more: 36.1% under NT$50k limit vs 13.7% at NT$300k+,
  consistent with tighter limits already being set on weaker clients.

## Files
- early_warning.py, data/segments.csv, data/watchlist.csv

## Limitations
2005 Taiwan retail data, not Indian corporate lending; thresholds need
recalibration on the lender's own book. Rule-based triage, not a PD model.
No cost-of-review or recovery data, so no economic optimum is claimed.
