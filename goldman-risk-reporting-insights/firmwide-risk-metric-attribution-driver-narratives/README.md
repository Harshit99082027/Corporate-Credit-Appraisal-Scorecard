# Firmwide Risk Metric Attribution and Driver Narrative Engine (simulated)

**Status:** Simulated data only (seed 191669). No real firm, client or market data.

## Question
When a headline risk metric moves, how much is genuine positional, market or
client-activity change, and how much is model/method change or data correction?
Senior leadership and regulators need that split before acting on the number.

## Method
`analysis.py` simulates 90 days of daily risk metrics across five domains
(Market, Credit, Liquidity, Operational, Counterparty; 450 observations),
decomposes the latest move versus the prior 20-day mean into five drivers
(positional, market, client activity, model/method, data correction), and
flags limit-breach days. Outputs: `summary.json`, `risk_metrics_daily.csv`.
The tidy output is designed to feed a Power BI visual layer (domain, driver,
change) without further reshaping.

## Findings (computed)
- Market risk metric USD 450.7m, only -0.6% versus the prior 20-day mean, yet
  data correction drove 42.0% of the attributed move: the reported change was
  mostly a data fix, not a change in underlying risk.
- Counterparty risk rose 7.9% (USD 282.5m) with client activity the largest
  driver at 34.8%, a genuine activity-led increase worth escalating.
- Credit risk fell 7.0% (USD 289.3m); market and client activity each drove
  30.0% of the move, so no single narrative explains it.
- 5 limit-breach days across 450 domain-days set the escalation queue.

## Relevance
Risk metrics and analytics, detailed risk attribution, positional/market/client
drivers, and narratives for senior stakeholders, mirroring Risk Reporting &
Insights work. Tools: Python (SQL-style tidy structuring), Power BI-ready output.
