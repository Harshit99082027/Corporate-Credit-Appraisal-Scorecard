# FinTech Transactions Research (simulated)

Three research exercises for a Companies & Transactions research role. All data
simulated with a fixed seed in `fintech_transactions.py`; numbers below are
code outputs, not market data.

## 1. Precedent FinTech M&A multiples by subsector
120 simulated deals across Payments, Lending, Wealth, InsurTech and B2B SaaS
FinTech. Median EV/Revenue: B2B SaaS 12.4x, Wealth 9.7x, Payments 7.6x,
InsurTech 4.4x, Lending 3.1x. Deals growing above 30% cleared a median 11.0x
against 3.4x below 15% growth, a 3.2x gap. A pooled 7.0x median overstates
Lending value by 128%, so comps must be cut by subsector and growth before
any banker sees them.

## 2. Private financing step-ups to exit
140 simulated last-round-to-exit paths: median step-up 1.78x, 15.7% down
rounds, 19.7% median annualised gain, top quartile 2.56x. Stale rounds older
than three years stepped up 1.88x against 1.68x for fresher rounds, so round
age belongs in every financing profile next to headline valuation.

## 3. FinTech IPO pricing and aftermarket
90 simulated IPOs: profitable issuers popped 16.5% on debut against 6.1% for
unprofitable issuers, with 19.1% vs 39.5% closing below offer. Six months on,
profitable names held +6.5% while unprofitable names drifted -16.4%, so IPO
tracking should separate pricing pop from aftermarket quality.

## Run
`python3 fintech_transactions.py` (numpy only)
