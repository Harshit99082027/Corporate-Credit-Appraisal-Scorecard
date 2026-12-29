# Hitachi Energy FP&A Analytics (Simulated)

Three simulated FP&A projects built for a Financial Analyst FP&A application. All data is synthetic and generated in code with fixed seeds. No Hitachi Energy data, SAP data or employer data is used. Python standard library only.

## Projects

### 1. Business Unit Forecast Variance and Flash Commentary
`01_forecast_variance_flash.py` — 6 simulated business units over 24 months (144 BU-months). Revenue and EBIT forecast versus actual, with an EBIT bridge split into price, volume, mix, material, SG&A and FX.

Key results: revenue forecast MAPE 3.71% with -1.52% bias; net EBIT variance was only 46.0% of gross BU-month variance, so offsetting BU errors hid the scale of misses; material was 30.7% of the gross bridge, ahead of price at 22.8% and volume at 22.6%; the top 2 BUs held 37.9% of gross EBIT variance; a flash flag above 20% of forecast EBIT caught 38.9% of BU-months covering 68.4% of gross variance.

### 2. Working Capital and Contract Asset Movement Analysis
`02_working_capital_contract_assets.py` — 8 simulated factories over 18 months. Receivables, inventory, contract assets and liabilities, payables, net working capital and cash conversion cycle.

Key results: net working capital rose 11.8% while contract assets rose 35.0%; receivables supplied 92.0% of the net increase and contract assets 16.4% before payable offsets; average cash conversion cycle lengthened from 78.5 to 81.8 days; receivables above 60-day terms were 22.2% of receivables; bringing above-median-DSO factories to the 80.3-day median releases 51.4m of cash in the simulation; the top 2 factories hold 30.5% of net working capital.

### 3. Cost of Sales, Overhead Absorption and Product Profitability
`03_cos_overhead_profitability.py` — 40 simulated products. Standard versus actual material, labour and overhead, under-absorption from volume shortfall, and product gross margin.

Key results: gross margin 23.0%; material was 56.6% of gross cost-of-sales variance, overhead absorption 32.8% and labour 10.6%; material variance equalled 2.13% of revenue and under-absorption 1.25%; actual volume averaged 91.8% of standard; bottom-quartile products averaged 12.7% gross margin versus 33.8% for the top quartile, on 25.4% of revenue.

## Run
```bash
python3 01_forecast_variance_flash.py
python3 02_working_capital_contract_assets.py
python3 03_cos_overhead_profitability.py
```
