# Credit Line Assignment Economics: Expected Profit by Risk Band (simulated)

Simulated data only (seed 42, 6,000 card accounts). No real customer data. Run `python3 analysis.py`; it writes `summary.json`.

## Method
Accounts carry a PD proxy, annual spend, utilisation and current line. For line multipliers 0.7x to 1.3x, profit per account = interchange and revolving margin on spend/exposure, minus expected credit loss (PD proxy x 60% LGD x exposure) and a capital cost on exposure. Spend responds to line with 0.18 elasticity. Results are averaged within four PD-proxy bands.

## Findings
- Only the lowest band (PD proxy below 8%, 1,753 accounts) earns a line increase: profit per account rises 11.04% at 1.3x versus flat.
- The 8-16% band is marginal (best at 0.7x, only 2.91% above flat), so hold or test small decreases rather than grow lines.
- Above 16% PD proxy, accounts are loss-making at flat lines; for the highest band (889 accounts, 14.82% of the book) a 0.7x line cuts the loss per account by 44.57%.
- Band-optimal assignment lifts simulated portfolio profit 65.34% versus flat lines (INR 22.50 lakh versus INR 13.61 lakh on this book), driven more by loss avoidance than by growth.

## Caveats
Elasticity, margin, LGD and capital cost are stated assumptions, not estimates from real data. A live version would estimate spend elasticity from line-change tests and validate PD calibration by vintage before any customer action.
