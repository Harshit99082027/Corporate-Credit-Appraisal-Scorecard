# slice Credit Risk Strategy: Simulated Analytics

Seeded synthetic data only. No real customer, slice, or bureau data is used. Run each script with `python3 <file>.py` (numpy and pandas only); every number below is printed by the code.

## 01 Score cutoff and approval policy (`01_score_cutoff_policy.py`)
60,000 simulated applicants; PD modelled from score, utilisation, enquiries and income; AUC 0.732.
Cutoff 640 approves 70.79% at a 5.96% bad rate and Rs 7.45 crore expected loss (net Rs 0.45 crore). Cutoff 660 approves 60.50% at 5.16% bad and Rs 5.80 crore expected loss (net Rs 1.12 crore): Rs 0.67 crore more net value for 10.29 percentage points of approval. The thin-file band (620-659) is 19.11% of applicants with an 11.15% bad rate versus 3.19% for prime (720+), so a separate thin-file policy with lower starting limits beats a blanket cutoff move.
Decision: price the approval-versus-loss trade-off explicitly and segment thin-file applicants instead of tightening for everyone.

## 02 Credit limit assignment (`02_limit_assignment.py`)
45,000 simulated accounts. Raising the limit multiplier from 1.0 to 1.3 lifts net value from Rs 1.88 crore to Rs 2.54 crore while the loss rate edges up from 3.09% to 3.13%. Segment economics diverge: incremental net is +Rs 0.50 crore for mid-score (640-739) and +Rs 0.33 crore for prime (740+), but -Rs 0.08 crore for sub-640, whose PD is 7.49% versus 2.13% for prime.
Decision: expand limits for mid and prime segments; cap or step up sub-640 limits only after clean repayment behaviour.

## 03 Collections roll-rate prioritisation (`03_collections_rollrate.py`)
38,000 simulated accounts. DPD 30 rolls forward at 40.8% with a 35.38% cure rate; by DPD 90 roll-forward is 67.09% and cure only 12.63%, so early intervention has the highest payoff. Contacting the top 20% of delinquent accounts by expected loss covers 45.48% of expected loss and 42.67% of delinquent balances, with Rs 1.55 crore expected recovery versus Rs 0.73 crore for the same number of random contacts.
Decision: prioritise collections capacity by expected loss at DPD 30, not by balance or queue order.

## Limitations
Assumptions (LGD 72%, revenue rates, transition probabilities) are illustrative and stated in code. Results show method and trade-offs, not slice portfolio performance.
