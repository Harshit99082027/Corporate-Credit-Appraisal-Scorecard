# Corporate Credit Appraisal: Early Warning Scorecard

FY25 credit appraisal of 10 Indian listed companies across 9 sectors, built from public filings for a corporate banking application. Score = leverage 30 + interest cover 25 + liquidity 20 + PAT margin 15 + EBITDA margin 10. GO >=70, GO WITH CONDITIONS 50-69, NO-GO/WATCH <50. Stress test: EBITDA -20%.

## Results
GO: Sun Pharma 98, TCS 95, HUL 89, Maruti Suzuki 87, Reliance Industries 79.
GO WITH CONDITIONS: L&T 66, Bharti Airtel 65, UltraTech Cement 65.
NO-GO/WATCH: Tata Steel 46, Vodafone Idea 15.

Key insight: leverage and interest cover, not revenue size or EBITDA margin, separate repayment capacity. Reliance net debt Rs 1,17,083 crore is only 0.64x EBITDA. Vodafone Idea 41.3% operating margin coexists with 0.78x interest cover and negative equity.

## Files
- Corporate_Credit_Appraisal_Scorecard.xlsx (scorecard, stress test, method)
- Corporate_Credit_Appraisal_Brief.pdf (1-page brief)
- credit_scorecard.py, data/credit_scorecard.csv, data/stress_test.csv

## Sources (accessed Dec 2026)
- Reliance: https://www.ril.com/sites/default/files/2025-04/25042025_Media_Release_RIL_Q4_FY2024_25_Financial_and_Operational_Performance.pdf and https://www.ril.com/ar2024-25/financial-performance-and-review.html
- Tata Steel: https://www.tatasteel.com/investors/integrated-report-2024-25/pdf/Tata-Steel-IR-2024-25-financial-highlights.pdf?v=2
- Vodafone Idea, Sun Pharma, Maruti FY25 analyses: Equitymaster annual report analyses (Accord Fintech data)
- HUL disclosed standalone ratios FY25; TCS FY25 ratios; Airtel, UltraTech, L&T FY25 filed statements via public compilations (stockanalysis/fliarfinance)

## Caveats
Public data only, definitions differ by compiler (leases, L&T financial-services debt, telecom spectrum liabilities). Current ratio below 1 is normal in negative working capital models. Verify maturity, covenants, guarantees and operating cash flow from annual report notes before any lending decision. Not investment advice.
