# Fraud and Credit Approval Tradeoff at Onboarding (simulated)

Simulated data only (seed 44, 12,000 applicants). No real applicant data. Run `python3 analysis.py`; it writes `summary.json`.

## Method
Each applicant has a credit PD, a fraud probability and expected spend. Expected value = interchange/fees net of servicing, minus expected credit loss and expected fraud loss. Five approval policies are compared: PD cutoffs at 0.20 and 0.30, a joint PD/fraud cutoff, expected-value-positive approval, and expected-value-positive with a fraud cap.

## Findings
- A strict joint cutoff (PD at most 0.25 and fraud at most 8%) approves only 36.49% and captures INR 71.88 lakh of expected value, the lowest of all policies despite the cleanest bad-rate proxy at 16.89%.
- Expected-value-positive approval captures INR 143.25 lakh at a 90.82% approval rate, about 60% more value than a 0.20 PD cutoff (INR 89.66 lakh), but its bad-rate proxy rises to 29.79%, so it needs line controls and fraud guardrails, not blind adoption.
- The marginal band a PD cutoff would decline (PD 0.20-0.30, fraud at most 5%, 1,015 applicants) still averages INR 1,263.1 expected value, with 97.83% value-positive: blanket PD cutoffs leave profitable growth unapproved.
- Adding a 12% fraud cap to the value rule trades INR 27.30 lakh of expected value for a lower bad-rate proxy (25.68% versus 29.79%), quantifying the price of fraud conservatism for leadership discussion.

## Caveats
PD, fraud probability and spend are simulated and independent of verification outcomes. A live version would calibrate on booked vintages, add first-party fraud and bust-out tails, and set approval policy jointly with initial line assignment.
