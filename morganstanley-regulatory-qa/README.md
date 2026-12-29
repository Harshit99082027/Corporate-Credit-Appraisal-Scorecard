# Morgan Stanley Regulatory Reporting QA (Simulated)

Three simulated quality-assurance projects built for a Regulatory Reporting Quality Assurance Associate application. All data is synthetic and generated in code with fixed seeds. No Morgan Stanley data, production regulatory filings or employer data are used, and no production regulatory reporting experience is claimed. Python standard library only.

## Projects

### 1. Regulatory Report Lineage and Completeness Validation
`01_report_lineage_completeness.py` — 18,000 simulated capital, liquidity, credit, market and resolution schedule cells, reconciled source to report with break classification.

Key results: 214 breaks, a 1.19% break rate, putting 0.57% of reported value at risk; manual cells broke at 2.71% versus 0.71% automated and supplied 54.7% of breaks from 24.0% of cells; late adjustments were 20.6% of breaks but 33.2% of impact, and sign errors 20.1% of breaks but 30.5% of impact; the top 50 breaks held 85.6% of impact at risk, so value-ranked clearance beats count-ranked clearance.

### 2. Control Design and Operating Effectiveness Testing
`02_control_testing_qa.py` — 120 simulated controls and 5,044 test items, split by automated versus manual and design adequacy.

Key results: exception rate 4.76% overall; manual controls excepted at 7.41% versus 2.71% automated and supplied 67.9% of exceptions; design-deficient controls excepted at 17.65%; 36.7% of controls were flagged deficient on design or an above-5% exception rate; repeat findings were 42.9% among design-deficient controls versus 13.3% where design was sound; high-risk controls held 77.9% of exceptions on 46.0% of samples.

### 3. Capital Forecast versus Spot Variance QA
`03_forecast_spot_variance_qa.py` — 8 simulated portfolios over 12 quarters (96 portfolio-quarters), with injected reporting errors to calibrate escalation thresholds.

Key results: mean absolute forecast-versus-spot variance 1.51%; error quarters averaged 4.65% absolute variance versus 0.83% clean; a 3% threshold flagged 15.6% of quarters, caught 82.4% of errors at 93.3% precision, while a 2% threshold caught 100.0% at 73.9% precision; 3 of 8 portfolios carried mean bias beyond 1.5%, pointing to assumption review rather than one-off breaks.

## Run
```bash
python3 01_report_lineage_completeness.py
python3 02_control_testing_qa.py
python3 03_forecast_spot_variance_qa.py
```
