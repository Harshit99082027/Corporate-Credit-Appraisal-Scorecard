# Vintage Delinquency Roll-Rate Early Warning and Corrective Triggers (simulated)

Simulated project. All vintages are generated in `analysis.py` with seed 20270102; no real portfolio data are used. Run `python3 analysis.py` to reproduce `summary.json` (requires numpy).

## Question
How early can a deteriorating origination vintage be flagged from months-on-book (MOB) delinquency and roll rates, which channel drives it, and what does acting on the trigger save versus waiting for 90+ DPD to print?

## Method
12 monthly vintages across 3 channels (app direct, merchant EMI, affiliate), about 22,000 accounts per vintage. Each vintage-channel cell gets a MOB 30+ DPD curve and 30-to-60 and 60-to-90 roll rates; the affiliate channel's pre-screening loosens from vintage 8, lifting its early delinquency and roll rate. MOB2 30+ DPD is tested as a predictor of MOB6 90+ DPD across the 36 cells. A trigger flags any cell whose MOB2 30+ rate exceeds 125% of the stable-period mean. The corrective counterfactual tightens the flagged channel for the next two vintages, declining the riskiest 15% of approvals, assumed to carry 55% of expected 90+ loss, and nets loss avoided against margin forgone (10% margin net of funding/opex, 72% LGD).

## Findings (computed, see summary.json)
- MOB2 30+ DPD predicts MOB6 90+ DPD with 0.975 correlation and 8.7% mean absolute percentage error across 36 vintage-channel cells, giving a 4-month early-warning lead before 90+ prints.
- The trigger (MOB2 30+ above 3.40%) flags affiliate vintages 8 to 12 and nothing else. Affiliate MOB2 30+ rises from a 3.28% early mean to 7.68% in vintages 10 to 12, and the worst cell, vintage 12 affiliate, reaches 6.49% 90+ DPD at MOB6 with a 57.8% 30-to-60 roll rate.
- Acting on the flag saves Rs 64.8 lakh of expected loss against Rs 46.1 lakh of margin forgone, a net Rs 18.7 lakh saved over the acted vintages, because the tightening is aimed at the riskiest slice of one channel rather than the whole book.

## Limitations
The affiliate deterioration, roll rates and the declined slice's share of loss are simulated assumptions. Real vintage monitoring must also control for ticket mix, tenor, seasonality, collections intensity and cure behaviour, none of which are modelled here.
