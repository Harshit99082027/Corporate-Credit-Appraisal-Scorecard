# Economic and Financial Advisory Analytics (simulated)

Three analyses for a disputes, valuation and competition-economics consulting role. All data is simulated; run `fti_analysis.py` to reproduce every number.

## Findings
1. **But-for lost-profits damages:** base case Rs 92.46 crore over five years. Margin is the swing factor: 14% vs 22% margin moves damages -22.2% to +22.2%, while +/-200bp WACC moves only -5.2% to +5.7%. Mitigation at 30% cuts the claim to Rs 64.72 crore. Monte Carlo median Rs 78.17 crore, p10 Rs 60.16 crore, p90 Rs 99.54 crore. Lesson: defend the margin and mitigation evidence first; discount-rate fights are second order.
2. **Merger price effects (difference-in-differences):** treated markets rose Rs 3.31 more than controls after the merger, a 3.27% price effect, implying about Rs 15.54 crore overcharge on Rs 500 crore of affected sales. Lesson: the control group, not the raw price rise, identifies the merger effect.
3. **Forensic threshold bunching:** entries just below a Rs 50,000 approval limit were 14.0% of a manipulated ledger vs 2.53% clean, and weekend entries carried a 11.9% mean premium vs 3.0% clean. Lesson: bunching below approval limits plus weekend posting is a targeted audit sample, not proof on its own.

## Method
Python, NumPy. But-for DCF damages with sensitivity and Monte Carlo, two-way difference-in-differences on simulated market panels, journal-entry threshold and timing tests. Excel equivalents: DCF sensitivity tables, pivot-based DiD, histogram bunching checks.
