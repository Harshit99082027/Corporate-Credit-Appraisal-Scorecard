# SBI Card Asset Quality Monitoring: Simulated Analytics

Seeded synthetic data only. No real SBI Card, bureau, or customer data is used. Run each script with `python3 <file>.py` (numpy and pandas only); every number below is printed by the code.

## 01 New acquisition quality by sourcing channel (`01_acquisition_quality.py`)
80,000 simulated acquisitions. DSA sourcing shows 4.33% first-payment default and 8.03% early 30+ delinquency versus 1.98% and 3.29% for Branch; Digital is 2.64% / 4.71% and Co-brand 2.24% / 3.85%. Overall FPD is 2.72% and early 30+ is 4.82%; score alone gives AUC 0.657, so channel adds signal beyond score. DSA volume carries 831 excess early-delinquent accounts versus the Branch rate, and shifting 5 percentage points of mix from DSA to Branch cuts early 30+ by 0.237 percentage points.
Decision: tighten DSA score floors and monitor FPD by channel weekly; reallocate mix before vintage losses season.

## 02 Portfolio KRI and plan-breach monitor (`02_portfolio_kri_monitor.py`)
12 simulated months. GNPA reaches 2.33% against a 1.95% plan (0.38 pp breach, first breached in month 9) and gross credit cost reaches 4.34% against 3.85% plan (0.49 pp breach, also month 9). The 30-to-60 roll rate rises from 33.0% to 42.0% (+9.0 pp), confirming deterioration in flow metrics alongside stock metrics. The 3-month GNPA moving average ends at 2.21%.
Decision: escalate on roll-rate and vintage KRIs with pre-agreed thresholds so corrective action starts before GNPA and credit cost breach plan.

## 03 Peer SPI-style benchmark decomposition (`03_peer_spi_benchmark.py`)
Simulated segment mix and 90+ rates. Own 90+ is 2.79% versus peer 2.20%, a 0.59 pp gap split almost evenly between mix effect (0.30 pp, 50.17% of the gap) and within-segment rate effect (0.29 pp, 49.83%). Subprime share is 14% versus 10% for peers. Shifting 2 pp of share from subprime to prime improves 90+ by 0.11 pp to 2.67%.
Decision: fixing sourcing mix alone closes only half the peer gap; underwriting and collections performance within segments must improve in parallel.

## Limitations
Channel, KRI and peer figures are illustrative simulations with assumptions stated in code, not SBI Card or industry actuals.
