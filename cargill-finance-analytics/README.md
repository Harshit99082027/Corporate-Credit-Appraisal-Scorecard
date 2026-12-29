# Cargill Finance Analytics, CBI-APAC (Simulated)

Three simulated managerial-accounting projects built for an MSC Finance Analyst application. All data is synthetic and generated in code with fixed seeds. No Cargill data or employer data is used. Python standard library only.

## Projects

### 1. Plant Cost Driver and Product Margin Analysis
`01_plant_cost_product_margin.py` — 5 simulated APAC plants and 30 products (150 plant-product lines). Raw material, energy, labour, logistics and fixed cost per tonne against price and margin.

Key results: portfolio margin 9.4%; raw material was 65.4% of cost, ahead of fixed cost at 9.3% and energy at 8.6%; plant margins ranged from 7.3% to 11.7%; 26.0% of lines sat below 5% margin while holding 24.6% of revenue; the worst 15 lines averaged -0.9% margin; 5% raw-cost inflation on sub-5% lines costs 0.80pp of revenue, so yield and raw-price cover matter more than energy on those lines.

### 2. Business Performance Tracking and KPI Cost Linkage
`02_kpi_performance_tracking.py` — 4 simulated businesses over 12 months (48 business-months). Unplanned downtime and yield linked to unit cost against budget and a KPI-linked forecast.

Key results: within-business correlation between downtime and cost versus budget was 0.76; 43.8% of months ran over budget unit cost, with average downtime of 8.7% versus 5.3% in on-budget months; unit-cost MAPE fell from 4.10% against budget to 1.00% for the KPI-linked forecast; the top 6 over-budget months held 49.3% of excess cost.

### 3. Risk and Control Reporting Gap Cleanup
`03_risk_control_gap_cleanup.py` — 2,400 simulated access and control records. Sensitive roles, segregation-of-duties conflicts, dormant access, missing owners and overdue reviews.

Key results: sensitive records were 17.9% of the population; segregation-of-duties conflicts ran at 14.9% on sensitive records versus 4.5% elsewhere; 17.0% of records carried at least one priority gap; 143 critical records (sensitive plus conflict or dormant) were 35.0% of all gaps, so clearing that wave first removes the highest-risk 6.0% of records; overdue reviews were 29.4% among critical records versus 14.5% overall.

## Run
```bash
python3 01_plant_cost_product_margin.py
python3 02_kpi_performance_tracking.py
python3 03_risk_control_gap_cleanup.py
```
