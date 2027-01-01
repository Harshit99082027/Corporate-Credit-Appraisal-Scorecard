# Ability-to-Pay FOIR Credit-Line Assignment Under Macro Stress (simulated)

Simulated project. All applicants are generated in `analysis.py` with seed 20270103; no real applicant, bureau or income data are used. Run `python3 analysis.py` to reproduce `summary.json` (requires numpy).

## Question
Does capping the assigned credit line by verified ability to pay (fixed obligation to income ratio, FOIR, capped at 50% of verified income) cut expected loss when incomes fall, and what approval cost does the cap impose in normal times?

## Method
50,000 simulated applicants, salaried and gig/self-employed, with true income, inflated stated income, a noisy bank-credit verified-income proxy, existing bureau obligations, bureau score and requested line. Two line-assignment policies are compared: score-band caps only, versus score caps plus a FOIR cap on verified income (new EMI at a 12-month tenor must keep total obligations within 50% of verified income; lines under Rs 5,000 decline). Default probability rises with true FOIR above 45% and utilisation. Both policies are scored in normal times and under a macro income shock (salaried -5%, gig/self-employed -18%), at 10% margin net of funding/opex and 72% LGD.

## Findings (computed, see summary.json)
- In normal times the FOIR cap cuts approval from 81.1% to 72.2% (8.9pp cost) and average line from Rs 67,282 to Rs 60,487, but modelled bad rate falls from 5.02% to 2.98% and expected profit per applicant rises from Rs 661 to Rs 1,086.
- Under the income shock, score-only expected loss rises to Rs 1,676 per applicant and 22.8% of approved accounts sit above 60% FOIR; the FOIR-capped book holds expected loss at Rs 480 per applicant, a 71.4% cut, with profit per applicant of Rs 1,057 versus Rs 300.
- Stated income is the weak link: median inflation is 4.0% for salaried applicants but 18.5% for gig/self-employed, and 5.5% of score-only approvals pass a FOIR test on stated income while failing it on verified income, so the cap only works on verified income.

## Limitations
Income inflation, verification noise, PD sensitivity to FOIR and the shock sizes are simulated assumptions. Real ability-to-pay policy also needs bureau obligation completeness, household expenses, informal debt and collections behaviour, which are not modelled.
