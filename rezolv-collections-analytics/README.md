# Collections Analytics: Roll Rates, Self-Cure Propensity and Voice-Agent Experiment

Simulated portfolio analysis (no lender data) built for collections data-science work: portfolio roll/cure analysis by delinquency bucket and contactability, a self-cure propensity model for allocation, and a stratified voice-agent versus SMS experiment readout.

## Findings
- Contactability, not bucket alone, drives early cure: in 1-30 DPD, contactable accounts cured at 59.8% versus 26.7% non-contactable, and rolled forward at 24.6% versus 45.1%. By 90+ DPD only 47.4% were contactable, cure fell to 5.9% and roll rate reached 71.7%. Fixing contact data in the first bucket is worth more than extra late-stage effort.
- Self-cure propensity model (logistic regression, 80/20 holdout): AUC 0.724. The top quintile cured at 73.6% and captured 31.8% of all cures; the bottom quintile cured at 19.6%. Allocation implication: low-touch digital journeys for the top, human effort concentrated on the bottom.
- Voice-agent experiment (30,000 simulated accounts): cure 29.6% versus 26.8% SMS (+2.8pp, z=5.35), promise-to-pay 42.1% versus 37.0%, escalations lower at 1.3% versus 1.9%. The lift concentrated in early buckets (+3.8pp, z=5.44) and was not significant late (+1.1pp, z=1.66), so voice agents belong early; late buckets need field and legal intensity.

## Run
`python3 rezolv_collections_analysis.py` (NumPy/Pandas only, deterministic seed).
