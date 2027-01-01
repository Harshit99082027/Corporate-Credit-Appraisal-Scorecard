# Client and Market Activity Concentration Risk Insight Analyser (simulated)

**Status:** Simulated data only (seed 420191669). No real client or market data.

## Question
How concentrated is risk exposure by client and sector, and can messy
multi-source extracts be cleaned into one BI-ready view for insight?

## Method
`analysis.py` simulates client-sector exposure and activity extracts (392 raw
rows, 119 clients, 6 sectors), injects missing-sector, duplicate-extract and
stale-feed exceptions, removes them through explicit data-quality gates, then
computes top-client shares, a client Herfindahl index and sector shares on
the 370 clean rows. Outputs: `summary.json`, `bi_ready_risk_insights.csv`
(tidy, Power BI star-schema style: client and sector dimensions, exposure and
activity measures).

## Findings (computed)
- Top 10 clients held 23.3% of USD 13,564.2m simulated exposure and the top
  20 held 37.5%, so client concentration, not sector mix, is the first-order
  risk story.
- Client HHI was 137, low in aggregate, which masks the top-20 tail: headline
  diversification and tail concentration must be reported together.
- Credit was the largest sector at 20.2% of exposure, ahead of Commodities at
  18.6%; no sector exceeded a quarter, so sector limits were not binding.
- 22 of 392 raw rows (5.6%) failed data-quality gates, quantifying why
  extracting, cleaning and structuring diverse sources precedes any visual.

## Relevance
Analysing, visualising and managing risk data, client activity drivers, and
business-intelligence-ready structuring. Tools: Python, SQL-style tidy tables,
Power BI.
