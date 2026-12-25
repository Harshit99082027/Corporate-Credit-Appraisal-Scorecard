# Adalat AI Product Analytics Projects

Simulated (synthetic) courtroom AI product data. Three analyses in `product_analytics.py`:

1. **Event Taxonomy, Dedupe and Dual-Send Reconciliation** - 6.0% of 191,520 raw events were duplicates, inflating completions 6.3%; 3.8% schema drift and 2.1% PII-carrying properties. Insight: dedupe and a taxonomy review gate must precede any migration or dashboard, or leadership plans on inflated usage.
2. **Feature Funnel and Retention by State** - 71.0% dictation completion, 58.0% of completions apply a template, 64.0% of those export; week-4 retention 31% dictation-only vs 68% dictation+template+export; 15pp state completion gap. Insight: activation depth, not first use, predicts retention; state gap is onboarding, not demand.
3. **Experiment Readout with Guardrails** - template prompt lifted completion 70.4% to 74.8% (+4.4pp, z=6.35), error guardrail flat, median time down; lift decayed 6.1pp week 1 to 3.8pp week 3. Insight: ship, but plan on the week-3 lift, not novelty-inflated week 1.

Run: `python3 product_analytics.py` (numpy, pandas).
