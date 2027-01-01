# Digital Lending Accept/Decline Cut-Off and Risk-Based Pricing Frontier (simulated)

Simulated project. All applicants are generated in `analysis.py` with seed 20270101; no real applicant, bureau or portfolio data are used. Run `python3 analysis.py` to reproduce `summary.json` (requires numpy).

## Question
For a digital lending book (BNPL, app-based personal loans, merchant EMI), where should the scorecard accept/decline cut-off sit, and can risk-based pricing plus a reduced ticket rescue the marginal band without breaching a 4.5% approved-book bad-rate (90+ DPD) bound?

## Method
60,000 simulated applicants with bureau score, thin-file flag, behavioural signal, income, ticket and channel (app direct, merchant EMI, affiliate). True default probability is a logistic function of those drivers; the policy scorecard sees a noisy bureau-plus-behavioural blend. Flat-pricing policies are swept over cut-offs 600 to 720 and scored on approval rate, approved bad rate and expected profit per applicant (10% margin net of funding/opex, 72% LGD, Rs 650 acquisition cost). A priced variant approves the 30-point band below the cut-off at +9pp price and 55% ticket. Segment cut-offs are solved separately for thin-file and thick-file applicants.

## Findings (computed, see summary.json)
- Best feasible flat policy: cut-off 640 approves 77.2% at a 4.29% bad rate and Rs 1,065 expected profit per applicant. Cut-off 620 approves 85.3% but breaches the bound at 4.98% bad.
- Pricing the marginal band at the same 640 cut-off lifts approval to 88.4% and profit to Rs 1,135 per applicant, but the bad rate rises to 5.29%, over the bound. The marginal band itself (6,760 accounts, 12.17% bad) earns Rs 621 per account at the higher price and reduced ticket, so pricing fixes profitability, not the bad-rate bound.
- The better design is a higher headline cut-off with a priced rescue band: cut-off 680 plus priced 650-679 band approves 72.5% at 3.98% bad and Rs 1,244 profit per applicant, 16.8% more profit than the best flat policy at a lower bad rate, trading 4.7pp of approval.
- One cut-off misprices segments: thin-file applicants need a 700 cut-off to stay inside the bound (29.4% approval), thick-file applicants only 600 (93.8% approval), a 100-point gap that argues for segment-level policy or behavioural overlays rather than a single threshold.

## Limitations
Simulated PD, margin and LGD are assumptions, not estimates from a real book. Price elasticity of demand, adverse selection at higher prices, collections curves and regulatory pricing caps are not modelled.
