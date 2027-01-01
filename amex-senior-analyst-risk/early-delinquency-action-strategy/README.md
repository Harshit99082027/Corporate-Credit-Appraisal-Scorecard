# Early Delinquency Action Strategy: Cure Value Versus Treatment Cost (simulated)

Simulated data only (seed 43, 5,000 early-delinquency accounts, 1-30 DPD). No real customer data. Run `python3 analysis.py`; it writes `summary.json`.

## Method
Four segments (low-balance recent payer, high-utilisation stressed, first-time missed, repeat delinquent) each face four treatments: digital nudge, agent call, payment plan offer, line freeze plus call. Net value per account = cure lift x average balance x 72% LGD x 42% roll-to-loss probability, minus treatment cost. Cure lifts are segment-adjusted assumptions.

## Findings
- Segmented best-treatment assignment nets INR 100.18 lakh versus INR 56.26 lakh for calling everyone, a 78.09% uplift (INR 43.93 lakh) on the same 5,000 accounts.
- Low-balance recent payers need only a digital nudge: INR 150.2 net per account versus INR 63.3 for an agent call, so expensive contact destroys value where base cure is already 72%.
- High-utilisation stressed accounts justify the payment plan: INR 4,818.0 net per account, roughly double the agent call at INR 2,389.0, because balance at risk is INR 94,393 on average.
- Repeat delinquents still favour the payment plan (INR 2,629.8 net) over line freeze plus call (INR 2,107.7); a nudge alone nets only INR 198.7 there.

## Caveats
Cure lifts are assumed, not measured. A live version would run randomised treatment cells by segment, track cure and re-default for at least two cycles, and include customer-experience and complaints guardrails before scaling.
