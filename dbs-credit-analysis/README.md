# DBS Credit Analysis: Simulated Corporate Credit Analytics

Seeded synthetic data only. No real DBS, borrower, or bureau data is used. Run each script with `python3 <file>.py` (numpy and pandas only); every number below is printed by the code.

## 01 Digital-economy credit memo scorecard (`01_credit_memo_scorecard.py`)
1,200 simulated corporate borrowers scored on EBITDA margin, leverage, DSCR, cash runway, customer concentration and revenue growth; AUC 0.705, overall default 3.5%. The Watch band is 4.5% of borrowers with 14.81% default, 4.5x leverage and 0.96x DSCR, versus Strong at 0.75% default, 1.3x leverage and 1.99x DSCR. The 54-borrower watchlist captures 19.05% of all defaults.
Decision: use the scorecard to triage credit memos, conditioning Watch approvals on leverage and DSCR covenants rather than headline growth.

## 02 Early-warning and covenant trigger monitor (`02_early_warning_monitor.py`)
900 simulated borrowers, 26.89% stress rate. A trigger set (utilisation over 100%, delay over 20 days, DSCR under 1.1x, leverage over 4x, overdue) flags 60.33% of borrowers with 80.99% sensitivity and 36.1% precision; stress among unflagged borrowers is 12.89%. Borrowers with two or more triggers are 19.89% of the book with 49.16% stress, capturing 36.36% of stressed names. Overdue (47.22% stress) and excess utilisation (46.84%) are the sharpest single triggers.
Decision: escalate two-trigger borrowers for review and regularisation first; single soft triggers go to enhanced monitoring.

## 03 Working-capital facility stress sizing (`03_working_capital_stress.py`)
700 simulated borrowers. Median cash conversion cycle is 57 days, median working-capital need Rs 8.7 crore and 90th percentile Rs 28.4 crore. Under downside stress (DSO +20 days, revenue -15%, margin -300 bp) median CCC stretches to 77 days and median need rises 13.5%; 48.29% of borrowers face a facility shortfall (median Rs 1.0 crore) despite 15% headroom over base need. Debt-service breach under stress is 41.49% when CCC exceeds 90 days versus 27.17% at 45 days or less.
Decision: size facilities to stressed CCC, not base CCC, and covenant DSO/CCC for long-cycle borrowers.

## Limitations
Borrower financials and stress parameters are illustrative simulations stated in code, not DBS portfolio data.
