# Enterprise Risk Management Analytics (Simulated)

Synthetic-data Python projects built for enterprise risk management practice. All data is simulated with a fixed seed; no company data is used.

## 1. KRI Breach Escalation Monitor
24 key risk indicators tracked over 52 weeks against amber (85% of limit) and red (limit) thresholds.
Finding: only 2.6% of observations breach red, but the top 5 KRIs produce 93.8% of all red weeks, and 87.5% of reds were preceded by an amber or red week. Breaches are concentrated and usually signalled in advance, so escalation should trigger on amber persistence in the chronic KRIs rather than waiting for red.

## 2. Operational Loss Event RCA
860 simulated loss events across six categories, total Rs 9.7 crore.
Finding: external fraud is 11.7% of events but 35.1% of loss value, while process failure and human error are 52.2% of events but 33.0% of value. Frequency and severity need different controls: fraud needs severity limits and detection, process and human error need checklist and training fixes. Repeat root causes drive 25.8% of loss value, so corrective action tracking matters more than event closure.

## 3. Risk Register Heatmap Concentration
140 risks scored likelihood x impact across eight domains.
Finding: 21.4% of risks sit in high or extreme bands, and compliance, credit and technology together hold 50.0% of those. A flat review cycle wastes effort on low risks; assurance should be weighted to the three domains carrying half the severe exposure.

Run: `python3 enterprise_risk_analysis.py`
