# Consumer Credit Risk Policy Analytics (Simulated)

Three decision problems from a digital-lending credit policy desk, modelled
on simulated data with a fixed seed. No real customer data is used.
Run `python3 payu_credit_risk_analysis.py` (NumPy only) to reproduce every
number below.

## 1. Bureau vs bureau + alternative data: vendor incremental value
60,000 simulated applicants, 34% thin-file. Bureau signal is noisy for
thin-file applicants; a behavioural/alternative signal is blended in with
heavier weight exactly where bureau is weak.

- AUC improves 0.738 to 0.774 (+0.037).
- At the same 4.5% approved bad-rate cap, approval rises 45.5% to 58.4%,
  and thin-file approval rises 46.4% to 58.5%.
- At Rs35 per vendor pull, spend is Rs21.0 lakh for 7,387 incremental good
  accounts: Rs284 per incremental good account.

**Insight:** alternative data earns its fee where bureau history is thin,
not as a blanket overlay. Judge a data vendor on approval gained at a
fixed bad-rate cap and cost per incremental good account, not AUC alone.

## 2. Credit-line management: targeted vs blanket increases
40,000 simulated existing accounts; +25% line increase under three
strategies, profit after funding cost and expected credit loss.

- Profit per account per year: Rs4,949 (no increase), Rs6,184 (blanket),
  Rs5,326 (targeted at good-behaviour, high-utilisation accounts).
- Balance-weighted PD: 6.65% base, 8.52% blanket, 6.41% targeted.
- Targeted uses 11.2% of accounts, captures 31% of the blanket profit
  uplift, and holds portfolio PD below the no-increase book.

**Insight:** blanket line increases buy profit with risk appetite.
Targeting by repayment behaviour and utilisation keeps customer-level
profitability inside the risk bound, which is the trade-off a credit
policy team actually owns.

## 3. Policy execution QC: intended vs executed decisions
50,000 simulated accept/decline decisions against intended rules
(bureau score, DTI, enquiries), with stale bureau pulls, manual overrides
and one rule bug leaking into execution.

- 3.27% of decisions mismatch intended policy: 1,296 leaked approvals and
  341 wrong declines.
- Leaked approvals carry a 6.9% bad rate against 2.4% for clean approvals.
- Leakage adds Rs0.32 crore expected loss, 11.2% of total expected loss.
- A QC sample of 299 decisions detects 1% leakage at 95% confidence.

**Insight:** a sound policy on paper still loses money if execution
drifts. Automated QC sampling sized to the leakage rate protects the
policy, and wrong declines are lost good customers, not just risk saved.

## Methods
Scorecard-style ranking with rank-based AUC, approval at a fixed approved
bad-rate cap (swap-set logic), expected-loss and customer-profitability
modelling, and binomial QC sample sizing. SQL/Python-style portfolio
monitoring logic is expressed in reproducible Python.
